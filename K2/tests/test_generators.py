#!/usr/bin/env python3
"""
Tests automatizados para el Project Starter Kit
Tests para generadores, validadores y utilidades
"""

import unittest
import json
import tempfile
import shutil
from pathlib import Path
from unittest.mock import patch, mock_open
import sys
import os

# Agregar el directorio de generadores al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '04-GENERATORS'))

from naming_utils import NamingConverter, EntityNaming, FileNaming
from validator import ProjectValidator


class TestNamingConverter(unittest.TestCase):
    """Tests para NamingConverter"""
    
    def setUp(self):
        self.converter = NamingConverter()
    
    def test_snake_to_camel(self):
        """Test conversión snake_case a camelCase"""
        self.assertEqual(self.converter.snake_to_camel("user_profile"), "userProfile")
        self.assertEqual(self.converter.snake_to_camel("first_name"), "firstName")
        self.assertEqual(self.converter.snake_to_camel("created_at"), "createdAt")
        self.assertEqual(self.converter.snake_to_camel(""), "")
    
    def test_snake_to_pascal(self):
        """Test conversión snake_case a PascalCase"""
        self.assertEqual(self.converter.snake_to_pascal("user_profile"), "UserProfile")
        self.assertEqual(self.converter.snake_to_pascal("first_name"), "FirstName")
        self.assertEqual(self.converter.snake_to_pascal("created_at"), "CreatedAt")
    
    def test_snake_to_kebab(self):
        """Test conversión snake_case a kebab-case"""
        self.assertEqual(self.converter.snake_to_kebab("user_profile"), "user-profile")
        self.assertEqual(self.converter.snake_to_kebab("first_name"), "first-name")
        self.assertEqual(self.converter.snake_to_kebab("created_at"), "created-at")
    
    def test_camel_to_snake(self):
        """Test conversión camelCase a snake_case"""
        self.assertEqual(self.converter.camel_to_snake("userProfile"), "user_profile")
        self.assertEqual(self.converter.camel_to_snake("firstName"), "first_name")
        self.assertEqual(self.converter.camel_to_snake("createdAt"), "created_at")
    
    def test_camel_to_pascal(self):
        """Test conversión camelCase a PascalCase"""
        self.assertEqual(self.converter.camel_to_pascal("userProfile"), "UserProfile")
        self.assertEqual(self.converter.camel_to_pascal("firstName"), "FirstName")
        self.assertEqual(self.converter.camel_to_pascal("createdAt"), "CreatedAt")
    
    def test_pascal_to_snake(self):
        """Test conversión PascalCase a snake_case"""
        self.assertEqual(self.converter.pascal_to_snake("UserProfile"), "user_profile")
        self.assertEqual(self.converter.pascal_to_snake("FirstName"), "first_name")
        self.assertEqual(self.converter.pascal_to_snake("CreatedAt"), "created_at")
    
    def test_pascal_to_camel(self):
        """Test conversión PascalCase a camelCase"""
        self.assertEqual(self.converter.pascal_to_camel("UserProfile"), "userProfile")
        self.assertEqual(self.converter.pascal_to_camel("FirstName"), "firstName")
        self.assertEqual(self.converter.pascal_to_camel("CreatedAt"), "createdAt")
    
    def test_kebab_to_snake(self):
        """Test conversión kebab-case a snake_case"""
        self.assertEqual(self.converter.kebab_to_snake("user-profile"), "user_profile")
        self.assertEqual(self.converter.kebab_to_snake("first-name"), "first_name")
        self.assertEqual(self.converter.kebab_to_snake("created-at"), "created_at")
    
    def test_kebab_to_camel(self):
        """Test conversión kebab-case a camelCase"""
        self.assertEqual(self.converter.kebab_to_camel("user-profile"), "userProfile")
        self.assertEqual(self.converter.kebab_to_camel("first-name"), "firstName")
        self.assertEqual(self.converter.kebab_to_camel("created-at"), "createdAt")
    
    def test_kebab_to_pascal(self):
        """Test conversión kebab-case a PascalCase"""
        self.assertEqual(self.converter.kebab_to_pascal("user-profile"), "UserProfile")
        self.assertEqual(self.converter.kebab_to_pascal("first-name"), "FirstName")
        self.assertEqual(self.converter.kebab_to_pascal("created-at"), "CreatedAt")
    
    def test_detect_case(self):
        """Test detección de convención de nombres"""
        self.assertEqual(self.converter.detect_case("user_profile"), "snake_case")
        self.assertEqual(self.converter.detect_case("userProfile"), "camelCase")
        self.assertEqual(self.converter.detect_case("UserProfile"), "PascalCase")
        self.assertEqual(self.converter.detect_case("user-profile"), "kebab-case")
        self.assertEqual(self.converter.detect_case(""), "unknown")
    
    def test_convert_to_target(self):
        """Test conversión a convención objetivo"""
        # snake_case a otros
        self.assertEqual(self.converter.convert_to_target("user_profile", "camelCase"), "userProfile")
        self.assertEqual(self.converter.convert_to_target("user_profile", "PascalCase"), "UserProfile")
        self.assertEqual(self.converter.convert_to_target("user_profile", "kebab-case"), "user-profile")
        
        # camelCase a otros
        self.assertEqual(self.converter.convert_to_target("userProfile", "snake_case"), "user_profile")
        self.assertEqual(self.converter.convert_to_target("userProfile", "PascalCase"), "UserProfile")
        self.assertEqual(self.converter.convert_to_target("userProfile", "kebab-case"), "user-profile")
        
        # PascalCase a otros
        self.assertEqual(self.converter.convert_to_target("UserProfile", "snake_case"), "user_profile")
        self.assertEqual(self.converter.convert_to_target("UserProfile", "camelCase"), "userProfile")
        self.assertEqual(self.converter.convert_to_target("UserProfile", "kebab-case"), "user-profile")
        
        # kebab-case a otros
        self.assertEqual(self.converter.convert_to_target("user-profile", "snake_case"), "user_profile")
        self.assertEqual(self.converter.convert_to_target("user-profile", "camelCase"), "userProfile")
        self.assertEqual(self.converter.convert_to_target("user-profile", "PascalCase"), "UserProfile")


