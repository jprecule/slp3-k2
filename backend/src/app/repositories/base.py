"""
Base repository para operaciones CRUD
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_

class BaseRepository:
    def __init__(self, db: Session, model):
        self.db = db
        self.model = model
    
    def get_by_id(self, id: str):
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100):
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, data: Dict[str, Any]):
        """Crear nueva entidad"""
        db_entity = self.model(**data)
        self.db.add(db_entity)
        self.db.commit()
        self.db.refresh(db_entity)
        return db_entity
    
    def update(self, id: str, data: Dict[str, Any]):
        """Actualizar entidad existente"""
        db_entity = self.get_by_id(id)
        if db_entity:
            for key, value in data.items():
                if hasattr(db_entity, key):
                    setattr(db_entity, key, value)
            self.db.commit()
            self.db.refresh(db_entity)
        return db_entity
    
    def delete(self, id: str) -> bool:
        """Eliminar entidad"""
        db_entity = self.get_by_id(id)
        if db_entity:
            self.db.delete(db_entity)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: str) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None
