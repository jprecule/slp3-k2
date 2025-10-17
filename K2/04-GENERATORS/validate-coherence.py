#!/usr/bin/env python3
"""
Validador de Coherencia Frontend-Backend

Este script valida que la coherencia entre Frontend y Backend
sea mantenida durante el desarrollo.

Uso:
    python validate-coherence.py [--verbose] [--fix]
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, List, Any, Tuple
import re


class CoherenceValidator:
    """Validador de coherencia Frontend-Backend"""
    
    def __init__(self, project_root: str = ".", verbose: bool = False):
        self.project_root = Path(project_root)
        self.verbose = verbose
        self.errors: List[str] = []
        self.warnings: List[str] = []
        
        # Archivos a validar
        self.data_model_path = self.project_root / '01-TEMPLATES' / 'data-model.json'
        self.ui_spec_path = self.project_root / '01-TEMPLATES' / 'ui-specification.json'
        self.api_endpoints_path = self.project_root / '01-TEMPLATES' / 'api-endpoints.json'
    
    def _log(self, message: str, level: str = "INFO"):
        """Log con niveles"""
        if self.verbose or level in ["ERROR", "WARNING"]:
            print(f"[{level}] {message}")
    
    def load_files(self) -> Tuple[Dict, Dict, Dict]:
        """Carga todos los archivos necesarios"""
        if not all(path.exists() for path in [self.data_model_path, self.ui_spec_path, self.api_endpoints_path]):
            self.errors.append("Archivos requeridos para validación de coherencia no encontrados")
            return {}, {}, {}
        
        with open(self.data_model_path, 'r', encoding='utf-8') as f:
            data_model = json.load(f)
        
        with open(self.ui_spec_path, 'r', encoding='utf-8') as f:
            ui_spec = json.load(f)
        
        with open(self.api_endpoints_path, 'r', encoding='utf-8') as f:
            api_endpoints = json.load(f)
        
        return data_model, ui_spec, api_endpoints
    
    def validate_entity_references(self, data_model: Dict, ui_spec: Dict, api_endpoints: Dict):
        """Valida que las entidades referenciadas existan"""
        self._log("Validando referencias de entidades...")
        
        # Extraer entidades del modelo de datos
        entities = {entity['name']: entity for entity in data_model.get('entities', [])}
        
        # Validar que las páginas referencien entidades existentes
        for page in ui_spec.get('pages', []):
            entity_name = page.get('entity')
            if entity_name and entity_name not in entities:
                self.errors.append(f"Página {page['name']} referencia entidad inexistente: {entity_name}")
        
        # Validar que los endpoints referencien entidades existentes
        for endpoint in api_endpoints.get('endpoints', []):
            entity_name = endpoint['entity']
            if entity_name not in entities:
                self.errors.append(f"Endpoint referencia entidad inexistente: {entity_name}")
    
    def validate_field_references(self, data_model: Dict, ui_spec: Dict):
        """Valida que los campos en UI existan en el modelo de datos"""
        self._log("Validando referencias de campos...")
        
        # Extraer entidades del modelo de datos
        entities = {entity['name']: entity for entity in data_model.get('entities', [])}
        
        # Validar que los campos en UI existan en el modelo de datos
        for page in ui_spec.get('pages', []):
            entity_name = page.get('entity')
            if entity_name and entity_name in entities:
                entity_fields = {field['name'] for field in entities[entity_name]['fields']}
                
                for component in page.get('components', []):
                    for field_name in component.get('entity_fields', []):
                        if field_name not in entity_fields:
                            self.errors.append(f"Campo {field_name} en página {page['name']} no existe en entidad {entity_name}")
    
    def validate_endpoint_references(self, ui_spec: Dict, api_endpoints: Dict):
        """Valida que los endpoints referenciados en UI existan en la API"""
        self._log("Validando referencias de endpoints...")
        
        # Extraer endpoints de la API
        api_endpoints_dict = {}
        for endpoint in api_endpoints.get('endpoints', []):
            for operation in endpoint['operations']:
                key = f"{operation['method']} {operation['path']}"
                api_endpoints_dict[key] = operation
        
        # Validar que los endpoints referenciados en UI existan
        for page in ui_spec.get('pages', []):
            for component in page.get('components', []):
                for action in component.get('actions', []):
                    if 'endpoint' in action:
                        endpoint = action['endpoint']
                        method = action.get('method', 'GET')
                        key = f"{method} {endpoint}"
                        
                        if key not in api_endpoints_dict:
                            self.warnings.append(f"Endpoint {key} referenciado en página {page['name']} no existe en la API")
    
    def validate_type_consistency(self, data_model: Dict, ui_spec: Dict):
        """Valida consistencia de tipos entre modelo de datos y UI"""
        self._log("Validando consistencia de tipos...")
        
        # Mapeo de tipos
        type_mapping = {
            'string': 'text',
            'integer': 'number',
            'boolean': 'checkbox',
            'datetime': 'date',
            'uuid': 'text',
            'text': 'textarea'
        }
        
        # Extraer entidades del modelo de datos
        entities = {entity['name']: entity for entity in data_model.get('entities', [])}
        
        # Validar consistencia de tipos en formularios
        for form in ui_spec.get('forms', []):
            entity_name = form.get('entity')
            if entity_name and entity_name in entities:
                entity_fields = {field['name']: field for field in entities[entity_name]['fields']}
                
                for field in form.get('fields', []):
                    field_name = field['name']
                    field_type = field['type']
                    
                    if field_name in entity_fields:
                        entity_field_type = entity_fields[field_name]['type']
                        expected_ui_type = type_mapping.get(entity_field_type, 'text')
                        
                        if field_type != expected_ui_type:
                            self.warnings.append(f"Tipo inconsistente para campo {field_name} en formulario {form['name']}: modelo={entity_field_type}, UI={field_type}")
    
    def validate_validation_rules(self, data_model: Dict, ui_spec: Dict):
        """Valida que las reglas de validación sean consistentes"""
        self._log("Validando reglas de validación...")
        
        # Extraer entidades del modelo de datos
        entities = {entity['name']: entity for entity in data_model.get('entities', [])}
        
        # Validar consistencia de validaciones en formularios
        for form in ui_spec.get('forms', []):
            entity_name = form.get('entity')
            if entity_name and entity_name in entities:
                entity_fields = {field['name']: field for field in entities[entity_name]['fields']}
                
                for field in form.get('fields', []):
                    field_name = field['name']
                    
                    if field_name in entity_fields:
                        entity_field = entity_fields[field_name]
                        entity_validations = entity_field.get('validation', {})
                        
                        # Verificar validaciones requeridas
                        if entity_field.get('required', True):
                            ui_validations = field.get('validation', [])
                            has_required_validation = any(v['type'] == 'required' for v in ui_validations)
                            
                            if not has_required_validation:
                                self.warnings.append(f"Campo {field_name} es requerido en modelo pero no tiene validación 'required' en UI")
                        
                        # Verificar validaciones de longitud
                        if 'max_length' in entity_validations:
                            ui_validations = field.get('validation', [])
                            has_max_length_validation = any(
                                v['type'] == 'max_length' and v['value'] == str(entity_validations['max_length'])
                                for v in ui_validations
                            )
                            
                            if not has_max_length_validation:
                                self.warnings.append(f"Campo {field_name} tiene max_length={entity_validations['max_length']} en modelo pero no en UI")
    
    def validate_naming_conventions(self, data_model: Dict, ui_spec: Dict, api_endpoints: Dict):
        """Valida convenciones de nombres"""
        self._log("Validando convenciones de nombres...")
        
        # Validar nombres de entidades (PascalCase)
        for entity in data_model.get('entities', []):
            entity_name = entity['name']
            if not re.match(r'^[A-Z][a-zA-Z0-9]*$', entity_name):
                self.errors.append(f"Nombre de entidad debe ser PascalCase: {entity_name}")
            
            # Validar nombres de tablas (snake_case)
            table_name = entity['table_name']
            if not re.match(r'^[a-z][a-z0-9_]*$', table_name):
                self.errors.append(f"Nombre de tabla debe ser snake_case: {table_name}")
        
        # Validar nombres de páginas (PascalCase)
        for page in ui_spec.get('pages', []):
            page_name = page['name']
            if not re.match(r'^[A-Z][a-zA-Z0-9]*$', page_name):
                self.errors.append(f"Nombre de página debe ser PascalCase: {page_name}")
        
        # Validar nombres de endpoints (kebab-case)
        for endpoint in api_endpoints.get('endpoints', []):
            resource_name = endpoint['resource']
            if not re.match(r'^[a-z][a-z0-9-]*$', resource_name):
                self.errors.append(f"Nombre de recurso debe ser kebab-case: {resource_name}")
    
    def validate_crud_completeness(self, data_model: Dict, api_endpoints: Dict):
        """Valida que todas las entidades tengan CRUD completo"""
        self._log("Validando completitud de CRUD...")
        
        # Extraer entidades del modelo de datos
        entities = {entity['name']: entity for entity in data_model.get('entities', [])}
        
        # Validar que cada entidad tenga operaciones CRUD completas
        for endpoint in api_endpoints.get('endpoints', []):
            entity_name = endpoint['entity']
            if entity_name in entities:
                operations = endpoint['operations']
                operation_methods = [op['method'] for op in operations]
                
                # Verificar operaciones CRUD básicas
                if 'GET' not in operation_methods:
                    self.warnings.append(f"Entidad {entity_name}: Falta operación GET (listar)")
                
                if 'POST' not in operation_methods:
                    self.warnings.append(f"Entidad {entity_name}: Falta operación POST (crear)")
                
                if 'PUT' not in operation_methods:
                    self.warnings.append(f"Entidad {entity_name}: Falta operación PUT (actualizar)")
                
                if 'DELETE' not in operation_methods:
                    self.warnings.append(f"Entidad {entity_name}: Falta operación DELETE (eliminar)")
    
    def validate_all(self) -> bool:
        """Ejecuta todas las validaciones"""
        self._log("Iniciando validación de coherencia Frontend-Backend...")
        
        # Cargar archivos
        data_model, ui_spec, api_endpoints = self.load_files()
        
        if not data_model:
            return False
        
        # Ejecutar validaciones
        validations = [
            ("Referencias de Entidades", lambda: self.validate_entity_references(data_model, ui_spec, api_endpoints)),
            ("Referencias de Campos", lambda: self.validate_field_references(data_model, ui_spec)),
            ("Referencias de Endpoints", lambda: self.validate_endpoint_references(ui_spec, api_endpoints)),
            ("Consistencia de Tipos", lambda: self.validate_type_consistency(data_model, ui_spec)),
            ("Reglas de Validación", lambda: self.validate_validation_rules(data_model, ui_spec)),
            ("Convenciones de Nombres", lambda: self.validate_naming_conventions(data_model, ui_spec, api_endpoints)),
            ("Completitud de CRUD", lambda: self.validate_crud_completeness(data_model, api_endpoints))
        ]
        
        all_passed = True
        
        for validation_name, validation_func in validations:
            self._log(f"\n--- {validation_name} ---")
            try:
                validation_func()
            except Exception as e:
                self.errors.append(f"Error en validación {validation_name}: {e}")
                all_passed = False
        
        return all_passed
    
    def print_summary(self):
        """Imprime resumen de la validación"""
        print("\n" + "="*60)
        print("RESUMEN DE VALIDACIÓN DE COHERENCIA")
        print("="*60)
        
        if self.errors:
            print(f"\n❌ ERRORES ({len(self.errors)}):")
            for error in self.errors:
                print(f"  • {error}")
        
        if self.warnings:
            print(f"\n⚠️  ADVERTENCIAS ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  • {warning}")
        
        if not self.errors and not self.warnings:
            print("\n✅ ¡Validación exitosa! No se encontraron errores ni advertencias.")
        elif not self.errors:
            print(f"\n✅ Validación exitosa con {len(self.warnings)} advertencias.")
        else:
            print(f"\n❌ Validación fallida con {len(self.errors)} errores.")
        
        print("="*60)


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description='Validador de coherencia Frontend-Backend')
    parser.add_argument('--verbose', '-v', action='store_true', help='Mostrar información detallada')
    parser.add_argument('--fix', action='store_true', help='Intentar corregir errores automáticamente')
    parser.add_argument('--project-root', default='.', help='Directorio raíz del proyecto')
    
    args = parser.parse_args()
    
    validator = CoherenceValidator(args.project_root, args.verbose)
    
    try:
        success = validator.validate_all()
        validator.print_summary()
        
        # Exit code: 0 si todo OK, 1 si hay errores
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        print("\n\nValidación interrumpida por el usuario.")
        sys.exit(1)
    except Exception as e:
        print(f"\nError inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()