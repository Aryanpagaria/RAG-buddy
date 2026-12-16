"""Application configuration loaded from environment variables."""

from functools import lru_cache
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_env: str = Field(default="development")
    app_host: str = Field(default="127.0.0.1")
    app_port: int = Field(default=8000)

    database_url: str = Field(default="postgresql+psycopg2://raguser:ragpass@localhost:5432/ragdb")
    redis_url: str = Field(default="redis://localhost:6379/0")

    secret_key: str = Field(default="dev-only-change-me")
    jwt_secret_key: str = Field(default="dev-only-change-me")

    max_upload_size_mb: int = Field(default=25)
    allowed_url_schemes: str = Field(default="http,https")
    request_timeout_seconds: int = Field(default=30)

    cors_origins: str = Field(default="http://localhost:5173")

    embedding_provider: str = Field(default="openai-compatible")
    embedding_api_key: str = Field(default="")
    embedding_model: str = Field(default="")
    embedding_base_url: str = Field(default="")

    chat_model_provider: str = Field(default="openai-compatible")
    chat_api_key: str = Field(default="")
    chat_model: str = Field(default="")
    chat_base_url: str = Field(default="")

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore",
    }

    @property
    def cors_origins_list(self) -> List[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]

    @property
    def allowed_url_schemes_list(self) -> List[str]:
        return [s.strip().lower() for s in self.allowed_url_schemes.split(",") if s.strip()]

    def validate_configuration(self) -> None:
        """Validate configuration and raise :class:`ValueError` on unsafe values.

        Called at application startup. Fails fast with actionable,
        secret-safe errors so misconfiguration is visible before requests
        are served. Never logs or returns secret values.
        """
        if self.app_env != "development":
            if self.secret_key == "dev-only-change-me" or not self.secret_key:
                raise ValueError(
                    "SECRET_KEY must be set to a non-default value when "
                    "APP_ENV is not development"
                )
            if self.jwt_secret_key == "dev-only-change-me" or not self.jwt_secret_key:
                raise ValueError(
                    "JWT_SECRET_KEY must be set to a non-default value when "
                    "APP_ENV is not development"
                )
        if not self.database_url:
            raise ValueError("DATABASE_URL must be configured")
        if not self.database_url.startswith(("postgresql+", "postgresql://")):
            raise ValueError(
                "DATABASE_URL must use the postgresql or postgresql+ driver scheme"
            )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
settings.validate_configuration()
