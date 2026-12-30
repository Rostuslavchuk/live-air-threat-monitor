from celery import Celery
from kombu.entity import Queue
from config import settings


celery = Celery(
    "news_data",
    broker=settings.RABBITMQ_CONNECTION,
    include=["tasks"],
)

celery.conf.update(
    task_queues=(
        Queue(
            "news_queue",
            exchange="",
            routing_key="news_queue",
            durable=True,
            queue_arguments={
                "x-dead-letter-exchange": "",
                "x-dead-letter-routing-key": "news_dlq_queue",
            },
        ),
        Queue(
            "news_dlq_queue",
            exchange="",
            routing_key="news_dlq_queue",
            durable=True,
        ),
    ),
    task_routes={
        "tasks.process_news": {"queue": "news_queue"},
    },
    task_default_queue="news_queue",
    task_default_delivery_mode="persistent",
)
