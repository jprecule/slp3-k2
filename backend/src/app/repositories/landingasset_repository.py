from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.landingasset import LandingAsset

class LandingAssetRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = LandingAsset
    
    def get_by_id(self, id: uuid) -> Optional[LandingAsset]:
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[LandingAsset]:
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, landingasset_data: Dict[str, Any]) -> LandingAsset:
        """Crear nueva entidad"""
        db_landingasset = self.model(**landingasset_data)
        self.db.add(db_landingasset)
        self.db.commit()
        self.db.refresh(db_landingasset)
        return db_landingasset
    
    def update(self, id: uuid, landingasset_data: Dict[str, Any]) -> Optional[LandingAsset]:
        """Actualizar entidad existente"""
        db_landingasset = self.get_by_id(id)
        if db_landingasset:
            for key, value in landingasset_data.items():
                if hasattr(db_landingasset, key):
                    setattr(db_landingasset, key, value)
            self.db.commit()
            self.db.refresh(db_landingasset)
        return db_landingasset
    
    def delete(self, id: uuid) -> bool:
        """Eliminar entidad"""
        db_landingasset = self.get_by_id(id)
        if db_landingasset:
            self.db.delete(db_landingasset)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None

    def filter_by(self, **filters) -> List[LandingAsset]:
        """Filtrar entidades por campos específicos"""
        query = self.db.query(self.model)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[LandingAsset]:
        """Buscar entidades en campos específicos"""
        query = self.db.query(self.model)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
