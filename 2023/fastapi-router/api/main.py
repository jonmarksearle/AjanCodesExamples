from __future__ import annotations
from typing import Callable, cast

from fastapi import FastAPI, APIRouter, Request
from routers.items import router as items_router
from routers.automations import router as automations_router
from routers.limiter import limiter
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from starlette.responses import Response


# @asynccontextmanager
# async def lifespan(_: FastAPI):
#     yield

test_router = APIRouter()


app = FastAPI()  # FastAPI(lifespan=lifespan)


@test_router.get("/posts")
async def posts() -> dict[str, str]:
    return {"posts": "test"}


app.include_router(items_router)
app.include_router(automations_router)
app.include_router(test_router)

app.state.limiter = limiter

RateLimitHandler = Callable[[Request, Exception], Response]
rate_limit_handler = cast(RateLimitHandler, _rate_limit_exceeded_handler)

app.add_exception_handler(RateLimitExceeded, rate_limit_handler)


@app.get("/")
def read_root() -> str:
    return "Server is running."
