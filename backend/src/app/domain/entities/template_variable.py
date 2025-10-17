from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum
from .base import Base


class VariableType(enum.Enum):
    TEXT = "text"
    IMAGE = "image"
    COLOR = "color"
    URL = "url"


class TemplateVariable(Base):
    __tablename__ = "template_variables"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)
    template_id = Column(UUID(as_uuid=True), ForeignKey("templates.id"), nullable=False)
    asset_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"), nullable=True)
    variable_name = Column(String(255), nullable=False)  # ej: {{logo}}, {{nombre_empresa}}
    variable_type = Column(Enum(VariableType), nullable=False, default=VariableType.TEXT)
    default_value = Column(String(500), nullable=True)
    is_required = Column(Boolean, nullable=False, default=False)
    placeholder = Column(String(255), nullable=True)
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now())

    # Relationships
    template = relationship("Template", back_populates="template_variables")
    asset = relationship("Asset", back_populates="template_variables")
