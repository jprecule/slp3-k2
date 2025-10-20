
# MD_SLP — Modelo de Datos del Sistema de Landing Pages (SLP)
**Fecha:** 11/09/2025  
**Autor:** Rio Ancho SpA  
**Versión:** 1.0  
**Estado:** Aprobado como base inicial (documentación viva)  
**Ámbito:** Sistema SLP (multiempresa) desarrollado como **sistema independiente** (polyrepo, docker‑compose, DB y servicios propios).

> Este documento define el **Modelo de Datos** para el SLP conforme a las directrices corporativas (DDD + MVC, SOLID, Clean, DRY) y a los lineamientos de “Sistemas Independientes”. Incluye entidades, relaciones, restricciones, enumeraciones, políticas de retención, RLS y semillas. El SLP soporta: campañas y landings, constructor rígido con piezas gráficas y textos, formularios configurables, captura de leads, envío de documentos por email, captcha invisible, metadatos sociales, segmentación y exportación.

---

## 1. Resumen de requisitos (derivados del PRD y directrices)
- **Multiempresa (multi‑tenant lógico)**: cada usuario pertenece a una empresa; todo recurso se asocia a una empresa. Acceso restringido por RBAC.  
- **Campañas/Landings**: 1 landing por campaña, estructura rígida con piezas gráficas + textos + campos de formulario configurables; vista pública rápida (HTML estático) y segura.  
- **Formularios**: validación de **email** en frontend, **captcha invisible**, mínimo nombre+email; extensible con catálogo de campos.  
- **Entrega de documentos**: al enviar el formulario, se **envía por email** un archivo o link; agradecimiento en la misma página y **redirección** al cerrar.  
- **Metadatos sociales**: OpenGraph/Twitter Card por campaña (logo/imagen para previsualización).  
- **Segmentación y exportación**: filtrado por campaña/fecha/estado con descarga **CSV**.  
- **Rendimiento**: carga < 5 s (objetivo UI), API p95 < 300 ms; **ES‑CL** como idioma.  
- **Seguridad**: TLS en prod, **RBAC**, **RLS** por empresa, políticas de retención y consentimiento.  
- **Semillas**: solo **DEV/QA**; PROD no.  
- **Observabilidad**: auditoría de eventos (envíos, emails, bounces), métricas básicas de conversión.

---

## 2. Vista lógica del dominio
### 2.1 Mapa de entidades principales
- **Empresa (companies)** — dueña de campañas, landings y datos.  
- **Usuario (users)** — miembro de una empresa; autenticación y roles.  
- **Rol (roles)** y **Asignación (user_company_roles)** — RBAC por empresa.  
- **Campaña (campaigns)** — unidad funcional de configuración y medición.  
- **Landing (landings)** — instancia concreta (estructura rígida) con versiones.  
- **Assets (assets)** — imágenes/archivos (banner, ebook, logos OG).  
- **Catálogo de campos (field_catalog)** — campos disponibles.  
- **Campos de campaña (campaign_fields)** — selección y reglas por campaña.  
- **Leads (leads)** — envío del formulario por un visitante.  
- **Valores de lead (lead_field_values)** — valores flexibles por campo (EAV).  
- **Consentimientos (consents)** — aceptación explícita.  
- **Captcha (captcha_log)** — registro de verificación invisible.  
- **Email templates (email_templates)** y **cola (email_queue)** — entrega por correo.  
- **Eventos (lead_events)** — bitácora de estados del lead.  
- **Exportaciones (export_jobs)** — descargas CSV.  
- **Métricas (metrics_daily)** — agregadas para UI/analytics.  
- **Auditoría (audit_log)** — cambios y accesos relevantes.

### 2.2 Diagrama ER (texto)
```
companies 1─* users
companies 1─* campaigns 1─1 landings 1─* landing_versions
companies 1─* assets
companies 1─* field_catalog 1─* campaign_fields
companies 1─* leads 1─* lead_field_values
companies 1─* consents
companies 1─* email_templates 1─* email_queue
companies 1─* lead_events
companies 1─* export_jobs
companies 1─* metrics_daily
companies 1─* audit_log

users *─* roles  (mediante user_company_roles; scope por company_id)
campaigns 1─* email_templates (scope campaña opcional)
leads 1─* consents (por lead o por visitante con hash/email)
leads 1─* lead_events
landings 1─* assets (vía relación muchos-a-muchos landing_assets opcional)
```

---

## 3. Enumeraciones y catálogos
> Preferimos **tablas catálogo** por flexibilidad; en PostgreSQL se pueden usar **ENUM** cuando se requiera máxima integridad. A continuación, catálogos propuestos:

