#!/usr/bin/env python3
"""
Generador de servicios de negocio desde data-model.json
"""

import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

def generate_service(entity: Dict[str, Any]) -> str:
    """Generar servicio para una entidad"""
    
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
        "from typing import List, Optional, Dict, Any",
        "from sqlalchemy.orm import Session",
        "from ..repositories.base import BaseRepository",
        f"from ..repositories.{entity_name.lower()}_repository import {entity_name}Repository",
        f"from ..schemas.{entity_name.lower()}_schemas import {entity_name}Create, {entity_name}Update, {entity_name}Response",
        "from ..exceptions import NotFoundError, ValidationError"
    ]
    
    # Definición de la clase
    class_def = f"""
class {entity_name}Service:
    def __init__(self, db: Session):
        self.db = db
        self.repository = {entity_name}Repository(db)
    
    def get_by_id(self, {pk_name}: {pk_type}) -> Optional[{entity_name}Response]:
        \"\"\"Obtener entidad por ID\"\"\"
        entity = self.repository.get_by_id({pk_name})
        if not entity:
            raise NotFoundError(f"{entity_name} with id {{pk_name}} not found")
        return {entity_name}Response.from_orm(entity)
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[{entity_name}Response]:
        \"\"\"Obtener todas las entidades con paginación\"\"\"
        entities = self.repository.get_all(skip=skip, limit=limit)
        return [{entity_name}Response.from_orm(entity) for entity in entities]
    
    def count(self) -> int:
        \"\"\"Contar total de entidades\"\"\"
        return self.repository.count()
    
    def create(self, {entity_name.lower()}_data: {entity_name}Create) -> {entity_name}Response:
        \"\"\"Crear nueva entidad\"\"\"
        # Validaciones de negocio
        self._validate_create({entity_name.lower()}_data)
        
        # Convertir a dict para el repositorio
        data_dict = {entity_name.lower()}_data.dict()
        
        # Crear entidad
        entity = self.repository.create(data_dict)
        return {entity_name}Response.from_orm(entity)
    
    def update(self, {pk_name}: {pk_type}, {entity_name.lower()}_data: {entity_name}Update) -> {entity_name}Response:
        \"\"\"Actualizar entidad existente\"\"\"
        # Verificar que existe
        existing_entity = self.repository.get_by_id({pk_name})
        if not existing_entity:
            raise NotFoundError(f"{entity_name} with id {{pk_name}} not found")
        
        # Validaciones de negocio
        self._validate_update({entity_name.lower()}_data, existing_entity)
        
        # Convertir a dict para el repositorio
        data_dict = {entity_name.lower()}_data.dict(exclude_unset=True)
        
        # Actualizar entidad
        entity = self.repository.update({pk_name}, data_dict)
        return {entity_name}Response.from_orm(entity)
    
    def delete(self, {pk_name}: {pk_type}) -> bool:
        \"\"\"Eliminar entidad\"\"\"
        # Verificar que existe
        existing_entity = self.repository.get_by_id({pk_name})
        if not existing_entity:
            raise NotFoundError(f"{entity_name} with id {{pk_name}} not found")
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        return self.repository.delete({pk_name})
    
    def exists(self, {pk_name}: {pk_type}) -> bool:
        \"\"\"Verificar si la entidad existe\"\"\"
        return self.repository.exists({pk_name})
"""
    
    # Agregar métodos específicos por empresa si existe company_id
    if company_field:
        company_methods = f"""
    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[{entity_name}Response]:
        \"\"\"Obtener entidades por empresa\"\"\"
        entities = self.repository.get_by_company(company_id, skip=skip, limit=limit)
        return [{entity_name}Response.from_orm(entity) for entity in entities]
    
    def count_by_company(self, company_id: str) -> int:
        \"\"\"Contar entidades por empresa\"\"\"
        return self.repository.count_by_company(company_id)
    
    def get_by_company_and_id(self, company_id: str, {pk_name}: {pk_type}) -> Optional[{entity_name}Response]:
        \"\"\"Obtener entidad por empresa e ID\"\"\"
        entity = self.repository.get_by_company_and_id(company_id, {pk_name})
        if not entity:
            raise NotFoundError(f"{entity_name} with id {{pk_name}} not found in company {{company_id}}")
        return {entity_name}Response.from_orm(entity)
    
    def delete_by_company_and_id(self, company_id: str, {pk_name}: {pk_type}) -> bool:
        \"\"\"Eliminar entidad por empresa e ID\"\"\"
        # Verificar que existe en la empresa
        existing_entity = self.repository.get_by_company_and_id(company_id, {pk_name})
        if not existing_entity:
            raise NotFoundError(f"{entity_name} with id {{pk_name}} not found in company {{company_id}}")
        
        # Validaciones de negocio para eliminación
        self._validate_delete(existing_entity)
        
        return self.repository.delete_by_company_and_id(company_id, {pk_name})
"""
        class_def += company_methods
    
    # Agregar métodos de validación
    validation_methods = f"""
    def _validate_create(self, {entity_name.lower()}_data: {entity_name}Create):
        \"\"\"Validaciones específicas para creación\"\"\"
        # Implementar validaciones de negocio específicas
        pass
    
    def _validate_update(self, {entity_name.lower()}_data: {entity_name}Update, existing_entity):
        \"\"\"Validaciones específicas para actualización\"\"\"
        # Implementar validaciones de negocio específicas
        pass
    
    def _validate_delete(self, entity):
        \"\"\"Validaciones específicas para eliminación\"\"\"
        # Implementar validaciones de negocio específicas
        # Por ejemplo, verificar que no tenga relaciones dependientes
        pass
    
    def search(self, search_term: str, fields: List[str]) -> List[{entity_name}Response]:
        \"\"\"Buscar entidades en campos específicos\"\"\"
        entities = self.repository.search(search_term, fields)
        return [{entity_name}Response.from_orm(entity) for entity in entities]
    
    def filter_by(self, **filters) -> List[{entity_name}Response]:
        \"\"\"Filtrar entidades por campos específicos\"\"\"
        entities = self.repository.filter_by(**filters)
        return [{entity_name}Response.from_orm(entity) for entity in entities]
"""
    class_def += validation_methods
    
    # Construir archivo completo
    content = "\n".join(imports) + "\n"
    content += class_def
    
    return content

