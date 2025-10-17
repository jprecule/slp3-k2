from typing import List, Optional, Dict, Any
import uuid
from uuid import UUID
from sqlalchemy.orm import Session
from ..repositories.base import BaseRepository
from ..repositories.landingfield_repository import LandingFieldRepository
from ..schemas import LandingFieldCreate, LandingFieldUpdate, LandingFieldResponse
from ..exceptions import NotFoundError, ValidationError

class LandingFieldService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = LandingFieldRepository(db)
    
    def get_by_id(self, id: UUID) -> Optional[LandingFieldResponse]:
        """Obtener entidad por ID"""
        entity = self.repository.get_by_id(id)
        if not entity:
            raise NotFoundError(f"LandingField with id {id} not found")
        return LandingFieldResponse.model_validate(entity)
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[LandingFieldResponse]:
        """Obtener todas las entidades con paginación"""
        entities = self.repository.get_all(skip=skip, limit=limit)
        return [LandingFieldResponse.model_validate(entity) for entity in entities]
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.repository.count()
    
    def create(self, landingfield_data: LandingFieldCreate) -> LandingFieldResponse:
        """Crear nueva entidad"""
        # Validaciones de negocio
        self._validate_create(landingfield_data)
        
        # Convertir a dict para el repositorio
        data_dict = landingfield_data.dict()
        
        # Crear entidad
        entity = self.repository.create(data_dict)
        return LandingFieldResponse.model_validate(entity)
    
    def update(self, id: UUID, landingfield_data: LandingFieldUpdate) -> LandingFieldResponse:
        """Actualizar entidad existente"""
        # Verificar que existe
        existing_entity = self.repository.get_by_id(id)
        if not existing_entity:
            raise NotFoundError(f"LandingField with id {id} not found")
        
        # Validaciones de negocio
        self._validate_update(landingfield_data, existing_entity)
        
        # Convertir a dict para el repositorio
        data_dict = landingfield_data.dict(exclude_unset=True)
        
        # Actualizar entidad
        entity = self.repository.update(id, data_dict)
        return LandingFieldResponse.model_validate(entity)
    
    def delete(self, id: UUID) -> bool:
        """Eliminar entidad"""
        # Verificar que existe
        existing_entity = self.repository.get_by_id(id)
        if not existing_entity:
            raise NotFoundError(f"LandingField with id {id} not found")
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        return self.repository.delete(id)
    
    def exists(self, id: UUID) -> bool:
        """Verificar si la entidad existe"""
        return self.repository.exists(id)

    def _validate_create(self, landingfield_data: LandingFieldCreate):
        """Validaciones específicas para creación"""
        # Implementar validaciones de negocio específicas
        pass
    
    def _validate_update(self, landingfield_data: LandingFieldUpdate, existing_entity):
        """Validaciones específicas para actualización"""
        # Implementar validaciones de negocio específicas
        pass
    
    def _validate_delete(self, entity):
        """Validaciones específicas para eliminación"""
        # Implementar validaciones de negocio específicas
        # Por ejemplo, verificar que no tenga relaciones dependientes
        pass
    
    def search(self, search_term: str, fields: List[str]) -> List[LandingFieldResponse]:
        """Buscar entidades en campos específicos"""
        entities = self.repository.search(search_term, fields)
        return [LandingFieldResponse.model_validate(entity) for entity in entities]
    
    def filter_by(self, **filters) -> List[LandingFieldResponse]:
        """Filtrar entidades por campos específicos"""
        entities = self.repository.filter_by(**filters)
        return [LandingFieldResponse.model_validate(entity) for entity in entities]
