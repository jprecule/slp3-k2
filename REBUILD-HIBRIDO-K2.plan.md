# Plan: Rebuild Híbrido SLP3 con Metodología K2

## Contexto

Después de trabajar extensivamente en correcciones incrementales del sistema SLP3, se ha identificado un patrón de problemas que sugiere que un rebuild híbrido sería más eficiente que continuar con correcciones puntuales.

**Problemas observados**:
- Cada corrección revela 2-3 problemas adicionales relacionados
- Patrón de inconsistencias arquitectónicas profundas
- Tiempo estimado de correcciones: 50-100 horas
- Riesgo alto de regresiones y frustración del desarrollador

**Objetivo**: Crear un sistema SLP3 completamente funcional usando metodología K2, reutilizando componentes valiosos del sistema actual.

## Estrategia: Rebuild Híbrido

### Concepto
- **Rebuild**: Generar código base limpio con K2
- **Híbrido**: Reutilizar componentes UI y configuración que ya funcionan
- **Resultado**: Sistema sólido, rápido de desarrollar, fácil de mantener

### Ventajas del Enfoque Híbrido
- ⚡ **Más rápido**: 15-20 horas vs 50-100 horas de correcciones
- 🛡️ **Menor riesgo**: Backup completo + rollback fácil
- ♻️ **Reutilización inteligente**: Solo lo que funciona bien
- 🏗️ **Base sólida**: Arquitectura K2 desde el inicio
- 📈 **Mejor resultado**: Sistema limpio y mantenible

## Estructura del Proyecto

```
/home/jpri/dev/SLP3/
├── SLP3-ORIGINAL/          # Backup del sistema actual
│   ├── web/                # Frontend original
│   ├── backend/            # Backend original
│   └── docs/               # Documentación original
├── SLP3-K2/               # Sistema nuevo con K2
│   ├── backend/            # Backend generado con K2
│   ├── frontend/           # Frontend generado con K2
│   ├── docker-compose.yml  # Configuración Docker
│   └── README.md           # Documentación nueva
└── K2/                    # Metodología K2 (existente)
    ├── 01-TEMPLATES/      # Templates de configuración
    ├── 02-SCHEMAS/        # Schemas de validación
    └── 04-GENERATORS/     # Generadores automáticos
```

## Fase 1: Preparación y Backup (30 minutos)

### 1.1 Backup del Sistema Actual
```bash
cd /home/jpri/dev/SLP3

# Crear directorio de backup
mkdir SLP3-ORIGINAL

# Backup de componentes principales
mv web SLP3-ORIGINAL/web
mv backend SLP3-ORIGINAL/backend
mv docs SLP3-ORIGINAL/docs

# Backup de configuraciones
cp docker-compose.yml SLP3-ORIGINAL/
cp .env.example SLP3-ORIGINAL/
cp README.md SLP3-ORIGINAL/
```

### 1.2 Crear Directorio del Sistema Nuevo
```bash
# Crear directorio para sistema K2
mkdir SLP3-K2
cd SLP3-K2
```

## Fase 2: Definición Completa del Modelo K2 (2-3 horas)

### 2.1 Crear data-model.json Completo
Basado en `/home/jpri/dev/SLP3/docs_ini/MD_SLP.md` y análisis del backend actual:

