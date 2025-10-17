# Schemas for LandingField entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class LandingFieldCreate(BaseCreateSchema):
    """Schema para crear un landingfield"""
    name: str

class LandingFieldUpdate(BaseUpdateSchema):
    """Schema para actualizar un landingfield"""
    name: Optional[str] = None

class LandingFieldResponse(BaseResponseSchema):
    """Schema para respuesta de landingfield"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
