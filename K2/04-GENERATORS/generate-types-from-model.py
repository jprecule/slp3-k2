#!/usr/bin/env python3
"""
Generador de Tipos TypeScript desde Modelo de Datos

Este script lee el archivo data-model.json y genera automáticamente
las interfaces TypeScript para el frontend siguiendo las convenciones.

Uso:
    python generate-types-from-model.py [--input data-model.json] [--output types/]
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, List, Any
from naming_utils import EntityNaming, NamingConverter


class TypeScriptGenerator:
    """Generador de tipos TypeScript desde modelo de datos"""
    
    def __init__(self, input_file: str = "01-TEMPLATES/data-model.json"):
        self.input_file = Path(input_file)
        self.data_model = None
        self.types = []
    
    def load_data_model(self):
        """Carga el modelo de datos"""
        if not self.input_file.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {self.input_file}")
        
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.data_model = json.load(f)
    
    def convert_type_to_typescript(self, field_type: str) -> str:
        """Convierte tipo de base de datos a TypeScript"""
        type_mapping = {
            'string': 'string',
            'text': 'string',
            'integer': 'number',
            'decimal': 'number',
            'float': 'number',
            'boolean': 'boolean',
            'datetime': 'string',  # ISO string format
            'uuid': 'string',
            'json': 'Record<string, any>'
        }
        return type_mapping.get(field_type, 'any')
    
    def generate_imports(self) -> str:
        """Genera imports necesarios"""
        return """// Tipos generados automáticamente
// Generated from data-model.json

export interface BaseEntity {
  id: string;
  is_active: boolean;
  created_at: string;
  updated_at?: string;
}

export interface PaginationParams {
  page?: number;
  limit?: number;
  skip?: number;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  limit: number;
}

export interface ApiResponse<T> {
  data: T;
  status: number;
  message?: string;
}

export interface ApiError {
  detail: string;
  status_code: number;
}"""
    
    def generate_entity_interface(self, entity: Dict[str, Any]) -> str:
        """Genera interfaz TypeScript para una entidad"""
        entity_name = entity['name']
        entity_names = EntityNaming.get_entity_names(entity_name)
        fields = entity.get('fields', [])
        
        lines = [f"export interface {entity_names['PascalCase']} extends BaseEntity {{"]
        
        for field in fields:
            field_name = field['name']
            field_names = EntityNaming.get_field_names(field_name)
            field_type = self.convert_type_to_typescript(field['type'])
            
            # Campo opcional si no es requerido
            optional = "" if field.get('required', True) else "?"
            
            # Comentario con descripción
            description = field.get('description', '')
            if description:
                lines.append(f"  /** {description} */")
            
            lines.append(f"  {field_names['camelCase']}{optional}: {field_type};")
        
        lines.append("}")
        return "\n".join(lines)
    
    def generate_create_interface(self, entity: Dict[str, Any]) -> str:
        """Genera interfaz para crear entidad"""
        entity_name = entity['name']
        entity_names = EntityNaming.get_entity_names(entity_name)
        fields = entity.get('fields', [])
        
        lines = [f"export interface Create{entity_names['PascalCase']} {{"]
        
        for field in fields:
            field_name = field['name']
            field_names = EntityNaming.get_field_names(field_name)
            field_type = self.convert_type_to_typescript(field['type'])
            
            # Excluir campos que no se envían en creación
            if field_name in ['id', 'created_at', 'updated_at']:
                continue
            
            # Campo opcional si no es requerido
            optional = "" if field.get('required', True) else "?"
            
            # Comentario con descripción
            description = field.get('description', '')
            if description:
                lines.append(f"  /** {description} */")
            
            lines.append(f"  {field_names['camelCase']}{optional}: {field_type};")
        
        lines.append("}")
        return "\n".join(lines)
    
    def generate_update_interface(self, entity: Dict[str, Any]) -> str:
        """Genera interfaz para actualizar entidad"""
        entity_name = entity['name']
        entity_names = EntityNaming.get_entity_names(entity_name)
        fields = entity.get('fields', [])
        
        lines = [f"export interface Update{entity_names['PascalCase']} {{"]
        
        for field in fields:
            field_name = field['name']
            field_names = EntityNaming.get_field_names(field_name)
            field_type = self.convert_type_to_typescript(field['type'])
            
            # Excluir campos que no se actualizan
            if field_name in ['id', 'created_at']:
                continue
            
            # Todos los campos son opcionales en update
            optional = "?"
            
            # Comentario con descripción
            description = field.get('description', '')
            if description:
                lines.append(f"  /** {description} */")
            
            lines.append(f"  {field_names['camelCase']}{optional}: {field_type};")
        
        lines.append("}")
        return "\n".join(lines)
    
    def generate_list_response_interface(self, entity: Dict[str, Any]) -> str:
        """Genera interfaz para respuesta de lista"""
        entity_name = entity['name']
        entity_names = EntityNaming.get_entity_names(entity_name)
        
        return f"""export interface {entity_names['PascalCase']}ListResponse extends PaginatedResponse<{entity_names['PascalCase']}> {{
  // Lista paginada de {entity_names['PascalCase']}
}}"""
    
    def generate_entity_types(self, entity: Dict[str, Any]) -> str:
        """Genera todos los tipos para una entidad"""
        entity_name = entity['name']
        
        types = []
        
        # Interfaz principal
        types.append(self.generate_entity_interface(entity))
        types.append("")
        
        # Interfaz de creación
        types.append(self.generate_create_interface(entity))
        types.append("")
        
        # Interfaz de actualización
        types.append(self.generate_update_interface(entity))
        types.append("")
        
        # Interfaz de respuesta de lista
        types.append(self.generate_list_response_interface(entity))
        
        return "\n".join(types)
    
    def generate_auth_types(self) -> str:
        """Genera tipos para autenticación"""
        return """// Tipos de autenticación
