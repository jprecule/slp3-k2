# Schemas for Company entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class CompanyCreate(BaseCreateSchema):
    """Schema para crear una empresa"""
    name: str
    slug: str
    status: Optional[str] = "active"
    storage_quota: Optional[int] = 2147483648  # 2GB por defecto

class CompanyUpdate(BaseUpdateSchema):
    """Schema para actualizar una empresa"""
    name: Optional[str] = None
    slug: Optional[str] = None
    status: Optional[str] = None
    storage_quota: Optional[int] = None

class CompanyResponse(BaseResponseSchema):
    """Schema para respuesta de empresa"""
    id: UUID
    name: str
    slug: str
    status: str
    storage_quota: Optional[int] = 2147483648  # Temporal: hacer opcional por problema de caché SQLAlchemy
    created_at: datetime
    updated_at: datetime