```json
{
  "project": {
    "name": "SLP3",
    "version": "3.0.0",
    "description": "Sistema de Landing Pages Multiempresa"
  },
  "entities": [
    {
      "name": "Company",
      "table": "companies",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "name", "type": "string", "required": true},
        {"name": "slug", "type": "string", "unique": true},
        {"name": "settings", "type": "text"},
        {"name": "is_active", "type": "boolean", "default": true},
        {"name": "created_at", "type": "datetime"},
        {"name": "updated_at", "type": "datetime"}
      ]
    },
    {
      "name": "User",
      "table": "users",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "email", "type": "string", "unique": true, "required": true},
        {"name": "password_hash", "type": "string", "required": true},
        {"name": "first_name", "type": "string", "required": true},
        {"name": "last_name", "type": "string", "required": true},
        {"name": "company_id", "type": "uuid", "required": true},
        {"name": "is_active", "type": "boolean", "default": true},
        {"name": "created_at", "type": "datetime"},
        {"name": "updated_at", "type": "datetime"}
      ],
      "relationships": [
        {
          "target": "Company",
          "type": "many-to-one",
          "foreign_key": "company_id"
        }
      ]
    },
    {
      "name": "Role",
      "table": "roles",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "name", "type": "string", "required": true},
        {"name": "description", "type": "text"},
        {"name": "permissions", "type": "text"},
        {"name": "company_id", "type": "uuid", "required": true},
        {"name": "is_active", "type": "boolean", "default": true},
        {"name": "created_at", "type": "datetime"},
        {"name": "updated_at", "type": "datetime"}
      ],
      "relationships": [
        {
          "target": "Company",
          "type": "many-to-one",
          "foreign_key": "company_id"
        }
      ]
    },
    {
      "name": "UserRole",
      "table": "user_roles",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "user_id", "type": "uuid", "required": true},
        {"name": "role_id", "type": "uuid", "required": true},
        {"name": "company_id", "type": "uuid", "required": true},
        {"name": "is_active", "type": "boolean", "default": true},
        {"name": "created_at", "type": "datetime"}
      ],
      "relationships": [
        {
          "target": "User",
          "type": "many-to-one",
          "foreign_key": "user_id"
        },
        {
          "target": "Role",
          "type": "many-to-one",
          "foreign_key": "role_id"
        },
        {
          "target": "Company",
          "type": "many-to-one",
          "foreign_key": "company_id"
        }
      ]
    },
    {
      "name": "Campaign",
      "table": "campaigns",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "name", "type": "string", "required": true},
        {"name": "description", "type": "text"},
        {"name": "company_id", "type": "uuid", "required": true},
        {"name": "is_active", "type": "boolean", "default": true},
        {"name": "created_at", "type": "datetime"},
        {"name": "updated_at", "type": "datetime"}
      ],
      "relationships": [
        {
          "target": "Company",
          "type": "many-to-one",
          "foreign_key": "company_id"
        }
      ]
    },
    {
      "name": "Landing",
      "table": "landings",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "name", "type": "string", "required": true},
        {"name": "url", "type": "string", "required": true},
        {"name": "campaign_id", "type": "uuid", "required": true},
        {"name": "is_active", "type": "boolean", "default": true},
        {"name": "created_at", "type": "datetime"},
        {"name": "updated_at", "type": "datetime"}
      ],
      "relationships": [
        {
          "target": "Campaign",
          "type": "many-to-one",
          "foreign_key": "campaign_id"
        }
      ]
    },
    {
      "name": "Asset",
      "table": "assets",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "filename", "type": "string", "required": true},
        {"name": "original_filename", "type": "string", "required": true},
        {"name": "file_path", "type": "string", "required": true},
        {"name": "file_size", "type": "integer", "required": true},
        {"name": "mime_type", "type": "string", "required": true},
        {"name": "file_type", "type": "string", "required": true},
        {"name": "company_id", "type": "uuid", "required": true},
        {"name": "is_public", "type": "boolean", "default": false},
        {"name": "created_at", "type": "datetime"},
        {"name": "created_by", "type": "uuid", "required": true}
      ],
      "relationships": [
        {
          "target": "Company",
          "type": "many-to-one",
          "foreign_key": "company_id"
        },
        {
          "target": "User",
          "type": "many-to-one",
          "foreign_key": "created_by"
        }
      ]
    },
    {
      "name": "Lead",
      "table": "leads",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "email", "type": "string", "required": true},
        {"name": "first_name", "type": "string"},
        {"name": "last_name", "type": "string"},
        {"name": "landing_id", "type": "uuid", "required": true},
        {"name": "company_id", "type": "uuid", "required": true},
        {"name": "created_at", "type": "datetime"}
      ],
      "relationships": [
        {
          "target": "Landing",
          "type": "many-to-one",
          "foreign_key": "landing_id"
        },
        {
          "target": "Company",
          "type": "many-to-one",
          "foreign_key": "company_id"
        }
      ]
    },
    {
      "name": "Auth",
      "table": "auth_sessions",
      "fields": [
        {"name": "id", "type": "uuid", "primary_key": true},
        {"name": "user_id", "type": "uuid", "required": true},
        {"name": "token", "type": "string", "required": true},
        {"name": "expires_at", "type": "datetime", "required": true},
        {"name": "created_at", "type": "datetime"}
      ],
      "relationships": [
        {
          "target": "User",
          "type": "many-to-one",
          "foreign_key": "user_id"
        }
      ]
    }
  ]
}
```

