# Directrices de Prevención de Errores de Configuración
**Fecha:** 08/10/2025  
**Autor:** Rio Ancho SpA  
**Propósito:** Establecer estándares y verificaciones para prevenir errores comunes de configuración en desarrollo Docker, variables de entorno, y sincronización de código.  
**Alcance:** Sistemas independientes con Docker Compose, FastAPI + React + PostgreSQL

> Este documento complementa las directrices principales de arquitectura y desarrollo, con foco específico en **prevención de errores de configuración** que pueden causar pérdida de tiempo y frustración en el equipo.

---

## 1. Principios Rectores de Configuración

### 1.1 Explícito sobre Implícito
- **Nunca asumir** que el sistema "completará" o "inferirá" configuraciones
- **Siempre declarar** valores completos y explícitos
- **Documentar** el formato esperado de cada variable

### 1.2 Verificación Temprana
- **Validar configuraciones** al inicio del desarrollo
- **Fallar rápido** si una configuración es inválida
- **Incluir healthchecks** para detectar problemas de configuración

### 1.3 Consistencia Entre Entornos
- **Mismo formato** de configuración en DEV, QA, STG, PROD
- **Plantillas claras** en `.env.example`
- **Documentación actualizada** cuando cambia una configuración

---

## 2. Docker Compose: Configuración de Volúmenes

### 2.1 Regla Oro: Código en Volumen, Dependencias en Volumen Nombrado

**❌ NUNCA hacer esto en desarrollo:**
```yaml
# ❌ MAL: Solo dependencias, el código no se sincroniza
frontend:
  volumes:
    - frontend_node_modules:/app/node_modules
```

**✅ SIEMPRE hacer esto en desarrollo:**
```yaml
# ✅ BIEN: Código montado + dependencias en volumen nombrado
frontend:
  volumes:
    - ./web:/app                              # ✅ Código fuente sincronizado
    - frontend_node_modules:/app/node_modules # ✅ Dependencias aisladas
```

### 2.2 Usuario del Contenedor

**Problema:** Conflictos de permisos cuando el contenedor corre como root o usuario diferente al host.

**✅ Solución:**
```yaml
frontend:
  user: "${UID:-1000}:${GID:-1000}"  # ✅ Usuario del host
  volumes:
    - ./web:/app
```

**Alternativa para múltiples desarrolladores:**
```bash
# En .env
UID=$(id -u)
GID=$(id -g)
```

```yaml
frontend:
  user: "${UID}:${GID}"
```

### 2.3 Checklist de Volúmenes Docker

**Antes de iniciar desarrollo:**

- [ ] El código fuente (backend/frontend) está montado como volumen
- [ ] Las dependencias (`node_modules`, `__pycache__`) están en volúmenes nombrados
- [ ] El usuario del contenedor coincide con el del host
- [ ] Los volúmenes de datos persistentes (DB, logs) están declarados
- [ ] Se probó que HMR/Hot Reload funciona (hacer cambio trivial y verificar)

### 2.4 Estructura Estándar de Volúmenes

```yaml
services:
  backend:
    volumes:
      - ./backend:/app                        # ✅ Código fuente
      - backend_venv:/app/.venv               # ✅ Virtual env (si aplica)
      - backend_logs:/app/logs                # ✅ Logs persistentes

  frontend:
    volumes:
      - ./web:/app                            # ✅ Código fuente
      - frontend_node_modules:/app/node_modules  # ✅ Dependencias
      - frontend_dist:/app/dist               # ⚠️ Solo si necesitas persistir build

  postgres:
    volumes:
      - postgres_data:/var/lib/postgresql/data  # ✅ Datos persistentes
      - ./backend/alembic/init.sql:/docker-entrypoint-initdb.d/init.sql  # ✅ Scripts init

volumes:
  backend_venv:
  backend_logs:
  frontend_node_modules:
  postgres_data:
```

---

## 3. Variables de Entorno: URLs y Endpoints

### 3.1 Regla de URLs Completas

