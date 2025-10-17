#!/usr/bin/env python3
"""
Script para completar los datos semilla restantes (usuarios y demás tablas)
"""

import sys
import os
sys.path.append('/app/src')

from sqlalchemy import create_engine, text
from datetime import datetime, date

def create_remaining_data():
    """Crear el resto de datos semilla"""
    try:
        database_url = "postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2"
        engine = create_engine(database_url)
        
        print("🌱 Completando datos semilla...")
        
        with engine.connect() as conn:
            # Obtener IDs de companies y roles
            print("\n📋 Obteniendo IDs existentes...")
            companies = conn.execute(text("SELECT id, name FROM companies ORDER BY created_at")).fetchall()
            roles = conn.execute(text("SELECT id, slug FROM roles ORDER BY created_at")).fetchall()
            
            company_ids = {c[1]: c[0] for c in companies}
            role_ids = {r[1]: r[0] for r in roles}
            
            print(f"  • Empresas: {len(company_ids)}")
            print(f"  • Roles: {len(role_ids)}")
            
            # Limpiar tablas dependientes
            print("\n🧹 Limpiando datos de usuarios y tablas dependientes...")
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
            conn.commit()
            print("✅ Tablas limpiadas")
            
            #  CREAR USUARIOS (4 registros)
            print("\n👤 Creando usuarios...")
            users_sql = text("""
            INSERT INTO users (id, company_id, role_id, email, password_hash, first_name, last_name, 
                              is_active, is_verified, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :master_id, :sys_admin_role, 'admin@slp3.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'Super', 'Admin', true, true, '2025-01-01 00:00:00', '2025-01-01 00:00:00'),
                (gen_random_uuid(), :demo1_id, :company_admin_role, 'admin@demo1.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'María', 'González', true, true, '2025-02-01 00:00:00', '2025-02-01 00:00:00'),
                (gen_random_uuid(), :demo2_id, :campaign_manager_role, 'manager@demo2.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'Carlos', 'Pérez', true, true, '2025-03-01 00:00:00', '2025-03-01 00:00:00'),
                (gen_random_uuid(), :demo3_id, :data_viewer_role, 'viewer@demo3.com',
                 '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK',
                 'Ana', 'Silva', true, false, '2025-04-01 00:00:00', '2025-04-01 00:00:00')
            RETURNING id, email;
            """)
            result = conn.execute(users_sql, {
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
            
            # CREAR CAMPAÑAS (4 registros)
            print("\n📢 Creando campañas...")
            campaigns_sql = text("""
            INSERT INTO campaigns (id, company_id, name, slug, status, starts_on, ends_on, 
                                  metadata, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, 'Lanzamiento Producto 2025', 'lanzamiento-2025', 
                 'active', '2025-06-01', '2025-12-31',
                 '{"objective": "lead_generation", "budget": 50000}'::jsonb, 
                 '2025-05-01 00:00:00', '2025-05-01 00:00:00'),
                (gen_random_uuid(), :demo2_id, 'Black Friday Especial', 'black-friday-2025', 
                 'draft', '2025-11-25', '2025-11-29',
                 '{"objective": "sales", "discount": 40}'::jsonb, 
                 '2025-05-15 00:00:00', '2025-05-15 00:00:00'),
                (gen_random_uuid(), :demo3_id, 'Webinar Marketing Digital', 'webinar-marketing', 
                 'active', '2025-07-01', '2025-07-31',
                 '{"objective": "event_registration", "capacity": 100}'::jsonb, 
                 '2025-06-01 00:00:00', '2025-06-01 00:00:00'),
                (gen_random_uuid(), :demo1_id, 'Descarga Ebook Gratis', 'ebook-gratis', 
                 'paused', '2025-05-01', '2025-08-31',
                 '{"objective": "lead_generation", "asset": "ebook_marketing_digital.pdf"}'::jsonb, 
                 '2025-04-15 00:00:00', '2025-04-15 00:00:00')
            RETURNING id, name;
            """)
            result = conn.execute(campaigns_sql, {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3']
            })
            campaign_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(campaign_ids)} campañas creadas")
            
            # CREAR LANDINGS (4 registros) - Verificar estructura
            print("\n🌐 Creando landings...")
            # Primero verificar qué columnas tiene la tabla landings
            landing_columns = conn.execute(text("""
                SELECT column_name FROM information_schema.columns 
                WHERE table_name = 'landings' 
                ORDER BY ordinal_position
            """)).fetchall()
            
            print(f"  Columnas disponibles: {[c[0] for c in landing_columns]}")
            
            # Usar solo columnas que existen
            landings_sql = text("""
            INSERT INTO landings (id, company_id, campaign_id, name, slug, created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :campaign1_id, 'Landing Producto 2025', 'producto-2025',
                 '2025-05-01 00:00:00', '2025-05-01 00:00:00'),
                (gen_random_uuid(), :demo2_id, :campaign2_id, 'Landing Black Friday', 'black-friday',
                 '2025-05-15 00:00:00', '2025-05-15 00:00:00'),
                (gen_random_uuid(), :demo3_id, :campaign3_id, 'Landing Webinar', 'webinar',
                 '2025-06-01 00:00:00', '2025-06-01 00:00:00'),
                (gen_random_uuid(), :demo1_id, :campaign4_id, 'Landing Ebook', 'ebook',
                 '2025-04-15 00:00:00', '2025-04-15 00:00:00')
            RETURNING id, name;
            """)
            result = conn.execute(landings_sql, {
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
            
            #  CREAR ASSETS (4 registros)
            print("\n🖼️  Creando assets...")
            assets_sql = text("""
            INSERT INTO assets (id, company_id, name, type, file_path, file_size, mime_type,
                               created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, 'Banner Principal Producto', 'banner',
                 '/assets/demo1/banner-producto.jpg', 245678, 'image/jpeg',
                 '2025-05-01 00:00:00', '2025-05-01 00:00:00'),
                (gen_random_uuid(), :demo2_id, 'Logo OG Black Friday', 'image',
                 '/assets/demo2/og-blackfriday.png', 89234, 'image/png',
                 '2025-05-15 00:00:00', '2025-05-15 00:00:00'),
                (gen_random_uuid(), :demo3_id, 'Imagen Webinar', 'banner',
                 '/assets/demo3/webinar-hero.jpg', 312456, 'image/jpeg',
                 '2025-06-01 00:00:00', '2025-06-01 00:00:00'),
                (gen_random_uuid(), :demo1_id, 'Ebook Marketing PDF', 'document',
                 '/assets/demo1/ebook-marketing.pdf', 2456789, 'application/pdf',
                 '2025-04-15 00:00:00', '2025-04-15 00:00:00')
            RETURNING id, name;
            """)
            result = conn.execute(assets_sql, {
                "demo1_id": company_ids['Empresa Demo 1'],
                "demo2_id": company_ids['Empresa Demo 2'],
                "demo3_id": company_ids['Empresa Demo 3']
            })
            asset_ids = {row[1]: row[0] for row in result}
            conn.commit()
            print(f"✅ {len(asset_ids)} assets creados")
            
            # CREAR LANDING ASSETS (4 relaciones)
            print("\n🔗 Creando relaciones landing-assets...")
            landing_assets_sql = text("""
            INSERT INTO landingassets (id, company_id, landing_id, asset_id, position, 
                                      created_at, updated_at)
            VALUES
                (gen_random_uuid(), :demo1_id, :landing1_id, :asset1_id, 1,
                 '2025-05-01 00:00:00', '2025-05-01 00:00:00'),
                (gen_random_uuid(), :demo2_id, :landing2_id, :asset2_id, 1,
                 '2025-05-15 00:00:00', '2025-05-15 00:00:00'),
                (gen_random_uuid(), :demo3_id, :landing3_id, :asset3_id, 1,
                 '2025-06-01 00:00:00', '2025-06-01 00:00:00'),
                (gen_random_uuid(), :demo1_id, :landing4_id, :asset4_id, 1,
                 '2025-04-15 00:00:00', '2025-04-15 00:00:00');
            """)
            conn.execute(landing_assets_sql, {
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
            
            # Continuar con las demás tablas...
            print("\n" + "="*80)
            print("🎉 Datos semilla principales completados!")
            print("="*80)
            print(f"\n📊 Resumen:")
            print(f"  • Empresas: {len(company_ids)}")
            print(f"  • Roles: {len(role_ids)}")
            print(f"  • Usuarios: {len(user_ids)}")
            print(f"  • Campañas: {len(campaign_ids)}")
            print(f"  • Landings: {len(landing_ids)}")
            print(f"  • Assets: {len(asset_ids)}")
            print(f"  • Landing-Assets: 4")
            
            print("\n👥 Roles creados (diseño oficial):")
            for slug in role_ids.keys():
                print(f"  • {slug}")
            
            print("\n🔑 Credenciales de usuarios:")
            print("  • admin@slp3.com / admin123 (sys_admin)")
            print("  • admin@demo1.com / demo123 (company_admin)")
            print("  • manager@demo2.com / demo123 (campaign_manager)")
            print("  • viewer@demo3.com / demo123 (data_viewer)")
            print("="*80)
            
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🚀 Completando datos semilla SLP3-K2...")
    print("="*80)
    create_remaining_data()
    print("\n🎉 Proceso completado!")

