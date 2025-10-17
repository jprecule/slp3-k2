# Documentación del Sistema de Leads - SLP3-K2

## Flujo de Gestión de Leads

### 1. Creación Automática de Leads (Flujo Principal)

Los leads se crean **automáticamente** a través de la captura de datos de formularios en las landing pages:

#### Proceso de Captura:
1. **Usuario visita landing page** → Completa formulario de contacto
2. **Sistema valida datos** → Verifica campos requeridos y formato
3. **Lead se crea automáticamente** → Se almacena en base de datos
4. **Notificaciones enviadas** → Email a empresa y/o usuario
5. **Lead disponible para gestión** → Aparece en panel administrativo

#### Campos Capturados Automáticamente:
- **Datos personales**: Nombre, apellido, email, teléfono
- **Información contextual**: Empresa asociada, campaña activa, landing page origen
- **Metadatos**: Fecha/hora de captura, IP, user agent, fuente de tráfico
- **Estado inicial**: Siempre se crea como "Nuevo"

### 2. CRUD Administrativo de Leads (Gestión Manual)

El sistema también permite **gestión manual** de leads para efectos administrativos:

#### Funcionalidades CRUD:
- **Create (Crear)**: Crear leads manualmente desde el panel admin
- **Read (Leer)**: Ver detalles completos del lead
- **Update (Actualizar)**: Modificar información del lead
- **Delete (Eliminar)**: Eliminar leads del sistema

#### Casos de Uso del CRUD Manual:
- **Corrección de datos**: Corregir información capturada incorrectamente
- **Migración de datos**: Importar leads desde sistemas externos
- **Gestión de calidad**: Eliminar leads duplicados o inválidos
- **Seguimiento manual**: Actualizar estado de leads contactados

### 3. Estados de Leads

#### Estados Automáticos:
- **Nuevo**: Lead recién capturado (estado inicial)
- **Contactado**: Lead ha sido contactado por el equipo de ventas
- **Entregado**: Lead entregado a cliente final
- **Rebotado**: Lead con email inválido o sin respuesta

#### Transiciones de Estado:
- **Automáticas**: Solo "Nuevo" se asigna automáticamente
- **Manuales**: Todos los demás estados requieren intervención humana

### 4. Integración con Landing Pages

#### Configuración de Formularios:
- **Campos dinámicos**: Cada landing page puede tener campos personalizados
- **Validaciones**: Reglas de validación específicas por formulario
- **Mapeo de datos**: Asociación automática con empresa/campaña
- **Webhooks**: Notificaciones en tiempo real a sistemas externos

#### Flujo Técnico:
```
Landing Page Form → API Validation → Lead Creation → Database Storage → Notifications
```

### 5. Métricas y Reportes

#### Métricas Automáticas:
- **Total de leads**: Contador general
- **Leads por estado**: Distribución por estado actual
- **Leads por período**: Capturas por día/semana/mes
- **Conversión por landing**: Efectividad de cada landing page

#### Filtros Disponibles:
- **Por empresa**: Leads de una empresa específica
- **Por campaña**: Leads de una campaña específica
- **Por landing page**: Leads de una landing específica
- **Por rango de fechas**: Leads capturados en período específico
- **Por estado**: Leads en estado específico

### 6. Consideraciones Técnicas

#### Seguridad:
- **Validación de datos**: Sanitización de inputs del formulario
- **Rate limiting**: Prevención de spam en formularios
- **Captcha**: Protección contra bots automatizados
- **HTTPS**: Encriptación de datos en tránsito

#### Performance:
- **Creación asíncrona**: Procesamiento en background
- **Caché de métricas**: Optimización de consultas frecuentes
- **Índices de base de datos**: Optimización de búsquedas
- **Paginación**: Manejo eficiente de grandes volúmenes

### 7. Casos de Uso del Sistema

#### Para Administradores:
- **Monitoreo**: Ver todos los leads capturados
- **Gestión**: Actualizar estados y información
- **Reportes**: Exportar datos para análisis
- **Configuración**: Ajustar parámetros de captura

#### Para Empresas:
- **Recepción**: Recibir notificaciones de nuevos leads
- **Seguimiento**: Actualizar estado de leads contactados
- **Análisis**: Ver métricas de conversión
- **Exportación**: Descargar datos de leads

#### Para Desarrolladores:
- **API**: Integración con sistemas externos
- **Webhooks**: Notificaciones en tiempo real
- **Logs**: Auditoría de capturas y modificaciones
- **Testing**: Simulación de captura de leads

### 8. Flujo de Datos Completo

```
1. Usuario completa formulario en landing page
   ↓
2. Datos enviados a API de captura
   ↓
3. Validación y sanitización de datos
   ↓
4. Creación automática de lead en base de datos
   ↓
5. Asignación de metadatos (empresa, campaña, landing)
   ↓
6. Envío de notificaciones (email, webhook)
   ↓
7. Lead disponible en panel administrativo
   ↓
8. Gestión manual por parte del equipo
   ↓
9. Actualización de estado y seguimiento
   ↓
10. Reportes y análisis de conversión
```

### 9. Configuración del Sistema

#### Variables de Entorno:
- `LEAD_CAPTURE_ENABLED`: Habilitar captura automática
- `LEAD_NOTIFICATIONS`: Configurar notificaciones
- `LEAD_RETENTION_DAYS`: Días de retención de datos
- `LEAD_EXPORT_FORMAT`: Formato de exportación por defecto

#### Configuraciones por Empresa:
- **Campos requeridos**: Personalización por empresa
- **Notificaciones**: Destinatarios específicos
- **Estados personalizados**: Estados adicionales por empresa
- **Integraciones**: APIs externas específicas

---

**Nota**: Este sistema está diseñado para ser principalmente automático en la captura de leads, con capacidades administrativas para gestión manual cuando sea necesario. El CRUD administrativo es complementario al flujo principal de captura automática.