export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  expires_in: number;
  user: User;
}

export interface RegisterRequest {
  username: string;
  email: string;
  password: string;
  first_name: string;
  last_name: string;
}

export interface TokenData {
  user_id?: string;
  email?: string;
  roles?: string[];
}

export interface AuthState {
  isAuthenticated: boolean;
  user: User | null;
  token: string | null;
  loading: boolean;
  error: string | null;
}"""
    
    def generate_form_types(self) -> str:
        """Genera tipos para formularios"""
        return """// Tipos de formularios
export interface FormField {
  name: string;
  type: 'text' | 'email' | 'password' | 'number' | 'checkbox' | 'select' | 'textarea' | 'date';
  label: string;
  placeholder?: string;
  required?: boolean;
  validation?: {
    min?: number;
    max?: number;
    minLength?: number;
    maxLength?: number;
    pattern?: string;
    message?: string;
  };
  options?: Array<{ value: string; label: string }>;
}

export interface FormState {
  values: Record<string, any>;
  errors: Record<string, string>;
  touched: Record<string, boolean>;
  isSubmitting: boolean;
  isValid: boolean;
}

export interface FormProps {
  initialValues: Record<string, any>;
  onSubmit: (values: Record<string, any>) => void;
  validation?: (values: Record<string, any>) => Record<string, string>;
  fields: FormField[];
}"""
    
    def generate_table_types(self) -> str:
        """Genera tipos para tablas"""
        return """// Tipos de tablas
export interface TableColumn {
  key: string;
  title: string;
  dataIndex: string;
  sorter?: boolean;
  filterable?: boolean;
  render?: (value: any, record: any) => React.ReactNode;
}

export interface TableProps {
  columns: TableColumn[];
  data: any[];
  loading?: boolean;
  pagination?: {
    current: number;
    pageSize: number;
    total: number;
    onChange: (page: number, pageSize: number) => void;
  };
  rowKey: string;
  onRow?: (record: any) => {
    onClick?: () => void;
    onDoubleClick?: () => void;
  };
}

