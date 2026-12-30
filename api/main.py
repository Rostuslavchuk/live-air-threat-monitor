from pathlib import Path

from fastapi import Depends, FastAPI, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from database import SessionLocal
from models import NewsData

app = FastAPI(title="Live Air Threat Monitor", docs_url="/docs", redoc_url=None)

STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}


@app.get("/api/news")
def get_news(
    limit: int = Query(default=50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    rows = db.scalars(
        select(NewsData).order_by(NewsData.id.desc()).limit(limit)
    ).all()

    return {
        "items": [
            {
                "id": row.id,
                "regions": row.regions,
                "notification_types": row.notification_types,
                "message": row.message,
            }
            for row in rows
        ]
    }
