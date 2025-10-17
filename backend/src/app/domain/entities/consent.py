from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class Consent(Base):
    __tablename__ = "consents"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa propietaria
    lead_id = Column(UUID(as_uuid=True), ForeignKey("leads.id"), nullable=True)  # ID del lead (opcional)
    consent_type = Column(String(50), nullable=False)  # Tipo de consentimiento
    granted = Column(Boolean, nullable=False)  # Consentimiento otorgado
    granted_at = Column(DateTime, nullable=True)  # Fecha de otorgamiento
    source = Column(String(100), nullable=True)  # Fuente del consentimiento
    evidence = Column(JSON, nullable=True)  # Evidencia del consentimiento
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # Relationships
    company = relationship("Company", back_populates="consents")
    lead = relationship("Lead", back_populates="consents")