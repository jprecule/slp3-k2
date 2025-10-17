#!/usr/bin/env python3
"""
Utilidades de conversión de nombres para el Project Starter Kit
Convierte entre diferentes convenciones de nombres: snake_case, camelCase, PascalCase, kebab-case
"""

import re
from typing import Dict, List, Optional


class NamingConverter:
    """Convertidor entre diferentes convenciones de nombres"""
    
    @staticmethod
    def snake_to_camel(snake_str: str) -> str:
        """Convierte snake_case a camelCase"""
        if not snake_str:
            return snake_str
        
        components = snake_str.split('_')
        return components[0] + ''.join(word.capitalize() for word in components[1:])
    
    @staticmethod
    def snake_to_pascal(snake_str: str) -> str:
        """Convierte snake_case a PascalCase"""
        if not snake_str:
            return snake_str
        
        components = snake_str.split('_')
        return ''.join(word.capitalize() for word in components)
    
    @staticmethod
    def snake_to_kebab(snake_str: str) -> str:
        """Convierte snake_case a kebab-case"""
        if not snake_str:
            return snake_str
        
        return snake_str.replace('_', '-')
    
    @staticmethod
    def camel_to_snake(camel_str: str) -> str:
        """Convierte camelCase a snake_case"""
        if not camel_str:
            return camel_str
        
        # Insertar underscore antes de mayúsculas que no están al inicio
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', camel_str)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    @staticmethod
    def camel_to_pascal(camel_str: str) -> str:
        """Convierte camelCase a PascalCase"""
        if not camel_str:
            return camel_str
        
        return camel_str[0].upper() + camel_str[1:] if camel_str else camel_str
    
    @staticmethod
    def camel_to_kebab(camel_str: str) -> str:
        """Convierte camelCase a kebab-case"""
        snake = NamingConverter.camel_to_snake(camel_str)
        return NamingConverter.snake_to_kebab(snake)
    
    @staticmethod
    def pascal_to_snake(pascal_str: str) -> str:
        """Convierte PascalCase a snake_case"""
        if not pascal_str:
            return pascal_str
        
        # Insertar underscore antes de mayúsculas que no están al inicio
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', pascal_str)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    @staticmethod
    def pascal_to_camel(pascal_str: str) -> str:
        """Convierte PascalCase a camelCase"""
        if not pascal_str:
            return pascal_str
        
        return pascal_str[0].lower() + pascal_str[1:] if pascal_str else pascal_str
    
    @staticmethod
    def pascal_to_kebab(pascal_str: str) -> str:
        """Convierte PascalCase a kebab-case"""
        snake = NamingConverter.pascal_to_snake(pascal_str)
        return NamingConverter.snake_to_kebab(snake)
    
    @staticmethod
    def kebab_to_snake(kebab_str: str) -> str:
        """Convierte kebab-case a snake_case"""
        if not kebab_str:
            return kebab_str
        
        return kebab_str.replace('-', '_')
    
    @staticmethod
    def kebab_to_camel(kebab_str: str) -> str:
        """Convierte kebab-case a camelCase"""
        snake = NamingConverter.kebab_to_snake(kebab_str)
        return NamingConverter.snake_to_camel(snake)
    
    @staticmethod
    def kebab_to_pascal(kebab_str: str) -> str:
        """Convierte kebab-case a PascalCase"""
        snake = NamingConverter.kebab_to_snake(kebab_str)
        return NamingConverter.snake_to_pascal(snake)
    
    @staticmethod
    def detect_case(name: str) -> str:
        """Detecta el tipo de convención de nombres"""
        if not name:
            return "unknown"
        
        if '_' in name:
            return "snake_case"
        elif '-' in name:
            return "kebab-case"
        elif name[0].isupper():
            return "PascalCase"
        elif name[0].islower():
            return "camelCase"
        else:
            return "unknown"
    
    @staticmethod
    def convert_to_target(name: str, target_case: str) -> str:
        """Convierte un nombre a la convención objetivo"""
        if not name:
            return name
        
        current_case = NamingConverter.detect_case(name)
        
        if current_case == target_case:
            return name
        
        # Convertir a snake_case primero si es necesario
        if current_case == "snake_case":
            snake_name = name
        elif current_case == "camelCase":
            snake_name = NamingConverter.camel_to_snake(name)
        elif current_case == "PascalCase":
            snake_name = NamingConverter.pascal_to_snake(name)
        elif current_case == "kebab-case":
            snake_name = NamingConverter.kebab_to_snake(name)
        else:
            return name  # No se puede convertir
        
        # Convertir a la convención objetivo
        if target_case == "snake_case":
            return snake_name
        elif target_case == "camelCase":
            return NamingConverter.snake_to_camel(snake_name)
        elif target_case == "PascalCase":
            return NamingConverter.snake_to_pascal(snake_name)
        elif target_case == "kebab-case":
            return NamingConverter.snake_to_kebab(snake_name)
        else:
            return name


