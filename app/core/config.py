# app/core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Hippufu Async AI Chat"
    API_V1_STR: str = "/api/v1"

    # Doppler 환경변수명과 매칭 (DOPPLER_CONFIG 등에 따라 자동 주입)
    OPENAI_API_KEY: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
