# Schemas for Lead entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any, Dict
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema, BaseSchema

class LeadCreate(BaseCreateSchema):
    """Schema para crear un lead"""
    company_id: UUID
    campaign_id: Optional[UUID] = None
    landing_id: Optional[UUID] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    captured_data: Optional[Dict[str, Any]] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None

class LeadUpdate(BaseUpdateSchema):
    """Schema para actualizar un lead"""
    company_id: Optional[UUID] = None
    campaign_id: Optional[UUID] = None
    landing_id: Optional[UUID] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    captured_data: Optional[Dict[str, Any]] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None

class LeadResponse(BaseResponseSchema):
    """Schema para respuesta de lead"""
    company_id: UUID
    campaign_id: Optional[UUID] = None
    landing_id: Optional[UUID] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    captured_data: Optional[Dict[str, Any]] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