class TestEntityNaming(unittest.TestCase):
    """Tests para EntityNaming"""
    
    def test_get_entity_names(self):
        """Test generación de nombres de entidad"""
        names = EntityNaming.get_entity_names("UserProfile")
        
        self.assertEqual(names["snake_case"], "user_profile")
        self.assertEqual(names["camelCase"], "userProfile")
        self.assertEqual(names["PascalCase"], "UserProfile")
        self.assertEqual(names["kebab-case"], "user-profile")
        self.assertEqual(names["plural_snake"], "user_profiles")
        self.assertEqual(names["plural_camel"], "userProfiles")
        self.assertEqual(names["plural_pascal"], "UserProfiles")
        self.assertEqual(names["plural_kebab"], "user-profiles")
        self.assertEqual(names["table_name"], "user_profile")
        self.assertEqual(names["class_name"], "UserProfile")
        self.assertEqual(names["variable_name"], "userProfile")
        self.assertEqual(names["file_name"], "user_profile")
        self.assertEqual(names["route_name"], "user-profile")
        self.assertEqual(names["api_resource"], "user_profiles")
    
    def test_get_field_names(self):
        """Test generación de nombres de campo"""
        names = EntityNaming.get_field_names("firstName")
        
        self.assertEqual(names["snake_case"], "first_name")
        self.assertEqual(names["camelCase"], "firstName")
        self.assertEqual(names["PascalCase"], "FirstName")
        self.assertEqual(names["database_column"], "first_name")
        self.assertEqual(names["json_property"], "firstName")
        self.assertEqual(names["typescript_property"], "firstName")
        self.assertEqual(names["python_attribute"], "first_name")


