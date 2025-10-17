# 🚀 PROJECT STARTER KIT

**Kit de Inicio de Proyecto para Desarrollo Fullstack Sin Errores**

---

## 📋 ¿Qué es este Kit?

Este kit es una metodología completa y herramientas para crear sistemas fullstack (Frontend + Backend + Base de Datos) **sin errores comunes** y manteniendo **coherencia total** entre todas las capas.

### 🎯 Problemas que Resuelve

- ❌ **Inconsistencias Frontend-Backend** (campos que no coinciden)
- ❌ **Errores de tipos** (string en DB, number en Frontend)
- ❌ **CRUD incompletos** (falta crear, editar o eliminar)
- ❌ **Validaciones faltantes** (solo en frontend o solo en backend)
- ❌ **Nombres inconsistentes** (user_id vs userId vs user-id)
- ❌ **APIs mal estructuradas** (endpoints sin estándar)

### ✅ Lo que Garantiza

- ✅ **Coherencia total** entre Frontend, Backend y Base de Datos
- ✅ **CRUD completos** para todas las entidades
- ✅ **Validaciones duplicadas** (Frontend + Backend)
- ✅ **Nombres consistentes** en todas las capas
- ✅ **APIs bien estructuradas** con estándares claros
- ✅ **Desarrollo rápido** sin errores de integración

---

## 🚀 Quick Start

### Opción 1: Script Interactivo (Recomendado)
```bash
# Ejecuta el inicializador interactivo
python init_project.py

# Te guiará paso a paso para configurar tu proyecto
```

### Opción 2: Manual
```bash
# Copia el kit a tu proyecto
cp -r PROJECT_STARTER_KIT mi-nuevo-proyecto/
cd mi-nuevo-proyecto/

# Instala dependencias
pip install -r requirements.txt
npm install

# Completa los templates
# 01-TEMPLATES/data-model.json
# 01-TEMPLATES/project-config.json

# Valida configuración
python 02-SCHEMAS/validator.py
```

---

## 📦 Instalación

### Requisitos Previos

Asegúrate de tener instalados:

- **Python 3.11+** - Para backend y scripts
- **Node.js 18+** - Para frontend
- **Docker & Docker Compose** - Para infraestructura
- **Git** - Para control de versiones

### Instalación Automática

```bash
# Clona el repositorio
git clone https://github.com/your-org/project-starter-kit.git
cd project-starter-kit

# Instala dependencias Python
pip install -r requirements.txt

# Instala dependencias Node.js
npm install

# Ejecuta el inicializador
python init_project.py
```

### Instalación Manual

```bash
# Instalar dependencias Python
pip install fastapi uvicorn sqlalchemy alembic psycopg2-binary pydantic python-jose passlib python-multipart pydantic-settings jsonschema

# Instalar dependencias Node.js
npm install react react-dom react-router-dom zustand axios @types/react @types/react-dom @vitejs/plugin-react autoprefixer eslint eslint-plugin-react eslint-plugin-react-hooks eslint-plugin-react-refresh postcss tailwindcss typescript vite

# Verificar instalación
python --version  # Debe ser 3.11+
node --version    # Debe ser 18+
docker --version  # Debe estar instalado
```

---

## 📚 Estructura del Kit

```
PROJECT_STARTER_KIT/
├── README.md                          # Este archivo
├── INSTALLATION.md                    # Guía de instalación detallada
├── requirements.txt                   # Dependencias Python
├── package.json                      # Dependencias Node.js
├── init_project.py                   # Script de inicialización interactivo
├── run_tests.py                      # Script para ejecutar tests
├── 00-METHODOLOGY/                    # Metodología de trabajo
│   ├── 01-overview.md                 # Filosofía y principios
│   ├── 02-workflow.md                 # Flujo paso a paso
│   ├── 03-checkpoints.md              # Validaciones obligatorias
│   └── 04-iteration-strategy.md      # Desarrollo incremental
├── 01-TEMPLATES/                      # Plantillas de documentación
│   ├── data-model.json                # Template modelo de datos
│   ├── data-model-example.json        # Ejemplo completo
│   ├── data-model-minimal.json        # Template mínimo
│   ├── ui-specification.json          # Template especificación UI
│   ├── ui-specification-example.json  # Ejemplo completo
│   ├── ui-specification-minimal.json  # Template mínimo
│   ├── api-endpoints.json             # Template endpoints API
│   ├── api-endpoints-example.json     # Ejemplo completo
│   ├── api-endpoints-minimal.json     # Template mínimo
│   ├── project-config.json            # Configuración proyecto
│   ├── project-config-example.json    # Ejemplo completo
│   └── project-config-minimal.json    # Template mínimo
├── 02-SCHEMAS/                        # Validación automática
│   ├── data-model.schema.json         # Schema para modelo datos
│   ├── ui-spec.schema.json            # Schema para UI
│   ├── api-endpoints.schema.json      # Schema para API
│   ├── project-config.schema.json     # Schema para configuración
│   └── validator.py                   # Script validador
├── 03-GUIDELINES/                     # Reglas y convenciones
│   ├── 01-golden-rules.md             # 10 reglas inviolables
│   ├── 02-naming-conventions.md       # Convenciones nombres
│   ├── 03-crud-pattern.md             # Patrón CRUD estándar
│   ├── 04-error-prevention.md         # Checklist errores
│   └── 05-frontend-backend-sync.md    # Mantener coherencia
├── 04-GENERATORS/                     # Generadores automáticos
│   ├── generate-api-from-model.py      # Genera API desde modelo
│   ├── generate-types-from-model.py   # Genera types TypeScript
│   ├── generate-schemas-from-model.py  # Genera schemas Pydantic
│   ├── generate-tests.py              # Genera tests automatizados
│   ├── validate-coherence.py          # Valida coherencia F/B
│   └── naming_utils.py                 # Utilidades de nombres
├── 05-PROJECT-PHASES/                 # Fases del proyecto
│   ├── phase-0-preparation.md         # Preparación
│   ├── phase-1-foundation.md          # Configuración base
│   ├── phase-2-data-layer.md          # Modelos y BD
│   ├── phase-3-api-layer.md           # Backend API
│   ├── phase-4-ui-layer.md            # Frontend UI
│   └── phase-5-integration.md         # Integración final
└── tests/                             # Tests automatizados
    └── test_generators.py             # Tests para generadores
```

