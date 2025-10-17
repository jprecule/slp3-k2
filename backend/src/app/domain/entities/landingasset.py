from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class LandingAsset(Base):
    __tablename__ = "landing_assets"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    landing_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la landing
    asset_id = Column(UUID(as_uuid=True), nullable=False)  # ID del asset
    position = Column(Integer, nullable=True)  # Posición en el layout
    usage_type = Column(String(50), nullable=False)  # Tipo de uso del asset
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # landing = relationship("Landing", back_populates="landing_assets")
    # asset = relationship("Asset", back_populates="landing_assets")