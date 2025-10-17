# Schemas for EmailSend entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class EmailSendCreate(BaseCreateSchema):
    """Schema para crear un emailsend"""
    name: str

class EmailSendUpdate(BaseUpdateSchema):
    """Schema para actualizar un emailsend"""
    name: Optional[str] = None

class EmailSendResponse(BaseResponseSchema):
    """Schema para respuesta de emailsend"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