**❌ NUNCA:**
```bash
# ❌ MAL: URL incompleta, falta prefijo
VITE_API_URL=http://localhost:8000

# ❌ MAL: URL sin protocolo
API_URL=localhost:8000/api/v1

# ❌ MAL: Fragmentos que requieren concatenación
API_HOST=localhost
API_PORT=8000
API_PREFIX=/api/v1
```

**✅ SIEMPRE:**
```bash
# ✅ BIEN: URL completa con protocolo, host, puerto y prefijo
VITE_API_URL=http://localhost:8000/api/v1

# ✅ BIEN: URLs completas para cada entorno
# DEV
VITE_API_URL=http://localhost:8000/api/v1
# QA
VITE_API_URL=https://qa.sistema.rioancho.cl/api/v1
# PROD
VITE_API_URL=https://api.sistema.rioancho.cl/api/v1
```

### 3.2 Documentación de Variables en `.env.example`

**❌ Documentación insuficiente:**
```bash
# ❌ MAL: Sin descripción ni ejemplo real
VITE_API_URL=
DATABASE_URL=
JWT_SECRET=
```

**✅ Documentación completa:**
```bash
# ============================================================================
# FRONTEND - Variables de entorno para React + Vite
# ============================================================================

# URL completa de la API del backend (DEBE incluir el prefijo /api/v1)
# Formato: http(s)://host:puerto/api/version
# Ejemplo DEV: http://localhost:8000/api/v1
# ⚠️ IMPORTANTE: Si falta /api/v1, las peticiones fallarán con 404
VITE_API_URL=http://localhost:8000/api/v1

# Nombre de la aplicación (aparece en el título y headers)
VITE_APP_NAME=Sistema de Landing Pages

# ============================================================================
# BACKEND - Variables de entorno para FastAPI
# ============================================================================

# URL de conexión a PostgreSQL
# Formato: postgresql://usuario:contraseña@host:puerto/nombre_db
DATABASE_URL=postgresql://slp3_user:slp3_password@postgres:5432/slp3

# Secreto para firmar tokens JWT (cambiar en producción, mínimo 32 caracteres)
# Generar con: openssl rand -hex 32
JWT_SECRET=your-jwt-secret-key-change-in-production-use-openssl-rand-hex-32

# URL de Redis para caché y colas
REDIS_URL=redis://redis:6379/0

# Entorno de ejecución (development, staging, production)
ENVIRONMENT=development

# Nivel de logs (DEBUG, INFO, WARNING, ERROR, CRITICAL)
LOG_LEVEL=INFO
```

### 3.3 Validación de Variables de Entorno al Inicio

**Backend (FastAPI):**

```python
# backend/src/app/config.py
from pydantic_settings import BaseSettings
from pydantic import Field, validator

class Settings(BaseSettings):
    database_url: str = Field(..., description="PostgreSQL connection URL")
    jwt_secret: str = Field(..., min_length=32, description="JWT signing secret")
    api_prefix: str = Field(default="/api/v1", description="API route prefix")
    
    @validator('database_url')
    def validate_database_url(cls, v):
        if not v.startswith(('postgresql://', 'postgresql+asyncpg://')):
            raise ValueError("DATABASE_URL must start with postgresql://")
        return v
    
    @validator('jwt_secret')
    def validate_jwt_secret(cls, v):
        if v == 'your-jwt-secret-key-change-in-production':
            raise ValueError("JWT_SECRET must be changed from default value!")
        return v
    
    class Config:
        env_file = '.env'
        case_sensitive = False

settings = Settings()
```

**Frontend (React/Vite):**

