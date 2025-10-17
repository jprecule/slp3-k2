import os
import uuid
import shutil
import re
from pathlib import Path
from typing import Optional, Dict, Any
from fastapi import UploadFile, HTTPException, status
from ..config import settings

class StorageService:
    def __init__(self):
        self.base_path = Path(settings.STORAGE_PATH)
        self._ensure_base_directories()
    
    def _ensure_base_directories(self):
        """Crear directorios base si no existen"""
        self.base_path.mkdir(parents=True, exist_ok=True)
        (self.base_path / "assets").mkdir(exist_ok=True)
        (self.base_path / "backups").mkdir(exist_ok=True)
    
    def _get_company_path(self, company_id: str, asset_type: str = "images") -> Path:
        """Obtener path del directorio de la empresa"""
        company_path = self.base_path / "assets" / str(company_id) / asset_type
        company_path.mkdir(parents=True, exist_ok=True)
        return company_path
    
    def _sanitize_filename(self, filename: str) -> str:
        """Generar nombre de archivo seguro con UUID"""
        ext = Path(filename).suffix
        return f"{uuid.uuid4()}{ext}"
    
    def _validate_mime_type(self, content_type: str) -> bool:
        """Validar tipo MIME permitido"""
        return content_type in settings.ALLOWED_MIME_TYPES
    
    def _check_company_quota(self, company_id: str, file_size: int, company_quota: int = None) -> bool:
        """Verificar cuota de la empresa"""
        company_path = self.base_path / "assets" / str(company_id)
        if not company_path.exists():
            return True
        
        # Usar cuota específica de la empresa o la cuota por defecto
        quota_limit = company_quota if company_quota is not None else settings.COMPANY_QUOTA
        
        total_size = sum(f.stat().st_size for f in company_path.rglob('*') if f.is_file())
        return (total_size + file_size) <= quota_limit
    
    async def save_file(
        self, 
        file: UploadFile, 
        company_id: str,
        asset_type: str = "images",
        company_quota: int = None
    ) -> Dict[str, Any]:
        """Guardar archivo y retornar metadata"""
        # Validar tipo MIME
        if not self._validate_mime_type(file.content_type):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Tipo de archivo no permitido: {file.content_type}"
            )
        
        # Verificar cuota
        file_size = 0
        file.file.seek(0, 2)
        file_size = file.file.tell()
        file.file.seek(0)
        
        if file_size > settings.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                detail=f"Archivo excede el tamaño máximo ({settings.MAX_FILE_SIZE} bytes)"
            )
        
        if not self._check_company_quota(company_id, file_size, company_quota):
            quota_limit = company_quota if company_quota is not None else settings.COMPANY_QUOTA
            quota_formatted = self.format_file_size(quota_limit)
            raise HTTPException(
                status_code=status.HTTP_507_INSUFFICIENT_STORAGE,
                detail=f"Cuota de almacenamiento de la empresa excedida (límite: {quota_formatted})"
            )
        
        # Guardar archivo
        safe_filename = self._sanitize_filename(file.filename)
        file_path = self._get_company_path(company_id, asset_type) / safe_filename
        
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        return {
            "file_path": str(file_path.relative_to(self.base_path)),
            "original_filename": file.filename,
            "safe_filename": safe_filename,
            "file_size": file_size,
            "mime_type": file.content_type
        }
    
    def get_file_path(self, company_id: str, file_path: str) -> Optional[Path]:
        """Obtener path completo del archivo con validación de seguridad"""
        full_path = self.base_path / file_path
        
        # Verificar que el archivo pertenece a la empresa
        company_path = self.base_path / "assets" / str(company_id)
        try:
            full_path.resolve().relative_to(company_path.resolve())
        except ValueError:
            return None
        
        return full_path if full_path.exists() else None
    
    def delete_file(self, company_id: str, file_path: str) -> bool:
        """Eliminar archivo con validación de seguridad"""
        full_path = self.get_file_path(company_id, file_path)
        if full_path and full_path.is_file():
            full_path.unlink()
            return True
        return False
    
    def get_company_usage(self, company_id: str, company_quota: int = None) -> Dict[str, Any]:
        """Obtener estadísticas de uso de la empresa"""
        company_path = self.base_path / "assets" / str(company_id)
        if not company_path.exists():
            quota_limit = company_quota if company_quota is not None else settings.COMPANY_QUOTA
            return {
                "total_size": 0, 
                "file_count": 0, 
                "quota_used_percent": 0,
                "quota_limit": quota_limit,
                "quota_limit_formatted": self.format_file_size(quota_limit)
            }
        
        files = list(company_path.rglob('*'))
        total_size = sum(f.stat().st_size for f in files if f.is_file())
        
        # Usar cuota específica de la empresa o la cuota por defecto
        quota_limit = company_quota if company_quota is not None else settings.COMPANY_QUOTA
        
        return {
            "total_size": total_size,
            "file_count": len([f for f in files if f.is_file()]),
            "quota_used_percent": round((total_size / quota_limit) * 100, 2),
            "quota_limit": quota_limit,
            "quota_limit_formatted": self.format_file_size(quota_limit),
            "quota_used_formatted": self.format_file_size(total_size),
            "quota_available": quota_limit - total_size,
            "quota_available_formatted": self.format_file_size(quota_limit - total_size)
        }
    
    def format_file_size(self, size_bytes: int) -> str:
        """Formatear tamaño de archivo en formato legible"""
        if size_bytes == 0:
            return "0 B"
        
        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1
        
        return f"{size_bytes:.1f} {size_names[i]}"
    
    # Métodos para manejo de templates
    
    def _get_template_path(self, company_id: str) -> Path:
        """Obtener path del directorio de templates de la empresa"""
        template_path = self.base_path / "assets" / str(company_id) / "templates"
        template_path.mkdir(parents=True, exist_ok=True)
        return template_path
    
    def _sanitize_html(self, html_content: str) -> str:
        """Sanitizar HTML para prevenir XSS"""
        # Lista de tags permitidos
        allowed_tags = {
            'html', 'head', 'body', 'title', 'meta', 'link', 'style', 'script',
            'div', 'span', 'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
            'a', 'img', 'form', 'input', 'button', 'textarea', 'select', 'option',
            'ul', 'ol', 'li', 'table', 'tr', 'td', 'th', 'thead', 'tbody',
            'section', 'article', 'header', 'footer', 'nav', 'main'
        }
        
        # Lista de atributos permitidos
        allowed_attrs = {
            'class', 'id', 'style', 'src', 'href', 'alt', 'title', 'type',
            'name', 'value', 'placeholder', 'required', 'disabled', 'readonly',
            'method', 'action', 'target', 'rel', 'charset', 'content'
        }
        
        # Remover scripts peligrosos
        html_content = re.sub(r'<script[^>]*>.*?</script>', '', html_content, flags=re.DOTALL | re.IGNORECASE)
        
        # Remover eventos JavaScript
        html_content = re.sub(r'\s*on\w+\s*=\s*["\'][^"\']*["\']', '', html_content, flags=re.IGNORECASE)
        
        return html_content
    
    def save_template_files(self, company_id: str, template_id: str, html_content: str, css_content: str = None, js_content: str = None) -> Dict[str, str]:
        """Guardar archivos de plantilla"""
        template_path = self._get_template_path(company_id)
        template_dir = template_path / str(template_id)
        template_dir.mkdir(exist_ok=True)
        
        # Sanitizar HTML
        sanitized_html = self._sanitize_html(html_content)
        
        # Guardar archivos
        html_file = template_dir / "template.html"
        html_file.write_text(sanitized_html, encoding='utf-8')
        
        file_paths = {"html": str(html_file.relative_to(self.base_path))}
        
        if css_content:
            css_file = template_dir / "template.css"
            css_file.write_text(css_content, encoding='utf-8')
            file_paths["css"] = str(css_file.relative_to(self.base_path))
        
        if js_content:
            js_file = template_dir / "template.js"
            js_file.write_text(js_content, encoding='utf-8')
            file_paths["js"] = str(js_file.relative_to(self.base_path))
        
        return file_paths
    
    def get_template_files(self, company_id: str, template_id: str) -> Dict[str, Optional[str]]:
        """Obtener contenido de archivos de plantilla"""
        template_path = self._get_template_path(company_id)
        template_dir = template_path / str(template_id)
        
        files = {"html": None, "css": None, "js": None}
        
        html_file = template_dir / "template.html"
        if html_file.exists():
            files["html"] = html_file.read_text(encoding='utf-8')
        
        css_file = template_dir / "template.css"
        if css_file.exists():
            files["css"] = css_file.read_text(encoding='utf-8')
        
        js_file = template_dir / "template.js"
        if js_file.exists():
            files["js"] = js_file.read_text(encoding='utf-8')
        
        return files
    
    def delete_template_files(self, company_id: str, template_id: str) -> bool:
        """Eliminar archivos de plantilla"""
        template_path = self._get_template_path(company_id)
        template_dir = template_path / str(template_id)
        
        if template_dir.exists():
            shutil.rmtree(template_dir)
            return True
        return False
    
    def save_template_preview(self, company_id: str, template_id: str, preview_data: bytes) -> str:
        """Guardar imagen de preview de plantilla"""
        template_path = self._get_template_path(company_id)
        template_dir = template_path / str(template_id)
        template_dir.mkdir(exist_ok=True)
        
        preview_file = template_dir / "preview.png"
        preview_file.write_bytes(preview_data)
        
        return str(preview_file.relative_to(self.base_path))
    
    def get_template_preview_path(self, company_id: str, template_id: str) -> Optional[Path]:
        """Obtener path de imagen de preview"""
        template_path = self._get_template_path(company_id)
        template_dir = template_path / str(template_id)
        preview_file = template_dir / "preview.png"
        
        return preview_file if preview_file.exists() else None
