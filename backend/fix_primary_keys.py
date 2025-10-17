#!/usr/bin/env python3
"""
Script para corregir las claves primarias en todos los modelos SQLAlchemy
"""

import os
import re

def fix_primary_keys():
    """Corregir claves primarias en todos los modelos"""
    entities_dir = "/app/src/app/domain/entities"
    
    # Patrón para encontrar líneas de id sin primary_key=True
    pattern = r'(\s+id = Column\(UUID\(as_uuid=True\), )([^)]*)(\))'
    
    for filename in os.listdir(entities_dir):
        if filename.endswith('.py') and filename != '__init__.py' and filename != 'base.py':
            filepath = os.path.join(entities_dir, filename)
            
            with open(filepath, 'r') as f:
                content = f.read()
            
            # Buscar y reemplazar líneas de id
            def replace_id(match):
                prefix = match.group(1)
                middle = match.group(2)
                suffix = match.group(3)
                
                # Si ya tiene primary_key=True, no hacer nada
                if 'primary_key=True' in middle:
                    return match.group(0)
                
                # Agregar primary_key=True al inicio de los parámetros
                if middle.strip():
                    new_middle = f"primary_key=True, {middle.strip()}"
                else:
                    new_middle = "primary_key=True"
                
                return f"{prefix}{new_middle}{suffix}"
            
            new_content = re.sub(pattern, replace_id, content)
            
            # Solo escribir si hubo cambios
            if new_content != content:
                with open(filepath, 'w') as f:
                    f.write(new_content)
                print(f"✅ Corregido: {filename}")
            else:
                print(f"ℹ️  Sin cambios: {filename}")

if __name__ == "__main__":
    print("🔧 Corrigiendo claves primarias en modelos...")
    fix_primary_keys()
    print("✅ Corrección completada!")
