#!/usr/bin/env python3
"""
Generador de repositorios desde data-model.json
"""

import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

def generate_repository(entity: Dict[str, Any]) -> str:
    """Generar repositorio para una entidad"""
    
    entity_name = entity["name"]
    table_name = entity["table_name"]
    fields = entity["fields"]
    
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
        "from sqlalchemy import and_, or_",
        "from ..domain.entities.base import Base",
        f"from ..domain.entities.{entity_name.lower()} import {entity_name}"
    ]
    
    # Definición de la clase
    class_def = f"""
class {entity_name}Repository:
    def __init__(self, db: Session):
        self.db = db
        self.model = {entity_name}
    
    def get_by_id(self, {pk_name}: {pk_type}) -> Optional[{entity_name}]:
        \"\"\"Obtener entidad por ID\"\"\"
        return self.db.query(self.model).filter(self.model.{pk_name} == {pk_name}).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[{entity_name}]:
        \"\"\"Obtener todas las entidades con paginación\"\"\"
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        \"\"\"Contar total de entidades\"\"\"
        return self.db.query(self.model).count()
    
    def create(self, {entity_name.lower()}_data: Dict[str, Any]) -> {entity_name}:
        \"\"\"Crear nueva entidad\"\"\"
        db_{entity_name.lower()} = self.model(**{entity_name.lower()}_data)
        self.db.add(db_{entity_name.lower()})
        self.db.commit()
        self.db.refresh(db_{entity_name.lower()})
        return db_{entity_name.lower()}
    
    def update(self, {pk_name}: {pk_type}, {entity_name.lower()}_data: Dict[str, Any]) -> Optional[{entity_name}]:
        \"\"\"Actualizar entidad existente\"\"\"
        db_{entity_name.lower()} = self.get_by_id({pk_name})
        if db_{entity_name.lower()}:
            for key, value in {entity_name.lower()}_data.items():
                if hasattr(db_{entity_name.lower()}, key):
                    setattr(db_{entity_name.lower()}, key, value)
            self.db.commit()
            self.db.refresh(db_{entity_name.lower()})
        return db_{entity_name.lower()}
    
    def delete(self, {pk_name}: {pk_type}) -> bool:
        \"\"\"Eliminar entidad\"\"\"
        db_{entity_name.lower()} = self.get_by_id({pk_name})
        if db_{entity_name.lower()}:
            self.db.delete(db_{entity_name.lower()})
            self.db.commit()
            return True
        return False
    
    def exists(self, {pk_name}: {pk_type}) -> bool:
        \"\"\"Verificar si la entidad existe\"\"\"
        return self.db.query(self.model).filter(self.model.{pk_name} == {pk_name}).first() is not None
"""
    
    # Agregar métodos específicos por empresa si existe company_id
    if company_field:
        company_methods = f"""
    def get_by_company(self, company_id: str, skip: int = 0, limit: int = 100) -> List[{entity_name}]:
        \"\"\"Obtener entidades por empresa\"\"\"
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).offset(skip).limit(limit).all()
    
    def count_by_company(self, company_id: str) -> int:
        \"\"\"Contar entidades por empresa\"\"\"
        return self.db.query(self.model).filter(
            self.model.company_id == company_id
        ).count()
    
    def get_by_company_and_id(self, company_id: str, {pk_name}: {pk_type}) -> Optional[{entity_name}]:
        \"\"\"Obtener entidad por empresa e ID\"\"\"
        return self.db.query(self.model).filter(
            and_(
                self.model.company_id == company_id,
                self.model.{pk_name} == {pk_name}
            )
        ).first()
    
    def delete_by_company_and_id(self, company_id: str, {pk_name}: {pk_type}) -> bool:
        \"\"\"Eliminar entidad por empresa e ID\"\"\"
        db_{entity_name.lower()} = self.get_by_company_and_id(company_id, {pk_name})
        if db_{entity_name.lower()}:
            self.db.delete(db_{entity_name.lower()})
            self.db.commit()
            return True
        return False
"""
        class_def += company_methods
    
    # Agregar métodos de filtrado dinámico
    filter_methods = f"""
    def filter_by(self, **filters) -> List[{entity_name}]:
        \"\"\"Filtrar entidades por campos específicos\"\"\"
        query = self.db.query(self.model)
        for key, value in filters.items():
            if hasattr(self.model, key):
                query = query.filter(getattr(self.model, key) == value)
        return query.all()
    
    def search(self, search_term: str, fields: List[str]) -> List[{entity_name}]:
        \"\"\"Buscar entidades en campos específicos\"\"\"
        query = self.db.query(self.model)
        conditions = []
        for field in fields:
            if hasattr(self.model, field):
                conditions.append(getattr(self.model, field).ilike(f"%{{search_term}}%"))
        if conditions:
            query = query.filter(or_(*conditions))
        return query.all()
"""
    class_def += filter_methods
    
    # Construir archivo completo
    content = "\n".join(imports) + "\n"
    content += class_def
    
    return content

