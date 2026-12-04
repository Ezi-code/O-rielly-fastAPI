"""Project settings and configuration."""

from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Project settings."""

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False
    )

    # Database configuration
    DATABASE_USER: str = "postgres"
    DATABASE_PASSWORD: str = "admin"
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "fastapi"
    DATABASE_URL: Optional[str] = None

    @property
    def database_url_sync(self) -> str:
        """Synchronous database URL."""
        if self.DATABASE_URL:
            # Convert async URL to sync if needed
            return self.DATABASE_URL.replace(
                "postgresql+asyncpg://", "postgresql://"
            ).replace("postgresql+psycopg://", "postgresql://")
        return f"postgresql://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}"

    @property
    def db_url(self) -> str:
        """Database URL (alias for backward compatibility)."""
        return self.database_url_sync

    # Security configuration
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30


settings = Settings()
