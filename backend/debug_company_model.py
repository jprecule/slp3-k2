#!/usr/bin/env python3
"""
Script para verificar el modelo Company y el campo storage_quota
"""

import sys
import os
sys.path.append('/app/src')

from app.domain.entities.company import Company
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# Crear conexión a la base de datos
engine = create_engine("postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2")
Session = sessionmaker(bind=engine)
session = Session()

try:
    # Verificar estructura de la tabla
    result = session.execute(text("SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'companies' ORDER BY ordinal_position"))
    print("Columnas de la tabla companies:")
    for row in result:
        print(f"  {row[0]}: {row[1]}")
    
    print("\n" + "="*50 + "\n")
    
    # Verificar datos de una empresa
    result = session.execute(text("SELECT id, name, storage_quota FROM companies LIMIT 1"))
    row = result.fetchone()
    if row:
        print(f"Empresa de ejemplo: {row[1]}")
        print(f"ID: {row[0]}")
        print(f"Storage Quota: {row[2]}")
    
    print("\n" + "="*50 + "\n")
    
    # Probar consulta con SQLAlchemy
    company = session.query(Company).first()
    if company:
        print(f"Empresa desde SQLAlchemy: {company.name}")
        print(f"ID: {company.id}")
        print(f"Storage Quota: {getattr(company, 'storage_quota', 'NO ENCONTRADO')}")
        print(f"Atributos disponibles: {[attr for attr in dir(company) if not attr.startswith('_')]}")
    
finally:
    session.close()
