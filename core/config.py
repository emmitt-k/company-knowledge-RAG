from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # OpenAI Configuration
    openai_api_key: str
    openai_model_name: str = "gpt-3.5-turbo"
    
    # Pinecone Configuration
    pinecone_api_key: str
    pinecone_environment: str
    pinecone_index_name: str = "company-knowledge-rag"
    
    # Slack Configuration
    slack_bot_token: str
    slack_signing_secret: str
    
    # Application Settings
    environment: str = "development"
    log_level: str = "INFO"
    max_file_size: int = 10485760  # 10MB
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()