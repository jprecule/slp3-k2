from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class MetricsDaily(Base):
    __tablename__ = "metrics_daily"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la empresa propietaria
    landing_id = Column(UUID(as_uuid=True), nullable=True)  # ID de la landing (opcional)
    date = Column(Date, nullable=False)  # Fecha de las métricas
    views = Column(Integer, nullable=False)  # Número de vistas
    form_views = Column(Integer, nullable=False)  # Número de vistas del formulario
    submissions = Column(Integer, nullable=False)  # Número de envíos
    emails_sent = Column(Integer, nullable=False)  # Número de emails enviados
    bounces = Column(Integer, nullable=False)  # Número de bounces
    conversion_rate = Column(Numeric, nullable=True)  # Tasa de conversión
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # company = relationship("Company", back_populates="metrics_daily")
    # landing = relationship("Landing", back_populates="metrics_daily")