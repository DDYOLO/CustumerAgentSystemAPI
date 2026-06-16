from app.workers.celery_app import celery_app


@celery_app.task(name="email_analysis_tasks.run")
def run() -> dict[str, str]:
    return {"status": "queued", "task": "email_analysis_tasks"}
