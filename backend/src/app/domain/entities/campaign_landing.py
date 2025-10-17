from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class CampaignLanding(Base):
    __tablename__ = "campaign_landings"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)
    campaign_id = Column(UUID(as_uuid=True), ForeignKey("campaigns.id"), nullable=False)
    landing_id = Column(UUID(as_uuid=True), ForeignKey("landings.id"), nullable=False)
    created_at = Column(DateTime, nullable=False, default=func.now())

    # Relaciones
    campaign = relationship("Campaign", back_populates="campaign_landings")
    landing = relationship("Landing", back_populates="campaign_landings")
