# 🏆 10 Reglas de Oro Inviolables

## 🎯 Introducción

Estas son las **10 reglas de oro** que **NUNCA** debes violar al desarrollar con este kit. Son la base de la metodología y garantizan que tu sistema funcione sin errores.

**❌ Violar cualquiera de estas reglas = Sistema con errores garantizados**
**✅ Seguir todas estas reglas = Sistema funcionando perfectamente**

---

## 1️⃣ Un Campo, Un Nombre

### La Regla
**El mismo campo debe tener el mismo nombre en todas las capas del sistema.**

### Ejemplo Correcto ✅
```json
// Base de Datos
"user_id" -> "user_id"

// Backend API
"user_id" -> "user_id"

// Frontend (conversión automática)
"user_id" -> "userId"
```

### Ejemplo Incorrecto ❌
```json
// Base de Datos
"user_id" -> "user_id"

// Backend API
"user_id" -> "userId"

// Frontend
"user_id" -> "user-id"
```

### Por Qué es Importante
- Evita errores de mapeo entre capas
- Facilita el mantenimiento
- Reduce bugs de integración

---

## 2️⃣ Tipos Consistentes

### La Regla
**Un campo debe tener el mismo tipo de dato en todas las capas.**

### Ejemplo Correcto ✅
```json
// Base de Datos
"age": "INTEGER"

// Backend API
"age": "int"

// Frontend
"age": "number"
```

### Ejemplo Incorrecto ❌
```json
// Base de Datos
"age": "INTEGER"

// Backend API
"age": "string"

// Frontend
"age": "number"
```

### Por Qué es Importante
- Evita errores de conversión de tipos
- Previene bugs de validación
- Mantiene coherencia de datos

---

## 3️⃣ CRUD Completo o Nada

### La Regla
**Si defines una entidad, debe tener CRUD completo: Create, Read, Update, Delete.**

### Ejemplo Correcto ✅
```json
// Entidad User con CRUD completo
GET    /api/v1/users/          // Listar usuarios
GET    /api/v1/users/{id}      // Obtener usuario
POST   /api/v1/users/          // Crear usuario
PUT    /api/v1/users/{id}      // Actualizar usuario
DELETE /api/v1/users/{id}      // Eliminar usuario
```

### Ejemplo Incorrecto ❌
```json
// Entidad User con CRUD incompleto
GET    /api/v1/users/          // Solo listar
POST   /api/v1/users/          // Solo crear
// ❌ Falta UPDATE y DELETE
```

### Por Qué es Importante
- Evita funcionalidad parcial
- Facilita el desarrollo completo
- Previene inconsistencias

---

## 4️⃣ Validaciones Duplicadas

### La Regla
**Toda validación debe existir en Frontend Y Backend.**

### Ejemplo Correcto ✅
```javascript
// Frontend (para UX)
if (email.length < 5) {
  showError("Email muy corto");
  return;
}

// Backend (para seguridad)
if len(email) < 5:
    raise ValidationError("Email muy corto")
```

### Ejemplo Incorrecto ❌
```javascript
// Solo Frontend (❌ Inseguro)
if (email.length < 5) {
  showError("Email muy corto");
  return;
}

// Backend sin validación (❌ Vulnerable)
```

### Por Qué es Importante
- Frontend: Mejor experiencia de usuario
- Backend: Seguridad y integridad
- Nunca confíes solo en el frontend

---

## 5️⃣ Nombres en Inglés

### La Regla
**Todos los nombres de campos, entidades y funciones deben estar en inglés.**

### Ejemplo Correcto ✅
```json
{
  "name": "User",
  "fields": [
    {"name": "first_name", "type": "string"},
    {"name": "last_name", "type": "string"},
    {"name": "email", "type": "string"}
  ]
}
```

### Ejemplo Incorrecto ❌
```json
{
  "name": "Usuario",
  "fields": [
    {"name": "nombre", "type": "string"},
    {"name": "apellido", "type": "string"},
    {"name": "correo", "type": "string"}
  ]
}
```

