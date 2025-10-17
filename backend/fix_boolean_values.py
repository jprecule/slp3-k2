#!/usr/bin/env python3
"""
Script para corregir valores booleanos en todos los modelos SQLAlchemy
"""

import os
import re

def fix_boolean_values():
    """Corregir valores booleanos en todos los modelos"""
    entities_dir = "/app/src/app/domain/entities"
    
    for filename in os.listdir(entities_dir):
        if filename.endswith('.py') and filename != '__init__.py' and filename != 'base.py':
            filepath = os.path.join(entities_dir, filename)
            
            with open(filepath, 'r') as f:
                content = f.read()
            
            # Reemplazar 'true' por 'True' y 'false' por 'False'
            new_content = content.replace('default=true', 'default=True')
            new_content = new_content.replace('default=false', 'default=False')
            
            # Solo escribir si hubo cambios
            if new_content != content:
                with open(filepath, 'w') as f:
                    f.write(new_content)
                print(f"✅ Corregido: {filename}")
            else:
                print(f"ℹ️  Sin cambios: {filename}")

if __name__ == "__main__":
    print("🔧 Corrigiendo valores booleanos en modelos...")
    fix_boolean_values()
    print("✅ Corrección completada!")
