# app/core/config.py
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "QuizBattle API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    DATABASE_URL: str = "postgresql://user:password@db:5432/quizbattle"

    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    REDIS_URL: str = "redis://redis:6379"

    # Durée d'une question en secondes
    QUESTION_TIME_SECONDS: int = 10
    # Points max par question (bonus rapidité)
    MAX_POINTS_PER_QUESTION: int = 100

    class Config:
        env_file = ".env"


settings = Settings()
