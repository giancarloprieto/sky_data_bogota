"""
Application configuration using Pydantic Settings.
Environment variables and AWS Secrets Manager integration.
"""
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings."""

    # API Settings
    PROJECT_NAME: str = "Sky Data Bogota - Environmental Monitoring"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = Field(default="development", env="ENVIRONMENT")

    # AWS Settings
    AWS_REGION: str = Field(default="us-east-1", env="AWS_REGION")
    DB_SECRET_NAME: str = Field(default="sky-data-db-credentials", env="DB_SECRET_NAME")

    # Database Settings (will be populated from Secrets Manager)
    DB_HOST: Optional[str] = None
    DB_PORT: Optional[int] = None
    DB_USER: Optional[str] = None
    DB_PASSWORD: Optional[str] = None
    DB_NAME: Optional[str] = None

    # CORS Settings
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "https://*.amazonaws.com",
    ]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
