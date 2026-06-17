from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    api_port: int = 8000
    frontend_origin: str = "http://localhost:3000"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000,http://localhost:5173,http://127.0.0.1:5173"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/customer_support"
    redis_url: str = "redis://localhost:6379/0"
    jwt_secret: str = "local-jwt-secret"
    access_token_expire_minutes: int = 60
    refresh_token_expire_days: int = 14
    model_provider: str = "deepseek"
    langsmith_tracing: bool = False


settings = Settings()
