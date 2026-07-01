"""D9 Forward Engineer — Dependencies."""
from __future__ import annotations
from typing import AsyncGenerator
from fastapi import Request

async def get_request_id(request: Request) -> str:
    return getattr(request.state, "request_id", "unknown")

async def get_db() -> AsyncGenerator[None, None]:
    yield None
