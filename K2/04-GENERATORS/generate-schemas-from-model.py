#!/usr/bin/env python3
"""
Generador de Schemas Pydantic desde Modelo de Datos

Este script lee el archivo data-model.json y genera automáticamente
los schemas Pydantic para el backend siguiendo las convenciones.

Uso:
    python generate-schemas-from-model.py [--input data-model.json] [--output schemas/]
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, List, Any


class PydanticGenerator:
    """Generador de schemas Pydantic desde modelo de datos"""
    
    def __init__(self, input_file: str = "01-TEMPLATES/data-model.json"):
        self.input_file = Path(input_file)
        self.data_model = None
        self.schemas = []
    
    def load_data_model(self):
        """Carga el modelo de datos"""
        if not self.input_file.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {self.input_file}")
        
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.data_model = json.load(f)
    
    def convert_type_to_pydantic(self, field_type: str) -> str:
        """Convierte tipo de base de datos a Pydantic"""
        type_mapping = {
            'string': 'str',
            'text': 'str',
            'integer': 'int',
            'decimal': 'float',
            'float': 'float',
            'boolean': 'bool',
            'datetime': 'datetime',
            'uuid': 'UUID',
            'json': 'dict'
        }
        return type_mapping.get(field_type, 'Any')
    
    def generate_imports(self) -> str:
        """Genera imports necesarios"""
        return """from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List
