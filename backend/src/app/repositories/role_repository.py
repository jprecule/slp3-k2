from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.role import Role

class RoleRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = Role
    
    def get_by_id(self, id: uuid) -> Optional[Role]:
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Role]:
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, role_data: Dict[str, Any]) -> Role:
        """Crear nueva entidad"""
        db_role = self.model(**role_data)
        self.db.add(db_role)
        self.db.commit()
        self.db.refresh(db_role)
        return db_role
    
    def update(self, id: uuid, role_data: Dict[str, Any]) -> Optional[Role]:
        """Actualizar entidad existente"""
        db_role = self.get_by_id(id)
        if db_role:
            for key, value in role_data.items():
                if hasattr(db_role, key):
                    setattr(db_role, key, value)
            self.db.commit()
            self.db.refresh(db_role)
        return db_role
    
    def delete(self, id: uuid) -> bool:
        """Eliminar entidad"""
        db_role = self.get_by_id(id)
        if db_role:
            self.db.delete(db_role)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None

    def filter_by(self, **filters) -> List[Role]:
        """Filtrar entidades por campos específicos"""
        query = self.db.query(self.model)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[Role]:
        """Buscar entidades en campos específicos"""
        query = self.db.query(self.model)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
