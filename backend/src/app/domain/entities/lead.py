from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class Lead(Base):
    __tablename__ = "leads"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único del lead
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa propietaria
    campaign_id = Column(UUID(as_uuid=True), ForeignKey("campaigns.id"), nullable=True)  # ID de la campaña
    landing_id = Column(UUID(as_uuid=True), ForeignKey("landings.id"), nullable=True)  # ID de la landing donde se capturó el lead
    template_id = Column(UUID(as_uuid=True), ForeignKey("templates.id"), nullable=True)  # ID de la plantilla desde la cual se capturó
    source_type = Column(String(50), nullable=False, default="landing_page")  # Tipo de fuente: landing_page o template
    email = Column(String(255), nullable=True)  # Email del lead
    phone = Column(String(50), nullable=True)  # Teléfono del lead
    first_name = Column(String(255), nullable=True)  # Nombre del lead
    last_name = Column(String(255), nullable=True)  # Apellido del lead
    captured_data = Column(JSON, nullable=True)  # Datos capturados del formulario en formato JSON
    ip_address = Column(String(45), nullable=True)  # Dirección IP del visitante
    user_agent = Column(Text, nullable=True)  # User agent del navegador
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación del registro
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # Relationships
    company = relationship("Company", back_populates="leads")
    campaign = relationship("Campaign", back_populates="leads")
    landing = relationship("Landing", back_populates="leads")
    template = relationship("Template", back_populates="leads")
    leadevents = relationship("LeadEvent", back_populates="lead")
    consents = relationship("Consent", back_populates="lead")