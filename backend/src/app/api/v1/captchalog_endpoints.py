from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.captchalog_service import CaptchaLogService
from ...schemas.captchalog import CaptchaLogCreate, CaptchaLogUpdate, CaptchaLogResponse

router = APIRouter(
    prefix="/captcha_logs",
    tags=["captchalogs"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[CaptchaLogResponse])
async def get_captchalogs(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las captchalogs"""
    service = CaptchaLogService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_captchalog_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de captchalogs"""
    service = CaptchaLogService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=CaptchaLogResponse)
async def get_captchalog(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener captchalog por ID"""
    service = CaptchaLogService(db)
    return service.get_by_id(id)

@router.post("/", response_model=CaptchaLogResponse, status_code=status.HTTP_201_CREATED)
async def create_captchalog(
    captchalog_data: CaptchaLogCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva captchalog"""
    service = CaptchaLogService(db)
    return service.create(captchalog_data)

@router.put("/{id}", response_model=CaptchaLogResponse)
async def update_captchalog(
    id: uuid.UUID,
    captchalog_data: CaptchaLogUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar captchalog existente"""
    service = CaptchaLogService(db)
    return service.update(id, captchalog_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_captchalog(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar captchalog"""
    service = CaptchaLogService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[CaptchaLogResponse])
async def get_captchalogs_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener captchalogs por empresa"""
    service = CaptchaLogService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_captchalog_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar captchalogs por empresa"""
    service = CaptchaLogService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=CaptchaLogResponse)
async def get_captchalog_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener captchalog por empresa e ID"""
    service = CaptchaLogService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_captchalog_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar captchalog por empresa e ID"""
    service = CaptchaLogService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[CaptchaLogResponse])
async def search_captchalogs(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar captchalogs"""
    service = CaptchaLogService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[CaptchaLogResponse])
async def filter_captchalogs(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar captchalogs por campos específicos"""
    service = CaptchaLogService(db)
    return service.filter_by(**filters)