```typescript
// web/src/config/env.ts
interface EnvConfig {
  apiUrl: string
  appName: string
}

function validateEnv(): EnvConfig {
  const apiUrl = import.meta.env.VITE_API_URL
  const appName = import.meta.env.VITE_APP_NAME || 'SLP3'
  
  // Validar que VITE_API_URL existe
  if (!apiUrl) {
    throw new Error(
      'VITE_API_URL is not defined. Check your .env file and docker-compose.yml'
    )
  }
  
  // Validar que incluye el prefijo /api/v1
  if (!apiUrl.includes('/api/v')) {
    console.warn(
      '⚠️ VITE_API_URL may be incorrect. Expected format: http://host:port/api/v1'
    )
  }
  
  // Validar que es una URL válida
  try {
    new URL(apiUrl)
  } catch (error) {
    throw new Error(`VITE_API_URL is not a valid URL: ${apiUrl}`)
  }
  
  console.log('✅ Environment validated:', { apiUrl, appName })
  
  return { apiUrl, appName }
}

export const env = validateEnv()
```

---

## 4. Verificación de Sincronización de Código

### 4.1 Problema: Código Desactualizado en Contenedor

**Síntomas:**
- Cambios no se reflejan en el navegador
- Logs agregados no aparecen en la consola
- Hard reload no ayuda
- Números de línea de error no coinciden con el código actual

**Causas:**
- Volumen no montado correctamente
- Caché del navegador
- Contenedor corriendo código antiguo

### 4.2 Procedimiento de Verificación de Sincronización

**Paso 1: Agregar log distintivo**
```typescript
// Agregar al inicio del componente problemático
console.log('🔍 VERIFICACION: UsersPage v2.0 cargado - ' + new Date().toISOString())
```

**Paso 2: Reiniciar contenedor y verificar**
```bash
docker-compose restart frontend
# Esperar 5 segundos
docker-compose logs frontend --tail=20
```

**Paso 3: Hard reload en navegador**
- Firefox/Chrome: `Ctrl + Shift + R`
- O: DevTools (F12) → Click derecho en reload → "Empty Cache and Hard Reload"

**Paso 4: Verificar log en consola**
- Abrir consola del navegador (F12)
- Buscar el log distintivo
- ✅ Si aparece: código sincronizado correctamente
- ❌ Si no aparece: continuar con Paso 5

**Paso 5: Comparar archivos (host vs contenedor)**
```bash
# Ver archivo en el host
cat web/src/pages/users/UsersPage.tsx | head -20

# Ver archivo en el contenedor
docker-compose exec frontend cat /app/src/pages/users/UsersPage.tsx | head -20

# Comparar con diff
diff <(cat web/src/pages/users/UsersPage.tsx) \
     <(docker-compose exec frontend cat /app/src/pages/users/UsersPage.tsx)
```

**Paso 6: Si los archivos son diferentes**
```bash
# ❌ Los archivos son diferentes → Problema de volumen

# Verificar configuración de volúmenes
docker-compose config | grep -A 10 "volumes:"

# Verificar que el volumen está montado correctamente
docker inspect slp3-frontend | grep -A 20 "Mounts"

# Si el volumen no está montado:
# 1. Agregar - ./web:/app a docker-compose.yml
# 2. docker-compose down
# 3. docker-compose up -d
```

### 4.3 Script de Verificación Automatizada

**Agregar a `scripts/verify-sync.sh`:**

```bash
#!/bin/bash
# Script de verificación de sincronización de código

set -e

echo "🔍 Verificando sincronización de código..."

# Crear archivo de prueba con timestamp
TIMESTAMP=$(date +%s)
TEST_FILE="web/src/.sync-test-${TIMESTAMP}.tmp"
echo "TEST_${TIMESTAMP}" > "$TEST_FILE"

echo "📝 Archivo de prueba creado: $TEST_FILE"

# Esperar que el volumen se sincronice
sleep 2

# Verificar que el archivo existe en el contenedor
if docker-compose exec -T frontend cat "/app/src/.sync-test-${TIMESTAMP}.tmp" 2>/dev/null | grep -q "TEST_${TIMESTAMP}"; then
  echo "✅ Sincronización OK: El código del host se refleja en el contenedor"
  rm "$TEST_FILE"
  exit 0
else
  echo "❌ ERROR: El código NO está sincronizado"
  echo "   El archivo creado en el host NO existe en el contenedor"
  echo ""
  echo "Posibles causas:"
  echo "  1. El volumen no está montado en docker-compose.yml"
  echo "  2. El contenedor no se ha reiniciado después de cambiar docker-compose.yml"
  echo ""
  echo "Solución:"
  echo "  1. Verificar que docker-compose.yml tiene: - ./web:/app"
  echo "  2. Ejecutar: docker-compose down && docker-compose up -d"
  rm "$TEST_FILE"
  exit 1
fi
```

