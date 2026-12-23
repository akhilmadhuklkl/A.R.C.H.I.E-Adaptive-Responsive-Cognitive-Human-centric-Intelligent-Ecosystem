"""Process-local conversation state bound to authenticated application sessions."""

import secrets
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from threading import RLock

from archie_api.prompts import SYSTEM_PROMPT
from archie_api.schemas.conversations import ConversationContextMessage

CONVERSATION_IDLE_TIMEOUT = timedelta(minutes=30)
MODEL_CONTEXT_WINDOW_TOKENS = 4_096
MAX_GENERATION_TOKENS = 512
CONTEXT_SAFETY_RESERVE_TOKENS = 512
MAX_CONTEXT_UTF8_BYTES = (
    MODEL_CONTEXT_WINDOW_TOKENS - MAX_GENERATION_TOKENS - CONTEXT_SAFETY_RESERVE_TOKENS
)
MAX_STORED_TURNS = 12


class ConversationBusyError(Exception):
    """Raised when another response is being generated for this conversation."""


class ContextBudgetExceededError(Exception):
    """Raised when the current prompt cannot fit the conservative input budget."""


@dataclass(frozen=True, slots=True)
class ConversationInfo:
    """Non-content conversation metadata returned to the API route."""

    conversation_id: str
    expires_at: datetime


@dataclass(frozen=True, slots=True)
class StoredTurn:
    """One complete user and assistant exchange held in process memory."""

    prompt: str
    response: str


@dataclass(slots=True)
class _Conversation:
    info: ConversationInfo
    session_id: str
    absolute_expires_at: datetime
    turns: list[StoredTurn] = field(default_factory=list[StoredTurn])
    context_truncated: bool = False
    in_flight_token: str | None = None


@dataclass(frozen=True, slots=True)
class ConversationTurnSnapshot:
    """Stable context snapshot reserved for one response attempt."""

    conversation_id: str
    session_id: str
    token: str
    prior_turns: tuple[StoredTurn, ...]
    context: tuple[ConversationContextMessage, ...]
    context_truncated: bool


