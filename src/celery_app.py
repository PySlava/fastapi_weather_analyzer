from celery import Celery
from src.config import settings

celery_app = Celery(
    "weather_worker",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_BACKEND_URL,
)

import src.worker