### 2.2 Crear project-config.json
```json
{
  "project": {
    "name": "SLP3",
    "version": "3.0.0",
    "description": "Sistema de Landing Pages Multiempresa",
    "environment": "Development"
  },
  "backend": {
    "framework": "FastAPI",
    "database": "PostgreSQL",
    "language": "Python",
    "port": 8000
  },
  "frontend": {
    "framework": "React",
    "language": "TypeScript",
    "port": 3001,
    "build_tool": "Vite"
  },
  "database": {
    "type": "PostgreSQL",
    "host": "localhost",
    "port": 5432,
    "name": "slp3",
    "user": "slp3_user"
  }
}
```

### 2.3 Crear ui-specification.json
```json
{
  "pages": [
    {
      "name": "DashboardPage",
      "path": "/dashboard",
      "entity": "Company",
      "components": [
        {
          "type": "stats_cards",
          "props": {
            "title": "Estadísticas Generales",
            "cards": [
              {"label": "Total Assets", "value": "stats.total_assets", "icon": "File"},
              {"label": "Tamaño Total", "value": "stats.total_size", "icon": "Upload"},
              {"label": "Imágenes", "value": "stats.assets_by_type.image", "icon": "Image"},
              {"label": "Documentos", "value": "stats.assets_by_type.document", "icon": "FileText"}
            ]
          }
        }
      ]
    },
    {
      "name": "AssetsPage",
      "path": "/assets",
      "entity": "Asset",
      "components": [
        {
          "type": "data_table",
          "props": {
            "title": "Gestión de Assets",
            "columns": [
              {"key": "filename", "label": "Asset", "type": "string"},
              {"key": "file_type", "label": "Tipo", "type": "select"},
              {"key": "file_size", "label": "Tamaño", "type": "string"},
              {"key": "is_public", "label": "Visibilidad", "type": "boolean"},
              {"key": "created_at", "label": "Fecha", "type": "datetime"}
            ],
            "actions": ["view", "download", "edit", "delete"],
            "pagination": {"page_size": 20}
          }
        }
      ]
    }
  ],
  "forms": [
    {
      "name": "AssetUploadForm",
      "entity": "Asset",
      "fields": [
        {"name": "file", "type": "file", "required": true},
        {"name": "name", "type": "string", "required": false},
        {"name": "description", "type": "text", "required": false}
      ],
      "actions": [
        {"type": "submit", "label": "Subir"},
        {"type": "cancel", "label": "Cancelar", "target": "/assets"}
      ]
    }
  ]
}
```

### 2.4 Crear api-endpoints.json
```json
{
  "base_url": "/api/v1",
  "endpoints": [
    {
      "path": "/auth/login",
      "method": "POST",
      "entity": "Auth",
      "description": "Iniciar sesión"
    },
    {
      "path": "/auth/me",
      "method": "GET",
      "entity": "User",
      "description": "Obtener usuario actual"
    },
    {
      "path": "/companies",
      "method": "GET",
      "entity": "Company",
      "description": "Listar empresas"
    },
    {
      "path": "/companies/{company_id}/assets",
      "method": "GET",
      "entity": "Asset",
      "description": "Listar assets de empresa"
    },
    {
      "path": "/companies/{company_id}/assets/upload-file",
      "method": "POST",
      "entity": "Asset",
      "description": "Subir archivo"
    }
  ]
}
```

