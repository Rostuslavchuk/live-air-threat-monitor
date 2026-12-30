from celery_app import celery
from celery.exceptions import Reject
from pydantic import ConfigDict, Field, BaseModel

from database import SessionLocal
from models import NewsData
from sqlalchemy.dialects.postgresql import insert


class ChanelMessage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    unique_key: str
    regions: list[str]
    notification_types: list[str] = Field(validation_alias="notificationTypes")
    message: str = Field(alias="textPlain")


def parse_message(data: dict) -> ChanelMessage:
    return ChanelMessage.model_validate(data)


def save_message(data: dict):
    message = parse_message(data)
    with SessionLocal() as db:
        processed_data = message.model_dump(mode="python")
        stmt = (
            insert(NewsData)
            .values(**processed_data)
            .on_conflict_do_nothing(index_elements=["unique_key"])
        )

        db.execute(stmt)
        db.commit()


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
