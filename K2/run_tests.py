#!/usr/bin/env python3
"""
Script para ejecutar tests del Project Starter Kit
"""

import sys
import os
import subprocess
from pathlib import Path

def run_tests():
    """Ejecuta todos los tests"""
    print("🧪 Ejecutando tests del Project Starter Kit...")
    
    # Cambiar al directorio del proyecto
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    # Ejecutar tests
    try:
        result = subprocess.run([
            sys.executable, "-m", "unittest", 
            "tests.test_generators", "-v"
        ], capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("Errores:", result.stderr)
        
        if result.returncode == 0:
            print("✅ Todos los tests pasaron correctamente")
            return True
        else:
            print("❌ Algunos tests fallaron")
            return False
            
    except Exception as e:
        print(f"❌ Error ejecutando tests: {e}")
        return False

def run_specific_test(test_name):
    """Ejecuta un test específico"""
    print(f"🧪 Ejecutando test específico: {test_name}")
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "unittest", 
            f"tests.test_generators.{test_name}", "-v"
        ], capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("Errores:", result.stderr)
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ Error ejecutando test específico: {e}")
        return False

def main():
    """Función principal"""
    if len(sys.argv) > 1:
        test_name = sys.argv[1]
        success = run_specific_test(test_name)
    else:
        success = run_tests()
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
