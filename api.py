import asyncio
from fastapi import Depends, FastAPI, WebSocket, WebSocketDisconnect
from contextlib import asynccontextmanager
from redis_listener import listen_news
from websocket_manager import manager
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import NewsData
from schemas import ModelResponse
from sqlalchemy import select
from fastapi.responses import FileResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(listen_news())
    yield
    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        pass


app = FastAPI(lifespan=lifespan)


@app.websocket("/ws/news")
async def websocket_news(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:
        manager.disconnect(websocket)


@app.get("/all/news", status_code=200, response_model=list[ModelResponse])
async def get_all_news(db: AsyncSession = Depends(get_db)):
    query = select(NewsData)
    result = await db.execute(query)
    news = result.scalars().all()
    return news


@app.get("/monitor", include_in_schema=False)
async def monitor():
    return FileResponse("monitor.html")