def generate_repositories(data_model: Dict[str, Any], output_dir: Path):
    """Generar todos los repositorios"""
    
    entities = data_model["entities"]
    
    # Crear directorio si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar archivo base
    base_content = '''"""
Base repository para operaciones CRUD
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_

class BaseRepository:
    def __init__(self, db: Session, model):
        self.db = db
        self.model = model
    
    def get_by_id(self, id: str):
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(self.model.id == id).first()
    
    def get_all(self, skip: int = 0, limit: int = 100):
        """Obtener todas las entidades con paginación"""
        return self.db.query(self.model).offset(skip).limit(limit).all()
    
    def count(self) -> int:
        """Contar total de entidades"""
        return self.db.query(self.model).count()
    
    def create(self, data: Dict[str, Any]):
        """Crear nueva entidad"""
        db_entity = self.model(**data)
        self.db.add(db_entity)
        self.db.commit()
        self.db.refresh(db_entity)
        return db_entity
    
    def update(self, id: str, data: Dict[str, Any]):
        """Actualizar entidad existente"""
        db_entity = self.get_by_id(id)
        if db_entity:
            for key, value in data.items():
                if hasattr(db_entity, key):
                    setattr(db_entity, key, value)
            self.db.commit()
            self.db.refresh(db_entity)
        return db_entity
    
    def delete(self, id: str) -> bool:
        """Eliminar entidad"""
        db_entity = self.get_by_id(id)
        if db_entity:
            self.db.delete(db_entity)
            self.db.commit()
            return True
        return False
    
    def exists(self, id: str) -> bool:
        """Verificar si la entidad existe"""
        return self.db.query(self.model).filter(self.model.id == id).first() is not None
'''
    
    with open(output_dir / "base.py", "w", encoding="utf-8") as f:
        f.write(base_content)
    
    # Generar __init__.py
    init_content = '''"""
Repositorios generados automáticamente
"""

from .base import BaseRepository

# Importar todos los repositorios
'''
    
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"from .{entity_name.lower()}_repository import {entity_name}Repository\n"
    
    init_content += "\n__all__ = [\n"
    init_content += "    'BaseRepository',\n"
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"    '{entity_name}Repository',\n"
    init_content += "]\n"
    
    with open(output_dir / "__init__.py", "w", encoding="utf-8") as f:
        f.write(init_content)
    
    # Generar cada repositorio
    for entity in entities:
        entity_name = entity["name"]
        repository_content = generate_repository(entity)
        
        filename = f"{entity_name.lower()}_repository.py"
        filepath = output_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(repository_content)
        
        print(f"✅ Generado: {filepath}")

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Generador de repositorios desde modelo de datos")
    parser.add_argument("--input", "-i", required=True, help="Archivo de modelo de datos de entrada")
    parser.add_argument("--output", "-o", required=True, help="Directorio de salida para los repositorios")
    parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    
    # Leer modelo de datos
    with open(args.input, 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Generar repositorios
    output_dir = Path(args.output)
    generate_repositories(data_model, output_dir)
    
    print(f"\n✅ Generación completada!")
    print(f"📁 Directorio de salida: {output_dir}")
    print(f"📊 Repositorios generados: {len(data_model['entities'])}")

if __name__ == "__main__":
    main()
