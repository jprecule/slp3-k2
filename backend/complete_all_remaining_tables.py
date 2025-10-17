#!/usr/bin/env python3
"""
Script para completar las 15 tablas restantes con 4 registros cada una
SLP3-K2 - Sistema de Landing Pages
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta
import json

def complete_all_remaining_tables():
    """Completar las 15 tablas restantes con 4 registros cada una"""
    
    # Conexión a la base de datos
    conn_str = "postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2"
    engine = create_engine(conn_str)
    
    with engine.connect() as conn:
        print("🚀 Iniciando carga de datos para 15 tablas restantes...")
        
        # Obtener IDs necesarios para las relaciones
        print("📋 Obteniendo IDs de referencia...")
        
        # Companies
        companies = conn.execute(text("SELECT id, slug FROM companies ORDER BY created_at")).fetchall()
        demo1_id = companies[1].id  # Empresa Demo 1
        demo2_id = companies[2].id  # Empresa Demo 2
        demo3_id = companies[3].id  # Empresa Demo 3
        
        # Roles
        roles = conn.execute(text("SELECT id, slug FROM roles ORDER BY created_at")).fetchall()
        sys_admin_role = roles[0].id
        company_admin_role = roles[1].id
        campaign_manager_role = roles[2].id
        data_viewer_role = roles[3].id
        
        # Users
        users = conn.execute(text("SELECT id, company_id FROM users ORDER BY created_at")).fetchall()
        user1_id = users[0].id
        user2_id = users[1].id
        user3_id = users[2].id
        user4_id = users[3].id
        
        print(f"✅ IDs obtenidos: {len(companies)} companies, {len(roles)} roles, {len(users)} users")
        
        # 1. CAMPAIGNS (4 registros)
        print("\n🎯 1. Creando Campaigns...")
        campaigns_sql = """
        INSERT INTO campaigns (id, company_id, name, slug, status, starts_on, ends_on, 
                             campaign_metadata, created_at, updated_at)
        VALUES
            (gen_random_uuid(), :demo1_id, 'Lanzamiento Producto 2025', 'lanzamiento-2025', 
             'active', '2025-06-01', '2025-12-31', 
             '{"objective": "lead_generation", "budget": 50000, "target_leads": 1000}'::jsonb,
             '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
            (gen_random_uuid(), :demo2_id, 'Black Friday Especial', 'black-friday-2025', 
             'draft', '2025-11-25', '2025-11-29', 
             '{"objective": "sales", "discount": 40, "target_conversion": 15}'::jsonb,
             '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
            (gen_random_uuid(), :demo3_id, 'Webinar Marketing Digital', 'webinar-marketing', 
             'active', '2025-07-01', '2025-07-31', 
             '{"objective": "event_registration", "capacity": 100, "platform": "zoom"}'::jsonb,
             '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
            (gen_random_uuid(), :demo1_id, 'Descarga Ebook Gratis', 'ebook-gratis', 
             'paused', '2025-05-01', '2025-08-31', 
             '{"objective": "lead_generation", "asset": "ebook_marketing_digital.pdf"}'::jsonb,
             '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
        RETURNING id, name;
        """
        
        campaigns_result = conn.execute(text(campaigns_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id
        }).fetchall()
        
        campaign1_id = campaigns_result[0].id
        campaign2_id = campaigns_result[1].id
        campaign3_id = campaigns_result[2].id
        campaign4_id = campaigns_result[3].id
        
        print(f"✅ Campaigns creadas: {len(campaigns_result)} registros")
        
        # 2. LANDINGS (4 registros)
        print("\n🌐 2. Creando Landings...")
        landings_sql = """
        INSERT INTO landings (id, company_id, campaign_id, name, slug, status, 
                            seo_title, seo_description, og_title, og_description, og_image, 
                            created_at, updated_at)
        VALUES
            (gen_random_uuid(), :demo1_id, :campaign1_id, 'Landing Producto Principal', 'producto-principal',
             'active', 'Descubre Nuestro Nuevo Producto 2025', 
             'La innovación que estabas esperando. Únete a miles de usuarios satisfechos.',
             'Descubre Nuestro Nuevo Producto 2025', 
             'La innovación que estabas esperando. Únete a miles de usuarios satisfechos.',
             'https://demo1.slp3.com/images/og-producto.jpg',
             '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
            (gen_random_uuid(), :demo2_id, :campaign2_id, 'Landing Black Friday', 'black-friday',
             'active', 'Black Friday 2025 - Descuentos Increíbles', 
             'Aprovecha los mejores descuentos del año. Ofertas limitadas por tiempo.',
             'Black Friday 2025 - Descuentos Increíbles', 
             'Aprovecha los mejores descuentos del año. Ofertas limitadas por tiempo.',
             'https://demo2.slp3.com/images/og-blackfriday.jpg',
             '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
            (gen_random_uuid(), :demo3_id, :campaign3_id, 'Landing Webinar', 'webinar',
             'active', 'Webinar: Marketing Digital Efectivo', 
             'Aprende las mejores estrategias de marketing digital con expertos.',
             'Webinar: Marketing Digital Efectivo', 
             'Aprende las mejores estrategias de marketing digital con expertos.',
             'https://demo3.slp3.com/images/og-webinar.jpg',
             '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
            (gen_random_uuid(), :demo1_id, :campaign4_id, 'Landing Ebook', 'ebook',
             'active', 'Descarga Gratis: Guía de Marketing Digital', 
             'La guía completa para dominar el marketing digital en 2025.',
             'Descarga Gratis: Guía de Marketing Digital', 
             'La guía completa para dominar el marketing digital en 2025.',
             'https://demo1.slp3.com/images/og-ebook.jpg',
             '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
        RETURNING id, name;
        """
        
        landings_result = conn.execute(text(landings_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id,
            'campaign1_id': campaign1_id, 'campaign2_id': campaign2_id, 
            'campaign3_id': campaign3_id, 'campaign4_id': campaign4_id
        }).fetchall()
        
        landing1_id = landings_result[0].id
        landing2_id = landings_result[1].id
        landing3_id = landings_result[2].id
        landing4_id = landings_result[3].id
        
        print(f"✅ Landings creadas: {len(landings_result)} registros")
        
        # 3. ASSETS (4 registros)
        print("\n🖼️ 3. Creando Assets...")
        assets_sql = """
        INSERT INTO assets (id, company_id, name, file_type, file_path, file_size, mime_type,
                          created_at, updated_at)
        VALUES
            (gen_random_uuid(), :demo1_id, 'Banner Principal Producto', 'banner',
             '/assets/banners/banner-producto-principal.jpg', 245678, 'image/jpeg',
             '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
            (gen_random_uuid(), :demo2_id, 'Logo Black Friday', 'logo',
             '/assets/logos/logo-blackfriday.png', 45678, 'image/png',
             '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
            (gen_random_uuid(), :demo3_id, 'Ebook Marketing Digital', 'ebook',
             '/assets/ebooks/ebook-marketing-digital.pdf', 2048576, 'application/pdf',
             '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
            (gen_random_uuid(), :demo1_id, 'Favicon Sistema', 'favicon',
             '/assets/favicons/favicon-32x32.png', 1234, 'image/png',
             '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
        RETURNING id, name;
        """
        
        assets_result = conn.execute(text(assets_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id
        }).fetchall()
        
        asset1_id = assets_result[0].id
        asset2_id = assets_result[1].id
        asset3_id = assets_result[2].id
        asset4_id = assets_result[3].id
        
        print(f"✅ Assets creados: {len(assets_result)} registros")
        
        # 4. LANDING ASSETS (4 registros)
        print("\n🔗 4. Creando Landing Assets...")
        landing_assets_sql = """
        INSERT INTO landingassets (id, landing_id, asset_id, asset_type, position, created_at, updated_at)
        VALUES
            (gen_random_uuid(), :landing1_id, :asset1_id, 'banner', 1, '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
            (gen_random_uuid(), :landing2_id, :asset2_id, 'logo', 1, '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
            (gen_random_uuid(), :landing3_id, :asset3_id, 'ebook', 2, '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
            (gen_random_uuid(), :landing4_id, :asset4_id, 'favicon', 3, '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
        RETURNING id;
        """
        
        landing_assets_result = conn.execute(text(landing_assets_sql), {
            'landing1_id': landing1_id, 'landing2_id': landing2_id,
            'landing3_id': landing3_id, 'landing4_id': landing4_id,
            'asset1_id': asset1_id, 'asset2_id': asset2_id,
            'asset3_id': asset3_id, 'asset4_id': asset4_id
        }).fetchall()
        
        print(f"✅ Landing Assets creados: {len(landing_assets_result)} registros")
        
        # 5. LANDING FIELDS (4 registros)
        print("\n📝 5. Creando Landing Fields...")
        landing_fields_sql = """
        INSERT INTO landingfields (id, landing_id, field_name, field_type, field_label, 
                                 is_required, field_options, validation_rules, position, 
                                 created_at, updated_at)
        VALUES
            (gen_random_uuid(), :landing1_id, 'email', 'email', 'Email',
             true, '{"placeholder": "tu@email.com"}'::jsonb, 
             '{"pattern": "^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\\\.[a-zA-Z]{2,}$"}'::jsonb, 1,
             '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
            (gen_random_uuid(), :landing2_id, 'first_name', 'text', 'Nombre',
             true, '{"placeholder": "Tu nombre"}'::jsonb, 
             '{"min_length": 2, "max_length": 50}'::jsonb, 2,
             '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
            (gen_random_uuid(), :landing3_id, 'phone', 'phone', 'Teléfono',
             false, '{"placeholder": "+34 600 000 000"}'::jsonb, 
             '{"pattern": "^\\\\+?[1-9]\\\\d{1,14}$"}'::jsonb, 3,
             '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
            (gen_random_uuid(), :landing4_id, 'company', 'text', 'Empresa',
             false, '{"placeholder": "Tu empresa"}'::jsonb, 
             '{"min_length": 2, "max_length": 100}'::jsonb, 4,
             '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
        RETURNING id;
        """
        
        landing_fields_result = conn.execute(text(landing_fields_sql), {
            'landing1_id': landing1_id, 'landing2_id': landing2_id,
            'landing3_id': landing3_id, 'landing4_id': landing4_id
        }).fetchall()
        
        print(f"✅ Landing Fields creados: {len(landing_fields_result)} registros")
        
        # 6. LEADS (4 registros)
        print("\n👥 6. Creando Leads...")
        leads_sql = """
        INSERT INTO leads (id, company_id, campaign_id, landing_id, email, first_name, last_name,
                          phone, captured_data, ip_address, user_agent, created_at, updated_at)
        VALUES
            (gen_random_uuid(), :demo1_id, :campaign1_id, :landing1_id, 
             'juan.perez@email.com', 'Juan', 'Pérez', '+34 600 123 456', 
             '{"utm_source": "google", "utm_medium": "cpc", "utm_campaign": "lanzamiento-2025", "status": "new"}'::jsonb,
             '192.168.1.100', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
             '2025-05-10 10:30:00+00', '2025-05-10 10:30:00+00'),
            (gen_random_uuid(), :demo2_id, :campaign2_id, :landing2_id, 
             'maria.garcia@empresa.com', 'María', 'García', '+34 600 234 567', 
             '{"utm_source": "facebook", "utm_medium": "social", "utm_campaign": "black-friday-2025", "status": "contacted"}'::jsonb,
             '192.168.1.101', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
             '2025-05-20 14:15:00+00', '2025-05-20 14:15:00+00'),
            (gen_random_uuid(), :demo3_id, :campaign3_id, :landing3_id, 
             'carlos.lopez@startup.es', 'Carlos', 'López', '+34 600 345 678', 
             '{"utm_source": "linkedin", "utm_medium": "social", "utm_campaign": "webinar-marketing", "status": "qualified"}'::jsonb,
             '192.168.1.102', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
             '2025-06-05 16:45:00+00', '2025-06-05 16:45:00+00'),
            (gen_random_uuid(), :demo1_id, :campaign4_id, :landing4_id, 
             'ana.martinez@consultora.com', 'Ana', 'Martínez', '+34 600 456 789', 
             '{"utm_source": "email", "utm_medium": "newsletter", "utm_campaign": "ebook-gratis", "status": "converted"}'::jsonb,
             '192.168.1.103', 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_7_1 like Mac OS X)',
             '2025-04-20 09:20:00+00', '2025-04-20 09:20:00+00')
        RETURNING id, email;
        """
        
        leads_result = conn.execute(text(leads_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id,
            'campaign1_id': campaign1_id, 'campaign2_id': campaign2_id,
            'campaign3_id': campaign3_id, 'campaign4_id': campaign4_id,
            'landing1_id': landing1_id, 'landing2_id': landing2_id,
            'landing3_id': landing3_id, 'landing4_id': landing4_id
        }).fetchall()
        
        lead1_id = leads_result[0].id
        lead2_id = leads_result[1].id
        lead3_id = leads_result[2].id
        lead4_id = leads_result[3].id
        
        print(f"✅ Leads creados: {len(leads_result)} registros")
        
        # 7. LEAD EVENTS (4 registros)
        print("\n📊 7. Creando Lead Events...")
        lead_events_sql = """
        INSERT INTO leadevents (id, lead_id, event_type, event_data, ip_address, user_agent, created_at)
        VALUES
            (gen_random_uuid(), :lead1_id, 'new', 
             '{"source": "landing_page", "campaign": "lanzamiento-2025"}'::jsonb,
             '192.168.1.100', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
             '2025-05-10 10:30:00+00'),
            (gen_random_uuid(), :lead2_id, 'emailed', 
             '{"template": "welcome", "sent_at": "2025-05-20 14:20:00"}'::jsonb,
             '192.168.1.101', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
             '2025-05-20 14:20:00+00'),
            (gen_random_uuid(), :lead3_id, 'delivered', 
             '{"email_provider": "sendgrid", "delivery_id": "del_123456"}'::jsonb,
             '192.168.1.102', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36',
             '2025-06-05 16:50:00+00'),
            (gen_random_uuid(), :lead4_id, 'opened', 
             '{"opened_at": "2025-04-20 09:25:00", "ip": "192.168.1.103"}'::jsonb,
             '192.168.1.103', 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_7_1 like Mac OS X)',
             '2025-04-20 09:25:00+00')
        RETURNING id;
        """
        
        lead_events_result = conn.execute(text(lead_events_sql), {
            'lead1_id': lead1_id, 'lead2_id': lead2_id, 'lead3_id': lead3_id, 'lead4_id': lead4_id
        }).fetchall()
        
        print(f"✅ Lead Events creados: {len(lead_events_result)} registros")
        
        # 8. CONSENTS (4 registros)
        print("\n✅ 8. Creando Consents...")
        consents_sql = """
        INSERT INTO consents (id, lead_id, consent_type, granted, consent_text, ip_address, created_at)
        VALUES
            (gen_random_uuid(), :lead1_id, 'privacy_policy', true, 
             'He leído y acepto la política de privacidad', '192.168.1.100', 
             '2025-05-10 10:30:00+00'),
            (gen_random_uuid(), :lead2_id, 'marketing_opt_in', true, 
             'Acepto recibir comunicaciones comerciales', '192.168.1.101', 
             '2025-05-20 14:15:00+00'),
            (gen_random_uuid(), :lead3_id, 'privacy_policy', true, 
             'He leído y acepto la política de privacidad', '192.168.1.102', 
             '2025-06-05 16:45:00+00'),
            (gen_random_uuid(), :lead4_id, 'marketing_opt_in', false, 
             'No deseo recibir comunicaciones comerciales', '192.168.1.103', 
             '2025-04-20 09:20:00+00')
        RETURNING id;
        """
        
        consents_result = conn.execute(text(consents_sql), {
            'lead1_id': lead1_id, 'lead2_id': lead2_id, 'lead3_id': lead3_id, 'lead4_id': lead4_id
        }).fetchall()
        
        print(f"✅ Consents creados: {len(consents_result)} registros")
        
        # 9. CAPTCHA LOGS (4 registros)
        print("\n🤖 9. Creando Captcha Logs...")
        captcha_logs_sql = """
        INSERT INTO captchalogs (id, lead_id, challenge_type, success, score, error_message, ip_address, created_at)
        VALUES
            (gen_random_uuid(), :lead1_id, 'recaptcha_v2', true, 0.9, null, '192.168.1.100',
             '2025-05-10 10:29:55+00'),
            (gen_random_uuid(), :lead2_id, 'recaptcha_v3', true, 0.8, null, '192.168.1.101',
             '2025-05-20 14:14:58+00'),
            (gen_random_uuid(), :lead3_id, 'hcaptcha', true, 0.95, null, '192.168.1.102',
             '2025-06-05 16:44:50+00'),
            (gen_random_uuid(), :lead4_id, 'recaptcha_v2', false, 0.3, 'Invalid response', '192.168.1.103',
             '2025-04-20 09:19:45+00')
        RETURNING id;
        """
        
        captcha_logs_result = conn.execute(text(captcha_logs_sql), {
            'lead1_id': lead1_id, 'lead2_id': lead2_id, 'lead3_id': lead3_id, 'lead4_id': lead4_id
        }).fetchall()
        
        print(f"✅ Captcha Logs creados: {len(captcha_logs_result)} registros")
        
        # 10. EMAIL TEMPLATES (4 registros)
        print("\n📧 10. Creando Email Templates...")
        email_templates_sql = """
        INSERT INTO emailtemplates (id, company_id, name, slug, subject, 
                                  html_content, text_content, template_variables, is_active, created_at, updated_at)
        VALUES
            (gen_random_uuid(), :demo1_id, 'Bienvenida Producto', 'bienvenida-producto',
             '¡Bienvenido! Tu producto está listo',
             '<h1>¡Bienvenido!</h1><p>Gracias por tu interés en nuestro producto.</p>',
             '¡Bienvenido! Gracias por tu interés en nuestro producto.',
             '{"name": "string", "product": "string"}'::jsonb, true,
             '2025-05-01 00:00:00+00', '2025-05-01 00:00:00+00'),
            (gen_random_uuid(), :demo2_id, 'Confirmación Black Friday', 'confirmacion-blackfriday',
             'Tu descuento Black Friday está confirmado',
             '<h1>¡Descuento Confirmado!</h1><p>Tu código de descuento es: BLACK40</p>',
             '¡Descuento Confirmado! Tu código de descuento es: BLACK40',
             '{"discount_code": "string", "expiry_date": "string"}'::jsonb, true,
             '2025-05-15 00:00:00+00', '2025-05-15 00:00:00+00'),
            (gen_random_uuid(), :demo3_id, 'Recordatorio Webinar', 'recordatorio-webinar',
             'Recordatorio: Webinar Marketing Digital',
             '<h1>Recordatorio</h1><p>Tu webinar comienza en 1 hora.</p>',
             'Recordatorio: Tu webinar comienza en 1 hora.',
             '{"webinar_time": "string", "zoom_link": "string"}'::jsonb, true,
             '2025-06-01 00:00:00+00', '2025-06-01 00:00:00+00'),
            (gen_random_uuid(), :demo1_id, 'Entrega Ebook', 'entrega-ebook',
             'Tu ebook está listo para descargar',
             '<h1>¡Tu ebook está listo!</h1><p>Descarga tu guía de marketing digital.</p>',
             '¡Tu ebook está listo! Descarga tu guía de marketing digital.',
             '{"download_link": "string", "ebook_title": "string"}'::jsonb, true,
             '2025-04-15 00:00:00+00', '2025-04-15 00:00:00+00')
        RETURNING id, name;
        """
        
        email_templates_result = conn.execute(text(email_templates_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id
        }).fetchall()
        
        template1_id = email_templates_result[0].id
        template2_id = email_templates_result[1].id
        template3_id = email_templates_result[2].id
        template4_id = email_templates_result[3].id
        
        print(f"✅ Email Templates creados: {len(email_templates_result)} registros")
        
        # 11. EMAIL QUEUE (4 registros)
        print("\n📬 11. Creando Email Queue...")
        email_queue_sql = """
        INSERT INTO emailqueues (id, company_id, template_id, to_email, to_name, subject,
                               html_content, text_content, template_variables, status, 
                               scheduled_at, sent_at, created_at, updated_at)
        VALUES
            (gen_random_uuid(), :demo1_id, :template1_id, 'juan.perez@email.com', 'Juan Pérez',
             '¡Bienvenido! Tu producto está listo',
             '<h1>¡Bienvenido Juan!</h1><p>Gracias por tu interés en nuestro producto.</p>',
             '¡Bienvenido Juan! Gracias por tu interés en nuestro producto.',
             '{"name": "Juan", "product": "Producto Principal"}'::jsonb, 'sent',
             '2025-05-10 10:35:00+00', '2025-05-10 10:35:00+00',
             '2025-05-10 10:35:00+00', '2025-05-10 10:35:00+00'),
            (gen_random_uuid(), :demo2_id, :template2_id, 'maria.garcia@empresa.com', 'María García',
             'Tu descuento Black Friday está confirmado',
             '<h1>¡Descuento Confirmado María!</h1><p>Tu código de descuento es: BLACK40</p>',
             '¡Descuento Confirmado María! Tu código de descuento es: BLACK40',
             '{"discount_code": "BLACK40", "expiry_date": "2025-11-29"}'::jsonb, 'delivered',
             '2025-05-20 14:20:00+00', '2025-05-20 14:20:00+00',
             '2025-05-20 14:20:00+00', '2025-05-20 14:20:00+00'),
            (gen_random_uuid(), :demo3_id, :template3_id, 'carlos.lopez@startup.es', 'Carlos López',
             'Recordatorio: Webinar Marketing Digital',
             '<h1>Recordatorio Carlos</h1><p>Tu webinar comienza en 1 hora.</p>',
             'Recordatorio Carlos: Tu webinar comienza en 1 hora.',
             '{"webinar_time": "16:00", "zoom_link": "https://zoom.us/j/123456789"}'::jsonb, 'queued',
             '2025-06-05 16:50:00+00', null,
             '2025-06-05 16:50:00+00', '2025-06-05 16:50:00+00'),
            (gen_random_uuid(), :demo1_id, :template4_id, 'ana.martinez@consultora.com', 'Ana Martínez',
             'Tu ebook está listo para descargar',
             '<h1>¡Tu ebook está listo Ana!</h1><p>Descarga tu guía de marketing digital.</p>',
             '¡Tu ebook está listo Ana! Descarga tu guía de marketing digital.',
             '{"download_link": "https://demo1.com/ebook.pdf", "ebook_title": "Guía Marketing Digital"}'::jsonb, 'opened',
             '2025-04-20 09:25:00+00', '2025-04-20 09:25:00+00',
             '2025-04-20 09:25:00+00', '2025-04-20 09:25:00+00')
        RETURNING id;
        """
        
        email_queue_result = conn.execute(text(email_queue_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id,
            'template1_id': template1_id, 'template2_id': template2_id,
            'template3_id': template3_id, 'template4_id': template4_id
        }).fetchall()
        
        print(f"✅ Email Queue creados: {len(email_queue_result)} registros")
        
        # 12. EMAIL SENDS (4 registros)
        print("\n📤 12. Creando Email Sends...")
        email_sends_sql = """
        INSERT INTO emailsends (id, queue_id, lead_id, campaign_id, provider, provider_message_id,
                              status, delivery_data, sent_at, delivered_at, error_message)
        VALUES
            (gen_random_uuid(), :queue1_id, :lead1_id, :campaign1_id, 'sendgrid', 'sg_123456789',
             'delivered', '{"opened": false, "clicked": false}'::jsonb, '2025-05-10 10:35:00+00',
             '2025-05-10 10:35:05+00', null),
            (gen_random_uuid(), :queue2_id, :lead2_id, :campaign2_id, 'mailgun', 'mg_987654321',
             'delivered', '{"opened": true, "clicked": false}'::jsonb, '2025-05-20 14:20:00+00',
             '2025-05-20 14:20:05+00', null),
            (gen_random_uuid(), :queue3_id, :lead3_id, :campaign3_id, 'sendgrid', 'sg_456789123',
             'sent', '{"opened": false, "clicked": false}'::jsonb, '2025-06-05 16:50:00+00',
             null, null),
            (gen_random_uuid(), :queue4_id, :lead4_id, :campaign4_id, 'mailgun', 'mg_789123456',
             'delivered', '{"opened": true, "clicked": true}'::jsonb, '2025-04-20 09:25:00+00',
             '2025-04-20 09:25:05+00', null)
        RETURNING id;
        """
        
        queue1_id = email_queue_result[0].id
        queue2_id = email_queue_result[1].id
        queue3_id = email_queue_result[2].id
        queue4_id = email_queue_result[3].id
        
        email_sends_result = conn.execute(text(email_sends_sql), {
            'queue1_id': queue1_id, 'queue2_id': queue2_id, 'queue3_id': queue3_id, 'queue4_id': queue4_id,
            'lead1_id': lead1_id, 'lead2_id': lead2_id, 'lead3_id': lead3_id, 'lead4_id': lead4_id,
            'campaign1_id': campaign1_id, 'campaign2_id': campaign2_id,
            'campaign3_id': campaign3_id, 'campaign4_id': campaign4_id
        }).fetchall()
        
        print(f"✅ Email Sends creados: {len(email_sends_result)} registros")
        
        # 13. METRICS DAILY (4 registros)
        print("\n📈 13. Creando Metrics Daily...")
        metrics_daily_sql = """
        INSERT INTO metricsdaily (id, company_id, campaign_id, landing_id, metric_date, 
                                metric_type, metric_value, additional_data, created_at, updated_at)
        VALUES
            (gen_random_uuid(), :demo1_id, :campaign1_id, :landing1_id, '2025-05-10', 
             'leads', 1, '{"source": "landing_page"}'::jsonb, '2025-05-11 00:00:00+00', '2025-05-11 00:00:00+00'),
            (gen_random_uuid(), :demo2_id, :campaign2_id, :landing2_id, '2025-05-20', 
             'conversions', 1, '{"conversion_rate": 100}'::jsonb, '2025-05-21 00:00:00+00', '2025-05-21 00:00:00+00'),
            (gen_random_uuid(), :demo3_id, :campaign3_id, :landing3_id, '2025-06-05', 
             'emails_sent', 1, '{"provider": "sendgrid"}'::jsonb, '2025-06-06 00:00:00+00', '2025-06-06 00:00:00+00'),
            (gen_random_uuid(), :demo1_id, :campaign4_id, :landing4_id, '2025-04-20', 
             'emails_opened', 1, '{"open_rate": 100}'::jsonb, '2025-04-21 00:00:00+00', '2025-04-21 00:00:00+00')
        RETURNING id;
        """
        
        metrics_daily_result = conn.execute(text(metrics_daily_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id,
            'campaign1_id': campaign1_id, 'campaign2_id': campaign2_id,
            'campaign3_id': campaign3_id, 'campaign4_id': campaign4_id,
            'landing1_id': landing1_id, 'landing2_id': landing2_id,
            'landing3_id': landing3_id, 'landing4_id': landing4_id
        }).fetchall()
        
        print(f"✅ Metrics Daily creados: {len(metrics_daily_result)} registros")
        
        # 14. EXPORT JOBS (4 registros)
        print("\n📊 14. Creando Export Jobs...")
        export_jobs_sql = """
        INSERT INTO exportjobs (id, company_id, user_id, job_type, filters, file_format, status, 
                              file_path, total_records, processed_records, error_message, 
                              created_at, updated_at, completed_at)
        VALUES
            (gen_random_uuid(), :demo1_id, :user1_id, 'leads_export', 
             '{"date_from": "2025-05-01", "date_to": "2025-05-31"}'::jsonb, 'csv', 'completed', 
             '/exports/leads_20250510.csv', 1, 1, null, 
             '2025-05-10 11:00:00+00', '2025-05-10 11:05:00+00', '2025-05-10 11:05:00+00'),
            (gen_random_uuid(), :demo2_id, :user2_id, 'campaigns_export', 
             '{"status": "active"}'::jsonb, 'xlsx', 'processing', 
             '/exports/campaigns_20250520.csv', 1, 0, null, 
             '2025-05-20 15:00:00+00', '2025-05-20 15:00:00+00', null),
            (gen_random_uuid(), :demo3_id, :user3_id, 'metrics_export', 
             '{"metric_type": "leads"}'::jsonb, 'json', 'failed', 
             null, 1, 0, 'Error de conexión a la base de datos', 
             '2025-06-05 17:00:00+00', '2025-06-05 17:10:00+00', null),
            (gen_random_uuid(), :demo1_id, :user4_id, 'users_export', 
             '{"role": "company_admin"}'::jsonb, 'csv', 'queued', 
             null, 4, 0, null, 
             '2025-04-20 10:00:00+00', '2025-04-20 10:00:00+00', null)
        RETURNING id;
        """
        
        export_jobs_result = conn.execute(text(export_jobs_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id,
            'user1_id': user1_id, 'user2_id': user2_id, 'user3_id': user3_id, 'user4_id': user4_id
        }).fetchall()
        
        print(f"✅ Export Jobs creados: {len(export_jobs_result)} registros")
        
        # 15. AUDIT LOGS (4 registros)
        print("\n📋 15. Creando Audit Logs...")
        audit_logs_sql = """
        INSERT INTO auditlogs (id, company_id, user_id, entity_type, entity_id, action, 
                             old_values, new_values, ip_address, user_agent, created_at)
        VALUES
            (gen_random_uuid(), :demo1_id, :user1_id, 'campaign', :campaign1_id, 'create',
             null, '{"name": "Lanzamiento Producto 2025", "status": "active"}'::jsonb,
             '192.168.1.100', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
             '2025-05-01 00:00:00+00'),
            (gen_random_uuid(), :demo2_id, :user2_id, 'lead', :lead2_id, 'update',
             '{"status": "new"}'::jsonb, '{"status": "contacted"}'::jsonb,
             '192.168.1.101', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)',
             '2025-05-20 14:15:00+00'),
            (gen_random_uuid(), :demo3_id, :user3_id, 'asset', :asset3_id, 'delete',
             '{"name": "Ebook Marketing Digital", "file_type": "ebook"}'::jsonb, null,
             '192.168.1.102', 'Mozilla/5.0 (X11; Linux x86_64)',
             '2025-06-01 16:45:00+00'),
            (gen_random_uuid(), :demo1_id, :user4_id, 'user', :user4_id, 'login',
             null, '{"login_method": "password", "success": true}'::jsonb,
             '192.168.1.103', 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_7_1)',
             '2025-04-20 09:20:00+00')
        RETURNING id;
        """
        
        audit_logs_result = conn.execute(text(audit_logs_sql), {
            'demo1_id': demo1_id, 'demo2_id': demo2_id, 'demo3_id': demo3_id,
            'user1_id': user1_id, 'user2_id': user2_id, 'user3_id': user3_id, 'user4_id': user4_id,
            'campaign1_id': campaign1_id, 'lead2_id': lead2_id, 'asset3_id': asset3_id
        }).fetchall()
        
        print(f"✅ Audit Logs creados: {len(audit_logs_result)} registros")
        
        # Commit todas las transacciones
        conn.commit()
        print("\n🎉 ¡Todas las 15 tablas completadas exitosamente!")
        
        # Verificación final
        print("\n📊 VERIFICACIÓN FINAL:")
        verification_sql = """
        SELECT 
            'companies' as table_name, COUNT(*) as count FROM companies
        UNION ALL SELECT 'roles', COUNT(*) FROM roles
        UNION ALL SELECT 'users', COUNT(*) FROM users
        UNION ALL SELECT 'campaigns', COUNT(*) FROM campaigns
        UNION ALL SELECT 'landings', COUNT(*) FROM landings
        UNION ALL SELECT 'assets', COUNT(*) FROM assets
        UNION ALL SELECT 'landingassets', COUNT(*) FROM landingassets
        UNION ALL SELECT 'landingfields', COUNT(*) FROM landingfields
        UNION ALL SELECT 'leads', COUNT(*) FROM leads
        UNION ALL SELECT 'leadevents', COUNT(*) FROM leadevents
        UNION ALL SELECT 'consents', COUNT(*) FROM consents
        UNION ALL SELECT 'captchalogs', COUNT(*) FROM captchalogs
        UNION ALL SELECT 'emailtemplates', COUNT(*) FROM emailtemplates
        UNION ALL SELECT 'emailqueues', COUNT(*) FROM emailqueues
        UNION ALL SELECT 'emailsends', COUNT(*) FROM emailsends
        UNION ALL SELECT 'metricsdaily', COUNT(*) FROM metricsdaily
        UNION ALL SELECT 'exportjobs', COUNT(*) FROM exportjobs
        UNION ALL SELECT 'auditlogs', COUNT(*) FROM auditlogs
        ORDER BY table_name;
        """
        
        verification_result = conn.execute(text(verification_sql)).fetchall()
        
        print("Tabla                 | Registros")
        print("---------------------|----------")
        for row in verification_result:
            print(f"{row.table_name:<20} | {row.count:>8}")
        
        print(f"\n✅ Total de tablas procesadas: {len(verification_result)}")
        print("🎯 Objetivo cumplido: 4 registros por tabla (excepto roles: 6)")

if __name__ == "__main__":
    complete_all_remaining_tables()
