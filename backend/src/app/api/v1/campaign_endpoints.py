from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.campaign_service import CampaignService
from ...schemas.campaign import CampaignCreate, CampaignUpdate, CampaignResponse
from ...schemas.landing import LandingResponse

router = APIRouter(
    prefix="/campaigns",
    tags=["campaigns"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[CampaignResponse])
async def get_campaigns(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las campaigns con filtros por empresa"""
    service = CampaignService(db)
    return service.get_all(current_user=current_user, skip=skip, limit=limit)

@router.get("/count")
async def get_campaign_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de campaigns con filtros por empresa"""
    service = CampaignService(db)
    return {"count": service.count(current_user=current_user)}

@router.get("/{id}", response_model=CampaignResponse)
async def get_campaign(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener campaign por ID con filtros por empresa"""
    service = CampaignService(db)
    return service.get_by_id(str(id), current_user)

@router.post("/", response_model=CampaignResponse, status_code=status.HTTP_201_CREATED)
async def create_campaign(
    campaign_data: CampaignCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva campaign"""
    service = CampaignService(db)
    return service.create(campaign_data, current_user)

@router.put("/{id}", response_model=CampaignResponse)
async def update_campaign(
    id: uuid.UUID,
    campaign_data: CampaignUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar campaign existente"""
    service = CampaignService(db)
    return service.update(id, campaign_data, current_user)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_campaign(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Soft delete de campaign"""
    service = CampaignService(db)
    service.delete(id, current_user)
    return None

# Nuevos endpoints para gestión de landings
@router.get("/{id}/landings/", response_model=List[LandingResponse])
async def get_campaign_landings(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener landing pages de una campaña"""
    service = CampaignService(db)
    return service.get_landings(id, current_user)

@router.post("/{id}/landings/", response_model=CampaignResponse)
async def associate_landings_to_campaign(
    id: uuid.UUID,
    landing_ids: List[uuid.UUID],
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Asociar landing pages a una campaña"""
    service = CampaignService(db)
    return service.associate_landings(id, landing_ids, current_user)

@router.get("/available-landings/", response_model=List[LandingResponse])
async def get_available_landings(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener landing pages disponibles para asociar a campañas"""
    service = CampaignService(db)
    return service.get_available_landings(current_user)
