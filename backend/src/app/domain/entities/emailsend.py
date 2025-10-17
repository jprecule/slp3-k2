from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class EmailSend(Base):
    __tablename__ = "email_sends"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la empresa propietaria
    email_queue_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la cola de email
    lead_id = Column(UUID(as_uuid=True), nullable=False)  # ID del lead destinatario
    template_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la plantilla de email
    status = Column(String, nullable=False, default="sent")  # Estado del envío
    provider_msg_id = Column(String(255), nullable=True)  # ID del mensaje del proveedor
    sent_at = Column(DateTime, nullable=True)  # Fecha de envío
    bounced_at = Column(DateTime, nullable=True)  # Fecha de bounce
    opened_at = Column(DateTime, nullable=True)  # Fecha de apertura
    clicked_at = Column(DateTime, nullable=True)  # Fecha de click
    error_message = Column(Text, nullable=True)  # Mensaje de error
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación

    # company = relationship("Company", back_populates="email_sends")
    # emailqueue = relationship("EmailQueue", back_populates="email_send")
    # lead = relationship("Lead", back_populates="email_sends")
    # emailtemplate = relationship("EmailTemplate", back_populates="email_sends")