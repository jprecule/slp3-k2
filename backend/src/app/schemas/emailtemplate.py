# Schemas for EmailTemplate entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class EmailTemplateCreate(BaseCreateSchema):
    """Schema para crear un emailtemplate"""
    name: str

class EmailTemplateUpdate(BaseUpdateSchema):
    """Schema para actualizar un emailtemplate"""
    name: Optional[str] = None

class EmailTemplateResponse(BaseResponseSchema):
    """Schema para respuesta de emailtemplate"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
