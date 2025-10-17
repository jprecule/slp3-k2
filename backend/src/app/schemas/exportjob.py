# Schemas for ExportJob entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class ExportJobCreate(BaseCreateSchema):
    """Schema para crear un exportjob"""
    name: str

class ExportJobUpdate(BaseUpdateSchema):
    """Schema para actualizar un exportjob"""
    name: Optional[str] = None

class ExportJobResponse(BaseResponseSchema):
    """Schema para respuesta de exportjob"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
