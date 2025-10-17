from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class CaptchaLog(Base):
    __tablename__ = "captcha_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la empresa propietaria
    landing_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la landing
    lead_id = Column(UUID(as_uuid=True), nullable=True)  # ID del lead (opcional)
    provider = Column(String(50), nullable=False)  # Proveedor de captcha
    score = Column(Numeric, nullable=True)  # Puntuación del captcha
    token_hash = Column(String(255), nullable=True)  # Hash del token
    verified_at = Column(DateTime, nullable=True)  # Fecha de verificación
    ip_address = Column(String(45), nullable=True)  # Dirección IP
    user_agent = Column(Text, nullable=True)  # User agent
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # company = relationship("Company", back_populates="captcha_logs")
    # landing = relationship("Landing", back_populates="captcha_logs")
    # lead = relationship("Lead", back_populates="captcha_logs")