from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class EmailTemplate(Base):
    __tablename__ = "email_templates"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único
    company_id = Column(UUID(as_uuid=True), nullable=False)  # ID de la empresa propietaria
    name = Column(String(255), nullable=False)  # Nombre de la plantilla
    subject = Column(String(255), nullable=False)  # Asunto del email
    body_html = Column(Text, nullable=False)  # Cuerpo HTML del email
    body_text = Column(Text, nullable=True)  # Cuerpo texto plano del email
    attachments = Column(JSON, nullable=True)  # Adjuntos de la plantilla
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # company = relationship("Company", back_populates="email_templates")
    # emailqueues = relationship("EmailQueue", back_populates="email_template")