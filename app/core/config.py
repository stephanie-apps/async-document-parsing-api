import os
from pathlib import Path

from pydantic import SecretStr, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class AppSettings(BaseSettings):
    api_name: str = "Agentic Async Document Processing API"
    api_version: str = "v1.0.0"
    api_log_level: str = "INFO"
    allowed_hosts: list[str] = ["*"]
    allowed_origins: list[str] = ["*"]

    postgres_user: str = "postgres"
    postgres_password: SecretStr
    postgres_db: str = "postgres"
    postgres_host: str = "postgres"
    postgres_port: int = 5432

    groq_api_key: SecretStr
    # prompts_dir: DirectoryPath = Field(
    #    default_factory=lambda: BASE_DIR / "features" / "agent" / "v1" / "prompts"
    # )

    @computed_field
    @property
    def async_database_url(self) -> str:
        return f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password.get_secret_value()}@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )


settings = AppSettings()  # type: ignore
os.environ["GROQ_API_KEY"] = settings.groq_api_key.get_secret_value()
