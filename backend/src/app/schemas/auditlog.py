# Schemas for AuditLog entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class AuditLogCreate(BaseCreateSchema):
    """Schema para crear un auditlog"""
    name: str

class AuditLogUpdate(BaseUpdateSchema):
    """Schema para actualizar un auditlog"""
    name: Optional[str] = None

class AuditLogResponse(BaseResponseSchema):
    """Schema para respuesta de auditlog"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
