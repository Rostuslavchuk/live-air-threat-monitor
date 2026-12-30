import asyncio
import aio_pika
from config import settings


async def handle_failed():
    connection = await aio_pika.connect_robust(settings.RABBITMQ_CONNECTION)

    async with connection:
        channel = await connection.channel()
        queue = await channel.declare_queue(
            "news_dlq_queue",
            durable=True,
        )

        async with queue.iterator() as queue_iter:
            async for message in queue_iter:
                async with message.process():
                    print("MESSAGE RECEIVED!")
                    print("BODY:", message.body.decode(errors="replace"))
                    print("HEADERS:", message.headers)
                    print("CONTENT TYPE:", message.content_type)


if __name__ == "__main__":
    asyncio.run(handle_failed())