from datetime import datetime
import uuid
from .base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema"""
    
    def generate_create_schema(self, entity: Dict[str, Any]) -> str:
        """Genera schema para crear entidad"""
        entity_name = entity['name']
        fields = entity.get('fields', [])
        
        lines = [f"class {entity_name}Create(BaseCreateSchema):"]
        
        for field in fields:
            field_name = field['name']
            field_type = self.convert_type_to_pydantic(field['type'])
            
            # Excluir campos que no se envían en creación
            if field_name in ['id', 'created_at', 'updated_at']:
                continue
            
            # Campo opcional si no es requerido
            optional = "" if field.get('required', True) else " = None"
            
            # Comentario con descripción
            description = field.get('description', '')
            if description:
                lines.append(f"    \"\"\"{description}\"\"\"")
            
            lines.append(f"    {field_name}: {field_type}{optional}")
            
            # Agregar validaciones
            validations = field.get('validation', {})
            if validations:
                lines.append("")
                lines.append(f"    @validator('{field_name}')")
                lines.append(f"    def validate_{field_name}(cls, v):")
                
                if 'min_length' in validations:
                    lines.append(f"        if len(v) < {validations['min_length']}:")
                    lines.append(f"            raise ValueError('{field_name} must be at least {validations['min_length']} characters')")
                
                if 'max_length' in validations:
                    lines.append(f"        if len(v) > {validations['max_length']}:")
                    lines.append(f"            raise ValueError('{field_name} must be less than {validations['max_length']} characters')")
                
                if 'pattern' in validations:
                    lines.append(f"        if not re.match(r\"{validations['pattern']}\", v):")
                    lines.append(f"            raise ValueError('{field_name} format is invalid')")
                
                lines.append("        return v")
        
        return "\n".join(lines)
    
    def generate_update_schema(self, entity: Dict[str, Any]) -> str:
        """Genera schema para actualizar entidad"""
        entity_name = entity['name']
        fields = entity.get('fields', [])
        
        lines = [f"class {entity_name}Update(BaseUpdateSchema):"]
        
        for field in fields:
            field_name = field['name']
            field_type = self.convert_type_to_pydantic(field['type'])
            
            # Excluir campos que no se actualizan
            if field_name in ['id', 'created_at']:
                continue
            
            # Todos los campos son opcionales en update
            optional = " = None"
            
            # Comentario con descripción
            description = field.get('description', '')
            if description:
                lines.append(f"    \"\"\"{description}\"\"\"")
            
            lines.append(f"    {field_name}: Optional[{field_type}]{optional}")
            
            # Agregar validaciones
            validations = field.get('validation', {})
            if validations:
                lines.append("")
                lines.append(f"    @validator('{field_name}')")
                lines.append(f"    def validate_{field_name}(cls, v):")
                lines.append("        if v is not None:")
                
                if 'min_length' in validations:
                    lines.append(f"            if len(v) < {validations['min_length']}:")
                    lines.append(f"                raise ValueError('{field_name} must be at least {validations['min_length']} characters')")
                
                if 'max_length' in validations:
                    lines.append(f"            if len(v) > {validations['max_length']}:")
                    lines.append(f"                raise ValueError('{field_name} must be less than {validations['max_length']} characters')")
                
                if 'pattern' in validations:
                    lines.append(f"            if not re.match(r\"{validations['pattern']}\", v):")
                    lines.append(f"                raise ValueError('{field_name} format is invalid')")
                
                lines.append("        return v")
        
        return "\n".join(lines)
    
    def generate_response_schema(self, entity: Dict[str, Any]) -> str:
        """Genera schema para respuesta"""
        entity_name = entity['name']
        fields = entity.get('fields', [])
        
        lines = [f"class {entity_name}Response(BaseResponseSchema):"]
        
        for field in fields:
            field_name = field['name']
            field_type = self.convert_type_to_pydantic(field['type'])
            
            # Comentario con descripción
            description = field.get('description', '')
            if description:
                lines.append(f"    \"\"\"{description}\"\"\"")
            
            lines.append(f"    {field_name}: {field_type}")
        
        return "\n".join(lines)
    
    def generate_list_response_schema(self, entity: Dict[str, Any]) -> str:
        """Genera schema para respuesta de lista"""
        entity_name = entity['name']
        
        return f"""class {entity_name}ListResponse(BaseModel):
    items: List[{entity_name}Response]
    total: int
    page: int
    limit: int"""
    
    def generate_entity_schemas(self, entity: Dict[str, Any]) -> str:
        """Genera todos los schemas para una entidad"""
        entity_name = entity['name']
        
        schemas = []
        
        # Schema de creación
        schemas.append(self.generate_create_schema(entity))
        schemas.append("")
        
        # Schema de actualización
        schemas.append(self.generate_update_schema(entity))
        schemas.append("")
        
        # Schema de respuesta
        schemas.append(self.generate_response_schema(entity))
        schemas.append("")
        
        # Schema de respuesta de lista
        schemas.append(self.generate_list_response_schema(entity))
        
        return "\n".join(schemas)
    
    def generate_base_schemas(self) -> str:
        """Genera schemas base"""
        return """from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid

class BaseSchema(BaseModel):
    \"\"\"Schema base con configuración común\"\"\"
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            uuid.UUID: lambda v: str(v)
        }

class BaseCreateSchema(BaseSchema):
    \"\"\"Schema base para creación\"\"\"
    pass

class BaseUpdateSchema(BaseSchema):
    \"\"\"Schema base para actualización\"\"\"
    pass

class BaseResponseSchema(BaseSchema):
    \"\"\"Schema base para respuesta\"\"\"
    id: uuid.UUID
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]"""
    
    def generate_auth_schemas(self) -> str:
        """Genera schemas para autenticación"""
        return """from pydantic import BaseModel, EmailStr
from typing import Optional
from .users.schemas import UserResponse

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str
    first_name: str
    last_name: str