### Por Qué es Importante
- Estándar internacional
- Facilita colaboración
- Evita problemas de encoding

---

## 6️⃣ IDs Siempre UUID

### La Regla
**Todos los IDs deben ser UUID, nunca auto-increment.**

### Ejemplo Correcto ✅
```json
{
  "name": "User",
  "fields": [
    {
      "name": "id",
      "type": "uuid",
      "required": true,
      "unique": true,
      "default": "uuid_generate_v4()"
    }
  ]
}
```

### Ejemplo Incorrecto ❌
```json
{
  "name": "User",
  "fields": [
    {
      "name": "id",
      "type": "integer",
      "required": true,
      "unique": true,
      "default": "auto_increment"
    }
  ]
}
```

### Por Qué es Importante
- Evita problemas de sincronización
- Facilita replicación de BD
- Mejor para APIs distribuidas

---

## 7️⃣ Timestamps Siempre Incluidos

### La Regla
**Toda entidad debe tener campos `created_at` y `updated_at`.**

### Ejemplo Correcto ✅
```json
{
  "name": "User",
  "fields": [
    {"name": "id", "type": "uuid"},
    {"name": "email", "type": "string"},
    {"name": "created_at", "type": "datetime", "default": "CURRENT_TIMESTAMP"},
    {"name": "updated_at", "type": "datetime", "default": "CURRENT_TIMESTAMP"}
  ]
}
```

### Ejemplo Incorrecto ❌
```json
{
  "name": "User",
  "fields": [
    {"name": "id", "type": "uuid"},
    {"name": "email", "type": "string"}
    // ❌ Falta created_at y updated_at
  ]
}
```

### Por Qué es Importante
- Auditoría y trazabilidad
- Debugging y análisis
- Funcionalidades de negocio

---

## 8️⃣ Soft Deletes Preferidos

### La Regla
**Usa soft deletes (campo `is_active`) en lugar de eliminar registros físicamente.**

### Ejemplo Correcto ✅
```json
{
  "name": "User",
  "fields": [
    {"name": "id", "type": "uuid"},
    {"name": "email", "type": "string"},
    {"name": "is_active", "type": "boolean", "default": true}
  ]
}
```

### Ejemplo Incorrecto ❌
```json
// Eliminar registro físicamente
DELETE FROM users WHERE id = 'uuid';
```

### Por Qué es Importante
- Preserva historial
- Facilita recuperación
- Cumple regulaciones

---

## 9️⃣ Responses Siempre con Estructura Estándar

### La Regla
**Todas las respuestas de API deben seguir la misma estructura.**

### Ejemplo Correcto ✅
```json
// Respuesta exitosa
{
  "success": true,
  "data": {...},
  "message": "Operación exitosa",
  "timestamp": "2024-01-01T10:00:00Z"
}

// Respuesta de error
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Email inválido",
    "details": {...}
  },
  "timestamp": "2024-01-01T10:00:00Z"
}
```

### Ejemplo Incorrecto ❌
```json
// Respuesta inconsistente
{
  "user": {...},
  "status": "ok"
}
```

### Por Qué es Importante
- Consistencia en el frontend
- Facilita manejo de errores
- Mejor experiencia de desarrollo

---

## 🔟 Errores Siempre con Códigos y Mensajes Claros

### La Regla
**Todos los errores deben tener código específico y mensaje descriptivo.**

### Ejemplo Correcto ✅
```json
{
  "success": false,
  "error": {
    "code": "USER_NOT_FOUND",
    "message": "Usuario con ID 'uuid' no encontrado",
    "details": {
      "user_id": "uuid",
      "suggestion": "Verificar que el ID sea correcto"
    }
  }
}
```

### Ejemplo Incorrecto ❌
```json
{
  "success": false,
  "error": "Error"
}
```

