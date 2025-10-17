from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.emailsend_service import EmailSendService
from ...schemas.emailsend import EmailSendCreate, EmailSendUpdate, EmailSendResponse

router = APIRouter(
    prefix="/email_sends",
    tags=["emailsends"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[EmailSendResponse])
async def get_emailsends(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las emailsends"""
    service = EmailSendService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_emailsend_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de emailsends"""
    service = EmailSendService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=EmailSendResponse)
async def get_emailsend(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailsend por ID"""
    service = EmailSendService(db)
    return service.get_by_id(id)

@router.post("/", response_model=EmailSendResponse, status_code=status.HTTP_201_CREATED)
async def create_emailsend(
    emailsend_data: EmailSendCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva emailsend"""
    service = EmailSendService(db)
    return service.create(emailsend_data)

@router.put("/{id}", response_model=EmailSendResponse)
async def update_emailsend(
    id: uuid.UUID,
    emailsend_data: EmailSendUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar emailsend existente"""
    service = EmailSendService(db)
    return service.update(id, emailsend_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_emailsend(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar emailsend"""
    service = EmailSendService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[EmailSendResponse])
async def get_emailsends_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailsends por empresa"""
    service = EmailSendService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_emailsend_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar emailsends por empresa"""
    service = EmailSendService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=EmailSendResponse)
async def get_emailsend_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailsend por empresa e ID"""
    service = EmailSendService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_emailsend_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar emailsend por empresa e ID"""
    service = EmailSendService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[EmailSendResponse])
async def search_emailsends(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar emailsends"""
    service = EmailSendService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[EmailSendResponse])
async def filter_emailsends(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar emailsends por campos específicos"""
    service = EmailSendService(db)
    return service.filter_by(**filters)
