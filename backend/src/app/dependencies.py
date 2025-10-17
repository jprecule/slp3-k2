from sqlalchemy.orm import Session
from .database import SessionLocal

def get_db():
    """Dependencia para obtener sesión de base de datos"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user():
    """Dependencia para obtener usuario actual"""
    # Importar aquí para evitar circular import
    from .core.authorization import get_current_user as get_current_user_auth
    return get_current_user_auth