## Fase 3: Generación Automática con K2 (1 hora)

### 3.1 Generar Backend Completo
```bash
cd /home/jpri/dev/SLP3/K2

# Generar modelos de datos
python 04-GENERATORS/generate-models.py

# Generar schemas Pydantic
python 04-GENERATORS/generate-schemas.py

# Generar endpoints API
python 04-GENERATORS/generate-endpoints.py

# Generar servicios de negocio
python 04-GENERATORS/generate-services.py
```

### 3.2 Generar Frontend Completo
```bash
# Generar tipos TypeScript
python 04-GENERATORS/generate-types.py

# Generar servicios API
python 04-GENERATORS/generate-api-services.py

# Generar componentes React
python 04-GENERATORS/generate-components.py

# Generar páginas
python 04-GENERATORS/generate-pages.py
```

### 3.3 Generar Configuración
```bash
# Generar docker-compose.yml
python 04-GENERATORS/generate-docker.py

# Generar README.md
python 04-GENERATORS/generate-docs.py
```

## Fase 4: Integración de Componentes Valiosos (1-2 horas)

### 4.1 Copiar Componentes UI que Funcionan
```bash
cd /home/jpri/dev/SLP3/SLP3-K2

# Copiar componentes UI corregidos
cp -r ../SLP3-ORIGINAL/web/src/components/ui ./frontend/src/components/

# Copiar estilos
cp -r ../SLP3-ORIGINAL/web/src/styles ./frontend/src/styles/

# Copiar configuración de Tailwind
cp ../SLP3-ORIGINAL/web/tailwind.config.js ./frontend/
cp ../SLP3-ORIGINAL/web/postcss.config.js ./frontend/
```

### 4.2 Copiar Configuraciones que Funcionan
```bash
# Copiar configuración Docker
cp ../SLP3-ORIGINAL/docker-compose.yml ./

# Copiar variables de entorno
cp ../SLP3-ORIGINAL/.env.example ./

# Copiar configuración de nginx
cp -r ../SLP3-ORIGINAL/nginx ./
```

### 4.3 Integrar Base de Datos Existente
```bash
# Copiar migraciones de base de datos
cp -r ../SLP3-ORIGINAL/backend/migrations ./backend/

# Mantener datos existentes (opcional)
# docker-compose exec postgres pg_dump -U slp3_user slp3 > backup.sql
```

## Fase 5: Testing y Validación (2-3 horas)

### 5.1 Validación con K2
```bash
cd /home/jpri/dev/SLP3/K2

# Validar modelo de datos
python 02-SCHEMAS/validator.py

# Validar coherencia frontend-backend
python 04-GENERATORS/validate-coherence.py
```

### 5.2 Testing Manual Completo
**Checklist de Funcionalidades**:

- [ ] **Autenticación**
  - [ ] Login de usuario
  - [ ] Logout
  - [ ] Persistencia de sesión

- [ ] **Gestión de Assets**
  - [ ] Listar assets
  - [ ] Subir archivo
  - [ ] Ver asset
  - [ ] Descargar asset
  - [ ] Eliminar asset

- [ ] **Gestión de Usuarios**
  - [ ] Listar usuarios
  - [ ] Crear usuario
  - [ ] Editar usuario
  - [ ] Eliminar usuario

- [ ] **Gestión de Empresas**
  - [ ] Listar empresas
  - [ ] Crear empresa
  - [ ] Editar empresa
  - [ ] Eliminar empresa

- [ ] **Gestión de Roles**
  - [ ] Listar roles
  - [ ] Crear rol
  - [ ] Editar rol
  - [ ] Eliminar rol

### 5.3 Testing Automatizado
```bash
# Generar tests con K2
python 04-GENERATORS/generate-tests.py

# Ejecutar tests
cd /home/jpri/dev/SLP3/SLP3-K2
npm test  # Frontend tests
python -m pytest  # Backend tests
```

## Fase 6: Refinamiento y Documentación (1-2 horas)

