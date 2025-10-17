# SLP3-K2 - Sistema de Landing Pages v.K2-0.1

## 🎯 Descripción

Sistema SaaS multiempresa para creación, gestión y publicación de landing pages desarrollado con la metodología K2.

## 🚀 Características

- **Arquitectura Multi-tenant**: Soporte para múltiples empresas con aislamiento de datos
- **Backend FastAPI**: API REST moderna con Python 3.11+
- **Frontend React**: Interfaz moderna con TypeScript y Tailwind CSS
- **Base de Datos PostgreSQL**: Almacenamiento robusto con Row-Level Security
- **Autenticación JWT**: Sistema de autenticación seguro
- **Docker**: Containerización completa para desarrollo y producción

## 🛠️ Stack Tecnológico

### Backend
- **FastAPI** - Framework web moderno
- **PostgreSQL 15** - Base de datos relacional
- **SQLAlchemy** - ORM para Python
- **Pydantic** - Validación de datos
- **JWT** - Autenticación con tokens
- **Docker** - Containerización

### Frontend
- **React 18** - Biblioteca de UI
- **TypeScript** - Tipado estático
- **Vite** - Build tool moderno
- **Tailwind CSS** - Framework CSS
- **React Router** - Enrutamiento
- **React Hook Form** - Manejo de formularios
- **Axios** - Cliente HTTP

## 📦 Instalación

### Prerrequisitos
- Docker y Docker Compose
- Git

### Instalación Rápida

```bash
# Clonar el repositorio
git clone https://github.com/jprecule/SLP3-K2.git
cd SLP3-K2

# Levantar los servicios
docker-compose up -d

# Verificar que todo esté funcionando
docker-compose ps
```

### Acceso al Sistema

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **Documentación API**: http://localhost:8000/docs

### Credenciales por Defecto

- **Email**: admin@slp3.com
- **Contraseña**: admin123

## 🏗️ Arquitectura

El sistema sigue la metodología K2 con arquitectura en capas:

```
┌─────────────────┐
│   Frontend      │ React + TypeScript + Tailwind
├─────────────────┤
│   Backend       │ FastAPI + SQLAlchemy + Pydantic
├─────────────────┤
│   Database      │ PostgreSQL con RLS
├─────────────────┤
│   K2 Methodology│ Documentación y generación automática
└─────────────────┘
```

## 📊 Entidades del Sistema

El sistema incluye 18 entidades principales:

- **Company** - Empresas del sistema
- **User** - Usuarios del sistema
- **Role** - Roles y permisos
- **Campaign** - Campañas de marketing
- **Landing** - Páginas de destino
- **Asset** - Archivos multimedia
- **Lead** - Prospectos capturados
- **EmailTemplate** - Plantillas de email
- **Template** - Plantillas HTML5
- Y más...

## 🔧 Desarrollo

### Comandos Útiles

```bash
# Ver logs en tiempo real
docker-compose logs -f

# Reiniciar servicios
docker-compose restart

# Detener servicios
docker-compose down

# Reconstruir contenedores
docker-compose up --build
```

### Estructura del Proyecto

```
SLP3-K2/
├── backend/                 # Backend FastAPI
│   ├── src/app/
│   │   ├── api/v1/         # Endpoints de la API
│   │   ├── domain/         # Entidades del dominio
│   │   ├── services/       # Lógica de negocio
│   │   └── schemas/        # Modelos Pydantic
├── frontend/               # Frontend React
│   ├── src/
│   │   ├── components/     # Componentes React
│   │   ├── pages/          # Páginas de la aplicación
│   │   ├── services/       # Servicios de API
│   │   └── types/          # Tipos TypeScript
├── K2/                     # Metodología K2
└── docker-compose.yml      # Configuración Docker
```

## 🐛 Solución de Problemas

### Problema: Los datos semilla no se muestran en el frontend

**Solución**: Este problema ha sido solucionado en la versión actual. Los cambios incluyen:

1. **Corrección de importaciones**: Agregadas las entidades `Template` y `TemplateVariable` faltantes
2. **Corrección de autenticación**: Arregladas las dependencias de `get_current_user`
3. **Corrección de JWT**: Solucionado el manejo de tokens y secret keys
4. **Eliminación de importaciones circulares**: Reorganizada la estructura de dependencias

### Verificación del Sistema

```bash
# Verificar que el backend esté funcionando
curl http://localhost:8000/health

# Verificar que el frontend esté funcionando
curl http://localhost:3000

# Verificar datos semilla
curl -H "Authorization: Bearer <token>" http://localhost:8000/api/v1/companies/with-counts
```

## 📈 Estado del Proyecto

- ✅ **Backend**: Completamente funcional
- ✅ **Frontend**: Completamente funcional
- ✅ **Base de Datos**: Configurada con datos semilla
- ✅ **Autenticación**: Sistema JWT funcionando
- ✅ **Datos Semilla**: Visibles en el frontend
- ⏳ **Servicios Backend**: En desarrollo
- ⏳ **Endpoints Completos**: En desarrollo
- ⏳ **Formularios Frontend**: En desarrollo
- ⏳ **Testing**: Pendiente

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👥 Equipo

- **Desarrollado con**: Metodología K2
- **Framework**: FastAPI + React
- **Arquitectura**: Multi-tenant SaaS

---

**Sistema LP3 v.K2-0.1** - Desarrollado con ❤️ usando K2