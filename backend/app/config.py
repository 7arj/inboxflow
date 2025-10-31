from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings and configuration."""

    # API Keys
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None

    # Server Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    frontend_url: str = "http://localhost:3000"

    # AI Configuration
    default_model: str = "gpt-4-turbo-preview"
    max_tokens: int = 2000
    temperature: float = 0.7

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
