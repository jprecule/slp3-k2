from sqlalchemy import Column, String, Integer, Boolean, DateTime, Text, JSON, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum
from .base import Base


class TemplateType(enum.Enum):
    LANDING_PAGE = "landing_page"
    LEAD_CAPTURE = "lead_capture"
    EMAIL = "email"


class TemplateStatus(enum.Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class Template(Base):
    __tablename__ = "templates"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)
    campaign_id = Column(UUID(as_uuid=True), ForeignKey("campaigns.id"), nullable=True)
    landing_id = Column(UUID(as_uuid=True), ForeignKey("landings.id"), nullable=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    template_type = Column(Enum(TemplateType), nullable=False, default=TemplateType.LANDING_PAGE)
    html_content = Column(Text, nullable=False)
    css_content = Column(Text, nullable=True)
    js_content = Column(Text, nullable=True)
    variables = Column(JSON, nullable=True)  # Variables personalizables
    preview_image = Column(String(500), nullable=True)  # Path a imagen de preview
    is_active = Column(Boolean, nullable=False, default=True)
    status = Column(Enum(TemplateStatus), nullable=False, default=TemplateStatus.DRAFT)
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now())

    # Relationships
    company = relationship("Company", back_populates="templates")
    campaign = relationship("Campaign", back_populates="templates")
    landing = relationship("Landing", back_populates="templates")
    template_variables = relationship("TemplateVariable", back_populates="template", cascade="all, delete-orphan")
    leads = relationship("Lead", back_populates="template")
