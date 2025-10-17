#!/usr/bin/env python3
"""
Script para crear datos iniciales del sistema SLP3-K2
"""

import sys
import os
sys.path.append('/app/src')

from sqlalchemy import create_engine, text
from app.database import get_database_url

def create_initial_data():
    """Crear datos iniciales del sistema"""
    try:
        database_url = get_database_url()
        engine = create_engine(database_url)
        
        print("🌱 Creando datos iniciales...")
        
        # SQL para insertar datos iniciales
        initial_data_sql = """
        -- Crear empresa master
        INSERT INTO companies (id, name, slug, status, settings) 
        VALUES (
            uuid_generate_v4(),
            'Master Company',
            'master',
            'active',
            '{"is_master": true}'::jsonb
        ) ON CONFLICT (slug) DO NOTHING;
        
        -- Crear rol super admin
        INSERT INTO roles (id, company_id, name, slug, description, permissions)
        SELECT 
            uuid_generate_v4(),
            c.id,
            'Super Admin',
            'super_admin',
            'Administrador del sistema',
            '["*"]'::jsonb
        FROM companies c WHERE c.slug = 'master'
        ON CONFLICT DO NOTHING;
        
        -- Crear usuario super admin
        INSERT INTO users (id, company_id, role_id, email, password_hash, first_name, last_name, is_active, is_verified)
        SELECT 
            uuid_generate_v4(),
            c.id,
            r.id,
            'admin@slp3.com',
            '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8Kz8KzK', -- admin123
            'Super',
            'Admin',
            TRUE,
            TRUE
        FROM companies c 
        JOIN roles r ON r.company_id = c.id 
        WHERE c.slug = 'master' AND r.slug = 'super_admin'
        ON CONFLICT (email) DO NOTHING;
        """
        
        with engine.connect() as conn:
            conn.execute(text(initial_data_sql))
            conn.commit()
        
        print("✅ Datos iniciales creados!")
        print("👤 Usuario creado: admin@slp3.com / admin123")
        
        return True
        
    except Exception as e:
        print(f"❌ Error creando datos iniciales: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Creando datos iniciales SLP3-K2...")
    create_initial_data()
    print("🎉 Proceso completado!")
