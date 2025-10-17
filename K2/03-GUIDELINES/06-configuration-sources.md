# 📋 Fuentes de Verdad: config.yaml vs data-model.json

## Principio de Separación de Responsabilidades

El sistema SLP3-K2 utiliza **dos fuentes de verdad complementarias** siguiendo mejores prácticas de arquitectura:

---

## 1. config.yaml - Configuración Operativa

### Propósito
Almacena toda la **configuración operativa y de entorno** del sistema.

### Responsabilidades
- **Puertos y hosts** de servicios
- **Credenciales de base de datos**
- **URLs y dominios**
- **Variables de entorno**
- **Configuración de deployment**
- **Secretos y API keys** (referenciados, no almacenados)

### Ubicación
`/home/jpri/dev/SLP3/config.yaml`

### Ejemplo
```yaml
backend:
  host: 0.0.0.0
  port: 8000

frontend:
  host: 0.0.0.0
  port: 3000

database:
  name: slp3_k2
  host: localhost
  port: 5432
  user: slp3_user
  password: slp3_password
```

### Ventajas
✅ Fácil de leer y editar  
✅ Soporte multi-entorno (dev/staging/prod)  
✅ Compatible con 12-Factor App  
✅ Usado por herramientas DevOps (Docker, Kubernetes)  

---

## 2. data-model.json - Estructura de Datos

### Propósito
Define la **estructura completa de datos** del sistema y es la base para generadores K2.

### Responsabilidades
- **Entidades** (tablas de BD)
- **Campos y tipos de datos**
- **Relaciones entre entidades**
- **Validaciones de negocio**
- **Constraints y índices de BD**
- **Metadata de entidades**

### Ubicación
`/home/jpri/dev/SLP3/K2/01-TEMPLATES/data-model.json`

### Ejemplo
```json
{
  "entities": [
    {
      "name": "User",
      "table_name": "users",
      "fields": [
        {"name": "id", "type": "uuid", "required": true},
        {"name": "first_name", "type": "string", "max_length": 100},
        {"name": "last_name", "type": "string", "max_length": 100}
      ],
      "relationships": [...],
      "constraints": [...]
    }
  ]
}
```

### Ventajas
✅ Compatible con generadores K2  
✅ Define estructura de datos de forma declarativa  
✅ Garantiza coherencia entre capas  
✅ Facilita regeneración de código  

---

## 3. Flujo de Trabajo

### Proceso de Desarrollo

```
┌─────────────────┐
│  config.yaml    │ ← Configuración operativa
│  (Deployment)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ data-model.json │ ← Estructura de datos
│  (Source of     │
│   Truth K2)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Generadores K2 │
│  - Schemas      │
│  - Entities     │
│  - Services     │
│  - Endpoints    │
│  - Components   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Código Fuente  │
│  Backend +      │
│  Frontend       │
└─────────────────┘
```

### Sincronización

- **config.yaml** → Variables de entorno, Docker Compose
- **data-model.json** → Generadores K2 → Código

### Cambios

**Para cambiar configuración operativa:**
1. Editar `config.yaml`
2. Actualizar `.env` y `docker-compose.yml`
3. Reiniciar servicios

**Para cambiar estructura de datos:**
1. Editar `data-model.json`
2. Ejecutar generadores K2
3. Aplicar migraciones de BD
4. Actualizar código custom si es necesario

---

## 4. Reglas de Oro

### ✅ HACER

1. **Mantener config.yaml sincronizado** con variables de entorno
2. **Usar data-model.json como única fuente** para estructura de datos
3. **Ejecutar generadores K2** después de cambios en data-model.json
4. **Versionar ambos archivos** en control de código
5. **Documentar cambios** en changelog

### ❌ NO HACER

1. **NO duplicar configuración** entre archivos
2. **NO editar código generado** sin actualizar data-model.json
3. **NO hardcodear valores** que deberían estar en config.yaml
4. **NO mezclar responsabilidades** entre archivos
5. **NO saltarse validadores** K2 después de cambios

---

## 5. Validación de Coherencia

### Script de Validación

```bash
# Validar que config.yaml está sincronizado
python K2/02-SCHEMAS/validate-config.py

# Validar que data-model.json es coherente
python K2/02-SCHEMAS/validator.py

# Validar que código coincide con data-model.json
python K2/04-GENERATORS/validate-coherence.py
```

---

## 6. Ejemplos de Uso

### Cambiar Puerto del Frontend

```yaml
# config.yaml
frontend:
  port: 3000  # ← Cambiar aquí
```

```bash
# Aplicar cambios
docker-compose down
docker-compose up -d
```

### Agregar Campo a Entidad

```json
// data-model.json
{
  "name": "User",
  "fields": [
    ...,
    {"name": "phone", "type": "string"}  // ← Agregar aquí
  ]
}
```

```bash
# Regenerar código
python K2/04-GENERATORS/generate-schemas-from-model.py
python K2/04-GENERATORS/generate-models-sqlalchemy.py

# Crear migración
alembic revision --autogenerate -m "add phone to user"
alembic upgrade head
```

---

## 7. Archivos Relacionados

### Configuración
- `/config.yaml` - Configuración centralizada
- `/.env` - Variables de entorno (no versionado)
- `/docker-compose.yml` - Configuración Docker

### Estructura de Datos
- `/K2/01-TEMPLATES/data-model.json` - Fuente de verdad
- `/K2/01-TEMPLATES/project-config.json` - Sincronizado con config.yaml

### Generados (NO editar directamente)
- `backend/src/app/domain/entities/*.py` - Generados de data-model.json
- `backend/src/app/schemas/*.py` - Generados de data-model.json

---

## 8. Decisión Tomada: 2025-10-15

**Arquitectura aprobada: HÍBRIDA**

- **config.yaml** = Configuración operativa
- **data-model.json** = Estructura de datos
- Ambos archivos son fuentes de verdad en sus respectivos dominios
- NO se mezclan responsabilidades
- Siguen principios de 12-Factor App + K2

Esta decisión está documentada y debe mantenerse en todas las fases del proyecto.