- **role_key**: `sys_admin`, `company_admin`, `campaign_manager`, `data_viewer`, `designer`, `lead_follower`.  
- **campaign_status**: `draft`, `active`, `paused`, `archived`.  
- **landing_version_status**: `draft`, `published`, `deprecated`.  
- **lead_status**: `new`, `emailed`, `bounced`, `invalid`, `delivered`, `opted_out`.  
- **email_status**: `queued`, `sent`, `bounced`, `opened`, `clicked`, `failed`.  
- **field_type**: `text`, `textarea`, `email`, `phone`, `select`, `checkbox`, `date`, `number`, `hidden`.  
- **consent_type**: `privacy_policy`, `marketing_opt_in`, `terms`.  
- **asset_type**: `banner`, `ebook`, `og_logo`, `favicon`, `misc`.  
- **export_status**: `queued`, `running`, `done`, `failed`.

---

## 4. Diccionario de datos (tablas principales)
> Tipos base: `uuid` como PK, `timestamptz` UTC, `jsonb` para metadatos/flexibilidad. Prefijos: `*_at`, `*_by`. Campos `company_id` obligatorios para aplicar **RLS**.

### 4.1 companies
- `id uuid PK`
- `name text not null`
- `slug text unique`
- `status text default 'active'`
- `created_at timestamptz`, `updated_at timestamptz`

### 4.2 users
- `id uuid PK`
- `company_id uuid FK -> companies.id`
- `email citext unique` (por empresa o global según política)
- `name text`
- `password_hash text` (si login propio)
- `is_active boolean default true`
- `created_at`, `updated_at`

### 4.3 roles
- `id uuid PK`
- `key text unique` (catálogo: ver 3)
- `name text`, `description text`

### 4.4 user_company_roles
- `id uuid PK`
- `company_id uuid FK`
- `user_id uuid FK`
- `role_id uuid FK`
- `created_at`
- **UNQ** `(company_id, user_id, role_id)`

### 4.5 campaigns
- `id uuid PK`
- `company_id uuid FK`
- `name text not null`
- `slug text not null`
- `status text not null` (catálogo `campaign_status`)
- `starts_on date`, `ends_on date`
- `metadata jsonb` (llaves: objetivos, etiquetas, segmento por defecto)
- `created_at`, `updated_at`
- **UNQ** `(company_id, slug)`

### 4.6 landings
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK`
- `domain text` (subdominio o dominio personalizado)
- `route_path text default '/'`
- `current_version_id uuid FK -> landing_versions.id`
- `seo jsonb` (title, description, og:image, twitter:card, etc.)
- `created_at`, `updated_at`
- **UNQ** `(domain, route_path)` activo

### 4.7 landing_versions
- `id uuid PK`
- `company_id uuid FK`
- `landing_id uuid FK`
- `status text` (catálogo `landing_version_status`)
- `structure jsonb` (definición rígida: posiciones, tamaños, tipografías)
- `content jsonb` (textos: H1, bajada, CTA; links; disclaimers)
- `assets jsonb` (refs a `assets.id` y posiciones)
- `published_at timestamptz`
- `created_at`, `updated_at`

### 4.8 assets
- `id uuid PK`
- `company_id uuid FK`
- `asset_type text` (catálogo `asset_type`)
- `filename text`, `content_type text`
- `storage_uri text` (S3/minio o ruta)
- `checksum text`
- `width int`, `height int` (si imagen)
- `created_at`, `updated_at`

### 4.9 field_catalog
- `id uuid PK`
- `company_id uuid FK` (permite campos propios por empresa)
- `key text` (ej. `first_name`, `email`)
- `label text`
- `field_type text` (catálogo `field_type`)
- `validations jsonb` (regex, min/max, required, unique, etc.)
- `created_at`, `updated_at`
- **UNQ** `(company_id, key)`

### 4.10 campaign_fields
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK`
- `field_id uuid FK -> field_catalog.id`
- `position int`
- `is_required boolean default false`
- `default_value text`
- `help_text text`
- `created_at`, `updated_at`
- **UNQ** `(campaign_id, field_id)`

### 4.11 leads
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK`
- `landing_id uuid FK`
- `status text` (catálogo `lead_status`)
- `email citext` (valor normalizado)
- `ip inet`, `user_agent text`
- `utm jsonb` (source, medium, campaign, term, content)
- `geo jsonb` (opcional)
- `submitted_at timestamptz` (= created_at)
- `created_at`, `updated_at`
- **IDX** por `(company_id, campaign_id, submitted_at DESC)`

### 4.12 lead_field_values (EAV)
- `id uuid PK`
- `company_id uuid FK`
- `lead_id uuid FK`
- `field_id uuid FK -> field_catalog.id`
- `value text` (normalizado; usar tipos específicos si aplica)
- **UNQ** `(lead_id, field_id)`

### 4.13 consents
- `id uuid PK`
- `company_id uuid FK`
- `lead_id uuid FK` (o nulo si consentimiento previo por hash/email)
- `consent_type text` (catálogo `consent_type`)
- `granted boolean`
- `granted_at timestamptz`
- `source text` (checkbox form, email link, admin upload)
- `evidence jsonb` (ip, ua, captcha_score, checksum)
- `created_at`

### 4.14 captcha_log
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK`
- `lead_id uuid FK` (nullable si verificación previa al submit)
- `provider text` (ej. recaptcha‑invisible)
- `score numeric(3,2)`
- `token_hash text`
- `verified_at timestamptz`
- `ip inet`, `user_agent text`