class TokenData(BaseModel):
    user_id: Optional[str] = None
    email: Optional[str] = None
    roles: Optional[List[str]] = None"""
    
    def generate_all_schemas(self):
        """Genera todos los schemas"""
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        self.schemas = []
        
        # Schemas base
        self.schemas.append(self.generate_base_schemas())
        self.schemas.append("")
        
        # Schemas para cada entidad
        for entity in self.data_model.get('entities', []):
            entity_schemas = self.generate_entity_schemas(entity)
            self.schemas.append(entity_schemas)
            self.schemas.append("")
        
        # Schemas de autenticación
        self.schemas.append(self.generate_auth_schemas())
    
    def save_to_files(self, output_dir: str = "schemas/"):
        """Guarda los schemas en archivos separados"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        # Archivo principal con todos los schemas
        main_file = output_path / "__init__.py"
        with open(main_file, 'w', encoding='utf-8') as f:
            f.write("# Schemas generados automáticamente\n")
            f.write("# Generated from data-model.json\n\n")
            f.write("\n".join(self.schemas))
        
        print(f"✅ Schemas generados en: {main_file}")
        
        # Archivos separados por entidad
        for entity in self.data_model.get('entities', []):
            entity_name = entity['name']
            entity_file = output_path / f"{entity_name.lower()}.py"
            
            entity_schemas = self.generate_entity_schemas(entity)
            
            with open(entity_file, 'w', encoding='utf-8') as f:
                f.write(f"# Schemas for {entity_name} entity\n")
                f.write(f"# Generated from data-model.json\n\n")
                f.write(self.generate_imports())
                f.write("\n\n")
                f.write(entity_schemas)
            
            print(f"✅ Schemas para {entity_name} generados en: {entity_file}")
        
        # Archivo de schemas base
        base_file = output_path / "base.py"
        with open(base_file, 'w', encoding='utf-8') as f:
            f.write("# Base schemas\n")
            f.write("# Generated from data-model.json\n\n")
            f.write(self.generate_base_schemas())
        
        print(f"✅ Schemas base generados en: {base_file}")
        
        # Archivo de schemas de autenticación
        auth_file = output_path / "auth.py"
        with open(auth_file, 'w', encoding='utf-8') as f:
            f.write("# Authentication schemas\n")
            f.write("# Generated from data-model.json\n\n")
            f.write(self.generate_auth_schemas())
        
        print(f"✅ Schemas de autenticación generados en: {auth_file}")
    
    def print_summary(self):
        """Imprime resumen de la generación"""
        print("\n" + "="*60)
        print("RESUMEN DE GENERACIÓN DE SCHEMAS")
        print("="*60)
        
        if not self.data_model:
            return
        
        entities = self.data_model.get('entities', [])
        
        print(f"\n📊 Estadísticas:")
        print(f"  • Entidades procesadas: {len(entities)}")
        print(f"  • Schemas generados: {len(entities) * 4 + 2}")  # 4 por entidad + base + auth
        
        print(f"\n🔧 Schemas generados por entidad:")
        for entity in entities:
            entity_name = entity['name']
            print(f"  • {entity_name}:")
            print(f"    - {entity_name}Create")
            print(f"    - {entity_name}Update")
            print(f"    - {entity_name}Response")
            print(f"    - {entity_name}ListResponse")
        
        print(f"\n📁 Archivos generados:")
        print(f"  • __init__.py (todos los schemas)")
        print(f"  • base.py (schemas base)")
        print(f"  • auth.py (schemas de autenticación)")
        for entity in entities:
            print(f"  • {entity['name'].lower()}.py")
        
        print("="*60)


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description='Generador de schemas Pydantic desde modelo de datos')
    parser.add_argument('--input', '-i', default='01-TEMPLATES/data-model.json',
                       help='Archivo de modelo de datos de entrada')
    parser.add_argument('--output', '-o', default='schemas/',
                       help='Directorio de salida para los schemas')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Mostrar información detallada')
    
    args = parser.parse_args()
    
    try:
        generator = PydanticGenerator(args.input)
        
        print("🚀 Generando schemas Pydantic...")
        
        # Cargar modelo de datos
        generator.load_data_model()
        
        # Generar schemas
        generator.generate_all_schemas()
        
        # Guardar archivos
        generator.save_to_files(args.output)
        
        # Mostrar resumen
        if args.verbose:
            generator.print_summary()
        
        print("✅ Generación completada exitosamente")
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
