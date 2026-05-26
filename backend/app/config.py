from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str = "questionnaire-system-secret-key-please-change"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_DAYS: int = 7
    DATABASE_URL: str = "sqlite:///./questionnaire.db"


settings = Settings()
