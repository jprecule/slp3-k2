# Schemas for MetricsDaily entity
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any
from datetime import datetime
import uuid
from uuid import UUID
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class MetricsDailyCreate(BaseCreateSchema):
    """Schema para crear un metricsdaily"""
    name: str

class MetricsDailyUpdate(BaseUpdateSchema):
    """Schema para actualizar un metricsdaily"""
    name: Optional[str] = None

class MetricsDailyResponse(BaseResponseSchema):
    """Schema para respuesta de metricsdaily"""
    id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
