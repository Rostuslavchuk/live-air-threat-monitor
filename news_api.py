import asyncio
from httpx import AsyncClient, HTTPError


async def get_news():
    try:
        async with AsyncClient() as client:
            while True:
                response = await client.get(
                    url="https://api.dimap.live/api/news",
                    headers={
                        "accept": "*/*",
                        "origin": "https://dimap.live",
                        "referer": "https://dimap.live/",
                        "cache-control": "no-cache",
                        "pragma": "no-cache",
                    },
                    timeout=10,
                )
                response.raise_for_status()
                data = response.json()
                for news in data:
                    yield news

                await asyncio.sleep(1)

    except HTTPError as e:
        print(f"Live fetch error: {e}")
