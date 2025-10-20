
# User_Stories_SLP — Historias de Usuario (INVEST) del Sistema de Landing Pages
**Fecha:** 11/09/2025  
**Autor:** Rio Ancho SpA  
**Versión:** 1.0  
**Estado:** Base aprobada (documentación viva)  
**Ámbito:** Sistema SLP (multiempresa) desarrollado como **sistema independiente** (polyrepo, docker‑compose, DB y servicios propios).  
**Relación:** Derivado de **PRD_SLP** y alineado con **MD_SLP** (modelo de datos) y **Directrices de Pruebas**.

> Este documento recopila las **Historias de Usuario** siguiendo **INVEST** (Independent, Negotiable, Valuable, Estimable, Small, Testable). Las historias están organizadas por **épicas** y **roles**, incluyen **criterios de aceptación** (varios en Gherkin), **prioridad** (MoSCoW), **estimación** y **trazabilidad** al **MD_SLP**. Se aplican las directrices de **sistemas independientes** y los **gates de calidad** definidos.

---

## 0. Convenciones, DoR y DoD
**Convenciones**  
- Formato: “Como `<rol>` quiero `<función>` para `<valor>`”.  
- Identificador: `SLP-US-XXX`.  
- Prioridad: **M**ust, **S**hould, **C**ould, **W**on’t (por ahora).  
- Estimación: puntos de historia (Fibonacci 1–13).  
- Trazabilidad: referencia a tablas/entidades del **MD_SLP**.

**Definition of Ready (DoR)**  
- Criterios de aceptación claros y acordados.  
- Dependencias/terceros identificados.  
- Mockups/wireframes cuando aplique.  
- Datos de prueba definidos (semillas DEV/QA).

**Definition of Done (DoD)**  
- Código mergeado en `main` con **CI verde** (lint, typecheck, unit, integración).  
- **Cobertura ≥ 80%** en módulos afectados.  
- OpenAPI actualizado; migraciones aplicadas en QA.  
- E2E **smoke** pasando en QA; documentación (CHANGELOG y README) actualizada.

---

## 1. Roles
- **Dueño del Producto** (DP)
- **Administrador del Sistema** (AS)
- **Administrador de la Empresa** (AE)
- **Gestor de Campañas** (GC)
- **Diseñador Gráfico** (DG)
- **Visualizador de Datos** (VD)
- **Responsable de Seguimiento de Leads** (RSL)
- **Gerente de Empresa** (GE)
- **Usuario Externo (Visitante)** (UV)

---

## 2. Épicas
1. **Identidad y Acceso (RBAC & Multiempresa)**  
2. **Campañas y Landings (estructura rígida + versiones)**  
3. **Assets y Metadatos Sociales**  
4. **Campos y Formularios**  
5. **Captura de Leads, Consentimiento y Captcha**  
6. **Entrega por Email y Seguimiento**  
7. **Analítica, Métricas y Exportación**  
8. **Administración, Auditoría y Operación**

> Trazabilidad al **MD_SLP**: `companies, users, roles, user_company_roles, campaigns, landings, landing_versions, assets, field_catalog, campaign_fields, leads, lead_field_values, consents, captcha_log, email_templates, email_queue, lead_events, export_jobs, metrics_daily, audit_log`.

---

## 3. Historias por épica (INVEST)

### Épica 1 — Identidad y Acceso (RBAC & Multiempresa)

**SLP-US-001 — Alta de usuario interno** *(AE)*  
- **Como** AE **quiero** invitar usuarios con roles específicos **para** que operen el SLP según sus responsabilidades.  
- **Prioridad:** M · **Estimación:** 5 · **Dep.:** email provider  
- **Criterios (Gherkin):**  
  ```gherkin
  Given soy AE y tengo permisos de invitación
  When invito a una persona con su email y roles
  Then recibe un correo con enlace de alta
  And al aceptarlo queda activo y asociado a mi empresa
  And el evento se registra en audit_log
  ```
- **Trazabilidad:** `users, user_company_roles, roles, audit_log`.

**SLP-US-002 — Inicio de sesión seguro** *(Usuario interno)*  
- **Prioridad:** M · **Estimación:** 3 · **NFR:** JWT, expiración, refresh, TLS  
- **Criterios:** bloqueo por intentos fallidos, logs de acceso.  
- **Trazabilidad:** `users`, configuración gateway (CORS/CSP).

**SLP-US-003 — Gestión de roles por empresa** *(AE)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** asignar/quitar roles; auditoría.  
- **Trazabilidad:** `user_company_roles, roles, audit_log`.

**SLP-US-004 — Políticas CORS/CSP por tenant** *(AS)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** whitelists por dominio.  
- **Trazabilidad:** gateway/UI; `audit_log`.

**SLP-US-005 — Cierre de sesión y revocación** *(Usuario interno)*  
- **Prioridad:** S · **Estimación:** 2 · **Criterios:** invalidar refresh tokens.  
- **Trazabilidad:** autenticación.

---

### Épica 2 — Campañas y Landings

