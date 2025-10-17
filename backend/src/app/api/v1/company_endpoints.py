from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user
from ...services.company_service import CompanyService
from ...schemas.company import CompanyCreate, CompanyUpdate, CompanyResponse

router = APIRouter(
    prefix="/companies",
    tags=["companys"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[CompanyResponse])
async def get_companies(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las companies con filtros por empresa"""
    service = CompanyService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/with-counts")
async def get_companies_with_counts(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las companies con conteos de usuarios, campañas y landings"""
    service = CompanyService(db)
    return service.get_all_with_counts(skip=skip, limit=limit)

@router.get("/count")
async def get_company_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de companies con filtros por empresa"""
    service = CompanyService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=CompanyResponse)
async def get_company(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener company por ID con filtros por empresa"""
    service = CompanyService(db)
    return service.get_by_id(id)

@router.post("/", response_model=CompanyResponse, status_code=status.HTTP_201_CREATED)
async def create_company(
    company_data: CompanyCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva company"""
    service = CompanyService(db)
    return service.create(company_data, current_user)

@router.put("/{id}", response_model=CompanyResponse)
async def update_company(
    id: uuid.UUID,
    company_data: CompanyUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar company existente"""
    service = CompanyService(db)
    return service.update(id, company_data, current_user)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_company(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Soft delete de company"""
    service = CompanyService(db)
    service.delete(id, current_user)
    return None


@router.get("/search", response_model=List[CompanyResponse])
async def search_companies(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar companies"""
    service = CompanyService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[CompanyResponse])
async def filter_companies(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar companies por campos específicos"""
    service = CompanyService(db)
    return service.filter_by(**filters)
