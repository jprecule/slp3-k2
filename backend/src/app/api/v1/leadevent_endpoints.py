from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.leadevent_service import LeadEventService
from ...schemas.leadevent import LeadEventCreate, LeadEventUpdate, LeadEventResponse

router = APIRouter(
    prefix="/lead_events",
    tags=["leadevents"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[LeadEventResponse])
async def get_leadevents(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las leadevents"""
    service = LeadEventService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_leadevent_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de leadevents"""
    service = LeadEventService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=LeadEventResponse)
async def get_leadevent(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener leadevent por ID"""
    service = LeadEventService(db)
    return service.get_by_id(id)

@router.post("/", response_model=LeadEventResponse, status_code=status.HTTP_201_CREATED)
async def create_leadevent(
    leadevent_data: LeadEventCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva leadevent"""
    service = LeadEventService(db)
    return service.create(leadevent_data)

@router.put("/{id}", response_model=LeadEventResponse)
async def update_leadevent(
    id: uuid.UUID,
    leadevent_data: LeadEventUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar leadevent existente"""
    service = LeadEventService(db)
    return service.update(id, leadevent_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_leadevent(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar leadevent"""
    service = LeadEventService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[LeadEventResponse])
async def get_leadevents_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener leadevents por empresa"""
    service = LeadEventService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_leadevent_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar leadevents por empresa"""
    service = LeadEventService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=LeadEventResponse)
async def get_leadevent_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener leadevent por empresa e ID"""
    service = LeadEventService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_leadevent_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar leadevent por empresa e ID"""
    service = LeadEventService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[LeadEventResponse])
async def search_leadevents(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar leadevents"""
    service = LeadEventService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[LeadEventResponse])
async def filter_leadevents(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar leadevents por campos específicos"""
    service = LeadEventService(db)
    return service.filter_by(**filters)
