from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class ExportJob(Base):
    __tablename__ = "export_jobs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la empresa propietaria
    status = Column(String, nullable=False, default="queued")  # Estado del trabajo
    filters = Column(JSON, nullable=True)  # Filtros aplicados
    file_uri = Column(String(500), nullable=True)  # URI del archivo generado
    created_by = Column(UUID(as_uuid=True), nullable=False)  # ID del usuario que creó el trabajo
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    finished_at = Column(DateTime, nullable=True)  # Fecha de finalización

    # company = relationship("Company", back_populates="export_jobs")
    # user = relationship("User", back_populates="export_jobs")