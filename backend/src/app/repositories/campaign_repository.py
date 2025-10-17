from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.campaign import Campaign

class CampaignRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = Campaign
    
    def get_by_id(self, id: uuid) -> Optional[Campaign]:
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Campaign]:
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, campaign_data: Dict[str, Any]) -> Campaign:
        """Crear nueva entidad"""
        db_campaign = self.model(**campaign_data)
        self.db.add(db_campaign)
        self.db.commit()
        self.db.refresh(db_campaign)
        return db_campaign
    
    def update(self, id: uuid, campaign_data: Dict[str, Any]) -> Optional[Campaign]:
        """Actualizar entidad existente"""
        db_campaign = self.get_by_id(id)
        if db_campaign:
            for key, value in campaign_data.items():
                if hasattr(db_campaign, key):
                    setattr(db_campaign, key, value)
            self.db.commit()
            self.db.refresh(db_campaign)
        return db_campaign
    
    def delete(self, id: uuid) -> bool:
        """Eliminar entidad"""
        db_campaign = self.get_by_id(id)
        if db_campaign:
            self.db.delete(db_campaign)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None

    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[Campaign]:
        """Obtener entidades por empresa"""
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).offset(skip).limit(limit).all()
    
    def count_by_company(self, company_id: str) -> int:
        """Contar entidades por empresa"""
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).count()
    
    def get_by_company_and_id(self, company_id: str, id: uuid) -> Optional[Campaign]:
        """Obtener entidad por empresa e ID"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.id == id
            )
        ).first()
    
    def delete_by_company_and_id(self, company_id: str, id: uuid) -> bool:
        """Eliminar entidad por empresa e ID"""
        db_campaign = self.get_by_company_and_id(company_id, id)
        if db_campaign:
            self.db.delete(db_campaign)
            self.db.commit()
            return True
        return False

    def filter_by(self, **filters) -> List[Campaign]:
        """Filtrar entidades por campos específicos"""
        query = self.db.query(self.model)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[Campaign]:
        """Buscar entidades en campos específicos"""
        query = self.db.query(self.model)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
