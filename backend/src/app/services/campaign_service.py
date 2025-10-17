from typing import List, Optional, Dict, Any
import uuid
from uuid import UUID
from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..repositories.base import BaseRepository
from ..repositories.campaign_repository import CampaignRepository
from ..schemas import CampaignCreate, CampaignUpdate, CampaignResponse, LandingResponse
from ..exceptions import NotFoundError, ValidationError
from ..domain.entities.user import User
from ..domain.entities.campaign import Campaign
from ..domain.entities.landing import Landing
from ..domain.entities.campaign_landing import CampaignLanding
from .base import BaseService

class CampaignService(BaseService):
    def __init__(self, db: Session):
        self.db = db
        self.repository = CampaignRepository(db)
        super().__init__(db, self.repository)
    
    def create(self, campaign_data: CampaignCreate, current_user: User) -> CampaignResponse:
        """Crear nueva campaña"""
        # Validaciones de negocio
        self._validate_create(campaign_data, current_user)
        
        # Asignar company_id del usuario
        data_dict = campaign_data.dict()
        data_dict['company_id'] = current_user.company_id
        
        # Crear entidad
        entity = self.repository.create(data_dict)
        return CampaignResponse.model_validate(entity)
    
    def update(self, id: UUID, campaign_data: CampaignUpdate, current_user: User) -> CampaignResponse:
        """Actualizar campaña existente"""
        # Verificar acceso
        existing_entity = self.get_by_id(str(id), current_user)
        
        # Validaciones de negocio
        self._validate_update(campaign_data, existing_entity, current_user)
        
        # Convertir a dict para el repositorio
        data_dict = campaign_data.dict(exclude_unset=True)
        
        # Actualizar entidad
        entity = self.repository.update(id, data_dict)
        return CampaignResponse.model_validate(entity)
    
    def delete(self, id: UUID, current_user: User) -> bool:
        """Soft delete de campaña"""
        # Verificar acceso
        existing_entity = self.get_by_id(str(id), current_user)
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        # Soft delete
        return self.soft_delete(str(id), current_user)
    
    def get_landings(self, campaign_id: UUID, current_user: User) -> List[LandingResponse]:
        """Obtener landing pages de una campaña"""
        campaign = self.get_by_id(str(campaign_id), current_user)
        
        # Obtener landings asociadas
        campaign_landings = self.db.query(CampaignLanding).filter(
            CampaignLanding.campaign_id == campaign_id
        ).all()
        
        landing_ids = [cl.landing_id for cl in campaign_landings]
        
        if not landing_ids:
            return []
        
        # Obtener landings con filtro de empresa
        query = self.db.query(Landing).filter(Landing.id.in_(landing_ids))
        query = self._apply_company_filter(query, current_user)
        query = self._apply_soft_delete_filter(query)
        
        landings = query.all()
        return [LandingResponse.model_validate(landing) for landing in landings]
    
    def associate_landings(self, campaign_id: UUID, landing_ids: List[UUID], current_user: User) -> CampaignResponse:
        """Asociar landing pages a campaña"""
        # Validación 1: Campaña existe y usuario tiene acceso
        campaign = self.get_by_id(str(campaign_id), current_user)
        
        # Validación 2: Todas las landings son de la misma empresa
        landings = self.db.query(Landing).filter(Landing.id.in_(landing_ids)).all()
        if any(l.company_id != campaign.company_id for l in landings):
            raise HTTPException(400, "Las landing pages deben ser de la misma empresa que la campaña")
        
        # Limpiar asociaciones actuales
        self.db.query(CampaignLanding).filter(
            CampaignLanding.campaign_id == campaign_id
        ).delete()
        
        # Crear nuevas asociaciones
        for landing_id in landing_ids:
            assoc = CampaignLanding(
                campaign_id=campaign_id,
                landing_id=landing_id
            )
            self.db.add(assoc)
        
        self.db.commit()
        return CampaignResponse.model_validate(campaign)
    
    def get_available_landings(self, current_user: User) -> List[LandingResponse]:
        """Obtener landing pages disponibles para asociar a campañas"""
        query = self.db.query(Landing)
        query = self._apply_company_filter(query, current_user)
        query = self._apply_soft_delete_filter(query)
        
        landings = query.all()
        return [LandingResponse.model_validate(landing) for landing in landings]

    def _validate_create(self, campaign_data: CampaignCreate, current_user: User):
        """Validaciones específicas para creación"""
        # Verificar slug único en empresa
        existing = self.db.query(Campaign).filter(
            Campaign.company_id == current_user.company_id,
            Campaign.slug == campaign_data.slug,
            Campaign.is_active == True
        ).first()
        
        if existing:
            raise HTTPException(400, f"El slug '{campaign_data.slug}' ya existe para esta empresa")
    
    def _validate_update(self, campaign_data: CampaignUpdate, existing_entity, current_user: User):
        """Validaciones específicas para actualización"""
        if hasattr(campaign_data, 'slug') and campaign_data.slug:
            # Verificar slug único en empresa (excluyendo la entidad actual)
            existing = self.db.query(Campaign).filter(
                Campaign.company_id == current_user.company_id,
                Campaign.slug == campaign_data.slug,
                Campaign.is_active == True,
                Campaign.id != existing_entity.id
            ).first()
            
            if existing:
                raise HTTPException(400, f"El slug '{campaign_data.slug}' ya existe para esta empresa")
    
    def _validate_delete(self, entity):
        """Validaciones específicas para eliminación"""
        # Verificar relaciones
        landing_count = self.db.query(CampaignLanding).filter(
            CampaignLanding.campaign_id == entity.id
        ).count()
        
        if landing_count > 0:
            raise HTTPException(
                400, 
                f"No se puede eliminar: campaña tiene {landing_count} landing pages asociadas"
            )
