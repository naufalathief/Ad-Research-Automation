"""Application configuration loaded from environment variables and .env."""

from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True, slots=True)
class Settings:
    """Runtime settings for the application."""

    app_name: str = os.getenv("APP_NAME", "Ad Research Automation")
    app_env: str = os.getenv("APP_ENV", "development")


settings = Settings()
