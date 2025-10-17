# Schemas for Landing entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class LandingCreate(BaseCreateSchema):
    """Schema para crear una landing page"""
    name: str
    slug: str
    status: Optional[str] = "draft"
    html_content: Optional[str] = None
    css_content: Optional[str] = None
    js_content: Optional[str] = None
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    og_title: Optional[str] = None
    og_description: Optional[str] = None
    og_image: Optional[str] = None
    twitter_title: Optional[str] = None
    twitter_description: Optional[str] = None
    twitter_image: Optional[str] = None
    company_id: UUID
    # campaign_id removido - ahora se maneja a través de CampaignLanding

class LandingUpdate(BaseUpdateSchema):
    """Schema para actualizar una landing page"""
    name: Optional[str] = None
    slug: Optional[str] = None
    status: Optional[str] = None
    html_content: Optional[str] = None
    css_content: Optional[str] = None
    js_content: Optional[str] = None
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    og_title: Optional[str] = None
    og_description: Optional[str] = None
    og_image: Optional[str] = None
    twitter_title: Optional[str] = None
    twitter_description: Optional[str] = None
    twitter_image: Optional[str] = None
    company_id: Optional[UUID] = None
    # campaign_id removido - ahora se maneja a través de CampaignLanding

class LandingResponse(BaseResponseSchema):
    """Schema para respuesta de landing page"""
    id: UUID
    name: str
    slug: str
    status: str
    html_content: Optional[str] = None
    css_content: Optional[str] = None
    js_content: Optional[str] = None
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    og_title: Optional[str] = None
    og_description: Optional[str] = None
    og_image: Optional[str] = None
    twitter_title: Optional[str] = None
    twitter_description: Optional[str] = None
    twitter_image: Optional[str] = None
    company_id: UUID
    campaign_ids: Optional[List[UUID]] = []  # IDs de las campañas asociadas
    created_at: datetime
    updated_at: datetime