# 05-frontend-backend-sync.md

# Mantener Coherencia Frontend-Backend

Este documento describe estrategias y herramientas para mantener la sincronización entre frontend y backend, evitando inconsistencias que causan errores.

## 🎯 Objetivo

Mantener una coherencia perfecta entre:
- **Modelo de datos** (Base de datos)
- **API** (Backend)
- **UI** (Frontend)

## 🔄 Estrategias de Sincronización

### 1. Fuente Única de Verdad

**Principio**: El modelo de datos (`data-model.json`) es la fuente única de verdad.

```
data-model.json (fuente única)
    ↓
    ├── Genera schemas Pydantic (backend)
    ├── Genera interfaces TypeScript (frontend)
    ├── Genera endpoints API (backend)
    └── Genera componentes UI (frontend)
```

**Beneficios**:
- Elimina inconsistencias
- Cambios centralizados
- Generación automática
- Menos errores humanos

### 2. Generación Automática

**Herramientas disponibles**:
- `generate-schemas-from-model.py`: Genera schemas Pydantic
- `generate-types-from-model.py`: Genera interfaces TypeScript
- `generate-api-from-model.py`: Genera endpoints API
- `validate-coherence.py`: Valida coherencia

**Flujo de trabajo**:
1. Modificar `data-model.json`
2. Ejecutar generadores automáticos
3. Validar coherencia
4. Commit de cambios

### 3. Validación Continua

**Validaciones automáticas**:
- Campos en UI existen en modelo
- Endpoints referenciados existen
- Tipos coinciden entre frontend y backend
- Validaciones son consistentes

**Cuándo ejecutar**:
- Antes de cada commit
- En CI/CD pipeline
- Durante desarrollo
- Antes de deploy

## 🛠️ Herramientas de Sincronización

### Script de Validación de Coherencia

```bash
# Validar coherencia completa
python 04-GENERATORS/validate-coherence.py --verbose

# Validar solo referencias de entidades
python 04-GENERATORS/validate-coherence.py --check entities

# Validar solo tipos de datos
python 04-GENERATORS/validate-coherence.py --check types
```

**Qué valida**:
- Referencias de entidades en UI
- Referencias de campos en formularios
- Referencias de endpoints en acciones
- Consistencia de tipos de datos
- Reglas de validación
- Convenciones de nombres

### Generadores Automáticos

```bash
# Generar schemas Pydantic
python 04-GENERATORS/generate-schemas-from-model.py --verbose

# Generar interfaces TypeScript
python 04-GENERATORS/generate-types-from-model.py --verbose

# Generar endpoints API
python 04-GENERATORS/generate-api-from-model.py --verbose
```

**Beneficios**:
- Elimina errores de transcripción
- Mantiene consistencia automática
- Reduce tiempo de desarrollo
- Previene inconsistencias

## 📋 Checklist de Sincronización

### ✅ Antes de Modificar Modelo de Datos
- [ ] **Backup**: Hacer backup del modelo actual
- [ ] **Impacto**: Evaluar impacto en frontend y backend
- [ ] **Plan**: Planificar cambios necesarios
- [ ] **Tests**: Preparar tests para validar cambios

### ✅ Después de Modificar Modelo de Datos
- [ ] **Generar schemas**: Ejecutar generador de schemas Pydantic
- [ ] **Generar tipos**: Ejecutar generador de interfaces TypeScript
- [ ] **Generar endpoints**: Ejecutar generador de endpoints API
- [ ] **Validar coherencia**: Ejecutar validador de coherencia
- [ ] **Actualizar tests**: Actualizar tests existentes
- [ ] **Probar cambios**: Probar cambios en desarrollo

### ✅ Antes de Cada Commit
- [ ] **Validar coherencia**: Ejecutar validador de coherencia
- [ ] **Tests unitarios**: Ejecutar tests unitarios
- [ ] **Linting**: Verificar que no hay errores de linting
- [ ] **Funcionalidad**: Confirmar que la aplicación funciona

### ✅ Antes de Cada Deploy
- [ ] **Tests completos**: Ejecutar todos los tests
- [ ] **Validación completa**: Ejecutar validación de coherencia
- [ ] **Configuración**: Verificar configuración de producción
- [ ] **Staging**: Probar en ambiente de staging

## 🔍 Detección de Desincronizaciones

### Síntomas Comunes

**1. Errores de Compilación**
- Tipos TypeScript no coinciden con API
- Campos faltantes en interfaces
- Tipos incorrectos en componentes

**2. Errores de Runtime**
- Campos no encontrados en respuestas API
- Validaciones fallan en frontend
- Endpoints no encontrados

**3. Errores de Validación**
- Validaciones diferentes en frontend y backend
- Mensajes de error inconsistentes
- Reglas de validación no coinciden

### Herramientas de Detección

**1. Validador de Coherencia**
```bash
python 04-GENERATORS/validate-coherence.py --verbose
```

**2. Tests de Integración**
```bash
python 04-GENERATORS/generate-tests.py --type integration
```

**3. Linting y Type Checking**
```bash
# Frontend
npm run lint
npm run type-check

# Backend
python -m flake8
python -m mypy
```

## 🔧 Resolución de Desincronizaciones

### Paso 1: Identificar la Fuente del Problema

**Preguntas clave**:
- ¿El modelo de datos está actualizado?
- ¿Los generadores se ejecutaron después del último cambio?
- ¿Hay cambios manuales que no se reflejaron?
- ¿Hay conflictos de merge?

### Paso 2: Sincronizar desde la Fuente

**Si el problema está en el modelo de datos**:
1. Actualizar `data-model.json`
2. Ejecutar todos los generadores
3. Validar coherencia
4. Commit de cambios

