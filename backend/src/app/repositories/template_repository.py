from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.template import Template, TemplateStatus


class TemplateRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = Template
    
    def get_by_id(self, id: uuid) -> Optional[Template]:
        """Obtener plantilla por ID (solo activas)"""
        return self.db.query(self.model).filter(
            and_(
                self.model.id == id,
                self.model.is_active == True
            )
        ).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Template]:
        """Obtener todas las plantillas activas con paginación"""
        return self.db.query(self.model).filter(
            self.model.is_active == True
        ).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de plantillas activas"""
        return self.db.query(self.model).filter(
            self.model.is_active == True
        ).count()
    
    def create(self, template_data: Dict[str, Any]) -> Template:
        """Crear nueva plantilla"""
        db_template = self.model(**template_data)
        self.db.add(db_template)
        self.db.commit()
        self.db.refresh(db_template)
        return db_template
    
    def update(self, id: uuid, template_data: Dict[str, Any]) -> Optional[Template]:
        """Actualizar plantilla existente"""
        db_template = self.get_by_id(id)
        if db_template:
            for key, value in template_data.items():
                if hasattr(db_template, key):
                    setattr(db_template, key, value)
            self.db.commit()
            self.db.refresh(db_template)
        return db_template
    
    def delete(self, id: uuid) -> bool:
        """Soft delete de plantilla"""
        db_template = self.get_by_id(id)
        if db_template:
            db_template.is_active = False
            db_template.status = TemplateStatus.ARCHIVED
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la plantilla existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None
    
    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[Template]:
        """Obtener plantillas activas por empresa"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.is_active == True
            )
        ).offset(skip).limit(limit).all()
    
    def count_by_company(self, company_id: str) -> int:
        """Contar plantillas activas por empresa"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.is_active == True
            )
        ).count()
    
    def get_by_company_and_id(self, company_id: str, id: uuid) -> Optional[Template]:
        """Obtener plantilla activa por empresa e ID"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.id == id,
                self.model.is_active == True
            )
        ).first()
    
    def filter_by(self, **filters) -> List[Template]:
        """Filtrar plantillas activas por campos específicos"""
        query = self.db.query(self.model).filter(self.model.is_active == True)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[Template]:
        """Buscar plantillas activas en campos específicos"""
        query = self.db.query(self.model).filter(self.model.is_active == True)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
