"""Cancellation-aware response execution for authenticated HTTP routes."""

import asyncio
from collections.abc import Sequence
from typing import cast

from fastapi import Request

from archie_api.schemas.conversations import ConversationContextMessage
from archie_api.schemas.requests import ResponseRequest
from archie_api.schemas.responses import AssistantResponse


class ClientDisconnected(Exception):
    """Raised after the browser disconnects while local inference is running."""


async def execute_response(
    request: Request,
    payload: ResponseRequest,
    context: Sequence[ConversationContextMessage] = (),
) -> AssistantResponse:
    """Run async inference and cancel it when the request's client disconnects."""
    service = request.app.state.response_service
    async_method = getattr(service, "create_response_async", None)
    if async_method is None:
        if context:
            return await asyncio.to_thread(service.create_response, payload, context=context)
        return await asyncio.to_thread(service.create_response, payload)

    inference_task = asyncio.create_task(async_method(payload, context=context))
    disconnect_task = asyncio.create_task(_wait_for_disconnect(request))
    try:
        done, _ = await asyncio.wait(
            {inference_task, disconnect_task},
            return_when=asyncio.FIRST_COMPLETED,
        )
        if disconnect_task in done:
            inference_task.cancel()
            await asyncio.gather(inference_task, return_exceptions=True)
            raise ClientDisconnected
        return cast(AssistantResponse, inference_task.result())
    finally:
        if not disconnect_task.done():
            disconnect_task.cancel()
        await asyncio.gather(disconnect_task, return_exceptions=True)


async def _wait_for_disconnect(request: Request) -> None:
    while not await request.is_disconnected():
        await asyncio.sleep(0.05)
