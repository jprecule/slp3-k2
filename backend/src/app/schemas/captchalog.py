# Schemas for CaptchaLog entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class CaptchaLogCreate(BaseCreateSchema):
    """Schema para crear un captchalog"""
    name: str

class CaptchaLogUpdate(BaseUpdateSchema):
    """Schema para actualizar un captchalog"""
    name: Optional[str] = None

class CaptchaLogResponse(BaseResponseSchema):
    """Schema para respuesta de captchalog"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
