#!/usr/bin/env python3
"""
Validador de Archivos JSON contra Schemas

Este script valida todos los archivos JSON del proyecto contra sus respectivos schemas
para asegurar que cumplan con la estructura definida.

Uso:
    python validator.py [--verbose] [--fix]
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, List, Any, Tuple
import jsonschema
from jsonschema import validate, ValidationError


class JSONValidator:
    """Validador de archivos JSON contra schemas"""
    
    def __init__(self, project_root: str = ".", verbose: bool = False):
        self.project_root = Path(project_root)
        self.verbose = verbose
        self.errors: List[str] = []
        self.warnings: List[str] = []
        
        # Archivos a validar
        self.data_model_path = self.project_root / '01-TEMPLATES' / 'data-model.json'
        self.ui_spec_path = self.project_root / '01-TEMPLATES' / 'ui-specification.json'
        self.api_endpoints_path = self.project_root / '01-TEMPLATES' / 'api-endpoints.json'
        self.project_config_path = self.project_root / '01-TEMPLATES' / 'project-config.json'
        
        # Schemas
        self.data_model_schema_path = self.project_root / '02-SCHEMAS' / 'data-model.schema.json'
        self.ui_spec_schema_path = self.project_root / '02-SCHEMAS' / 'ui-spec.schema.json'
        self.api_endpoints_schema_path = self.project_root / '02-SCHEMAS' / 'api-endpoints.schema.json'
        self.project_config_schema_path = self.project_root / '02-SCHEMAS' / 'project-config.schema.json'
    
    def _log(self, message: str, level: str = "INFO"):
        """Log con niveles"""
        if self.verbose or level in ["ERROR", "WARNING"]:
            print(f"[{level}] {message}")
    
    def load_schema(self, schema_path: Path) -> Dict:
        """Carga un schema JSON"""
        if not schema_path.exists():
            raise FileNotFoundError(f"Schema no encontrado: {schema_path}")
        
        with open(schema_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def load_json_file(self, file_path: Path) -> Dict:
        """Carga un archivo JSON"""
        if not file_path.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def validate_data_model(self) -> bool:
        """Valida el modelo de datos"""
        self._log("Validando modelo de datos...")
        
        try:
            schema = self.load_schema(self.data_model_schema_path)
            data = self.load_json_file(self.data_model_path)
            
            validate(instance=data, schema=schema)
            self._log("✅ Modelo de datos válido")
            return True
            
        except ValidationError as e:
            self.errors.append(f"Error en modelo de datos: {e.message}")
            self._log(f"❌ Error en modelo de datos: {e.message}", "ERROR")
            return False
        except Exception as e:
            self.errors.append(f"Error inesperado en modelo de datos: {e}")
            self._log(f"❌ Error inesperado en modelo de datos: {e}", "ERROR")
            return False
    
    def validate_ui_specification(self) -> bool:
        """Valida la especificación de UI"""
        self._log("Validando especificación de UI...")
        
        try:
            schema = self.load_schema(self.ui_spec_schema_path)
            data = self.load_json_file(self.ui_spec_path)
            
            validate(instance=data, schema=schema)
            self._log("✅ Especificación de UI válida")
            return True
            
        except ValidationError as e:
            self.errors.append(f"Error en especificación de UI: {e.message}")
            self._log(f"❌ Error en especificación de UI: {e.message}", "ERROR")
            return False
        except Exception as e:
            self.errors.append(f"Error inesperado en especificación de UI: {e}")
            self._log(f"❌ Error inesperado en especificación de UI: {e}", "ERROR")
            return False
    
    def validate_api_endpoints(self) -> bool:
        """Valida los endpoints de API"""
        self._log("Validando endpoints de API...")
        
        try:
            schema = self.load_schema(self.api_endpoints_schema_path)
            data = self.load_json_file(self.api_endpoints_path)
            
            validate(instance=data, schema=schema)
            self._log("✅ Endpoints de API válidos")
            return True
            
        except ValidationError as e:
            self.errors.append(f"Error en endpoints de API: {e.message}")
            self._log(f"❌ Error en endpoints de API: {e.message}", "ERROR")
            return False
        except Exception as e:
            self.errors.append(f"Error inesperado en endpoints de API: {e}")
            self._log(f"❌ Error inesperado en endpoints de API: {e}", "ERROR")
            return False
    
    def validate_project_config(self) -> bool:
        """Valida la configuración del proyecto"""
        self._log("Validando configuración del proyecto...")
        
        try:
            schema = self.load_schema(self.project_config_schema_path)
            data = self.load_json_file(self.project_config_path)
            
            validate(instance=data, schema=schema)
            self._log("✅ Configuración del proyecto válida")
            return True
            
        except ValidationError as e:
            self.errors.append(f"Error en configuración del proyecto: {e.message}")
            self._log(f"❌ Error en configuración del proyecto: {e.message}", "ERROR")
            return False
        except Exception as e:
            self.errors.append(f"Error inesperado en configuración del proyecto: {e}")
            self._log(f"❌ Error inesperado en configuración del proyecto: {e}", "ERROR")
            return False
    
    def validate_cross_references(self) -> bool:
        """Valida referencias cruzadas entre archivos"""
        self._log("Validando referencias cruzadas...")
        
        try:
            # Cargar todos los archivos
            data_model = self.load_json_file(self.data_model_path)
            ui_spec = self.load_json_file(self.ui_spec_path)
            api_endpoints = self.load_json_file(self.api_endpoints_path)
            
            # Extraer entidades del modelo de datos
            entities = {entity['name']: entity for entity in data_model.get('entities', [])}
            
            # Validar que las páginas referencien entidades existentes
            for page in ui_spec.get('pages', []):
                entity_name = page.get('entity')
                if entity_name and entity_name not in entities:
                    self.errors.append(f"Página {page['name']} referencia entidad inexistente: {entity_name}")
                    self._log(f"❌ Entidad inexistente referenciada: {entity_name}", "ERROR")
            
            # Validar que los endpoints referencien entidades existentes
            for endpoint in api_endpoints.get('endpoints', []):
                entity_name = endpoint['entity']
                if entity_name not in entities:
                    self.errors.append(f"Endpoint referencia entidad inexistente: {entity_name}")
                    self._log(f"❌ Entidad inexistente en endpoint: {entity_name}", "ERROR")
            
            if not self.errors:
                self._log("✅ Referencias cruzadas válidas")
                return True
            else:
                return False
                
        except Exception as e:
            self.errors.append(f"Error inesperado en validación de referencias cruzadas: {e}")
            self._log(f"❌ Error inesperado en referencias cruzadas: {e}", "ERROR")
            return False
    
    def validate_all(self) -> bool:
        """Ejecuta todas las validaciones"""
        self._log("Iniciando validación de archivos JSON...")
        
        validations = [
            ("Modelo de Datos", lambda: self.validate_data_model()),
            ("Especificación de UI", lambda: self.validate_ui_specification()),
            ("Endpoints de API", lambda: self.validate_api_endpoints()),
            ("Configuración del Proyecto", lambda: self.validate_project_config()),
            ("Referencias Cruzadas", lambda: self.validate_cross_references())
        ]
        
        all_passed = True
        
        for validation_name, validation_func in validations:
            self._log(f"\n--- {validation_name} ---")
            try:
                if not validation_func():
                    all_passed = False
            except Exception as e:
                self.errors.append(f"Error en validación {validation_name}: {e}")
                all_passed = False
        
        return all_passed
    
    def print_summary(self):
        """Imprime resumen de la validación"""
        print("\n" + "="*60)
        print("RESUMEN DE VALIDACIÓN DE ARCHIVOS JSON")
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
            print("\n✅ ¡Validación exitosa! Todos los archivos JSON son válidos.")
        elif not self.errors:
            print(f"\n✅ Validación exitosa con {len(self.warnings)} advertencias.")
        else:
            print(f"\n❌ Validación fallida con {len(self.errors)} errores.")
        
        print("="*60)
    
    def fix_common_issues(self) -> bool:
        """Intenta corregir errores comunes automáticamente"""
        self._log("Intentando corregir errores comunes...")
        
        fixed = False
        
        # Corregir archivos JSON mal formateados
        for file_path in [self.data_model_path, self.ui_spec_path, self.api_endpoints_path, self.project_config_path]:
            if file_path.exists():
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Intentar parsear y reformatear
                    data = json.loads(content)
                    
                    with open(file_path, 'w', encoding='utf-8') as f:
                        json.dump(data, f, indent=2, ensure_ascii=False)
                    
                    self._log(f"✅ Archivo reformateado: {file_path.name}")
                    fixed = True
                    
                except json.JSONDecodeError as e:
                    self._log(f"❌ Error de formato JSON en {file_path.name}: {e}", "ERROR")
                except Exception as e:
                    self._log(f"❌ Error inesperado en {file_path.name}: {e}", "ERROR")
        
        return fixed


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description='Validador de archivos JSON contra schemas')
    parser.add_argument('--verbose', '-v', action='store_true', help='Mostrar información detallada')
    parser.add_argument('--fix', action='store_true', help='Intentar corregir errores automáticamente')
    parser.add_argument('--project-root', default='.', help='Directorio raíz del proyecto')
    
    args = parser.parse_args()
    
    validator = JSONValidator(args.project_root, args.verbose)
    
    try:
        # Intentar corregir errores si se solicita
        if args.fix:
            validator.fix_common_issues()
        
        # Ejecutar validaciones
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