**Si el problema está en código generado**:
1. Regenerar desde modelo de datos
2. Resolver conflictos manuales
3. Validar coherencia
4. Commit de cambios

### Paso 3: Validar la Solución

**Verificaciones**:
- [ ] Validador de coherencia pasa
- [ ] Tests unitarios pasan
- [ ] Tests de integración pasan
- [ ] Aplicación funciona correctamente

## 📚 Patrones de Sincronización

### Patrón 1: Cambio en Modelo de Datos

```
1. Modificar data-model.json
2. Ejecutar generadores automáticos
3. Validar coherencia
4. Actualizar tests
5. Commit de cambios
```

### Patrón 2: Cambio en API

```
1. Modificar endpoint en backend
2. Actualizar data-model.json si es necesario
3. Ejecutar generadores automáticos
4. Validar coherencia
5. Actualizar tests
6. Commit de cambios
```

### Patrón 3: Cambio en Frontend

```
1. Modificar componente en frontend
2. Verificar que coincide con modelo de datos
3. Ejecutar validador de coherencia
4. Actualizar tests si es necesario
5. Commit de cambios
```

## 🚨 Errores Comunes y Soluciones

### Error 1: Campo Faltante en Frontend

**Síntoma**: Error "Property 'field_name' does not exist"

**Causa**: Campo agregado en backend pero no en frontend

**Solución**:
1. Verificar que el campo esté en `data-model.json`
2. Ejecutar generador de tipos TypeScript
3. Actualizar componente que usa el campo

### Error 2: Endpoint No Encontrado

**Síntoma**: Error 404 en llamadas API

**Causa**: Endpoint referenciado en frontend no existe en backend

**Solución**:
1. Verificar que el endpoint esté en `api-endpoints.json`
2. Ejecutar generador de endpoints API
3. Implementar endpoint en backend

### Error 3: Validación Inconsistente

**Síntoma**: Validación pasa en frontend pero falla en backend

**Causa**: Reglas de validación diferentes

**Solución**:
1. Verificar reglas en `data-model.json`
2. Ejecutar generador de schemas Pydantic
3. Ejecutar generador de validaciones frontend

### Error 4: Tipo Incorrecto

**Síntoma**: Error de tipo TypeScript

**Causa**: Tipo definido incorrectamente en modelo de datos

**Solución**:
1. Corregir tipo en `data-model.json`
2. Ejecutar generador de tipos TypeScript
3. Ejecutar generador de schemas Pydantic

## 🔄 Flujo de Trabajo Recomendado

### Desarrollo Diario

1. **Inicio del día**:
   - Ejecutar validador de coherencia
   - Verificar que no hay desincronizaciones

2. **Durante el desarrollo**:
   - Modificar modelo de datos si es necesario
   - Ejecutar generadores automáticos
   - Validar coherencia frecuentemente

3. **Antes de commit**:
   - Ejecutar validador de coherencia
   - Ejecutar tests unitarios
   - Verificar linting

### Desarrollo de Features

1. **Planificación**:
   - Definir cambios en modelo de datos
   - Planificar impacto en frontend y backend

2. **Implementación**:
   - Modificar modelo de datos
   - Ejecutar generadores automáticos
   - Implementar lógica de negocio
   - Implementar UI

3. **Validación**:
   - Ejecutar validador de coherencia
   - Ejecutar tests completos
   - Probar funcionalidad

4. **Deploy**:
   - Validar en staging
   - Ejecutar tests de integración
   - Deploy a producción

## 📊 Métricas de Sincronización

### Indicadores de Salud

**Coherencia**:
- Porcentaje de campos sincronizados
- Número de validaciones consistentes
- Tiempo entre cambio y sincronización

**Calidad**:
- Número de errores de coherencia
- Tiempo de resolución de desincronizaciones
- Frecuencia de regeneración automática

### Herramientas de Monitoreo

**CI/CD Pipeline**:
- Validación automática en cada commit
- Notificaciones de desincronizaciones
- Bloqueo de deploy si hay errores

**Dashboard de Coherencia**:
- Estado actual de sincronización
- Historial de cambios
- Alertas de desincronización

## 🎯 Mejores Prácticas

### 1. Automatización Máxima

**Principio**: Automatizar todo lo que se pueda automatizar.

**Implementación**:
- Generadores automáticos para todo
- Validación automática en CI/CD
- Notificaciones automáticas de errores

### 2. Validación Temprana

**Principio**: Validar coherencia lo antes posible.

**Implementación**:
- Validación en tiempo real durante desarrollo
- Validación automática en cada commit
- Validación antes de cada deploy

### 3. Documentación Actualizada

**Principio**: Mantener documentación sincronizada con código.

**Implementación**:
- Generación automática de documentación
- Actualización automática de ejemplos
- Sincronización de documentación con cambios

### 4. Tests Comprehensivos

**Principio**: Tests que validen coherencia end-to-end.

**Implementación**:
- Tests de integración completos
- Tests de coherencia automáticos
- Tests de regresión para cambios

## 📚 Recursos Adicionales

- [Error Prevention](04-error-prevention.md): Checklist de prevención de errores
- [Golden Rules](01-golden-rules.md): Reglas fundamentales
- [Naming Conventions](02-naming-conventions.md): Convenciones de nombres
- [CRUD Pattern](03-crud-pattern.md): Patrón estándar para CRUD

---

**Recuerda**: La sincronización entre frontend y backend es un proceso continuo que requiere disciplina y herramientas adecuadas. Usa este documento como guía para mantener la coherencia del sistema.
