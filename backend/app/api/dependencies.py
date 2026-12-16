"""FastAPI dependency injection: settings and correlation ID."""

from typing import Annotated

from fastapi import Depends, Request

from backend.app.core.config import Settings, get_settings
from backend.app.core.logging import set_correlation_id


async def get_request_correlation_id(request: Request) -> str:
    cid = request.headers.get("X-Request-ID")
    return set_correlation_id(cid)


CorrelationId = Annotated[str, Depends(get_request_correlation_id)]
AppSettings = Annotated[Settings, Depends(lambda: get_settings())]
