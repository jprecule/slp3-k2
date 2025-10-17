#!/usr/bin/env python3
"""Script simplificado para completar datos semilla con estructura real"""

import sys
sys.path.append('/app/src')

from sqlalchemy import create_engine, text

def complete_seed_simple():
    try:
        engine = create_engine("postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2")
        
        print("🌱 Completando datos semilla (estructura simplificada)...\n")
        
        with engine.connect() as conn:
            # Obtener IDs existentes
            companies = {c[1]: c[0] for c in conn.execute(text("SELECT id, name FROM companies")).fetchall()}
            users = {u[1]: u[0] for u in conn.execute(text("SELECT id, email FROM users")).fetchall()}
            
            print(f"📋 Empresas: {list(companies.keys())}")
            print(f"👥 Usuarios: {list(users.keys())}")
            
            # Limpiar tablas dependientes
            print("\n🧹 Limpiando tablas dependientes...")
            conn.execute(text("""
                TRUNCATE TABLE metricsdaily, emailsends, emailqueues, emailtemplates, 
                             captchalogs, consents, leadevents, leads, landingfields, 
                             landingassets, assets, landings, campaigns CASCADE
            """))
            
            # CAMPAÑAS
            print("\n📢 Creando campañas...")
            campaigns = conn.execute(text("""
                INSERT INTO campaigns (id, company_id, name, slug, status, starts_on, ends_on, campaign_metadata, created_at)
                VALUES
                    (gen_random_uuid(), :d1, 'Lanzamiento 2025', 'lanzamiento-2025', 'active', '2025-06-01', '2025-12-31', '{"obj": "leads"}'::jsonb, '2025-05-01'),
                    (gen_random_uuid(), :d2, 'Black Friday', 'black-friday', 'draft', '2025-11-25', '2025-11-29', '{"discount": 40}'::jsonb, '2025-05-15'),
                    (gen_random_uuid(), :d3, 'Webinar Marketing', 'webinar', 'active', '2025-07-01', '2025-07-31', '{"cap": 100}'::jsonb, '2025-06-01'),
                    (gen_random_uuid(), :d1, 'Ebook Gratis', 'ebook', 'paused', '2025-05-01', '2025-08-31', '{}'::jsonb, '2025-04-15')
                RETURNING id, name
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']}).fetchall()
            camp_ids = {c[1]: c[0] for c in campaigns}
            print(f"✅ {len(campaigns)} campañas creadas")
            
            # LANDINGS (estructura real)
            print("\n🌐 Creando landings...")
            landings = conn.execute(text("""
                INSERT INTO landings (id, company_id, campaign_id, name, slug, status, seo_title, seo_description, created_at)
                VALUES
                    (gen_random_uuid(), :d1, :c1, 'Landing Producto', 'producto', 'active', 'Producto Demo', 'Descripción del producto demo', '2025-05-01'),
                    (gen_random_uuid(), :d2, :c2, 'Landing BF', 'bf', 'draft', 'Black Friday', 'Ofertas especiales Black Friday', '2025-05-15'),
                    (gen_random_uuid(), :d3, :c3, 'Landing Webinar', 'webinar', 'active', 'Webinar Marketing', 'Regístrate para nuestro webinar', '2025-06-01'),
                    (gen_random_uuid(), :d1, :c4, 'Landing Ebook', 'ebook', 'paused', 'Ebook Gratis', 'Descarga nuestro ebook gratuito', '2025-04-15')
                RETURNING id, name
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'], "c4": camp_ids['Ebook Gratis']}).fetchall()
            land_ids = {l[1]: l[0] for l in landings}
            print(f"✅ {len(landings)} landings creados")
            
            # ASSETS
            print("\n🖼️ Creando assets...")
            assets = conn.execute(text("""
                INSERT INTO assets (id, company_id, asset_type, filename, content_type, storage_uri, width, height, created_at)
                VALUES
                    (gen_random_uuid(), :d1, 'banner', 'banner1.jpg', 'image/jpeg', '/assets/banner1.jpg', 1200, 600, '2025-05-01'),
                    (gen_random_uuid(), :d2, 'ebook', 'ebook1.pdf', 'application/pdf', '/assets/ebook1.pdf', NULL, NULL, '2025-05-15'),
                    (gen_random_uuid(), :d3, 'og_logo', 'logo1.png', 'image/png', '/assets/logo1.png', 200, 200, '2025-06-01'),
                    (gen_random_uuid(), :d1, 'favicon', 'favicon.ico', 'image/x-icon', '/assets/favicon.ico', 32, 32, '2025-04-15')
                RETURNING id, filename
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']}).fetchall()
            asset_ids = {a[1]: a[0] for a in assets}
            print(f"✅ {len(assets)} assets creados")
            
            # LANDING-ASSETS
            print("\n🔗 Creando relaciones landing-assets...")
            conn.execute(text("""
                INSERT INTO landingassets (id, landing_id, asset_id, asset_type, position, created_at)
                VALUES
                    (gen_random_uuid(), :l1, :a1, 'banner', 1, '2025-05-01'),
                    (gen_random_uuid(), :l2, :a2, 'ebook', 1, '2025-05-15'),
                    (gen_random_uuid(), :l3, :a3, 'og_logo', 1, '2025-06-01'),
                    (gen_random_uuid(), :l4, :a4, 'favicon', 1, '2025-04-15')
            """), {"l1": land_ids['Landing Producto'], "l2": land_ids['Landing BF'], "l3": land_ids['Landing Webinar'], "l4": land_ids['Landing Ebook'],
                   "a1": asset_ids['banner1.jpg'], "a2": asset_ids['ebook1.pdf'], "a3": asset_ids['logo1.png'], "a4": asset_ids['favicon.ico']})
            print("✅ 4 relaciones landing-assets creadas")
            
            # LANDING FIELDS
            print("\n📝 Creando campos de landing...")
            conn.execute(text("""
                INSERT INTO landingfields (id, company_id, landing_id, field_name, field_type, field_label, is_required, field_order, created_at)
                VALUES
                    (gen_random_uuid(), :d1, :l1, 'email', 'email', 'Correo Electrónico', true, 1, '2025-05-01'),
                    (gen_random_uuid(), :d2, :l2, 'name', 'text', 'Nombre Completo', true, 1, '2025-05-15'),
                    (gen_random_uuid(), :d3, :l3, 'phone', 'tel', 'Teléfono', false, 2, '2025-06-01'),
                    (gen_random_uuid(), :d1, :l4, 'company', 'text', 'Empresa', false, 2, '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "l1": land_ids['Landing Producto'], "l2": land_ids['Landing BF'], "l3": land_ids['Landing Webinar'], "l4": land_ids['Landing Ebook']})
            print("✅ 4 campos de landing creados")
            
            # LEADS
            print("\n👥 Creando leads...")
            conn.execute(text("""
                INSERT INTO leads (id, company_id, landing_id, email, first_name, last_name, phone, company_name, utm_source, utm_medium, utm_campaign, lead_data, created_at)
                VALUES
                    (gen_random_uuid(), :d1, :l1, 'lead1@demo.com', 'Juan', 'Pérez', '+56912345678', 'Empresa A', 'google', 'cpc', 'lanzamiento', '{"interes": "producto"}'::jsonb, '2025-05-01'),
                    (gen_random_uuid(), :d2, :l2, 'lead2@demo.com', 'María', 'González', '+56987654321', 'Empresa B', 'facebook', 'social', 'black-friday', '{"descuento": 40}'::jsonb, '2025-05-15'),
                    (gen_random_uuid(), :d3, :l3, 'lead3@demo.com', 'Carlos', 'López', '+56911223344', 'Empresa C', 'email', 'newsletter', 'webinar', '{"webinar": "marketing"}'::jsonb, '2025-06-01'),
                    (gen_random_uuid(), :d1, :l4, 'lead4@demo.com', 'Ana', 'Silva', '+56955667788', 'Empresa D', 'linkedin', 'social', 'ebook', '{"ebook": "gratis"}'::jsonb, '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "l1": land_ids['Landing Producto'], "l2": land_ids['Landing BF'], "l3": land_ids['Landing Webinar'], "l4": land_ids['Landing Ebook']})
            print("✅ 4 leads creados")
            
            # LEAD EVENTS
            print("\n📊 Creando eventos de leads...")
            conn.execute(text("""
                INSERT INTO leadevents (id, company_id, lead_id, event_type, event_data, created_at)
                VALUES
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead1@demo.com'), 'form_submitted', '{"form": "producto"}'::jsonb, '2025-05-01'),
                    (gen_random_uuid(), :d2, (SELECT id FROM leads WHERE email = 'lead2@demo.com'), 'form_submitted', '{"form": "bf"}'::jsonb, '2025-05-15'),
                    (gen_random_uuid(), :d3, (SELECT id FROM leads WHERE email = 'lead3@demo.com'), 'form_submitted', '{"form": "webinar"}'::jsonb, '2025-06-01'),
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead4@demo.com'), 'form_submitted', '{"form": "ebook"}'::jsonb, '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']})
            print("✅ 4 eventos de leads creados")
            
            # CONSENTS
            print("\n✅ Creando consentimientos...")
            conn.execute(text("""
                INSERT INTO consents (id, company_id, lead_id, consent_type, granted, granted_at, source, created_at)
                VALUES
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead1@demo.com'), 'privacy_policy', true, '2025-05-01', 'form', '2025-05-01'),
                    (gen_random_uuid(), :d2, (SELECT id FROM leads WHERE email = 'lead2@demo.com'), 'marketing_opt_in', true, '2025-05-15', 'form', '2025-05-15'),
                    (gen_random_uuid(), :d3, (SELECT id FROM leads WHERE email = 'lead3@demo.com'), 'terms', true, '2025-06-01', 'form', '2025-06-01'),
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead4@demo.com'), 'privacy_policy', true, '2025-04-15', 'form', '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']})
            print("✅ 4 consentimientos creados")
            
            # CAPTCHA LOGS
            print("\n🤖 Creando logs de captcha...")
            conn.execute(text("""
                INSERT INTO captchalogs (id, company_id, lead_id, provider, score, token_hash, verified_at, ip_address, user_agent, created_at)
                VALUES
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead1@demo.com'), 'recaptcha', 0.95, 'hash1', '2025-05-01', '192.168.1.1', 'Mozilla/5.0', '2025-05-01'),
                    (gen_random_uuid(), :d2, (SELECT id FROM leads WHERE email = 'lead2@demo.com'), 'recaptcha', 0.88, 'hash2', '2025-05-15', '192.168.1.2', 'Mozilla/5.0', '2025-05-15'),
                    (gen_random_uuid(), :d3, (SELECT id FROM leads WHERE email = 'lead3@demo.com'), 'recaptcha', 0.92, 'hash3', '2025-06-01', '192.168.1.3', 'Mozilla/5.0', '2025-06-01'),
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead4@demo.com'), 'recaptcha', 0.90, 'hash4', '2025-04-15', '192.168.1.4', 'Mozilla/5.0', '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']})
            print("✅ 4 logs de captcha creados")
            
            # EMAIL TEMPLATES
            print("\n📧 Creando plantillas de email...")
            conn.execute(text("""
                INSERT INTO emailtemplates (id, company_id, name, subject, body_html, body_text, template_type, is_active, created_at)
                VALUES
                    (gen_random_uuid(), :d1, 'Bienvenida', '¡Bienvenido a nuestra plataforma!', '<h1>Bienvenido</h1><p>Gracias por registrarte.</p>', 'Bienvenido. Gracias por registrarte.', 'welcome', true, '2025-05-01'),
                    (gen_random_uuid(), :d2, 'Promoción BF', 'Oferta especial Black Friday', '<h1>Black Friday</h1><p>40% de descuento.</p>', 'Black Friday. 40% de descuento.', 'promotion', true, '2025-05-15'),
                    (gen_random_uuid(), :d3, 'Recordatorio Webinar', 'Recordatorio: Webinar mañana', '<h1>Webinar</h1><p>No olvides el webinar.</p>', 'Webinar. No olvides el webinar.', 'reminder', true, '2025-06-01'),
                    (gen_random_uuid(), :d1, 'Ebook Descarga', 'Tu ebook está listo', '<h1>Ebook</h1><p>Descarga tu ebook.</p>', 'Ebook. Descarga tu ebook.', 'download', true, '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']})
            print("✅ 4 plantillas de email creadas")
            
            # EMAIL QUEUES
            print("\n📬 Creando cola de emails...")
            conn.execute(text("""
                INSERT INTO emailqueues (id, company_id, lead_id, template_id, recipient_email, status, scheduled_at, created_at)
                VALUES
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead1@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Bienvenida'), 'lead1@demo.com', 'queued', '2025-05-01', '2025-05-01'),
                    (gen_random_uuid(), :d2, (SELECT id FROM leads WHERE email = 'lead2@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Promoción BF'), 'lead2@demo.com', 'queued', '2025-05-15', '2025-05-15'),
                    (gen_random_uuid(), :d3, (SELECT id FROM leads WHERE email = 'lead3@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Recordatorio Webinar'), 'lead3@demo.com', 'queued', '2025-06-01', '2025-06-01'),
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead4@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Ebook Descarga'), 'lead4@demo.com', 'queued', '2025-04-15', '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']})
            print("✅ 4 emails en cola creados")
            
            # EMAIL SENDS
            print("\n📤 Creando emails enviados...")
            conn.execute(text("""
                INSERT INTO emailsends (id, company_id, lead_id, template_id, recipient_email, status, sent_at, provider_message_id, created_at)
                VALUES
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead1@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Bienvenida'), 'lead1@demo.com', 'sent', '2025-05-01', 'msg1', '2025-05-01'),
                    (gen_random_uuid(), :d2, (SELECT id FROM leads WHERE email = 'lead2@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Promoción BF'), 'lead2@demo.com', 'sent', '2025-05-15', 'msg2', '2025-05-15'),
                    (gen_random_uuid(), :d3, (SELECT id FROM leads WHERE email = 'lead3@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Recordatorio Webinar'), 'lead3@demo.com', 'sent', '2025-06-01', 'msg3', '2025-06-01'),
                    (gen_random_uuid(), :d1, (SELECT id FROM leads WHERE email = 'lead4@demo.com'), (SELECT id FROM emailtemplates WHERE name = 'Ebook Descarga'), 'lead4@demo.com', 'sent', '2025-04-15', 'msg4', '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']})
            print("✅ 4 emails enviados creados")
            
            # METRICS DAILY
            print("\n📊 Creando métricas diarias...")
            conn.execute(text("""
                INSERT INTO metricsdaily (id, company_id, date, page_views, unique_visitors, form_submissions, email_sends, email_opens, email_clicks, conversion_rate, created_at)
                VALUES
                    (gen_random_uuid(), :d1, '2025-05-01', 150, 120, 8, 8, 6, 2, 6.67, '2025-05-01'),
                    (gen_random_uuid(), :d2, '2025-05-15', 200, 160, 12, 12, 10, 4, 7.50, '2025-05-15'),
                    (gen_random_uuid(), :d3, '2025-06-01', 180, 140, 10, 10, 8, 3, 7.14, '2025-06-01'),
                    (gen_random_uuid(), :d1, '2025-04-15', 120, 100, 6, 6, 5, 1, 6.00, '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']})
            print("✅ 4 métricas diarias creadas")
            
            # EXPORT JOBS
            print("\n📤 Creando trabajos de exportación...")
            conn.execute(text("""
                INSERT INTO exportjobs (id, company_id, job_type, status, filters, file_path, created_by, created_at)
                VALUES
                    (gen_random_uuid(), :d1, 'leads_export', 'completed', '{"date_from": "2025-05-01"}'::jsonb, '/exports/leads_2025-05-01.csv', :u1, '2025-05-01'),
                    (gen_random_uuid(), :d2, 'campaigns_export', 'completed', '{"status": "active"}'::jsonb, '/exports/campaigns_2025-05-15.csv', :u2, '2025-05-15'),
                    (gen_random_uuid(), :d3, 'metrics_export', 'completed', '{"date_range": "2025-06"}'::jsonb, '/exports/metrics_2025-06-01.csv', :u3, '2025-06-01'),
                    (gen_random_uuid(), :d1, 'leads_export', 'completed', '{"date_from": "2025-04-15"}'::jsonb, '/exports/leads_2025-04-15.csv', :u1, '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "u1": users['admin@slp3.com'], "u2": users['manager@slp3.com'], "u3": users['editor@slp3.com']})
            print("✅ 4 trabajos de exportación creados")
            
            # AUDIT LOGS
            print("\n📝 Creando logs de auditoría...")
            conn.execute(text("""
                INSERT INTO auditlogs (id, company_id, user_id, action, entity_type, entity_id, old_values, new_values, ip_address, user_agent, created_at)
                VALUES
                    (gen_random_uuid(), :d1, :u1, 'CREATE', 'campaign', (SELECT id FROM campaigns WHERE name = 'Lanzamiento 2025'), '{}'::jsonb, '{"name": "Lanzamiento 2025"}'::jsonb, '192.168.1.1', 'Mozilla/5.0', '2025-05-01'),
                    (gen_random_uuid(), :d2, :u2, 'CREATE', 'landing', (SELECT id FROM landings WHERE name = 'Landing BF'), '{}'::jsonb, '{"name": "Landing BF"}'::jsonb, '192.168.1.2', 'Mozilla/5.0', '2025-05-15'),
                    (gen_random_uuid(), :d3, :u3, 'CREATE', 'lead', (SELECT id FROM leads WHERE email = 'lead3@demo.com'), '{}'::jsonb, '{"email": "lead3@demo.com"}'::jsonb, '192.168.1.3', 'Mozilla/5.0', '2025-06-01'),
                    (gen_random_uuid(), :d1, :u1, 'UPDATE', 'campaign', (SELECT id FROM campaigns WHERE name = 'Ebook Gratis'), '{"status": "active"}'::jsonb, '{"status": "paused"}'::jsonb, '192.168.1.4', 'Mozilla/5.0', '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "u1": users['admin@slp3.com'], "u2": users['manager@slp3.com'], "u3": users['editor@slp3.com']})
            print("✅ 4 logs de auditoría creados")
            
            print("\n🎉 ¡Datos semilla completados exitosamente!")
            print("📊 Resumen:")
            print("  • Campañas: 4")
            print("  • Landings: 4") 
            print("  • Assets: 4")
            print("  • Landing-Assets: 4")
            print("  • Landing Fields: 4")
            print("  • Leads: 4")
            print("  • Lead Events: 4")
            print("  • Consents: 4")
            print("  • Captcha Logs: 4")
            print("  • Email Templates: 4")
            print("  • Email Queues: 4")
            print("  • Email Sends: 4")
            print("  • Metrics Daily: 4")
            print("  • Export Jobs: 4")
            print("  • Audit Logs: 4")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        raise

if __name__ == "__main__":
    complete_seed_simple()