**SLP-US-010 — Crear campaña** *(GC)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** slug único por empresa; estados `{draft, active, paused, archived}`.  
- **Trazabilidad:** `campaigns`.

**SLP-US-011 — Configurar landing (dominio, ruta, SEO)** *(GC)*  
- **Prioridad:** M · **Estimación:** 5 · **Criterios:** previsualización; publicar versión actualiza `current_version_id`.  
- **Trazabilidad:** `landings, landing_versions`.

**SLP-US-012 — Versionado de landing** *(GC)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** `{draft, published, deprecated}`; `published_at`.  
- **Trazabilidad:** `landing_versions`.

**SLP-US-013 — Rol diseñador: revisión visual previa** *(DG)*  
- **Prioridad:** S · **Estimación:** 3 · **Criterios:** checklist WCAG y dimensiones de assets.  
- **Trazabilidad:** `landing_versions, assets`.

**SLP-US-014 — Redirección de agradecimiento** *(GC)*  
- **Prioridad:** M · **Estimación:** 2 · **Criterios:** modal accesible; URL configurable.  
- **Trazabilidad:** `landing_versions.content`.

---

### Épica 3 — Assets y Metadatos Sociales

**SLP-US-020 — Cargar assets validados** *(DG)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** tipos válidos, dimensiones y tamaño; checksum.  
- **Trazabilidad:** `assets`.

**SLP-US-021 — Asignar assets a versión** *(GC)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** posiciones definidas en `structure`; previsualización.  
- **Trazabilidad:** `landing_versions, assets`.

**SLP-US-022 — Metadatos sociales** *(GC)*  
- **Prioridad:** S · **Estimación:** 3 · **Criterios:** og:image y twitter:card; validación de dimensiones.  
- **Trazabilidad:** `landings.seo, assets`.

---

### Épica 4 — Campos y Formularios

**SLP-US-030 — Catálogo de campos** *(AE)*  
- **Prioridad:** M · **Estimación:** 5 · **Criterios:** `field_type` y `validations` en jsonb.  
- **Trazabilidad:** `field_catalog`.

**SLP-US-031 — Selección/orden de campos por campaña** *(GC)*  
- **Prioridad:** M · **Estimación:** 5 · **Criterios:** `position`, `is_required`, ayudas.  
- **Trazabilidad:** `campaign_fields`.

**SLP-US-032 — Validación de email (frontend) y captcha invisible** *(GC)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** email RFC; `captcha_log.score ≥ umbral`.  
- **Trazabilidad:** `captcha_log`.

**SLP-US-033 — Campos ocultos UTM** *(GC)*  
- **Prioridad:** S · **Estimación:** 3 · **Criterios:** persistir en `leads.utm`.  
- **Trazabilidad:** `leads`.

---

### Épica 5 — Captura de Leads, Consentimiento y Captcha

**SLP-US-040 — Envío de formulario** *(UV)*  
- **Prioridad:** M · **Estimación:** 3  
- **Criterios (Gherkin):**
  ```gherkin
  Given una landing publicada con formulario activo
  And captcha invisible válido
  When envío nombre y email válidos
  Then se crea un lead con status "new"
  And se registran valores en lead_field_values
  And veo un mensaje de agradecimiento in-page
  ```
- **Trazabilidad:** `leads, lead_field_values, captcha_log`.

**SLP-US-041 — Consentimiento explícito** *(UV)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** `consents` con evidencia (ip, ua, timestamp).  
- **Trazabilidad:** `consents`.

**SLP-US-042 — Anti‑abuso (rate‑limit y score)** *(AE)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** límites por IP/campaña; auditoría.  
- **Trazabilidad:** gateway/API; `audit_log`.

**SLP-US-043 — Estados del lead y eventos** *(RSL)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** cambio de estado auditable; `lead_events`.  
- **Trazabilidad:** `leads, lead_events`.

---

### Épica 6 — Entrega por Email y Seguimiento

**SLP-US-050 — Encolar envío de material** *(GC)*  
- **Prioridad:** M · **Estimación:** 5 · **Criterios:** crear `email_queue` en `queued`; actualizar a `sent/bounced`; evento.  
- **Trazabilidad:** `email_queue, email_templates, lead_events`.

**SLP-US-051 — Plantillas por campaña** *(GC)*  
- **Prioridad:** S · **Estimación:** 3 · **Criterios:** únicas por `(company_id, campaign_id, name)`.  
- **Trazabilidad:** `email_templates`.

**SLP-US-052 — Trazar apertura y clic** *(GC)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** `opened_at`, `clicked_at`; métrica diaria.  
- **Trazabilidad:** `email_queue, metrics_daily`.

**SLP-US-053 — Reintentos con backoff** *(AS)*  
- **Prioridad:** C · **Estimación:** 3 · **Criterios:** `attempts`, `last_attempt_at`; límites.  
- **Trazabilidad:** `email_queue`.

---

### Épica 7 — Analítica, Métricas y Exportación

**SLP-US-060 — Panel de métricas** *(GE)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** vistas, envíos, conversiones, rebotes; rango fechas.  
- **Trazabilidad:** `metrics_daily`.

