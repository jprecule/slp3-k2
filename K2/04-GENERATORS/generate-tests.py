#!/usr/bin/env python3
"""
Generador de Tests Automáticos

Este script genera tests automáticos basados en el modelo de datos
y las especificaciones de la API.

Uso:
    python generate-tests.py [--type backend|frontend|integration] [--output tests/]
"""

import json
import argparse
import sys
from pathlib import Path
from typing import Dict, List, Any


class TestGenerator:
    """Generador de tests automáticos"""
    
    def __init__(self, input_file: str = "01-TEMPLATES/data-model.json", verbose: bool = False):
        self.input_file = Path(input_file)
        self.data_model = None
        self.verbose = verbose
        self.tests = []
    
    def load_data_model(self):
        """Carga el modelo de datos"""
        if not self.input_file.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {self.input_file}")
        
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.data_model = json.load(f)
    
    def generate_backend_tests(self) -> str:
        """Genera tests para el backend"""
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        tests = []
        
        # Imports
        tests.append("""import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db
from app.domain.entities import Base
import uuid""")
        
        tests.append("")
        
        # Configuración de test
        tests.append("""# Configuración de test
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def test_user():
    return {
        "email": "test@example.com",
        "password": "testpassword123",
        "first_name": "Test",
        "last_name": "User",
        "company_id": str(uuid.uuid4())
    }

@pytest.fixture(scope="module")
def auth_headers(client, test_user):
    # Crear usuario de prueba
    response = client.post("/api/v1/auth/register", json=test_user)
    assert response.status_code == 201
    
    # Login
    login_data = {
        "email": test_user["email"],
        "password": test_user["password"]
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 200
    
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}""")
        
        tests.append("")
        
        # Tests para cada entidad
        for entity in self.data_model.get('entities', []):
            entity_name = entity['name']
            entity_lower = entity_name.lower()
            
            tests.append(f"# Tests para {entity_name}")
            tests.append("")
            
            # Test de creación
            tests.append(f"""def test_create_{entity_lower}(client, auth_headers):
    \"\"\"Test crear {entity_lower}\"\"\"
    data = {{""")
            
            for field in entity.get('fields', []):
                field_name = field['name']
                if field_name in ['id', 'created_at', 'updated_at']:
                    continue
                
                field_type = field['type']
                if field_type == 'string':
                    tests.append(f'        "{field_name}": "test_{field_name}",')
                elif field_type == 'integer':
                    tests.append(f'        "{field_name}": 1,')
                elif field_type == 'boolean':
                    tests.append(f'        "{field_name}": True,')
                elif field_type == 'uuid':
                    tests.append(f'        "{field_name}": str(uuid.uuid4()),')
            
            tests.append("""    }
    
    response = client.post(f"/api/v1/{entity_lower}s", json=data, headers=auth_headers)
    assert response.status_code == 201
    assert response.json()["id"] is not None""")
            
            tests.append("")
            
            # Test de listado
            tests.append(f"""def test_list_{entity_lower}s(client, auth_headers):
    \"\"\"Test listar {entity_lower}s\"\"\"
    response = client.get(f"/api/v1/{entity_lower}s", headers=auth_headers)
    assert response.status_code == 200
    assert "items" in response.json()
    assert "total" in response.json()""")
            
            tests.append("")
            
            # Test de obtención por ID
            tests.append(f"""def test_get_{entity_lower}_by_id(client, auth_headers):
    \"\"\"Test obtener {entity_lower} por ID\"\"\"
    # Crear {entity_lower} primero
    data = {{""")
            
            for field in entity.get('fields', []):
                field_name = field['name']
                if field_name in ['id', 'created_at', 'updated_at']:
                    continue
                
                field_type = field['type']
                if field_type == 'string':
                    tests.append(f'        "{field_name}": "test_{field_name}",')
                elif field_type == 'integer':
                    tests.append(f'        "{field_name}": 1,')
                elif field_type == 'boolean':
                    tests.append(f'        "{field_name}": True,')
                elif field_type == 'uuid':
                    tests.append(f'        "{field_name}": str(uuid.uuid4()),')
            
            tests.append("""    }
    
    create_response = client.post(f"/api/v1/{entity_lower}s", json=data, headers=auth_headers)
    assert create_response.status_code == 201
    
    entity_id = create_response.json()["id"]
    
    # Obtener por ID
    response = client.get(f"/api/v1/{entity_lower}s/{{entity_id}}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["id"] == entity_id""")
            
            tests.append("")
            
            # Test de actualización
            tests.append(f"""def test_update_{entity_lower}(client, auth_headers):
    \"\"\"Test actualizar {entity_lower}\"\"\"
    # Crear {entity_lower} primero
    data = {{""")
            
            for field in entity.get('fields', []):
                field_name = field['name']
                if field_name in ['id', 'created_at', 'updated_at']:
                    continue
                
                field_type = field['type']
                if field_type == 'string':
                    tests.append(f'        "{field_name}": "test_{field_name}",')
                elif field_type == 'integer':
                    tests.append(f'        "{field_name}": 1,')
                elif field_type == 'boolean':
                    tests.append(f'        "{field_name}": True,')
                elif field_type == 'uuid':
                    tests.append(f'        "{field_name}": str(uuid.uuid4()),')
            
            tests.append("""    }
    
    create_response = client.post(f"/api/v1/{entity_lower}s", json=data, headers=auth_headers)
    assert create_response.status_code == 201
    
    entity_id = create_response.json()["id"]
    
    # Actualizar
    update_data = {{""")
            
            for field in entity.get('fields', []):
                field_name = field['name']
                if field_name in ['id', 'created_at', 'updated_at']:
                    continue
                
                field_type = field['type']
                if field_type == 'string':
                    tests.append(f'        "{field_name}": "updated_{field_name}",')
                elif field_type == 'integer':
                    tests.append(f'        "{field_name}": 2,')
                elif field_type == 'boolean':
                    tests.append(f'        "{field_name}": False,')
                elif field_type == 'uuid':
                    tests.append(f'        "{field_name}": str(uuid.uuid4()),')
            
            tests.append("""    }
    
    response = client.put(f"/api/v1/{entity_lower}s/{{entity_id}}", json=update_data, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["id"] == entity_id""")
            
            tests.append("")
            
            # Test de eliminación
            tests.append(f"""def test_delete_{entity_lower}(client, auth_headers):
    \"\"\"Test eliminar {entity_lower}\"\"\"
    # Crear {entity_lower} primero
    data = {{""")
            
            for field in entity.get('fields', []):
                field_name = field['name']
                if field_name in ['id', 'created_at', 'updated_at']:
                    continue
                
                field_type = field['type']
                if field_type == 'string':
                    tests.append(f'        "{field_name}": "test_{field_name}",')
                elif field_type == 'integer':
                    tests.append(f'        "{field_name}": 1,')
                elif field_type == 'boolean':
                    tests.append(f'        "{field_name}": True,')
                elif field_type == 'uuid':
                    tests.append(f'        "{field_name}": str(uuid.uuid4()),')
            
            tests.append("""    }
    
    create_response = client.post(f"/api/v1/{entity_lower}s", json=data, headers=auth_headers)
    assert create_response.status_code == 201
    
    entity_id = create_response.json()["id"]
    
    # Eliminar
    response = client.delete(f"/api/v1/{entity_lower}s/{{entity_id}}", headers=auth_headers)
    assert response.status_code == 200
    
    # Verificar que se eliminó
    get_response = client.get(f"/api/v1/{entity_lower}s/{{entity_id}}", headers=auth_headers)
    assert get_response.status_code == 404""")
            
            tests.append("")
        
        return "\n".join(tests)
    
    def generate_frontend_tests(self) -> str:
        """Genera tests para el frontend"""
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        tests = []
        
        # Imports
        tests.append("""import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import { BrowserRouter } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { vi } from 'vitest'
import * as api from '../services/api'
import { useNotification } from '../hooks/useNotification'""")
        
        tests.append("")
        
        # Configuración de test
        tests.append("""// Configuración de test
const createTestQueryClient = () => new QueryClient({
  defaultOptions: {
    queries: { retry: false },
    mutations: { retry: false },
  },
})

const TestWrapper = ({ children }: { children: React.ReactNode }) => (
  <QueryClientProvider client={createTestQueryClient()}>
    <BrowserRouter>
      {children}
    </BrowserRouter>
  </QueryClientProvider>
)

// Mock de notificaciones
vi.mock('../hooks/useNotification', () => ({
  useNotification: () => ({
    showSuccess: vi.fn(),
    showError: vi.fn(),
  }),
}))

// Mock de API
vi.mock('../services/api', () => ({
  get: vi.fn(),
  post: vi.fn(),
  put: vi.fn(),
  delete: vi.fn(),
}))""")
        
        tests.append("")
        
        # Tests para cada entidad
        for entity in self.data_model.get('entities', []):
            entity_name = entity['name']
            entity_lower = entity_name.lower()
            
            tests.append(f"// Tests para {entity_name}")
            tests.append("")
            
            # Test de renderizado de lista
            tests.append(f"""describe('{entity_name}Page', () => {{
  beforeEach(() => {{
    vi.clearAllMocks()
  }})

  it('should render {entity_lower} list', async () => {{
    const mock{entity_name}s = [
      {{
        id: '1',
        name: 'Test {entity_name}',
        is_active: true,
        created_at: '2024-01-01T00:00:00Z',
        updated_at: '2024-01-01T00:00:00Z'
      }}
    ]

    vi.mocked(api.get).mockResolvedValue({{
      data: mock{entity_name}s,
      status: 200
    }})

    render(
      <TestWrapper>
        <{entity_name}Page />
      </TestWrapper>
    )

    await waitFor(() => {{
      expect(screen.getByText('Test {entity_name}')).toBeInTheDocument()
    }})
  }})

  it('should open create {entity_lower} form', async () => {{
    vi.mocked(api.get).mockResolvedValue({{
      data: [],
      status: 200
    }})

    render(
      <TestWrapper>
        <{entity_name}Page />
      </TestWrapper>
    )

    const createButton = screen.getByText('Crear {entity_name}')
    fireEvent.click(createButton)

    await waitFor(() => {{
      expect(screen.getByText('Crear {entity_name}')).toBeInTheDocument()
    }})
  }})

  it('should create new {entity_lower}', async () => {{
    const new{entity_name} = {{
      name: 'New {entity_name}',
      is_active: true
    }}

    vi.mocked(api.get).mockResolvedValue({{
      data: [],
      status: 200
    }})

    vi.mocked(api.post).mockResolvedValue({{
      data: {{ id: '1', ...new{entity_name} }},
      status: 201
    }})

    render(
      <TestWrapper>
        <{entity_name}Page />
      </TestWrapper>
    )

    const createButton = screen.getByText('Crear {entity_name}')
    fireEvent.click(createButton)

    await waitFor(() => {{
      const nameInput = screen.getByLabelText('Nombre')
      fireEvent.change(nameInput, {{ target: {{ value: 'New {entity_name}' }} }})
    }})

    const submitButton = screen.getByText('Crear')
    fireEvent.click(submitButton)

    await waitFor(() => {{
      expect(api.post).toHaveBeenCalledWith('/{entity_lower}s', new{entity_name})
    }})
  }})

  it('should update {entity_lower}', async () => {{
    const mock{entity_name} = {{
      id: '1',
      name: 'Test {entity_name}',
      is_active: true,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z'
    }}

    vi.mocked(api.get).mockResolvedValue({{
      data: [mock{entity_name}],
      status: 200
    }})

    vi.mocked(api.put).mockResolvedValue({{
      data: {{ ...mock{entity_name}, name: 'Updated {entity_name}' }},
      status: 200
    }})

    render(
      <TestWrapper>
        <{entity_name}Page />
      </TestWrapper>
    )

    await waitFor(() => {{
      const editButton = screen.getByText('Editar')
      fireEvent.click(editButton)
    }})

    await waitFor(() => {{
      const nameInput = screen.getByLabelText('Nombre')
      fireEvent.change(nameInput, {{ target: {{ value: 'Updated {entity_name}' }} }})
    }})

    const submitButton = screen.getByText('Actualizar')
    fireEvent.click(submitButton)

    await waitFor(() => {{
      expect(api.put).toHaveBeenCalledWith('/{entity_lower}s/1', {{
        name: 'Updated {entity_name}',
        is_active: true
      }})
    }})
  }})

  it('should delete {entity_lower}', async () => {{
    const mock{entity_name} = {{
      id: '1',
      name: 'Test {entity_name}',
      is_active: true,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z'
    }}

    vi.mocked(api.get).mockResolvedValue({{
      data: [mock{entity_name}],
      status: 200
    }})

    vi.mocked(api.delete).mockResolvedValue({{
      data: {{}},
      status: 200
    }})

    render(
      <TestWrapper>
        <{entity_name}Page />
      </TestWrapper>
    )

    await waitFor(() => {{
      const deleteButton = screen.getByText('Eliminar')
      fireEvent.click(deleteButton)
    }})

    await waitFor(() => {{
      const confirmButton = screen.getByText('Confirmar')
      fireEvent.click(confirmButton)
    }})

    await waitFor(() => {{
      expect(api.delete).toHaveBeenCalledWith('/{entity_lower}s/1')
    }})
  }})
}})""")
            
            tests.append("")
        
        return "\n".join(tests)
    
    def generate_integration_tests(self) -> str:
        """Genera tests de integración"""
        if not self.data_model:
            raise ValueError("Modelo de datos no cargado")
        
        tests = []
        
        # Imports
        tests.append("""import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db
from app.domain.entities import Base
import uuid""")
        
        tests.append("")
        
        # Configuración de test
        tests.append("""# Configuración de test
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def test_user():
    return {
        "email": "test@example.com",
        "password": "testpassword123",
        "first_name": "Test",
        "last_name": "User",
        "company_id": str(uuid.uuid4())
    }

@pytest.fixture(scope="module")
def auth_headers(client, test_user):
    # Crear usuario de prueba
    response = client.post("/api/v1/auth/register", json=test_user)
    assert response.status_code == 201
    
    # Login
    login_data = {
        "email": test_user["email"],
        "password": test_user["password"]
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 200
    
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}""")
        
        tests.append("")
        
        # Tests de integración para cada entidad
        for entity in self.data_model.get('entities', []):
            entity_name = entity['name']
            entity_lower = entity_name.lower()
            
            tests.append(f"# Tests de integración para {entity_name}")
            tests.append("")
            
            # Test de flujo completo CRUD
            tests.append(f"""def test_{entity_lower}_crud_flow(client, auth_headers):
    \"\"\"Test flujo completo CRUD para {entity_lower}\"\"\"
    # 1. Crear
    data = {{""")
            
            for field in entity.get('fields', []):
                field_name = field['name']
                if field_name in ['id', 'created_at', 'updated_at']:
                    continue
                
                field_type = field['type']
                if field_type == 'string':
                    tests.append(f'        "{field_name}": "test_{field_name}",')
                elif field_type == 'integer':
                    tests.append(f'        "{field_name}": 1,')
                elif field_type == 'boolean':
                    tests.append(f'        "{field_name}": True,')
                elif field_type == 'uuid':
                    tests.append(f'        "{field_name}": str(uuid.uuid4()),')
            
            tests.append("""    }
    
    create_response = client.post(f"/api/v1/{entity_lower}s", json=data, headers=auth_headers)
    assert create_response.status_code == 201
    entity_id = create_response.json()["id"]
    
    # 2. Leer
    get_response = client.get(f"/api/v1/{entity_lower}s/{{entity_id}}", headers=auth_headers)
    assert get_response.status_code == 200
    assert get_response.json()["id"] == entity_id
    
    # 3. Actualizar
    update_data = {{""")
            
            for field in entity.get('fields', []):
                field_name = field['name']
                if field_name in ['id', 'created_at', 'updated_at']:
                    continue
                
                field_type = field['type']
                if field_type == 'string':
                    tests.append(f'        "{field_name}": "updated_{field_name}",')
                elif field_type == 'integer':
                    tests.append(f'        "{field_name}": 2,')
                elif field_type == 'boolean':
                    tests.append(f'        "{field_name}": False,')
                elif field_type == 'uuid':
                    tests.append(f'        "{field_name}": str(uuid.uuid4()),')
            
            tests.append("""    }
    
    update_response = client.put(f"/api/v1/{entity_lower}s/{{entity_id}}", json=update_data, headers=auth_headers)
    assert update_response.status_code == 200
    assert update_response.json()["id"] == entity_id
    
    # 4. Eliminar
    delete_response = client.delete(f"/api/v1/{entity_lower}s/{{entity_id}}", headers=auth_headers)
    assert delete_response.status_code == 200
    
    # 5. Verificar eliminación
    get_response = client.get(f"/api/v1/{entity_lower}s/{{entity_id}}", headers=auth_headers)
    assert get_response.status_code == 404""")
            
            tests.append("")
        
        return "\n".join(tests)
    
    def generate_all_tests(self, test_type: str = "backend") -> str:
        """Genera todos los tests según el tipo especificado"""
        if test_type == "backend":
            return self.generate_backend_tests()
        elif test_type == "frontend":
            return self.generate_frontend_tests()
        elif test_type == "integration":
            return self.generate_integration_tests()
        else:
            raise ValueError(f"Tipo de test no válido: {test_type}")
    
    def save_to_file(self, content: str, output_file: str):
        """Guarda el contenido en un archivo"""
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ Tests generados en: {output_path}")
    
    def print_summary(self, test_type: str):
        """Imprime resumen de la generación"""
        print("\n" + "="*60)
        print(f"RESUMEN DE GENERACIÓN DE TESTS {test_type.upper()}")
        print("="*60)
        
        if not self.data_model:
            return
        
        entities = self.data_model.get('entities', [])
        
        print(f"\n📊 Estadísticas:")
        print(f"  • Entidades procesadas: {len(entities)}")
        print(f"  • Tests generados: {len(entities) * 5}")  # 5 tests por entidad
        
        print(f"\n🔧 Tests generados por entidad:")
        for entity in entities:
            entity_name = entity['name']
            print(f"  • {entity_name}:")
            print(f"    - test_create_{entity_name.lower()}")
            print(f"    - test_list_{entity_name.lower()}s")
            print(f"    - test_get_{entity_name.lower()}_by_id")
            print(f"    - test_update_{entity_name.lower()}")
            print(f"    - test_delete_{entity_name.lower()}")
        
        print("="*60)


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description='Generador de tests automáticos')
    parser.add_argument('--input', '-i', default='01-TEMPLATES/data-model.json',
                       help='Archivo de modelo de datos de entrada')
    parser.add_argument('--type', '-t', choices=['backend', 'frontend', 'integration'],
                       default='backend', help='Tipo de tests a generar')
    parser.add_argument('--output', '-o', default='tests/',
                       help='Directorio de salida para los tests')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Mostrar información detallada')
    
    args = parser.parse_args()
    
    try:
        generator = TestGenerator(args.input, args.verbose)
        
        print(f"🚀 Generando tests {args.type}...")
        
        # Cargar modelo de datos
        generator.load_data_model()
        
        # Generar tests
        tests_content = generator.generate_all_tests(args.type)
        
        # Guardar archivo
        output_file = f"{args.output}/test_{args.type}.py"
        generator.save_to_file(tests_content, output_file)
        
        # Mostrar resumen
        if args.verbose:
            generator.print_summary(args.type)
        
        print("✅ Generación completada exitosamente")
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
