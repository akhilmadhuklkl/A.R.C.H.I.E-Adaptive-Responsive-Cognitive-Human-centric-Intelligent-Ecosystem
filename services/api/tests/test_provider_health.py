"""Tests for the bounded, content-free local provider health probe."""

import asyncio
import json

import pytest
from archie_api import provider_health
from archie_api.config import ApiSettings
from archie_api.provider_health import check_ollama_health


@pytest.mark.anyio
async def test_health_probe_checks_local_model_without_sending_content() -> None:
    request_line = ""
    body = json.dumps({"models": [{"name": "qwen3:0.6b", "model": "qwen3:0.6b"}]}).encode()

    async def reply(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        nonlocal request_line
        request_line = (await reader.readline()).decode().strip()
        while await reader.readline() not in {b"\r\n", b"\n", b""}:
            pass
        writer.write(
            b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
            + f"Content-Length: {len(body)}\r\nConnection: close\r\n\r\n".encode()
            + body
        )
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    server = await asyncio.start_server(reply, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    settings = ApiSettings(
        inference_enabled=True,
        ollama_base_url=f"http://127.0.0.1:{port}",
        _env_file=None,  # pyright: ignore[reportCallIssue]
    )
    try:
        assert await check_ollama_health(settings) == "available"
        assert request_line == "GET /api/tags HTTP/1.1"
    finally:
        server.close()
        await server.wait_closed()


@pytest.mark.anyio
async def test_health_probe_reports_missing_model_without_exposing_model_list() -> None:
    async def reply(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readuntil(b"\r\n\r\n")
        body = b'{"models":[]}'
        writer.write(
            b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n"
            + f"Content-Length: {len(body)}\r\nConnection: close\r\n\r\n".encode()
            + body
        )
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    server = await asyncio.start_server(reply, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    settings = ApiSettings(
        inference_enabled=True,
        ollama_base_url=f"http://127.0.0.1:{port}",
        _env_file=None,  # pyright: ignore[reportCallIssue]
    )
    try:
        assert await check_ollama_health(settings) == "model_unavailable"
    finally:
        server.close()
        await server.wait_closed()


@pytest.mark.anyio
async def test_health_probe_reports_unavailable_on_http_error() -> None:
    async def reply(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        await reader.readuntil(b"\r\n\r\n")
        body = b"unavailable"
        writer.write(
            b"HTTP/1.1 503 Service Unavailable\r\n"
            + f"Content-Length: {len(body)}\r\nConnection: close\r\n\r\n".encode()
            + body
        )
        await writer.drain()
        writer.close()
        await writer.wait_closed()

    server = await asyncio.start_server(reply, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    settings = ApiSettings(
        inference_enabled=True,
        ollama_base_url=f"http://127.0.0.1:{port}",
        _env_file=None,  # pyright: ignore[reportCallIssue]
    )
    try:
        assert await check_ollama_health(settings) == "unavailable"
    finally:
        server.close()
        await server.wait_closed()


def test_disabled_inference_does_not_probe_provider() -> None:
    settings = ApiSettings(inference_enabled=False, _env_file=None)  # pyright: ignore[reportCallIssue]

    assert asyncio.run(check_ollama_health(settings)) == "not_configured"


@pytest.mark.anyio
async def test_health_probe_timeout_returns_unavailable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    request_closed = asyncio.Event()

    async def hold_open(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        try:
            await reader.readuntil(b"\r\n\r\n")
            await reader.read()
        finally:
            request_closed.set()
            writer.close()
            await writer.wait_closed()

    server = await asyncio.start_server(hold_open, "127.0.0.1", 0)
    port = server.sockets[0].getsockname()[1]
    settings = ApiSettings(
        inference_enabled=True,
        ollama_base_url=f"http://127.0.0.1:{port}",
        _env_file=None,  # pyright: ignore[reportCallIssue]
    )
    monkeypatch.setattr(provider_health, "_HEALTH_TIMEOUT_SECONDS", 0.05)
    try:
        assert await check_ollama_health(settings) == "unavailable"
        await asyncio.wait_for(request_closed.wait(), timeout=1)
    finally:
        server.close()
        await server.wait_closed()
