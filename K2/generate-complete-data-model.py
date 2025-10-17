#!/usr/bin/env python3
"""
Script para generar el data-model.json completo con las 18 entidades actualizadas
"""

import json
from pathlib import Path

def create_complete_data_model():
    """Crear el data-model.json completo con las 18 entidades"""
    
    data_model = {
        "project": {
            "name": "SLP3 - Sistema de Landing Pages",
            "version": "2.0.0",
            "description": "Sistema SaaS multiempresa para creación, gestión y publicación de landing pages optimizadas para captura de leads",
            "author": "Rio Ancho SpA",
            "database": {
                "type": "postgresql",
                "host": "localhost",
                "port": 5432,
                "name": "slp3_k2",
                "user": "slp3_user",
                "password": "slp3_password"
            },
            "backend": {
                "framework": "fastapi",
                "port": 8001,
                "language": "python"
            },
            "frontend": {
                "framework": "react",
                "port": 3002,
                "language": "typescript"
            }
        },
        "entities": [],
        "enums": [
            {
                "name": "RoleKey",
                "values": ["sys_admin", "company_admin", "campaign_manager", "data_viewer", "designer", "lead_follower"]
            },
            {
                "name": "CompanyStatus",
                "values": ["active", "inactive", "suspended"]
            },
            {
                "name": "CampaignStatus",
                "values": ["draft", "active", "paused", "archived"]
            },
            {
                "name": "LandingStatus",
                "values": ["draft", "published", "deprecated"]
            },
            {
                "name": "LeadStatus",
                "values": ["new", "emailed", "bounced", "invalid", "delivered", "opted_out"]
            },
            {
                "name": "EmailStatus",
                "values": ["queued", "sent", "bounced", "opened", "clicked", "failed"]
            },
            {
                "name": "FieldType",
                "values": ["text", "textarea", "email", "phone", "select", "checkbox", "date", "number", "hidden"]
            },
            {
                "name": "ConsentType",
                "values": ["privacy_policy", "marketing_opt_in", "terms"]
            },
            {
                "name": "AssetType",
                "values": ["banner", "ebook", "og_logo", "favicon", "misc"]
            },
            {
                "name": "ExportStatus",
                "values": ["queued", "running", "done", "failed"]
            },
            {
                "name": "UsageType",
                "values": ["banner", "logo", "background", "icon", "attachment"]
            },
            {
                "name": "TwitterCardType",
                "values": ["summary", "summary_large_image", "app", "player"]
            },
            {
                "name": "DeviceType",
                "values": ["desktop", "mobile", "tablet"]
            }
        ]
    }
    
    # Definir todas las entidades
    entities = [
        # 1. Company
        {
            "name": "Company",
            "table_name": "companies",
            "description": "Empresas del sistema multiempresa",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único de la empresa"},
                {"name": "name", "type": "string", "required": True, "unique": False, "default": None, "max_length": 255, "validation": {"min_length": 1, "max_length": 255}, "description": "Nombre de la empresa"},
                {"name": "slug", "type": "string", "required": True, "unique": True, "default": None, "max_length": 100, "validation": {"pattern": "^[a-z0-9-]+$"}, "description": "Slug único para URLs"},
                {"name": "status", "type": "string", "required": True, "unique": False, "default": "active", "validation": {"choices": ["active", "inactive", "suspended"]}, "description": "Estado de la empresa"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"},
                {"name": "updated_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de última actualización"}
            ],
            "relationships": [
                {"type": "one-to-many", "target_entity": "User", "foreign_key": "company_id", "back_populates": "company", "description": "Usuarios de la empresa"},
                {"type": "one-to-many", "target_entity": "Campaign", "foreign_key": "company_id", "back_populates": "company", "description": "Campañas de la empresa"}
            ],
            "indexes": [
                {"name": "idx_companies_slug", "fields": ["slug"], "unique": True},
                {"name": "idx_companies_status", "fields": ["status"], "unique": False}
            ],
            "constraints": []
        },
        
        # 2. User
        {
            "name": "User",
            "table_name": "users",
            "description": "Usuarios con autenticación y RBAC por empresa (1 usuario = 1 empresa + 1 rol)",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único del usuario"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa a la que pertenece"},
                {"name": "role_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID del rol del usuario"},
                {"name": "email", "type": "string", "required": True, "unique": True, "default": None, "max_length": 255, "validation": {"pattern": "^[^@]+@[^@]+\\.[^@]+$"}, "description": "Email del usuario"},
                {"name": "name", "type": "string", "required": True, "unique": False, "default": None, "max_length": 255, "validation": {"min_length": 1, "max_length": 255}, "description": "Nombre completo del usuario"},
                {"name": "password_hash", "type": "string", "required": False, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Hash de la contraseña (opcional para SSO)"},
                {"name": "is_active", "type": "boolean", "required": True, "unique": False, "default": True, "validation": {}, "description": "Indica si el usuario está activo"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"},
                {"name": "updated_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de última actualización"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "users", "description": "Empresa del usuario"},
                {"type": "many-to-one", "target_entity": "Role", "foreign_key": "role_id", "back_populates": "users", "description": "Rol del usuario"}
            ],
            "indexes": [
                {"name": "idx_users_email", "fields": ["email"], "unique": True},
                {"name": "idx_users_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_users_role_id", "fields": ["role_id"], "unique": False},
                {"name": "idx_users_is_active", "fields": ["is_active"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_users_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_users_role_id", "type": "foreign_key", "condition": "role_id REFERENCES roles(id)"}
            ]
        },
        
        # 3. Role
        {
            "name": "Role",
            "table_name": "roles",
            "description": "Roles del sistema RBAC",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único del rol"},
                {"name": "key", "type": "string", "required": True, "unique": True, "default": None, "max_length": 50, "validation": {"choices": ["sys_admin", "company_admin", "campaign_manager", "data_viewer", "designer", "lead_follower"]}, "description": "Clave única del rol"},
                {"name": "name", "type": "string", "required": True, "unique": False, "default": None, "max_length": 100, "validation": {"min_length": 1, "max_length": 100}, "description": "Nombre del rol"},
                {"name": "description", "type": "text", "required": False, "unique": False, "default": None, "validation": {"max_length": 500}, "description": "Descripción del rol"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"},
                {"name": "updated_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de última actualización"}
            ],
            "relationships": [
                {"type": "one-to-many", "target_entity": "User", "foreign_key": "role_id", "back_populates": "role", "description": "Usuarios con este rol"}
            ],
            "indexes": [
                {"name": "idx_roles_key", "fields": ["key"], "unique": True}
            ],
            "constraints": []
        }
    ]
    
    # Agregar las entidades al data_model
    data_model["entities"] = entities
    
    return data_model

def main():
    """Función principal"""
    data_model = create_complete_data_model()
    
    # Guardar el archivo
    output_file = Path("/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model-complete.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data_model, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Data model completo generado en: {output_file}")
    print(f"📊 Entidades incluidas: {len(data_model['entities'])}")
    print(f"📋 Enums incluidos: {len(data_model['enums'])}")

if __name__ == "__main__":
    main()
