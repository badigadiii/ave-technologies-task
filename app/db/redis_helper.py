from redis import asyncio as aioredis
from typing import Annotated

from fastapi import Depends

from app.config import settings


async def get_redis() -> aioredis.Redis:
    redis = aioredis.from_url(
        settings.REDIS_URL,
        encoding="utf-8",
        decode_responses=True,
    )
    return redis


RedisDep = Annotated[aioredis.Redis, Depends(get_redis)]
