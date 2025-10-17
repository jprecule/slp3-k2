#!/usr/bin/env python3
"""
Generador de modelos SQLAlchemy desde data-model.json
"""

import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

def convert_type_to_sqlalchemy(field_type: str) -> str:
    """Convertir tipo de campo a SQLAlchemy"""
    type_mapping = {
        "uuid": "UUID",
        "string": "String",
        "text": "Text",
        "integer": "Integer",
        "decimal": "Numeric",
        "boolean": "Boolean",
        "datetime": "DateTime",
        "date": "Date",
        "json": "JSON",
        "email": "String"
    }
    return type_mapping.get(field_type, "String")

def generate_sqlalchemy_model(entity: Dict[str, Any]) -> str:
    """Generar modelo SQLAlchemy para una entidad"""
    
    entity_name = entity["name"]
    table_name = entity["table_name"]
    fields = entity["fields"]
    relationships = entity.get("relationships", [])
    
    # Imports
    imports = [
        "from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, Text, Numeric, JSON, ForeignKey",
        "from sqlalchemy.dialects.postgresql import UUID",
        "from sqlalchemy.orm import relationship",
        "from sqlalchemy.sql import func",
        "import uuid"
    ]
    
    # Definición de la clase
    class_def = f"""
class {entity_name}(Base):
    __tablename__ = "{table_name}"
    
"""
    
    # Campos
    field_definitions = []
    for field in fields:
        field_name = field["name"]
        field_type = field["type"]
        required = field["required"]
        unique = field.get("unique", False)
        default = field.get("default")
        max_length = field.get("max_length")
        
        # Convertir tipo
        sqlalchemy_type = convert_type_to_sqlalchemy(field_type)
        
        # Construir definición del campo
        field_def = f"    {field_name} = Column("
        
        # Tipo
        if sqlalchemy_type == "UUID":
            field_def += "UUID(as_uuid=True)"
        elif sqlalchemy_type == "String" and max_length:
            field_def += f"String({max_length})"
        else:
            field_def += sqlalchemy_type
        
        # Opciones adicionales
        options = []
        
        if not required:
            options.append("nullable=True")
        else:
            options.append("nullable=False")
            
        if unique:
            options.append("unique=True")
            
        if default:
            if default == "uuid_generate_v4()":
                options.append("default=uuid.uuid4")
            elif default == "CURRENT_TIMESTAMP":
                options.append("default=func.now()")
            elif isinstance(default, str) and default not in ["null", "None"]:
                options.append(f'default="{default}"')
            elif isinstance(default, bool):
                options.append(f"default={str(default).lower()}")
            elif isinstance(default, int):
                options.append(f"default={default}")
        
        if options:
            field_def += ", " + ", ".join(options)
        
        field_def += ")"
        
        # Descripción como comentario
        if field.get("description"):
            field_def += f"  # {field['description']}"
        
        field_definitions.append(field_def)
    
    # Relaciones
    relationship_definitions = []
    for rel in relationships:
        rel_type = rel["type"]
        target_entity = rel["target_entity"]
        foreign_key = rel["foreign_key"]
        back_populates = rel.get("back_populates")
        
        if rel_type == "many-to-one":
            rel_def = f"    {target_entity.lower()} = relationship(\"{target_entity}\""
            if back_populates:
                rel_def += f", back_populates=\"{back_populates}\""
            rel_def += ")"
            relationship_definitions.append(rel_def)
        elif rel_type == "one-to-many":
            rel_def = f"    {target_entity.lower()}s = relationship(\"{target_entity}\""
            if back_populates:
                rel_def += f", back_populates=\"{back_populates}\""
            rel_def += ")"
            relationship_definitions.append(rel_def)
        elif rel_type == "one-to-one":
            rel_def = f"    {target_entity.lower()} = relationship(\"{target_entity}\""
            if back_populates:
                rel_def += f", back_populates=\"{back_populates}\""
            rel_def += ", uselist=False)"
            relationship_definitions.append(rel_def)
    
    # Construir archivo completo
    content = "\n".join(imports) + "\n"
    content += f"from .base import Base\n\n"
    content += class_def
    content += "\n".join(field_definitions)
    
    if relationship_definitions:
        content += "\n\n"
        content += "\n".join(relationship_definitions)
    
    return content

def generate_models(data_model: Dict[str, Any], output_dir: Path):
    """Generar todos los modelos SQLAlchemy"""
    
    entities = data_model["entities"]
    
    # Crear directorio si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar archivo base
    base_content = '''"""
Base model para SQLAlchemy
"""

from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
'''
    
    with open(output_dir / "base.py", "w", encoding="utf-8") as f:
        f.write(base_content)
    
    # Generar __init__.py
    init_content = '''"""
Modelos SQLAlchemy generados automáticamente
"""

from .base import Base

# Importar todos los modelos
'''
    
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"from .{entity_name.lower()} import {entity_name}\n"
    
    init_content += "\n__all__ = [\n"
    init_content += "    'Base',\n"
    for entity in entities:
        entity_name = entity["name"]
        init_content += f"    '{entity_name}',\n"
    init_content += "]\n"
    
    with open(output_dir / "__init__.py", "w", encoding="utf-8") as f:
        f.write(init_content)
    
    # Generar cada modelo
    for entity in entities:
        entity_name = entity["name"]
        model_content = generate_sqlalchemy_model(entity)
        
        filename = f"{entity_name.lower()}.py"
        filepath = output_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(model_content)
        
        print(f"✅ Generado: {filepath}")

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Generador de modelos SQLAlchemy desde modelo de datos")
    parser.add_argument("--input", "-i", required=True, help="Archivo de modelo de datos de entrada")
    parser.add_argument("--output", "-o", required=True, help="Directorio de salida para los modelos")
    parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    
    # Leer modelo de datos
    with open(args.input, 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Generar modelos
    output_dir = Path(args.output)
    generate_models(data_model, output_dir)
    
    print(f"\n✅ Generación completada!")
    print(f"📁 Directorio de salida: {output_dir}")
    print(f"📊 Modelos generados: {len(data_model['entities'])}")

if __name__ == "__main__":
    main()
