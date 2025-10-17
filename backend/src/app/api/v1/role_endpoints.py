from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user

from ...services.role_service import RoleService
from ...schemas.role import RoleCreate, RoleUpdate, RoleResponse

router = APIRouter(
    prefix="/roles",
    tags=["roles"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[RoleResponse])
async def get_roles(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las roles con filtros por empresa"""
    service = RoleService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_role_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de roles con filtros por empresa"""
    service = RoleService(db)
    return {"count": service.count(current_user=current_user)}

@router.get("/{id}", response_model=RoleResponse)
async def get_role(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener role por ID con filtros por empresa"""
    service = RoleService(db)
    return service.get_by_id(str(id), current_user)

@router.post("/", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
async def create_role(
    role_data: RoleCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva role"""
    service = RoleService(db)
    return service.create(role_data, current_user)

@router.put("/{id}", response_model=RoleResponse)
async def update_role(
    id: uuid.UUID,
    role_data: RoleUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar role existente"""
    service = RoleService(db)
    return service.update(id, role_data, current_user)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_role(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Soft delete de role"""
    service = RoleService(db)
    service.delete(id, current_user)
    return None

@router.get("/search", response_model=List[RoleResponse])
async def search_roles(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar roles"""
    service = RoleService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[RoleResponse])
async def filter_roles(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar roles por campos específicos"""
    service = RoleService(db)
    return service.filter_by(**filters)
