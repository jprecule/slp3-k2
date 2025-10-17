# 📋 Fase 0: Preparación y Documentación

## 🎯 Objetivos de la Fase

### Objetivo Principal
**Completar toda la documentación del proyecto antes de escribir una sola línea de código.**

### Objetivos Específicos
- ✅ Definir modelo de datos completo
- ✅ Especificar interfaz de usuario completa
- ✅ Validar coherencia entre capas
- ✅ Generar archivos derivados automáticamente
- ✅ Preparar configuración del proyecto

---

## 📥 Inputs Requeridos

### Información del Negocio
- **Requerimientos funcionales** del sistema
- **Casos de uso** principales
- **Reglas de negocio** específicas
- **Restricciones técnicas** del entorno

### Diseño y UX
- **Mockups** o diseños de pantallas
- **Flujos de usuario** principales
- **Requerimientos de accesibilidad**
- **Especificaciones de responsive design**

### Arquitectura
- **Tecnologías** a utilizar
- **Patrones de diseño** preferidos
- **Estándares de código** del equipo
- **Requerimientos de performance**

---

## 🔧 Pasos Detallados

### Paso 1: Completar Modelo de Datos
**Tiempo estimado: 1-2 horas**

#### 1.1 Abrir Template
```bash
# Abrir el template de modelo de datos
code 01-TEMPLATES/data-model.json
```

#### 1.2 Completar Información del Proyecto
```json
{
  "project": {
    "name": "Tu Proyecto",
    "version": "1.0.0",
    "description": "Descripción detallada del proyecto",
    "author": "Tu Nombre",
    "database": {
      "type": "postgresql",
      "host": "localhost",
      "port": 5432,
      "name": "tu_proyecto_db",
      "user": "tu_usuario",
      "password": "tu_password"
    }
  }
}
```

#### 1.3 Definir Entidades
Para cada entidad del sistema:

```json
{
  "name": "User",
  "table_name": "users",
  "description": "Usuarios del sistema",
  "fields": [
    {
      "name": "id",
      "type": "uuid",
      "required": true,
      "unique": true,
      "default": "uuid_generate_v4()",
      "description": "Identificador único del usuario"
    },
    {
      "name": "email",
      "type": "string",
      "required": true,
      "unique": true,
      "max_length": 255,
      "validation": {
        "pattern": "^[^@]+@[^@]+\\.[^@]+$"
      },
      "description": "Email del usuario"
    }
  ]
}
```

#### 1.4 Definir Relaciones
```json
{
  "relationships": [
    {
      "type": "one-to-many",
      "target_entity": "Post",
      "foreign_key": "author_id",
      "back_populates": "author",
      "description": "Posts escritos por el usuario"
    }
  ]
}
```

#### 1.5 Definir Índices y Constraints
```json
{
  "indexes": [
    {
      "name": "idx_users_email",
      "fields": ["email"],
      "unique": true
    }
  ],
  "constraints": [
    {
      "name": "fk_posts_author_id",
      "type": "foreign_key",
      "condition": "author_id REFERENCES users(id)"
    }
  ]
}
```

### Paso 2: Completar Especificación de UI
**Tiempo estimado: 1-2 horas**

#### 2.1 Abrir Template
```bash
# Abrir el template de especificación UI
code 01-TEMPLATES/ui-specification.json
```

#### 2.2 Completar Información del Proyecto
```json
{
  "project": {
    "name": "Tu Proyecto",
    "description": "Descripción del proyecto",
    "theme": {
      "primary_color": "#3B82F6",
      "secondary_color": "#6B7280",
      "success_color": "#10B981",
      "warning_color": "#F59E0B",
      "error_color": "#EF4444"
    }
  }
}
```

#### 2.3 Definir Rutas
```json
{
  "routes": [
    {
      "path": "/",
      "component": "HomePage",
      "title": "Inicio",
      "description": "Página principal",
      "requires_auth": false,
      "roles": []
    }
  ]
}
```

#### 2.4 Definir Páginas
```json
{
  "pages": [
    {
      "name": "UsersPage",
      "route": "/users",
      "title": "Usuarios",
      "description": "Gestión de usuarios",
      "entity": "User",
      "type": "list",
      "requires_auth": true,
      "roles": ["admin"],
      "components": [
        {
          "type": "table",
          "entity_fields": ["id", "email", "firstName", "lastName"],
          "actions": [
            {
              "name": "create",
              "type": "create",
              "endpoint": "/api/v1/users",
              "method": "POST"
            }
          ]
        }
      ]
    }
  ]
}
```

### Paso 3: Completar Configuración del Proyecto
**Tiempo estimado: 30 minutos**

#### 3.1 Abrir Template
```bash
# Abrir el template de configuración
code 01-TEMPLATES/project-config.json
```

#### 3.2 Completar Configuración
```json
{
  "project": {
    "name": "Tu Proyecto",
    "version": "1.0.0",
    "description": "Descripción del proyecto",
    "environment": "development",
    "database": {
      "type": "postgresql",
      "host": "localhost",
      "port": 5432,
      "name": "tu_proyecto_db",
      "user": "tu_usuario",
      "password": "tu_password"
    },
    "jwt": {
      "secret_key": "tu_secret_key_muy_seguro",
      "algorithm": "HS256",
      "access_token_expire_minutes": 30,
      "refresh_token_expire_days": 7
    }
  }
}
```

### Paso 4: Validar Documentación
**Tiempo estimado: 15 minutos**

