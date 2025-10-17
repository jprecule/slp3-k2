from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.metricsdaily import MetricsDaily

class MetricsDailyRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = MetricsDaily
    
    def get_by_id(self, id: uuid) -> Optional[MetricsDaily]:
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[MetricsDaily]:
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, metricsdaily_data: Dict[str, Any]) -> MetricsDaily:
        """Crear nueva entidad"""
        db_metricsdaily = self.model(**metricsdaily_data)
        self.db.add(db_metricsdaily)
        self.db.commit()
        self.db.refresh(db_metricsdaily)
        return db_metricsdaily
    
    def update(self, id: uuid, metricsdaily_data: Dict[str, Any]) -> Optional[MetricsDaily]:
        """Actualizar entidad existente"""
        db_metricsdaily = self.get_by_id(id)
        if db_metricsdaily:
            for key, value in metricsdaily_data.items():
                if hasattr(db_metricsdaily, key):
                    setattr(db_metricsdaily, key, value)
            self.db.commit()
            self.db.refresh(db_metricsdaily)
        return db_metricsdaily
    
    def delete(self, id: uuid) -> bool:
        """Eliminar entidad"""
        db_metricsdaily = self.get_by_id(id)
        if db_metricsdaily:
            self.db.delete(db_metricsdaily)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None

    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[MetricsDaily]:
        """Obtener entidades por empresa"""
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).offset(skip).limit(limit).all()
    
    def count_by_company(self, company_id: str) -> int:
        """Contar entidades por empresa"""
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).count()
    
    def get_by_company_and_id(self, company_id: str, id: uuid) -> Optional[MetricsDaily]:
        """Obtener entidad por empresa e ID"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.id == id
            )
        ).first()
    
    def delete_by_company_and_id(self, company_id: str, id: uuid) -> bool:
        """Eliminar entidad por empresa e ID"""
        db_metricsdaily = self.get_by_company_and_id(company_id, id)
        if db_metricsdaily:
            self.db.delete(db_metricsdaily)
            self.db.commit()
            return True
        return False

    def filter_by(self, **filters) -> List[MetricsDaily]:
        """Filtrar entidades por campos específicos"""
        query = self.db.query(self.model)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[MetricsDaily]:
        """Buscar entidades en campos específicos"""
        query = self.db.query(self.model)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
