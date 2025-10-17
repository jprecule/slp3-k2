#!/usr/bin/env python3
"""
Script de inicialización de la base de datos SLP3-K2
Crea todas las tablas usando SQLAlchemy
"""

import sys
import os
sys.path.append('/app/src')

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.database import get_database_url
from app.domain.entities import Base, Company, User, Role

def create_tables():
    """Crear todas las tablas en la base de datos"""
    try:
        # Crear engine
        database_url = get_database_url()
        engine = create_engine(database_url)
        
        print("🔗 Conectando a la base de datos...")
        print(f"📡 URL: {database_url}")
        
        # Crear todas las tablas
        print("📋 Creando tablas...")
        Base.metadata.create_all(bind=engine)
        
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

def create_initial_data():
    """Crear datos iniciales del sistema"""
    try:
        database_url = get_database_url()
        engine = create_engine(database_url)
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        
        db = SessionLocal()
        
        print("🌱 Creando datos iniciales...")
        
        # Crear empresa master
        master_company = Company(
            name="Master Company",
            slug="master",
            status="active",
            settings={"is_master": True}
        )
        db.add(master_company)
        db.flush()  # Para obtener el ID
        
        # Crear rol super admin
        super_admin_role = Role(
            name="Super Admin",
            slug="super_admin",
            description="Administrador del sistema",
            permissions=["*"],
            company_id=master_company.id
        )
        db.add(super_admin_role)
        db.flush()
        
        # Crear usuario super admin
        from passlib.context import CryptContext
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        
        super_admin_user = User(
            email="admin@slp3.com",
            password_hash=pwd_context.hash("admin123"),
            first_name="Super",
            last_name="Admin",
            is_active=True,
            is_verified=True,
            company_id=master_company.id,
            role_id=super_admin_role.id
        )
        db.add(super_admin_user)
        
        db.commit()
        print("✅ Datos iniciales creados!")
        print(f"👤 Usuario creado: admin@slp3.com / admin123")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"❌ Error creando datos iniciales: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Inicializando base de datos SLP3-K2...")
    
    # Crear tablas
    if create_tables():
        # Crear datos iniciales
        create_initial_data()
        print("🎉 Inicialización completada!")
    else:
        print("💥 Error en la inicialización")
        sys.exit(1)