#### 4.1 Ejecutar Validador
```bash
# Validar todos los archivos JSON
python 02-SCHEMAS/validator.py --verbose
```

#### 4.2 Corregir Errores
Si hay errores:
1. Revisar mensajes de error
2. Corregir archivos JSON
3. Volver a ejecutar validador
4. Repetir hasta que no haya errores

### Paso 5: Generar Archivos Derivados
**Tiempo estimado: 10 minutos**

#### 5.1 Generar Endpoints de API
```bash
# Generar endpoints desde modelo de datos
python 04-GENERATORS/generate-api-from-model.py --verbose
```

#### 5.2 Generar Types TypeScript
```bash
# Generar types desde modelo de datos
python 04-GENERATORS/generate-types-from-model.py --verbose
```

#### 5.3 Generar Schemas Pydantic
```bash
# Generar schemas desde modelo de datos
python 04-GENERATORS/generate-schemas-from-model.py --verbose
```

### Paso 6: Validar Coherencia
**Tiempo estimado: 10 minutos**

#### 6.1 Ejecutar Validación de Coherencia
```bash
# Validar coherencia Frontend-Backend
python 04-GENERATORS/validate-coherence.py --verbose
```

#### 6.2 Corregir Inconsistencias
Si hay inconsistencias:
1. Revisar mensajes de error
2. Corregir archivos correspondientes
3. Volver a ejecutar validación
4. Repetir hasta que no haya inconsistencias

---

## 📤 Outputs Esperados

### Archivos Completados
- ✅ `01-TEMPLATES/data-model.json` - Modelo de datos completo
- ✅ `01-TEMPLATES/ui-specification.json` - Especificación UI completa
- ✅ `01-TEMPLATES/project-config.json` - Configuración del proyecto
- ✅ `01-TEMPLATES/api-endpoints.json` - Endpoints generados automáticamente

### Archivos Generados
- ✅ `types/index.ts` - Types TypeScript principales
- ✅ `types/common.ts` - Types comunes
- ✅ `types/auth.ts` - Types de autenticación
- ✅ `types/{entity}.ts` - Types por entidad

### Validaciones Exitosas
- ✅ Validación de schemas JSON
- ✅ Validación de coherencia Frontend-Backend
- ✅ Validación de convenciones de nombres
- ✅ Validación de reglas de oro

---

## ✅ Checkpoint de Validación

### Criterios de Completitud
- [ ] **Modelo de datos** 100% completo y validado
- [ ] **Especificación UI** 100% completa y validada
- [ ] **Configuración** del proyecto completada
- [ ] **Archivos derivados** generados automáticamente
- [ ] **Validaciones** pasando sin errores
- [ ] **Coherencia** Frontend-Backend verificada

### Comandos de Validación
```bash
# Validación completa
python 02-SCHEMAS/validator.py --verbose

# Validación de coherencia
python 04-GENERATORS/validate-coherence.py --verbose

# Verificar archivos generados
ls -la 01-TEMPLATES/
ls -la types/
```

### Criterios de Éxito
- ✅ **Exit code 0** en todas las validaciones
- ✅ **0 errores** en la validación
- ✅ **Archivos generados** correctamente
- ✅ **Coherencia** verificada

---

## 🚨 Señales de Alerta

### ❌ Errores Comunes
- **JSON inválido**: Revisar sintaxis JSON
- **Campos faltantes**: Completar campos requeridos
- **Tipos incorrectos**: Verificar tipos de datos
- **Relaciones inválidas**: Verificar referencias a entidades

### ❌ Inconsistencias Comunes
- **Campos en UI no existen en modelo**: Agregar campos al modelo
- **Entidades referenciadas no existen**: Crear entidades faltantes
- **Tipos no coinciden**: Corregir tipos entre capas

### ❌ Problemas de Convenciones
- **Nombres incorrectos**: Seguir convenciones de nombres
- **Estructuras incorrectas**: Seguir patrones estándar

---

## 🎯 Próximos Pasos

Una vez completada la Fase 0:

1. **Revisar** todos los archivos generados
2. **Verificar** que la documentación sea completa
3. **Confirmar** que las validaciones pasen
4. **Proceder** a la Fase 1: Fundación

---

## 📚 Recursos Adicionales

### Documentación de Referencia
- `03-GUIDELINES/01-golden-rules.md` - Reglas de oro
- `03-GUIDELINES/02-naming-conventions.md` - Convenciones de nombres
- `01-TEMPLATES/data-model-example.json` - Ejemplo completo
- `01-TEMPLATES/ui-specification-example.json` - Ejemplo completo

### Herramientas de Validación
- `02-SCHEMAS/validator.py` - Validador principal
- `04-GENERATORS/validate-coherence.py` - Validador de coherencia

### Generadores Automáticos
- `04-GENERATORS/generate-api-from-model.py` - Generador de API
- `04-GENERATORS/generate-types-from-model.py` - Generador de types
- `04-GENERATORS/generate-schemas-from-model.py` - Generador de schemas

---

## 🏆 Recompensa por Completar la Fase

### ✅ Beneficios Inmediatos
- **Documentación completa** y coherente
- **Archivos generados** automáticamente
- **Validaciones** pasando sin errores
- **Base sólida** para el desarrollo

### ✅ Beneficios a Largo Plazo
- **Desarrollo más rápido** en fases siguientes
- **Menos errores** de integración
- **Código más limpio** y mantenible
- **Sistema robusto** desde el inicio

**¡La Fase 0 es la base de todo el proyecto! Inviértete tiempo aquí para ahorrar tiempo después.** 🎉
