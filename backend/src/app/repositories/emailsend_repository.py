from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.emailsend import EmailSend

class EmailSendRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = EmailSend
    
    def get_by_id(self, id: uuid) -> Optional[EmailSend]:
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[EmailSend]:
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, emailsend_data: Dict[str, Any]) -> EmailSend:
        """Crear nueva entidad"""
        db_emailsend = self.model(**emailsend_data)
        self.db.add(db_emailsend)
        self.db.commit()
        self.db.refresh(db_emailsend)
        return db_emailsend
    
    def update(self, id: uuid, emailsend_data: Dict[str, Any]) -> Optional[EmailSend]:
        """Actualizar entidad existente"""
        db_emailsend = self.get_by_id(id)
        if db_emailsend:
            for key, value in emailsend_data.items():
                if hasattr(db_emailsend, key):
                    setattr(db_emailsend, key, value)
            self.db.commit()
            self.db.refresh(db_emailsend)
        return db_emailsend
    
    def delete(self, id: uuid) -> bool:
        """Eliminar entidad"""
        db_emailsend = self.get_by_id(id)
        if db_emailsend:
            self.db.delete(db_emailsend)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None

    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[EmailSend]:
        """Obtener entidades por empresa"""
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).offset(skip).limit(limit).all()
    
    def count_by_company(self, company_id: str) -> int:
        """Contar entidades por empresa"""
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).count()
    
    def get_by_company_and_id(self, company_id: str, id: uuid) -> Optional[EmailSend]:
        """Obtener entidad por empresa e ID"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.id == id
            )
        ).first()
    
    def delete_by_company_and_id(self, company_id: str, id: uuid) -> bool:
        """Eliminar entidad por empresa e ID"""
        db_emailsend = self.get_by_company_and_id(company_id, id)
        if db_emailsend:
            self.db.delete(db_emailsend)
            self.db.commit()
            return True
        return False

    def filter_by(self, **filters) -> List[EmailSend]:
        """Filtrar entidades por campos específicos"""
        query = self.db.query(self.model)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[EmailSend]:
        """Buscar entidades en campos específicos"""
        query = self.db.query(self.model)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
