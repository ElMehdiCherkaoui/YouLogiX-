from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "YouExpress API"
    DATABASE_URL: str = (
        "postgresql+psycopg://youexpress_user:youexpress_pass@localhost:5432/youexpress_db"
    )
    LLM_API_URL: str = "https://api.groq.com/openai/v1/chat/completions"
    LLM_API_KEY: str = ""
    LLM_MODEL: str = "llama-3.1-8b-instant"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()