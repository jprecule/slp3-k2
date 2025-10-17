from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.landingfield import LandingField

class LandingFieldRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = LandingField
    
    def get_by_id(self, id: uuid) -> Optional[LandingField]:
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[LandingField]:
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, landingfield_data: Dict[str, Any]) -> LandingField:
        """Crear nueva entidad"""
        db_landingfield = self.model(**landingfield_data)
        self.db.add(db_landingfield)
        self.db.commit()
        self.db.refresh(db_landingfield)
        return db_landingfield
    
    def update(self, id: uuid, landingfield_data: Dict[str, Any]) -> Optional[LandingField]:
        """Actualizar entidad existente"""
        db_landingfield = self.get_by_id(id)
        if db_landingfield:
            for key, value in landingfield_data.items():
                if hasattr(db_landingfield, key):
                    setattr(db_landingfield, key, value)
            self.db.commit()
            self.db.refresh(db_landingfield)
        return db_landingfield
    
    def delete(self, id: uuid) -> bool:
        """Eliminar entidad"""
        db_landingfield = self.get_by_id(id)
        if db_landingfield:
            self.db.delete(db_landingfield)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None

    def filter_by(self, **filters) -> List[LandingField]:
        """Filtrar entidades por campos específicos"""
        query = self.db.query(self.model)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[LandingField]:
        """Buscar entidades en campos específicos"""
        query = self.db.query(self.model)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
