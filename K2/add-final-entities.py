#!/usr/bin/env python3
"""
Script para agregar las entidades finales al data-model.json
"""

import json
from pathlib import Path

def add_final_entities():
    """Agregar las entidades finales al data-model.json"""
    
    # Leer el archivo actual
    with open('/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model.json', 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Entidades finales a agregar
    final_entities = [
        # 9. Lead
        {
            "name": "Lead",
            "table_name": "leads",
            "description": "Leads capturados de formularios con estructura flexible para cualquier campo",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único del lead"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "landing_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la landing donde se capturó el lead"},
                {"name": "email", "type": "string", "required": True, "unique": False, "default": None, "max_length": 255, "validation": {"pattern": "^[^@]+@[^@]+\\.[^@]+$"}, "description": "Email del lead (campo base obligatorio)"},
                {"name": "status", "type": "string", "required": True, "unique": False, "default": "new", "validation": {"choices": ["new", "emailed", "bounced", "invalid", "delivered", "opted_out"]}, "description": "Estado del lead"},
                {"name": "first_name", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Nombre (si está en el formulario)"},
                {"name": "last_name", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Apellido (si está en el formulario)"},
                {"name": "phone", "type": "string", "required": False, "unique": False, "default": None, "max_length": 20, "validation": {}, "description": "Teléfono (si está en el formulario)"},
                {"name": "company_name", "type": "string", "required": False, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Nombre de empresa (si está en el formulario)"},
                {"name": "job_title", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Cargo (si está en el formulario)"},
                {"name": "industry", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Industria (si está en el formulario)"},
                {"name": "country", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "País (si está en el formulario)"},
                {"name": "city", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Ciudad (si está en el formulario)"},
                {"name": "website", "type": "string", "required": False, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Sitio web (si está en el formulario)"},
                {"name": "budget", "type": "string", "required": False, "unique": False, "default": None, "max_length": 50, "validation": {}, "description": "Presupuesto (si está en el formulario)"},
                {"name": "message", "type": "text", "required": False, "unique": False, "default": None, "validation": {}, "description": "Mensaje/comentarios (si está en el formulario)"},
                {"name": "newsletter_opt_in", "type": "boolean", "required": False, "unique": False, "default": False, "validation": {}, "description": "Opt-in newsletter (si está en el formulario)"},
                {"name": "marketing_opt_in", "type": "boolean", "required": False, "unique": False, "default": False, "validation": {}, "description": "Opt-in marketing (si está en el formulario)"},
                {"name": "privacy_policy_accepted", "type": "boolean", "required": False, "unique": False, "default": False, "validation": {}, "description": "Aceptación de política de privacidad"},
                {"name": "terms_accepted", "type": "boolean", "required": False, "unique": False, "default": False, "validation": {}, "description": "Aceptación de términos y condiciones"},
                {"name": "custom_fields", "type": "json", "required": False, "unique": False, "default": None, "validation": {}, "description": "Campos personalizados adicionales en formato JSON"},
                {"name": "ip_address", "type": "string", "required": False, "unique": False, "default": None, "max_length": 45, "validation": {}, "description": "Dirección IP del visitante"},
                {"name": "user_agent", "type": "text", "required": False, "unique": False, "default": None, "validation": {}, "description": "User agent del navegador"},
                {"name": "utm_source", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "UTM source"},
                {"name": "utm_medium", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "UTM medium"},
                {"name": "utm_campaign", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "UTM campaign"},
                {"name": "utm_term", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "UTM term"},
                {"name": "utm_content", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "UTM content"},
                {"name": "referrer_url", "type": "string", "required": False, "unique": False, "default": None, "max_length": 500, "validation": {}, "description": "URL de referencia"},
                {"name": "landing_page_url", "type": "string", "required": False, "unique": False, "default": None, "max_length": 500, "validation": {}, "description": "URL de la landing page donde se capturó"},
                {"name": "device_type", "type": "string", "required": False, "unique": False, "default": None, "max_length": 50, "validation": {"choices": ["desktop", "mobile", "tablet"]}, "description": "Tipo de dispositivo"},
                {"name": "browser", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Navegador utilizado"},
                {"name": "operating_system", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Sistema operativo"},
                {"name": "submitted_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha y hora de envío del formulario"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación del registro"},
                {"name": "updated_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de última actualización"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "leads", "description": "Empresa propietaria del lead"},
                {"type": "many-to-one", "target_entity": "Landing", "foreign_key": "landing_id", "back_populates": "leads", "description": "Landing donde se capturó el lead"},
                {"type": "one-to-many", "target_entity": "LeadEvent", "foreign_key": "lead_id", "back_populates": "lead", "description": "Eventos del lead"},
                {"type": "one-to-many", "target_entity": "Consent", "foreign_key": "lead_id", "back_populates": "lead", "description": "Consentimientos del lead"}
            ],
            "indexes": [
                {"name": "idx_leads_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_leads_landing_id", "fields": ["landing_id"], "unique": False},
                {"name": "idx_leads_email", "fields": ["email"], "unique": False},
                {"name": "idx_leads_status", "fields": ["status"], "unique": False},
                {"name": "idx_leads_submitted_at", "fields": ["submitted_at"], "unique": False},
                {"name": "idx_leads_company_landing_submitted", "fields": ["company_id", "landing_id", "submitted_at"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_leads_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_leads_landing_id", "type": "foreign_key", "condition": "landing_id REFERENCES landings(id)"}
            ]
        },
        
        # 10. LeadEvent
        {
            "name": "LeadEvent",
            "table_name": "lead_events",
            "description": "Eventos y cambios de estado de leads",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "lead_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID del lead"},
                {"name": "event_type", "type": "string", "required": True, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Tipo de evento"},
                {"name": "data", "type": "json", "required": False, "unique": False, "default": None, "validation": {}, "description": "Datos adicionales del evento"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "lead_events", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "Lead", "foreign_key": "lead_id", "back_populates": "lead_events", "description": "Lead asociado"}
            ],
            "indexes": [
                {"name": "idx_lead_events_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_lead_events_lead_id", "fields": ["lead_id"], "unique": False},
                {"name": "idx_lead_events_event_type", "fields": ["event_type"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_lead_events_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_lead_events_lead_id", "type": "foreign_key", "condition": "lead_id REFERENCES leads(id)"}
            ]
        },
        
        # 11. Consent
        {
            "name": "Consent",
            "table_name": "consents",
            "description": "Consentimientos explícitos de usuarios",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "lead_id", "type": "uuid", "required": False, "unique": False, "default": None, "validation": {}, "description": "ID del lead (opcional)"},
                {"name": "consent_type", "type": "string", "required": True, "unique": False, "default": None, "max_length": 50, "validation": {"choices": ["privacy_policy", "marketing_opt_in", "terms"]}, "description": "Tipo de consentimiento"},
                {"name": "granted", "type": "boolean", "required": True, "unique": False, "default": False, "validation": {}, "description": "Consentimiento otorgado"},
                {"name": "granted_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Fecha de otorgamiento"},
                {"name": "source", "type": "string", "required": False, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Fuente del consentimiento"},
                {"name": "evidence", "type": "json", "required": False, "unique": False, "default": None, "validation": {}, "description": "Evidencia del consentimiento"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "consents", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "Lead", "foreign_key": "lead_id", "back_populates": "consents", "description": "Lead asociado"}
            ],
            "indexes": [
                {"name": "idx_consents_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_consents_lead_id", "fields": ["lead_id"], "unique": False},
                {"name": "idx_consents_consent_type", "fields": ["consent_type"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_consents_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_consents_lead_id", "type": "foreign_key", "condition": "lead_id REFERENCES leads(id)"}
            ]
        },
        
        # 12. CaptchaLog
        {
            "name": "CaptchaLog",
            "table_name": "captcha_logs",
            "description": "Registro de verificación captcha invisible",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "landing_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la landing"},
                {"name": "lead_id", "type": "uuid", "required": False, "unique": False, "default": None, "validation": {}, "description": "ID del lead (opcional)"},
                {"name": "provider", "type": "string", "required": True, "unique": False, "default": None, "max_length": 50, "validation": {}, "description": "Proveedor de captcha"},
                {"name": "score", "type": "decimal", "required": False, "unique": False, "default": None, "validation": {}, "description": "Puntuación del captcha"},
                {"name": "token_hash", "type": "string", "required": False, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Hash del token"},
                {"name": "verified_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Fecha de verificación"},
                {"name": "ip_address", "type": "string", "required": False, "unique": False, "default": None, "max_length": 45, "validation": {}, "description": "Dirección IP"},
                {"name": "user_agent", "type": "text", "required": False, "unique": False, "default": None, "validation": {}, "description": "User agent"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "captcha_logs", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "Landing", "foreign_key": "landing_id", "back_populates": "captcha_logs", "description": "Landing asociada"},
                {"type": "many-to-one", "target_entity": "Lead", "foreign_key": "lead_id", "back_populates": "captcha_logs", "description": "Lead asociado"}
            ],
            "indexes": [
                {"name": "idx_captcha_logs_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_captcha_logs_landing_id", "fields": ["landing_id"], "unique": False},
                {"name": "idx_captcha_logs_lead_id", "fields": ["lead_id"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_captcha_logs_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_captcha_logs_landing_id", "type": "foreign_key", "condition": "landing_id REFERENCES landings(id)"},
                {"name": "fk_captcha_logs_lead_id", "type": "foreign_key", "condition": "lead_id REFERENCES leads(id)"}
            ]
        }
    ]
    
    # Agregar las entidades al data_model
    data_model["entities"].extend(final_entities)
    
    # Guardar el archivo actualizado
    with open('/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model.json', 'w', encoding='utf-8') as f:
        json.dump(data_model, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Entidades agregadas: {len(final_entities)}")
    print(f"📊 Total de entidades: {len(data_model['entities'])}")

if __name__ == "__main__":
    add_final_entities()