Hacer el script ejecutable:
```bash
chmod +x scripts/verify-sync.sh
```

Ejecutar la verificación:
```bash
./scripts/verify-sync.sh
```

---

## 5. Prevención de Duplicación y Contradicciones

### 5.1 Problema: Configuraciones Duplicadas o Contradictorias

**Ejemplos comunes:**
- Variables definidas en `.env` Y en `docker-compose.yml`
- Rutas de API definidas en múltiples archivos con valores diferentes
- Servicios con URLs hardcodeadas en lugar de usar configuración

### 5.2 Principio: Fuente Única de Verdad (Single Source of Truth)

**Jerarquía de configuración:**

```
1. .env (desarrollo local)
   ↓
2. docker-compose.yml (referencia .env)
   ↓
3. Código de aplicación (usa variables de entorno)
```

**❌ NUNCA:**
```typescript
// ❌ MAL: URL hardcodeada
const API_URL = 'http://localhost:8000/api/v1'

// ❌ MAL: Múltiples URLs definidas
const API_URL_DEV = 'http://localhost:8000/api/v1'
const API_URL_QA = 'https://qa.api.com/api/v1'
const API_URL_PROD = 'https://api.com/api/v1'

// ❌ MAL: Lógica condicional según entorno
const API_URL = process.env.NODE_ENV === 'production'
  ? 'https://api.com/api/v1'
  : 'http://localhost:8000/api/v1'
```

**✅ SIEMPRE:**
```typescript
// ✅ BIEN: Una sola fuente de verdad
const API_URL = import.meta.env.VITE_API_URL

// ✅ Validar que existe
if (!API_URL) {
  throw new Error('VITE_API_URL must be defined in environment')
}
```

### 5.3 Checklist Anti-Duplicación

**Antes de cada commit:**

- [ ] No hay URLs hardcodeadas en el código
- [ ] No hay valores de configuración duplicados entre archivos
- [ ] Las variables de entorno tienen un nombre consistente entre servicios
- [ ] `.env.example` está actualizado con todas las variables necesarias
- [ ] La documentación refleja las variables de entorno actuales

### 5.4 Herramienta: Detector de Configuraciones Hardcodeadas

**Script `scripts/detect-hardcoded-config.sh`:**

```bash
#!/bin/bash
# Detectar configuraciones hardcodeadas en el código

echo "🔍 Buscando configuraciones hardcodeadas..."

ISSUES_FOUND=0

# Buscar URLs hardcodeadas
echo ""
echo "🔗 URLs hardcodeadas:"
if grep -r "http://localhost:[0-9]" web/src/ backend/src/ --include="*.ts" --include="*.tsx" --include="*.py" 2>/dev/null; then
  ISSUES_FOUND=$((ISSUES_FOUND + 1))
fi

# Buscar credenciales hardcodeadas
echo ""
echo "🔑 Posibles credenciales hardcodeadas:"
if grep -r -E "(password|secret|api_key|token)['\"]?\s*[:=]\s*['\"][^'\"]{8,}" web/src/ backend/src/ --include="*.ts" --include="*.tsx" --include="*.py" 2>/dev/null; then
  ISSUES_FOUND=$((ISSUES_FOUND + 1))
fi

# Buscar configuraciones de base de datos hardcodeadas
echo ""
echo "🗄️ URLs de base de datos hardcodeadas:"
if grep -r "postgresql://" backend/src/ --include="*.py" 2>/dev/null; then
  ISSUES_FOUND=$((ISSUES_FOUND + 1))
fi

if [ $ISSUES_FOUND -eq 0 ]; then
  echo ""
  echo "✅ No se encontraron configuraciones hardcodeadas"
  exit 0
else
  echo ""
  echo "❌ Se encontraron $ISSUES_FOUND tipos de configuraciones hardcodeadas"
  echo "   Por favor, mover estas configuraciones a variables de entorno"
  exit 1
fi
```

