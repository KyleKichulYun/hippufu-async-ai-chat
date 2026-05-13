# app/core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Hippufu Async AI Chat"
    API_V1_STR: str = "/api/v1"
    
    # OpenAI 설정 (실제 키는 .env에 저장)
    OPENAI_API_KEY: str = "your-key-here"
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
