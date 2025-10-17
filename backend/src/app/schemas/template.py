# Schemas for Template entity

from pydantic import BaseModel, validator
from typing import Optional, List, Any, Dict
from datetime import datetime
import uuid
from uuid import UUID
from enum import Enum
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema


class TemplateType(str, Enum):
    LANDING_PAGE = "landing_page"
    LEAD_CAPTURE = "lead_capture"
    EMAIL = "email"


class TemplateStatus(str, Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class VariableType(str, Enum):
    TEXT = "text"
    IMAGE = "image"
    COLOR = "color"
    URL = "url"


class TemplateVariableCreate(BaseModel):
    """Schema para crear una variable de plantilla"""
    variable_name: str
    variable_type: VariableType
    default_value: Optional[str] = None
    is_required: bool = False
    placeholder: Optional[str] = None


class TemplateVariableUpdate(BaseModel):
    """Schema para actualizar una variable de plantilla"""
    variable_name: Optional[str] = None
    variable_type: Optional[VariableType] = None
    default_value: Optional[str] = None
    is_required: Optional[bool] = None
    placeholder: Optional[str] = None


class TemplateVariableResponse(BaseModel):
    """Schema para respuesta de variable de plantilla"""
    id: UUID
    template_id: UUID
    variable_name: str
    variable_type: VariableType
    default_value: Optional[str]
    is_required: bool
    placeholder: Optional[str]
    created_at: datetime
    updated_at: datetime


class TemplateCreate(BaseCreateSchema):
    """Schema para crear una plantilla"""
    name: str
    description: Optional[str] = None
    template_type: TemplateType = TemplateType.LANDING_PAGE
    html_content: str
    css_content: Optional[str] = None
    js_content: Optional[str] = None
    variables: Optional[Dict[str, Any]] = None
    preview_image: Optional[str] = None
    company_id: UUID
    is_active: bool = True
    status: TemplateStatus = TemplateStatus.DRAFT


class TemplateUpdate(BaseUpdateSchema):
    """Schema para actualizar una plantilla"""
    name: Optional[str] = None
    description: Optional[str] = None
    template_type: Optional[TemplateType] = None
    html_content: Optional[str] = None
    css_content: Optional[str] = None
    js_content: Optional[str] = None
    variables: Optional[Dict[str, Any]] = None
    preview_image: Optional[str] = None
    is_active: Optional[bool] = None
    status: Optional[TemplateStatus] = None


class TemplateResponse(BaseResponseSchema):
    """Schema para respuesta de plantilla"""
    id: UUID
    name: str
    description: Optional[str]
    template_type: TemplateType
    html_content: str
    css_content: Optional[str]
    js_content: Optional[str]
    variables: Optional[Dict[str, Any]]
    preview_image: Optional[str]
    company_id: UUID
    is_active: bool
    status: TemplateStatus
    created_at: datetime
    updated_at: datetime
    template_variables: Optional[List[TemplateVariableResponse]] = []


class TemplateCompileRequest(BaseModel):
    """Schema para compilar plantilla con variables"""
    variables: Dict[str, Any]


class TemplateCompileResponse(BaseModel):
    """Schema para respuesta de compilación"""
    compiled_html: str
    compiled_css: Optional[str]
    compiled_js: Optional[str]
