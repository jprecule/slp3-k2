from typing import List, Optional, Dict, Any
import uuid
import re
from uuid import UUID
from sqlalchemy.orm import Session
from ..repositories.base import BaseRepository
from ..repositories.template_repository import TemplateRepository
from ..schemas.template import (
    TemplateCreate, TemplateUpdate, TemplateResponse, 
    TemplateVariableCreate, TemplateVariableUpdate, TemplateVariableResponse,
    TemplateCompileRequest, TemplateCompileResponse
)
from ..exceptions import NotFoundError, ValidationError
from .storage_service import StorageService


class TemplateService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = TemplateRepository(db)
        self.storage_service = StorageService()
    
    def get_by_id(self, id: UUID) -> Optional[TemplateResponse]:
        """Obtener plantilla por ID"""
        entity = self.repository.get_by_id(id)
        if not entity:
            raise NotFoundError(f"Template with id {id} not found")
        return TemplateResponse.model_validate(entity)
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[TemplateResponse]:
        """Obtener todas las plantillas con paginación"""
        entities = self.repository.get_all(skip=skip, limit=limit)
        return [TemplateResponse.model_validate(entity) for entity in entities]
    
    def count(self) -> int:
        """Contar total de plantillas"""
        return self.repository.count()
    
    def create(self, template_data: TemplateCreate) -> TemplateResponse:
        """Crear nueva plantilla"""
        # Validaciones de negocio
        self._validate_create(template_data)
        
        # Convertir a dict para el repositorio
        data_dict = template_data.dict()
        
        # Crear entidad
        entity = self.repository.create(data_dict)
        
        # Guardar archivos en storage
        if template_data.html_content:
            self.storage_service.save_template_files(
                str(entity.company_id),
                str(entity.id),
                template_data.html_content,
                template_data.css_content,
                template_data.js_content
            )
        
        return TemplateResponse.model_validate(entity)
    
    def update(self, id: UUID, template_data: TemplateUpdate) -> TemplateResponse:
        """Actualizar plantilla existente"""
        # Verificar que existe
        existing_entity = self.repository.get_by_id(id)
        if not existing_entity:
            raise NotFoundError(f"Template with id {id} not found")
        
        # Validaciones de negocio
        self._validate_update(template_data, existing_entity)
        
        # Convertir a dict para el repositorio
        data_dict = template_data.dict(exclude_unset=True)
        
        # Actualizar entidad
        entity = self.repository.update(id, data_dict)
        
        # Actualizar archivos en storage si hay cambios
        if template_data.html_content or template_data.css_content or template_data.js_content:
            html_content = template_data.html_content or existing_entity.html_content
            css_content = template_data.css_content or existing_entity.css_content
            js_content = template_data.js_content or existing_entity.js_content
            
            self.storage_service.save_template_files(
                str(entity.company_id),
                str(entity.id),
                html_content,
                css_content,
                js_content
            )
        
        return TemplateResponse.model_validate(entity)
    
    def delete(self, id: UUID) -> bool:
        """Soft delete de plantilla"""
        # Verificar que existe
        existing_entity = self.repository.get_by_id(id)
        if not existing_entity:
            raise NotFoundError(f"Template with id {id} not found")
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        # Soft delete: cambiar status a ARCHIVED
        self.repository.update(id, {"status": "archived"})
        
        # Eliminar archivos del storage
        self.storage_service.delete_template_files(
            str(existing_entity.company_id),
            str(id)
        )
        
        return True
    
    def exists(self, id: UUID) -> bool:
        """Verificar si la plantilla existe"""
        return self.repository.exists(id)
    
    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[TemplateResponse]:
        """Obtener plantillas por empresa"""
        entities = self.repository.get_by_company(company_id, skip=skip, limit=limit)
        return [TemplateResponse.model_validate(entity) for entity in entities]
    
    def count_by_company(self, company_id: str) -> int:
        """Contar plantillas por empresa"""
        return self.repository.count_by_company(company_id)
    
    def get_by_company_and_id(self, company_id: str, id: UUID) -> Optional[TemplateResponse]:
        """Obtener plantilla por empresa e ID"""
        entity = self.repository.get_by_company_and_id(company_id, id)
        if not entity:
            raise NotFoundError(f"Template with id {id} not found in company {company_id}")
        return TemplateResponse.model_validate(entity)
    
    def compile_template(self, id: UUID, variables: Dict[str, Any]) -> TemplateCompileResponse:
        """Compilar plantilla reemplazando variables"""
        template = self.repository.get_by_id(id)
        if not template:
            raise NotFoundError(f"Template with id {id} not found")
        
        # Obtener archivos del storage
        files = self.storage_service.get_template_files(
            str(template.company_id),
            str(id)
        )
        
        html_content = files.get("html") or template.html_content
        css_content = files.get("css") or template.css_content
        js_content = files.get("js") or template.js_content
        
        # Compilar HTML
        compiled_html = self._replace_variables(html_content, variables)
        compiled_css = self._replace_variables(css_content, variables) if css_content else None
        compiled_js = self._replace_variables(js_content, variables) if js_content else None
        
        return TemplateCompileResponse(
            compiled_html=compiled_html,
            compiled_css=compiled_css,
            compiled_js=compiled_js
        )
    
    def render_preview(self, id: UUID, variables: Dict[str, Any] = None) -> str:
        """Generar preview de plantilla"""
        if variables is None:
            variables = {}
        
        compiled = self.compile_template(id, variables)
        
        # Crear HTML completo con CSS y JS embebidos
        preview_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <style>{compiled.compiled_css or ''}</style>
        </head>
        <body>
            {compiled.compiled_html}
            <script>{compiled.compiled_js or ''}</script>
        </body>
        </html>
        """
        
        return preview_html
    
    def export_html(self, id: UUID, variables: Dict[str, Any] = None) -> str:
        """Exportar HTML estático"""
        return self.render_preview(id, variables)
    
    def validate_html(self, html_content: str) -> Dict[str, Any]:
        """Validar sintaxis HTML"""
        errors = []
        warnings = []
        
        # Verificar tags básicos
        if not re.search(r'<html[^>]*>', html_content, re.IGNORECASE):
            warnings.append("Missing <html> tag")
        
        if not re.search(r'<head[^>]*>', html_content, re.IGNORECASE):
            warnings.append("Missing <head> tag")
        
        if not re.search(r'<body[^>]*>', html_content, re.IGNORECASE):
            warnings.append("Missing <body> tag")
        
        # Verificar tags no cerrados
        open_tags = re.findall(r'<([a-zA-Z][a-zA-Z0-9]*)[^>]*>(?!</)', html_content)
        close_tags = re.findall(r'</([a-zA-Z][a-zA-Z0-9]*)>', html_content)
        
        for tag in open_tags:
            if tag.lower() not in ['img', 'br', 'hr', 'input', 'meta', 'link']:
                if tag not in close_tags:
                    errors.append(f"Unclosed tag: <{tag}>")
        
        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings
        }
    
    def sanitize_html(self, html_content: str) -> str:
        """Limpiar HTML peligroso"""
        return self.storage_service._sanitize_html(html_content)
    
    def _replace_variables(self, content: str, variables: Dict[str, Any]) -> str:
        """Reemplazar variables en el contenido"""
        if not content:
            return content
        
        # Reemplazar variables con formato {{variable}}
        for key, value in variables.items():
            placeholder = f"{{{{{key}}}}}"
            content = content.replace(placeholder, str(value))
        
        return content
    
    def _validate_create(self, template_data: TemplateCreate):
        """Validaciones específicas para creación"""
        # Validar HTML
        validation = self.validate_html(template_data.html_content)
        if not validation["valid"]:
            raise ValidationError(f"Invalid HTML: {validation['errors']}")
    
    def _validate_update(self, template_data: TemplateUpdate, existing_entity):
        """Validaciones específicas para actualización"""
        if template_data.html_content:
            validation = self.validate_html(template_data.html_content)
            if not validation["valid"]:
                raise ValidationError(f"Invalid HTML: {validation['errors']}")
    
    def _validate_delete(self, entity):
        """Validaciones específicas para eliminación"""
        # Verificar que no tenga relaciones dependientes
        pass
