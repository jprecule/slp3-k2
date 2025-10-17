#!/usr/bin/env python3
"""
Generador de endpoints FastAPI desde data-model.json
"""

import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

def generate_endpoints(entity: Dict[str, Any]) -> str:
    """Generar endpoints para una entidad"""
    
    entity_name = entity["name"]
    table_name = entity["table_name"]
    fields = entity["fields"]
    relationships = entity.get("relationships", [])
    
    # Encontrar campo primary key
    primary_key_field = None
    for field in fields:
        if field.get("primary_key", False):
            primary_key_field = field
            break
    
    if not primary_key_field:
        primary_key_field = fields[0]  # Asumir que el primer campo es la PK
    
    pk_name = primary_key_field["name"]
    pk_type = primary_key_field["type"]
    
    # Encontrar campos de empresa (company_id)
    company_field = None
    for field in fields:
        if field["name"] == "company_id":
            company_field = field
            break
    
    # Imports
    imports = [
        "from typing import List, Optional",
        "from fastapi import APIRouter, Depends, HTTPException, status",
        "from sqlalchemy.orm import Session",
        "from ..database import get_db",
        "from ..services.base import BaseService",
        f"from ..services.{entity_name.lower()}_service import {entity_name}Service",
        f"from ..schemas.{entity_name.lower()}_schemas import {entity_name}Create, {entity_name}Update, {entity_name}Response",
        "from ..auth import get_current_user",
        "from ..models.user import User"
    ]
    
    # Definición del router
    router_def = f"""
router = APIRouter(
    prefix="/{table_name}",
    tags=["{entity_name.lower()}s"],
    responses={{404: {{"description": "Not found"}}}},
)

@router.get("/", response_model=List[{entity_name}Response])
async def get_{entity_name.lower()}s(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Obtener todas las {entity_name.lower()}s\"\"\"
    service = {entity_name}Service(db)
    return service.get_all(skip=skip, limit=limit)

@router.get("/count")
async def get_{entity_name.lower()}_count(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Contar total de {entity_name.lower()}s\"\"\"
    service = {entity_name}Service(db)
    return {{"count": service.count()}}

@router.get("/{{{pk_name}}}", response_model={entity_name}Response)
async def get_{entity_name.lower()}(
    {pk_name}: {pk_type},
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Obtener {entity_name.lower()} por ID\"\"\"
    service = {entity_name}Service(db)
    return service.get_by_id({pk_name})

@router.post("/", response_model={entity_name}Response, status_code=status.HTTP_201_CREATED)
async def create_{entity_name.lower()}(
    {entity_name.lower()}_data: {entity_name}Create,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Crear nueva {entity_name.lower()}\"\"\"
    service = {entity_name}Service(db)
    return service.create({entity_name.lower()}_data)

@router.put("/{{{pk_name}}}", response_model={entity_name}Response)
async def update_{entity_name.lower()}(
    {pk_name}: {pk_type},
    {entity_name.lower()}_data: {entity_name}Update,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Actualizar {entity_name.lower()} existente\"\"\"
    service = {entity_name}Service(db)
    return service.update({pk_name}, {entity_name.lower()}_data)

@router.delete("/{{{pk_name}}}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_{entity_name.lower()}(
    {pk_name}: {pk_type},
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Eliminar {entity_name.lower()}\"\"\"
    service = {entity_name}Service(db)
    service.delete({pk_name})
    return None
"""
    
    # Agregar endpoints específicos por empresa si existe company_id
    if company_field:
        company_endpoints = f"""

@router.get("/company/{{company_id}}", response_model=List[{entity_name}Response])
async def get_{entity_name.lower()}s_by_company(
    company_id: str,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Obtener {entity_name.lower()}s por empresa\"\"\"
    service = {entity_name}Service(db)
    return service.get_by_company(company_id, skip=skip, limit=limit)

@router.get("/company/{{company_id}}/count")
async def get_{entity_name.lower()}_count_by_company(
    company_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Contar {entity_name.lower()}s por empresa\"\"\"
    service = {entity_name}Service(db)
    return {{"count": service.count_by_company(company_id)}}

@router.get("/company/{{company_id}}/{{{pk_name}}}", response_model={entity_name}Response)
async def get_{entity_name.lower()}_by_company_and_id(
    company_id: str,
    {pk_name}: {pk_type},
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Obtener {entity_name.lower()} por empresa e ID\"\"\"
    service = {entity_name}Service(db)
    return service.get_by_company_and_id(company_id, {pk_name})

@router.delete("/company/{{company_id}}/{{{pk_name}}}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_{entity_name.lower()}_by_company_and_id(
    company_id: str,
    {pk_name}: {pk_type},
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Eliminar {entity_name.lower()} por empresa e ID\"\"\"
    service = {entity_name}Service(db)
    service.delete_by_company_and_id(company_id, {pk_name})
    return None
"""
        router_def += company_endpoints
    
    # Agregar endpoints de búsqueda y filtrado
    search_endpoints = f"""

@router.get("/search", response_model=List[{entity_name}Response])
async def search_{entity_name.lower()}s(
    q: str,
    fields: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    \"\"\"Buscar {entity_name.lower()}s\"\"\"
    service = {entity_name}Service(db)
    search_fields = fields.split(",") if fields else ["name", "description"]
    return service.search(q, search_fields)

@router.get("/filter", response_model=List[{entity_name}Response])
async def filter_{entity_name.lower()}s(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    **filters
):
    \"\"\"Filtrar {entity_name.lower()}s por campos específicos\"\"\"
    service = {entity_name}Service(db)
    return service.filter_by(**filters)
"""
    router_def += search_endpoints
    
    # Construir archivo completo
    content = "\n".join(imports) + "\n"
    content += router_def
    
    return content

