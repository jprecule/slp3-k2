from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.metricsdaily_service import MetricsDailyService
from ...schemas.metricsdaily import MetricsDailyCreate, MetricsDailyUpdate, MetricsDailyResponse

router = APIRouter(
    prefix="/metrics_daily",
    tags=["metricsdailys"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[MetricsDailyResponse])
async def get_metricsdailys(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las metricsdailys"""
    service = MetricsDailyService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_metricsdaily_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de metricsdailys"""
    service = MetricsDailyService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=MetricsDailyResponse)
async def get_metricsdaily(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener metricsdaily por ID"""
    service = MetricsDailyService(db)
    return service.get_by_id(id)

@router.post("/", response_model=MetricsDailyResponse, status_code=status.HTTP_201_CREATED)
async def create_metricsdaily(
    metricsdaily_data: MetricsDailyCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva metricsdaily"""
    service = MetricsDailyService(db)
    return service.create(metricsdaily_data)

@router.put("/{id}", response_model=MetricsDailyResponse)
async def update_metricsdaily(
    id: uuid.UUID,
    metricsdaily_data: MetricsDailyUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar metricsdaily existente"""
    service = MetricsDailyService(db)
    return service.update(id, metricsdaily_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_metricsdaily(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar metricsdaily"""
    service = MetricsDailyService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[MetricsDailyResponse])
async def get_metricsdailys_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener metricsdailys por empresa"""
    service = MetricsDailyService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_metricsdaily_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar metricsdailys por empresa"""
    service = MetricsDailyService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=MetricsDailyResponse)
async def get_metricsdaily_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener metricsdaily por empresa e ID"""
    service = MetricsDailyService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_metricsdaily_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar metricsdaily por empresa e ID"""
    service = MetricsDailyService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[MetricsDailyResponse])
async def search_metricsdailys(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar metricsdailys"""
    service = MetricsDailyService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[MetricsDailyResponse])
async def filter_metricsdailys(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar metricsdailys por campos específicos"""
    service = MetricsDailyService(db)
    return service.filter_by(**filters)
