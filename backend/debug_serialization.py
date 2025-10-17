#!/usr/bin/env python3
"""
Script para verificar la serialización de Company
"""

import sys
import os
sys.path.append('/app/src')

from app.domain.entities.company import Company
from app.schemas.company import CompanyResponse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Crear conexión a la base de datos
engine = create_engine("postgresql://slp3_user:slp3_password@postgres:5432/slp3_k2")
Session = sessionmaker(bind=engine)
session = Session()

try:
    # Obtener una empresa
    company = session.query(Company).first()
    if company:
        print(f"Empresa desde SQLAlchemy: {company.name}")
        print(f"Storage Quota: {company.storage_quota}")
        print(f"Tipo de storage_quota: {type(company.storage_quota)}")
        
        # Intentar serializar con Pydantic
        try:
            response = CompanyResponse.model_validate(company)
            print(f"\nSerialización exitosa:")
            print(f"Response: {response}")
            print(f"Storage Quota en response: {response.storage_quota}")
        except Exception as e:
            print(f"\nError en serialización: {e}")
            
            # Intentar serializar manualmente
            print(f"\nDatos del modelo:")
            print(f"company.__dict__: {company.__dict__}")
            
finally:
    session.close()
