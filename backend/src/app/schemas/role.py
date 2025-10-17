# Schemas for Role entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any, Union
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class RoleCreate(BaseCreateSchema):
    """Schema para crear un rol"""
    company_id: UUID
    name: str
    slug: str
    description: Optional[str] = None
    permissions: Optional[Union[dict, List[str]]] = None

class RoleUpdate(BaseUpdateSchema):
    """Schema para actualizar un rol"""
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    permissions: Optional[Union[dict, List[str]]] = None

class RoleResponse(BaseResponseSchema):
    """Schema para respuesta de rol"""
    id: UUID
    company_id: UUID
    name: str
    slug: str
    description: Optional[str] = None
    permissions: Optional[Union[dict, List[str]]] = None
    created_at: datetime
    updated_at: datetime