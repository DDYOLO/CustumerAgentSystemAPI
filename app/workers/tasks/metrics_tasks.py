from app.workers.celery_app import celery_app


@celery_app.task(name="metrics_tasks.run")
def run() -> dict[str, str]:
    return {"status": "queued", "task": "metrics_tasks"}