class EntityNaming:
    """Utilidades específicas para nombres de entidades"""
    
    @staticmethod
    def get_entity_names(entity_name: str) -> Dict[str, str]:
        """Genera todos los nombres necesarios para una entidad"""
        snake_name = NamingConverter.convert_to_target(entity_name, "snake_case")
        camel_name = NamingConverter.convert_to_target(entity_name, "camelCase")
        pascal_name = NamingConverter.convert_to_target(entity_name, "PascalCase")
        kebab_name = NamingConverter.convert_to_target(entity_name, "kebab-case")
        
        return {
            "snake_case": snake_name,
            "camelCase": camel_name,
            "PascalCase": pascal_name,
            "kebab-case": kebab_name,
            "plural_snake": f"{snake_name}s",
            "plural_camel": f"{camel_name}s",
            "plural_pascal": f"{pascal_name}s",
            "plural_kebab": f"{kebab_name}s",
            "table_name": snake_name,
            "class_name": pascal_name,
            "variable_name": camel_name,
            "file_name": snake_name,
            "route_name": kebab_name,
            "api_resource": f"{snake_name}s"
        }
    
    @staticmethod
    def get_field_names(field_name: str) -> Dict[str, str]:
        """Genera todos los nombres necesarios para un campo"""
        snake_name = NamingConverter.convert_to_target(field_name, "snake_case")
        camel_name = NamingConverter.convert_to_target(field_name, "camelCase")
        pascal_name = NamingConverter.convert_to_target(field_name, "PascalCase")
        
        return {
            "snake_case": snake_name,
            "camelCase": camel_name,
            "PascalCase": pascal_name,
            "database_column": snake_name,
            "json_property": camel_name,
            "typescript_property": camel_name,
            "python_attribute": snake_name
        }


class FileNaming:
    """Utilidades específicas para nombres de archivos"""
    
    @staticmethod
    def get_file_names(entity_name: str, file_type: str) -> Dict[str, str]:
        """Genera nombres de archivos para diferentes tipos"""
        snake_name = NamingConverter.convert_to_target(entity_name, "snake_case")
        pascal_name = NamingConverter.convert_to_target(entity_name, "PascalCase")
        
        file_names = {
            "entity_file": f"{snake_name}.py",
            "schema_file": f"{snake_name}.py",
            "service_file": f"{snake_name}_service.py",
            "api_file": f"{snake_name}_api.py",
            "test_file": f"test_{snake_name}.py",
            "migration_file": f"create_{snake_name}_table.py",
            "typescript_file": f"{snake_name}.ts",
            "component_file": f"{pascal_name}.tsx",
            "page_file": f"{pascal_name}Page.tsx",
            "store_file": f"{snake_name}Store.ts"
        }
        
        return file_names.get(file_type, f"{snake_name}_{file_type}.py")


def main():
    """Función principal para pruebas"""
    converter = NamingConverter()
    
    # Ejemplos de conversión
    test_names = [
        "user_profile",
        "userProfile", 
        "UserProfile",
        "user-profile"
    ]
    
    print("=== Conversiones de Nombres ===")
    for name in test_names:
        print(f"\nOriginal: {name} ({converter.detect_case(name)})")
        print(f"  snake_case: {converter.convert_to_target(name, 'snake_case')}")
        print(f"  camelCase: {converter.convert_to_target(name, 'camelCase')}")
        print(f"  PascalCase: {converter.convert_to_target(name, 'PascalCase')}")
        print(f"  kebab-case: {converter.convert_to_target(name, 'kebab-case')}")
    
    # Ejemplos de entidades
    print("\n=== Nombres de Entidades ===")
    entity_names = EntityNaming.get_entity_names("UserProfile")
    for key, value in entity_names.items():
        print(f"  {key}: {value}")
    
    # Ejemplos de campos
    print("\n=== Nombres de Campos ===")
    field_names = EntityNaming.get_field_names("firstName")
    for key, value in field_names.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