**SLP-US-061 — Exportación CSV segmentada** *(VD)*  
- **Prioridad:** M · **Estimación:** 5 · **Criterios (Gherkin):**
  ```gherkin
  Given una campaña con leads
  When solicito exportar entre fechas y estados
  Then se crea export_job en "queued"
  And al completarse descargo un CSV con los campos solicitados
  ```
- **Trazabilidad:** `export_jobs`, consulta de agregación (MD).

**SLP-US-062 — Segmentación por valores de campos** *(VD)*  
- **Prioridad:** S · **Estimación:** 8 · **Criterios:** filtros por `lead_field_values`; columnas seleccionadas.  
- **Trazabilidad:** `lead_field_values, field_catalog`.

**SLP-US-063 — Informe semanal por email** *(GE)*  
- **Prioridad:** C · **Estimación:** 5 · **Criterios:** métricas por campaña; adjunto/URL.  
- **Trazabilidad:** `metrics_daily, email_queue`.

---

### Épica 8 — Administración, Auditoría y Operación

**SLP-US-070 — Auditoría de acciones** *(AE)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** registrar actor, entidad, diff.  
- **Trazabilidad:** `audit_log`.

**SLP-US-071 — Retención y anonimización** *(AE)*  
- **Prioridad:** S · **Estimación:** 5 · **Criterios:** job de purga y reporte; reversible no aplica.  
- **Trazabilidad:** políticas de retención; impacto en `leads`, `lead_field_values`, `consents`.

**SLP-US-072 — Accesibilidad WCAG en público** *(DP)*  
- **Prioridad:** M · **Estimación:** 5 · **Criterios:** foco visible, aria‑live, contraste AA, teclado.  
- **Trazabilidad:** UI/QA.

**SLP-US-073 — Performance objetivo** *(DP)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** LCP < 2.5 s; p95 API < 300 ms.  
- **Trazabilidad:** métricas UI/API.

**SLP-US-074 — Notificación de incidentes** *(AS)*  
- **Prioridad:** S · **Estimación:** 3 · **Criterios:** alertas por SLO; runbooks.  
- **Trazabilidad:** observabilidad; `audit_log` (acciones).

---

## 4. Historias del Visitante (experiencia pública)

**SLP-US-080 — Carga rápida de landing** *(UV)*  
- **Prioridad:** M · **Estimación:** 3 · **Criterios:** Lighthouse ≥ 90 en Performance.  
- **Trazabilidad:** build/front.

**SLP-US-081 — Feedback de validaciones** *(UV)*  
- **Prioridad:** S · **Estimación:** 2 · **Criterios:** mensajes claros ES‑CL; aria‑live.  
- **Trazabilidad:** UI.

**SLP-US-082 — Cierre del agradecimiento y redirección** *(UV)*  
- **Prioridad:** M · **Estimación:** 2 · **Criterios:** botón visible; foco y redirección.  
- **Trazabilidad:** `landing_versions.content`.

---

## 5. Backlog Index
- Identidad y Acceso: **SLP-US-001 ~ 005**  
- Campañas/Landings: **SLP-US-010 ~ 014**  
- Assets/Social: **SLP-US-020 ~ 022**  
- Campos/Form: **SLP-US-030 ~ 033**  
- Leads/Consent/Captcha: **SLP-US-040 ~ 043**  
- Email/Seguimiento: **SLP-US-050 ~ 053**  
- Analítica/Exportación: **SLP-US-060 ~ 063**  
- Administración/Operación: **SLP-US-070 ~ 074**  
- Visitante: **SLP-US-080 ~ 082**

---

## 6. Criterios generales de prueba (por historia)
- **Unitarias**: validaciones, parseos, reglas.  
- **Integración**: repositorios, endpoints, colas/email.  
- **Contratos**: OpenAPI verificada por consumidor/proveedor.  
- **E2E**: flujos críticos (submit → email → métrica → export).  
- **Performance**: p95 API < 300 ms; LCP < 2.5 s.  
- **Seguridad**: SCA sin críticos; DAST básico en STG.

---

## 7. Roadmap de releases (sugerido)
- **Release 1 (PMV)**: SLP-US-001, 002, 010, 011, 020, 030, 031, 032, 040, 050, 061, 080, 082.  
- **Release 2**: 012, 013, 021, 022, 041, 052, 060, 070, 073.  
- **Release 3**: 033, 042, 043, 053, 062, 063, 071, 072, 074, 081.

---

## 8. Checklist de verificación del documento
- [x] Historias INVEST por todas las épicas/roles.  
- [x] Criterios de aceptación claros (incluye Gherkin).  
- [x] Priorización MoSCoW y estimaciones.  
- [x] Trazabilidad a **MD_SLP**.  
- [x] Cobertura de NFR: accesibilidad, performance, seguridad.  
- [x] Roadmap PMV → siguientes releases.  
- [x] Alineado a “sistemas independientes” y Directrices de Pruebas.

---

**Fin del documento — User_Stories_SLP.**
