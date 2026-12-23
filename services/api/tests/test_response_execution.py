"""Tests for request disconnect propagation to the async response service."""

import asyncio
from collections.abc import Sequence

import pytest
from archie_api.routes.response_execution import ClientDisconnected, execute_response
from archie_api.schemas.conversations import ConversationContextMessage
from archie_api.schemas.requests import ResponseRequest
from fastapi import FastAPI
from starlette.requests import Request


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.mark.anyio
async def test_client_disconnect_cancels_async_response_service() -> None:
    app = FastAPI()
    started = asyncio.Event()
    cancelled = asyncio.Event()
    disconnect_message: asyncio.Queue[dict[str, str]] = asyncio.Queue()

    class BlockingService:
        async def create_response_async(
            self,
            _payload: ResponseRequest,
            context: Sequence[ConversationContextMessage] = (),
        ) -> None:
            del context
            started.set()
            try:
                await asyncio.Future()
            except asyncio.CancelledError:
                cancelled.set()
                raise

    app.state.response_service = BlockingService()

    async def receive() -> dict[str, str]:
        return await disconnect_message.get()

    request = Request(
        {"type": "http", "method": "POST", "path": "/", "app": app},
        receive,
    )
    task = asyncio.create_task(
        execute_response(
            request,
            ResponseRequest(prompt="synthetic", route_mode="offline_local", stream=False),
        )
    )
    await asyncio.wait_for(started.wait(), timeout=1)
    await disconnect_message.put({"type": "http.disconnect"})

    with pytest.raises(ClientDisconnected):
        await asyncio.wait_for(task, timeout=1)
    assert cancelled.is_set()
