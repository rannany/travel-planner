"""Request logging and error handling middleware."""

import time
import uuid

from fastapi import Request, Response
from fastapi.responses import JSONResponse
from loguru import logger
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        request_id = str(uuid.uuid4())[:8]
        start = time.perf_counter()

        with logger.contextualize(request_id=request_id):
            logger.info("{method} {path}", method=request.method, path=request.url.path)

            try:
                response = await call_next(request)
            except Exception as exc:
                elapsed = time.perf_counter() - start
                logger.exception(
                    "Unhandled error on {method} {path} ({elapsed:.3f}s)",
                    method=request.method,
                    path=request.url.path,
                    elapsed=elapsed,
                )
                return JSONResponse(
                    status_code=500,
                    content={"detail": "Internal server error"},
                )

            elapsed = time.perf_counter() - start
            log = logger.info if response.status_code < 400 else logger.warning
            if response.status_code >= 500:
                log = logger.error

            log(
                "{method} {path} → {status} ({elapsed:.3f}s)",
                method=request.method,
                path=request.url.path,
                status=response.status_code,
                elapsed=elapsed,
            )

            return response
