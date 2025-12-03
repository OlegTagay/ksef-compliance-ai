import os
from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field
from dotenv import load_dotenv


# 1. Load global .env
ROOT_ENV = Path(__file__).resolve().parent.parent / ".env"
if ROOT_ENV.exists():
    load_dotenv(ROOT_ENV)


# 2. Determine active profile
ACTIVE_PROFILE = os.getenv("ACTIVE_PROFILE", "testowa")


# 3. Load profile-specific environment file
PROFILE_ENV = Path(__file__).resolve().parent.parent / "config/resources/" / f"{ACTIVE_PROFILE}.env"
if PROFILE_ENV.exists():
    load_dotenv(PROFILE_ENV)
else:
    raise FileNotFoundError(f"Profile '{ACTIVE_PROFILE}' not found: {PROFILE_ENV}")


# 4. Pydantic settings model (now using pydantic-settings package)
class Settings(BaseSettings):
    active_profile: str = ACTIVE_PROFILE
    ksef_url: str = Field(..., env="KSEF_URL")
    ksef_api: str = Field(..., env="KSEF_API")
    ksef_token: str | None = Field(None, env="KSEF_TOKEN")

    class Config:
        env_file_encoding = 'utf-8'


settings = Settings()