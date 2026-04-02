from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    TZ: str

    API_ID: int
    API_HASH: str

    BOT_TOKEN: str
    DATABASE_URL: str


env = Settings()

import os
import sys
import time

if sys.platform != "win32":
    os.environ["TZ"] = env.TZ
    time.tzset()

DATA_DIR = os.path.join(os.path.abspath("."), "data")
os.makedirs(DATA_DIR, exist_ok=True)