export interface TableState {
  data: any[];
  loading: boolean;
  pagination: {
    current: number;
    pageSize: number;
    total: number;
  };
  filters: Record<string, any>;
  sorter: {
    field: string;
    order: 'ascend' | 'descend';
  } | null;
}"""
    
    def generate_all_types(self):
        """Genera todos los tipos"""
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        self.types = []
        
        # Imports y tipos base
        self.types.append(self.generate_imports())
        self.types.append("")
        
        # Tipos para cada entidad
        for entity in self.data_model.get('entities', []):
            entity_types = self.generate_entity_types(entity)
            self.types.append(entity_types)
            self.types.append("")
        
        # Tipos de autenticación
        self.types.append(self.generate_auth_types())
        self.types.append("")
        
        # Tipos de formularios
        self.types.append(self.generate_form_types())
        self.types.append("")
        
        # Tipos de tablas
        self.types.append(self.generate_table_types())
    
    def save_to_files(self, output_dir: str = "types/"):
        """Guarda los tipos en archivos separados"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        # Archivo principal con todos los tipos
        main_file = output_path / "index.ts"
        with open(main_file, 'w', encoding='utf-8') as f:
            f.write("// Tipos generados automáticamente\n")
            f.write("// Generated from data-model.json\n\n")
            f.write("\n".join(self.types))
        
        print(f"✅ Tipos generados en: {main_file}")
        
        # Archivos separados por entidad
        for entity in self.data_model.get('entities', []):
            entity_name = entity['name']
            entity_names = EntityNaming.get_entity_names(entity_name)
            entity_file = output_path / f"{entity_names['snake_case']}.ts"
            
            entity_types = self.generate_entity_types(entity)
            
            with open(entity_file, 'w', encoding='utf-8') as f:
                f.write(f"// Tipos para {entity_names['PascalCase']} entity\n")
                f.write(f"// Generated from data-model.json\n\n")
                f.write(self.generate_imports())
                f.write("\n\n")
                f.write(entity_types)
            
            print(f"✅ Tipos para {entity_names['PascalCase']} generados en: {entity_file}")
        
        # Archivo de tipos base
        base_file = output_path / "base.ts"
        with open(base_file, 'w', encoding='utf-8') as f:
            f.write("// Tipos base\n")
            f.write("// Generated from data-model.json\n\n")
            f.write(self.generate_imports())
        
        print(f"✅ Tipos base generados en: {base_file}")
        
        # Archivo de tipos de autenticación
        auth_file = output_path / "auth.ts"
        with open(auth_file, 'w', encoding='utf-8') as f:
            f.write("// Tipos de autenticación\n")
            f.write("// Generated from data-model.json\n\n")
            f.write(self.generate_auth_types())
        
        print(f"✅ Tipos de autenticación generados en: {auth_file}")
        
        # Archivo de tipos de UI
        ui_file = output_path / "ui.ts"
        with open(ui_file, 'w', encoding='utf-8') as f:
            f.write("// Tipos de UI\n")
            f.write("// Generated from data-model.json\n\n")
            f.write(self.generate_form_types())
            f.write("\n\n")
            f.write(self.generate_table_types())
        
        print(f"✅ Tipos de UI generados en: {ui_file}")
    
    def print_summary(self):
        """Imprime resumen de la generación"""
        print("\n" + "="*60)
        print("RESUMEN DE GENERACIÓN DE TIPOS TYPESCRIPT")
        print("="*60)
        
        if not self.data_model:
            return
        
        entities = self.data_model.get('entities', [])
        
        print(f"\n📊 Estadísticas:")
        print(f"  • Entidades procesadas: {len(entities)}")
        print(f"  • Tipos generados: {len(entities) * 4 + 4}")  # 4 por entidad + base + auth + ui
        
        print(f"\n🔧 Tipos generados por entidad:")
        for entity in entities:
            entity_name = entity['name']
            print(f"  • {entity_name}:")
            print(f"    - {entity_name} (interfaz principal)")
            print(f"    - {entity_name}Create (creación)")
            print(f"    - {entity_name}Update (actualización)")
            print(f"    - {entity_name}ListResponse (lista)")
        
        print(f"\n📁 Archivos generados:")
        print(f"  • index.ts (todos los tipos)")
        print(f"  • base.ts (tipos base)")
        print(f"  • auth.ts (tipos de autenticación)")
        print(f"  • ui.ts (tipos de UI)")
        for entity in entities:
            print(f"  • {entity['name'].lower()}.ts")
        
        print("="*60)


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description='Generador de tipos TypeScript desde modelo de datos')
    parser.add_argument('--input', '-i', default='01-TEMPLATES/data-model.json',
                       help='Archivo de modelo de datos de entrada')
    parser.add_argument('--output', '-o', default='types/',
                       help='Directorio de salida para los tipos')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Mostrar información detallada')
    
    args = parser.parse_args()
    
    try:
        generator = TypeScriptGenerator(args.input)
        
        print("🚀 Generando tipos TypeScript...")
        
        # Cargar modelo de datos
        generator.load_data_model()
        
        # Generar tipos
        generator.generate_all_types()
        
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
