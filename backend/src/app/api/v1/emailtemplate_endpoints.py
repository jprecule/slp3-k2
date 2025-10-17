from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.emailtemplate_service import EmailTemplateService
from ...schemas.emailtemplate import EmailTemplateCreate, EmailTemplateUpdate, EmailTemplateResponse

router = APIRouter(
    prefix="/email_templates",
    tags=["emailtemplates"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[EmailTemplateResponse])
async def get_emailtemplates(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las emailtemplates"""
    service = EmailTemplateService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_emailtemplate_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de emailtemplates"""
    service = EmailTemplateService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=EmailTemplateResponse)
async def get_emailtemplate(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailtemplate por ID"""
    service = EmailTemplateService(db)
    return service.get_by_id(id)

@router.post("/", response_model=EmailTemplateResponse, status_code=status.HTTP_201_CREATED)
async def create_emailtemplate(
    emailtemplate_data: EmailTemplateCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva emailtemplate"""
    service = EmailTemplateService(db)
    return service.create(emailtemplate_data)

@router.put("/{id}", response_model=EmailTemplateResponse)
async def update_emailtemplate(
    id: uuid.UUID,
    emailtemplate_data: EmailTemplateUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar emailtemplate existente"""
    service = EmailTemplateService(db)
    return service.update(id, emailtemplate_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_emailtemplate(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar emailtemplate"""
    service = EmailTemplateService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[EmailTemplateResponse])
async def get_emailtemplates_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailtemplates por empresa"""
    service = EmailTemplateService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_emailtemplate_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar emailtemplates por empresa"""
    service = EmailTemplateService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=EmailTemplateResponse)
async def get_emailtemplate_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener emailtemplate por empresa e ID"""
    service = EmailTemplateService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_emailtemplate_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar emailtemplate por empresa e ID"""
    service = EmailTemplateService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[EmailTemplateResponse])
async def search_emailtemplates(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar emailtemplates"""
    service = EmailTemplateService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[EmailTemplateResponse])
async def filter_emailtemplates(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar emailtemplates por campos específicos"""
    service = EmailTemplateService(db)
    return service.filter_by(**filters)
