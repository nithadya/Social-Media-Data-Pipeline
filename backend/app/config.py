from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql+asyncpg://talkwatch:talkwatch123@localhost:5432/talkwatch_db"

    # JWT
    JWT_SECRET_KEY: str = "change-this-secret-key"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 1440  # 24 hours

    # Apify
    APIFY_API_TOKEN: str = ""

    # LLM
    GEMINI_API_KEY: str = ""
    GROQ_API_KEY: str = ""

    # Ngrok
    NGROK_AUTH_TOKEN: str = ""
    USE_NGROK: bool = False

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
