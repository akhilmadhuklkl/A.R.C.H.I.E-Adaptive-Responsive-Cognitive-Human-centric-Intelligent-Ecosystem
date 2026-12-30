"""Tests for process-local application sessions."""

from datetime import UTC, datetime, timedelta

import pytest
from archie_api.sessions import InMemorySessionStore


def test_session_token_is_random_and_store_keeps_only_digest() -> None:
    store = InMemorySessionStore()

    issued = store.create()

    assert len(issued.bearer_token) >= 40
    assert issued.info.owner_subject == "local-owner"
    assert issued.bearer_token not in str(store._sessions)  # pyright: ignore[reportPrivateUsage]
    active = store.get(issued.bearer_token)
    assert active is not None
    assert active.session_id == issued.info.session_id
    assert active.owner_subject == issued.info.owner_subject


def test_session_refreshes_idle_expiry_but_keeps_absolute_expiry() -> None:
    now = [datetime(2026, 12, 22, tzinfo=UTC)]
    store = InMemorySessionStore(
        idle_timeout=timedelta(minutes=10),
        absolute_timeout=timedelta(hours=1),
        clock=lambda: now[0],
    )
    issued = store.create()
    now[0] += timedelta(minutes=5)

    refreshed = store.get(issued.bearer_token)

    assert refreshed is not None
    assert refreshed.last_seen_at == now[0]
    assert refreshed.idle_expires_at == now[0] + timedelta(minutes=10)
    assert refreshed.absolute_expires_at == issued.info.absolute_expires_at


def test_session_expires_after_idle_timeout() -> None:
    now = [datetime(2026, 12, 22, tzinfo=UTC)]
    removed_sessions: list[str] = []
    store = InMemorySessionStore(
        idle_timeout=timedelta(minutes=5),
        absolute_timeout=timedelta(hours=1),
        clock=lambda: now[0],
        on_session_removed=removed_sessions.append,
    )
    issued = store.create()
    now[0] += timedelta(minutes=5)

    assert store.get(issued.bearer_token) is None
    assert store.active_count == 0
    assert removed_sessions == [issued.info.session_id]


def test_session_expires_at_absolute_lifetime_even_when_refreshed() -> None:
    now = [datetime(2026, 12, 22, tzinfo=UTC)]
    removed_sessions: list[str] = []
    store = InMemorySessionStore(
        idle_timeout=timedelta(minutes=10),
        absolute_timeout=timedelta(minutes=15),
        clock=lambda: now[0],
        on_session_removed=removed_sessions.append,
    )
    issued = store.create()
    now[0] += timedelta(minutes=9)
    assert store.get(issued.bearer_token) is not None
    now[0] += timedelta(minutes=6)

    assert store.get(issued.bearer_token) is None
    assert removed_sessions == [issued.info.session_id]


def test_session_can_be_revoked_and_cannot_be_reused() -> None:
    removed_sessions: list[str] = []
    store = InMemorySessionStore(on_session_removed=removed_sessions.append)
    issued = store.create()

    assert store.revoke(issued.bearer_token) is True
    assert store.get(issued.bearer_token) is None
    assert store.revoke(issued.bearer_token) is False
    assert removed_sessions == [issued.info.session_id]


def test_session_is_lost_when_process_store_is_recreated() -> None:
    issued = InMemorySessionStore().create()
    restarted_store = InMemorySessionStore()

    assert restarted_store.get(issued.bearer_token) is None


def test_invalid_session_timeouts_are_rejected() -> None:
    with pytest.raises(ValueError):
        InMemorySessionStore(idle_timeout=timedelta(0))
    with pytest.raises(ValueError):
        InMemorySessionStore(
            idle_timeout=timedelta(hours=2),
            absolute_timeout=timedelta(hours=1),
        )
