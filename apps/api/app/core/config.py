from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file="../../.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: str = "development"
    app_secret_key: str = "dev-secret-key-change-in-production"
    encryption_key: str = ""
    cors_origins: list[str] = ["http://localhost:3000"]

    database_url: str = "postgresql+asyncpg://querymind:querymind@localhost:5432/querymind"
    redis_url: str = "redis://localhost:6379/0"

    openai_api_key: str = ""
    openai_chat_model: str = "gpt-4o"
    openai_embedding_model: str = "text-embedding-3-small"

    max_agent_iterations: int = 8
    max_sql_retries: int = 2
    query_timeout_ms: int = 10000
    max_result_rows: int = 500


settings = Settings()
