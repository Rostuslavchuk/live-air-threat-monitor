from celery_app import celery
from celery.exceptions import Reject

from database import SessionLocal
from models import NewsData
from sqlalchemy.dialects.postgresql import insert

import json
from redis_manager import redis_client

from schemas import parse_message, ChanelMessage


def save_message(data: dict):
    message = parse_message(data)
    with SessionLocal() as db:
        processed_data = message.model_dump(mode="python")
        stmt = (
            insert(NewsData)
            .values(**processed_data)
            .on_conflict_do_nothing(index_elements=["unique_key"])
            .returning(NewsData.id)
        )

        news_id = db.execute(stmt).scalar_one_or_none()
        db.commit()

        if news_id is not None:
            redis_client.publish("news", json.dumps(processed_data))


@celery.task(
    bind=True,
    acks_late=True,
    reject_on_worker_lost=True,
    max_retries=3,
)
def news_queue(self, item: dict):
    try:
        save_message(item)
    except Exception as exc:
        if self.request.retries < self.max_retries:
            raise self.retry(exc=exc, countdown=5)

        raise Reject(exc, requeue=False)
