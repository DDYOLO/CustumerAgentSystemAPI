from app.workers.celery_app import celery_app


@celery_app.task(name="sop_candidate_tasks.run")
def run() -> dict[str, str]:
    return {"status": "queued", "task": "sop_candidate_tasks"}
