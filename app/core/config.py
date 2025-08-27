from pydantic_settings import BaseSettings
import os
from typing import Optional
from functools import lru_cache

class Settings(BaseSettings):
    """Application settings"""
    
    # General settings
    ENVIRONMENT: str = "development"
    
    # Database settings
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/nexa_api"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    # CORS Settings
    CORS_ALLOW_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:8000"]
    CORS_ALLOW_METHODS: list[str] = ["GET", "POST", "PUT", "DELETE"]
    CORS_ALLOW_HEADERS: list[str] = ["Content-Type", "Authorization"]
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

@lru_cache()
def get_settings() -> Settings:
    """
    Returns cached settings instance
    """
    environment = os.getenv("ENVIRONMENT", "development")
    
    # Load proper .env file based on environment
    env_file = f".env.{environment}" if environment != "development" else ".env"
    
    # Check if the file exists, otherwise fall back to .env.example
    if not os.path.isfile(env_file) and environment == "development":
        env_file = ".env.example"
    
    return Settings(_env_file=env_file)
