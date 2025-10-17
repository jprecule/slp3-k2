from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.lead_service import LeadService
from ...schemas.lead import LeadCreate, LeadUpdate, LeadResponse

router = APIRouter(
    prefix="/leads",
    tags=["leads"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[LeadResponse])
async def get_leads(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las leads"""
    service = LeadService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_lead_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de leads"""
    service = LeadService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=LeadResponse)
async def get_lead(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener lead por ID"""
    service = LeadService(db)
    return service.get_by_id(id)

@router.post("/", response_model=LeadResponse, status_code=status.HTTP_201_CREATED)
async def create_lead(
    lead_data: LeadCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva lead"""
    service = LeadService(db)
    return service.create(lead_data)

@router.put("/{id}", response_model=LeadResponse)
async def update_lead(
    id: uuid.UUID,
    lead_data: LeadUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar lead existente"""
    service = LeadService(db)
    return service.update(id, lead_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_lead(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar lead"""
    service = LeadService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[LeadResponse])
async def get_leads_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener leads por empresa"""
    service = LeadService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_lead_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar leads por empresa"""
    service = LeadService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=LeadResponse)
async def get_lead_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener lead por empresa e ID"""
    service = LeadService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_lead_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar lead por empresa e ID"""
    service = LeadService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[LeadResponse])
async def search_leads(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar leads"""
    service = LeadService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[LeadResponse])
async def filter_leads(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar leads por campos específicos"""
    service = LeadService(db)
    return service.filter_by(**filters)
