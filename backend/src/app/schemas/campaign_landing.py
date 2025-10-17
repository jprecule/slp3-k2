# Schemas for CampaignLanding entity
# Tabla intermedia para relación muchos-a-muchos entre Campaign y Landing

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class CampaignLandingCreate(BaseCreateSchema):
    """Schema para crear relación campaña-landing"""
    campaign_id: UUID
    landing_id: UUID

class CampaignLandingUpdate(BaseUpdateSchema):
    """Schema para actualizar relación campaña-landing"""
    campaign_id: Optional[UUID] = None
    landing_id: Optional[UUID] = None

class CampaignLandingResponse(BaseResponseSchema):
    """Schema para respuesta de relación campaña-landing"""
    id: UUID
    campaign_id: UUID
    landing_id: UUID
    created_at: datetime