def generate_endpoints_files(data_model: Dict[str, Any], output_dir: Path):
    """Generar todos los archivos de endpoints"""
    
    entities = data_model["entities"]
    
    # Crear directorio si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar archivo base
    base_content = '''"""
Base router para endpoints comunes
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..auth import get_current_user
from ..models.user import User

def create_base_router(prefix: str, tags: list):
    """Crear router base con configuración común"""
    return APIRouter(
        prefix=prefix,
        tags=tags,
        responses={404: {"description": "Not found"}},
    )

def get_service(service_class, db: Session):
    """Obtener instancia del servicio"""
    return service_class(db)
'''
    
    with open(output_dir / "base.py", "w", encoding="utf-8") as f:
        f.write(base_content)
    
    # Generar __init__.py
    init_content = '''"""
Endpoints generados automáticamente
"""

from .base import create_base_router, get_service

# Importar todos los routers
'''
    
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"from .{entity_name.lower()}_endpoints import router as {entity_name.lower()}_router\n"
    
    init_content += "\n# Lista de routers para incluir en la aplicación principal\n"
    init_content += "routers = [\n"
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"    {entity_name.lower()}_router,\n"
    init_content += "]\n"
    
    with open(output_dir / "__init__.py", "w", encoding="utf-8") as f:
        f.write(init_content)
    
    # Generar cada archivo de endpoints
    for entity in entities:
        entity_name = entity["name"]
        endpoints_content = generate_endpoints(entity)
        
        filename = f"{entity_name.lower()}_endpoints.py"
        filepath = output_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(endpoints_content)
        
        print(f"✅ Generado: {filepath}")

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Generador de endpoints FastAPI desde modelo de datos")
    parser.add_argument("--input", "-i", required=True, help="Archivo de modelo de datos de entrada")
    parser.add_argument("--output", "-o", required=True, help="Directorio de salida para los endpoints")
    parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    
    # Leer modelo de datos
    with open(args.input, 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Generar endpoints
    output_dir = Path(args.output)
    generate_endpoints_files(data_model, output_dir)
    
    print(f"\n✅ Generación completada!")
    print(f"📁 Directorio de salida: {output_dir}")
    print(f"📊 Endpoints generados: {len(data_model['entities'])}")

if __name__ == "__main__":
    main()