### 4.15 email_templates
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK` (nullable = plantilla global nivel empresa)
- `name text`
- `subject text`
- `body_html text` (o `text` + `body_json` para editor visual)
- `attachments jsonb` (refs a assets/links)
- `created_at`, `updated_at`
- **UNQ** `(company_id, campaign_id, name)`

### 4.16 email_queue
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK`
- `lead_id uuid FK`
- `template_id uuid FK`
- `status text` (catálogo `email_status`) default `queued`
- `provider_msg_id text`
- `attempts int default 0`
- `last_attempt_at timestamptz`
- `sent_at timestamptz`, `bounced_at timestamptz`, `opened_at timestamptz`, `clicked_at timestamptz`
- **IDX** `(status, created_at)`

### 4.17 lead_events
- `id uuid PK`
- `company_id uuid FK`
- `lead_id uuid FK`
- `event_type text` (ej. `created`, `email_queued`, `email_sent`, `bounce`, `opt_out`, `exported`)
- `data jsonb`
- `created_at`

### 4.18 export_jobs
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK`
- `status text` (catálogo `export_status`) default `queued`
- `filters jsonb` (rango fechas, estado, tags)
- `file_uri text` (cuando `done`)
- `created_by uuid FK -> users.id`
- `created_at`, `finished_at`

### 4.19 metrics_daily
- `id uuid PK`
- `company_id uuid FK`
- `campaign_id uuid FK`
- `date date`
- `views int`, `form_views int`, `submissions int`, `emails_sent int`, `bounces int`
- `conversion_rate numeric(5,2)`
- **UNQ** `(company_id, campaign_id, date)`

### 4.20 audit_log
- `id uuid PK`
- `company_id uuid FK`
- `actor_user_id uuid FK -> users.id` (nullable para procesos)
- `action text` (CRUD, export, settings_change, login, etc.)
- `entity text`, `entity_id uuid`
- `diff jsonb` (old/new)
- `ip inet`, `user_agent text`
- `created_at`

---

## 5. Reglas de integridad, índices y rendimiento
- **Integridad referencial**: cascadas solo para entidades hijas estrictas (p.ej. `campaign_fields` al eliminar campaña). Evitar cascadas sobre `leads`: preferir **soft‑delete** o archivado.  
- **Índices**:  
  - B‑tree sobre `(company_id, campaign_id, submitted_at DESC)` en `leads`.  
  - GIN en `utm`/`metadata`/`content` jsonb si se consultan por claves.  
  - Parciales para `email_queue(status='queued')`.  
- **Particionado**: mensual por `submitted_at` en `leads` si volumen > 10M filas/año.  
- **Normalización** vs **jsonb**: estructura rígida en columnas; contenido UI/landing en `jsonb` versionado.  
- **Idempotencia**: `email_queue` + `lead_events` registran `provider_msg_id` para evitar duplicados.

---

## 6. Seguridad y privacidad (PII)
- **RLS (Row‑Level Security)**: políticas por `company_id` en todas las tablas.  
- **PII**: `email`, `ip`, `user_agent` → clasificar como **sensibles**; restringir acceso por rol; campos auditados.  
- **Cifrado en tránsito** (TLS) y en repositorio de backups.  
- **Retención**: configurar por campaña/empresa (ej. leads 24 meses, captcha 6 meses, queue 12 meses, métricas 36 meses).  
- **Derechos del titular**: soportar anonimización de `leads` (pseudonimización del email y borrado de valores).  
- **Consentimiento**: tabla `consents` vinculada a eventos del lead con evidencia.

---

## 7. Semillas (solo DEV/QA)
- **Catálogos**: roles, estados de campañas, tipos de campo, plantillas base.  
- **Datos sintéticos**: empresas demo, usuarios, campaña demo, landing mínima, assets de muestra, leads ficticios, consentimientos y colas de email.  
- **Ubicación**: `backend/seeds/` con **factories** e ids deterministas; documentar en `README_DEV.md`.  
- **Regla**: **nunca** cargar semillas en PROD. En STG usar scripts **auditables**.

---

## 8. Consultas y vistas útiles
- **Leads por rango y estado (para exportación)**:  
  ```sql
  SELECT l.id, l.email, l.status, l.submitted_at,
         jsonb_object_agg(fc.key, lv.value ORDER BY fc.key) AS fields
  FROM leads l
  JOIN lead_field_values lv ON lv.lead_id = l.id
  JOIN field_catalog fc ON fc.id = lv.field_id
  WHERE l.company_id = :company_id
    AND l.campaign_id = :campaign_id
    AND l.submitted_at BETWEEN :d1 AND :d2
    AND l.status = ANY(:statuses)
  GROUP BY l.id
  ORDER BY l.submitted_at DESC;
  ```
- **Conversión diaria**: usar `metrics_daily` (llenada por jobs ETL).

---

## 9. Triggers y jobs recomendados
- **`leads_before_insert`**: normalizar email (`lower(trim)`), derivar UTM, validar `campaign_fields`.  
- **`lead_events_after_change`**: insertar evento cuando cambie `status`.  
- **`email_queue_dispatcher`** (worker): procesar envíos, actualizar `email_status` y `lead_events`.  
- **`metrics_rollup_daily`**: agregar vistas/conversión del día anterior.  
- **`retention_purger`**: anonimizar/borrar según políticas.

---

## 10. RLS — ejemplo de políticas
```sql
ALTER TABLE leads ENABLE ROW LEVEL SECURITY;
CREATE POLICY leads_company_isolation
ON leads
USING (company_id = current_setting('app.current_company')::uuid);
-- Establecer `app.current_company` al iniciar sesión/consulta.
```

---

## 11. Naming, convenciones y migraciones
- **Nombres**: snake_case para tablas/campos; plurales para tablas.  
- **PK**: `id uuid`; FKs `<tabla>_id`.  
- **Tiempos**: `created_at`, `updated_at`, `submitted_at`, `published_at`.  
- **Migraciones (Alembic)**: una por cambio; prohibido editar aplicadas; sincronizar con versiones de OpenAPI.  
- **Versionado de esquema**: SemVer atado a releases del backend.

---

## 12. Ejemplos de DDL (fragmentos)
> Extractos referenciales; los detalles pueden ajustarse durante la implementación.

```sql
CREATE TABLE companies (
  id uuid PRIMARY KEY,
  name text NOT NULL,
  slug text UNIQUE,
  status text DEFAULT 'active',
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE campaigns (
  id uuid PRIMARY KEY,
  company_id uuid NOT NULL REFERENCES companies(id),
  name text NOT NULL,
  slug text NOT NULL,
  status text NOT NULL,
  starts_on date,
  ends_on date,
  metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE(company_id, slug)
);

CREATE TABLE leads (
  id uuid PRIMARY KEY,
  company_id uuid NOT NULL REFERENCES companies(id),
  campaign_id uuid NOT NULL REFERENCES campaigns(id),
  landing_id uuid NOT NULL,
  status text NOT NULL DEFAULT 'new',
  email citext,
  ip inet,
  user_agent text,
  utm jsonb NOT NULL DEFAULT '{}'::jsonb,
  geo jsonb,
  submitted_at timestamptz NOT NULL DEFAULT now(),
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE lead_field_values (
  id uuid PRIMARY KEY,
  company_id uuid NOT NULL REFERENCES companies(id),
  lead_id uuid NOT NULL REFERENCES leads(id) ON DELETE CASCADE,
  field_id uuid NOT NULL,
  value text,
  UNIQUE(lead_id, field_id)
);
```

---

## 13. Métricas clave y trazabilidad
- **KPIs**: tasa de conversión por campaña, ratio de rebote de email, tiempo a primer envío, tasa de error de formulario, tiempo medio de exportación.  
- **Trazabilidad**: `audit_log` + `lead_events` + `email_queue` + `captcha_log` permiten reconstruir la historia de cada lead exportado.

---

## 14. Checklist de verificación del Modelo de Datos
- [x] Multiempresa con `company_id` en todas las tablas.  
- [x] RBAC y catálogos de roles definidos.  
- [x] Campañas/landings con versiones y assets.  
- [x] Formularios configurables (catálogo + selección por campaña).  
- [x] Captura de leads + EAV de valores.  
- [x] Consentimiento y captcha invisibles registrados.  
- [x] Entrega por email (plantillas + cola + eventos + métricas).  
- [x] Exportación CSV y jobs de background.  
- [x] Observabilidad y auditoría.  
- [x] RLS, retención y anonimización.  
- [x] Semillas DEV/QA y políticas para STG/PROD.  
- [x] DDL de referencia, índices y particionado recomendado.  

---

**Fin del documento — MD_SLP (Modelo de Datos del Sistema de Landing Pages).**
