# Schemas for LeadEvent entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class LeadEventCreate(BaseCreateSchema):
    """Schema para crear un leadevent"""
    name: str

class LeadEventUpdate(BaseUpdateSchema):
    """Schema para actualizar un leadevent"""
    name: Optional[str] = None

class LeadEventResponse(BaseResponseSchema):
    """Schema para respuesta de leadevent"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
