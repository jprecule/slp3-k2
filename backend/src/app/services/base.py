"""
Base service para operaciones de negocio
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_
from ..repositories.base import BaseRepository
from ..exceptions import NotFoundError, ValidationError
from ..domain.entities.user import User

class BaseService:
    def __init__(self, db: Session, repository: BaseRepository):
        self.db = db
        self.repository = repository
    
    def _apply_company_filter(self, query, current_user: User):
        """Aplicar filtro por empresa según rol del usuario"""
        if not hasattr(self.repository.model, 'company_id'):
            # Si la entidad no tiene company_id, no aplicar filtro
            return query
            
        if current_user.role.slug == "sys_admin":
            # sys_admin ve todo
            return query
        else:
            # Otros roles solo ven su empresa
            return query.filter(self.repository.model.company_id == current_user.company_id)
    
    def _apply_soft_delete_filter(self, query):
        """Aplicar filtro de soft delete si la entidad tiene is_active"""
        if hasattr(self.repository.model, 'is_active'):
            return query.filter(self.repository.model.is_active == True)
        return query
    
    def get_by_id(self, id: str, current_user: Optional[User] = None):
        """Obtener entidad por ID con filtros de empresa"""
        query = self.db.query(self.repository.model).filter(self.repository.model.id == id)
        
        if current_user:
            query = self._apply_company_filter(query, current_user)
        
        query = self._apply_soft_delete_filter(query)
        
        entity = query.first()
        if not entity:
            raise NotFoundError(f"Entity with id {id} not found")
        return entity
    
    def get_all(self, current_user: Optional[User] = None, skip: int = 0, limit: int = 100):
        """Obtener todas las entidades con filtros de empresa y paginación"""
        query = self.db.query(self.repository.model)
        
        if current_user:
            query = self._apply_company_filter(query, current_user)
        
        query = self._apply_soft_delete_filter(query)
        
        return query.offset(skip).limit(limit).all()
    
    def count(self, current_user: Optional[User] = None) -> int:
        """Contar total de entidades con filtros de empresa"""
        query = self.db.query(self.repository.model)
        
        if current_user:
            query = self._apply_company_filter(query, current_user)
        
        query = self._apply_soft_delete_filter(query)
        
        return query.count()
    
    def exists(self, id: str, current_user: Optional[User] = None) -> bool:
        """Verificar si la entidad existe con filtros de empresa"""
        query = self.db.query(self.repository.model).filter(self.repository.model.id == id)
        
        if current_user:
            query = self._apply_company_filter(query, current_user)
        
        query = self._apply_soft_delete_filter(query)
        
        return query.first() is not None
    
    def soft_delete(self, id: str, current_user: Optional[User] = None):
        """Soft delete: marcar como inactivo en lugar de eliminar"""
        entity = self.get_by_id(id, current_user)
        
        if hasattr(entity, 'is_active'):
            entity.is_active = False
            self.db.commit()
            return entity
        else:
            raise ValidationError("Entity does not support soft delete")
