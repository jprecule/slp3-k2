#!/usr/bin/env python3
"""
Script para agregar las últimas entidades al data-model.json
"""

import json
from pathlib import Path

def add_last_entities():
    """Agregar las últimas entidades al data-model.json"""
    
    # Leer el archivo actual
    with open('/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model.json', 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Últimas entidades a agregar
    last_entities = [
        # 13. EmailTemplate
        {
            "name": "EmailTemplate",
            "table_name": "email_templates",
            "description": "Plantillas de email",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "name", "type": "string", "required": True, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Nombre de la plantilla"},
                {"name": "subject", "type": "string", "required": True, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "Asunto del email"},
                {"name": "body_html", "type": "text", "required": True, "unique": False, "default": None, "validation": {}, "description": "Cuerpo HTML del email"},
                {"name": "body_text", "type": "text", "required": False, "unique": False, "default": None, "validation": {}, "description": "Cuerpo texto plano del email"},
                {"name": "attachments", "type": "json", "required": False, "unique": False, "default": None, "validation": {}, "description": "Adjuntos de la plantilla"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"},
                {"name": "updated_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de última actualización"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "email_templates", "description": "Empresa propietaria"},
                {"type": "one-to-many", "target_entity": "EmailQueue", "foreign_key": "template_id", "back_populates": "email_template", "description": "Cola de emails con esta plantilla"}
            ],
            "indexes": [
                {"name": "idx_email_templates_company_id", "fields": ["company_id"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_email_templates_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"}
            ]
        },
        
        # 14. EmailQueue
        {
            "name": "EmailQueue",
            "table_name": "email_queue",
            "description": "Cola de envío de emails",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "lead_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID del lead destinatario"},
                {"name": "template_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la plantilla de email"},
                {"name": "status", "type": "string", "required": True, "unique": False, "default": "queued", "validation": {"choices": ["queued", "sent", "bounced", "opened", "clicked", "failed"]}, "description": "Estado del email"},
                {"name": "provider_msg_id", "type": "string", "required": False, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "ID del mensaje del proveedor"},
                {"name": "attempts", "type": "integer", "required": True, "unique": False, "default": 0, "validation": {}, "description": "Número de intentos de envío"},
                {"name": "last_attempt_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Último intento de envío"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "email_queue", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "Lead", "foreign_key": "lead_id", "back_populates": "email_queue", "description": "Lead destinatario"},
                {"type": "many-to-one", "target_entity": "EmailTemplate", "foreign_key": "template_id", "back_populates": "email_queue", "description": "Plantilla de email"},
                {"type": "one-to-one", "target_entity": "EmailSend", "foreign_key": "email_queue_id", "back_populates": "email_queue", "description": "Registro de envío"}
            ],
            "indexes": [
                {"name": "idx_email_queue_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_email_queue_lead_id", "fields": ["lead_id"], "unique": False},
                {"name": "idx_email_queue_template_id", "fields": ["template_id"], "unique": False},
                {"name": "idx_email_queue_status", "fields": ["status"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_email_queue_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_email_queue_lead_id", "type": "foreign_key", "condition": "lead_id REFERENCES leads(id)"},
                {"name": "fk_email_queue_template_id", "type": "foreign_key", "condition": "template_id REFERENCES email_templates(id)"}
            ]
        },
        
        # 15. EmailSend
        {
            "name": "EmailSend",
            "table_name": "email_sends",
            "description": "Registro de emails enviados y sus resultados",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "email_queue_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la cola de email"},
                {"name": "lead_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID del lead destinatario"},
                {"name": "template_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la plantilla de email"},
                {"name": "status", "type": "string", "required": True, "unique": False, "default": "sent", "validation": {"choices": ["sent", "bounced", "opened", "clicked", "failed"]}, "description": "Estado del envío"},
                {"name": "provider_msg_id", "type": "string", "required": False, "unique": False, "default": None, "max_length": 255, "validation": {}, "description": "ID del mensaje del proveedor"},
                {"name": "sent_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Fecha de envío"},
                {"name": "bounced_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Fecha de bounce"},
                {"name": "opened_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Fecha de apertura"},
                {"name": "clicked_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Fecha de click"},
                {"name": "error_message", "type": "text", "required": False, "unique": False, "default": None, "validation": {}, "description": "Mensaje de error"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "email_sends", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "EmailQueue", "foreign_key": "email_queue_id", "back_populates": "email_send", "description": "Cola de email asociada"},
                {"type": "many-to-one", "target_entity": "Lead", "foreign_key": "lead_id", "back_populates": "email_sends", "description": "Lead destinatario"},
                {"type": "many-to-one", "target_entity": "EmailTemplate", "foreign_key": "template_id", "back_populates": "email_sends", "description": "Plantilla de email"}
            ],
            "indexes": [
                {"name": "idx_email_sends_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_email_sends_email_queue_id", "fields": ["email_queue_id"], "unique": False},
                {"name": "idx_email_sends_lead_id", "fields": ["lead_id"], "unique": False},
                {"name": "idx_email_sends_status", "fields": ["status"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_email_sends_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_email_sends_email_queue_id", "type": "foreign_key", "condition": "email_queue_id REFERENCES email_queue(id)"},
                {"name": "fk_email_sends_lead_id", "type": "foreign_key", "condition": "lead_id REFERENCES leads(id)"},
                {"name": "fk_email_sends_template_id", "type": "foreign_key", "condition": "template_id REFERENCES email_templates(id)"}
            ]
        },
        
        # 16. ExportJob
        {
            "name": "ExportJob",
            "table_name": "export_jobs",
            "description": "Trabajos de exportación CSV",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "status", "type": "string", "required": True, "unique": False, "default": "queued", "validation": {"choices": ["queued", "running", "done", "failed"]}, "description": "Estado del trabajo"},
                {"name": "filters", "type": "json", "required": False, "unique": False, "default": None, "validation": {}, "description": "Filtros aplicados"},
                {"name": "file_uri", "type": "string", "required": False, "unique": False, "default": None, "max_length": 500, "validation": {}, "description": "URI del archivo generado"},
                {"name": "created_by", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID del usuario que creó el trabajo"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"},
                {"name": "finished_at", "type": "datetime", "required": False, "unique": False, "default": None, "validation": {}, "description": "Fecha de finalización"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "export_jobs", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "User", "foreign_key": "created_by", "back_populates": "export_jobs", "description": "Usuario que creó el trabajo"}
            ],
            "indexes": [
                {"name": "idx_export_jobs_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_export_jobs_status", "fields": ["status"], "unique": False},
                {"name": "idx_export_jobs_created_by", "fields": ["created_by"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_export_jobs_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_export_jobs_created_by", "type": "foreign_key", "condition": "created_by REFERENCES users(id)"}
            ]
        },
        
        # 17. MetricsDaily
        {
            "name": "MetricsDaily",
            "table_name": "metrics_daily",
            "description": "Métricas agregadas diarias",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "landing_id", "type": "uuid", "required": False, "unique": False, "default": None, "validation": {}, "description": "ID de la landing (opcional)"},
                {"name": "date", "type": "date", "required": True, "unique": False, "default": None, "validation": {}, "description": "Fecha de las métricas"},
                {"name": "views", "type": "integer", "required": True, "unique": False, "default": 0, "validation": {}, "description": "Número de vistas"},
                {"name": "form_views", "type": "integer", "required": True, "unique": False, "default": 0, "validation": {}, "description": "Número de vistas del formulario"},
                {"name": "submissions", "type": "integer", "required": True, "unique": False, "default": 0, "validation": {}, "description": "Número de envíos"},
                {"name": "emails_sent", "type": "integer", "required": True, "unique": False, "default": 0, "validation": {}, "description": "Número de emails enviados"},
                {"name": "bounces", "type": "integer", "required": True, "unique": False, "default": 0, "validation": {}, "description": "Número de bounces"},
                {"name": "conversion_rate", "type": "decimal", "required": False, "unique": False, "default": None, "validation": {}, "description": "Tasa de conversión"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "metrics_daily", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "Landing", "foreign_key": "landing_id", "back_populates": "metrics_daily", "description": "Landing asociada"}
            ],
            "indexes": [
                {"name": "idx_metrics_daily_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_metrics_daily_landing_id", "fields": ["landing_id"], "unique": False},
                {"name": "idx_metrics_daily_date", "fields": ["date"], "unique": False},
                {"name": "idx_metrics_daily_company_date", "fields": ["company_id", "date"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_metrics_daily_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_metrics_daily_landing_id", "type": "foreign_key", "condition": "landing_id REFERENCES landings(id)"}
            ]
        },
        
        # 18. AuditLog
        {
            "name": "AuditLog",
            "table_name": "audit_logs",
            "description": "Log de auditoría de cambios",
            "fields": [
                {"name": "id", "type": "uuid", "required": True, "unique": True, "default": "uuid_generate_v4()", "validation": {}, "description": "Identificador único"},
                {"name": "company_id", "type": "uuid", "required": True, "unique": False, "default": None, "validation": {}, "description": "ID de la empresa propietaria"},
                {"name": "actor_user_id", "type": "uuid", "required": False, "unique": False, "default": None, "validation": {}, "description": "ID del usuario que realizó la acción"},
                {"name": "action", "type": "string", "required": True, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Acción realizada"},
                {"name": "entity", "type": "string", "required": True, "unique": False, "default": None, "max_length": 100, "validation": {}, "description": "Entidad afectada"},
                {"name": "entity_id", "type": "uuid", "required": False, "unique": False, "default": None, "validation": {}, "description": "ID de la entidad afectada"},
                {"name": "diff", "type": "json", "required": False, "unique": False, "default": None, "validation": {}, "description": "Diferencias en los datos"},
                {"name": "ip", "type": "string", "required": False, "unique": False, "default": None, "max_length": 45, "validation": {}, "description": "Dirección IP"},
                {"name": "user_agent", "type": "text", "required": False, "unique": False, "default": None, "validation": {}, "description": "User agent"},
                {"name": "created_at", "type": "datetime", "required": True, "unique": False, "default": "CURRENT_TIMESTAMP", "validation": {}, "description": "Fecha de creación"}
            ],
            "relationships": [
                {"type": "many-to-one", "target_entity": "Company", "foreign_key": "company_id", "back_populates": "audit_logs", "description": "Empresa propietaria"},
                {"type": "many-to-one", "target_entity": "User", "foreign_key": "actor_user_id", "back_populates": "audit_logs", "description": "Usuario que realizó la acción"}
            ],
            "indexes": [
                {"name": "idx_audit_logs_company_id", "fields": ["company_id"], "unique": False},
                {"name": "idx_audit_logs_actor_user_id", "fields": ["actor_user_id"], "unique": False},
                {"name": "idx_audit_logs_action", "fields": ["action"], "unique": False},
                {"name": "idx_audit_logs_entity", "fields": ["entity"], "unique": False},
                {"name": "idx_audit_logs_created_at", "fields": ["created_at"], "unique": False}
            ],
            "constraints": [
                {"name": "fk_audit_logs_company_id", "type": "foreign_key", "condition": "company_id REFERENCES companies(id)"},
                {"name": "fk_audit_logs_actor_user_id", "type": "foreign_key", "condition": "actor_user_id REFERENCES users(id)"}
            ]
        }
    ]
    
    # Agregar las entidades al data_model
    data_model["entities"].extend(last_entities)
    
    # Guardar el archivo actualizado
    with open('/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model.json', 'w', encoding='utf-8') as f:
        json.dump(data_model, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Entidades agregadas: {len(last_entities)}")
    print(f"📊 Total de entidades: {len(data_model['entities'])}")

if __name__ == "__main__":
    add_last_entities()
