from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum
from .base import Base


class AssetStatus(enum.Enum):
    ACTIVE = "active"
    DELETED = "deleted"
    ARCHIVED = "archived"


class Asset(Base):
    __tablename__ = "assets"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único del asset
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa propietaria
    name = Column(String(255), nullable=False)  # Nombre del asset
    file_path = Column(String(500), nullable=False)  # Ruta del archivo
    file_type = Column(String(100), nullable=False)  # Tipo de archivo
    file_size = Column(Integer, nullable=True)  # Tamaño del archivo en bytes
    mime_type = Column(String(100), nullable=True)  # Tipo MIME del archivo
    status = Column(Enum(AssetStatus), nullable=False, default=AssetStatus.ACTIVE)  # Estado del asset
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # Relationships
    company = relationship("Company", back_populates="assets")
    template_variables = relationship("TemplateVariable", back_populates="asset")