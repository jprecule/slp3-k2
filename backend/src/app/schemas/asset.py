# Schemas for Asset entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from enum import Enum
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class AssetStatus(str, Enum):
    ACTIVE = "active"
    DELETED = "deleted"
    ARCHIVED = "archived"

class AssetCreate(BaseCreateSchema):
    """Schema para crear un asset"""
    name: str
    file_path: str
    file_type: str
    company_id: UUID
    status: Optional[AssetStatus] = AssetStatus.ACTIVE

class AssetUpdate(BaseUpdateSchema):
    """Schema para actualizar un asset"""
    name: Optional[str] = None
    file_path: Optional[str] = None
    file_type: Optional[str] = None
    company_id: Optional[UUID] = None
    status: Optional[AssetStatus] = None

class AssetResponse(BaseResponseSchema):
    """Schema para respuesta de asset"""
    id: UUID
    name: str
    file_path: str
    file_type: str
    company_id: UUID
    status: AssetStatus
    created_at: datetime
    updated_at: datetime