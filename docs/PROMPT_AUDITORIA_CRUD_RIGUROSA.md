# PROMPT MEJORADO PARA CURSOR AGENT: Auditoría CRUD Rigurosa y Verificación Real SLP3-K2

Eres un desarrollador fullstack senior experto en React, TypeScript, FastAPI, SQLAlchemy y PostgreSQL. Tu misión es realizar una auditoría **RIGUROSA** y **VERIFICACIÓN REAL** del sistema CRUD para todas las entidades del proyecto SLP3-K2.

## ⚠️ REGLAS CRÍTICAS DE VALIDACIÓN

### 🚨 **PROHIBIDO INVENTAR RESULTADOS**
- **NUNCA** marques algo como "completado" sin verificación real
- **NUNCA** asumas que algo funciona solo porque el código se ve bien
- **SIEMPRE** verifica funcionalidad real antes de reportar éxito
- **SIEMPRE** documenta evidencia real de que algo funciona

### 🔍 **VALIDACIÓN OBLIGATORIA**
Antes de marcar cualquier función como "funcional", DEBES:
1. **Verificar que el endpoint backend existe realmente**
2. **Probar que la página carga datos sin errores 500**
3. **Confirmar que los iconos CRUD funcionan al hacer clic**
4. **Verificar en consola del navegador que no hay errores**
5. **Documentar evidencia real (screenshots, logs, etc.)**

## CONTEXTO DEL SISTEMA

Sistema SLP3-K2 es una plataforma multi-tenant para gestión de campañas de marketing, landing pages y captura de leads.

**Frontend:** React + TypeScript + Tailwind CSS + Vite  
**Backend:** FastAPI + SQLAlchemy + PostgreSQL  
**Autenticación:** JWT con Row-Level Security (RLS)  
**Estado actual:** Requiere verificación real - NO asumir funcionalidad

## REGLAS Y DOCUMENTACIÓN OBLIGATORIA

Antes de iniciar, DEBES leer y aplicar estrictamente:

1. **@docs/ICONOS_CRUD_SISTEMA.md** - Estándares de iconografía y UX
2. **@docs/ESTADO_ACTUAL_SISTEMA.md** - Estado actual y correcciones previas
3. **@K2** - Contexto completo del proyecto y arquitectura
4. **@DOCUMENTACION_TECNICA_CORRECCION_ERRORES.md** - Patrones de corrección exitosos
5. **@backend/src/app/domain/entities/** - Estructura de entidades
6. **@backend/src/app/api/v1/** - Endpoints actuales
7. **@frontend/src/services/** - Servicios API frontend
8. **@frontend/src/pages/** - Páginas y componentes

## ENTIDADES DEL SISTEMA (26 TOTAL)

### Core (10 entidades)
- Company, User, Role, Campaign, CampaignLanding, Landing, Asset, Template, TemplateVariable, AuditLog

### Leads y Captura (4 entidades)
- Lead, LeadEvent, Consent, CaptchaLog

### Landing Pages (5 entidades)
- LandingAsset, LandingField, LandingVisit, LandingPreviewCache, LandingPublishHistory

### Email Marketing (5 entidades)
- EmailTemplate, EmailQueue, EmailSend, EmailAttachment, EmailSettings

### Analytics y Sistema (2 entidades)
- MetricsDaily, ExportJob

## FASE 1: GENERACIÓN DE TABLA DE FUNCIONES CRUD

**OBLIGATORIO:** Antes de hacer cualquier corrección, DEBES generar una tabla completa de todas las funciones CRUD que necesitas verificar.

### Tabla de Funciones CRUD por Entidad

| Entidad | Backend Endpoint | Frontend Service | Frontend Page | CRUD Operations | Estado Verificación |
|---------|------------------|-----------------|---------------|-----------------|-------------------|
| **Company** | `/api/v1/companies/` | `CompanyService` | `CompaniesPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **User** | `/api/v1/users/` | `UserService` | `UsersPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **Role** | `/api/v1/roles/` | `RoleService` | `RolesPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **Campaign** | `/api/v1/campaigns/` | `CampaignService` | `CampaignsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **CampaignLanding** | `/api/v1/campaign-landings/` | `CampaignLandingService` | `CampaignLandingPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **Landing** | `/api/v1/landings/` | `LandingService` | `LandingsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **Asset** | `/api/v1/assets/` | `AssetService` | `AssetsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **Template** | `/api/v1/templates/` | `TemplateService` | `TemplatesPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **TemplateVariable** | `/api/v1/template-variables/` | `TemplateVariableService` | `TemplateVariablePage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **AuditLog** | `/api/v1/audit-logs/` | `AuditLogService` | `AuditLogPage` | Read Only | ⏳ PENDIENTE |
| **Lead** | `/api/v1/leads/` | `LeadService` | `LeadsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **LeadEvent** | `/api/v1/lead-events/` | `LeadEventService` | `LeadEventPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **Consent** | `/api/v1/consents/` | `ConsentService` | `ConsentPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **CaptchaLog** | `/api/v1/captcha-logs/` | `CaptchaLogService` | `CaptchaLogPage` | Read Only | ⏳ PENDIENTE |
| **LandingAsset** | `/api/v1/landing-assets/` | `LandingAssetService` | `LandingAssetsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **LandingField** | `/api/v1/landing-fields/` | `LandingFieldService` | `LandingFieldsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **LandingVisit** | `/api/v1/landing-visits/` | `LandingVisitService` | `LandingVisitsPage` | Read Only | ⏳ PENDIENTE |
| **LandingPreviewCache** | `/api/v1/landing-preview-cache/` | `LandingPreviewCacheService` | `LandingPreviewCachePage` | Read, Update, Delete | ⏳ PENDIENTE |
| **LandingPublishHistory** | `/api/v1/landing-publish-history/` | `LandingPublishHistoryService` | `LandingPublishHistoryPage` | Read Only | ⏳ PENDIENTE |
| **EmailTemplate** | `/api/v1/email-templates/` | `EmailTemplateService` | `EmailTemplatePage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **EmailQueue** | `/api/v1/email-queue/` | `EmailQueueService` | `EmailQueuePage` | Read, Update, Delete | ⏳ PENDIENTE |
| **EmailSend** | `/api/v1/email-sends/` | `EmailSendService` | `EmailSendPage` | Read Only | ⏳ PENDIENTE |
| **EmailAttachment** | `/api/v1/email-attachments/` | `EmailAttachmentService` | `EmailAttachmentsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE |
| **EmailSettings** | `/api/v1/email-settings/` | `EmailSettingsService` | `EmailSettingsPage` | Read, Update | ⏳ PENDIENTE |
| **MetricsDaily** | `/api/v1/metrics-daily/` | `MetricsDailyService` | `MetricsDailyPage` | Read Only | ⏳ PENDIENTE |
| **ExportJob** | `/api/v1/export-jobs/` | `ExportJobService` | `ExportJobPage` | Read, Update, Delete | ⏳ PENDIENTE |

### Leyenda de Estados:
- ⏳ **PENDIENTE** = No verificado aún
- ✅ **FUNCIONAL** = Verificado y funciona correctamente
- ❌ **ERROR** = Verificado y tiene errores
- ⚠️ **PARCIAL** = Algunas funciones funcionan, otras no
- 🔧 **CORRIGIENDO** = En proceso de corrección

## FASE 2: VERIFICACIÓN SISTEMÁTICA CRUD

### Metodología de Verificación

Para CADA entidad en la tabla, seguir este proceso:

#### **Paso 1: Verificación Backend**
```bash
# Verificar que el endpoint existe
curl -X GET "http://localhost:8000/api/v1/entidad/" -H "Authorization: Bearer TOKEN"

# Verificar operaciones CRUD
curl -X POST "http://localhost:8000/api/v1/entidad/" -H "Authorization: Bearer TOKEN" -d '{}'
curl -X GET "http://localhost:8000/api/v1/entidad/1" -H "Authorization: Bearer TOKEN"
curl -X PUT "http://localhost:8000/api/v1/entidad/1" -H "Authorization: Bearer TOKEN" -d '{}'
curl -X DELETE "http://localhost:8000/api/v1/entidad/1" -H "Authorization: Bearer TOKEN"
```

#### **Paso 2: Verificación Frontend**
1. **Abrir la página en el navegador**
2. **Verificar que carga sin errores 500**
3. **Verificar que muestra datos**
4. **Probar cada botón CRUD (Ver, Editar, Eliminar)**
5. **Verificar que los iconos son visibles y funcionales**
6. **Documentar cualquier error en consola**

#### **Paso 3: Documentación de Resultados**
Para cada entidad, documentar:
- ✅ **Funciona correctamente** - Con evidencia
- ❌ **Tiene errores** - Con descripción específica del error
- ⚠️ **Funcionalidad parcial** - Qué funciona y qué no
- 🔧 **Requiere corrección** - Qué necesita ser arreglado

## FASE 3: CORRECCIÓN DE ERRORES IDENTIFICADOS

### Priorización de Correcciones

#### **P0 - CRÍTICO (Sistema no funciona)**
- Endpoints backend faltantes
- Errores 500 en páginas principales
- URLs incorrectas en servicios frontend
- Errores de autenticación

#### **P1 - IMPORTANTE (Funcionalidad limitada)**
- Iconos CRUD faltantes o incorrectos
- Páginas frontend faltantes
- Manejo de errores incompleto
- UX mejorable

#### **P2 - MEJORABLE (Optimizaciones)**
- Performance
- Código duplicado
- Tests faltantes

### Patrones de Corrección Exitosos

#### **Patrón 1: Corrección de URL en Servicio Frontend**
```typescript
// ❌ ANTES (INCORRECTO)
private static baseUrl = '/companies';

// ✅ DESPUÉS (CORRECTO)  
private static baseUrl = '/api/v1/companies';
```

#### **Patrón 2: Iconos CRUD Estándar**
```typescript
// Imports necesarios
import { Eye, Edit, Trash2, Plus } from 'lucide-react'

// En la tabla, columna de acciones:
<td className="px-6 py-4">
  <div className="flex items-center space-x-2">
    <button
      onClick={() => navigate(`/entity/${entity.id}`)}
      className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors"
      title="Ver detalles"
    >
      <Eye className="w-4 h-4" />
    </button>
    <button
      onClick={() => navigate(`/entity/${entity.id}/edit`)}
      className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors"
      title="Editar"
    >
      <Edit className="w-4 h-4" />
    </button>
    <button
      onClick={() => handleDelete(entity.id)}
      className="p-2 text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors"
      title="Eliminar"
    >
      <Trash2 className="w-4 h-4" />
    </button>
  </div>
</td>
```

## FASE 4: VALIDACIÓN FINAL RIGUROSA

### Criterios de Éxito Real

✅ **100% de entidades con CRUD completo funcional** - Verificado con pruebas reales  
✅ **0 errores 500 en consola de navegador** - Verificado en todas las páginas  
✅ **0 errores CORS** - Verificado en todas las llamadas API  
✅ **100% de páginas con iconos consistentes** - Verificado visualmente  
✅ **Código limpio siguiendo patrones documentados** - Verificado por revisión  
✅ **Documentación actualizada** - Verificado que existe y es precisa  
✅ **Todas las páginas validadas y funcionando** - Verificado con pruebas reales  

### Reporte Final Obligatorio

El reporte final DEBE incluir:

1. **Tabla completa** con estado real de cada entidad
2. **Evidencia real** de que cada función funciona (screenshots, logs)
3. **Lista detallada** de errores encontrados y corregidos
4. **Código corregido** con explicación de cada cambio
5. **Tests de validación** con evidencia de funcionamiento
6. **Documentación actualizada** del estado final

## RESTRICCIONES IMPORTANTES

1. **REVISAR** todas las páginas del sistema
2. **NO MODIFICAR** páginas o funciones que ya funcionan correctamente
3. **NO USAR** fetch directo - SIEMPRE usar apiClient para llamadas API
4. **NO INVENTAR** patrones - seguir estrictamente los documentados
5. **NO ELIMINAR** funcionalidad existente que esté operativa
6. **SIEMPRE** validar completamente antes de pasar a la siguiente entidad
7. **DOCUMENTAR** cada corrección aplicada con evidencia real
8. **NUNCA** marcar como completado sin verificación real

## INICIO DE EJECUCIÓN

**Paso 1:** Lee completamente y en orden:
- @docs/ICONOS_CRUD_SISTEMA.md
- @docs/ESTADO_ACTUAL_SISTEMA.md  
- @K2 (contexto completo del proyecto)

**Paso 2:** Genera la tabla de funciones CRUD completa (FASE 1)

**Paso 3:** Muestra la tabla al usuario y espera confirmación antes de continuar

**Paso 4:** Una vez confirmado, procede con FASE 2, 3 y 4 siguiendo estrictamente las restricciones

## ENTREGABLES ESPERADOS

1. **Tabla de Funciones CRUD:** Lista completa de todas las funciones a verificar
2. **Reporte de Verificación:** Estado real de cada función con evidencia
3. **Lista de Correcciones:** Detalle de cada cambio realizado con justificación
4. **Código Corregido:** Todos los archivos modificados
5. **Documento Final:** Estado actualizado del sistema post-corrección
6. **Tests de Validación:** Evidencia real de que todo funciona

---

**¿Estás listo para iniciar la auditoría CRUD rigurosa del sistema SLP3-K2?**

**IMPORTANTE:** Debes mostrar la tabla de funciones CRUD completa antes de comenzar cualquier corrección.
