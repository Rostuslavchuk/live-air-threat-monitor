import asyncio
from tasks import news_queue
from news_api import get_news
import hashlib


async def main():
    async for item in get_news():
        raw_key = f"{item.get('channel')}_{item.get('textPlain')}"
        item["unique_key"] = hashlib.sha256(raw_key.encode("utf-8")).hexdigest()
        news_queue.delay(item)


if __name__ == "__main__":
    asyncio.run(main())
