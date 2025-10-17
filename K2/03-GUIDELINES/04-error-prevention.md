# 04-error-prevention.md

# Checklist de Prevención de Errores

Este documento contiene una lista de verificación exhaustiva para prevenir errores comunes durante el desarrollo de sistemas full-stack.

## 🔍 Validaciones de Modelo de Datos

### ✅ Estructura Básica
- [ ] **Entidades definidas**: Todas las entidades principales están identificadas
- [ ] **Campos completos**: Cada entidad tiene todos los campos necesarios
- [ ] **Tipos correctos**: Los tipos de datos son apropiados para cada campo
- [ ] **Relaciones válidas**: Las relaciones entre entidades están bien definidas
- [ ] **Índices necesarios**: Se han definido índices para campos de búsqueda frecuente

### ✅ Validaciones de Campos
- [ ] **Campos requeridos**: Se identifican claramente los campos obligatorios
- [ ] **Longitudes máximas**: Se definen límites de longitud para campos de texto
- [ ] **Patrones de validación**: Se especifican regex para campos con formato específico
- [ ] **Valores por defecto**: Se definen valores por defecto apropiados
- [ ] **Restricciones de unicidad**: Se marcan campos que deben ser únicos

### ✅ Convenciones de Nombres
- [ ] **Nombres de entidades**: PascalCase (ej: `User`, `Company`)
- [ ] **Nombres de tablas**: snake_case, singular (ej: `user`, `company`)
- [ ] **Nombres de campos**: snake_case (ej: `first_name`, `created_at`)
- [ ] **Nombres de relaciones**: Descriptivos y claros
- [ ] **Consistencia**: Mismo patrón en toda la aplicación

## 🔍 Validaciones de API

### ✅ Endpoints Completos
- [ ] **CRUD completo**: Cada entidad tiene Create, Read, Update, Delete
- [ ] **Endpoints de listado**: GET para obtener listas paginadas
- [ ] **Endpoints de detalle**: GET para obtener un elemento específico
- [ ] **Endpoints de creación**: POST para crear nuevos elementos
- [ ] **Endpoints de actualización**: PUT para actualizar elementos existentes
- [ ] **Endpoints de eliminación**: DELETE para eliminar elementos

### ✅ Schemas Pydantic
- [ ] **Schemas de creación**: Para validar datos de entrada en POST
- [ ] **Schemas de actualización**: Para validar datos de entrada en PUT
- [ ] **Schemas de respuesta**: Para estructurar datos de salida
- [ ] **Validaciones duplicadas**: Las mismas validaciones que en el modelo de datos
- [ ] **Mensajes de error**: Mensajes claros para cada validación

### ✅ Manejo de Errores
- [ ] **Códigos HTTP correctos**: 200, 201, 400, 401, 403, 404, 500
- [ ] **Mensajes descriptivos**: Errores que explican qué salió mal
- [ ] **Logging apropiado**: Registro de errores para debugging
- [ ] **Manejo de excepciones**: Captura y manejo de errores inesperados

## 🔍 Validaciones de Frontend

### ✅ Tipos TypeScript
- [ ] **Interfaces completas**: Todas las entidades tienen interfaces TypeScript
- [ ] **Tipos opcionales**: Campos opcionales marcados con `?`
- [ ] **Tipos de unión**: Para campos con valores limitados
- [ ] **Tipos de fecha**: Uso de `Date` o `string` consistente
- [ ] **Tipos de ID**: Uso consistente de `string` para UUIDs

### ✅ Componentes UI
- [ ] **Formularios completos**: Todos los campos del modelo están en los formularios
- [ ] **Validaciones del lado cliente**: Validaciones antes de enviar datos
- [ ] **Mensajes de error**: Mostrar errores de validación al usuario
- [ ] **Estados de carga**: Indicadores de carga durante operaciones
- [ ] **Confirmaciones**: Diálogos de confirmación para acciones destructivas

### ✅ Manejo de Estado
- [ ] **Estados de carga**: Loading, success, error para cada operación
- [ ] **Actualización de listas**: Refrescar listas después de operaciones
- [ ] **Optimistic updates**: Actualizar UI antes de confirmar con el servidor
- [ ] **Manejo de errores**: Mostrar errores de API al usuario

## 🔍 Validaciones de Integración

### ✅ Coherencia Frontend-Backend
- [ ] **Nombres de campos**: Mismos nombres en frontend y backend
- [ ] **Tipos de datos**: Tipos compatibles entre frontend y backend
- [ ] **Validaciones**: Mismas reglas de validación en ambos lados
- [ ] **Endpoints**: Todos los endpoints referenciados en frontend existen
- [ ] **Estructura de respuestas**: Respuestas de API compatibles con frontend

### ✅ Flujo de Datos
- [ ] **Creación**: Flujo completo desde formulario hasta base de datos
- [ ] **Lectura**: Datos se muestran correctamente en la UI
- [ ] **Actualización**: Cambios se reflejan en la UI y base de datos
- [ ] **Eliminación**: Elementos se eliminan correctamente
- [ ] **Paginación**: Listas grandes se manejan correctamente

## 🔍 Validaciones de Seguridad

### ✅ Autenticación
- [ ] **Protección de rutas**: Rutas protegidas requieren autenticación
- [ ] **Tokens válidos**: Verificación de tokens JWT
- [ ] **Expiración de tokens**: Manejo de tokens expirados
- [ ] **Logout**: Limpieza de tokens al cerrar sesión

### ✅ Autorización
- [ ] **Permisos por rol**: Diferentes permisos según el rol del usuario
- [ ] **Validación en backend**: Verificación de permisos en cada endpoint
- [ ] **Ocultación en frontend**: Ocultar elementos según permisos
- [ ] **Mensajes de acceso denegado**: Informar cuando no se tiene permiso