class InMemoryConversationStore:
    """Keep bounded active conversation context in process memory only."""

    def __init__(self) -> None:
        self._conversations: dict[str, _Conversation] = {}
        self._lock = RLock()

    def create(self, session_id: str, absolute_expires_at: datetime) -> ConversationInfo:
        """Create a conversation whose lifetime cannot exceed its owner session."""
        now = datetime.now(UTC)
        expires_at = min(now + CONVERSATION_IDLE_TIMEOUT, absolute_expires_at)
        info = ConversationInfo(
            conversation_id=secrets.token_urlsafe(18),
            expires_at=expires_at,
        )
        with self._lock:
            expired = [
                conversation_id
                for conversation_id, conversation in self._conversations.items()
                if now >= conversation.info.expires_at or now >= conversation.absolute_expires_at
            ]
            for conversation_id in expired:
                del self._conversations[conversation_id]
            self._conversations[info.conversation_id] = _Conversation(
                info=info,
                session_id=session_id,
                absolute_expires_at=absolute_expires_at,
            )
        return info

    def begin_turn(
        self,
        session_id: str,
        conversation_id: str,
        prompt: str,
        session_absolute_expires_at: datetime,
    ) -> ConversationTurnSnapshot | None:
        """Reserve one turn and assemble bounded, API-owned prior context."""
        now = datetime.now(UTC)
        with self._lock:
            conversation = self._get_active(
                session_id,
                conversation_id,
                now,
                session_absolute_expires_at,
            )
            if conversation is None:
                return None
            if conversation.in_flight_token is not None:
                raise ConversationBusyError
            token = secrets.token_urlsafe(18)
            conversation.in_flight_token = token

            prior_turns = list(conversation.turns)
            system_and_format_reserve = len(SYSTEM_PROMPT.encode("utf-8")) + 256
            prompt_bytes = len(prompt.encode("utf-8"))
            if prompt_bytes + system_and_format_reserve > MAX_CONTEXT_UTF8_BYTES:
                conversation.in_flight_token = None
                raise ContextBudgetExceededError
            total_bytes = (
                prompt_bytes
                + system_and_format_reserve
                + sum(
                    len(turn.prompt.encode("utf-8")) + len(turn.response.encode("utf-8")) + 128
                    for turn in prior_turns
                )
            )
            truncated = conversation.context_truncated
            while prior_turns and total_bytes > MAX_CONTEXT_UTF8_BYTES:
                oldest = prior_turns.pop(0)
                total_bytes -= (
                    len(oldest.prompt.encode("utf-8")) + len(oldest.response.encode("utf-8")) + 128
                )
                truncated = True

            context = tuple(
                message
                for turn in prior_turns
                for message in (
                    ConversationContextMessage(role="user", content=turn.prompt),
                    ConversationContextMessage(role="assistant", content=turn.response),
                )
            )
            return ConversationTurnSnapshot(
                conversation_id=conversation_id,
                session_id=session_id,
                token=token,
                prior_turns=tuple(prior_turns),
                context=context,
                context_truncated=truncated,
            )

    def complete_turn(
        self,
        snapshot: ConversationTurnSnapshot,
        prompt: str,
        response: str,
    ) -> ConversationInfo | None:
        """Commit a complete exchange, retaining only bounded whole turns."""
        with self._lock:
            conversation = self._conversations.get(snapshot.conversation_id)
            if (
                conversation is None
                or conversation.session_id != snapshot.session_id
                or conversation.in_flight_token != snapshot.token
            ):
                return None
            turns = [*snapshot.prior_turns, StoredTurn(prompt=prompt, response=response)]
            truncated = snapshot.context_truncated
            if len(turns) > MAX_STORED_TURNS:
                turns = turns[-MAX_STORED_TURNS:]
                truncated = True
            conversation.turns = turns
            conversation.context_truncated = truncated
            conversation.in_flight_token = None
            return conversation.info

    def abandon_turn(self, snapshot: ConversationTurnSnapshot) -> None:
        """Release a failed attempt without appending an incomplete exchange."""
        with self._lock:
            conversation = self._conversations.get(snapshot.conversation_id)
            if (
                conversation is not None
                and conversation.session_id == snapshot.session_id
                and conversation.in_flight_token == snapshot.token
            ):
                conversation.in_flight_token = None

    def reset(self, session_id: str, conversation_id: str) -> bool:
        """Delete one active conversation owned by the supplied session."""
        with self._lock:
            conversation = self._get_active(
                session_id,
                conversation_id,
                datetime.now(UTC),
                None,
                refresh=False,
            )
            if conversation is None:
                return False
            if conversation.in_flight_token is not None:
                raise ConversationBusyError
            del self._conversations[conversation_id]
            return True

    def clear_session(self, session_id: str) -> None:
        """Clear every conversation associated with a revoked application session."""
        with self._lock:
            expired = [
                conversation_id
                for conversation_id, conversation in self._conversations.items()
                if conversation.session_id == session_id
            ]
            for conversation_id in expired:
                del self._conversations[conversation_id]

    def active_count(self) -> int:
        """Return a count for tests without exposing context content."""
        with self._lock:
            return len(self._conversations)

    def _get_active(
        self,
        session_id: str,
        conversation_id: str,
        now: datetime,
        session_absolute_expires_at: datetime | None,
        *,
        refresh: bool = True,
    ) -> _Conversation | None:
        conversation = self._conversations.get(conversation_id)
        if conversation is None or conversation.session_id != session_id:
            return None
        if now >= conversation.info.expires_at or now >= conversation.absolute_expires_at:
            del self._conversations[conversation_id]
            return None
        if session_absolute_expires_at is not None and now >= session_absolute_expires_at:
            del self._conversations[conversation_id]
            return None
        if refresh:
            expiry = min(now + CONVERSATION_IDLE_TIMEOUT, conversation.absolute_expires_at)
            conversation.info = ConversationInfo(conversation_id, expiry)
        return conversation