### 6.1 Ajustes Finales
- Verificar que todas las funcionalidades operan correctamente
- Ajustar estilos si es necesario
- Optimizar performance
- Verificar responsive design

### 6.2 Documentación
```bash
# Generar documentación automática
python 04-GENERATORS/generate-docs.py

# Crear guía de migración
cat > MIGRATION-GUIDE.md << EOF
# Guía de Migración SLP3-K2

## Cambios Principales
- Arquitectura consistente con metodología K2
- Validación automática frontend-backend
- Generación automática de código
- Patrones uniformes en todo el sistema

## Funcionalidades Preservadas
- Interfaz gráfica original
- Todas las funcionalidades CRUD
- Sistema de autenticación
- Gestión multiempresa

## Nuevas Funcionalidades
- Validación automática de coherencia
- Generación automática de tipos
- Documentación viva del modelo
- Testing automatizado
EOF
```

### 6.3 Actualizar Memory Bank
```bash
# Actualizar estado del sistema
cat > ../memory-bank/progress.md << EOF
# Progress - Sistema SLP3-K2

## Estado: REBUILD HÍBRIDO COMPLETADO ✅

### Fecha: $(date)

### Resumen
Sistema SLP3 completamente reconstruido usando metodología K2 con componentes híbridos.

### Funcionalidades Implementadas
- ✅ Autenticación completa
- ✅ CRUD de Assets funcionando
- ✅ CRUD de Usuarios funcionando
- ✅ CRUD de Empresas funcionando
- ✅ CRUD de Roles funcionando
- ✅ Validación automática K2
- ✅ Generación automática de código

### Arquitectura K2 Aplicada
- ✅ Modelo de datos consistente
- ✅ Validación frontend-backend
- ✅ Patrones uniformes
- ✅ Documentación viva
EOF
```

## Criterios de Éxito

1. **✅ Funcionalidad Completa**: Todos los CRUD operan correctamente
2. **✅ Validación K2**: `validate-coherence.py` retorna 0 errores
3. **✅ Tests Pasando**: Suite completa de tests OK
4. **✅ Interfaz Preservada**: UI mantiene diseño original
5. **✅ Performance**: Sistema responde en <2 segundos
6. **✅ Documentación**: Guías completas disponibles

## Tiempo Estimado Total

| Fase | Tiempo | Descripción |
|------|--------|-------------|
| **Fase 1** | 30 min | Preparación y backup |
| **Fase 2** | 2-3 horas | Definición modelo K2 |
| **Fase 3** | 1 hora | Generación automática |
| **Fase 4** | 1-2 horas | Integración componentes |
| **Fase 5** | 2-3 horas | Testing y validación |
| **Fase 6** | 1-2 horas | Refinamiento y docs |
| **TOTAL** | **7-11 horas** | **vs 50-100 horas de correcciones** |

## Ventajas del Rebuild Híbrido

### ⚡ Velocidad
- **3-5x más rápido** que correcciones incrementales
- Desarrollo limpio vs debugging constante
- Generación automática vs escritura manual

### 🛡️ Riesgo Controlado
- Backup completo del sistema original
- Rollback fácil si es necesario
- Testing lado a lado

### 🏗️ Calidad Superior
- Arquitectura consistente desde el inicio
- Validación automática integrada
- Patrones uniformes aplicados

### ♻️ Reutilización Inteligente
- Solo componentes que funcionan bien
- Configuración probada
- Estilos y diseño preservados

### 📈 Mantenibilidad
- Código limpio y documentado
- Metodología K2 integrada
- Base sólida para crecimiento futuro

## Próximos Pasos

1. **Ejecutar Fase 1**: Backup y preparación
2. **Definir Modelo K2**: Crear archivos de configuración
3. **Generar Sistema**: Usar generadores automáticos
4. **Integrar Componentes**: Copiar lo que funciona
5. **Testing Completo**: Validar todas las funcionalidades
6. **Documentar**: Crear guías de uso y migración

**¿Empezamos con el backup y creación del directorio nuevo?**
