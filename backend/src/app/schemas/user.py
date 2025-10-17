# Schemas for User entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class UserCreate(BaseCreateSchema):
    """Schema para crear un usuario"""
    email: str
    password: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    company_id: UUID
    role_id: Optional[UUID] = None

class UserUpdate(BaseUpdateSchema):
    """Schema para actualizar un usuario"""
    email: Optional[str] = None
    password: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    company_id: Optional[UUID] = None
    role_id: Optional[UUID] = None

class UserResponse(BaseResponseSchema):
    """Schema para respuesta de usuario"""
    id: UUID
    email: str
    password_hash: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    company_id: UUID
    role_id: Optional[UUID] = None
    is_active: bool
    is_verified: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime