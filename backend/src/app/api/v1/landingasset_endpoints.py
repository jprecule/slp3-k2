from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.landingasset_service import LandingAssetService
from ...schemas.landingasset import LandingAssetCreate, LandingAssetUpdate, LandingAssetResponse

router = APIRouter(
    prefix="/landing_assets",
    tags=["landingassets"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[LandingAssetResponse])
async def get_landingassets(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las landingassets"""
    service = LandingAssetService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_landingasset_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de landingassets"""
    service = LandingAssetService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=LandingAssetResponse)
async def get_landingasset(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener landingasset por ID"""
    service = LandingAssetService(db)
    return service.get_by_id(id)

@router.post("/", response_model=LandingAssetResponse, status_code=status.HTTP_201_CREATED)
async def create_landingasset(
    landingasset_data: LandingAssetCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva landingasset"""
    service = LandingAssetService(db)
    return service.create(landingasset_data)

@router.put("/{id}", response_model=LandingAssetResponse)
async def update_landingasset(
    id: uuid.UUID,
    landingasset_data: LandingAssetUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar landingasset existente"""
    service = LandingAssetService(db)
    return service.update(id, landingasset_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_landingasset(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar landingasset"""
    service = LandingAssetService(db)
    service.delete(id)
    return None

@router.get("/search", response_model=List[LandingAssetResponse])
async def search_landingassets(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar landingassets"""
    service = LandingAssetService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[LandingAssetResponse])
async def filter_landingassets(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar landingassets por campos específicos"""
    service = LandingAssetService(db)
    return service.filter_by(**filters)
