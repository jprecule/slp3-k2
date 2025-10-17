#!/usr/bin/env python3
"""
Script para crear datos semilla consistentes en todas las tablas del sistema SLP3-K2
4 registros por tabla (excepto roles: 6 según diseño oficial)
"""

import sys
import os
sys.path.append('/app/src')

from sqlalchemy import create_engine, text
from datetime import datetime, date
import json

def create_seed_data():
    """Crear datos semilla completos y consistentes"""
    try:
        # Conectar a la base de datos
        database_url = "postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2"
        engine = create_engine(database_url)
        
        print("🌱 Creando datos semilla completos...")
        
        with engine.connect() as conn:
            # 1. LIMPIAR DATOS EXISTENTES
            print("\n🧹 Limpiando datos existentes...")
            conn.execute(text("TRUNCATE TABLE auditlogs CASCADE;"))
            conn.execute(text("TRUNCATE TABLE exportjobs CASCADE;"))
            conn.execute(text("TRUNCATE TABLE metricsdaily CASCADE;"))
            conn.execute(text("TRUNCATE TABLE emailsends CASCADE;"))
            conn.execute(text("TRUNCATE TABLE emailqueues CASCADE;"))
            conn.execute(text("TRUNCATE TABLE emailtemplates CASCADE;"))
            conn.execute(text("TRUNCATE TABLE captchalogs CASCADE;"))
            conn.execute(text("TRUNCATE TABLE consents CASCADE;"))
            conn.execute(text("TRUNCATE TABLE leadevents CASCADE;"))
            conn.execute(text("TRUNCATE TABLE leads CASCADE;"))
            conn.execute(text("TRUNCATE TABLE landingfields CASCADE;"))
            conn.execute(text("TRUNCATE TABLE landingassets CASCADE;"))
            conn.execute(text("TRUNCATE TABLE assets CASCADE;"))
            conn.execute(text("TRUNCATE TABLE landings CASCADE;"))
            conn.execute(text("TRUNCATE TABLE campaigns CASCADE;"))
            conn.execute(text("TRUNCATE TABLE users CASCADE;"))
            conn.execute(text("TRUNCATE TABLE roles CASCADE;"))
            conn.execute(text("TRUNCATE TABLE companies CASCADE;"))
            conn.commit()
            print("✅ Datos existentes eliminados")
            
            # 2. CREAR EMPRESAS (4 registros)
            print("\n📊 Creando empresas...")
            companies_sql = """
            INSERT INTO companies (id, name, slug, status, settings, created_at, updated_at)
            VALUES
                (gen_random_uuid(), 'Master Company', 'master', 'active', 
                 '{"is_master": true}'::jsonb, '2025-01-01 00:00:00', '2025-01-01 00:00:00'),
                (gen_random_uuid(), 'Empresa Demo 1', 'demo1', 'active', 
                 '{"industry": "technology", "size": "medium"}'::jsonb, '2025-02-01 00:00:00', '2025-02-01 00:00:00'),
                (gen_random_uuid(), 'Empresa Demo 2', 'demo2', 'active', 
                 '{"industry": "retail", "size": "large"}'::jsonb, '2025-03-01 00:00:00', '2025-03-01 00:00:00'),
                (gen_random_uuid(), 'Empresa Demo 3', 'demo3', 'inactive', 
                 '{"industry": "education", "size": "small"}'::jsonb, '2025-04-01 00:00:00', '2025-04-01 00:00:00')
            RETURNING id, name;
            """
            result = conn.execute(text(companies_sql))
            company_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(company_ids)} empresas creadas")
            
            # 3. CREAR ROLES (6 registros según diseño oficial)
            print("\n👥 Creando roles según diseño oficial...")
            roles_sql = """
            INSERT INTO roles (id, company_id, name, slug, description, permissions, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :master_id, 'Administrador del Sistema', 'sys_admin', 
                 'Control total del sistema', '["*"]'::jsonb, '2025-01-01 00:00:00', '2025-01-01 00:00:00'),
                (gen_random_uuid(), :master_id, 'Administrador de Empresa', 'company_admin', 
                 'Gestión completa de la empresa', '["company.*", "users.*", "campaigns.*"]'::jsonb, '2025-01-01 00:00:00', '2025-01-01 00:00:00'),
                (gen_random_uuid(), :master_id, 'Gestor de Campañas', 'campaign_manager', 
                 'Creación y gestión de campañas', '["campaigns.*", "landings.*", "leads.read"]'::jsonb, '2025-01-01 00:00:00', '2025-01-01 00:00:00'),
                (gen_random_uuid(), :master_id, 'Visualizador de Datos', 'data_viewer', 
                 'Solo lectura de datos', '["*.read"]'::jsonb, '2025-01-01 00:00:00', '2025-01-01 00:00:00'),
                (gen_random_uuid(), :master_id, 'Diseñador', 'designer', 
                 'Diseño de landings y assets', '["landings.*", "assets.*"]'::jsonb, '2025-01-01 00:00:00', '2025-01-01 00:00:00'),
                (gen_random_uuid(), :master_id, 'Seguidor de Leads', 'lead_follower', 
                 'Gestión de leads y seguimiento', '["leads.*", "consents.read"]'::jsonb, '2025-01-01 00:00:00', '2025-01-01 00:00:00')
            RETURNING id, slug;
            """
            result = conn.execute(text(roles_sql), {"master_id": company_ids['Master Company']})
            role_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(role_ids)} roles creados: {', '.join(role_ids.keys())}")
            
            # 4. CREAR USUARIOS (4 registros)
            print("\n👤 Creando usuarios...")
            users_sql = """
            INSERT INTO users (id, company_id, role_id, email, password_hash, first_name, last_name, 
                              is_active, is_verified, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :master_id, :sys_admin_role, 'admin@slp3.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'Super', 'Admin', true, true, '2025-01-01 00:00:00+00', '2025-01-01 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, :company_admin_role, 'admin@demo1.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'María', 'González', true, true, '2025-02-01 00:00:00+00', '2025-02-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, :campaign_manager_role, 'manager@demo2.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'Carlos', 'Pérez', true, true, '2025-03-01 00:00:00+00', '2025-03-01 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, :data_viewer_role, 'viewer@demo3.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'Ana', 'Silva', true, false, '2025-04-01 00:00:00+00', '2025-04-01 00:00:00+00')
            RETURNING id, email;
            """
            result = conn.execute(text(users_sql), {
                "master_id": company_ids['Master Company'],
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "sys_admin_role": role_ids['sys_admin'],
                "company_admin_role": role_ids['company_admin'],
                "campaign_manager_role": role_ids['campaign_manager'],
                "data_viewer_role": role_ids['data_viewer']
            })
            user_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(user_ids)} usuarios creados")
            
            # 5. CREAR CAMPAÑAS (4 registros)
            print("\n📢 Creando campañas...")
            campaigns_sql = """
            INSERT INTO campaigns (id, company_id, name, slug, status, starts_on, ends_on, 
                                  metadata, is_active, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, 'Lanzamiento Producto 2025', 'lanzamiento-2025', 
                 'active', '2025-06-01', '2025-12-31',
                 '{"objective": "lead_generation", "budget": 50000}'::jsonb, 
                 true, '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, 'Black Friday Especial', 'black-friday-2025', 
                 'draft', '2025-11-25', '2025-11-29',
                 '{"objective": "sales", "discount": 40}'::jsonb, 
                 true, '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, 'Webinar Marketing Digital', 'webinar-marketing', 
                 'active', '2025-07-01', '2025-07-31',
                 '{"objective": "event_registration", "capacity": 100}'::jsonb, 
                 true, '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, 'Descarga Ebook Gratis', 'ebook-gratis', 
                 'paused', '2025-05-01', '2025-08-31',
                 '{"objective": "lead_generation", "asset": "ebook_marketing_digital.pdf"}'::jsonb, 
                 true, '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
            RETURNING id, name;
            """
            result = conn.execute(text(campaigns_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3']
            })
            campaign_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(campaign_ids)} campañas creadas")
            
            # 6. CREAR LANDINGS (4 registros)
            print("\n🌐 Creando landings...")
            landings_sql = """
            INSERT INTO landings (id, company_id, campaign_id, name, slug, domain, path, 
                                 seo_title, seo_description, seo_keywords, og_image, 
                                 is_active, is_published, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :campaign1_id, 'Landing Producto 2025', 'producto-2025',
                 'demo1.slp3.com', '/lanzamiento', 
                 'Nuevo Producto 2025 | Demo 1', 
                 'Descubre nuestro revolucionario producto que cambiará tu forma de trabajar',
                 '["producto", "innovación", "2025", "tecnología"]'::jsonb,
                 'https://demo1.slp3.com/images/og-producto.jpg',
                 true, true, '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, :campaign2_id, 'Landing Black Friday', 'black-friday',
                 'demo2.slp3.com', '/blackfriday', 
                 'Black Friday 40% OFF | Demo 2', 
                 'Aprovecha descuentos únicos en todos nuestros productos',
                 '["black friday", "descuentos", "ofertas", "promoción"]'::jsonb,
                 'https://demo2.slp3.com/images/og-blackfriday.jpg',
                 true, false, '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, :campaign3_id, 'Landing Webinar', 'webinar',
                 'demo3.slp3.com', '/webinar', 
                 'Webinar Gratuito Marketing Digital | Demo 3', 
                 'Aprende las mejores estrategias de marketing digital con expertos',
                 '["webinar", "marketing", "capacitación", "gratis"]'::jsonb,
                 'https://demo3.slp3.com/images/og-webinar.jpg',
                 true, true, '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, :campaign4_id, 'Landing Ebook', 'ebook',
                 'demo1.slp3.com', '/ebook', 
                 'Ebook Gratuito Marketing Digital | Demo 1', 
                 'Descarga gratis nuestro ebook con las mejores prácticas de marketing',
                 '["ebook", "marketing", "guía", "descarga"]'::jsonb,
                 'https://demo1.slp3.com/images/og-ebook.jpg',
                 true, true, '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
            RETURNING id, name;
            """
            result = conn.execute(text(landings_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "campaign1_id": campaign_ids['Lanzamiento Producto 2025'],
                "campaign2_id": campaign_ids['Black Friday Especial'],
                "campaign3_id": campaign_ids['Webinar Marketing Digital'],
                "campaign4_id": campaign_ids['Descarga Ebook Gratis']
            })
            landing_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(landing_ids)} landings creadas")
            
            # 7. CREAR ASSETS (4 registros)
            print("\n🖼️  Creando assets...")
            assets_sql = """
            INSERT INTO assets (id, company_id, name, type, file_path, file_size, mime_type,
                               width, height, is_active, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, 'Banner Principal Producto', 'banner',
                 '/assets/demo1/banner-producto.jpg', 245678, 'image/jpeg', 1920, 1080,
                 true, '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, 'Logo OG Black Friday', 'og_logo',
                 '/assets/demo2/og-blackfriday.png', 89234, 'image/png', 1200, 630,
                 true, '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, 'Imagen Webinar', 'banner',
                 '/assets/demo3/webinar-hero.jpg', 312456, 'image/jpeg', 1920, 1080,
                 true, '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, 'Ebook Marketing PDF', 'ebook',
                 '/assets/demo1/ebook-marketing.pdf', 2456789, 'application/pdf', NULL, NULL,
                 true, '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
            RETURNING id, name;
            """
            result = conn.execute(text(assets_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3']
            })
            asset_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(asset_ids)} assets creados")
            
            # 8. CREAR LANDING ASSETS (4 relaciones)
            print("\n🔗 Creando relaciones landing-assets...")
            landing_assets_sql = """
            INSERT INTO landingassets (id, company_id, landing_id, asset_id, position, 
                                      is_active, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :landing1_id, :asset1_id, 1,
                 true, '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, :landing2_id, :asset2_id, 1,
                 true, '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, :landing3_id, :asset3_id, 1,
                 true, '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, :landing4_id, :asset4_id, 1,
                 true, '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00');
            """
            conn.execute(text(landing_assets_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "landing1_id": landing_ids['Landing Producto 2025'],
                "landing2_id": landing_ids['Landing Black Friday'],
                "landing3_id": landing_ids['Landing Webinar'],
                "landing4_id": landing_ids['Landing Ebook'],
                "asset1_id": asset_ids['Banner Principal Producto'],
                "asset2_id": asset_ids['Logo OG Black Friday'],
                "asset3_id": asset_ids['Imagen Webinar'],
                "asset4_id": asset_ids['Ebook Marketing PDF']
            })
            conn.commit()
            print("✅ 4 relaciones landing-assets creadas")
            
            # 9. CREAR LANDING FIELDS (4 registros)
            print("\n📝 Creando campos de landing...")
            landing_fields_sql = """
            INSERT INTO landingfields (id, company_id, landing_id, name, field_type, label, 
                                      placeholder, is_required, validation_rules, position,
                                      is_active, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :landing1_id, 'email', 'email', 'Email',
                 'tu@email.com', true, '{"pattern": "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$"}'::jsonb, 1,
                 true, '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, :landing2_id, 'first_name', 'text', 'Nombre',
                 'Tu nombre', true, '{"min_length": 2, "max_length": 50}'::jsonb, 2,
                 true, '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, :landing3_id, 'phone', 'phone', 'Teléfono',
                 '+56 9 1234 5678', false, '{"pattern": "^\\+?[0-9]{8,15}$"}'::jsonb, 3,
                 true, '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, :landing4_id, 'company', 'text', 'Empresa',
                 'Nombre de tu empresa', false, '{"max_length": 100}'::jsonb, 4,
                 true, '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00');
            """
            conn.execute(text(landing_fields_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "landing1_id": landing_ids['Landing Producto 2025'],
                "landing2_id": landing_ids['Landing Black Friday'],
                "landing3_id": landing_ids['Landing Webinar'],
                "landing4_id": landing_ids['Landing Ebook']
            })
            conn.commit()
            print("✅ 4 campos de landing creados")
            
            # 10. CREAR LEADS (4 registros)
            print("\n🎯 Creando leads...")
            leads_sql = """
            INSERT INTO leads (id, company_id, campaign_id, landing_id, email, first_name, last_name,
                              phone, status, ip_address, user_agent, utm_source, utm_medium, 
                              utm_campaign, is_active, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :campaign1_id, :landing1_id, 
                 'juan.perez@email.com', 'Juan', 'Pérez', '+56912345678',
                 'new', '192.168.1.100', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
                 'google', 'cpc', 'lanzamiento_2025',
                 true, '2025-05-10 10:30:00+00', '2025-05-10 10:30:00+00'),
                (gen_random_uuid(), :demo2_id, :campaign2_id, :landing2_id, 
                 'maria.gomez@email.com', 'María', 'Gómez', '+56987654321',
                 'emailed', '192.168.1.101', 'Mozilla/5.0 (Macintosh; Intel Mac OS X)',
                 'facebook', 'social', 'blackfriday_2025',
                 true, '2025-05-20 14:15:00+00', '2025-05-20 14:15:00+00'),
                (gen_random_uuid(), :demo3_id, :campaign3_id, :landing3_id, 
                 'carlos.rodriguez@email.com', 'Carlos', 'Rodríguez', '+56998765432',
                 'delivered', '192.168.1.102', 'Mozilla/5.0 (iPhone; CPU iPhone OS)',
                 'linkedin', 'social', 'webinar_marketing',
                 true, '2025-06-05 16:45:00+00', '2025-06-05 16:45:00+00'),
                (gen_random_uuid(), :demo1_id, :campaign4_id, :landing4_id, 
                 'ana.martinez@email.com', 'Ana', 'Martínez', NULL,
                 'bounced', '192.168.1.103', 'Mozilla/5.0 (Linux; Android)',
                 'instagram', 'social', 'ebook_gratis',
                 true, '2025-04-20 09:20:00+00', '2025-04-20 09:20:00+00')
            RETURNING id, email;
            """
            result = conn.execute(text(leads_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "campaign1_id": campaign_ids['Lanzamiento Producto 2025'],
                "campaign2_id": campaign_ids['Black Friday Especial'],
                "campaign3_id": campaign_ids['Webinar Marketing Digital'],
                "campaign4_id": campaign_ids['Descarga Ebook Gratis'],
                "landing1_id": landing_ids['Landing Producto 2025'],
                "landing2_id": landing_ids['Landing Black Friday'],
                "landing3_id": landing_ids['Landing Webinar'],
                "landing4_id": landing_ids['Landing Ebook']
            })
            lead_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(lead_ids)} leads creados")
            
            # 11. CREAR LEAD EVENTS (4 registros)
            print("\n📅 Creando eventos de leads...")
            lead_events_sql = """
            INSERT INTO leadevents (id, company_id, lead_id, event_type, event_data, 
                                   created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :lead1_id, 'form_submitted',
                 '{"form_id": "producto-2025", "duration_seconds": 45}'::jsonb,
                 '2025-05-10 10:30:00+00', '2025-05-10 10:30:00+00'),
                (gen_random_uuid(), :demo2_id, :lead2_id, 'email_sent',
                 '{"template": "bienvenida", "email_id": "msg_12345"}'::jsonb,
                 '2025-05-20 14:16:00+00', '2025-05-20 14:16:00+00'),
                (gen_random_uuid(), :demo3_id, :lead3_id, 'email_delivered',
                 '{"template": "confirmacion", "delivered_at": "2025-06-05T16:46:00Z"}'::jsonb,
                 '2025-06-05 16:46:00+00', '2025-06-05 16:46:00+00'),
                (gen_random_uuid(), :demo1_id, :lead4_id, 'email_bounced',
                 '{"reason": "invalid_email", "bounce_type": "hard"}'::jsonb,
                 '2025-04-20 09:21:00+00', '2025-04-20 09:21:00+00');
            """
            conn.execute(text(lead_events_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "lead1_id": lead_ids['juan.perez@email.com'],
                "lead2_id": lead_ids['maria.gomez@email.com'],
                "lead3_id": lead_ids['carlos.rodriguez@email.com'],
                "lead4_id": lead_ids['ana.martinez@email.com']
            })
            conn.commit()
            print("✅ 4 eventos de leads creados")
            
            # 12. CREAR CONSENTS (4 registros)
            print("\n✅ Creando consentimientos...")
            consents_sql = """
            INSERT INTO consents (id, company_id, lead_id, consent_type, consent_text, 
                                 is_granted, ip_address, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :lead1_id, 'privacy_policy',
                 'Acepto la política de privacidad y tratamiento de datos personales',
                 true, '192.168.1.100', '2025-05-10 10:30:00+00', '2025-05-10 10:30:00+00'),
                (gen_random_uuid(), :demo2_id, :lead2_id, 'marketing_opt_in',
                 'Acepto recibir comunicaciones comerciales y promocionales',
                 true, '192.168.1.101', '2025-05-20 14:15:00+00', '2025-05-20 14:15:00+00'),
                (gen_random_uuid(), :demo3_id, :lead3_id, 'privacy_policy',
                 'Acepto la política de privacidad y tratamiento de datos personales',
                 true, '192.168.1.102', '2025-06-05 16:45:00+00', '2025-06-05 16:45:00+00'),
                (gen_random_uuid(), :demo1_id, :lead4_id, 'terms_and_conditions',
                 'Acepto los términos y condiciones del servicio',
                 false, '192.168.1.103', '2025-04-20 09:20:00+00', '2025-04-20 09:20:00+00');
            """
            conn.execute(text(consents_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "lead1_id": lead_ids['juan.perez@email.com'],
                "lead2_id": lead_ids['maria.gomez@email.com'],
                "lead3_id": lead_ids['carlos.rodriguez@email.com'],
                "lead4_id": lead_ids['ana.martinez@email.com']
            })
            conn.commit()
            print("✅ 4 consentimientos creados")
            
            # 13. CREAR CAPTCHA LOGS (4 registros)
            print("\n🤖 Creando logs de captcha...")
            captcha_logs_sql = """
            INSERT INTO captchalogs (id, company_id, lead_id, token, score, success, 
                                    ip_address, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :lead1_id, 
                 'cap_abc123def456', 0.9, true, '192.168.1.100',
                 '2025-05-10 10:29:55+00', '2025-05-10 10:29:55+00'),
                (gen_random_uuid(), :demo2_id, :lead2_id, 
                 'cap_ghi789jkl012', 0.8, true, '192.168.1.101',
                 '2025-05-20 14:14:58+00', '2025-05-20 14:14:58+00'),
                (gen_random_uuid(), :demo3_id, :lead3_id, 
                 'cap_mno345pqr678', 0.95, true, '192.168.1.102',
                 '2025-06-05 16:44:50+00', '2025-06-05 16:44:50+00'),
                (gen_random_uuid(), :demo1_id, :lead4_id, 
                 'cap_stu901vwx234', 0.3, false, '192.168.1.103',
                 '2025-04-20 09:19:45+00', '2025-04-20 09:19:45+00');
            """
            conn.execute(text(captcha_logs_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "lead1_id": lead_ids['juan.perez@email.com'],
                "lead2_id": lead_ids['maria.gomez@email.com'],
                "lead3_id": lead_ids['carlos.rodriguez@email.com'],
                "lead4_id": lead_ids['ana.martinez@email.com']
            })
            conn.commit()
            print("✅ 4 logs de captcha creados")
            
            # 14. CREAR EMAIL TEMPLATES (4 registros)
            print("\n📧 Creando plantillas de email...")
            email_templates_sql = """
            INSERT INTO emailtemplates (id, company_id, campaign_id, name, subject, 
                                       html_body, text_body, is_active, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :campaign1_id, 'Bienvenida Producto',
                 '¡Bienvenido a Lanzamiento Producto 2025!',
                 '<h1>Gracias por tu interés</h1><p>Te contactaremos pronto.</p>',
                 'Gracias por tu interés. Te contactaremos pronto.',
                 true, '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, :campaign2_id, 'Confirmación Black Friday',
                 'Tu código de descuento Black Friday',
                 '<h1>¡Tu código: BF2025!</h1><p>Disfruta 40% de descuento.</p>',
                 'Tu código: BF2025. Disfruta 40% de descuento.',
                 true, '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, :campaign3_id, 'Confirmación Webinar',
                 'Confirmación de registro - Webinar Marketing Digital',
                 '<h1>¡Estás registrado!</h1><p>Link del webinar: https://webinar.demo3.com</p>',
                 'Estás registrado. Link: https://webinar.demo3.com',
                 true, '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, :campaign4_id, 'Entrega Ebook',
                 'Tu Ebook de Marketing Digital está listo',
                 '<h1>Descarga tu Ebook</h1><p><a href="https://demo1.slp3.com/ebook.pdf">Descargar</a></p>',
                 'Descarga tu Ebook: https://demo1.slp3.com/ebook.pdf',
                 true, '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
            RETURNING id, name;
            """
            result = conn.execute(text(email_templates_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "campaign1_id": campaign_ids['Lanzamiento Producto 2025'],
                "campaign2_id": campaign_ids['Black Friday Especial'],
                "campaign3_id": campaign_ids['Webinar Marketing Digital'],
                "campaign4_id": campaign_ids['Descarga Ebook Gratis']
            })
            template_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(template_ids)} plantillas de email creadas")
            
            # 15. CREAR EMAIL QUEUE (4 registros)
            print("\n📬 Creando cola de emails...")
            email_queue_sql = """
            INSERT INTO emailqueues (id, company_id, lead_id, template_id, recipient_email,
                                   status, scheduled_at, sent_at, is_active, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :lead1_id, :template1_id, 'juan.perez@email.com',
                 'queued', '2025-05-10 10:31:00+00', NULL,
                 true, '2025-05-10 10:30:05+00', '2025-05-10 10:30:05+00'),
                (gen_random_uuid(), :demo2_id, :lead2_id, :template2_id, 'maria.gomez@email.com',
                 'sent', '2025-05-20 14:16:00+00', '2025-05-20 14:16:10+00',
                 true, '2025-05-20 14:15:05+00', '2025-05-20 14:16:10+00'),
                (gen_random_uuid(), :demo3_id, :lead3_id, :template3_id, 'carlos.rodriguez@email.com',
                 'delivered', '2025-06-05 16:46:00+00', '2025-06-05 16:46:05+00',
                 true, '2025-06-05 16:45:05+00', '2025-06-05 16:46:20+00'),
                (gen_random_uuid(), :demo1_id, :lead4_id, :template4_id, 'ana.martinez@email.com',
                 'failed', '2025-04-20 09:21:00+00', '2025-04-20 09:21:05+00',
                 true, '2025-04-20 09:20:05+00', '2025-04-20 09:21:15+00');
            """
            conn.execute(text(email_queue_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "lead1_id": lead_ids['juan.perez@email.com'],
                "lead2_id": lead_ids['maria.gomez@email.com'],
                "lead3_id": lead_ids['carlos.rodriguez@email.com'],
                "lead4_id": lead_ids['ana.martinez@email.com'],
                "template1_id": template_ids['Bienvenida Producto'],
                "template2_id": template_ids['Confirmación Black Friday'],
                "template3_id": template_ids['Confirmación Webinar'],
                "template4_id": template_ids['Entrega Ebook']
            })
            conn.commit()
            print("✅ 4 emails en cola creados")
            
            # 16. CREAR EMAIL SENDS (4 registros)
            print("\n📨 Creando envíos de email...")
            email_sends_sql = """
            INSERT INTO emailsends (id, company_id, lead_id, template_id, recipient_email,
                                   status, sent_at, opened_at, clicked_at, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :lead1_id, :template1_id, 'juan.perez@email.com',
                 'sent', '2025-05-10 10:31:10+00', NULL, NULL,
                 '2025-05-10 10:31:10+00', '2025-05-10 10:31:10+00'),
                (gen_random_uuid(), :demo2_id, :lead2_id, :template2_id, 'maria.gomez@email.com',
                 'opened', '2025-05-20 14:16:10+00', '2025-05-20 15:30:00+00', NULL,
                 '2025-05-20 14:16:10+00', '2025-05-20 15:30:00+00'),
                (gen_random_uuid(), :demo3_id, :lead3_id, :template3_id, 'carlos.rodriguez@email.com',
                 'clicked', '2025-06-05 16:46:05+00', '2025-06-05 17:00:00+00', '2025-06-05 17:05:00+00',
                 '2025-06-05 16:46:05+00', '2025-06-05 17:05:00+00'),
                (gen_random_uuid(), :demo1_id, :lead4_id, :template4_id, 'ana.martinez@email.com',
                 'bounced', '2025-04-20 09:21:05+00', NULL, NULL,
                 '2025-04-20 09:21:05+00', '2025-04-20 09:21:15+00');
            """
            conn.execute(text(email_sends_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "lead1_id": lead_ids['juan.perez@email.com'],
                "lead2_id": lead_ids['maria.gomez@email.com'],
                "lead3_id": lead_ids['carlos.rodriguez@email.com'],
                "lead4_id": lead_ids['ana.martinez@email.com'],
                "template1_id": template_ids['Bienvenida Producto'],
                "template2_id": template_ids['Confirmación Black Friday'],
                "template3_id": template_ids['Confirmación Webinar'],
                "template4_id": template_ids['Entrega Ebook']
            })
            conn.commit()
            print("✅ 4 envíos de email creados")
            
            # 17. CREAR METRICS DAILY (4 registros)
            print("\n📊 Creando métricas diarias...")
            metrics_sql = """
            INSERT INTO metricsdaily (id, company_id, campaign_id, landing_id, metric_date,
                                     views, unique_visitors, form_submissions, conversion_rate,
                                     created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :campaign1_id, :landing1_id, '2025-05-10',
                 250, 180, 12, 6.67,
                 '2025-05-11 00:00:00+00', '2025-05-11 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, :campaign2_id, :landing2_id, '2025-05-20',
                 480, 320, 28, 8.75,
                 '2025-05-21 00:00:00+00', '2025-05-21 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, :campaign3_id, :landing3_id, '2025-06-05',
                 180, 120, 15, 12.5,
                 '2025-06-06 00:00:00+00', '2025-06-06 00:00:00+00'),
                (gen_random_uuid(), :demo1_id, :campaign4_id, :landing4_id, '2025-04-20',
                 380, 280, 22, 7.86,
                 '2025-04-21 00:00:00+00', '2025-04-21 00:00:00+00');
            """
            conn.execute(text(metrics_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "campaign1_id": campaign_ids['Lanzamiento Producto 2025'],
                "campaign2_id": campaign_ids['Black Friday Especial'],
                "campaign3_id": campaign_ids['Webinar Marketing Digital'],
                "campaign4_id": campaign_ids['Descarga Ebook Gratis'],
                "landing1_id": landing_ids['Landing Producto 2025'],
                "landing2_id": landing_ids['Landing Black Friday'],
                "landing3_id": landing_ids['Landing Webinar'],
                "landing4_id": landing_ids['Landing Ebook']
            })
            conn.commit()
            print("✅ 4 métricas diarias creadas")
            
            # 18. CREAR EXPORT JOBS (4 registros)
            print("\n💾 Creando trabajos de exportación...")
            export_jobs_sql = """
            INSERT INTO exportjobs (id, company_id, campaign_id, created_by_user_id, 
                                   export_type, status, file_path, filters,
                                   started_at, completed_at, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :campaign1_id, :user1_id,
                 'leads_csv', 'completed', '/exports/demo1/leads_20250510.csv',
                 '{"date_from": "2025-05-01", "date_to": "2025-05-10"}'::jsonb,
                 '2025-05-10 11:00:00+00', '2025-05-10 11:00:15+00',
                 '2025-05-10 11:00:00+00', '2025-05-10 11:00:15+00'),
                (gen_random_uuid(), :demo2_id, :campaign2_id, :user2_id,
                 'leads_csv', 'running', NULL,
                 '{"status": "all"}'::jsonb,
                 '2025-05-20 15:00:00+00', NULL,
                 '2025-05-20 15:00:00+00', '2025-05-20 15:00:00+00'),
                (gen_random_uuid(), :demo3_id, :campaign3_id, :user3_id,
                 'metrics_csv', 'completed', '/exports/demo3/metrics_20250605.csv',
                 '{"metric_type": "daily", "date_from": "2025-06-01"}'::jsonb,
                 '2025-06-05 18:00:00+00', '2025-06-05 18:00:10+00',
                 '2025-06-05 18:00:00+00', '2025-06-05 18:00:10+00'),
                (gen_random_uuid(), :demo1_id, :campaign4_id, :user1_id,
                 'leads_csv', 'failed', NULL,
                 '{"invalid_filter": true}'::jsonb,
                 '2025-04-20 10:00:00+00', '2025-04-20 10:00:05+00',
                 '2025-04-20 10:00:00+00', '2025-04-20 10:00:05+00');
            """
            conn.execute(text(export_jobs_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "campaign1_id": campaign_ids['Lanzamiento Producto 2025'],
                "campaign2_id": campaign_ids['Black Friday Especial'],
                "campaign3_id": campaign_ids['Webinar Marketing Digital'],
                "campaign4_id": campaign_ids['Descarga Ebook Gratis'],
                "user1_id": user_ids['admin@demo1.com'],
                "user2_id": user_ids['manager@demo2.com'],
                "user3_id": user_ids['viewer@demo3.com']
            })
            conn.commit()
            print("✅ 4 trabajos de exportación creados")
            
            # 19. CREAR AUDIT LOGS (4 registros)
            print("\n📝 Creando logs de auditoría...")
            audit_logs_sql = """
            INSERT INTO auditlogs (id, company_id, user_id, action, entity_type, 
                                  entity_id, changes, ip_address, user_agent,
                                  created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :user1_id, 'create', 'campaign',
                 :campaign1_id::text, '{"name": "Lanzamiento Producto 2025", "status": "active"}'::jsonb,
                 '192.168.1.50', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
                 '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
                (gen_random_uuid(), :demo2_id, :user2_id, 'update', 'campaign',
                 :campaign2_id::text, '{"status": {"old": "draft", "new": "active"}}'::jsonb,
                 '192.168.1.51', 'Mozilla/5.0 (Macintosh; Intel Mac OS X)',
                 '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
                (gen_random_uuid(), :demo3_id, :user3_id, 'read', 'metrics',
                 :campaign3_id::text, '{"report_type": "daily", "date": "2025-06-05"}'::jsonb,
                 '192.168.1.52', 'Mozilla/5.0 (iPhone; CPU iPhone OS)',
                 '2025-06-05 18:00:00+00', '2025-06-05 18:00:00+00'),
                (gen_random_uuid(), :demo1_id, :user1_id, 'delete', 'lead',
                 :lead4_id::text, '{"reason": "duplicate", "original_lead_id": "uuid123"}'::jsonb,
                 '192.168.1.50', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
                 '2025-04-20 10:00:00+00', '2025-04-20 10:00:00+00');
            """
            conn.execute(text(audit_logs_sql), {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3'],
                "user1_id": user_ids['admin@demo1.com'],
                "user2_id": user_ids['manager@demo2.com'],
                "user3_id": user_ids['viewer@demo3.com'],
                "campaign1_id": campaign_ids['Lanzamiento Producto 2025'],
                "campaign2_id": campaign_ids['Black Friday Especial'],
                "campaign3_id": campaign_ids['Webinar Marketing Digital'],
                "lead4_id": lead_ids['ana.martinez@email.com']
            })
            conn.commit()
            print("✅ 4 logs de auditoría creados")
            
        print("\n" + "="*80)
        print("🎉 ¡DATOS SEMILLA CREADOS EXITOSAMENTE!")
        print("="*80)
        print("\n📊 Resumen:")
        print(f"  • Empresas: 4")
        print(f"  • Roles: 6 (según diseño oficial)")
        print(f"  • Usuarios: 4")
        print(f"  • Campañas: 4")
        print(f"  • Landings: 4")
        print(f"  • Assets: 4")
        print(f"  • Landing-Assets: 4")
        print(f"  • Landing Fields: 4")
        print(f"  • Leads: 4")
        print(f"  • Lead Events: 4")
        print(f"  • Consentimientos: 4")
        print(f"  • Captcha Logs: 4")
        print(f"  • Email Templates: 4")
        print(f"  • Email Queue: 4")
        print(f"  • Email Sends: 4")
        print(f"  • Metrics Daily: 4")
        print(f"  • Export Jobs: 4")
        print(f"  • Audit Logs: 4")
        print("\n👥 Roles creados (diseño oficial):")
        print("  • sys_admin - Administrador del Sistema")
        print("  • company_admin - Administrador de Empresa")
        print("  • campaign_manager - Gestor de Campañas")
        print("  • data_viewer - Visualizador de Datos")
        print("  • designer - Diseñador")
        print("  • lead_follower - Seguidor de Leads")
        print("\n🔑 Credenciales de usuarios:")
        print("  • admin@slp3.com / admin123 (sys_admin)")
        print("  • admin@demo1.com / demo123 (company_admin)")
        print("  • manager@demo2.com / demo123 (campaign_manager)")
        print("  • viewer@demo3.com / demo123 (data_viewer)")
        print("="*80)
        
        return True
        
    except Exception as e:
        print(f"❌ Error creando datos semilla: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 Iniciando creación de datos semilla SLP3-K2...")
    print("="*80)
    create_seed_data()
    print("\n🎉 Proceso completado!")

