from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la empresa propietaria
    actor_user_id = Column(UUID(as_uuid=True), nullable=True)  # ID del usuario que realizó la acción
    action = Column(String(100), nullable=False)  # Acción realizada
    entity = Column(String(100), nullable=False)  # Entidad afectada
    entity_id = Column(UUID(as_uuid=True), nullable=True)  # ID de la entidad afectada
    diff = Column(JSON, nullable=True)  # Diferencias en los datos
    ip = Column(String(45), nullable=True)  # Dirección IP
    user_agent = Column(Text, nullable=True)  # User agent
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # company = relationship("Company", back_populates="audit_logs")
    # user = relationship("User", back_populates="audit_logs")