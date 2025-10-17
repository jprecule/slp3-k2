# Schemas for LandingAsset entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class LandingAssetCreate(BaseCreateSchema):
    """Schema para crear un landingasset"""
    name: str

class LandingAssetUpdate(BaseUpdateSchema):
    """Schema para actualizar un landingasset"""
    name: Optional[str] = None

class LandingAssetResponse(BaseResponseSchema):
    """Schema para respuesta de landingasset"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
