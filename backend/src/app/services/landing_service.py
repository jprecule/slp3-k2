from typing import List, Optional, Dict, Any
import uuid
from uuid import UUID
from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..repositories.base import BaseRepository
from ..repositories.landing_repository import LandingRepository
from ..schemas import LandingCreate, LandingUpdate, LandingResponse
from ..exceptions import NotFoundError, ValidationError
from ..domain.entities.user import User
from ..domain.entities.landing import Landing
from ..domain.entities.campaign_landing import CampaignLanding
from .base import BaseService

class LandingService(BaseService):
    def __init__(self, db: Session):
        self.db = db
        self.repository = LandingRepository(db)
        super().__init__(db, self.repository)
    
    def create(self, landing_data: LandingCreate, current_user: User) -> LandingResponse:
        """Crear nueva landing page"""
        # Validaciones de negocio
        self._validate_create(landing_data, current_user)
        
        # Asignar company_id del usuario
        data_dict = landing_data.dict()
        data_dict['company_id'] = current_user.company_id
        
        # Crear entidad
        entity = self.repository.create(data_dict)
        return LandingResponse.model_validate(entity)
    
    def update(self, id: UUID, landing_data: LandingUpdate, current_user: User) -> LandingResponse:
        """Actualizar landing page existente"""
        # Verificar acceso
        existing_entity = self.get_by_id(str(id), current_user)
        
        # Validaciones de negocio
        self._validate_update(landing_data, existing_entity, current_user)
        
        # Convertir a dict para el repositorio
        data_dict = landing_data.dict(exclude_unset=True)
        
        # Actualizar entidad
        entity = self.repository.update(id, data_dict)
        return LandingResponse.model_validate(entity)
    
    def delete(self, id: UUID, current_user: User) -> bool:
        """Soft delete de landing page"""
        # Verificar acceso
        existing_entity = self.get_by_id(str(id), current_user)
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        # Soft delete
        return self.soft_delete(str(id), current_user)

    def _validate_create(self, landing_data: LandingCreate, current_user: User):
        """Validaciones específicas para creación"""
        # Verificar slug único en empresa
        existing = self.db.query(Landing).filter(
            Landing.company_id == current_user.company_id,
            Landing.slug == landing_data.slug,
            Landing.is_active == True
        ).first()
        
        if existing:
            raise HTTPException(400, f"El slug '{landing_data.slug}' ya existe para esta empresa")
    
    def _validate_update(self, landing_data: LandingUpdate, existing_entity, current_user: User):
        """Validaciones específicas para actualización"""
        if hasattr(landing_data, 'slug') and landing_data.slug:
            # Verificar slug único en empresa (excluyendo la entidad actual)
            existing = self.db.query(Landing).filter(
                Landing.company_id == current_user.company_id,
                Landing.slug == landing_data.slug,
                Landing.is_active == True,
                Landing.id != existing_entity.id
            ).first()
            
            if existing:
                raise HTTPException(400, f"El slug '{landing_data.slug}' ya existe para esta empresa")
    
    def _validate_delete(self, entity):
        """Validaciones específicas para eliminación"""
        # Verificar relaciones
        campaign_count = self.db.query(CampaignLanding).filter(
            CampaignLanding.landing_id == entity.id
        ).count()
        
        if campaign_count > 0:
            raise HTTPException(
                400, 
                f"No se puede eliminar: landing page está asociada a {campaign_count} campañas"
            )