class TestFileNaming(unittest.TestCase):
    """Tests para FileNaming"""
    
    def test_get_file_names(self):
        """Test generación de nombres de archivos"""
        # Test archivo de entidad
        names = FileNaming.get_file_names("UserProfile", "entity_file")
        self.assertEqual(names, "user_profile.py")
        
        # Test archivo de schema
        names = FileNaming.get_file_names("UserProfile", "schema_file")
        self.assertEqual(names, "user_profile.py")
        
        # Test archivo de servicio
        names = FileNaming.get_file_names("UserProfile", "service_file")
        self.assertEqual(names, "user_profile_service.py")
        
        # Test archivo de API
        names = FileNaming.get_file_names("UserProfile", "api_file")
        self.assertEqual(names, "user_profile_api.py")
        
        # Test archivo de test
        names = FileNaming.get_file_names("UserProfile", "test_file")
        self.assertEqual(names, "test_user_profile.py")
        
        # Test archivo TypeScript
        names = FileNaming.get_file_names("UserProfile", "typescript_file")
        self.assertEqual(names, "user_profile.ts")
        
        # Test archivo de componente
        names = FileNaming.get_file_names("UserProfile", "component_file")
        self.assertEqual(names, "UserProfile.tsx")
        
        # Test archivo de página
        names = FileNaming.get_file_names("UserProfile", "page_file")
        self.assertEqual(names, "UserProfilePage.tsx")


