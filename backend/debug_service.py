#!/usr/bin/env python3
"""
Script para simular el servicio de Company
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
    # Simular get_all del servicio
    entities = session.query(Company).offset(0).limit(100).all()
    print(f"Entidades encontradas: {len(entities)}")
    
    for i, entity in enumerate(entities):
        print(f"\nEntidad {i+1}: {entity.name}")
        print(f"Storage Quota: {entity.storage_quota}")
        print(f"Tipo: {type(entity.storage_quota)}")
        
        try:
            response = CompanyResponse.model_validate(entity)
            print(f"Serialización exitosa: {response.storage_quota}")
        except Exception as e:
            print(f"Error en serialización: {e}")
            print(f"Atributos del objeto: {[attr for attr in dir(entity) if not attr.startswith('_')]}")
            
finally:
    session.close()
