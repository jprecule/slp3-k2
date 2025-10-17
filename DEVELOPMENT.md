# Guía de Desarrollo - Sistema LP3 v.K2-0.1

## 🎯 Introducción

Esta guía explica cómo desarrollar nuevas funcionalidades en el Sistema LP3 v.K2-0.1 utilizando la metodología K2 (Coherencia Frontend-Backend). K2 garantiza que el frontend y backend estén siempre sincronizados mediante generación automática de código.

## 🏗️ Arquitectura K2

### Principios Fundamentales

1. **Modelo de Datos Central** - `data-model.json` es la fuente única de verdad
2. **Generación Automática** - Todo el código se genera desde el modelo
3. **Coherencia Garantizada** - Frontend y backend siempre sincronizados
4. **Validación Continua** - Validadores automáticos verifican la integridad

### Flujo de Desarrollo K2

```mermaid
graph TD
    A[Modificar data-model.json] --> B[Ejecutar Generadores]
    B --> C[Validar Cambios]
    C --> D[Testing]
    D --> E[Deploy]
    E --> F[Documentar]
```

## 📁 Estructura del Proyecto

```
SLP3-K2/
├── backend/
│   ├── src/app/
│   │   ├── api/v1/          # Endpoints FastAPI (generados)
│   │   ├── domain/entities/ # Modelos SQLAlchemy (generados)
│   │   ├── schemas/        # Schemas Pydantic (generados)
│   │   ├── services/       # Servicios de negocio (generados)
│   │   ├── repositories/   # Repositorios (generados)
│   │   ├── auth.py         # Autenticación (manual)
│   │   ├── database.py     # Configuración BD (manual)
│   │   └── main.py         # App principal (manual)
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/     # Componentes React (generados)
│   │   ├── pages/         # Páginas (generadas)
│   │   ├── services/      # Servicios API (generados)
│   │   ├── types/         # Tipos TypeScript (generados)
│   │   ├── App.tsx        # App principal (manual)
│   │   └── main.tsx       # Entry point (manual)
│   ├── Dockerfile
│   └── package.json
├── K2/                    # Metodología K2
│   ├── 01-TEMPLATES/      # Plantillas y modelos
│   ├── 04-GENERATORS/     # Generadores de código
│   └── SLP3-INTEGRATION-GUIDE.md
└── docker-compose.yml
```

## 🔧 Configuración del Entorno

### Prerrequisitos

```bash
# Instalar Docker y Docker Compose
sudo apt-get update
sudo apt-get install docker.io docker-compose

# Verificar instalación
docker --version
docker-compose --version
```

### Configuración Inicial

```bash
# Clonar y configurar
git clone <repository-url>
cd SLP3-K2

# Crear archivo de entorno
cp env.example .env

# Levantar servicios
docker-compose up -d

# Verificar estado
docker-compose ps
```

### Variables de Entorno

**Backend (.env):**
```bash
DATABASE_URL=postgresql://slp3_user:slp3_password@localhost:5432/slp3_k2
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=http://localhost:3001
ENVIRONMENT=development
```

**Frontend (.env):**
```bash
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=Sistema LP3 v.K2-0.1
```

## 🚀 Desarrollo con K2

### 1. Modificar el Modelo de Datos

**Archivo:** `K2/01-TEMPLATES/data-model.json`

```json
{
  "entities": [
    {
      "name": "Company",
      "table_name": "companies",
      "fields": [
        {
          "name": "id",
          "type": "uuid",
          "primary_key": true,
          "auto_generate": true
        },
        {
          "name": "name",
          "type": "string",
          "max_length": 255,
          "required": true
        }
      ]
    }
  ]
}
```

### 2. Ejecutar Generadores

**Backend:**
```bash
cd K2

# Generar modelos SQLAlchemy
python 04-GENERATORS/generate-models-sqlalchemy.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/backend/src/app/domain/entities/

# Generar schemas Pydantic
python 04-GENERATORS/generate-schemas-from-model.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/backend/src/app/schemas/

# Generar repositorios
python 04-GENERATORS/generate-repositories.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/backend/src/app/repositories/

# Generar servicios
python 04-GENERATORS/generate-services.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/backend/src/app/services/

# Generar endpoints
python 04-GENERATORS/generate-endpoints.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/backend/src/app/api/v1/
```

**Frontend:**
```bash
# Generar tipos TypeScript
python 04-GENERATORS/generate-types-from-model.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/frontend/src/types/

# Generar servicios API
python 04-GENERATORS/generate-api-services.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/frontend/src/services/

# Generar componentes React
python 04-GENERATORS/generate-react-components.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/frontend/src/components/

# Generar páginas React
python 04-GENERATORS/generate-react-pages.py \
  --input 01-TEMPLATES/data-model.json \
  --output ../SLP3-K2/frontend/src/pages/
```

