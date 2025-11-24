from celery import Celery

celery_app = Celery(
    "job_scheduler",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/1"
)

celery_app.autodiscover_tasks(["celery_worker.tasks"])