### Por Qué es Importante
- Facilita debugging
- Mejor experiencia de usuario
- Permite manejo específico de errores

---

## 🚨 Checklist de Cumplimiento

Antes de continuar con cualquier desarrollo, verifica que cumples **TODAS** estas reglas:

### ✅ Regla 1: Un Campo, Un Nombre
- [ ] Campos tienen mismo nombre en DB, API y Frontend
- [ ] Conversión automática configurada
- [ ] Sin inconsistencias de nombres

### ✅ Regla 2: Tipos Consistentes
- [ ] Tipos coinciden entre todas las capas
- [ ] Validaciones de tipo implementadas
- [ ] Sin conversiones forzadas

### ✅ Regla 3: CRUD Completo
- [ ] Todas las entidades tienen CREATE
- [ ] Todas las entidades tienen READ
- [ ] Todas las entidades tienen UPDATE
- [ ] Todas las entidades tienen DELETE

### ✅ Regla 4: Validaciones Duplicadas
- [ ] Validaciones en Frontend implementadas
- [ ] Validaciones en Backend implementadas
- [ ] Validaciones son idénticas

### ✅ Regla 5: Nombres en Inglés
- [ ] Entidades en inglés
- [ ] Campos en inglés
- [ ] Funciones en inglés

### ✅ Regla 6: IDs UUID
- [ ] Todos los IDs son UUID
- [ ] Sin auto-increment
- [ ] Generación automática configurada

### ✅ Regla 7: Timestamps Incluidos
- [ ] Campo `created_at` en todas las entidades
- [ ] Campo `updated_at` en todas las entidades
- [ ] Valores por defecto configurados

### ✅ Regla 8: Soft Deletes
- [ ] Campo `is_active` implementado
- [ ] Lógica de soft delete en servicios
- [ ] Sin eliminaciones físicas

### ✅ Regla 9: Responses Estándar
- [ ] Estructura de respuesta consistente
- [ ] Campos `success`, `data`, `message`
- [ ] Timestamps incluidos

### ✅ Regla 10: Errores Claros
- [ ] Códigos de error específicos
- [ ] Mensajes descriptivos
- [ ] Detalles de error incluidos

---

## 🎯 Consecuencias de Violar las Reglas

### ❌ Violar Regla 1-2: Inconsistencias de Datos
- Errores de mapeo entre capas
- Bugs de integración
- Datos corruptos

### ❌ Violar Regla 3: Funcionalidad Incompleta
- Sistema parcialmente funcional
- Experiencia de usuario pobre
- Mantenimiento difícil

### ❌ Violar Regla 4: Vulnerabilidades de Seguridad
- Ataques de inyección
- Datos no validados
- Compromiso del sistema

### ❌ Violar Regla 5-6: Problemas de Estándares
- Código no profesional
- Problemas de internacionalización
- Dificultad de mantenimiento

### ❌ Violar Regla 7-8: Pérdida de Trazabilidad
- Sin auditoría
- Sin historial
- Sin recuperación

### ❌ Violar Regla 9-10: Experiencia de Desarrollo Pobre
- Debugging difícil
- Manejo de errores inconsistente
- Desarrollo lento

---

## 🏆 Recompensa por Cumplir las Reglas

### ✅ Sistema Robusto
- Sin errores de integración
- Funcionalidad completa
- Seguridad garantizada

### ✅ Desarrollo Rápido
- Código predecible
- Debugging fácil
- Mantenimiento simple

### ✅ Calidad Profesional
- Estándares internacionales
- Código limpio
- Documentación coherente

---

## 🚀 Próximos Pasos

1. **Memoriza** estas 10 reglas
2. **Aplica** el checklist antes de cada desarrollo
3. **Usa** los generadores automáticos para cumplir las reglas
4. **Valida** constantemente con `python validator.py`

**¡Estas reglas son tu garantía de éxito!** 🎉