### 3. Validar Cambios

```bash
# Validación completa
python 04-GENERATORS/validate-all.py

# Validaciones específicas
python 04-GENERATORS/validate-schemas.py
python 04-GENERATORS/validate-coherence.py
python 04-GENERATORS/validate-database-sync.py
```

### 4. Actualizar Base de Datos

```bash
# Reiniciar backend para aplicar cambios
docker-compose restart backend

# Verificar logs
docker-compose logs backend
```

## 🧪 Testing

### Testing Backend

```bash
# Ejecutar tests
cd SLP3-K2/backend
pytest tests/ -v

# Tests con cobertura
pytest tests/ --cov=src --cov-report=html
```

### Testing Frontend

```bash
# Tests unitarios
cd SLP3-K2/frontend
npm test

# Tests E2E
npm run test:e2e
```

### Testing Manual

**Checklist Backend:**
- [ ] API responde en `/docs`
- [ ] Endpoints CRUD funcionan
- [ ] Autenticación funciona
- [ ] Base de datos conecta
- [ ] Validaciones funcionan

**Checklist Frontend:**
- [ ] Aplicación carga
- [ ] Login funciona
- [ ] Navegación funciona
- [ ] Formularios funcionan
- [ ] Tablas muestran datos

## 🔍 Debugging

### Logs del Sistema

```bash
# Ver todos los logs
docker-compose logs -f

# Logs específicos
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres
```

### Debugging Backend

```bash
# Acceder al contenedor
docker-compose exec backend bash

# Verificar base de datos
docker-compose exec postgres psql -U slp3_user -d slp3_k2 -c "\dt"
```

### Debugging Frontend

```bash
# Acceder al contenedor
docker-compose exec frontend bash

# Verificar dependencias
npm list
```

## 📊 Monitoreo

### Métricas del Sistema

**Backend:**
- Tiempo de respuesta API
- Uso de memoria
- Conexiones a BD
- Errores HTTP

**Frontend:**
- Tiempo de carga
- Errores JavaScript
- Rendimiento de componentes
- Uso de memoria

### Herramientas de Monitoreo

- **Docker Stats** - Recursos de contenedores
- **PostgreSQL Logs** - Actividad de BD
- **FastAPI Docs** - Estado de API
- **Browser DevTools** - Performance frontend

## 🚀 Deployment

### Entorno de Desarrollo

```bash
# Levantar servicios
docker-compose up -d

# Verificar estado
docker-compose ps
```

### Entorno de Producción

```bash
# Usar compose de producción
docker-compose -f docker-compose.prod.yml up -d

# Configurar variables de entorno
export DATABASE_URL=postgresql://user:pass@prod-db:5432/slp3_k2
export SECRET_KEY=production-secret-key
```

## 🔧 Mantenimiento

### Actualizaciones

**Actualizar dependencias:**
```bash
# Backend
cd SLP3-K2/backend
pip-compile requirements.in

# Frontend
cd SLP3-K2/frontend
npm update
```

**Actualizar generadores K2:**
```bash
cd K2
git pull origin main
```

### Backup y Restauración

**Backup de base de datos:**
```bash
docker-compose exec postgres pg_dump -U slp3_user slp3_k2 > backup.sql
```

**Restaurar base de datos:**
```bash
docker-compose exec -T postgres psql -U slp3_user slp3_k2 < backup.sql
```

## 📚 Recursos Adicionales

### Documentación K2

- **Metodología:** `K2/00-METHODOLOGY/`
- **Plantillas:** `K2/01-TEMPLATES/`
- **Generadores:** `K2/04-GENERATORS/`
- **Guía de Integración:** `K2/SLP3-INTEGRATION-GUIDE.md`

### Enlaces Útiles

- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **React Docs:** https://react.dev/
- **PostgreSQL Docs:** https://www.postgresql.org/docs/
- **Docker Docs:** https://docs.docker.com/

### Comandos de Referencia

```bash
# Comandos Docker útiles
docker-compose up -d          # Levantar servicios
docker-compose down           # Detener servicios
docker-compose restart <service>  # Reiniciar servicio
docker-compose logs -f <service>  # Ver logs
docker-compose exec <service> bash  # Acceder al contenedor

# Comandos K2 útiles
python 04-GENERATORS/validate-all.py  # Validar todo
python 04-GENERATORS/generate-all.py  # Generar todo
```

---

**Desarrollado con metodología K2 para máxima coherencia y mantenibilidad.**

*Última actualización: 15 de Octubre de 2025*
