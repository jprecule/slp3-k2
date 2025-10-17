from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class Campaign(Base):
    __tablename__ = "campaigns"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único de la campaña
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa propietaria
    name = Column(String(255), nullable=False)  # Nombre de la campaña
    slug = Column(String(100), nullable=False)  # Slug único para URLs
    status = Column(String, nullable=False, default="draft")  # Estado de la campaña
    starts_on = Column(Date, nullable=True)  # Fecha de inicio de la campaña
    ends_on = Column(Date, nullable=True)  # Fecha de fin de la campaña
    campaign_metadata = Column(JSON, nullable=True)  # Metadatos adicionales de la campaña
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # Relationships
    company = relationship("Company", back_populates="campaigns")
    # Relación muchos-a-muchos con Landing a través de CampaignLanding
    campaign_landings = relationship("CampaignLanding", back_populates="campaign", cascade="all, delete-orphan")
    templates = relationship("Template", back_populates="campaign")
    leads = relationship("Lead", back_populates="campaign")
    
    @property
    def landings(self):
        """Obtener las landing pages asociadas a esta campaña"""
        return [cl.landing for cl in self.campaign_landings]