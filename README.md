# Sistema LP3 v.K2-0.1 - Documentación Completa

## Ubicación del Proyecto

Este proyecto está ubicado en: `/home/jpri/dev/SLP3-K2`

**Nota**: Este es un sistema independiente, separado del proyecto original en `/home/jpri/dev/SLP3`.

## 📋 Resumen Ejecutivo

**Sistema LP3 v.K2-0.1** es un rebuild completo del sistema original SLP3 utilizando la metodología K2 (Coherencia Frontend-Backend). El sistema está diseñado como una plataforma SaaS multiempresa para la creación, gestión y publicación de landing pages con captura de leads.

### 🎯 Estado Actual
- **✅ COMPLETAMENTE FUNCIONAL**
- **✅ Backend operativo** en `http://localhost:8000`
- **✅ Frontend operativo** en `http://localhost:3000`
- **✅ Base de datos operativa** en `localhost:5432`
- **✅ 18 tablas creadas** según data-model.json
- **✅ Datos iniciales** configurados

## 🏗️ Arquitectura del Sistema

### Stack Tecnológico

**Backend:**
- **FastAPI** - Framework web moderno y rápido
- **PostgreSQL 15** - Base de datos relacional
- **SQLAlchemy** - ORM para Python
- **Pydantic** - Validación de datos
- **JWT** - Autenticación
- **Docker** - Containerización

**Frontend:**
- **React 18** - Biblioteca de UI
- **TypeScript** - Tipado estático
- **Vite** - Build tool moderno
- **Tailwind CSS** - Framework CSS
- **React Router** - Enrutamiento
- **React Hook Form** - Manejo de formularios
- **Lucide React** - Iconografía

**Metodología K2:**
- **Generación automática** de código
- **Coherencia Frontend-Backend** garantizada
- **Validación continua** de schemas
- **Documentación viva** del modelo de datos

### Estructura de Directorios

```
SLP3-K2/
├── backend/
│   ├── src/app/
│   │   ├── api/v1/          # Endpoints FastAPI
│   │   ├── domain/entities/  # Modelos SQLAlchemy
│   │   ├── schemas/         # Schemas Pydantic
│   │   ├── services/        # Lógica de negocio
│   │   ├── repositories/    # Acceso a datos
│   │   └── auth.py          # Autenticación
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/      # Componentes React
│   │   ├── pages/          # Páginas de la aplicación
│   │   ├── services/       # Servicios API
│   │   └── types/          # Tipos TypeScript
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 🗄️ Modelo de Datos

### Entidades Principales (18 tablas)

**Core Multiempresa:**
1. **companies** - Empresas del sistema
2. **users** - Usuarios del sistema
3. **roles** - Roles y permisos

**Funcionalidades:**
4. **campaigns** - Campañas de marketing
5. **landings** - Landing pages
6. **assets** - Archivos y recursos
7. **landingassets** - Relación N:N Landing-Asset
8. **landingfields** - Campos de formularios dinámicos

**Captura de Leads:**
9. **leads** - Captura de leads (estructura flexible)
10. **leadevents** - Eventos de leads
11. **consents** - Consentimientos

**Seguridad:**
12. **captchalogs** - Logs de captcha

**Sistema de Emails:**
13. **emailtemplates** - Plantillas de email
14. **emailqueues** - Cola de emails
15. **emailsends** - Emails enviados

**Sistema:**
16. **exportjobs** - Trabajos de exportación
17. **metricsdaily** - Métricas diarias
18. **auditlogs** - Logs de auditoría

### Características del Modelo

**Multiempresa:**
- Cada empresa tiene su espacio aislado
- RLS (Row-Level Security) por `company_id`
- Usuario super-admin pertenece a empresa master

**Flexibilidad de Leads:**
- Estructura flexible con campos predefinidos
- Campos personalizados en formato JSON
- Captura de datos UTM y analytics

**Landing Pages Avanzadas:**
- Metadatos SEO completos
- Open Graph y Twitter Cards
- Estructura de assets configurable
- Generación automática de HTML

## 🚀 Instalación y Configuración

### Requisitos Previos
- Docker y Docker Compose
- Git

### Instalación Rápida

```bash
# Clonar el repositorio
git clone <repository-url>
cd SLP3-K2

