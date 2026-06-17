# customer-support-api

Python 3.12 + FastAPI + Pydantic + SQLAlchemy + Celery backend for the AI customer support system.

The backend is intentionally kept on FastAPI because this product is AI-heavy: email analysis, SOP matching, RAG, guardrails, and future LangGraph/LangSmith workflows are all a better fit for the Python ecosystem.

## Environment

```bash
APP_ENV=development
API_PORT=8000
FRONTEND_ORIGIN=http://localhost:3000
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/customer_support
REDIS_URL=redis://localhost:6379/0
JWT_SECRET=local-jwt-secret
MODEL_PROVIDER=deepseek
DEEPSEEK_API_KEY=replace_me
QWEN_API_KEY=replace_me
LANGSMITH_TRACING=false
```

## Local development

```bash
uv sync
docker compose up -d
alembic upgrade head
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
