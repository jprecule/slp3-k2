from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.emailqueue_service import EmailQueueService
from ...schemas.emailqueue import EmailQueueCreate, EmailQueueUpdate, EmailQueueResponse

router = APIRouter(
    prefix="/email_queue",
    tags=["emailqueues"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[EmailQueueResponse])
async def get_emailqueues(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las emailqueues"""
    service = EmailQueueService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_emailqueue_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de emailqueues"""
    service = EmailQueueService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=EmailQueueResponse)
async def get_emailqueue(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailqueue por ID"""
    service = EmailQueueService(db)
    return service.get_by_id(id)

@router.post("/", response_model=EmailQueueResponse, status_code=status.HTTP_201_CREATED)
async def create_emailqueue(
    emailqueue_data: EmailQueueCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva emailqueue"""
    service = EmailQueueService(db)
    return service.create(emailqueue_data)

@router.put("/{id}", response_model=EmailQueueResponse)
async def update_emailqueue(
    id: uuid.UUID,
    emailqueue_data: EmailQueueUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar emailqueue existente"""
    service = EmailQueueService(db)
    return service.update(id, emailqueue_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_emailqueue(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar emailqueue"""
    service = EmailQueueService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[EmailQueueResponse])
async def get_emailqueues_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailqueues por empresa"""
    service = EmailQueueService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_emailqueue_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar emailqueues por empresa"""
    service = EmailQueueService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=EmailQueueResponse)
async def get_emailqueue_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailqueue por empresa e ID"""
    service = EmailQueueService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_emailqueue_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar emailqueue por empresa e ID"""
    service = EmailQueueService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[EmailQueueResponse])
async def search_emailqueues(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar emailqueues"""
    service = EmailQueueService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[EmailQueueResponse])
async def filter_emailqueues(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar emailqueues por campos específicos"""
    service = EmailQueueService(db)
    return service.filter_by(**filters)
