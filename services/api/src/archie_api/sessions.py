"""Temporary, process-local application session lifecycle."""

import secrets
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from threading import RLock

from archie_api.identity import get_local_owner_principal

DEFAULT_IDLE_TIMEOUT = timedelta(minutes=30)
DEFAULT_ABSOLUTE_TIMEOUT = timedelta(hours=8)


@dataclass(frozen=True, slots=True)
class SessionInfo:
    """Non-secret session metadata safe for API responses."""

    session_id: str
    owner_subject: str
    issued_at: datetime
    last_seen_at: datetime
    idle_expires_at: datetime
    absolute_expires_at: datetime


@dataclass(frozen=True, slots=True)
class IssuedSession:
    """New session metadata and its one-time bearer token."""

    info: SessionInfo
    bearer_token: str


@dataclass(slots=True)
class _StoredSession:
    token_digest: bytes
    info: SessionInfo


class InMemorySessionStore:
    """Issue, look up, refresh, and revoke process-local owner sessions."""

    def __init__(
        self,
        idle_timeout: timedelta = DEFAULT_IDLE_TIMEOUT,
        absolute_timeout: timedelta = DEFAULT_ABSOLUTE_TIMEOUT,
        clock: Callable[[], datetime] | None = None,
        on_session_removed: Callable[[str], None] | None = None,
    ) -> None:
        if idle_timeout <= timedelta(0):
            raise ValueError("idle timeout must be positive")
        if absolute_timeout <= timedelta(0):
            raise ValueError("absolute timeout must be positive")
        if idle_timeout > absolute_timeout:
            raise ValueError("idle timeout must not exceed absolute timeout")
        self._idle_timeout = idle_timeout
        self._absolute_timeout = absolute_timeout
        self._clock = clock or (lambda: datetime.now(UTC))
        self._on_session_removed = on_session_removed
        self._sessions: dict[bytes, _StoredSession] = {}
        self._lock = RLock()

    def create(self) -> IssuedSession:
        """Create a random owner session and return the raw token only once."""
        now = self._now()
        absolute_expiry = now + self._absolute_timeout
        token = secrets.token_urlsafe(32)
        digest = self._digest(token)
        info = SessionInfo(
            session_id=secrets.token_urlsafe(18),
            owner_subject=get_local_owner_principal().subject,
            issued_at=now,
            last_seen_at=now,
            idle_expires_at=min(now + self._idle_timeout, absolute_expiry),
            absolute_expires_at=absolute_expiry,
        )
        with self._lock:
            self._sessions[digest] = _StoredSession(token_digest=digest, info=info)
        return IssuedSession(info=info, bearer_token=token)

    def get(self, bearer_token: str) -> SessionInfo | None:
        """Validate and refresh an active session, or return `None`."""
        if not bearer_token:
            return None
        digest = self._digest(bearer_token)
        now = self._now()
        expired_session_id: str | None = None
        with self._lock:
            stored = self._sessions.get(digest)
            if stored is None:
                return None
            if now >= stored.info.idle_expires_at or now >= stored.info.absolute_expires_at:
                del self._sessions[digest]
                expired_session_id = stored.info.session_id
            else:
                absolute_expiry = stored.info.absolute_expires_at
                stored.info = SessionInfo(
                    session_id=stored.info.session_id,
                    owner_subject=stored.info.owner_subject,
                    issued_at=stored.info.issued_at,
                    last_seen_at=now,
                    idle_expires_at=min(now + self._idle_timeout, absolute_expiry),
                    absolute_expires_at=absolute_expiry,
                )
                return stored.info
        self._notify_session_removed(expired_session_id)
        return None

    def revoke(self, bearer_token: str) -> bool:
        """Invalidate a session. Return whether an active token was found."""
        if not bearer_token:
            return False
        with self._lock:
            stored = self._sessions.pop(self._digest(bearer_token), None)
        if stored is None:
            return False
        self._notify_session_removed(stored.info.session_id)
        return True

    @property
    def active_count(self) -> int:
        """Return the number of stored sessions without exposing session data."""
        with self._lock:
            return len(self._sessions)

    def _now(self) -> datetime:
        value = self._clock()
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("session clock must return a timezone-aware datetime")
        return value.astimezone(UTC)

    def _notify_session_removed(self, session_id: str) -> None:
        if self._on_session_removed is not None:
            self._on_session_removed(session_id)

    @staticmethod
    def _digest(token: str) -> bytes:
        return sha256(token.encode("utf-8")).digest()
