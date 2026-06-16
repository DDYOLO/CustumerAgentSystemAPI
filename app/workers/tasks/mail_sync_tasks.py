from app.workers.celery_app import celery_app


@celery_app.task(name="mail_sync_tasks.run")
def run() -> dict[str, str]:
    return {"status": "queued", "task": "mail_sync_tasks"}
