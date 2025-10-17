from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.user_service import UserService
from ...schemas.user import UserCreate, UserUpdate, UserResponse

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[UserResponse])
async def get_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las users con filtros por empresa"""
    service = UserService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_user_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de users con filtros por empresa"""
    service = UserService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=UserResponse)
async def get_user(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener user por ID con filtros por empresa"""
    service = UserService(db)
    return service.get_by_id(str(id), current_user)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva user"""
    service = UserService(db)
    return service.create(user_data, current_user)

@router.put("/{id}", response_model=UserResponse)
async def update_user(
    id: uuid.UUID,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar user existente"""
    service = UserService(db)
    return service.update(id, user_data, current_user)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Soft delete de user"""
    service = UserService(db)
    service.delete(id, current_user)
    return None

@router.get("/company/{company_id}", response_model=List[UserResponse])
async def get_users_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener users por empresa"""
    service = UserService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_user_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar users por empresa"""
    service = UserService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=UserResponse)
async def get_user_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener user por empresa e ID"""
    service = UserService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar user por empresa e ID"""
    service = UserService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[UserResponse])
async def search_users(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar users"""
    service = UserService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[UserResponse])
async def filter_users(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar users por campos específicos"""
    service = UserService(db)
    return service.filter_by(**filters)
