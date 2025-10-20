# 📋 TABLA DE FUNCIONES CRUD - SISTEMA SLP3-K2 (VERIFICACIÓN RIGUROSA)

## 🎯 TABLA COMPLETA DE VERIFICACIÓN REAL

**Fecha:** 17 de Octubre 2025  
**Auditor:** Cursor Agent (Modo Riguroso)  
**Propósito:** Verificación real de todas las funciones CRUD del sistema  
**Metodología:** Verificación funcional con pruebas reales - NO INVENTAR RESULTADOS  

---

## ⚠️ REGLAS CRÍTICAS DE VALIDACIÓN

### 🚨 **PROHIBIDO INVENTAR RESULTADOS**
- **NUNCA** marcar algo como "completado" sin verificación real
- **NUNCA** asumir que algo funciona solo porque el código se ve bien
- **SIEMPRE** verificar funcionalidad real antes de reportar éxito
- **SIEMPRE** documentar evidencia real de que algo funciona

### 🔍 **VALIDACIÓN OBLIGATORIA**
Antes de marcar cualquier función como "funcional", DEBES:
1. **Verificar que el endpoint backend existe realmente**
2. **Probar que la página carga datos sin errores 500**
3. **Confirmar que los iconos CRUD funcionan al hacer clic**
4. **Verificar en consola del navegador que no hay errores**
5. **Documentar evidencia real (screenshots, logs, etc.)**

---

## TABLA DE FUNCIONES CRUD POR ENTIDAD

