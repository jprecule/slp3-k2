from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class LeadEvent(Base):
    __tablename__ = "lead_events"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa propietaria
    lead_id = Column(UUID(as_uuid=True), ForeignKey("leads.id"), nullable=False)  # ID del lead
    event_type = Column(String(100), nullable=False)  # Tipo de evento
    data = Column(JSON, nullable=True)  # Datos adicionales del evento
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # Relationships
    company = relationship("Company", back_populates="lead_events")
    lead = relationship("Lead", back_populates="leadevents")