class TestProjectValidator(unittest.TestCase):
    """Tests para ProjectValidator"""
    
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.validator = ProjectValidator(project_root=self.temp_dir, verbose=False)
        
        # Crear estructura de directorios
        Path(self.temp_dir, "01-TEMPLATES").mkdir(parents=True)
        Path(self.temp_dir, "02-SCHEMAS").mkdir(parents=True)
    
    def tearDown(self):
        shutil.rmtree(self.temp_dir)
    
    def create_test_data_model(self):
        """Crea un modelo de datos de prueba"""
        return {
            "project": {
                "name": "Test Project",
                "version": "1.0.0",
                "description": "Test project"
            },
            "entities": [
                {
                    "name": "User",
                    "description": "User entity",
                    "fields": [
                        {
                            "name": "username",
                            "type": "string",
                            "required": True,
                            "description": "Username"
                        },
                        {
                            "name": "email",
                            "type": "string",
                            "required": True,
                            "description": "Email address"
                        }
                    ]
                }
            ]
        }
    
    def create_test_project_config(self):
        """Crea una configuración de proyecto de prueba"""
        return {
            "project": {
                "name": "Test Project",
                "version": "1.0.0",
                "description": "Test project"
            },
            "technology_stack": {
                "backend": {
                    "framework": "FastAPI",
                    "language": "Python"
                },
                "frontend": {
                    "framework": "React",
                    "language": "TypeScript"
                },
                "infrastructure": {
                    "containerization": "Docker",
                    "orchestration": "Docker Compose",
                    "reverse_proxy": "Nginx"
                },
                "development": {
                    "testing": "pytest",
                    "linting_backend": "flake8",
                    "linting_frontend": "eslint",
                    "type_checking": "mypy",
                    "formatting": "black",
                    "pre_commit": "pre-commit"
                }
            },
            "project_structure": {
                "backend": {
                    "path": "backend/",
                    "main_file": "main.py",
                    "config_file": "config.py",
                    "database_file": "database.py",
                    "entities_path": "entities/",
                    "schemas_path": "schemas/",
                    "services_path": "services/",
                    "api_path": "api/",
                    "middleware_path": "middleware/",
                    "tests_path": "tests/"
                },
                "frontend": {
                    "path": "frontend/",
                    "main_file": "main.tsx",
                    "app_file": "App.tsx",
                    "components_path": "components/",
                    "pages_path": "pages/",
                    "services_path": "services/",
                    "state_path": "state/",
                    "hooks_path": "hooks/",
                    "types_path": "types/",
                    "utils_path": "utils/",
                    "tests_path": "tests/"
                },
                "infrastructure": {
                    "docker_compose": "docker-compose.yml",
                    "nginx_config": "nginx.conf",
                    "dockerfile_backend": "Dockerfile.backend",
                    "dockerfile_frontend": "Dockerfile.frontend",
                    "env_file": ".env",
                    "env_example": ".env.example"
                },
                "documentation": {
                    "readme": "README.md",
                    "api_docs": "docs/api/",
                    "user_docs": "docs/user/",
                    "dev_docs": "docs/dev/",
                    "deployment_docs": "docs/deployment/"
                }
            }
        }
    
    def test_load_json_file_valid(self):
        """Test carga de archivo JSON válido"""
        test_data = self.create_test_data_model()
        test_file = Path(self.temp_dir, "01-TEMPLATES", "data-model.json")
        
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_data, f)
        
        loaded_data = self.validator.load_json_file(test_file)
        self.assertEqual(loaded_data, test_data)
    
    def test_load_json_file_invalid(self):
        """Test carga de archivo JSON inválido"""
        test_file = Path(self.temp_dir, "01-TEMPLATES", "invalid.json")
        
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write("invalid json content")
        
        with self.assertRaises(Exception):
            self.validator.load_json_file(test_file)
    
    def test_load_json_file_not_found(self):
        """Test carga de archivo que no existe"""
        test_file = Path(self.temp_dir, "01-TEMPLATES", "not-found.json")
        
        with self.assertRaises(FileNotFoundError):
            self.validator.load_json_file(test_file)
    
    def test_validate_data_model_valid(self):
        """Test validación de modelo de datos válido"""
        test_data = self.create_test_data_model()
        test_file = Path(self.temp_dir, "01-TEMPLATES", "data-model.json")
        
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_data, f)
        
        # Crear schema básico
        schema_file = Path(self.temp_dir, "02-SCHEMAS", "data-model.schema.json")
        schema = {
            "type": "object",
            "required": ["project", "entities"],
            "properties": {
                "project": {"type": "object"},
                "entities": {"type": "array"}
            }
        }
        
        with open(schema_file, 'w', encoding='utf-8') as f:
            json.dump(schema, f)
        
        result = self.validator.validate_data_model()
        self.assertTrue(result)
        self.assertEqual(len(self.validator.errors), 0)
    
    def test_validate_data_model_invalid(self):
        """Test validación de modelo de datos inválido"""
        test_data = {"invalid": "data"}
        test_file = Path(self.temp_dir, "01-TEMPLATES", "data-model.json")
        
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_data, f)
        
        # Crear schema básico
        schema_file = Path(self.temp_dir, "02-SCHEMAS", "data-model.schema.json")
        schema = {
            "type": "object",
            "required": ["project", "entities"],
            "properties": {
                "project": {"type": "object"},
                "entities": {"type": "array"}
            }
        }
        
        with open(schema_file, 'w', encoding='utf-8') as f:
            json.dump(schema, f)
        
        result = self.validator.validate_data_model()
        self.assertFalse(result)
        self.assertGreater(len(self.validator.errors), 0)
    
    def test_validate_project_config_valid(self):
        """Test validación de configuración de proyecto válida"""
        test_data = self.create_test_project_config()
        test_file = Path(self.temp_dir, "01-TEMPLATES", "project-config.json")
        
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_data, f)
        
        # Crear schema básico
        schema_file = Path(self.temp_dir, "02-SCHEMAS", "project-config.schema.json")
        schema = {
            "type": "object",
            "required": ["project", "technology_stack", "project_structure"],
            "properties": {
                "project": {"type": "object"},
                "technology_stack": {"type": "object"},
                "project_structure": {"type": "object"}
            }
        }
        
        with open(schema_file, 'w', encoding='utf-8') as f:
            json.dump(schema, f)
        
        result = self.validator.validate_project_config()
        self.assertTrue(result)
        self.assertEqual(len(self.validator.errors), 0)
    
    def test_validate_project_config_invalid(self):
        """Test validación de configuración de proyecto inválida"""
        test_data = {"invalid": "config"}
        test_file = Path(self.temp_dir, "01-TEMPLATES", "project-config.json")
        
        with open(test_file, 'w', encoding='utf-8') as f:
            json.dump(test_data, f)
        
        # Crear schema básico
        schema_file = Path(self.temp_dir, "02-SCHEMAS", "project-config.schema.json")
        schema = {
            "type": "object",
            "required": ["project", "technology_stack", "project_structure"],
            "properties": {
                "project": {"type": "object"},
                "technology_stack": {"type": "object"},
                "project_structure": {"type": "object"}
            }
        }
        
        with open(schema_file, 'w', encoding='utf-8') as f:
            json.dump(schema, f)
        
        result = self.validator.validate_project_config()
        self.assertFalse(result)
        self.assertGreater(len(self.validator.errors), 0)
    
    def test_validate_all_valid(self):
        """Test validación completa con datos válidos"""
        # Crear archivos de prueba válidos
        test_data_model = self.create_test_data_model()
        test_project_config = self.create_test_project_config()
        
        data_model_file = Path(self.temp_dir, "01-TEMPLATES", "data-model.json")
        project_config_file = Path(self.temp_dir, "01-TEMPLATES", "project-config.json")
        
        with open(data_model_file, 'w', encoding='utf-8') as f:
            json.dump(test_data_model, f)
        
        with open(project_config_file, 'w', encoding='utf-8') as f:
            json.dump(test_project_config, f)
        
        # Crear schemas básicos
        data_model_schema = {
            "type": "object",
            "required": ["project", "entities"],
            "properties": {
                "project": {"type": "object"},
                "entities": {"type": "array"}
            }
        }
        
        project_config_schema = {
            "type": "object",
            "required": ["project", "technology_stack", "project_structure"],
            "properties": {
                "project": {"type": "object"},
                "technology_stack": {"type": "object"},
                "project_structure": {"type": "object"}
            }
        }
        
        schema_dir = Path(self.temp_dir, "02-SCHEMAS")
        with open(schema_dir / "data-model.schema.json", 'w', encoding='utf-8') as f:
            json.dump(data_model_schema, f)
        
        with open(schema_dir / "project-config.schema.json", 'w', encoding='utf-8') as f:
            json.dump(project_config_schema, f)
        
        result = self.validator.validate_all()
        self.assertTrue(result)
        self.assertEqual(len(self.validator.errors), 0)