---

## 🎯 Cómo Usar el Kit

### Paso 1: Entender la Metodología
Lee estos archivos en orden:
1. `00-METHODOLOGY/01-overview.md` - Entiende la filosofía
2. `00-METHODOLOGY/02-workflow.md` - Conoce el flujo completo
3. `03-GUIDELINES/01-golden-rules.md` - Memoriza las reglas de oro

### Paso 2: Inicializar Proyecto
```bash
# Opción A: Script interactivo (recomendado)
python init_project.py

# Opción B: Manual
# Completa estos archivos:
# 01-TEMPLATES/data-model.json
# 01-TEMPLATES/project-config.json
```

### Paso 3: Validar Documentación
```bash
python 02-SCHEMAS/validator.py
```

### Paso 4: Seguir las Fases
Ejecuta las fases en orden:
1. `05-PROJECT-PHASES/phase-0-preparation.md`
2. `05-PROJECT-PHASES/phase-1-foundation.md`
3. ... hasta phase-5

### Paso 5: Usar Generadores
```bash
# Genera código automáticamente:
python 04-GENERATORS/generate-api-from-model.py
python 04-GENERATORS/generate-types-from-model.py
python 04-GENERATORS/generate-schemas-from-model.py
python 04-GENERATORS/generate-tests.py
```

---

## 🔧 Pre-requisitos

### Software Necesario
- **Python 3.11+** (para backend y generadores)
- **Node.js 18+** (para frontend)
- **Docker & Docker Compose** (para infraestructura)
- **Git** (para control de versiones)

### Dependencias Incluidas
El kit incluye archivos `requirements.txt` y `package.json` con todas las dependencias necesarias.

---

## 🧪 Testing

### Ejecutar Tests
```bash
# Ejecutar todos los tests
python run_tests.py

# Ejecutar test específico
python run_tests.py TestNamingConverter
```

### Tests Incluidos
- **NamingConverter**: Conversión entre convenciones de nombres
- **EntityNaming**: Generación de nombres de entidades
- **FileNaming**: Generación de nombres de archivos
- **ProjectValidator**: Validación de configuración
- **Integration**: Tests de integración

---

## 🎓 Ejemplos Incluidos

El kit incluye ejemplos completos:

### Ejemplo 1: Sistema de Blog
- **Entidades**: User, Post, Comment, Category
- **UI**: Lista posts, crear post, comentarios
- **API**: CRUD completo para todas las entidades

### Ejemplo 2: E-commerce Simple
- **Entidades**: Product, Order, Customer, Cart
- **UI**: Catálogo, carrito, checkout
- **API**: Gestión productos y órdenes

### Templates Mínimos
Para proyectos simples, usa los templates `-minimal.json`:
- `data-model-minimal.json`
- `project-config-minimal.json`
- `ui-specification-minimal.json`
- `api-endpoints-minimal.json`

---

## 🚨 Reglas de Oro (Resumen)

1. **Un campo, un nombre** - Mismo nombre en DB, API, Frontend
2. **Tipos consistentes** - string en DB = string en API = string en UI
3. **CRUD completo o nada** - No implementar parcialmente
4. **Validaciones duplicadas** - Frontend Y Backend
5. **Nombres en inglés** - lowercase con underscore
6. **IDs siempre UUID** - Nunca auto-increment
7. **Timestamps siempre** - created_at, updated_at
8. **Soft deletes** - Preferidos sobre hard deletes
9. **Responses estándar** - Siempre misma estructura
10. **Errores claros** - Códigos y mensajes específicos

