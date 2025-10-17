from typing import List, Optional, Dict, Any
import uuid
from uuid import UUID
from sqlalchemy.orm import Session
from ..repositories.base import BaseRepository
from ..repositories.emailsend_repository import EmailSendRepository
from ..schemas import EmailSendCreate, EmailSendUpdate, EmailSendResponse
from ..exceptions import NotFoundError, ValidationError

class EmailSendService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = EmailSendRepository(db)
    
    def get_by_id(self, id: UUID) -> Optional[EmailSendResponse]:
        """Obtener entidad por ID"""
        entity = self.repository.get_by_id(id)
        if not entity:
            raise NotFoundError(f"EmailSend with id {id} not found")
        return EmailSendResponse.model_validate(entity)
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[EmailSendResponse]:
        """Obtener todas las entidades con paginación"""
        entities = self.repository.get_all(skip=skip, limit=limit)
        return [EmailSendResponse.model_validate(entity) for entity in entities]
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.repository.count()
    
    def create(self, emailsend_data: EmailSendCreate) -> EmailSendResponse:
        """Crear nueva entidad"""
        # Validaciones de negocio
        self._validate_create(emailsend_data)
        
        # Convertir a dict para el repositorio
        data_dict = emailsend_data.dict()
        
        # Crear entidad
        entity = self.repository.create(data_dict)
        return EmailSendResponse.model_validate(entity)
    
    def update(self, id: UUID, emailsend_data: EmailSendUpdate) -> EmailSendResponse:
        """Actualizar entidad existente"""
        # Verificar que existe
        existing_entity = self.repository.get_by_id(id)
        if not existing_entity:
            raise NotFoundError(f"EmailSend with id {id} not found")
        
        # Validaciones de negocio
        self._validate_update(emailsend_data, existing_entity)
        
        # Convertir a dict para el repositorio
        data_dict = emailsend_data.dict(exclude_unset=True)
        
        # Actualizar entidad
        entity = self.repository.update(id, data_dict)
        return EmailSendResponse.model_validate(entity)
    
    def delete(self, id: UUID) -> bool:
        """Eliminar entidad"""
        # Verificar que existe
        existing_entity = self.repository.get_by_id(id)
        if not existing_entity:
            raise NotFoundError(f"EmailSend with id {id} not found")
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        return self.repository.delete(id)
    
    def exists(self, id: UUID) -> bool:
        """Verificar si la entidad existe"""
        return self.repository.exists(id)

    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[EmailSendResponse]:
        """Obtener entidades por empresa"""
        entities = self.repository.get_by_company(company_id, skip=skip, limit=limit)
        return [EmailSendResponse.model_validate(entity) for entity in entities]
    
    def count_by_company(self, company_id: str) -> int:
        """Contar entidades por empresa"""
        return self.repository.count_by_company(company_id)
    
    def get_by_company_and_id(self, company_id: str, id: UUID) -> Optional[EmailSendResponse]:
        """Obtener entidad por empresa e ID"""
        entity = self.repository.get_by_company_and_id(company_id, id)
        if not entity:
            raise NotFoundError(f"EmailSend with id {id} not found in company {company_id}")
        return EmailSendResponse.model_validate(entity)
    
    def delete_by_company_and_id(self, company_id: str, id: UUID) -> bool:
        """Eliminar entidad por empresa e ID"""
        # Verificar que existe en la empresa
        existing_entity = self.repository.get_by_company_and_id(company_id, id)
        if not existing_entity:
            raise NotFoundError(f"EmailSend with id {id} not found in company {company_id}")
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        return self.repository.delete_by_company_and_id(company_id, id)

    def _validate_create(self, emailsend_data: EmailSendCreate):
        """Validaciones específicas para creación"""
        # Implementar validaciones de negocio específicas
        pass
    
    def _validate_update(self, emailsend_data: EmailSendUpdate, existing_entity):
        """Validaciones específicas para actualización"""
        # Implementar validaciones de negocio específicas
        pass
    
    def _validate_delete(self, entity):
        """Validaciones específicas para eliminación"""
        # Implementar validaciones de negocio específicas
        # Por ejemplo, verificar que no tenga relaciones dependientes
        pass
    
    def search(self, search_term: str, fields: List[str]) -> List[EmailSendResponse]:
        """Buscar entidades en campos específicos"""
        entities = self.repository.search(search_term, fields)
        return [EmailSendResponse.model_validate(entity) for entity in entities]
    
    def filter_by(self, **filters) -> List[EmailSendResponse]:
        """Filtrar entidades por campos específicos"""
        entities = self.repository.filter_by(**filters)
        return [EmailSendResponse.model_validate(entity) for entity in entities]
