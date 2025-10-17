#!/usr/bin/env python3
"""
Script para corregir nombres reservados en todos los modelos SQLAlchemy
"""

import os
import re

def fix_reserved_names():
    """Corregir nombres reservados en todos los modelos"""
    entities_dir = "/app/src/app/domain/entities"
    
    for filename in os.listdir(entities_dir):
        if filename.endswith('.py') and filename != '__init__.py' and filename != 'base.py':
            filepath = os.path.join(entities_dir, filename)
            
            with open(filepath, 'r') as f:
                content = f.read()
            
            # Reemplazar 'metadata' por 'campaign_metadata' o similar
            if 'metadata' in content:
                # Determinar el nombre apropiado basado en el archivo
                if 'campaign' in filename:
                    new_content = content.replace('metadata', 'campaign_metadata')
                elif 'landing' in filename:
                    new_content = content.replace('metadata', 'landing_metadata')
                elif 'user' in filename:
                    new_content = content.replace('metadata', 'user_metadata')
                else:
                    new_content = content.replace('metadata', 'entity_metadata')
                
                with open(filepath, 'w') as f:
                    f.write(new_content)
                print(f"✅ Corregido: {filename}")
            else:
                print(f"ℹ️  Sin cambios: {filename}")

if __name__ == "__main__":
    print("🔧 Corrigiendo nombres reservados en modelos...")
    fix_reserved_names()
    print("✅ Corrección completada!")
