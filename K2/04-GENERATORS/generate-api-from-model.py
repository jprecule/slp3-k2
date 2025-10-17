#!/usr/bin/env python3
"""
Generador de Endpoints API desde Modelo de Datos

Este script lee el archivo data-model.json y genera automáticamente
la estructura de endpoints API para el backend siguiendo las convenciones.

Uso:
    python generate-api-from-model.py [--input data-model.json] [--output api/]
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, List, Any


class APIGenerator:
    """Generador de endpoints API desde modelo de datos"""
    
    def __init__(self, input_file: str = "01-TEMPLATES/data-model.json"):
        self.input_file = Path(input_file)
        self.data_model = None
        self.endpoints = []
    
    def load_data_model(self):
        """Carga el modelo de datos"""
        if not self.input_file.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {self.input_file}")
        
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.data_model = json.load(f)
    
    def generate_endpoint_structure(self, entity: Dict[str, Any]) -> Dict[str, Any]:
        """Genera estructura de endpoints para una entidad"""
        entity_name = entity['name']
        entity_lower = entity_name.lower()
        entity_plural = f"{entity_lower}s"
        
        return {
            "entity": entity_name,
            "resource": entity_plural,
            "base_path": f"/{entity_plural}",
            "operations": [
                {
                    "method": "GET",
                    "path": f"/{entity_plural}",
                    "summary": f"Listar {entity_plural}",
                    "description": f"Obtiene una lista paginada de {entity_plural}",
                    "parameters": [
                        {
                            "name": "skip",
                            "type": "int",
                            "default": 0,
                            "description": "Número de elementos a omitir"
                        },
                        {
                            "name": "limit",
                            "type": "int",
                            "default": 100,
                            "description": "Número máximo de elementos a retornar"
                        },
                        {
                            "name": "search",
                            "type": "str",
                            "required": False,
                            "description": "Término de búsqueda"
                        }
                    ],
                    "response": {
                        "type": "PaginatedResponse",
                        "model": f"{entity_name}ListResponse"
                    }
                },
                {
                    "method": "GET",
                    "path": f"/{entity_plural}/{{id}}",
                    "summary": f"Obtener {entity_lower} por ID",
                    "description": f"Obtiene un {entity_lower} específico por su ID",
                    "parameters": [
                        {
                            "name": "id",
                            "type": "UUID",
                            "required": True,
                            "description": f"ID del {entity_lower}"
                        }
                    ],
                    "response": {
                        "type": "SingleResponse",
                        "model": f"{entity_name}Response"
                    }
                },
                {
                    "method": "POST",
                    "path": f"/{entity_plural}",
                    "summary": f"Crear {entity_lower}",
                    "description": f"Crea un nuevo {entity_lower}",
                    "request_body": {
                        "type": "CreateRequest",
                        "model": f"{entity_name}Create"
                    },
                    "response": {
                        "type": "SingleResponse",
                        "model": f"{entity_name}Response"
                    }
                },
                {
                    "method": "PUT",
                    "path": f"/{entity_plural}/{{id}}",
                    "summary": f"Actualizar {entity_lower}",
                    "description": f"Actualiza un {entity_lower} existente",
                    "parameters": [
                        {
                            "name": "id",
                            "type": "UUID",
                            "required": True,
                            "description": f"ID del {entity_lower}"
                        }
                    ],
                    "request_body": {
                        "type": "UpdateRequest",
                        "model": f"{entity_name}Update"
                    },
                    "response": {
                        "type": "SingleResponse",
                        "model": f"{entity_name}Response"
                    }
                },
                {
                    "method": "DELETE",
                    "path": f"/{entity_plural}/{{id}}",
                    "summary": f"Eliminar {entity_lower}",
                    "description": f"Elimina un {entity_lower} existente",
                    "parameters": [
                        {
                            "name": "id",
                            "type": "UUID",
                            "required": True,
                            "description": f"ID del {entity_lower}"
                        }
                    ],
                    "response": {
                        "type": "DeleteResponse",
                        "model": "DeleteResponse"
                    }
                }
            ]
        }
    
    def generate_auth_endpoints(self) -> Dict[str, Any]:
        """Genera endpoints de autenticación"""
        return {
            "entity": "Auth",
            "resource": "auth",
            "base_path": "/auth",
            "operations": [
                {
                    "method": "POST",
                    "path": "/auth/login",
                    "summary": "Iniciar sesión",
                    "description": "Autentica un usuario y retorna tokens de acceso",
                    "request_body": {
                        "type": "LoginRequest",
                        "model": "LoginRequest"
                    },
                    "response": {
                        "type": "SingleResponse",
                        "model": "LoginResponse"
                    }
                },
                {
                    "method": "POST",
                    "path": "/auth/register",
                    "summary": "Registrar usuario",
                    "description": "Registra un nuevo usuario en el sistema",
                    "request_body": {
                        "type": "RegisterRequest",
                        "model": "RegisterRequest"
                    },
                    "response": {
                        "type": "SingleResponse",
                        "model": "UserResponse"
                    }
                },
                {
                    "method": "POST",
                    "path": "/auth/refresh",
                    "summary": "Renovar token",
                    "description": "Renueva el token de acceso usando el refresh token",
                    "request_body": {
                        "type": "RefreshRequest",
                        "model": "RefreshRequest"
                    },
                    "response": {
                        "type": "SingleResponse",
                        "model": "LoginResponse"
                    }
                },
                {
                    "method": "GET",
                    "path": "/auth/me",
                    "summary": "Información del usuario actual",
                    "description": "Obtiene la información del usuario autenticado",
                    "response": {
                        "type": "SingleResponse",
                        "model": "UserResponse"
                    }
                },
                {
                    "method": "POST",
                    "path": "/auth/logout",
                    "summary": "Cerrar sesión",
                    "description": "Cierra la sesión del usuario actual",
                    "response": {
                        "type": "SingleResponse",
                        "model": "LogoutResponse"
                    }
                }
            ]
        }
    
    def generate_health_endpoints(self) -> Dict[str, Any]:
        """Genera endpoints de salud"""
        return {
            "entity": "Health",
            "resource": "health",
            "base_path": "/health",
            "operations": [
                {
                    "method": "GET",
                    "path": "/health",
                    "summary": "Estado de salud",
                    "description": "Verifica el estado de salud del sistema",
                    "response": {
                        "type": "SingleResponse",
                        "model": "HealthResponse"
                    }
                },
                {
                    "method": "GET",
                    "path": "/health/db",
                    "summary": "Estado de la base de datos",
                    "description": "Verifica el estado de conexión a la base de datos",
                    "response": {
                        "type": "SingleResponse",
                        "model": "HealthResponse"
                    }
                }
            ]
        }
    
    def generate_all_endpoints(self):
        """Genera todos los endpoints"""
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        self.endpoints = []
        
        # Endpoints para cada entidad
        for entity in self.data_model.get('entities', []):
            endpoint = self.generate_endpoint_structure(entity)
            self.endpoints.append(endpoint)
        
        # Endpoints de autenticación
        auth_endpoint = self.generate_auth_endpoints()
        self.endpoints.append(auth_endpoint)
        
        # Endpoints de salud
        health_endpoint = self.generate_health_endpoints()
        self.endpoints.append(health_endpoint)
    
    def generate_endpoints_json(self) -> str:
        """Genera archivo JSON con todos los endpoints"""
        endpoints_data = {
            "project": {
                "name": self.data_model.get('project', {}).get('name', 'Mi Proyecto'),
                "version": self.data_model.get('project', {}).get('version', '1.0.0'),
                "description": self.data_model.get('project', {}).get('description', ''),
                "generated_at": "2024-01-01T00:00:00Z"
            },
            "api": {
                "base_url": "/api/v1",
                "version": "v1",
                "title": "API del Sistema",
                "description": "API generada automáticamente desde el modelo de datos"
            },
            "endpoints": self.endpoints
        }
        
        return json.dumps(endpoints_data, indent=2, ensure_ascii=False)
    
    def generate_endpoints_markdown(self) -> str:
        """Genera documentación Markdown de los endpoints"""
        lines = []
        
        lines.append("# Documentación de API")
        lines.append("")
        lines.append("Esta documentación fue generada automáticamente desde el modelo de datos.")
        lines.append("")
        
        for endpoint in self.endpoints:
            entity_name = endpoint['entity']
            resource = endpoint['resource']
            base_path = endpoint['base_path']
            
            lines.append(f"## {entity_name}")
            lines.append("")
            lines.append(f"**Recurso**: `{resource}`")
            lines.append(f"**Base Path**: `{base_path}`")
            lines.append("")
            
            for operation in endpoint['operations']:
                method = operation['method']
                path = operation['path']
                summary = operation['summary']
                description = operation['description']
                
                lines.append(f"### {method} {path}")
                lines.append("")
                lines.append(f"**Resumen**: {summary}")
                lines.append("")
                lines.append(f"**Descripción**: {description}")
                lines.append("")
                
                # Parámetros
                if 'parameters' in operation:
                    lines.append("**Parámetros**:")
                    lines.append("")
                    for param in operation['parameters']:
                        param_name = param['name']
                        param_type = param['type']
                        param_required = param.get('required', False)
                        param_description = param.get('description', '')
                        
                        required_text = " (requerido)" if param_required else " (opcional)"
                        lines.append(f"- `{param_name}` ({param_type}){required_text}: {param_description}")
                    lines.append("")
                
                # Request Body
                if 'request_body' in operation:
                    request_body = operation['request_body']
                    lines.append(f"**Request Body**: {request_body['type']}")
                    lines.append("")
                
                # Response
                if 'response' in operation:
                    response = operation['response']
                    lines.append(f"**Response**: {response['type']}")
                    lines.append("")
                
                lines.append("---")
                lines.append("")
        
        return "\n".join(lines)
    
    def generate_endpoints_python(self) -> str:
        """Genera código Python para los endpoints"""
        lines = []
        
        lines.append('"""Endpoints generados automáticamente desde modelo de datos"""')
        lines.append("")
        lines.append("from fastapi import APIRouter, Depends, HTTPException, status")
        lines.append("from sqlalchemy.orm import Session")
        lines.append("from typing import List")
        lines.append("")
        lines.append("from ..database import get_db")
        lines.append("from ..middleware.auth import get_current_user")
        lines.append("from ..schemas.base import PaginatedResponse")
        lines.append("")
        
        for endpoint in self.endpoints:
            entity_name = endpoint['entity']
            entity_lower = entity_name.lower()
            entity_plural = f"{entity_lower}s"
            
            lines.append(f"# Endpoints para {entity_name}")
            lines.append("")
            lines.append(f"router = APIRouter(prefix='/{entity_plural}', tags=['{entity_name}'])")
            lines.append("")
            
            for operation in endpoint['operations']:
                method = operation['method']
                path = operation['path']
                summary = operation['summary']
                description = operation['description']
                
                # Generar función del endpoint
                if method == "GET" and path.endswith("}"):
                    # GET por ID
                    lines.append(f"@router.get('/{{id}}', summary='{summary}')")
                    lines.append(f"async def get_{entity_lower}_by_id(")
                    lines.append("    id: str,")
                    lines.append("    db: Session = Depends(get_db),")
                    lines.append("    current_user = Depends(get_current_user)")
                    lines.append("):")
                    lines.append(f'    """{description}"""')
                    lines.append("    # Implementar lógica aquí")
                    lines.append("    pass")
                    lines.append("")
                
                elif method == "GET":
                    # GET lista
                    lines.append(f"@router.get('/', summary='{summary}')")
                    lines.append(f"async def list_{entity_plural}(")
                    lines.append("    skip: int = 0,")
                    lines.append("    limit: int = 100,")
                    lines.append("    search: str = None,")
                    lines.append("    db: Session = Depends(get_db),")
                    lines.append("    current_user = Depends(get_current_user)")
                    lines.append("):")
                    lines.append(f'    """{description}"""')
                    lines.append("    # Implementar lógica aquí")
                    lines.append("    pass")
                    lines.append("")
                
                elif method == "POST":
                    # POST crear
                    lines.append(f"@router.post('/', summary='{summary}')")
                    lines.append(f"async def create_{entity_lower}(")
                    lines.append(f"    {entity_lower}_data: {entity_name}Create,")
                    lines.append("    db: Session = Depends(get_db),")
                    lines.append("    current_user = Depends(get_current_user)")
                    lines.append("):")
                    lines.append(f'    """{description}"""')
                    lines.append("    # Implementar lógica aquí")
                    lines.append("    pass")
                    lines.append("")
                
                elif method == "PUT":
                    # PUT actualizar
                    lines.append(f"@router.put('/{{id}}', summary='{summary}')")
                    lines.append(f"async def update_{entity_lower}(")
                    lines.append("    id: str,")
                    lines.append(f"    {entity_lower}_data: {entity_name}Update,")
                    lines.append("    db: Session = Depends(get_db),")
                    lines.append("    current_user = Depends(get_current_user)")
                    lines.append("):")
                    lines.append(f'    """{description}"""')
                    lines.append("    # Implementar lógica aquí")
                    lines.append("    pass")
                    lines.append("")
                
                elif method == "DELETE":
                    # DELETE eliminar
                    lines.append(f"@router.delete('/{{id}}', summary='{summary}')")
                    lines.append(f"async def delete_{entity_lower}(")
                    lines.append("    id: str,")
                    lines.append("    db: Session = Depends(get_db),")
                    lines.append("    current_user = Depends(get_current_user)")
                    lines.append("):")
                    lines.append(f'    """{description}"""')
                    lines.append("    # Implementar lógica aquí")
                    lines.append("    pass")
                    lines.append("")
        
        return "\n".join(lines)
    
    def save_to_files(self, output_dir: str = "api/"):
        """Guarda los endpoints en archivos separados"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Archivo JSON con endpoints
        json_file = output_path / "endpoints.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            f.write(self.generate_endpoints_json())
        
        print(f"✅ Endpoints JSON generados en: {json_file}")
        
        # Archivo Markdown con documentación
        md_file = output_path / "endpoints.md"
        with open(md_file, 'w', encoding='utf-8') as f:
            f.write(self.generate_endpoints_markdown())
        
        print(f"✅ Documentación Markdown generada en: {md_file}")
        
        # Archivo Python con código
        py_file = output_path / "endpoints.py"
        with open(py_file, 'w', encoding='utf-8') as f:
            f.write(self.generate_endpoints_python())
        
        print(f"✅ Código Python generado en: {py_file}")
    
    def print_summary(self):
        """Imprime resumen de la generación"""
        print("\n" + "="*60)
        print("RESUMEN DE GENERACIÓN DE ENDPOINTS API")
        print("="*60)
        
        if not self.data_model:
            return
        
        entities = self.data_model.get('entities', [])
        
        print(f"\n📊 Estadísticas:")
        print(f"  • Entidades procesadas: {len(entities)}")
        print(f"  • Endpoints generados: {len(entities) * 5 + 7}")  # 5 por entidad + 7 de auth/health
        
        print(f"\n🔧 Endpoints generados por entidad:")
        for entity in entities:
            entity_name = entity['name']
            entity_lower = entity_name.lower()
            entity_plural = f"{entity_lower}s"
            print(f"  • {entity_name}:")
            print(f"    - GET /{entity_plural} (listar)")
            print(f"    - GET /{entity_plural}/{{id}} (obtener por ID)")
            print(f"    - POST /{entity_plural} (crear)")
            print(f"    - PUT /{entity_plural}/{{id}} (actualizar)")
            print(f"    - DELETE /{entity_plural}/{{id}} (eliminar)")
        
        print(f"\n🔧 Endpoints adicionales:")
        print(f"  • Autenticación:")
        print(f"    - POST /auth/login")
        print(f"    - POST /auth/register")
        print(f"    - POST /auth/refresh")
        print(f"    - GET /auth/me")
        print(f"    - POST /auth/logout")
        print(f"  • Salud:")
        print(f"    - GET /health")
        print(f"    - GET /health/db")
        
        print(f"\n📁 Archivos generados:")
        print(f"  • endpoints.json (estructura JSON)")
        print(f"  • endpoints.md (documentación)")
        print(f"  • endpoints.py (código Python)")
        
        print("="*60)


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description='Generador de endpoints API desde modelo de datos')
    parser.add_argument('--input', '-i', default='01-TEMPLATES/data-model.json',
                       help='Archivo de modelo de datos de entrada')
    parser.add_argument('--output', '-o', default='api/',
                       help='Directorio de salida para los endpoints')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Mostrar información detallada')
    
    args = parser.parse_args()
    
    try:
        generator = APIGenerator(args.input)
        
        print("🚀 Generando endpoints API...")
        
        # Cargar modelo de datos
        generator.load_data_model()
        
        # Generar endpoints
        generator.generate_all_endpoints()
        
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