from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "customer_support_worker",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=[
        "app.workers.tasks.mail_sync_tasks",
        "app.workers.tasks.email_analysis_tasks",
        "app.workers.tasks.draft_generation_tasks",
        "app.workers.tasks.risk_review_tasks",
        "app.workers.tasks.sop_candidate_tasks",
        "app.workers.tasks.metrics_tasks",
    ],
)

celery_app.conf.timezone = "Asia/Shanghai"
