"""
Base router para endpoints comunes
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

def create_base_router(prefix: str, tags: list):
    """Crear router base con configuración común"""
    return APIRouter(
        prefix=prefix,
        tags=tags,
        responses={404: {"description": "Not found"}},
    )

def get_service(service_class, db: Session):
    """Obtener instancia del servicio"""
    return service_class(db)
