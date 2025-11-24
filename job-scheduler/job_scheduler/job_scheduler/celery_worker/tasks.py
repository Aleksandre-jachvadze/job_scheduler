from celery import shared_task
from app.models import TaskModel
import time

@shared_task(name="tasks.send_email", bind=True, max_retries=3)
def send_email(self, task_id, payload):
    try:
        TaskModel.update_status(task_id, "running")
        TaskModel.add_log(task_id, "Sending email...")
        time.sleep(3)
        TaskModel.update_status(task_id, "completed")
        TaskModel.add_log(task_id, "Email sent!")
    except Exception as e:
        TaskModel.update_status(task_id, "failed")
        TaskModel.add_log(task_id, f"Error: {str(e)}")
        raise self.retry(exc=e, countdown=5)

@shared_task(name="tasks.cron_cleanup")
def cron_cleanup():
    print("Cron cleanup running...")
