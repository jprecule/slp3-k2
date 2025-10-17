from typing import List, Optional
import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from ...dependencies import get_db, get_current_user
from ...core.authorization import CurrentUser

from ...services.template_service import TemplateService
from ...schemas.template import (
    TemplateCreate, TemplateUpdate, TemplateResponse,
    TemplateCompileRequest, TemplateCompileResponse
)

router = APIRouter(
    prefix="/templates",
    tags=["templates"],
    responses={404: {"description": "Not found"}},
)

@router.get("/", response_model=List[TemplateResponse])
async def get_templates(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener todas las plantillas con filtros por empresa"""
    service = TemplateService(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_template_count(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar total de plantillas con filtros por empresa"""
    service = TemplateService(db)
    return {"count": service.count()}

@router.get("/{id}", response_model=TemplateResponse)
async def get_template(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener plantilla por ID con filtros por empresa"""
    service = TemplateService(db)
    return service.get_by_id(id)

@router.post("/", response_model=TemplateResponse, status_code=status.HTTP_201_CREATED)
async def create_template(
    template_data: TemplateCreate,
    db: Session = Depends(get_db),
    current_user: CurrentUser = Depends(get_current_user)
):
    """Crear nueva plantilla"""
    service = TemplateService(db)
    
    # Asignar company_id del usuario actual
    template_data.company_id = current_user.company_id
    
    return service.create(template_data)

@router.put("/{id}", response_model=TemplateResponse)
async def update_template(
    id: uuid.UUID,
    template_data: TemplateUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Actualizar plantilla existente"""
    service = TemplateService(db)
    return service.update(id, template_data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_template(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Soft delete de plantilla"""
    service = TemplateService(db)
    service.delete(id)
    return None

@router.get("/company/{company_id}", response_model=List[TemplateResponse])
async def get_templates_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener plantillas por empresa"""
    service = TemplateService(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{company_id}/count")
async def get_template_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Contar plantillas por empresa"""
    service = TemplateService(db)
    return {"count": service.count_by_company(company_id)}

@router.get("/company/{company_id}/{id}", response_model=TemplateResponse)
async def get_template_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Obtener plantilla por empresa e ID"""
    service = TemplateService(db)
    return service.get_by_company_and_id(company_id, id)

@router.delete("/company/{company_id}/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_template_by_company_and_id(
    company_id: str,
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Eliminar plantilla por empresa e ID"""
    service = TemplateService(db)
    service.delete_by_company_and_id(company_id, id)
    return None

@router.get("/search", response_model=List[TemplateResponse])
async def search_templates(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Buscar plantillas"""
    service = TemplateService(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[TemplateResponse])
async def filter_templates(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user),
    **filters
):
    """Filtrar plantillas por campos específicos"""
    service = TemplateService(db)
    return service.filter_by(**filters)

@router.get("/{id}/preview")
async def get_template_preview(
    id: uuid.UUID,
    variables: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Preview de plantilla"""
    service = TemplateService(db)
    
    # Parsear variables si se proporcionan
    template_variables = {}
    if variables:
        try:
            import json
            template_variables = json.loads(variables)
        except:
            template_variables = {}
    
    preview_html = service.render_preview(id, template_variables)
    return HTMLResponse(content=preview_html)

@router.post("/{id}/compile", response_model=TemplateCompileResponse)
async def compile_template(
    id: uuid.UUID,
    compile_request: TemplateCompileRequest,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Compilar plantilla con variables"""
    service = TemplateService(db)
    return service.compile_template(id, compile_request.variables)

@router.get("/{id}/export")
async def export_template(
    id: uuid.UUID,
    variables: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Exportar HTML estático"""
    service = TemplateService(db)
    
    # Parsear variables si se proporcionan
    template_variables = {}
    if variables:
        try:
            import json
            template_variables = json.loads(variables)
        except:
            template_variables = {}
    
    exported_html = service.export_html(id, template_variables)
    return HTMLResponse(content=exported_html)

@router.post("/{id}/validate")
async def validate_template_html(
    id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Validar HTML de plantilla"""
    service = TemplateService(db)
    template = service.get_by_id(id)
    
    validation_result = service.validate_html(template.html_content)
    return validation_result

@router.post("/validate-html")
async def validate_html_content(
    html_content: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Validar contenido HTML"""
    service = TemplateService(db)
    validation_result = service.validate_html(html_content)
    return validation_result