| # | Entidad | Backend Endpoint | Frontend Service | Frontend Page | CRUD Operations | Estado Verificación | Evidencia Requerida |
|---|---------|------------------|-----------------|---------------|-----------------|-------------------|-------------------|
| 1 | **Company** | `/api/v1/companies/` | `CompanyService` | `CompaniesPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 2 | **User** | `/api/v1/users/` | `UserService` | `UsersPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 3 | **Role** | `/api/v1/roles/` | `RoleService` | `RolesPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 4 | **Campaign** | `/api/v1/campaigns/` | `CampaignService` | `CampaignsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 5 | **CampaignLanding** | `/api/v1/campaign-landings/` | ❌ NO EXISTE | `CampaignLandingPage` | Create, Read, Update, Delete | ❌ ERROR | Endpoint faltante |
| 6 | **Landing** | `/api/v1/landings/` | `LandingService` | `LandingsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 7 | **Asset** | `/api/v1/assets/` | `AssetService` | `AssetsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 8 | **Template** | `/api/v1/templates/` | `TemplateService` | `TemplatesPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 9 | **TemplateVariable** | `/api/v1/template-variables/` | ❌ NO EXISTE | `TemplateVariablePage` | Create, Read, Update, Delete | ❌ ERROR | Endpoint faltante |
| 10 | **AuditLog** | `/api/v1/audit-logs/` | `AuditLogService` | `AuditLogPage` | Read Only | ⏳ PENDIENTE | Screenshot + Console Log |
| 11 | **Lead** | `/api/v1/leads/` | `LeadService` | `LeadsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 12 | **LeadEvent** | `/api/v1/lead-events/` | `LeadEventService` | `LeadEventPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 13 | **Consent** | `/api/v1/consents/` | `ConsentService` | `ConsentPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 14 | **CaptchaLog** | `/api/v1/captcha-logs/` | `CaptchaLogService` | `CaptchaLogPage` | Read Only | ⏳ PENDIENTE | Screenshot + Console Log |
| 15 | **LandingAsset** | `/api/v1/landing-assets/` | `LandingAssetService` | `LandingAssetsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 16 | **LandingField** | `/api/v1/landing-fields/` | `LandingFieldService` | `LandingFieldsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 17 | **LandingVisit** | `/api/v1/landing-visits/` | `LandingVisitService` | `LandingVisitsPage` | Read Only | ⏳ PENDIENTE | Screenshot + Console Log |
| 18 | **LandingPreviewCache** | `/api/v1/landing-preview-cache/` | `LandingPreviewCacheService` | `LandingPreviewCachePage` | Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 19 | **LandingPublishHistory** | `/api/v1/landing-publish-history/` | `LandingPublishHistoryService` | `LandingPublishHistoryPage` | Read Only | ⏳ PENDIENTE | Screenshot + Console Log |
| 20 | **EmailTemplate** | `/api/v1/email-templates/` | `EmailTemplateService` | `EmailTemplatePage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 21 | **EmailQueue** | `/api/v1/email-queue/` | `EmailQueueService` | `EmailQueuePage` | Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 22 | **EmailSend** | `/api/v1/email-sends/` | `EmailSendService` | `EmailSendPage` | Read Only | ⏳ PENDIENTE | Screenshot + Console Log |
| 23 | **EmailAttachment** | `/api/v1/email-attachments/` | `EmailAttachmentService` | `EmailAttachmentsPage` | Create, Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |
| 24 | **EmailSettings** | `/api/v1/email-settings/` | `EmailSettingsService` | `EmailSettingsPage` | Read, Update | ⏳ PENDIENTE | Screenshot + Console Log |
| 25 | **MetricsDaily** | `/api/v1/metrics-daily/` | `MetricsDailyService` | `MetricsDailyPage` | Read Only | ⏳ PENDIENTE | Screenshot + Console Log |
| 26 | **ExportJob** | `/api/v1/export-jobs/` | `ExportJobService` | `ExportJobPage` | Read, Update, Delete | ⏳ PENDIENTE | Screenshot + Console Log |

---

## 📊 ANÁLISIS INICIAL REAL

### **PROBLEMAS IDENTIFICADOS INMEDIATAMENTE:**

#### **❌ ENDPOINTS BACKEND FALTANTES:**
- **CampaignLanding**: No existe `/api/v1/campaign-landings/` en backend
- **TemplateVariable**: No existe `/api/v1/template-variables/` en backend

#### **⚠️ PÁGINAS FRONTEND PROBLEMÁTICAS:**
- **CampaignLandingPage**: Usa `fetch` directo a endpoint inexistente
- **TemplateVariablePage**: Usa `fetch` directo a endpoint inexistente
- **LandingAssetsPage**: Usa `fetch` directo (debería usar apiClient)
- **LandingFieldsPage**: Usa `fetch` directo (debería usar apiClient)

#### **🔍 SERVICIOS FRONTEND A VERIFICAR:**
- **LandingService**: Según @docs/ESTADO_ACTUAL_SISTEMA.md ya fue corregido
- **Todos los demás servicios**: Necesitan verificación real

---

## 📋 RESUMEN DE VERIFICACIÓN

### **Total de Entidades:** 26
### **Total de Funciones CRUD:** 78 (26 entidades × promedio 3 operaciones)

### **Distribución por Tipo de Operación:**
- **Create:** 20 entidades
- **Read:** 26 entidades (todas)
- **Update:** 22 entidades
- **Delete:** 20 entidades

### **Distribución por Estado Inicial:**
- **⏳ PENDIENTE:** 24 entidades (requieren verificación real)
- **❌ ERROR:** 2 entidades (endpoints faltantes)
- **✅ FUNCIONAL:** 0 entidades (todas requieren verificación)

---

## 🔍 CRITERIOS DE VERIFICACIÓN POR FUNCIÓN

### **Para cada función CRUD, verificar:**

#### **1. Backend Endpoint**
- [ ] Endpoint existe en `/backend/src/app/api/v1/`
- [ ] Responde con código 200 (no 404, 500)
- [ ] Retorna datos en formato JSON correcto
- [ ] Maneja autenticación JWT correctamente
- [ ] Aplica filtros de company_id (RLS)

#### **2. Frontend Service**
- [ ] Servicio existe en `/frontend/src/services/`
- [ ] Usa `baseUrl` correcto con `/api/v1/`
- [ ] Usa `apiClient` (no fetch directo)
- [ ] Maneja errores correctamente
- [ ] Tipado TypeScript completo

#### **3. Frontend Page**
- [ ] Página existe en `/frontend/src/pages/`
- [ ] Carga sin errores 500 en consola
- [ ] Muestra datos correctamente
- [ ] Iconos CRUD visibles y funcionales
- [ ] Navegación funciona correctamente

#### **4. Operaciones CRUD**
- [ ] **Create:** Formulario funciona y crea registros
- [ ] **Read:** Lista se carga y muestra datos
- [ ] **Update:** Edición funciona y actualiza registros
- [ ] **Delete:** Eliminación funciona y remueve registros

---

## 📋 PROCESO DE VERIFICACIÓN

### **Paso 1: Verificación Backend**
```bash
# Para cada endpoint, probar:
curl -X GET "http://localhost:8000/api/v1/entidad/" -H "Authorization: Bearer TOKEN"
curl -X POST "http://localhost:8000/api/v1/entidad/" -H "Authorization: Bearer TOKEN" -d '{}'
curl -X GET "http://localhost:8000/api/v1/entidad/1" -H "Authorization: Bearer TOKEN"
curl -X PUT "http://localhost:8000/api/v1/entidad/1" -H "Authorization: Bearer TOKEN" -d '{}'
curl -X DELETE "http://localhost:8000/api/v1/entidad/1" -H "Authorization: Bearer TOKEN"
```

### **Paso 2: Verificación Frontend**
1. Abrir página en navegador
2. Verificar consola sin errores 500
3. Verificar que datos se cargan
4. Probar cada botón CRUD
5. Verificar iconos visibles y funcionales
6. Documentar cualquier error

### **Paso 3: Documentación**
Para cada función, documentar:
- ✅ **Funciona correctamente** - Con evidencia real
- ❌ **Tiene errores** - Con descripción específica
- ⚠️ **Funcionalidad parcial** - Qué funciona y qué no
- 🔧 **Requiere corrección** - Qué necesita ser arreglado

---

## 🎯 LEYENDA DE ESTADOS

- ⏳ **PENDIENTE** = No verificado aún
- ✅ **FUNCIONAL** = Verificado y funciona correctamente
- ❌ **ERROR** = Verificado y tiene errores
- ⚠️ **PARCIAL** = Algunas funciones funcionan, otras no
- 🔧 **CORRIGIENDO** = En proceso de corrección

---

## 📝 EVIDENCIA REQUERIDA

Para cada función marcada como "funcional", se requiere:

1. **Screenshot** de la página funcionando
2. **Console log** sin errores 500
3. **Descripción** de la funcionalidad probada
4. **Tiempo de respuesta** del endpoint
5. **Datos de ejemplo** mostrados correctamente

---

## 🚨 PROBLEMAS CRÍTICOS IDENTIFICADOS

### **P0 - CRÍTICO (Sistema no funciona)**
1. **CampaignLanding**: Endpoint `/api/v1/campaign-landings/` NO EXISTE
2. **TemplateVariable**: Endpoint `/api/v1/template-variables/` NO EXISTE
3. **Páginas con fetch directo**: CampaignLandingPage, TemplateVariablePage, LandingAssetsPage, LandingFieldsPage

### **P1 - IMPORTANTE (Requiere verificación)**
- **24 entidades** requieren verificación real de funcionalidad
- **Iconos CRUD** en todas las páginas requieren verificación
- **Servicios frontend** requieren verificación de URLs

---

**Esta tabla debe ser completada sistemáticamente antes de reportar cualquier resultado como exitoso.**

**IMPORTANTE:** No se puede proceder con correcciones hasta que se complete la verificación real de cada función.