---

## 6. Healthchecks y Validación de Configuración

### 6.1 Healthchecks Obligatorios

**Todos los servicios en `docker-compose.yml` DEBEN tener healthcheck:**

```yaml
services:
  backend:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
  
  frontend:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:3001"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 20s
  
  postgres:
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}"]
      interval: 10s
      timeout: 5s
      retries: 5
```

### 6.2 Endpoint de Health en Backend

**Incluir información de configuración:**

```python
# backend/src/app/api/health.py
from fastapi import APIRouter
from datetime import datetime

router = APIRouter()

@router.get('/health')
def health_check():
    """Endpoint de health check con información de configuración"""
    return {
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'service': 'slp3-backend',
        'version': '1.0.0',
        'config': {
            'api_prefix': settings.api_prefix,
            'environment': settings.environment,
            'database_connected': check_database_connection(),
            'redis_connected': check_redis_connection()
        }
    }
```

### 6.3 Verificación de Health al Inicio

**Agregar a `scripts/wait-for-services.sh`:**

```bash
#!/bin/bash
# Esperar a que todos los servicios estén healthy

set -e

echo "⏳ Esperando a que los servicios estén listos..."

MAX_ATTEMPTS=30
ATTEMPT=0

while [ $ATTEMPT -lt $MAX_ATTEMPTS ]; do
  ATTEMPT=$((ATTEMPT + 1))
  
  # Verificar backend
  if ! curl -sf http://localhost:8000/health > /dev/null 2>&1; then
    echo "⏳ Intento $ATTEMPT/$MAX_ATTEMPTS - Backend no disponible aún..."
    sleep 2
    continue
  fi
  
  # Verificar frontend
  if ! curl -sf http://localhost:3001 > /dev/null 2>&1; then
    echo "⏳ Intento $ATTEMPT/$MAX_ATTEMPTS - Frontend no disponible aún..."
    sleep 2
    continue
  fi
  
  echo "✅ Todos los servicios están listos!"
  exit 0
done

echo "❌ Timeout esperando servicios después de $MAX_ATTEMPTS intentos"
echo "   Verificar logs: docker-compose logs"
exit 1
```

---

## 7. Documentación y Onboarding

### 7.1 README_DEV.md Requerido

**Cada sistema DEBE tener un `README_DEV.md` con:**

```markdown
# Guía de Desarrollo - [Nombre del Sistema]

## 🚀 Inicio Rápido

### 1. Prerequisitos
- Docker 20.10+
- Docker Compose 2.0+
- Git

### 2. Configuración Inicial

\`\`\`bash
# Clonar repositorio
git clone <repo-url>
cd <sistema-x>

# Copiar archivo de entorno
cp .env.example .env

# ⚠️ IMPORTANTE: Editar .env y cambiar valores de producción
# Especialmente: JWT_SECRET, POSTGRES_PASSWORD

# Iniciar servicios
docker-compose up -d

# Esperar a que estén listos
./scripts/wait-for-services.sh

# Aplicar migraciones
docker-compose exec backend alembic upgrade head

# Cargar datos de prueba (solo DEV)
docker-compose exec backend python -m src.app.seeds.load_dev_data
\`\`\`

### 3. Verificar que Todo Funciona

\`\`\`bash
# Verificar sincronización de código
./scripts/verify-sync.sh

# Abrir en navegador
open http://localhost:3001

# Hacer un cambio trivial
echo "// Test" >> web/src/App.tsx

# Verificar que el navegador se actualiza automáticamente (< 2s)
\`\`\`

## 🔧 Variables de Entorno Críticas

### VITE_API_URL
- **Descripción:** URL completa de la API del backend
- **Formato:** `http(s)://host:puerto/api/v1`
- **Ejemplo DEV:** `http://localhost:8000/api/v1`
- **⚠️ IMPORTANTE:** DEBE incluir `/api/v1`, de lo contrario las peticiones fallarán con 404

