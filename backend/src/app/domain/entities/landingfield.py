from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class LandingField(Base):
    __tablename__ = "landing_fields"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    landing_id = Column(UUID(as_uuid=True), ForeignKey("landings.id"), nullable=False)  # ID de la landing
    field_name = Column(String(100), nullable=False)  # Nombre del campo
    field_type = Column(String(50), nullable=False)  # Tipo de campo
    label = Column(String(255), nullable=False)  # Etiqueta del campo
    is_required = Column(Boolean, nullable=False)  # Campo obligatorio
    default_value = Column(String(500), nullable=True)  # Valor por defecto
    help_text = Column(Text, nullable=True)  # Texto de ayuda
    position = Column(Integer, nullable=False)  # Posición en el formulario
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # Relationships
    landing = relationship("Landing", back_populates="landingfields")