from typing import List, Optional, Dict, Any
import uuid
from uuid import UUID
from sqlalchemy.orm import Session
from ..domain.entities.company import Company
from ..domain.entities.user import User
from ..domain.entities.campaign import Campaign
from ..domain.entities.landing import Landing
from ..schemas import CompanyCreate, CompanyUpdate, CompanyResponse
from ..exceptions import NotFoundError, ValidationError

class CompanyService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, id: UUID) -> Optional[CompanyResponse]:
        """Obtener empresa por ID"""
        entity = self.db.query(Company).filter(Company.id == id).first()
        if not entity:
            raise NotFoundError(f"Company with id {id} not found")
        return CompanyResponse.model_validate(entity)
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[CompanyResponse]:
        """Obtener todas las empresas con paginación"""
        entities = self.db.query(Company).offset(skip).limit(limit).all()
        return [CompanyResponse.model_validate(entity) for entity in entities]
    
    def get_all_with_counts(self, skip: int = 0, limit: int = 100) -> List[Dict[str, Any]]:
        """Obtener todas las empresas con conteos de usuarios, campañas y landings"""
        entities = self.db.query(Company).offset(skip).limit(limit).all()
        result = []
        
        for entity in entities:
            company_data = CompanyResponse.model_validate(entity).model_dump()
            
            # Contar usuarios
            user_count = self.db.query(User).filter(User.company_id == entity.id).count()
            
            # Contar campañas
            campaign_count = self.db.query(Campaign).filter(Campaign.company_id == entity.id).count()
            
            # Contar landings
            landing_count = self.db.query(Landing).filter(Landing.company_id == entity.id).count()
            
            # Agregar conteos al resultado
            company_data['user_count'] = user_count
            company_data['campaign_count'] = campaign_count
            company_data['landing_count'] = landing_count
            
            result.append(company_data)
        
        return result
    
    def count(self) -> int:
        """Contar total de empresas"""
        return self.db.query(Company).count()
    
    def create(self, company_data: CompanyCreate, current_user=None) -> CompanyResponse:
        """Crear nueva empresa"""
        db_entity = Company(**company_data.model_dump())
        self.db.add(db_entity)
        self.db.commit()
        self.db.refresh(db_entity)
        return CompanyResponse.model_validate(db_entity)
    
    def update(self, id: UUID, company_data: CompanyUpdate, current_user=None) -> CompanyResponse:
        """Actualizar empresa existente"""
        db_entity = self.db.query(Company).filter(Company.id == id).first()
        if not db_entity:
            raise NotFoundError(f"Company with id {id} not found")
        
        update_data = company_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_entity, key, value)
        
        self.db.commit()
        self.db.refresh(db_entity)
        return CompanyResponse.model_validate(db_entity)
    
    def delete(self, id: UUID, current_user=None) -> None:
        """Eliminar empresa (soft delete)"""
        db_entity = self.db.query(Company).filter(Company.id == id).first()
        if not db_entity:
            raise NotFoundError(f"Company with id {id} not found")
        
        # Verificar si tiene datos asociados (solo tablas que existen)
        from ..domain.entities.user import User
        from ..domain.entities.campaign import Campaign
        from ..domain.entities.landing import Landing
        from ..domain.entities.asset import Asset
        
        user_count = self.db.query(User).filter(User.company_id == id).count()
        campaign_count = self.db.query(Campaign).filter(Campaign.company_id == id).count()
        landing_count = self.db.query(Landing).filter(Landing.company_id == id).count()
        asset_count = self.db.query(Asset).filter(Asset.company_id == id).count()
        
        if user_count > 0 or campaign_count > 0 or landing_count > 0 or asset_count > 0:
            raise ValidationError(f"No se puede eliminar la empresa porque tiene datos asociados: {user_count} usuarios, {campaign_count} campañas, {landing_count} landings, {asset_count} assets")
        
        # Soft delete - marcar como eliminada
        db_entity.status = "deleted"
        self.db.commit()
    
    def exists(self, id: UUID) -> bool:
        """Verificar si la empresa existe"""
        return self.db.query(Company).filter(Company.id == id).first() is not None