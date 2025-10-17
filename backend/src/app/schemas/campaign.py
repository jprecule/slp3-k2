# Schemas for Campaign entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class CampaignCreate(BaseCreateSchema):
    """Schema para crear una campaña"""
    name: str
    slug: str
    status: Optional[str] = "draft"
    starts_on: Optional[datetime] = None
    ends_on: Optional[datetime] = None
    campaign_metadata: Optional[dict] = None
    company_id: UUID
    landing_ids: Optional[List[UUID]] = []  # IDs de las landing pages a asociar

class CampaignUpdate(BaseUpdateSchema):
    """Schema para actualizar una campaña"""
    name: Optional[str] = None
    slug: Optional[str] = None
    status: Optional[str] = None
    starts_on: Optional[datetime] = None
    ends_on: Optional[datetime] = None
    campaign_metadata: Optional[dict] = None
    company_id: Optional[UUID] = None
    landing_ids: Optional[List[UUID]] = None  # IDs de las landing pages a asociar

class CampaignResponse(BaseResponseSchema):
    """Schema para respuesta de campaña"""
    id: UUID
    name: str
    slug: str
    status: str
    starts_on: Optional[datetime] = None
    ends_on: Optional[datetime] = None
    campaign_metadata: Optional[dict] = None
    company_id: UUID
    landing_ids: Optional[List[UUID]] = []  # IDs de las landing pages asociadas
    created_at: datetime
    updated_at: datetime