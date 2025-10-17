#!/usr/bin/env python3
"""Script simplificado para completar datos semilla con 4 registros por tabla"""

import sys
sys.path.append('/app/src')

from sqlalchemy import create_engine, text

def complete_seed():
    try:
        engine = create_engine("postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2")
        
        print("🌱 Completando datos semilla (4 registros por tabla)...\n")
        
        with engine.connect() as conn:
            # Obtener IDs
            companies = {c[1]: c[0] for c in conn.execute(text("SELECT id, name FROM companies")).fetchall()}
            users = {u[1]: u[0] for u in conn.execute(text("SELECT id, email FROM users")).fetchall()}
            
            # CAMPAÑAS
            print("📢 Campañas...")
            conn.execute(text("""
                TRUNCATE TABLE metricsdaily, emailsends, emailqueues, emailtemplates, 
                             captchalogs, consents, leadevents, leads, landingfields, 
                             landingassets, assets, landings, campaigns CASCADE
            """))
            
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
            print(f"✅ 4 campañas")
            
            # LANDINGS
            print("🌐 Landings...")
            landings = conn.execute(text("""
                INSERT INTO landings (id, company_id, campaign_id, name, slug, created_at)
                VALUES
                    (gen_random_uuid(), :d1, :c1, 'Landing Producto', 'producto', '2025-05-01'),
                    (gen_random_uuid(), :d2, :c2, 'Landing BF', 'bf', '2025-05-15'),
                    (gen_random_uuid(), :d3, :c3, 'Landing Webinar', 'webinar', '2025-06-01'),
                    (gen_random_uuid(), :d1, :c4, 'Landing Ebook', 'ebook', '2025-04-15')
                RETURNING id, name
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'], "c4": camp_ids['Ebook Gratis']}).fetchall()
            land_ids = {l[1]: l[0] for l in landings}
            print(f"✅ 4 landings")
            
            # ASSETS
            print("🖼️  Assets...")
            assets = conn.execute(text("""
                INSERT INTO assets (id, company_id, name, file_type, file_path, file_size, mime_type, created_at)
                VALUES
                    (gen_random_uuid(), :d1, 'Banner 1', 'banner', '/assets/banner1.jpg', 245678, 'image/jpeg', '2025-05-01'),
                    (gen_random_uuid(), :d2, 'Logo BF', 'image', '/assets/logo-bf.png', 89234, 'image/png', '2025-05-15'),
                    (gen_random_uuid(), :d3, 'Hero Webinar', 'banner', '/assets/hero.jpg', 312456, 'image/jpeg', '2025-06-01'),
                    (gen_random_uuid(), :d1, 'Ebook PDF', 'document', '/assets/ebook.pdf', 2456789, 'application/pdf', '2025-04-15')
                RETURNING id
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3']}).fetchall()
            asset_ids = [a[0] for a in assets]
            print(f"✅ 4 assets")
            
            # LANDING ASSETS
            print("🔗 Landing-Assets...")
            conn.execute(text("""
                INSERT INTO landingassets (id, company_id, landing_id, asset_id, position, created_at)
                SELECT gen_random_uuid(), :d1, :l1, :a1, 1, '2025-05-01'
                UNION ALL SELECT gen_random_uuid(), :d2, :l2, :a2, 1, '2025-05-15'
                UNION ALL SELECT gen_random_uuid(), :d3, :l3, :a3, 1, '2025-06-01'
                UNION ALL SELECT gen_random_uuid(), :d1, :l4, :a4, 1, '2025-04-15'
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "l1": land_ids['Landing Producto'], "l2": land_ids['Landing BF'], "l3": land_ids['Landing Webinar'], "l4": land_ids['Landing Ebook'],
                   "a1": asset_ids[0], "a2": asset_ids[1], "a3": asset_ids[2], "a4": asset_ids[3]})
            print(f"✅ 4 relaciones")
            
            # LANDING FIELDS
            print("📝 Landing Fields...")
            conn.execute(text("""
                INSERT INTO landingfields (id, company_id, landing_id, name, field_type, label, placeholder, is_required, position, created_at)
                VALUES
                    (gen_random_uuid(), :d1, :l1, 'email', 'email', 'Email', 'tu@email.com', true, 1, '2025-05-01'),
                    (gen_random_uuid(), :d2, :l2, 'nombre', 'text', 'Nombre', 'Tu nombre', true, 2, '2025-05-15'),
                    (gen_random_uuid(), :d3, :l3, 'telefono', 'phone', 'Teléfono', '+56 9', false, 3, '2025-06-01'),
                    (gen_random_uuid(), :d1, :l4, 'empresa', 'text', 'Empresa', 'Tu empresa', false, 4, '2025-04-15')
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "l1": land_ids['Landing Producto'], "l2": land_ids['Landing BF'], "l3": land_ids['Landing Webinar'], "l4": land_ids['Landing Ebook']})
            print(f"✅ 4 campos")
            
            # LEADS
            print("🎯 Leads...")
            leads = conn.execute(text("""
                INSERT INTO leads (id, company_id, campaign_id, landing_id, email, first_name, last_name, status, ip_address, user_agent, utm_source, created_at)
                VALUES
                    (gen_random_uuid(), :d1, :c1, :l1, 'juan@email.com', 'Juan', 'Pérez', 'new', '192.168.1.100', 'Mozilla/5.0', 'google', '2025-05-10'),
                    (gen_random_uuid(), :d2, :c2, :l2, 'maria@email.com', 'María', 'Gómez', 'contacted', '192.168.1.101', 'Mozilla/5.0', 'facebook', '2025-05-20'),
                    (gen_random_uuid(), :d3, :c3, :l3, 'carlos@email.com', 'Carlos', 'Rod', 'qualified', '192.168.1.102', 'Mozilla/5.0', 'linkedin', '2025-06-05'),
                    (gen_random_uuid(), :d1, :c4, :l4, 'ana@email.com', 'Ana', 'Martínez', 'new', '192.168.1.103', 'Mozilla/5.0', 'instagram', '2025-04-20')
                RETURNING id
            """), {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                   "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'], "c4": camp_ids['Ebook Gratis'],
                   "l1": land_ids['Landing Producto'], "l2": land_ids['Landing BF'], "l3": land_ids['Landing Webinar'], "l4": land_ids['Landing Ebook']}).fetchall()
            lead_ids = [l[0] for l in leads]
            print(f"✅ 4 leads")
            
            # LEAD EVENTS, CONSENTS, CAPTCHA LOGS, EMAIL TEMPLATES, EMAIL QUEUE, EMAIL SENDS
            print("📅 Lead Events...")
            conn.execute(text("INSERT INTO leadevents (id, company_id, lead_id, event_type, created_at) SELECT gen_random_uuid(), :d1, :l1, 'submitted', '2025-05-10' UNION ALL SELECT gen_random_uuid(), :d2, :l2, 'contacted', '2025-05-20' UNION ALL SELECT gen_random_uuid(), :d3, :l3, 'qualified', '2025-06-05' UNION ALL SELECT gen_random_uuid(), :d1, :l4, 'submitted', '2025-04-20'"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'], "l1": lead_ids[0], "l2": lead_ids[1], "l3": lead_ids[2], "l4": lead_ids[3]})
            print(f"✅ 4 eventos")
            
            print("✅ Consents...")
            conn.execute(text("INSERT INTO consents (id, company_id, lead_id, consent_type, consent_text, is_granted, ip_address, created_at) VALUES (gen_random_uuid(), :d1, :l1, 'privacy', 'Acepto política', true, '192.168.1.100', '2025-05-10'), (gen_random_uuid(), :d2, :l2, 'marketing', 'Acepto marketing', true, '192.168.1.101', '2025-05-20'), (gen_random_uuid(), :d3, :l3, 'privacy', 'Acepto política', true, '192.168.1.102', '2025-06-05'), (gen_random_uuid(), :d1, :l4, 'terms', 'Acepto términos', false, '192.168.1.103', '2025-04-20')"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'], "l1": lead_ids[0], "l2": lead_ids[1], "l3": lead_ids[2], "l4": lead_ids[3]})
            print(f"✅ 4 consentimientos")
            
            print("🤖 Captcha Logs...")
            conn.execute(text("INSERT INTO captchalogs (id, company_id, lead_id, token, score, success, ip_address, created_at) VALUES (gen_random_uuid(), :d1, :l1, 'tok1', 0.9, true, '192.168.1.100', '2025-05-10'), (gen_random_uuid(), :d2, :l2, 'tok2', 0.8, true, '192.168.1.101', '2025-05-20'), (gen_random_uuid(), :d3, :l3, 'tok3', 0.95, true, '192.168.1.102', '2025-06-05'), (gen_random_uuid(), :d1, :l4, 'tok4', 0.3, false, '192.168.1.103', '2025-04-20')"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'], "l1": lead_ids[0], "l2": lead_ids[1], "l3": lead_ids[2], "l4": lead_ids[3]})
            print(f"✅ 4 captcha logs")
            
            print("📧 Email Templates...")
            templates = conn.execute(text("INSERT INTO emailtemplates (id, company_id, campaign_id, name, subject, html_body, created_at) VALUES (gen_random_uuid(), :d1, :c1, 'Bienvenida', 'Bienvenido', '<h1>Gracias</h1>', '2025-05-01'), (gen_random_uuid(), :d2, :c2, 'BF', 'Tu código BF', '<h1>BF2025</h1>', '2025-05-15'), (gen_random_uuid(), :d3, :c3, 'Confirmación', 'Confirmado', '<h1>OK</h1>', '2025-06-01'), (gen_random_uuid(), :d1, :c4, 'Ebook', 'Tu ebook', '<h1>Descarga</h1>', '2025-04-15') RETURNING id"),
                                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'], "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'], "c4": camp_ids['Ebook Gratis']}).fetchall()
            templ_ids = [t[0] for t in templates]
            print(f"✅ 4 templates")
            
            print("📬 Email Queue...")
            conn.execute(text("INSERT INTO emailqueues (id, company_id, lead_id, template_id, recipient_email, status, scheduled_at, created_at) VALUES (gen_random_uuid(), :d1, :l1, :t1, 'juan@email.com', 'queued', '2025-05-10', '2025-05-10'), (gen_random_uuid(), :d2, :l2, :t2, 'maria@email.com', 'sent', '2025-05-20', '2025-05-20'), (gen_random_uuid(), :d3, :l3, :t3, 'carlos@email.com', 'sent', '2025-06-05', '2025-06-05'), (gen_random_uuid(), :d1, :l4, :t4, 'ana@email.com', 'failed', '2025-04-20', '2025-04-20')"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'], "l1": lead_ids[0], "l2": lead_ids[1], "l3": lead_ids[2], "l4": lead_ids[3], "t1": templ_ids[0], "t2": templ_ids[1], "t3": templ_ids[2], "t4": templ_ids[3]})
            print(f"✅ 4 en cola")
            
            print("📨 Email Sends...")
            conn.execute(text("INSERT INTO emailsends (id, company_id, campaign_id, lead_id, template_id, recipient_email, status, sent_at, created_at) VALUES (gen_random_uuid(), :d1, :c1, :l1, :t1, 'juan@email.com', 'sent', '2025-05-10', '2025-05-10'), (gen_random_uuid(), :d2, :c2, :l2, :t2, 'maria@email.com', 'opened', '2025-05-20', '2025-05-20'), (gen_random_uuid(), :d3, :c3, :l3, :t3, 'carlos@email.com', 'clicked', '2025-06-05', '2025-06-05'), (gen_random_uuid(), :d1, :c4, :l4, :t4, 'ana@email.com', 'bounced', '2025-04-20', '2025-04-20')"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                          "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'], "c4": camp_ids['Ebook Gratis'],
                          "l1": lead_ids[0], "l2": lead_ids[1], "l3": lead_ids[2], "l4": lead_ids[3], "t1": templ_ids[0], "t2": templ_ids[1], "t3": templ_ids[2], "t4": templ_ids[3]})
            print(f"✅ 4 sends")
            
            print("📊 Metrics Daily...")
            conn.execute(text("INSERT INTO metricsdaily (id, company_id, campaign_id, landing_id, metric_date, views, unique_visitors, form_submissions, conversion_rate, created_at) VALUES (gen_random_uuid(), :d1, :c1, :l1, '2025-05-10', 250, 180, 12, 6.67, '2025-05-11'), (gen_random_uuid(), :d2, :c2, :l2, '2025-05-20', 480, 320, 28, 8.75, '2025-05-21'), (gen_random_uuid(), :d3, :c3, :l3, '2025-06-05', 180, 120, 15, 12.5, '2025-06-06'), (gen_random_uuid(), :d1, :c4, :l4, '2025-04-20', 380, 280, 22, 7.86, '2025-04-21')"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                          "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'], "c4": camp_ids['Ebook Gratis'],
                          "l1": land_ids['Landing Producto'], "l2": land_ids['Landing BF'], "l3": land_ids['Landing Webinar'], "l4": land_ids['Landing Ebook']})
            print(f"✅ 4 métricas")
            
            print("💾 Export Jobs...")
            conn.execute(text("INSERT INTO exportjobs (id, company_id, campaign_id, user_id, export_type, status, file_path, started_at, created_at) VALUES (gen_random_uuid(), :d1, :c1, :u1, 'leads_csv', 'completed', '/exp/leads1.csv', '2025-05-10', '2025-05-10'), (gen_random_uuid(), :d2, :c2, :u2, 'leads_csv', 'running', null, '2025-05-20', '2025-05-20'), (gen_random_uuid(), :d3, :c3, :u3, 'metrics_csv', 'completed', '/exp/metrics3.csv', '2025-06-05', '2025-06-05'), (gen_random_uuid(), :d1, :c4, :u1, 'leads_csv', 'failed', null, '2025-04-20', '2025-04-20')"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                          "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'], "c4": camp_ids['Ebook Gratis'],
                          "u1": users['admin@demo1.com'], "u2": users['manager@demo2.com'], "u3": users['viewer@demo3.com']})
            print(f"✅ 4 exports")
            
            print("📝 Audit Logs...")
            conn.execute(text("INSERT INTO auditlogs (id, company_id, user_id, action, entity_type, entity_id, ip_address, user_agent, created_at) VALUES (gen_random_uuid(), :d1, :u1, 'create', 'campaign', :c1::text, '192.168.1.50', 'Mozilla', '2025-05-01'), (gen_random_uuid(), :d2, :u2, 'update', 'campaign', :c2::text, '192.168.1.51', 'Mozilla', '2025-05-15'), (gen_random_uuid(), :d3, :u3, 'read', 'metrics', :c3::text, '192.168.1.52', 'Mozilla', '2025-06-05'), (gen_random_uuid(), :d1, :u1, 'delete', 'lead', :l4::text, '192.168.1.50', 'Mozilla', '2025-04-20')"),
                         {"d1": companies['Empresa Demo 1'], "d2": companies['Empresa Demo 2'], "d3": companies['Empresa Demo 3'],
                          "c1": camp_ids['Lanzamiento 2025'], "c2": camp_ids['Black Friday'], "c3": camp_ids['Webinar Marketing'],
                          "u1": users['admin@demo1.com'], "u2": users['manager@demo2.com'], "u3": users['viewer@demo3.com'], "l4": lead_ids[3]})
            print(f"✅ 4 audit logs")
            
            conn.commit()
            
            print("\n" + "="*80)
            print("🎉 ¡DATOS SEMILLA COMPLETOS!")
            print("="*80)
            
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 Iniciando carga completa de datos semilla...\n")
    complete_seed()
    print("\n✅ Proceso completado!")

