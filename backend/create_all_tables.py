#!/usr/bin/env python3
"""
Script completo para crear TODAS las tablas del sistema SLP3-K2
Basado en el data-model.json con 18 entidades
"""

import sys
import os
sys.path.append('/app/src')

from sqlalchemy import create_engine, text
from app.database import get_database_url

def create_all_tables():
    """Crear todas las tablas del sistema SLP3-K2"""
    try:
        database_url = get_database_url()
        engine = create_engine(database_url)
        
        print("🔗 Conectando a la base de datos...")
        print(f"📡 URL: {database_url}")
        
        # SQL completo para crear TODAS las tablas
        create_all_tables_sql = """
        -- Crear extensión UUID si no existe
        CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
        
        -- Tabla companies
        CREATE TABLE IF NOT EXISTS companies (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            name VARCHAR(255) NOT NULL,
            slug VARCHAR(100) NOT NULL UNIQUE,
            status VARCHAR(50) NOT NULL DEFAULT 'active',
            settings JSONB,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla roles
        CREATE TABLE IF NOT EXISTS roles (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            name VARCHAR(255) NOT NULL,
            slug VARCHAR(100) NOT NULL,
            description TEXT,
            permissions JSONB,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla users
        CREATE TABLE IF NOT EXISTS users (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            role_id UUID REFERENCES roles(id),
            email VARCHAR(255) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL,
            first_name VARCHAR(255),
            last_name VARCHAR(255),
            is_active BOOLEAN NOT NULL DEFAULT TRUE,
            is_verified BOOLEAN NOT NULL DEFAULT FALSE,
            last_login TIMESTAMP,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla campaigns
        CREATE TABLE IF NOT EXISTS campaigns (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            name VARCHAR(255) NOT NULL,
            slug VARCHAR(100) NOT NULL,
            status VARCHAR(50) NOT NULL DEFAULT 'draft',
            starts_on DATE,
            ends_on DATE,
            campaign_metadata JSONB,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla landings
        CREATE TABLE IF NOT EXISTS landings (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            campaign_id UUID REFERENCES campaigns(id),
            name VARCHAR(255) NOT NULL,
            slug VARCHAR(100) NOT NULL,
            status VARCHAR(50) NOT NULL DEFAULT 'draft',
            html_content TEXT,
            css_content TEXT,
            js_content TEXT,
            seo_title VARCHAR(255),
            seo_description TEXT,
            og_title VARCHAR(255),
            og_description TEXT,
            og_image VARCHAR(500),
            twitter_title VARCHAR(255),
            twitter_description TEXT,
            twitter_image VARCHAR(500),
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla assets
        CREATE TABLE IF NOT EXISTS assets (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            name VARCHAR(255) NOT NULL,
            file_path VARCHAR(500) NOT NULL,
            file_type VARCHAR(100) NOT NULL,
            file_size INTEGER,
            mime_type VARCHAR(100),
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla landingassets (N:N entre Landing y Asset)
        CREATE TABLE IF NOT EXISTS landingassets (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            landing_id UUID NOT NULL REFERENCES landings(id),
            asset_id UUID NOT NULL REFERENCES assets(id),
            asset_type VARCHAR(100) NOT NULL, -- 'favicon', 'logo', 'background', etc.
            position INTEGER DEFAULT 0,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
            UNIQUE(landing_id, asset_id, asset_type)
        );
        
        -- Tabla landingfields (campos de formularios)
        CREATE TABLE IF NOT EXISTS landingfields (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            landing_id UUID NOT NULL REFERENCES landings(id),
            field_name VARCHAR(100) NOT NULL,
            field_type VARCHAR(50) NOT NULL, -- 'text', 'email', 'phone', 'select', etc.
            field_label VARCHAR(255) NOT NULL,
            is_required BOOLEAN NOT NULL DEFAULT FALSE,
            field_options JSONB, -- Para campos select, checkbox, etc.
            validation_rules JSONB,
            position INTEGER DEFAULT 0,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla leads
        CREATE TABLE IF NOT EXISTS leads (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            campaign_id UUID REFERENCES campaigns(id),
            landing_id UUID REFERENCES landings(id),
            email VARCHAR(255),
            phone VARCHAR(50),
            first_name VARCHAR(255),
            last_name VARCHAR(255),
            captured_data JSONB, -- Datos dinámicos del formulario
            ip_address INET,
            user_agent TEXT,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla leadevents (eventos de leads)
        CREATE TABLE IF NOT EXISTS leadevents (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            lead_id UUID NOT NULL REFERENCES leads(id),
            event_type VARCHAR(100) NOT NULL, -- 'view', 'click', 'submit', 'conversion'
            event_data JSONB,
            ip_address INET,
            user_agent TEXT,
            created_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla consents (consentimientos)
        CREATE TABLE IF NOT EXISTS consents (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            lead_id UUID NOT NULL REFERENCES leads(id),
            consent_type VARCHAR(100) NOT NULL, -- 'marketing', 'privacy', 'terms'
            granted BOOLEAN NOT NULL,
            consent_text TEXT,
            ip_address INET,
            created_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla captchalogs (logs de captcha)
        CREATE TABLE IF NOT EXISTS captchalogs (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            lead_id UUID REFERENCES leads(id),
            challenge_type VARCHAR(50) NOT NULL, -- 'recaptcha', 'hcaptcha', etc.
            success BOOLEAN NOT NULL,
            score DECIMAL(3,2), -- Para reCAPTCHA v3
            error_message TEXT,
            ip_address INET,
            created_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla emailtemplates (plantillas de email)
        CREATE TABLE IF NOT EXISTS emailtemplates (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            name VARCHAR(255) NOT NULL,
            slug VARCHAR(100) NOT NULL,
            subject VARCHAR(255) NOT NULL,
            html_content TEXT NOT NULL,
            text_content TEXT,
            template_variables JSONB,
            is_active BOOLEAN NOT NULL DEFAULT TRUE,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla emailqueues (cola de emails)
        CREATE TABLE IF NOT EXISTS emailqueues (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            template_id UUID REFERENCES emailtemplates(id),
            to_email VARCHAR(255) NOT NULL,
            to_name VARCHAR(255),
            subject VARCHAR(255) NOT NULL,
            html_content TEXT,
            text_content TEXT,
            template_variables JSONB,
            status VARCHAR(50) NOT NULL DEFAULT 'pending', -- 'pending', 'sent', 'failed'
            scheduled_at TIMESTAMP,
            sent_at TIMESTAMP,
            error_message TEXT,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Tabla emailsends (emails enviados)
        CREATE TABLE IF NOT EXISTS emailsends (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            queue_id UUID NOT NULL REFERENCES emailqueues(id),
            lead_id UUID REFERENCES leads(id),
            campaign_id UUID REFERENCES campaigns(id),
            provider VARCHAR(100) NOT NULL, -- 'sendgrid', 'mailgun', 'smtp'
            provider_message_id VARCHAR(255),
            status VARCHAR(50) NOT NULL, -- 'sent', 'delivered', 'bounced', 'failed'
            delivery_data JSONB,
            sent_at TIMESTAMP NOT NULL DEFAULT NOW(),
            delivered_at TIMESTAMP,
            bounced_at TIMESTAMP,
            error_message TEXT
        );
        
        -- Tabla exportjobs (trabajos de exportación)
        CREATE TABLE IF NOT EXISTS exportjobs (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            user_id UUID NOT NULL REFERENCES users(id),
            job_type VARCHAR(100) NOT NULL, -- 'leads', 'campaigns', 'analytics'
            filters JSONB,
            file_format VARCHAR(50) NOT NULL, -- 'csv', 'xlsx', 'json'
            status VARCHAR(50) NOT NULL DEFAULT 'pending', -- 'pending', 'processing', 'completed', 'failed'
            file_path VARCHAR(500),
            total_records INTEGER DEFAULT 0,
            processed_records INTEGER DEFAULT 0,
            error_message TEXT,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
            completed_at TIMESTAMP
        );
        
        -- Tabla metricsdaily (métricas diarias)
        CREATE TABLE IF NOT EXISTS metricsdaily (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            campaign_id UUID REFERENCES campaigns(id),
            landing_id UUID REFERENCES landings(id),
            metric_date DATE NOT NULL,
            metric_type VARCHAR(100) NOT NULL, -- 'views', 'clicks', 'leads', 'conversions'
            metric_value INTEGER NOT NULL DEFAULT 0,
            additional_data JSONB,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
            UNIQUE(company_id, campaign_id, landing_id, metric_date, metric_type)
        );
        
        -- Tabla auditlogs (logs de auditoría)
        CREATE TABLE IF NOT EXISTS auditlogs (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            company_id UUID NOT NULL REFERENCES companies(id),
            user_id UUID REFERENCES users(id),
            entity_type VARCHAR(100) NOT NULL, -- 'company', 'user', 'campaign', etc.
            entity_id UUID NOT NULL,
            action VARCHAR(100) NOT NULL, -- 'create', 'update', 'delete', 'view'
            old_values JSONB,
            new_values JSONB,
            ip_address INET,
            user_agent TEXT,
            created_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        
        -- Crear índices para optimizar consultas
        CREATE INDEX IF NOT EXISTS idx_users_company_id ON users(company_id);
        CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
        CREATE INDEX IF NOT EXISTS idx_campaigns_company_id ON campaigns(company_id);
        CREATE INDEX IF NOT EXISTS idx_landings_company_id ON landings(company_id);
        CREATE INDEX IF NOT EXISTS idx_landings_campaign_id ON landings(campaign_id);
        CREATE INDEX IF NOT EXISTS idx_assets_company_id ON assets(company_id);
        CREATE INDEX IF NOT EXISTS idx_leads_company_id ON leads(company_id);
        CREATE INDEX IF NOT EXISTS idx_leads_campaign_id ON leads(campaign_id);
        CREATE INDEX IF NOT EXISTS idx_leads_landing_id ON leads(landing_id);
        CREATE INDEX IF NOT EXISTS idx_leadevents_lead_id ON leadevents(lead_id);
        CREATE INDEX IF NOT EXISTS idx_consents_lead_id ON consents(lead_id);
        CREATE INDEX IF NOT EXISTS idx_captchalogs_lead_id ON captchalogs(lead_id);
        CREATE INDEX IF NOT EXISTS idx_emailtemplates_company_id ON emailtemplates(company_id);
        CREATE INDEX IF NOT EXISTS idx_emailqueues_company_id ON emailqueues(company_id);
        CREATE INDEX IF NOT EXISTS idx_emailqueues_status ON emailqueues(status);
        CREATE INDEX IF NOT EXISTS idx_emailsends_queue_id ON emailsends(queue_id);
        CREATE INDEX IF NOT EXISTS idx_exportjobs_company_id ON exportjobs(company_id);
        CREATE INDEX IF NOT EXISTS idx_exportjobs_status ON exportjobs(status);
        CREATE INDEX IF NOT EXISTS idx_metricsdaily_company_id ON metricsdaily(company_id);
        CREATE INDEX IF NOT EXISTS idx_metricsdaily_date ON metricsdaily(metric_date);
        CREATE INDEX IF NOT EXISTS idx_auditlogs_company_id ON auditlogs(company_id);
        CREATE INDEX IF NOT EXISTS idx_auditlogs_entity ON auditlogs(entity_type, entity_id);
        """
        
        with engine.connect() as conn:
            conn.execute(text(create_all_tables_sql))
            conn.commit()
        
        print("✅ TODAS las tablas creadas exitosamente!")
        
        # Verificar tablas creadas
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public' 
                ORDER BY table_name;
            """))
            
            tables = [row[0] for row in result]
            print(f"📊 Tablas creadas ({len(tables)}):")
            for table in tables:
                print(f"  - {table}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error creando tablas: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Creando TODAS las tablas del sistema SLP3-K2...")
    create_all_tables()
    print("🎉 Proceso completado!")
