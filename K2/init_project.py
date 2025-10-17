#!/usr/bin/env python3
"""
Script interactivo de inicialización del Project Starter Kit
Guía al usuario paso a paso para configurar un nuevo proyecto
"""

import json
import os
import sys
from pathlib import Path
from typing import Dict, Any, Optional
import shutil
import subprocess

class ProjectInitializer:
    """Inicializador interactivo de proyectos"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.templates_dir = self.project_root / "01-TEMPLATES"
        self.schemas_dir = self.project_root / "02-SCHEMAS"
        self.generators_dir = self.project_root / "04-GENERATORS"
        
    def print_banner(self):
        """Muestra el banner de bienvenida"""
        print("=" * 60)
        print("🚀 PROJECT STARTER KIT - Inicializador de Proyectos")
        print("=" * 60)
        print()
        print("Este asistente te guiará paso a paso para configurar")
        print("un nuevo proyecto usando el Project Starter Kit.")
        print()
    
    def get_user_input(self, prompt: str, default: str = "", required: bool = True) -> str:
        """Obtiene entrada del usuario con validación"""
        while True:
            if default:
                user_input = input(f"{prompt} [{default}]: ").strip()
                if not user_input:
                    user_input = default
            else:
                user_input = input(f"{prompt}: ").strip()
            
            if not required or user_input:
                return user_input
            else:
                print("❌ Este campo es requerido. Por favor, ingresa un valor.")
    
    def get_project_info(self) -> Dict[str, Any]:
        """Obtiene información básica del proyecto"""
        print("📋 Información del Proyecto")
        print("-" * 30)
        
        project_info = {
            "name": self.get_user_input("Nombre del proyecto"),
            "version": self.get_user_input("Versión", "1.0.0"),
            "description": self.get_user_input("Descripción del proyecto"),
            "author": self.get_user_input("Autor", ""),
            "email": self.get_user_input("Email del autor", ""),
            "repository": self.get_user_input("URL del repositorio", ""),
            "license": self.get_user_input("Licencia", "MIT")
        }
        
        return project_info
    
    def get_technology_stack(self) -> Dict[str, Any]:
        """Obtiene configuración del stack tecnológico"""
        print("\n🔧 Stack Tecnológico")
        print("-" * 30)
        
        print("Backend:")
        backend = {
            "framework": self.get_user_input("Framework backend", "FastAPI"),
            "language": self.get_user_input("Lenguaje", "Python"),
            "version": self.get_user_input("Versión del framework", "0.104.1"),
            "database": self.get_user_input("Base de datos", "PostgreSQL"),
            "version_database": self.get_user_input("Versión de la base de datos", "15"),
            "orm": self.get_user_input("ORM", "SQLAlchemy"),
            "version_orm": self.get_user_input("Versión del ORM", "2.0.23"),
            "migrations": self.get_user_input("Sistema de migraciones", "Alembic"),
            "version_migrations": self.get_user_input("Versión de migraciones", "1.12.1"),
            "authentication": self.get_user_input("Sistema de autenticación", "JWT"),
            "validation": self.get_user_input("Sistema de validación", "Pydantic"),
            "version_validation": self.get_user_input("Versión de validación", "2.5.0")
        }
        
        print("\nFrontend:")
        frontend = {
            "framework": self.get_user_input("Framework frontend", "React"),
            "language": self.get_user_input("Lenguaje", "TypeScript"),
            "version": self.get_user_input("Versión del framework", "18.2.0"),
            "build_tool": self.get_user_input("Herramienta de build", "Vite"),
            "version_build": self.get_user_input("Versión de build", "5.0.10"),
            "routing": self.get_user_input("Sistema de routing", "React Router"),
            "version_routing": self.get_user_input("Versión de routing", "6.21.1"),
            "state_management": self.get_user_input("Gestión de estado", "Zustand"),
            "version_state": self.get_user_input("Versión de estado", "4.4.7"),
            "http_client": self.get_user_input("Cliente HTTP", "Axios"),
            "version_http": self.get_user_input("Versión HTTP", "1.6.3"),
            "ui_library": self.get_user_input("Librería de UI", "Tailwind CSS"),
            "version_ui": self.get_user_input("Versión de UI", "3.4.0"),
            "icons": self.get_user_input("Sistema de iconos", "Lucide React"),
            "version_icons": self.get_user_input("Versión de iconos", "0.294.0"),
            "notifications": self.get_user_input("Sistema de notificaciones", "React Hot Toast"),
            "version_notifications": self.get_user_input("Versión de notificaciones", "2.4.1")
        }
        
        print("\nInfraestructura:")
        infrastructure = {
            "containerization": self.get_user_input("Containerización", "Docker"),
            "version_docker": self.get_user_input("Versión de Docker", "24.0.7"),
            "orchestration": self.get_user_input("Orquestación", "Docker Compose"),
            "version_compose": self.get_user_input("Versión de Compose", "2.21.0"),
            "reverse_proxy": self.get_user_input("Proxy reverso", "Nginx"),
            "version_nginx": self.get_user_input("Versión de Nginx", "1.25.2"),
            "environment": self.get_user_input("Entorno", "Development"),
            "monitoring": self.get_user_input("Monitoreo", "Basic"),
            "logging": self.get_user_input("Sistema de logs", "Python logging")
        }
        
        print("\nDesarrollo:")
        development = {
            "testing": self.get_user_input("Framework de testing", "pytest"),
            "version_testing": self.get_user_input("Versión de testing", "7.4.3"),
            "linting_backend": self.get_user_input("Linter backend", "flake8"),
            "version_linting_backend": self.get_user_input("Versión linter backend", "6.1.0"),
            "linting_frontend": self.get_user_input("Linter frontend", "eslint"),
            "version_linting_frontend": self.get_user_input("Versión linter frontend", "8.56.0"),
            "type_checking": self.get_user_input("Verificación de tipos", "mypy"),
            "version_type_checking": self.get_user_input("Versión verificación tipos", "1.7.1"),
            "formatting": self.get_user_input("Formateador", "black"),
            "version_formatting": self.get_user_input("Versión formateador", "23.11.0"),
            "pre_commit": self.get_user_input("Pre-commit hooks", "pre-commit"),
            "version_pre_commit": self.get_user_input("Versión pre-commit", "3.5.0")
        }
        
        return {
            "backend": backend,
            "frontend": frontend,
            "infrastructure": infrastructure,
            "development": development
        }
    
    def get_project_structure(self) -> Dict[str, Any]:
        """Obtiene configuración de estructura del proyecto"""
        print("\n📁 Estructura del Proyecto")
        print("-" * 30)
        
        print("Backend:")
        backend = {
            "path": self.get_user_input("Ruta del backend", "backend/"),
            "main_file": self.get_user_input("Archivo principal", "main.py"),
            "config_file": self.get_user_input("Archivo de configuración", "config.py"),
            "database_file": self.get_user_input("Archivo de base de datos", "database.py"),
            "entities_path": self.get_user_input("Ruta de entidades", "entities/"),
            "schemas_path": self.get_user_input("Ruta de schemas", "schemas/"),
            "services_path": self.get_user_input("Ruta de servicios", "services/"),
            "api_path": self.get_user_input("Ruta de API", "api/"),
            "middleware_path": self.get_user_input("Ruta de middleware", "middleware/"),
            "tests_path": self.get_user_input("Ruta de tests", "tests/")
        }
        
        print("\nFrontend:")
        frontend = {
            "path": self.get_user_input("Ruta del frontend", "frontend/"),
            "main_file": self.get_user_input("Archivo principal", "main.tsx"),
            "app_file": self.get_user_input("Archivo de aplicación", "App.tsx"),
            "components_path": self.get_user_input("Ruta de componentes", "components/"),
            "pages_path": self.get_user_input("Ruta de páginas", "pages/"),
            "services_path": self.get_user_input("Ruta de servicios", "services/"),
            "state_path": self.get_user_input("Ruta de estado", "state/"),
            "hooks_path": self.get_user_input("Ruta de hooks", "hooks/"),
            "types_path": self.get_user_input("Ruta de tipos", "types/"),
            "utils_path": self.get_user_input("Ruta de utilidades", "utils/"),
            "tests_path": self.get_user_input("Ruta de tests", "tests/")
        }
        
        print("\nInfraestructura:")
        infrastructure = {
            "docker_compose": self.get_user_input("Archivo Docker Compose", "docker-compose.yml"),
            "nginx_config": self.get_user_input("Configuración Nginx", "nginx.conf"),
            "dockerfile_backend": self.get_user_input("Dockerfile backend", "Dockerfile.backend"),
            "dockerfile_frontend": self.get_user_input("Dockerfile frontend", "Dockerfile.frontend"),
            "env_file": self.get_user_input("Archivo de variables", ".env"),
            "env_example": self.get_user_input("Archivo de ejemplo", ".env.example")
        }
        
        print("\nDocumentación:")
        documentation = {
            "readme": self.get_user_input("Archivo README", "README.md"),
            "api_docs": self.get_user_input("Documentación API", "docs/api/"),
            "user_docs": self.get_user_input("Documentación usuario", "docs/user/"),
            "dev_docs": self.get_user_input("Documentación desarrollo", "docs/dev/"),
            "deployment_docs": self.get_user_input("Documentación despliegue", "docs/deployment/")
        }
        
        return {
            "backend": backend,
            "frontend": frontend,
            "infrastructure": infrastructure,
            "documentation": documentation
        }
    
    def get_entities(self) -> list:
        """Obtiene entidades del modelo de datos"""
        print("\n📊 Entidades del Modelo de Datos")
        print("-" * 30)
        
        entities = []
        
        while True:
            print(f"\nEntidad #{len(entities) + 1}:")
            entity_name = self.get_user_input("Nombre de la entidad")
            
            if not entity_name:
                break
            
            entity_description = self.get_user_input("Descripción de la entidad", "")
            
            # Campos de la entidad
            fields = []
            print("\nCampos de la entidad (deja vacío para terminar):")
            
            while True:
                field_name = self.get_user_input("Nombre del campo")
                if not field_name:
                    break
                
                field_type = self.get_user_input("Tipo del campo", "string")
                field_required = self.get_user_input("¿Es requerido? (y/n)", "y").lower() == 'y'
                field_description = self.get_user_input("Descripción del campo", "")
                
                fields.append({
                    "name": field_name,
                    "type": field_type,
                    "required": field_required,
                    "description": field_description
                })
            
            entities.append({
                "name": entity_name,
                "description": entity_description,
                "fields": fields
            })
        
        return entities
    
    def create_project_config(self, project_info: Dict[str, Any], 
                            technology_stack: Dict[str, Any], 
                            project_structure: Dict[str, Any]) -> Dict[str, Any]:
        """Crea configuración completa del proyecto"""
        return {
            "project": project_info,
            "technology_stack": technology_stack,
            "project_structure": project_structure,
            "database_config": {
                "host": "localhost",
                "port": 5432,
                "database": project_info["name"].lower().replace(" ", "_"),
                "username": "postgres",
                "password": "postgres",
                "pool_size": 10,
                "max_overflow": 20,
                "echo": False,
                "ssl": False
            },
            "api_config": {
                "base_url": "/api/v1",
                "host": "0.0.0.0",
                "port": 8000,
                "cors_origins": ["http://localhost:3000", "http://localhost:3001"],
                "cors_methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
                "cors_headers": ["*"],
                "jwt_secret": "your-secret-key-change-in-production",
                "jwt_algorithm": "HS256",
                "jwt_expire_minutes": 30,
                "refresh_token_expire_days": 7
            },
            "frontend_config": {
                "base_url": "/",
                "api_url": "http://localhost:8000/api/v1",
                "port": 3001,
                "host": "localhost",
                "build_path": "dist/",
                "public_path": "public/",
                "assets_path": "assets/",
                "theme": {
                    "primary_color": "#3b82f6",
                    "secondary_color": "#64748b",
                    "success_color": "#10b981",
                    "warning_color": "#f59e0b",
                    "error_color": "#ef4444",
                    "info_color": "#06b6d4"
                }
            },
            "development_config": {
                "hot_reload": True,
                "debug_mode": True,
                "log_level": "DEBUG",
                "auto_reload": True,
                "watch_files": True,
                "reload_dirs": ["app/"],
                "exclude_dirs": ["tests/", "migrations/"]
            },
            "production_config": {
                "hot_reload": False,
                "debug_mode": False,
                "log_level": "INFO",
                "auto_reload": False,
                "watch_files": False,
                "gzip_compression": True,
                "static_files": True,
                "caching": True,
                "rate_limiting": True
            },
            "testing_config": {
                "backend": {
                    "test_database": f"{project_info['name'].lower().replace(' ', '_')}_test",
                    "test_host": "localhost",
                    "test_port": 5432,
                    "test_username": "postgres",
                    "test_password": "postgres",
                    "coverage_threshold": 80,
                    "test_timeout": 30
                },
                "frontend": {
                    "test_environment": "jsdom",
                    "coverage_threshold": 80,
                    "test_timeout": 10000,
                    "mock_api": True,
                    "mock_auth": True
                }
            },
            "deployment_config": {
                "environment": "production",
                "domain": "your-domain.com",
                "ssl": True,
                "ssl_cert": "/path/to/cert.pem",
                "ssl_key": "/path/to/key.pem",
                "backup_enabled": True,
                "backup_schedule": "0 2 * * *",
                "monitoring_enabled": True,
                "health_check_interval": 60,
                "log_retention_days": 30
            },
            "security_config": {
                "password_min_length": 8,
                "password_require_uppercase": True,
                "password_require_lowercase": True,
                "password_require_numbers": True,
                "password_require_symbols": False,
                "session_timeout_minutes": 30,
                "max_login_attempts": 5,
                "lockout_duration_minutes": 15,
                "rate_limit_requests_per_minute": 100,
                "rate_limit_burst": 200
            },
            "features": {
                "authentication": True,
                "authorization": True,
                "user_management": True,
                "role_management": False,
                "company_management": False,
                "audit_logging": False,
                "email_notifications": False,
                "file_upload": False,
                "export_data": False,
                "import_data": False,
                "api_documentation": True,
                "health_checks": True,
                "metrics": False,
                "caching": False
            },
            "integrations": {
                "email_service": {
                    "enabled": False,
                    "provider": "smtp",
                    "host": "localhost",
                    "port": 587,
                    "username": "",
                    "password": ""
                },
                "storage_service": {
                    "enabled": False,
                    "provider": "local",
                    "path": "uploads/"
                },
                "monitoring_service": {
                    "enabled": False,
                    "provider": "basic",
                    "endpoint": ""
                }
            },
            "customization": {
                "branding": {
                    "logo_url": "",
                    "favicon_url": "",
                    "company_name": project_info["name"],
                    "company_url": "",
                    "support_email": project_info.get("email", "")
                },
                "localization": {
                    "default_language": "es",
                    "supported_languages": ["es", "en"],
                    "date_format": "DD/MM/YYYY",
                    "time_format": "HH:mm",
                    "currency": "EUR",
                    "timezone": "Europe/Madrid"
                },
                "ui_customization": {
                    "sidebar_collapsed": False,
                    "theme_mode": "light",
                    "primary_navigation": "sidebar",
                    "show_breadcrumbs": True,
                    "show_search": True,
                    "show_notifications": True
                }
            },
            "maintenance": {
                "backup": {
                    "enabled": True,
                    "schedule": "0 2 * * *",
                    "retention_days": 30,
                    "location": "backups/"
                },
                "updates": {
                    "auto_update": False,
                    "update_schedule": "0 3 * * 0",
                    "maintenance_window": "02:00-04:00"
                },
                "monitoring": {
                    "enabled": True,
                    "check_interval": 60,
                    "alert_email": project_info.get("email", ""),
                    "alert_threshold": 90
                }
            }
        }
    
    def create_data_model(self, project_info: Dict[str, Any], entities: list) -> Dict[str, Any]:
        """Crea modelo de datos"""
        return {
            "project": project_info,
            "entities": entities
        }
    
    def save_configuration(self, project_config: Dict[str, Any], 
                          data_model: Dict[str, Any], 
                          output_dir: str):
        """Guarda la configuración en archivos"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Guardar configuración del proyecto
        config_file = output_path / "project-config.json"
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(project_config, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Configuración del proyecto guardada en: {config_file}")
        
        # Guardar modelo de datos
        model_file = output_path / "data-model.json"
        with open(model_file, 'w', encoding='utf-8') as f:
            json.dump(data_model, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Modelo de datos guardado en: {model_file}")
        
        # Copiar templates mínimos
        templates_dir = output_path / "templates"
        templates_dir.mkdir(exist_ok=True)
        
        minimal_templates = [
            "data-model-minimal.json",
            "project-config-minimal.json",
            "ui-specification-minimal.json",
            "api-endpoints-minimal.json"
        ]
        
        for template in minimal_templates:
            source = self.templates_dir / template
            if source.exists():
                destination = templates_dir / template
                shutil.copy2(source, destination)
                print(f"✅ Template {template} copiado")
    
    def generate_code(self, output_dir: str):
        """Genera código usando los generadores"""
        print("\n🔧 Generando código...")
        
        try:
            # Cambiar al directorio de generadores
            os.chdir(self.generators_dir)
            
            # Generar tipos TypeScript
            print("Generando tipos TypeScript...")
            result = subprocess.run([
                sys.executable, "generate-types-from-model.py",
                "--input", f"{output_dir}/data-model.json",
                "--output", f"{output_dir}/types/"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Tipos TypeScript generados")
            else:
                print(f"❌ Error generando tipos: {result.stderr}")
            
            # Generar schemas Pydantic
            print("Generando schemas Pydantic...")
            result = subprocess.run([
                sys.executable, "generate-schemas-from-model.py",
                "--input", f"{output_dir}/data-model.json",
                "--output", f"{output_dir}/schemas/"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Schemas Pydantic generados")
            else:
                print(f"❌ Error generando schemas: {result.stderr}")
            
            # Generar endpoints API
            print("Generando endpoints API...")
            result = subprocess.run([
                sys.executable, "generate-api-from-model.py",
                "--input", f"{output_dir}/data-model.json",
                "--output", f"{output_dir}/api/"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Endpoints API generados")
            else:
                print(f"❌ Error generando endpoints: {result.stderr}")
            
            # Generar tests
            print("Generando tests...")
            result = subprocess.run([
                sys.executable, "generate-tests.py",
                "--input", f"{output_dir}/data-model.json",
                "--output", f"{output_dir}/tests/"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Tests generados")
            else:
                print(f"❌ Error generando tests: {result.stderr}")
            
        except Exception as e:
            print(f"❌ Error ejecutando generadores: {e}")
        finally:
            # Volver al directorio original
            os.chdir(self.project_root)
    
    def validate_configuration(self, output_dir: str) -> bool:
        """Valida la configuración generada"""
        print("\n🔍 Validando configuración...")
        
        try:
            # Cambiar al directorio de schemas
            os.chdir(self.schemas_dir)
            
            # Ejecutar validador
            result = subprocess.run([
                sys.executable, "validator.py",
                "--project-root", output_dir,
                "--verbose"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Configuración válida")
                return True
            else:
                print(f"❌ Errores de validación: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Error ejecutando validador: {e}")
            return False
        finally:
            # Volver al directorio original
            os.chdir(self.project_root)
    
    def run(self):
        """Ejecuta el proceso completo de inicialización"""
        try:
            self.print_banner()
            
            # Obtener información del proyecto
            project_info = self.get_project_info()
            technology_stack = self.get_technology_stack()
            project_structure = self.get_project_structure()
            entities = self.get_entities()
            
            # Crear configuración
            project_config = self.create_project_config(
                project_info, technology_stack, project_structure
            )
            data_model = self.create_data_model(project_info, entities)
            
            # Directorio de salida
            project_name = project_info["name"].lower().replace(" ", "_")
            output_dir = f"projects/{project_name}"
            
            print(f"\n📁 Creando proyecto en: {output_dir}")
            
            # Guardar configuración
            self.save_configuration(project_config, data_model, output_dir)
            
            # Generar código
            self.generate_code(output_dir)
            
            # Validar configuración
            if self.validate_configuration(output_dir):
                print("\n🎉 ¡Proyecto inicializado exitosamente!")
                print(f"📁 Directorio del proyecto: {output_dir}")
                print("\nPróximos pasos:")
                print("1. Revisar la configuración generada")
                print("2. Ejecutar 'docker-compose up' para levantar el entorno")
                print("3. Seguir las fases del proyecto en 05-PROJECT-PHASES/")
            else:
                print("\n⚠️  Proyecto creado pero con errores de validación")
                print("Revisa los archivos generados y corrige los errores")
            
        except KeyboardInterrupt:
            print("\n\n❌ Inicialización cancelada por el usuario")
        except Exception as e:
            print(f"\n❌ Error durante la inicialización: {e}")


def main():
    """Función principal"""
    initializer = ProjectInitializer()
    initializer.run()


if __name__ == "__main__":
    main()
