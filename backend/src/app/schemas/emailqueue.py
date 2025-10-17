# Schemas for EmailQueue entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class EmailQueueCreate(BaseCreateSchema):
    """Schema para crear un emailqueue"""
    name: str

class EmailQueueUpdate(BaseUpdateSchema):
    """Schema para actualizar un emailqueue"""
    name: Optional[str] = None

class EmailQueueResponse(BaseResponseSchema):
    """Schema para respuesta de emailqueue"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
