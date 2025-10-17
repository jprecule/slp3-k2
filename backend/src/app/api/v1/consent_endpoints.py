from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.consent_service import ConsentService
from ...schemas.consent import ConsentCreate, ConsentUpdate, ConsentResponse

router = APIRouter(
    prefix="/consents",
    tags=["consents"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[ConsentResponse])
async def get_consents(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las consents"""
    service = ConsentService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_consent_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de consents"""
    service = ConsentService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=ConsentResponse)
async def get_consent(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener consent por ID"""
    service = ConsentService(db)
    return service.get_by_id(id)

@router.post("/", response_model=ConsentResponse, status_code=status.HTTP_201_CREATED)
async def create_consent(
    consent_data: ConsentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva consent"""
    service = ConsentService(db)
    return service.create(consent_data)

@router.put("/{id}", response_model=ConsentResponse)
async def update_consent(
    id: uuid.UUID,
    consent_data: ConsentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar consent existente"""
    service = ConsentService(db)
    return service.update(id, consent_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_consent(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar consent"""
    service = ConsentService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[ConsentResponse])
async def get_consents_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener consents por empresa"""
    service = ConsentService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_consent_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar consents por empresa"""
    service = ConsentService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=ConsentResponse)
async def get_consent_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener consent por empresa e ID"""
    service = ConsentService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_consent_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar consent por empresa e ID"""
    service = ConsentService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[ConsentResponse])
async def search_consents(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar consents"""
    service = ConsentService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[ConsentResponse])
async def filter_consents(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar consents por campos específicos"""
    service = ConsentService(db)
    return service.filter_by(**filters)
