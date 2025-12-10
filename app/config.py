from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore")

    DB_NAME: str

    @property
    def db_url(self) -> str:
        return f"sqlite+aiosqlite:///{self.DB_NAME}"


settings = Settings()
