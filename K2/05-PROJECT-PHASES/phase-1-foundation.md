# 🏗️ Fase 1: Fundación e Infraestructura

## 🎯 Objetivos de la Fase

### Objetivo Principal
**Configurar toda la infraestructura base del proyecto para que esté lista para el desarrollo.**

### Objetivos Específicos
- ✅ Configurar Docker Compose con todos los servicios
- ✅ Configurar base de datos PostgreSQL
- ✅ Configurar proyecto backend (FastAPI)
- ✅ Configurar proyecto frontend (React)
- ✅ Configurar proxy Nginx
- ✅ Validar que todos los servicios funcionen

---

## 📥 Inputs Requeridos

### De la Fase 0
- ✅ `project-config.json` completado
- ✅ `data-model.json` completado
- ✅ `ui-specification.json` completado
- ✅ Validaciones pasando sin errores

### Información Adicional
- **Puertos disponibles** en el sistema
- **Recursos del sistema** (RAM, CPU)
- **Variables de entorno** específicas
- **Certificados SSL** (si aplica)

---

## 🔧 Pasos Detallados

### Paso 1: Configurar Docker Compose
**Tiempo estimado: 30 minutos**

#### 1.1 Crear docker-compose.yml
```yaml
version: '3.8'

services:
  # Base de datos PostgreSQL
  postgres:
    image: postgres:15
    container_name: proyecto-postgres
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./backend/init.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER} -d ${DB_NAME}"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Backend FastAPI
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: proyecto-backend
    environment:
      - DATABASE_URL=postgresql://${DB_USER}:${DB_PASSWORD}@postgres:5432/${DB_NAME}
      - JWT_SECRET_KEY=${JWT_SECRET_KEY}
      - ENVIRONMENT=development
    volumes:
      - ./backend:/app
    ports:
      - "8000:8000"
    depends_on:
      postgres:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  # Frontend React
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: proyecto-frontend
    environment:
      - VITE_API_URL=/api/v1
      - VITE_APP_NAME=${PROJECT_NAME}
    volumes:
      - ./frontend:/app
      - frontend_node_modules:/app/node_modules
    ports:
      - "3001:3001"
    depends_on:
      - backend

  # Proxy Nginx
  nginx:
    image: nginx:alpine
    container_name: proyecto-nginx
    volumes:
      - ./ops/nginx.conf:/etc/nginx/nginx.conf
    ports:
      - "80:80"
      - "443:443"
    depends_on:
      - frontend
      - backend

volumes:
  postgres_data:
  frontend_node_modules:
```

#### 1.2 Crear .env
```bash
# Base de datos
DB_NAME=proyecto_db
DB_USER=proyecto_user
DB_PASSWORD=proyecto_password

# JWT
JWT_SECRET_KEY=tu_secret_key_muy_seguro_aqui

# Proyecto
PROJECT_NAME=Tu Proyecto
```

### Paso 2: Configurar Base de Datos
**Tiempo estimado: 20 minutos**

#### 2.1 Crear Dockerfile para Backend
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY . .

# Exponer puerto
EXPOSE 8000

# Comando por defecto
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

#### 2.2 Crear requirements.txt
```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
alembic==1.12.1
psycopg2-binary==2.9.9
pydantic==2.5.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
```

#### 2.3 Crear init.sql
```sql
-- Crear extensiones necesarias
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Crear usuario si no existe
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'proyecto_user') THEN
        CREATE ROLE proyecto_user WITH LOGIN PASSWORD 'proyecto_password';
    END IF;
END
$$;

-- Otorgar permisos
GRANT ALL PRIVILEGES ON DATABASE proyecto_db TO proyecto_user;
```

### Paso 3: Configurar Backend FastAPI
**Tiempo estimado: 45 minutos**

#### 3.1 Crear Estructura de Carpetas
```bash
mkdir -p backend/{app,app/{api,core,db,models,schemas,services}}
```

#### 3.2 Crear app/main.py
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=settings.DESCRIPTION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/health")
def health_check():
    return {"status": "healthy", "version": settings.VERSION}
```

#### 3.3 Crear app/core/config.py
```python
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Tu Proyecto"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Descripción del proyecto"
    API_V1_STR: str = "/api/v1"
    
    # Base de datos
    DATABASE_URL: str
    
    # JWT
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3001"]
    
    class Config:
        env_file = ".env"

settings = Settings()
```

#### 3.4 Crear app/db/database.py
```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### Paso 4: Configurar Frontend React
**Tiempo estimado: 30 minutos**

#### 4.1 Crear Dockerfile para Frontend
```dockerfile
FROM node:18-alpine

WORKDIR /app

# Copiar package.json
COPY package*.json ./

# Instalar dependencias
RUN npm install

# Copiar código
COPY . .

# Exponer puerto
EXPOSE 3001

# Comando por defecto
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
```

#### 4.2 Crear package.json
```json
{
  "name": "proyecto-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.8.1",
    "zustand": "^4.4.7",
    "axios": "^1.6.2"
  },
  "devDependencies": {
    "@types/react": "^18.2.43",
    "@types/react-dom": "^18.2.17",
    "@typescript-eslint/eslint-plugin": "^6.14.0",
    "@typescript-eslint/parser": "^6.14.0",
    "@vitejs/plugin-react": "^4.2.1",
    "eslint": "^8.55.0",
    "eslint-plugin-react-hooks": "^4.6.0",
    "eslint-plugin-react-refresh": "^0.4.5",
    "typescript": "^5.2.2",
    "vite": "^5.0.8"
  }
}
```

