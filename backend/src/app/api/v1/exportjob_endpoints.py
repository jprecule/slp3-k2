from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.exportjob_service import ExportJobService
from ...schemas.exportjob import ExportJobCreate, ExportJobUpdate, ExportJobResponse

router = APIRouter(
    prefix="/export_jobs",
    tags=["exportjobs"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[ExportJobResponse])
async def get_exportjobs(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las exportjobs"""
    service = ExportJobService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_exportjob_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de exportjobs"""
    service = ExportJobService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=ExportJobResponse)
async def get_exportjob(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener exportjob por ID"""
    service = ExportJobService(db)
    return service.get_by_id(id)

@router.post("/", response_model=ExportJobResponse, status_code=status.HTTP_201_CREATED)
async def create_exportjob(
    exportjob_data: ExportJobCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva exportjob"""
    service = ExportJobService(db)
    return service.create(exportjob_data)

@router.put("/{id}", response_model=ExportJobResponse)
async def update_exportjob(
    id: uuid.UUID,
    exportjob_data: ExportJobUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar exportjob existente"""
    service = ExportJobService(db)
    return service.update(id, exportjob_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_exportjob(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar exportjob"""
    service = ExportJobService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[ExportJobResponse])
async def get_exportjobs_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener exportjobs por empresa"""
    service = ExportJobService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_exportjob_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar exportjobs por empresa"""
    service = ExportJobService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=ExportJobResponse)
async def get_exportjob_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener exportjob por empresa e ID"""
    service = ExportJobService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_exportjob_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar exportjob por empresa e ID"""
    service = ExportJobService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[ExportJobResponse])
async def search_exportjobs(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar exportjobs"""
    service = ExportJobService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[ExportJobResponse])
async def filter_exportjobs(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar exportjobs por campos específicos"""
    service = ExportJobService(db)
    return service.filter_by(**filters)
