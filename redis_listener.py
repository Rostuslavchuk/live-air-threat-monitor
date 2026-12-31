from redis_manager import async_redis_client
from websocket_manager import manager


async def listen_news():
    pubsub = async_redis_client.pubsub()
    await pubsub.subscribe("news")

    try:
        async for message in pubsub.listen():
            if message["type"] == "message":
                await manager.broadcast(message["data"])
    finally:
        await pubsub.unsubscribe("news")
        await pubsub.aclose()
