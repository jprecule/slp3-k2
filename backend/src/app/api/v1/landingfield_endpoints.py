from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.landingfield_service import LandingFieldService
from ...schemas.landingfield import LandingFieldCreate, LandingFieldUpdate, LandingFieldResponse

router = APIRouter(
    prefix="/landing_fields",
    tags=["landingfields"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[LandingFieldResponse])
async def get_landingfields(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las landingfields"""
    service = LandingFieldService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_landingfield_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de landingfields"""
    service = LandingFieldService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=LandingFieldResponse)
async def get_landingfield(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener landingfield por ID"""
    service = LandingFieldService(db)
    return service.get_by_id(id)

@router.post("/", response_model=LandingFieldResponse, status_code=status.HTTP_201_CREATED)
async def create_landingfield(
    landingfield_data: LandingFieldCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva landingfield"""
    service = LandingFieldService(db)
    return service.create(landingfield_data)

@router.put("/{id}", response_model=LandingFieldResponse)
async def update_landingfield(
    id: uuid.UUID,
    landingfield_data: LandingFieldUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar landingfield existente"""
    service = LandingFieldService(db)
    return service.update(id, landingfield_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_landingfield(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar landingfield"""
    service = LandingFieldService(db)
    service.delete(id)
    return None

@router.get("/search", response_model=List[LandingFieldResponse])
async def search_landingfields(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar landingfields"""
    service = LandingFieldService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[LandingFieldResponse])
async def filter_landingfields(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar landingfields por campos específicos"""
    service = LandingFieldService(db)
    return service.filter_by(**filters)