## 🔍 Validaciones de Base de Datos

### ✅ Migraciones
- [ ] **Migraciones incrementales**: Cada cambio tiene su migración
- [ ] **Rollback posible**: Migraciones pueden revertirse
- [ ] **Datos de prueba**: Seed data para desarrollo y testing
- [ ] **Índices**: Índices creados para campos de búsqueda

### ✅ Integridad de Datos
- [ ] **Foreign keys**: Relaciones entre tablas bien definidas
- [ ] **Constraints**: Restricciones de integridad implementadas
- [ ] **Soft deletes**: Eliminación lógica en lugar de física
- [ ] **Auditoría**: Campos de auditoría (created_at, updated_at)

## 🔍 Validaciones de Testing

### ✅ Tests Unitarios
- [ ] **Tests de modelos**: Validación de entidades de base de datos
- [ ] **Tests de servicios**: Lógica de negocio probada
- [ ] **Tests de endpoints**: API endpoints probados
- [ ] **Tests de componentes**: Componentes UI probados

### ✅ Tests de Integración
- [ ] **Flujos completos**: Tests end-to-end de funcionalidades
- [ ] **Base de datos**: Tests con base de datos real
- [ ] **API completa**: Tests de toda la API
- [ ] **Frontend completo**: Tests de toda la aplicación frontend

## 🔍 Validaciones de Performance

### ✅ Optimizaciones de Base de Datos
- [ ] **Consultas eficientes**: Queries optimizadas
- [ ] **Índices apropiados**: Índices para campos de búsqueda
- [ ] **Paginación**: Listas grandes paginadas
- [ ] **Lazy loading**: Carga perezosa de relaciones

### ✅ Optimizaciones de Frontend
- [ ] **Lazy loading**: Carga perezosa de componentes
- [ ] **Memoización**: Uso de React.memo y useMemo
- [ ] **Debouncing**: Debounce en búsquedas
- [ ] **Caching**: Cache de datos frecuentemente accedidos

## 🔍 Validaciones de Deploy

### ✅ Configuración de Producción
- [ ] **Variables de entorno**: Configuración separada por ambiente
- [ ] **Secrets**: Credenciales y tokens seguros
- [ ] **Logging**: Logs apropiados para producción
- [ ] **Monitoreo**: Herramientas de monitoreo configuradas

### ✅ Docker y Contenedores
- [ ] **Dockerfiles optimizados**: Imágenes eficientes
- [ ] **Multi-stage builds**: Builds optimizados
- [ ] **Health checks**: Verificación de salud de contenedores
- [ ] **Volúmenes**: Persistencia de datos configurada

## 🚨 Errores Comunes a Evitar

### ❌ Errores de Nombres
- **Problema**: Campos con nombres diferentes en frontend y backend
- **Solución**: Usar el mismo nombre en toda la aplicación
- **Prevención**: Validación automática de coherencia

### ❌ Errores de Tipos
- **Problema**: Tipos incompatibles entre frontend y backend
- **Solución**: Usar tipos consistentes en toda la aplicación
- **Prevención**: Generación automática de tipos desde modelo

### ❌ Errores de Validación
- **Problema**: Validaciones diferentes en frontend y backend
- **Solución**: Implementar las mismas validaciones en ambos lados
- **Prevención**: Generación automática de validaciones

### ❌ Errores de Endpoints
- **Problema**: Endpoints referenciados en frontend que no existen
- **Solución**: Verificar que todos los endpoints existan
- **Prevención**: Validación automática de referencias

### ❌ Errores de Estado
- **Problema**: Estado inconsistente entre frontend y backend
- **Solución**: Sincronizar estado después de operaciones
- **Prevención**: Patrones de manejo de estado consistentes

## 📋 Checklist de Ejecución

### Antes de Cada Commit
- [ ] Ejecutar validación de coherencia
- [ ] Ejecutar tests unitarios
- [ ] Verificar que no hay errores de linting
- [ ] Confirmar que la aplicación funciona localmente

### Antes de Cada Deploy
- [ ] Ejecutar todos los tests
- [ ] Ejecutar validación de coherencia
- [ ] Verificar configuración de producción
- [ ] Confirmar que la aplicación funciona en staging

### Antes de Cada Release
- [ ] Ejecutar tests de integración completos
- [ ] Verificar documentación actualizada
- [ ] Confirmar que no hay breaking changes
- [ ] Preparar rollback plan

## 🛠️ Herramientas de Validación

### Scripts Automáticos
- **`validate-coherence.py`**: Valida coherencia frontend-backend
- **`validator.py`**: Valida archivos JSON contra schemas
- **`generate-tests.py`**: Genera tests automáticos
- **`generate-schemas-from-model.py`**: Genera schemas desde modelo

### Comandos de Validación
```bash
# Validar coherencia
python 04-GENERATORS/validate-coherence.py --verbose

# Validar archivos JSON
python 02-SCHEMAS/validator.py

# Generar tests
python 04-GENERATORS/generate-tests.py --type backend --verbose

# Generar schemas
python 04-GENERATORS/generate-schemas-from-model.py --verbose
```

## 📚 Recursos Adicionales

- [Golden Rules](01-golden-rules.md): Reglas fundamentales del proyecto
- [Naming Conventions](02-naming-conventions.md): Convenciones de nombres
- [CRUD Pattern](03-crud-pattern.md): Patrón estándar para CRUD
- [Frontend-Backend Sync](05-frontend-backend-sync.md): Mantener coherencia

---

**Recuerda**: La prevención de errores es más eficiente que la corrección. Usa este checklist en cada fase del desarrollo para mantener la calidad y coherencia del sistema.
