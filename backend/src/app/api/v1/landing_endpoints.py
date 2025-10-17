from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.landing_service import LandingService
from ...schemas.landing import LandingCreate, LandingUpdate, LandingResponse

router = APIRouter(
    prefix="/landings",
    tags=["landings"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[LandingResponse])
async def get_landings(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las landing pages con filtros por empresa"""
    service = LandingService(db)
    return service.get_all(current_user=current_user, skip=skip, limit=limit)

@router.get("/count")
async def get_landing_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de landing pages con filtros por empresa"""
    service = LandingService(db)
    return {"count": service.count(current_user=current_user)}

@router.get("/{id}", response_model=LandingResponse)
async def get_landing(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener landing page por ID con filtros por empresa"""
    service = LandingService(db)
    return service.get_by_id(str(id), current_user)

@router.post("/", response_model=LandingResponse, status_code=status.HTTP_201_CREATED)
async def create_landing(
    landing_data: LandingCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva landing page"""
    service = LandingService(db)
    return service.create(landing_data, current_user)

@router.put("/{id}", response_model=LandingResponse)
async def update_landing(
    id: uuid.UUID,
    landing_data: LandingUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar landing page existente"""
    service = LandingService(db)
    return service.update(id, landing_data, current_user)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_landing(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Soft delete de landing page"""
    service = LandingService(db)
    service.delete(id, current_user)
    return None

@router.get("/company/{company_id}", response_model=List[LandingResponse])
async def get_landings_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener landings por empresa"""
    service = LandingService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_landing_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar landings por empresa"""
    service = LandingService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=LandingResponse)
async def get_landing_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener landing por empresa e ID"""
    service = LandingService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_landing_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar landing por empresa e ID"""
    service = LandingService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[LandingResponse])
async def search_landings(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar landings"""
    service = LandingService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[LandingResponse])
async def filter_landings(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar landings por campos específicos"""
    service = LandingService(db)
    return service.filter_by(**filters)
