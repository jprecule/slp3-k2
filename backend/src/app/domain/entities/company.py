from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey, BigInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class Company(Base):
    __tablename__ = "companies"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único de la empresa
    name = Column(String(255), nullable=False)  # Nombre de la empresa
    slug = Column(String(100), nullable=False, unique=True)  # Slug único para URLs
    status = Column(String, nullable=False, default="active")  # Estado de la empresa
    storage_quota = Column(BigInteger, nullable=False, default=2147483648)  # Cuota de almacenamiento en bytes (2GB por defecto)
    settings = Column(JSON, nullable=True)  # Configuraciones de la empresa
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # Relationships
    users = relationship("User", back_populates="company")
    campaigns = relationship("Campaign", back_populates="company")
    landings = relationship("Landing", back_populates="company")
    leads = relationship("Lead", back_populates="company")
    lead_events = relationship("LeadEvent", back_populates="company")
    consents = relationship("Consent", back_populates="company")
    assets = relationship("Asset", back_populates="company")
    templates = relationship("Template", back_populates="company")