### DATABASE_URL
- **Descripción:** URL de conexión a PostgreSQL
- **Formato:** `postgresql://usuario:contraseña@host:puerto/nombre_db`
- **Ejemplo DEV:** `postgresql://slp3_user:slp3_password@postgres:5432/slp3`

[... continuar con todas las variables ...]

## 🐛 Troubleshooting

### Los cambios no se reflejan en el navegador

1. Verificar que el volumen está montado:
   \`\`\`bash
   docker-compose config | grep -A 5 "volumes:"
   # Debe mostrar: - ./web:/app
   \`\`\`

2. Reiniciar frontend:
   \`\`\`bash
   docker-compose restart frontend
   \`\`\`

3. Hard reload en navegador: `Ctrl + Shift + R`

### Errores 404 en peticiones al backend

1. Verificar VITE_API_URL:
   \`\`\`bash
   docker-compose exec frontend env | grep VITE_API_URL
   # Debe mostrar: http://localhost:8000/api/v1 (con /api/v1)
   \`\`\`

2. Verificar logs del backend:
   \`\`\`bash
   docker-compose logs backend | grep "404"
   \`\`\`

[... continuar con otros problemas comunes ...]
```

### 7.2 Onboarding Checklist

**Para cada nuevo desarrollador:**

- [ ] Leer `README_DEV.md` completo
- [ ] Configurar `.env` correctamente
- [ ] Ejecutar `docker-compose up` exitosamente
- [ ] Ejecutar `./scripts/verify-sync.sh` ✅
- [ ] Hacer un cambio trivial y verificar HMR
- [ ] Ejecutar suite de tests y verificar que pasan
- [ ] Revisar logs de todos los servicios
- [ ] Acceder a la aplicación en navegador y probar CRUD básico

---

## 8. Integración con CI/CD

### 8.1 Validación de Configuración en CI

**Agregar a `.github/workflows/ci.yml` (o equivalente):**

```yaml
name: CI

on: [push, pull_request]

jobs:
  validate-config:
    name: Validar Configuración
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Verificar .env.example actualizado
        run: |
          # Verificar que todas las variables en docker-compose.yml
          # están documentadas en .env.example
          ./scripts/validate-env-example.sh
      
      - name: Detectar configuraciones hardcodeadas
        run: |
          ./scripts/detect-hardcoded-config.sh
      
      - name: Validar docker-compose.yml
        run: |
          docker-compose config > /dev/null
          echo "✅ docker-compose.yml es válido"
```

### 8.2 Script de Validación de `.env.example`

**`scripts/validate-env-example.sh`:**

```bash
#!/bin/bash
# Validar que .env.example está completo

set -e

echo "🔍 Validando .env.example..."

# Extraer variables de docker-compose.yml
COMPOSE_VARS=$(grep -oP '(?<=\$\{)[A-Z_]+(?=[\}:])' docker-compose.yml | sort -u)

# Extraer variables de .env.example
EXAMPLE_VARS=$(grep -oP '^[A-Z_]+(?==)' .env.example | sort -u)

MISSING=0

for VAR in $COMPOSE_VARS; do
  if ! echo "$EXAMPLE_VARS" | grep -q "^$VAR$"; then
    echo "❌ Variable faltante en .env.example: $VAR"
    MISSING=$((MISSING + 1))
  fi
done

if [ $MISSING -eq 0 ]; then
  echo "✅ .env.example está completo"
  exit 0
else
  echo ""
  echo "❌ Faltan $MISSING variables en .env.example"
  echo "   Por favor agregar estas variables con documentación y ejemplos"
  exit 1
fi
```

---

## 9. Checklist de Cumplimiento