# Levantar el sistema
docker-compose up -d

# Verificar estado
docker-compose ps
```

### Acceso al Sistema

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **Documentación API:** http://localhost:8000/docs
- **Base de Datos:** localhost:5432

### Credenciales por Defecto

- **Email:** admin@slp3.com
- **Password:** admin123
- **Empresa:** Master Company

## 🔧 Configuración de Desarrollo

### Variables de Entorno

```bash
# Backend (.env)
DATABASE_URL=postgresql://slp3_user:slp3_password@localhost:5432/slp3_k2
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=http://localhost:3000

# Frontend (.env)
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=Sistema LP3 v.K2-0.1
```

### Comandos de Desarrollo

```bash
# Levantar servicios
docker-compose up -d

# Ver logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Reiniciar servicio
docker-compose restart backend

# Detener servicios
docker-compose down
```

## 📊 Estado de Implementación

### ✅ Completado

**Infraestructura:**
- ✅ Docker Compose configurado
- ✅ Base de datos PostgreSQL operativa
- ✅ Backend FastAPI funcionando
- ✅ Frontend React funcionando

**Backend:**
- ✅ 18 tablas creadas en base de datos
- ✅ Modelos SQLAlchemy generados
- ✅ Schemas Pydantic básicos
- ✅ Endpoints básicos funcionando
- ✅ Autenticación JWT implementada
- ✅ CORS configurado

**Frontend:**
- ✅ Aplicación React funcionando
- ✅ Página de login replicada
- ✅ Sidebar y navegación implementados
- ✅ Layout principal funcionando
- ✅ Páginas básicas para todas las secciones
- ✅ Funcionalidades "recordarme" y "ver password"

**Base de Datos:**
- ✅ 18 tablas creadas según data-model.json
- ✅ Datos iniciales (empresa master, usuario admin)
- ✅ Relaciones entre tablas configuradas
- ✅ Índices y constraints aplicados

### 🔄 En Progreso

**Documentación:**
- 🔄 Documentación completa del sistema
- 🔄 Guías de desarrollo
- 🔄 Documentación de API

### ⏳ Pendiente

**Funcionalidades Avanzadas:**
- ⏳ CRUD completo para todas las entidades
- ⏳ Sistema de assets (subida de archivos)
- ⏳ Generación automática de landing pages
- ⏳ Sistema de emails completo
- ⏳ Analytics y métricas
- ⏳ Exportaciones de datos

**Testing:**
- ⏳ Tests automatizados del backend
- ⏳ Tests E2E del frontend
- ⏳ Validación K2 completa

**Optimización:**
- ⏳ Optimización de performance
- ⏳ Caching de consultas
- ⏳ Compresión de assets

## 🔍 Validación K2

### Generadores Implementados

**Backend:**
- ✅ `generate-models-sqlalchemy.py` - Modelos SQLAlchemy
- ✅ `generate-schemas-from-model.py` - Schemas Pydantic
- ✅ `generate-repositories.py` - Repositorios
- ✅ `generate-services.py` - Servicios de negocio
- ✅ `generate-endpoints.py` - Endpoints FastAPI

**Frontend:**
- ✅ `generate-types-from-model.py` - Tipos TypeScript
- ✅ `generate-api-services.py` - Servicios API
- ✅ `generate-react-components.py` - Componentes React
- ✅ `generate-react-pages.py` - Páginas React

### Validadores Disponibles

- ✅ `validate-schemas.py` - Validación de schemas JSON
- ✅ `validate-coherence.py` - Coherencia Frontend-Backend
- ✅ `validate-database-sync.py` - Sincronización con BD

## 🛠️ Desarrollo con K2

### Flujo de Trabajo

1. **Modificar data-model.json** - Actualizar modelo de datos
2. **Ejecutar generadores** - Regenerar código automáticamente
3. **Validar cambios** - Ejecutar validadores K2
4. **Testing** - Probar funcionalidades
5. **Deploy** - Desplegar cambios

### Comandos K2

```bash
cd K2