class TestIntegration(unittest.TestCase):
    """Tests de integración"""
    
    def test_naming_conversion_roundtrip(self):
        """Test conversión de ida y vuelta entre convenciones"""
        test_cases = [
            "user_profile",
            "firstName", 
            "UserProfile",
            "user-profile"
        ]
        
        for test_case in test_cases:
            # Convertir a snake_case y luego de vuelta
            snake = NamingConverter.convert_to_target(test_case, "snake_case")
            back_to_original = NamingConverter.convert_to_target(snake, NamingConverter.detect_case(test_case))
            
            # El resultado debe ser consistente
            self.assertEqual(back_to_original, test_case)
    
    def test_entity_naming_consistency(self):
        """Test consistencia en nombres de entidad"""
        entity_name = "UserProfile"
        names = EntityNaming.get_entity_names(entity_name)
        
        # Verificar que las conversiones son consistentes
        self.assertEqual(names["PascalCase"], "UserProfile")
        self.assertEqual(names["snake_case"], "user_profile")
        self.assertEqual(names["camelCase"], "userProfile")
        self.assertEqual(names["kebab-case"], "user-profile")
        
        # Verificar que los nombres plurales son consistentes
        self.assertEqual(names["plural_pascal"], "UserProfiles")
        self.assertEqual(names["plural_snake"], "user_profiles")
        self.assertEqual(names["plural_camel"], "userProfiles")
        self.assertEqual(names["plural_kebab"], "user-profiles")


def run_tests():
    """Ejecuta todos los tests"""
    # Crear suite de tests
    test_suite = unittest.TestSuite()
    
    # Agregar tests
    test_classes = [
        TestNamingConverter,
        TestEntityNaming,
        TestFileNaming,
        TestProjectValidator,
        TestIntegration
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Ejecutar tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
