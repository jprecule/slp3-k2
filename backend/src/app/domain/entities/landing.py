from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .base import Base


class Landing(Base):
    __tablename__ = "landings"
    
    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, unique=True, default=uuid.uuid4)  # Identificador único de la landing
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)  # ID de la empresa propietaria
    campaign_id = Column(UUID(as_uuid=True), ForeignKey("campaigns.id"), nullable=True)  # ID de la campaña asociada
    name = Column(String(255), nullable=False)  # Nombre interno de la landing
    slug = Column(String(100), nullable=False)  # Slug único para URLs
    status = Column(String(50), nullable=False, default="draft")  # Estado de la landing
    html_content = Column(Text, nullable=True)  # Contenido HTML
    css_content = Column(Text, nullable=True)  # Contenido CSS
    js_content = Column(Text, nullable=True)  # Contenido JavaScript
    seo_title = Column(String(255), nullable=True)  # Título SEO
    seo_description = Column(Text, nullable=True)  # Descripción SEO
    og_title = Column(String(255), nullable=True)  # Título para Open Graph
    og_description = Column(Text, nullable=True)  # Descripción para Open Graph
    og_image = Column(String(500), nullable=True)  # Imagen para Open Graph
    twitter_title = Column(String(255), nullable=True)  # Título para Twitter
    twitter_description = Column(Text, nullable=True)  # Descripción para Twitter
    twitter_image = Column(String(500), nullable=True)  # Imagen para Twitter
    created_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de creación
    updated_at = Column(DateTime, nullable=False, default=func.now())  # Fecha de última actualización

    # Relationships
    company = relationship("Company", back_populates="landings")
    # Relación muchos-a-muchos con Campaign a través de CampaignLanding
    campaign_landings = relationship("CampaignLanding", back_populates="landing", cascade="all, delete-orphan")
    templates = relationship("Template", back_populates="landing")
    landingfields = relationship("LandingField", back_populates="landing")
    leads = relationship("Lead", back_populates="landing")
    
    @property
    def campaigns(self):
        """Obtener las campañas asociadas a esta landing page"""
        return [cl.campaign for cl in self.campaign_landings]