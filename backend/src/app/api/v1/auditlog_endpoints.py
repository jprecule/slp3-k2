from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.auditlog_service import AuditLogService
from ...schemas.auditlog import AuditLogCreate, AuditLogUpdate, AuditLogResponse

router = APIRouter(
    prefix="/audit_logs",
    tags=["auditlogs"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[AuditLogResponse])
async def get_auditlogs(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las auditlogs"""
    service = AuditLogService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_auditlog_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de auditlogs"""
    service = AuditLogService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=AuditLogResponse)
async def get_auditlog(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener auditlog por ID"""
    service = AuditLogService(db)
    return service.get_by_id(id)

@router.post("/", response_model=AuditLogResponse, status_code=status.HTTP_201_CREATED)
async def create_auditlog(
    auditlog_data: AuditLogCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva auditlog"""
    service = AuditLogService(db)
    return service.create(auditlog_data)

@router.put("/{id}", response_model=AuditLogResponse)
async def update_auditlog(
    id: uuid.UUID,
    auditlog_data: AuditLogUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar auditlog existente"""
    service = AuditLogService(db)
    return service.update(id, auditlog_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_auditlog(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar auditlog"""
    service = AuditLogService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[AuditLogResponse])
async def get_auditlogs_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener auditlogs por empresa"""
    service = AuditLogService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_auditlog_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar auditlogs por empresa"""
    service = AuditLogService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=AuditLogResponse)
async def get_auditlog_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener auditlog por empresa e ID"""
    service = AuditLogService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_auditlog_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar auditlog por empresa e ID"""
    service = AuditLogService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[AuditLogResponse])
async def search_auditlogs(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar auditlogs"""
    service = AuditLogService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[AuditLogResponse])
async def filter_auditlogs(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar auditlogs por campos específicos"""
    service = AuditLogService(db)
    return service.filter_by(**filters)