#### 4.3 Crear vite.config.ts
```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: '0.0.0.0',
    port: 3001,
    proxy: {
      '/api': {
        target: 'http://backend:8000',
        changeOrigin: true,
        secure: false,
      }
    }
  }
})
```

### Paso 5: Configurar Nginx
**Tiempo estimado: 20 minutos**

#### 5.1 Crear ops/nginx.conf
```nginx
events {
    worker_connections 1024;
}

http {
    upstream backend {
        server backend:8000;
    }
    
    upstream frontend {
        server frontend:3001;
    }
    
    server {
        listen 80;
        server_name localhost;
        
        # Proxy para API
        location /api/ {
            proxy_pass http://backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
        
        # Proxy para frontend
        location / {
            proxy_pass http://frontend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
}
```

### Paso 6: Validar Infraestructura
**Tiempo estimado: 15 minutos**

#### 6.1 Construir y Ejecutar Servicios
```bash
# Construir todos los servicios
docker-compose build

# Ejecutar servicios
docker-compose up -d

# Verificar estado
docker-compose ps
```

#### 6.2 Verificar Conectividad
```bash
# Verificar base de datos
docker-compose exec postgres pg_isready -U proyecto_user -d proyecto_db

# Verificar backend
curl http://localhost:8000/health

# Verificar frontend
curl http://localhost:3001

# Verificar nginx
curl http://localhost
```

---

## 📤 Outputs Esperados

### Servicios Ejecutándose
- ✅ **PostgreSQL**: Puerto 5432, saludable
- ✅ **Backend**: Puerto 8000, saludable
- ✅ **Frontend**: Puerto 3001, saludable
- ✅ **Nginx**: Puerto 80, funcionando

### Archivos Creados
- ✅ `docker-compose.yml` - Configuración de servicios
- ✅ `.env` - Variables de entorno
- ✅ `backend/Dockerfile` - Imagen del backend
- ✅ `backend/requirements.txt` - Dependencias Python
- ✅ `frontend/Dockerfile` - Imagen del frontend
- ✅ `frontend/package.json` - Dependencias Node.js
- ✅ `ops/nginx.conf` - Configuración del proxy

### Conectividad Verificada
- ✅ **Base de datos** conectada y accesible
- ✅ **Backend** respondiendo en `/health`
- ✅ **Frontend** sirviendo aplicación React
- ✅ **Nginx** proxy funcionando correctamente

---

## ✅ Checkpoint de Validación

### Criterios de Completitud
- [ ] **Docker Compose** configurado y funcionando
- [ ] **PostgreSQL** conectada y saludable
- [ ] **Backend** respondiendo correctamente
- [ ] **Frontend** sirviendo aplicación
- [ ] **Nginx** proxy funcionando
- [ ] **Conectividad** entre servicios verificada

### Comandos de Validación
```bash
# Verificar estado de servicios
docker-compose ps

# Verificar logs
docker-compose logs

# Verificar conectividad
curl http://localhost:8000/health
curl http://localhost:3001
curl http://localhost
```

### Criterios de Éxito
- ✅ **Todos los servicios** en estado "healthy"
- ✅ **Endpoints** respondiendo correctamente
- ✅ **Sin errores** en logs
- ✅ **Proxy** funcionando

---

## 🚨 Señales de Alerta

### ❌ Errores Comunes
- **Servicios no inician**: Revisar Dockerfiles y configuración
- **Conectividad falla**: Verificar puertos y dependencias
- **Base de datos no conecta**: Verificar credenciales y configuración
- **Proxy no funciona**: Revisar configuración de Nginx

### ❌ Problemas de Recursos
- **Memoria insuficiente**: Ajustar límites de Docker
- **Puertos ocupados**: Cambiar puertos en configuración
- **Espacio en disco**: Limpiar imágenes y volúmenes

---

## 🎯 Próximos Pasos

Una vez completada la Fase 1:

1. **Verificar** que todos los servicios estén funcionando
2. **Confirmar** conectividad entre servicios
3. **Proceder** a la Fase 2: Capa de Datos

---

## 📚 Recursos Adicionales

### Documentación de Referencia
- `03-GUIDELINES/01-golden-rules.md` - Reglas de oro
- `01-TEMPLATES/project-config.json` - Configuración del proyecto

### Comandos Útiles
```bash
# Reiniciar servicios
docker-compose restart

# Ver logs en tiempo real
docker-compose logs -f

# Limpiar todo
docker-compose down -v
docker system prune -a
```

---

## 🏆 Recompensa por Completar la Fase

### ✅ Beneficios Inmediatos
- **Infraestructura completa** y funcionando
- **Servicios comunicándose** correctamente
- **Base sólida** para el desarrollo
- **Entorno consistente** entre desarrolladores

### ✅ Beneficios a Largo Plazo
- **Desarrollo local** sin problemas de configuración
- **Deploy simplificado** con Docker
- **Escalabilidad** preparada desde el inicio
- **Mantenimiento** simplificado

**¡La Fase 1 establece la base técnica sólida para todo el proyecto!** 🎉
