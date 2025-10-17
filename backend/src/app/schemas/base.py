# Base schemas

from uuid import UUID
# Generated from data-model.json

from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid

class BaseSchema(BaseModel):
    """Schema base con configuración común"""
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            uuid.UUID: lambda v: str(v)
        }

class BaseCreateSchema(BaseSchema):
    """Schema base para creación"""
    pass

class BaseUpdateSchema(BaseSchema):
    """Schema base para actualización"""
    pass

class BaseResponseSchema(BaseSchema):
    """Schema base para respuesta"""
    id: UUID
    created_at: datetime
    updated_at: datetime