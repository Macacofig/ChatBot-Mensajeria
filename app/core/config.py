from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr
from typing import Literal

class Settings(BaseSettings):
    PROJECT_NAME: str = "Annie Atai AI Conversational Motor"
    VERSION: str = "1.0.0"
    ENVIRONMENT: Literal["development", "staging", "production"] = "development"
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    MYSQL_DATABASE_URI: str 
    
    # Ejemplo: redis://localhost:6379/0
    REDIS_URI: str 
    
    # Ejemplo: amqp://guest:guest@localhost:5672//
    RABBITMQ_URI: str 

    META_API_VERSION: str = "v19.0"
    WHATSAPP_PHONE_NUMBER_ID: str
    WHATSAPP_BUSINESS_ACCOUNT_ID: str
    WHATSAPP_ACCESS_TOKEN: SecretStr 
    WHATSAPP_VERIFY_TOKEN: SecretStr 

    GEMINI_API_KEY: SecretStr 
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore" 
    )

settings = Settings()
