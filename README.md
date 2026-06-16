# customer-support-api

Python 3.12 + FastAPI + SQLAlchemy + Celery backend for the AI customer support system.

## Local development

```bash
uv sync
docker compose up -d
alembic upgrade head
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
