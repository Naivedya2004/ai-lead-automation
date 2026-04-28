from celery import Celery
from app.core.config import REDIS_URL

celery = Celery(
    "worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)

celery.conf.task_routes = {
    "app.worker.tasks.*": {"queue": "default"}
}