### 9.1 Antes de Hacer Commit

- [ ] No hay URLs hardcodeadas en el código
- [ ] No hay credenciales hardcodeadas
- [ ] Las variables de entorno están en `.env`, no en el código
- [ ] `.env.example` está actualizado
- [ ] No hay archivos `.env` en el commit (están en `.gitignore`)

### 9.2 Antes de Abrir PR

- [ ] `docker-compose.yml` tiene volúmenes de código montados (./web:/app, ./backend:/app)
- [ ] Todos los servicios tienen healthchecks
- [ ] `README_DEV.md` está actualizado
- [ ] Scripts de verificación pasan: `./scripts/verify-sync.sh`, `./scripts/detect-hardcoded-config.sh`
- [ ] Tests pasan localmente
- [ ] HMR/Hot Reload funciona correctamente

### 9.3 Antes de Release

- [ ] Todas las variables de entorno están documentadas
- [ ] `.env.example` refleja todas las variables necesarias
- [ ] No hay configuraciones hardcodeadas detectadas por CI
- [ ] Healthchecks funcionan en todos los entornos
- [ ] Documentación de troubleshooting está actualizada
- [ ] Se probó el onboarding con un nuevo desarrollador

---

## 10. Métricas de Calidad de Configuración

### 10.1 Indicadores

| Métrica | Meta | Medición |
|---------|------|----------|
| Tiempo de onboarding | < 30 min | Tiempo desde clonar repo hasta app corriendo |
| Configuraciones hardcodeadas | 0 | Ejecución de `detect-hardcoded-config.sh` |
| Variables sin documentar | 0 | Comparar `.env.example` vs `docker-compose.yml` |
| Healthchecks fallidos | 0 | `docker-compose ps` después de `up` |
| Incidentes de configuración | < 1/mes | Tracking de issues relacionados con config |

### 10.2 Revisión Periódica

**Cada sprint/mes:**
- [ ] Revisar incidentes relacionados con configuración
- [ ] Actualizar scripts de verificación si es necesario
- [ ] Validar que la documentación sigue siendo precisa
- [ ] Probar onboarding con desarrollador nuevo o existente

---

## 11. Resumen de Reglas de Oro

### 🥇 Top 10 Reglas de Configuración

1. **Volúmenes de código:** SIEMPRE montar `./web:/app` y `./backend:/app` en DEV
2. **URLs completas:** Las variables de entorno de API deben incluir protocolo, host, puerto y prefijo
3. **Fuente única de verdad:** No duplicar configuraciones entre archivos
4. **Documentación explícita:** `.env.example` debe tener descripción y ejemplos de cada variable
5. **Validación temprana:** Validar configuraciones al inicio de la aplicación
6. **Healthchecks obligatorios:** Todos los servicios deben tener healthcheck en `docker-compose.yml`
7. **Usuario del host:** Ejecutar contenedores con el UID/GID del desarrollador
8. **Verificación de sincronización:** Probar que HMR funciona antes de iniciar desarrollo
9. **Sin hardcoding:** Nunca hardcodear URLs, credenciales o configuraciones en el código
10. **Scripts de verificación:** Mantener scripts actualizados y ejecutarlos en CI

---

## 12. Referencias

- [Documento de Análisis de Problemas](../docs/ANALISIS_PROBLEMAS_CONEXION_FRONTEND_BACKEND.md)
- [Arquitectura de Software - Rio Ancho SpA](./arquitectura_software_rioancho.md)
- [Directrices de Desarrollo](./directrices3.md)
- [Directrices de Pruebas](./directrices_test.md)
- [12-Factor App](https://12factor.net/)
- [Docker Compose Best Practices](https://docs.docker.com/compose/compose-file/compose-file-v3/)

---

**Documento generado el:** 08/10/2025  
**Revisado por:** Equipo de Desarrollo Rio Ancho SpA  
**Próxima revisión:** Trimestral  

---

**Fin del documento — Directrices de Prevención de Errores de Configuración.**

