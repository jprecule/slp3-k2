from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status, File, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user
from ...core.authorization import CurrentUser

from ...services.asset_service import AssetService
from ...services.storage_service import StorageService
from ...schemas.asset import AssetCreate, AssetUpdate, AssetResponse
from ...config import settings

router = APIRouter(
    prefix="/assets",
    tags=["assets"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[AssetResponse])
async def get_assets(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las assets con filtros por empresa"""
    service = AssetService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_asset_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de assets con filtros por empresa"""
    service = AssetService(db)
    return {"count": service.count()}

@router.get("/quota")
async def get_quota_info(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener información de cuota de la empresa"""
    if not current_user:
        raise HTTPException(status_code=401, detail="Usuario no autenticado")
    
    # Obtener cuota específica de la empresa
    from ...domain.entities.company import Company
    company = db.query(Company).filter(Company.id == current_user.company_id).first()
    company_quota = company.storage_quota if company else None
    
    storage_service = StorageService()
    usage = storage_service.get_company_usage(str(current_user.company_id), company_quota)
    
    return usage

@router.get("/{id}", response_model=AssetResponse)
async def get_asset(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener asset por ID con filtros por empresa"""
    service = AssetService(db)
    return service.get_by_id(str(id), current_user)

@router.post("/", response_model=AssetResponse, status_code=status.HTTP_201_CREATED)
async def create_asset(
    asset_data: AssetCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Crear nueva asset"""
    service = AssetService(db)
    return service.create(asset_data, current_user)

@router.put("/{id}", response_model=AssetResponse)
async def update_asset(
    id: uuid.UUID,
    asset_data: AssetUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar asset existente"""
    service = AssetService(db)
    return service.update(id, asset_data, current_user)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_asset(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Soft delete de asset"""
    service = AssetService(db)
    service.delete(id, current_user)
    return None

@router.get("/company/{company_id}", response_model=List[AssetResponse])
async def get_assets_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener assets por empresa"""
    service = AssetService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_asset_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar assets por empresa"""
    service = AssetService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=AssetResponse)
async def get_asset_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener asset por empresa e ID"""
    service = AssetService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_asset_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar asset por empresa e ID"""
    service = AssetService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[AssetResponse])
async def search_assets(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar assets"""
    service = AssetService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[AssetResponse])
async def filter_assets(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar assets por campos específicos"""
    service = AssetService(db)
    return service.filter_by(**filters)

@router.post("/upload", response_model=AssetResponse)
async def upload_asset(
    file: UploadFile = File(...),
    asset_type: str = "images",
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user)
):
    """Subir nuevo asset"""
    storage_service = StorageService()
    
    # Obtener cuota específica de la empresa
    from ...domain.entities.company import Company
    company = db.query(Company).filter(Company.id == current_user.company_id).first()
    company_quota = company.storage_quota if company else None
    
    # Guardar archivo
    file_data = await storage_service.save_file(
        file, 
        str(current_user.company_id),
        asset_type,
        company_quota
    )
    
    # Crear registro en BD
    asset_service = AssetService(db)
    asset_data = {
        "company_id": current_user.company_id,
        "name": file_data["original_filename"],
        "file_path": file_data["file_path"],
        "file_type": asset_type,
        "file_size": file_data["file_size"],
        "mime_type": file_data["mime_type"]
    }
    
    asset = asset_service.create(asset_data, current_user)
    return asset

@router.get("/{asset_id}/download")
async def download_asset(
    asset_id: str,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user)
):
    """Descargar asset con control de acceso"""
    asset_service = AssetService(db)
    asset = asset_service.get_by_id(str(asset_id), current_user)
    
    if not asset:
        raise HTTPException(status_code=404, detail="Asset no encontrado")
    
    # Verificar que el asset pertenece a la empresa del usuario
    if str(asset.company_id) != str(current_user.company_id):
        raise HTTPException(status_code=403, detail="Acceso denegado")
    
    storage_service = StorageService()
    file_path = storage_service.get_file_path(
        str(asset.company_id), 
        asset.file_path
    )
    
    if not file_path:
        raise HTTPException(status_code=404, detail="Archivo no encontrado")
    
