"""
Loads environment settings(DB URL, JWT secret key, debug mode) from .env file and makes them available throughout the app.
"""
from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    DEBUG: bool = False

    class Config:
        env_file = ".env"

settings = Settings()