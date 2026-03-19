from collections.abc import Awaitable, Callable

import structlog
from fastapi import Request, Response

#comments: привязывает request_id ко всем логам внутри запроса. Крутая фишка
# Ещё можно привязать дополнительные параметры
# bound_contextvars(
#     request_id=...,
#     path=...,
#     method=...
# )
async def structlog_bind_middleware(
    request: Request,
    call_next: Callable[[Request], Awaitable[Response]],
) -> Response:
    with structlog.contextvars.bound_contextvars(request_id=str(request.state.request_id)):
        return await call_next(request)