# Generar backend completo
python 04-GENERATORS/generate-models-sqlalchemy.py
python 04-GENERATORS/generate-schemas-from-model.py
python 04-GENERATORS/generate-repositories.py
python 04-GENERATORS/generate-services.py
python 04-GENERATORS/generate-endpoints.py

# Generar frontend completo
python 04-GENERATORS/generate-types-from-model.py
python 04-GENERATORS/generate-api-services.py
python 04-GENERATORS/generate-react-components.py
python 04-GENERATORS/generate-react-pages.py

# Validar todo
python 04-GENERATORS/validate-all.py
```

## 🔐 Seguridad

### Autenticación
- **JWT Tokens** para autenticación
- **Bcrypt** para hash de contraseñas
- **CORS** configurado para desarrollo

### Autorización
- **RBAC** (Role-Based Access Control)
- **Multiempresa** con aislamiento de datos
- **RLS** (Row-Level Security) por company_id

### Validación
- **Pydantic** para validación de datos
- **SQLAlchemy** para validación de BD
- **Sanitización** de inputs

## 📈 Performance

### Backend
- **FastAPI** - Framework de alto rendimiento
- **SQLAlchemy** - ORM optimizado
- **Índices** en campos críticos
- **Paginación** en endpoints de listado

### Frontend
- **Vite** - Build tool ultra-rápido
- **React 18** - Renderizado optimizado
- **Lazy loading** de componentes
- **Code splitting** automático

### Base de Datos
- **PostgreSQL 15** - Motor optimizado
- **Índices** en foreign keys
- **Constraints** para integridad
- **Conexiones** pool configurado

## 🧪 Testing

### Estrategia de Testing

**Backend:**
- Tests unitarios para servicios
- Tests de integración para endpoints
- Tests de base de datos
- Validación de schemas

**Frontend:**
- Tests unitarios para componentes
- Tests de integración para páginas
- Tests E2E para flujos críticos
- Tests de accesibilidad

### Herramientas

- **pytest** - Testing backend
- **Jest** - Testing frontend
- **Playwright** - Testing E2E
- **Postman** - Testing API

## 🚀 Deployment

### Entornos

**Desarrollo:**
- Docker Compose local
- Hot reload habilitado
- Logs detallados

**Producción:**
- Docker Compose optimizado
- Variables de entorno seguras
- Monitoreo configurado

### CI/CD

- **GitHub Actions** para CI
- **Validadores K2** en pipeline
- **Tests automatizados**
- **Deploy automático**

## 📚 Documentación Adicional

### Archivos de Documentación

- **README.md** - Este archivo
- **DEVELOPMENT.md** - Guía de desarrollo
- **API.md** - Documentación de API
- **ARCHITECTURE.md** - Arquitectura detallada
- **MIGRATION.md** - Guía de migración

### Recursos K2

- **K2/00-METHODOLOGY/** - Metodología K2
- **K2/01-TEMPLATES/** - Plantillas y modelos
- **K2/04-GENERATORS/** - Generadores de código
- **K2/SLP3-INTEGRATION-GUIDE.md** - Guía de integración

## 🤝 Contribución

### Flujo de Contribución

1. **Fork** del repositorio
2. **Crear branch** para feature
3. **Desarrollar** siguiendo metodología K2
4. **Validar** con generadores K2
5. **Testing** completo
6. **Pull Request** con documentación

### Estándares

- **Código limpio** y documentado
- **Validación K2** obligatoria
- **Tests** para nuevas funcionalidades
- **Documentación** actualizada

## 📞 Soporte

### Contacto
- **Issues** en GitHub
- **Documentación** en `/docs`
- **Logs** del sistema para debugging

### Troubleshooting

**Problemas Comunes:**
- Verificar que Docker esté corriendo
- Revisar logs con `docker-compose logs`
- Validar variables de entorno
- Ejecutar validadores K2

---

**Sistema LP3 v.K2-0.1** - Desarrollado con metodología K2 para máxima coherencia y mantenibilidad.

*Última actualización: 15 de Octubre de 2025*