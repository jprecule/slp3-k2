import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2"
    
    # Security
    SECRET_KEY: str = "your-secret-key-here"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Environment
    ENVIRONMENT: str = "development"
    
    # CORS
    CORS_ORIGINS: str = "http://localhost:3000,http://127.0.0.1:3000,http://192.168.0.100:3000"
    
    # Storage Configuration
    STORAGE_PATH: str = "/app/storage"
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB por archivo
    COMPANY_QUOTA: int = 2 * 1024 * 1024 * 1024  # 2GB por empresa
    ALLOWED_MIME_TYPES: list = [
        "image/jpeg", 
        "image/png", 
        "image/gif", 
        "image/webp",
        "image/svg+xml",
        "application/pdf", 
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/vnd.ms-excel",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "text/plain",
        "text/csv"
    ]
    
    # Template Configuration
    TEMPLATE_BASE_PATH: str = "/app/templates"
    MAX_TEMPLATE_SIZE: int = 5 * 1024 * 1024  # 5MB por plantilla
    ALLOWED_TEMPLATE_TYPES: list = [
        "landing_page",
        "lead_capture", 
        "email"
    ]
    TEMPLATE_VARIABLES_LIMIT: int = 50  # Máximo 50 variables por plantilla
    
    class Config:
        env_file = ".env"
    
    @property
    def cors_origins_list(self) -> list:
        """Convertir CORS_ORIGINS string a lista"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(',')]

settings = Settings()
