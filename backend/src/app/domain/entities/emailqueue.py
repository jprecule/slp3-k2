from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class EmailQueue(Base):
    __tablename__ = "email_queue"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la empresa propietaria
    lead_id = Column(UUID(as_uuid=True), nullable=False)  # ID del lead destinatario
    template_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la plantilla de email
    status = Column(String, nullable=False, default="queued")  # Estado del email
    provider_msg_id = Column(String(255), nullable=True)  # ID del mensaje del proveedor
    attempts = Column(Integer, nullable=False)  # Número de intentos de envío
    last_attempt_at = Column(DateTime, nullable=True)  # Último intento de envío
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # company = relationship("Company", back_populates="email_queue")
    # lead = relationship("Lead", back_populates="email_queue")
    # emailtemplate = relationship("EmailTemplate", back_populates="email_queue")
    # emailsend = relationship("EmailSend", back_populates="email_queue", uselist=False)