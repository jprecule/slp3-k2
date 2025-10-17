from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class Role(Base):
    __tablename__ = "roles"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único del rol
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa propietaria
    name = Column(String(100), nullable=False)  # Nombre del rol
    slug = Column(String(100), nullable=False)  # Slug único para URLs
    description = Column(Text, nullable=True)  # Descripción del rol
    permissions = Column(JSON, nullable=True)  # Permisos del rol en formato JSON
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # Relationships
    users = relationship("User", back_populates="role")