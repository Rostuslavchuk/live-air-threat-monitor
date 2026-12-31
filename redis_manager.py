import redis
import redis.asyncio as aioredis
from config import settings

redis_client = redis.Redis.from_url(settings.REDIS_CONNECTION, decode_responses=True)
async_redis_client = aioredis.Redis.from_url(
    settings.REDIS_CONNECTION,
    decode_responses=True,
)
