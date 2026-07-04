"""
Application configuration
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "CivicSense AI"
    DEBUG: bool = True
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:3001"]
    
    # Database
    DATABASE_URL: str = "sqlite:///./civicsense.db"
    
    # Azure Configuration
    AZURE_SUBSCRIPTION_ID: str = ""
    AZURE_RESOURCE_GROUP: str = ""
    AZURE_WORKSPACE_NAME: str = ""
    AZURE_AI_FOUNDRY_ENDPOINT: str = ""
    AZURE_KEY_VAULT_URL: str = ""
    
    # Azure ML
    AZURE_ML_ENDPOINT: str = ""
    AZURE_ML_KEY: str = ""
    
    # Azure Cognitive Services
    AZURE_COGNITIVE_SERVICES_KEY: str = ""
    AZURE_COGNITIVE_SERVICES_ENDPOINT: str = ""
    
    # Twitter/X API
    TWITTER_API_KEY: str = ""
    TWITTER_API_SECRET: str = ""
    TWITTER_ACCESS_TOKEN: str = ""
    TWITTER_ACCESS_TOKEN_SECRET: str = ""
    TWITTER_BEARER_TOKEN: str = ""
    
    # WhatsApp
    WHATSAPP_API_KEY: str = ""
    WHATSAPP_PHONE_NUMBER_ID: str = ""
    
    # OpenAI (for explanations)
    OPENAI_API_KEY: str = ""
    
    # Alert Configuration
    ALERT_SMS_ENABLED: bool = False
    ALERT_EMAIL_ENABLED: bool = True
    ALERT_EMAIL_FROM: str = "alerts@civicsense.ai"
    
    # Severity Thresholds
    SEVERITY_CRITICAL_THRESHOLD: float = 0.8
    SEVERITY_HIGH_THRESHOLD: float = 0.6
    SEVERITY_MEDIUM_THRESHOLD: float = 0.4
    
    # Model Configuration
    CLASSIFICATION_MODEL_NAME: str = "complaint-classifier"
    SEVERITY_MODEL_NAME: str = "severity-scorer"
    EMBEDDING_MODEL_NAME: str = "complaint-embeddings"
    
    model_config = {
        "env_file": ".env",
        "case_sensitive": True
    }


settings = Settings()

