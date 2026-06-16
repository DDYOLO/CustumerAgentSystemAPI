from app.workers.celery_app import celery_app


@celery_app.task(name="risk_review_tasks.run")
def run() -> dict[str, str]:
    return {"status": "queued", "task": "risk_review_tasks"}
