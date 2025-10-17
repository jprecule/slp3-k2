from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único del usuario
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa a la que pertenece
    role_id = Column(UUID(as_uuid=True), ForeignKey("roles.id"), nullable=True)  # ID del rol del usuario
    email = Column(String(255), nullable=False, unique=True)  # Email del usuario
    password_hash = Column(String(255), nullable=False)  # Hash de la contraseña
    first_name = Column(String(255), nullable=True)  # Nombre del usuario
    last_name = Column(String(255), nullable=True)  # Apellido del usuario
    is_active = Column(Boolean, nullable=False, default=True)  # Indica si el usuario está activo
    is_verified = Column(Boolean, nullable=False, default=False)  # Indica si el usuario está verificado
    last_login = Column(DateTime, nullable=True)  # Fecha del último login
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # Relationships
    company = relationship("Company", back_populates="users")
    role = relationship("Role", back_populates="users")