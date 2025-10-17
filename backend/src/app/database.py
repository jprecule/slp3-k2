"""
Configuración de base de datos para SLP3-K2
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "postgresql://slp3_user:slp3_password@localhost:5432/slp3_k2"
    secret_key: str = "your-secret-key-here"
    environment: str = "development"
    cors_origins: str = "http://localhost:3001"
    
    class Config:
        env_file = ".env"

settings = Settings()

# Crear engine de SQLAlchemy
engine = create_engine(
    settings.database_url,
    echo=settings.environment == "development",
    pool_pre_ping=True,
    pool_recycle=300
)

# Crear sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos
Base = declarative_base()

# Dependency para obtener sesión de BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Función para obtener URL de base de datos
def get_database_url():
    return settings.database_url
