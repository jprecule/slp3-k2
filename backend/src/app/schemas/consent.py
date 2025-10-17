# Schemas for Consent entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class ConsentCreate(BaseCreateSchema):
    """Schema para crear un consent"""
    name: str

class ConsentUpdate(BaseUpdateSchema):
    """Schema para actualizar un consent"""
    name: Optional[str] = None

class ConsentResponse(BaseResponseSchema):
    """Schema para respuesta de consent"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
