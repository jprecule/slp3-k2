#!/usr/bin/env python3
"""
Script simple para crear tablas en la base de datos
"""

import sys
import os
sys.path.append('/app/src')

from sqlalchemy import create_engine, text
from app.database import get_database_url

def create_tables_simple():
    """Crear tablas usando SQL directo"""
    try:
        database_url = get_database_url()
        engine = create_engine(database_url)
        
        print("🔗 Conectando a la base de datos...")
        print(f"📡 URL: {database_url}")
        
        # SQL para crear las tablas principales
        create_tables_sql = """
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
            captured_data JSONB,
            ip_address INET,
            user_agent TEXT,
            created_at TIMESTAMP NOT NULL DEFAULT NOW(),
            updated_at TIMESTAMP NOT NULL DEFAULT NOW()
        );
        """
        
        with engine.connect() as conn:
            conn.execute(text(create_tables_sql))
            conn.commit()
        
        print("✅ Tablas creadas exitosamente!")
        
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
    print("🚀 Creando tablas en base de datos SLP3-K2...")
    create_tables_simple()
    print("🎉 Proceso completado!")
