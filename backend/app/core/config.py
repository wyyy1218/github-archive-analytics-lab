import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

_backend_dir = Path(__file__).resolve().parents[2]
_env_file = _backend_dir / ".env"
if _env_file.is_file():
    load_dotenv(_env_file)


class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root@localhost:3306/github_archive_db?charset=utf8mb4",
    )
    DATABASE_URL_LAB: str = os.getenv(
        "DATABASE_URL_LAB",
        "mysql+pymysql://root@localhost:3306/github_lab?charset=utf8mb4",
    )
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24


settings = Settings()
