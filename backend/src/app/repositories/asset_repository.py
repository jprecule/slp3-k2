from typing import List, Optional, Dict, Any
import uuid
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from ..domain.entities.base import Base
from ..domain.entities.asset import Asset, AssetStatus

class AssetRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = Asset
    
    def get_by_id(self, id: uuid) -> Optional[Asset]:
        """Obtener entidad por ID (solo activas)"""
        return self.db.query(self.model).filter(
            and_(
                self.model.id == id,
                self.model.status == AssetStatus.ACTIVE
            )
        ).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Asset]:
        """Obtener todas las entidades activas con paginación"""
        return self.db.query(self.model).filter(
            self.model.status == AssetStatus.ACTIVE
        ).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades activas"""
        return self.db.query(self.model).filter(
            self.model.status == AssetStatus.ACTIVE
        ).count()
    
    def create(self, asset_data: Dict[str, Any]) -> Asset:
        """Crear nueva entidad"""
        db_asset = self.model(**asset_data)
        self.db.add(db_asset)
        self.db.commit()
        self.db.refresh(db_asset)
        return db_asset
    
    def update(self, id: uuid, asset_data: Dict[str, Any]) -> Optional[Asset]:
        """Actualizar entidad existente"""
        db_asset = self.get_by_id(id)
        if db_asset:
            for key, value in asset_data.items():
                if hasattr(db_asset, key):
                    setattr(db_asset, key, value)
            self.db.commit()
            self.db.refresh(db_asset)
        return db_asset
    
    def delete(self, id: uuid) -> bool:
        """Eliminar entidad"""
        db_asset = self.get_by_id(id)
        if db_asset:
            self.db.delete(db_asset)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: uuid) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None

    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[Asset]:
        """Obtener entidades activas por empresa"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.status == AssetStatus.ACTIVE
            )
        ).offset(skip).limit(limit).all()
    
    def count_by_company(self, company_id: str) -> int:
        """Contar entidades activas por empresa"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.status == AssetStatus.ACTIVE
            )
        ).count()
    
    def get_by_company_and_id(self, company_id: str, id: uuid) -> Optional[Asset]:
        """Obtener entidad activa por empresa e ID"""
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.id == id,
                self.model.status == AssetStatus.ACTIVE
            )
        ).first()
    
    def delete_by_company_and_id(self, company_id: str, id: uuid) -> bool:
        """Soft delete de entidad por empresa e ID"""
        db_asset = self.get_by_company_and_id(company_id, id)
        if db_asset:
            db_asset.status = AssetStatus.DELETED
            self.db.commit()
            return True
        return False

    def filter_by(self, **filters) -> List[Asset]:
        """Filtrar entidades activas por campos específicos"""
        query = self.db.query(self.model).filter(self.model.status == AssetStatus.ACTIVE)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[Asset]:
        """Buscar entidades activas en campos específicos"""
        query = self.db.query(self.model).filter(self.model.status == AssetStatus.ACTIVE)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{search_term}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
