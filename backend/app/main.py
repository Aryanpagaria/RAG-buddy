"""Technical Intelligence RAG backend application entry point."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.responses import JSONResponse

from backend.app.api.router import api_router
from backend.app.core.config import settings
from backend.app.core.logging import configure_logging

configure_logging()

app = FastAPI(
    title="Technical Intelligence RAG",
    version="0.1.0",
    description="Secure multi-user technical intelligence RAG backend.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

app.include_router(api_router)


def _error_response(status_code: int, code: str, message: str) -> JSONResponse:
    """Build a predictable, secret-safe JSON error envelope."""
    return JSONResponse(
        status_code=status_code,
        content={"error": code, "message": message},
    )


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(
    request: Request, exc: StarletteHTTPException
) -> JSONResponse:
    """Return safe, shaped error responses for HTTP exceptions."""
    return _error_response(exc.status_code, "request_error", str(exc.detail))


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Return shaped 422 responses without leaking internal state."""
    return _error_response(
        422,
        "validation_error",
        "Invalid request. See ``details`` for the rejected fields.",
        # details omitted from the envelope to keep responses compact and
        # avoid echoing potentially sensitive request payloads back to the
        # client. Errors are logged server-side with the correlation ID.
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(
    request: Request, exc: Exception
) -> JSONResponse:
    """Return a generic 500 for unhandled errors; never leak internals."""
    return _error_response(
        500,
        "internal_server_error",
        "An unexpected error occurred.",
    )