---

## 🔧 Troubleshooting

### Problemas Comunes

#### Error: "ModuleNotFoundError: No module named 'jsonschema'"
```bash
# Solución: Instalar dependencias
pip install -r requirements.txt
```

#### Error: "FileNotFoundError: data-model.json"
```bash
# Solución: Crear archivo desde template
cp 01-TEMPLATES/data-model-minimal.json 01-TEMPLATES/data-model.json
# Editar el archivo con tu configuración
```

#### Error: "ValidationError: 'project' is a required property"
```bash
# Solución: Completar configuración requerida
# Revisar 01-TEMPLATES/project-config.json
# Asegurar que tiene las propiedades requeridas
```

#### Error: "Docker not found"
```bash
# Solución: Instalar Docker
# Ubuntu/Debian:
sudo apt-get update
sudo apt-get install docker.io docker-compose

# macOS:
brew install docker docker-compose

# Windows: Descargar Docker Desktop
```

#### Error: "Port already in use"
```bash
# Solución: Cambiar puertos en configuración
# Editar 01-TEMPLATES/project-config.json
# Cambiar puertos en api_config y frontend_config
```

### Validación de Configuración

```bash
# Validar todos los archivos
python 02-SCHEMAS/validator.py

# Validar archivo específico
python 02-SCHEMAS/validator.py --file data-model.json

# Validar con verbose
python 02-SCHEMAS/validator.py --verbose
```

### Regenerar Código

```bash
# Regenerar todos los archivos
python 04-GENERATORS/generate-types-from-model.py
python 04-GENERATORS/generate-schemas-from-model.py
python 04-GENERATORS/generate-api-from-model.py
python 04-GENERATORS/generate-tests.py
```

---

## ❓ FAQ

### P: ¿Puedo usar este kit con otros frameworks?
**R:** Sí, el kit es agnóstico al framework. Los generadores pueden adaptarse a otros frameworks modificando los templates.

### P: ¿Qué pasa si mi proyecto ya está empezado?
**R:** Puedes usar el kit para validar y mejorar la coherencia de tu proyecto existente. Usa los validadores para identificar inconsistencias.

### P: ¿Es obligatorio seguir todas las fases?
**R:** No, pero es recomendable. Las fases están diseñadas para evitar errores comunes. Puedes saltar fases si tienes experiencia.

### P: ¿Puedo personalizar los generadores?
**R:** Sí, los generadores están diseñados para ser modificables. Puedes adaptarlos a tus necesidades específicas.

### P: ¿Qué hago si encuentro un bug?
**R:** 
1. Revisa `03-GUIDELINES/04-error-prevention.md`
2. Ejecuta `python 02-SCHEMAS/validator.py`
3. Verifica que sigues las reglas de oro
4. Reporta el bug con detalles del error

### P: ¿Puedo usar este kit en producción?
**R:** Sí, el kit está diseñado para proyectos de producción. Incluye configuraciones para desarrollo, testing y producción.

### P: ¿Qué pasa si no tengo Docker?
**R:** Puedes usar el kit sin Docker, pero perderás la infraestructura automatizada. Tendrás que configurar manualmente PostgreSQL, Nginx, etc.

### P: ¿Puedo contribuir al proyecto?
**R:** ¡Por supuesto! Revisa `CONTRIBUTING.md` para las guías de contribución.

---

## 📞 Soporte

### Si algo no funciona:
1. Revisa `03-GUIDELINES/04-error-prevention.md`
2. Ejecuta `python 02-SCHEMAS/validator.py`
3. Verifica que sigues las reglas de oro
4. Consulta los ejemplos en `01-TEMPLATES/`
5. Revisa la sección de Troubleshooting arriba

### Para dudas específicas:
- **Metodología**: `00-METHODOLOGY/`
- **Convenciones**: `03-GUIDELINES/`
- **Validación**: `02-SCHEMAS/`
- **Generación**: `04-GENERATORS/`
- **Fases**: `05-PROJECT-PHASES/`

### Recursos Adicionales:
- **Instalación detallada**: `INSTALLATION.md`
- **Guía de contribución**: `CONTRIBUTING.md`
- **Changelog**: `CHANGELOG.md`
- **FAQ detallado**: `FAQ.md`
- **Troubleshooting**: `TROUBLESHOOTING.md`

---

## 🎉 ¡Comienza Ahora!

### Opción 1: Script Interactivo
```bash
python init_project.py
```

### Opción 2: Manual
1. **Lee** `00-METHODOLOGY/01-overview.md`
2. **Completa** `01-TEMPLATES/data-model.json`
3. **Valida** con `python 02-SCHEMAS/validator.py`
4. **Sigue** las fases en `05-PROJECT-PHASES/`

**¡Tu proyecto sin errores te está esperando!** 🚀