def generate_services(data_model: Dict[str, Any], output_dir: Path):
    """Generar todos los servicios"""
    
    entities = data_model["entities"]
    
    # Crear directorio si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar archivo base
    base_content = '''"""
Base service para operaciones de negocio
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from ..repositories.base import BaseRepository
from ..exceptions import NotFoundError, ValidationError

class BaseService:
    def __init__(self, db: Session, repository: BaseRepository):
        self.db = db
        self.repository = repository
    
    def get_by_id(self, id: str):
        """Obtener entidad por ID"""
        entity = self.repository.get_by_id(id)
        if not entity:
            raise NotFoundError(f"Entity with id {id} not found")
        return entity
    
    def get_all(self, skip: int = 0, limit: int = 100):
        """Obtener todas las entidades con paginación"""
        return self.repository.get_all(skip=skip, limit=limit)
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.repository.count()
    
    def exists(self, id: str) -> bool:
        """Verificar si la entidad existe"""
        return self.repository.exists(id)
'''
    
    with open(output_dir / "base.py", "w", encoding="utf-8") as f:
        f.write(base_content)
    
    # Generar __init__.py
    init_content = '''"""
Servicios generados automáticamente
"""

from .base import BaseService

# Importar todos los servicios
'''
    
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"from .{entity_name.lower()}_service import {entity_name}Service\n"
    
    init_content += "\n__all__ = [\n"
    init_content += "    'BaseService',\n"
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"    '{entity_name}Service',\n"
    init_content += "]\n"
    
    with open(output_dir / "__init__.py", "w", encoding="utf-8") as f:
        f.write(init_content)
    
    # Generar cada servicio
    for entity in entities:
        entity_name = entity["name"]
        service_content = generate_service(entity)
        
        filename = f"{entity_name.lower()}_service.py"
        filepath = output_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(service_content)
        
        print(f"✅ Generado: {filepath}")

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Generador de servicios desde modelo de datos")
    parser.add_argument("--input", "-i", required=True, help="Archivo de modelo de datos de entrada")
    parser.add_argument("--output", "-o", required=True, help="Directorio de salida para los servicios")
    parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    
    # Leer modelo de datos
    with open(args.input, 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Generar servicios
    output_dir = Path(args.output)
    generate_services(data_model, output_dir)
    
    print(f"\n✅ Generación completada!")
    print(f"📁 Directorio de salida: {output_dir}")
    print(f"📊 Servicios generados: {len(data_model['entities'])}")

if __name__ == "__main__":
    main()
