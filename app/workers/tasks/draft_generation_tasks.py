from app.workers.celery_app import celery_app


@celery_app.task(name="draft_generation_tasks.run")
def run() -> dict[str, str]:
    return {"status": "queued", "task": "draft_generation_tasks"}
