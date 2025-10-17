#!/usr/bin/env python3
"""
Script para agregar las entidades restantes al data-model.json
"""

import json
from pathlib import Path

def add_remaining_entities():
    """Agregar las entidades restantes al data-model.json"""
    
    # Leer el archivo actual
    with open('/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model.json', 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Entidades restantes a agregar
    remaining_entities = [
        # 6. Asset
        {
            "name": "Asset",
            "table_name": "assets",
            "description": "Imágenes y archivos (banners, ebooks, logos OG)",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único del asset"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "asset_type", "type": "string", "required": True, "unique": False, "default": None, "max_length": 50, "validation": {"choices": ["banner", "ebook", "og_logo", "favicon", "misc"]}, "description": "Tipo de asset"},
                {"name": "filename", "type": "string", "required": True, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Nombre del archivo"},
                {"name": "content_type", "type": "string", "required": True, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Tipo de contenido MIME"},
                {"name": "storage_uri", "type": "string", "required": True, "unique": False, "default": None, "max_length": 500, "validation": {}, "description": "URI de almacenamiento (S3/minio o ruta)"},
                {"name": "checksum", "type": "string", "required": False, "unique": False, "default": None, "max_length": 64, "validation": {}, "description": "Checksum del archivo"},
                {"name": "width", "type": "integer", "required": False, "unique": False, "default": None, "validation": {}, "description": "Ancho en píxeles (si es imagen)"},
                {"name": "height", "type": "integer", "required": False, "unique": False, "default": None, "validation": {}, "description": "Alto en píxeles (si es imagen)"},
                {"name": "file_size", "type": "integer", "required": True, "unique": False, "default": None, "validation": {}, "description": "Tamaño del archivo en bytes"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"},
                {"name": "updated_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de última actualización"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "assets", "description": "Empresa propietaria del asset"},
                {"type": "many-to-many", "target_entity": "Landing", "foreign_key": "asset_id", "through": "LandingAsset", "description": "Landings que usan este asset"}
            ],
            "indexes": [
                {"name": "idx_assets_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_assets_asset_type", "fields": ["asset_type"], "unique": False},
                {"name": "idx_assets_content_type", "fields": ["content_type"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_assets_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"}
            ]
        },
        
        # 7. LandingAsset
        {
            "name": "LandingAsset",
            "table_name": "landing_assets",
            "description": "Relación entre Landing y Assets (N:N)",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "landing_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la landing"},
                {"name": "asset_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID del asset"},
                {"name": "position", "type": "integer", "required": False, "unique": False, "default": 0, "validation": {}, "description": "Posición en el layout"},
                {"name": "usage_type", "type": "string", "required": True, "unique": False, "default": None, "max_length": 50, "validation": {"choices": ["banner", "logo", "background", "icon", "attachment"]}, "description": "Tipo de uso del asset"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Landing", "foreign_key": "landing_id", "back_populates": "landing_assets", "description": "Landing asociada"},
                {"type": "many-to-one", "target_entity": "Asset", "foreign_key": "asset_id", "back_populates": "landing_assets", "description": "Asset asociado"}
            ],
            "indexes": [
                {"name": "idx_landing_assets_landing_id", "fields": ["landing_id"], "unique": False},
                {"name": "idx_landing_assets_asset_id", "fields": ["asset_id"], "unique": False},
                {"name": "idx_landing_assets_usage_type", "fields": ["usage_type"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_landing_assets_landing_id", "type": "foreign_key", "condition": "landing_id REFERENCES landings(id)"},
                {"name": "fk_landing_assets_asset_id", "type": "foreign_key", "condition": "asset_id REFERENCES assets(id)"},
                {"name": "unique_landing_asset", "type": "unique", "condition": "(landing_id, asset_id)"}
            ]
        },
        
        # 8. LandingField
        {
            "name": "LandingField",
            "table_name": "landing_fields",
            "description": "Campos específicos por landing (no por campaña)",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "landing_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la landing"},
                {"name": "field_name", "type": "string", "required": True, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Nombre del campo"},
                {"name": "field_type", "type": "string", "required": True, "unique": False, "default": None, "max_length": 50, "validation": {"choices": ["text", "textarea", "email", "phone", "select", "checkbox", "date", "number", "hidden"]}, "description": "Tipo de campo"},
                {"name": "label", "type": "string", "required": True, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Etiqueta del campo"},
                {"name": "is_required", "type": "boolean", "required": True, "unique": False, "default": False, "validation": {}, "description": "Campo obligatorio"},
                {"name": "default_value", "type": "string", "required": False, "unique": False, "default": None, "max_length": 500, "validation": {}, "description": "Valor por defecto"},
                {"name": "help_text", "type": "text", "required": False, "unique": False, "default": None, "validation": {}, "description": "Texto de ayuda"},
                {"name": "position", "type": "integer", "required": True, "unique": False, "default": 0, "validation": {}, "description": "Posición en el formulario"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Landing", "foreign_key": "landing_id", "back_populates": "landing_fields", "description": "Landing asociada"}
            ],
            "indexes": [
                {"name": "idx_landing_fields_landing_id", "fields": ["landing_id"], "unique": False},
                {"name": "idx_landing_fields_position", "fields": ["position"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_landing_fields_landing_id", "type": "foreign_key", "condition": "landing_id REFERENCES landings(id)"}
            ]
        }
    ]
    
    # Agregar las entidades al data_model
    data_model["entities"].extend(remaining_entities)
    
    # Guardar el archivo actualizado
    with open('/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model.json', 'w', encoding='utf-8') as f:
        json.dump(data_model, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Entidades agregadas: {len(remaining_entities)}")
    print(f"📊 Total de entidades: {len(data_model['entities'])}")

if __name__ == "__main__":
    add_remaining_entities()
