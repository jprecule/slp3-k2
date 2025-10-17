
# Arquitectura de Software — Línea PostgreSQL · Python · Docker · React · Mosquitto · Cursor IDE
**Fecha:** 11/09/2025  
**Autor:** Rio Ancho SpA  
**Propósito:** Definir la arquitectura de referencia, las aplicaciones y estándares que usaremos para **desarrollar, probar y operar** sistemas SaaS e IoT (ESP32 + MQTT), bajo el principio rector de **sistemas independientes** (polyrepo, docker-compose, DB y servicios por sistema).  
**Alcance:** Backend (FastAPI), Frontend (React), Datos (PostgreSQL), Mensajería (MQTT/Mosquitto), Observabilidad, Seguridad, DevOps, QA y DevEx (Cursor IDE).

> Nota: este documento es normativo. Cuando una práctica no aplique a un sistema, debe justificarse en su README_OPS.md.

---

## 1. Visión general (capas y responsabilidades)
| Capa | Responsabilidad | Tecnologías principales | Estándares/Convenciones |
|---|---|---|---|
| Presentación (UI) | SPA accesible, rápida y segura | **React** (Vite, TypeScript), Zustand/Redux (si aplica) | WCAG 2.1 AA, i18n ES-CL, CSP/SRI |
| Aplicación | Orquestar casos de uso, reglas de app | **FastAPI** (Python), Pydantic DTOs | OpenAPI 3.1, SemVer API, idempotencia |
| Dominio | Entidades, Agregados, VO, invariantes | Python puro (DDD), servicios de dominio | SOLID, Clean Code, DRY |
| Infraestructura | Repositorios, ORMs, gateways, brokers | **SQLAlchemy**, Alembic, HTTPX, **MQTT** | Puertos/Adaptadores, retries, timeouts |
| Datos | Persistencia relacional, migraciones | **PostgreSQL** | PK UUID, UTC, normalización, CHECK |
| Mensajería e IoT | Telemetría y eventos | **Mosquitto**, MQTT.js/paho, WebSocket | QoS, retain, esquemas JSON versionados |
| Observabilidad | Logs, métricas, trazas, alertas | OpenTelemetry, Prometheus, Grafana, Loki/ELK | JSON logging, trace_id, SLOs |
| Seguridad | Identidad, secretos, hardening | JWT (OAuth2 bearer), RBAC, OPA (opcional), TLS | Mínimo privilegio, rotación de secretos |
| DevOps/Entrega | Build, empaques, despliegue | **Docker**, docker-compose, Nginx, k8s/nomad (STG/PROD) | Imágenes pinneadas, healthchecks |
| QA/Testing | Calidad y gates | pytest, Playwright/Cypress, Pact, k6/locust | Cobertura ≥80%, 0 críticos SCA |
| DevEx/IDE | Productividad y trazabilidad | **Cursor IDE**, reglas por capa, prompts | Convenciones de commit y PR, CHANGELOG |

**Regla de dependencias:** `presentación → aplicación → dominio → infraestructura`. El dominio **no** depende de frameworks.

---

## 2. Capa de Presentación (UI)
**Objetivo:** Entregar una SPA accesible, rápida y fácil de mantener.
- **Stack:** React + Vite + TypeScript (TS estricto), Routing, Zustand/Redux (si es necesario).
- **Estándares UI/UX:**
  - Accesibilidad **WCAG 2.1 AA** (foco visible, aria-*, contraste, navegación por teclado).
  - i18n por defecto **ES‑CL**; textos en archivos dedicados.
  - Rendimiento: code-splitting, lazy routes, optimización de imágenes, TTI/TTFB/LCP objetivos (LCP < 2.5 s).
- **Seguridad de UI:** CSP, SRI, cookies `SameSite=Strict` cuando apliquen.
- **Pruebas UI:** unit (testing-library), integración y **E2E** con Playwright/Cypress.
- **Gestión de estado:** preferir **estado local + hooks**; global solo si es necesario.
- **Servicios**: cliente HTTP/WS/MQTT en `web/src/services/` con tipado.

---

## 3. Capa de Aplicación (FastAPI)
**Objetivo:** Orquestar casos de uso sin contener reglas de dominio.
- **Framework:** FastAPI (Python 3.12).
- **DTOs:** Pydantic (entrada/salida). No exponer entidades de dominio.
- **Ruteo y controladores:** routers por módulo; validación estrita; manejo de errores con `trace_id`, `code`, `message`, `details`.
- **Idempotencia:** `Idempotency-Key` en operaciones críticas (PUT/PATCH/POST idempotentes).
- **OpenAPI 3.1:** contrato versionado (`/api/v1`), SemVer; deprecations en minor, breaking en major.

---

## 4. Capa de Dominio (DDD)
**Objetivo:** Modelar el negocio con claridad y estabilidad.
- **Componentes:** Entidades, Value Objects, Agregados, Servicios de Dominio, Reglas invariantes.
- **Reglas:** SOLID; funciones puras; sin dependencias a frameworks.
- **Errores:** Excepciones de dominio → mapeadas en capa API a HTTP 4xx/5xx.

---

## 5. Capa de Infraestructura
**Objetivo:** Implementar puertos con adaptadores concretos.
- **Persistencia:** **SQLAlchemy** (ORM), repositorios con interfaces en dominio.
- **Migraciones:** **Alembic**; **una migración por cambio**; prohibido editar migraciones aplicadas.
- **HTTP/Gateways:** HTTPX con timeouts/reintentos.
- **Mensajería:** cliente MQTT (paho o equivalente), WebSocket si aplica.
- **Archivos**: S3 compatible (minio u otro) cuando se requiera almacenamiento de blobs.
- **Configuración:** `.env` por entorno; `.env.example` en repo.

---

## 6. Capa de Datos (PostgreSQL)
**Objetivo:** Integridad, rendimiento y trazabilidad.
- **Estándares de modelo:**
  - **PK = UUID** (`uuid_generate_v4()` o app-side), `created_at/updated_at` en UTC.
  - Normalización cuidadosa; **CHECK** para invariantes; índices por consultas reales.
  - Evitar cascadas destructivas; usar **soft-delete** cuando aplique.
- **Esquema por sistema** (DB aislada). No compartir instancias entre sistemas.
- **Migraciones:** Alembic sincronizado con OpenAPI y releases.
- **Herramientas gráficas:** **DBeaver** (recomendado) o pgAdmin (alternativa) para exploración en DEV/QA.
- **Backups:** programados, cifrados, con pruebas periódicas de restore.

---

## 7. Capa de Mensajería e IoT (MQTT/Mosquitto + ESP32)
**Objetivo:** Ingesta robusta y trazable de telemetría/eventos.
- **Broker:** **Mosquitto** (contenedor dedicado por sistema si aplica).
- **MQTT:** Definir **esquemas JSON versionados** (campo `schema_version`), **QoS** según criticidad, **retain** solo para estados.
- **Topics:** nombres jerárquicos con empresa/predio/dispositivo. Ej.: `ra/<empresa>/<predio>/<device>/telemetry`.
- **Idempotencia:** deduplicación por `message_id` o `timestamp+hash`.
- **Seguridad:** autenticación de dispositivos; TLS en tránsito (siempre fuera de DEV local).
- **Testing IoT:** simuladores de dispositivos, pruebas de pérdida de red y duplicados, contratos de mensajes.
- **Borde (ESP32):** colas locales, reintentos exponenciales, timestamps en UTC.

---

## 8. Observabilidad
**Objetivo:** Visibilidad extremo‑a‑extremo y reacción oportuna.
- **Logs:** JSON estructurado con `trace_id`, `span_id`, niveles (DEBUG/INFO/WARN/ERROR).
- **Trazas:** OpenTelemetry del borde y backend a DB.
- **Métricas:** Prometheus (latencias p95/p99, throughput, tasa de error, colas).
- **Dashboards:** Grafana por sistema (paneles de API, DB, MQTT, Web).
- **Alertas:** SLOs por servicio con runbooks; integración a canal de incidentes.
- **Retención:** políticas por entorno (más corta en DEV/QA).

---

## 9. Seguridad
**Objetivo:** Minimizar superficie de ataque y proteger datos.
- **Identidad y acceso:** OAuth2/JWT bearer; **RBAC** por recurso/acción; principio de **mínimo privilegio**.
- **TLS:** extremo a extremo (gateway y servicios externos).
- **Secretos:** variables de entorno; **no** en repos. Rotación periódica.
- **SCA/DAST:** análisis de dependencias y pruebas dinámicas en CI/CD.
- **CORS:** restringido a orígenes explícitos. CSP en frontend.
- **Datos personales:** retención, minimización y derecho al olvido donde aplique.

---

## 10. DevOps, Entornos y Entrega
**Objetivo:** Portabilidad y despliegue seguro.
- **Contenedores:** **Dockerfile multi‑stage** (no root), healthchecks, imágenes pinneadas.
- **Orquestación:** `docker-compose` en DEV/QA; **k8s/nomad** en STG/PROD (por sistema).
- **Gateway:** **Nginx** (TLS, enrutamiento, rate-limit). Opcional Traefik.
- **Artefactos:** imágenes versionadas `sistema-x:vX.Y.Z` + `:latest`.
- **Backups:** por sistema; restauración probada.

### 10.1 Matriz de entornos
| Componente | DEV | QA | STG | PROD |
|---|---|---|---|---|
| Backend | docker-compose local | docker-compose aislado | k8s/nomad | k8s/nomad |
| Frontend | Vite dev + HMR | build + serve | Nginx | Nginx/CDN |
| DB | PostgreSQL contenedor | Aislada | Gestionada/replicada | Gestionada/replicada |
| MQTT | Mosquitto contenedor | Aislado | Gestionado | Gestionado |
| Observabilidad | local/light | light | completo | completo |
| TLS | opcional | opcional | requerido | requerido |

---

## 11. QA/Pruebas y Gates
**Objetivo:** Calidad verificable y repetible (shift‑left).  
> Ver documento “Directrices de Pruebas” para el detalle operativo.

- **Pirámide:** Unit > Integración > Contratos > E2E; performance/seguridad en STG.
- **Cobertura meta:** ≥ **80%** líneas (≥ 70% ramas) por sistema.
- **Gates CI/CD:** CI verde, SCA sin críticos, p95 API < 300 ms, LCP < 2.5 s.
- **Datos:** semillas **solo DEV/QA**; scripts auditables en STG; PROD jamás.

---

## 12. DevEx (Experiencia de Desarrollo) — Cursor IDE
**Objetivo:** Flujo productivo y consistente entre equipos.
- **Estructura en repo (`.cursor/`):**
  - `rules.md` (global), `rules.backend.md`, `rules.frontend.md`.
  - `prompts/` reutilizables: scaffolding, refactor, tests, docs, seguridad.
- **Estándares:** Conventional Commits; PR templates; CHANGELOG automático.
- **Autoformato y lint:** Ruff/Black/mypy (Python); ESLint/Prettier (TS).
- **Trazabilidad:** PR indica si hubo apoyo AI sustantivo; no exponer secretos en prompts.
- **Onboarding:** `README_DEV.md` con setup, scripts, decisiones de diseño y matriz de servicios del `docker-compose.yml`.

---

## 13. Fuentes de Semillas (Datos sintéticos y catálogos)
**Objetivo:** Habilitar pruebas representativas **sin** datos productivos.
- **Catálogos maestros:** países/regiones/comunas (CL), roles y permisos base (RBAC), unidades de medida, estados de equipos.
- **Semillas de negocio:** usuarios internos, empresas, predios/corrales (cuando aplique), dispositivos IoT registrados (IDs/llaves), campañas de ejemplo (para SLP), configuraciones por defecto.
- **Generación:** factories (Python/TS) + fixtures deterministas; UUIDs estables; fechas congeladas.
- **Ubicación:** `backend/seeds/`, `web/seeds/` con documentación.  
- **Regla:** **Solo DEV/QA**. STG mediante scripts auditables; en PROD nunca.

---

## 14. Estándares transversales
- **Tiempo y zona horaria:** UTC en backend/DB; UI ajusta a local.
- **Serialización:** JSON camelCase para APIs públicas; snake_case interno si aplica.
- **Paginación:** `page`/`page_size (≤100)` y `total` en respuesta.
- **Errores comunes:** formato `{trace_id, code, message, details}`.
- **Idempotencia:** requerida en endpoints y colas críticos.
- **Nomenclatura de servicios:** `svc-<dominio>` (backend), `web-<dominio>` (frontend).

---

## 15. Artefactos de documentación
- **OpenAPI 3.1** versionado por sistema.
- **ARCHITECTURE.md** (este documento) y **DEV_GUIDE.md** por sistema.
- **README_OPS.md** (operación y runbooks por sistema).
- **CHANGELOG.md** por release (SemVer).

---

## 16. Checklist de cumplimiento por sistema (Go/No‑Go)
- [ ] Polyrepo con `docker-compose.yml`, `.env.example` y **healthchecks**.
- [ ] OpenAPI 3.1 publicado y versionado (`/api/v1`).  
- [ ] Alembic sincronizado; migraciones probadas; **semillas solo DEV/QA**.  
- [ ] CI: lint + typecheck + unit + integración + contratos + build + SCA + cobertura ≥ 80%.  
- [ ] STG: E2E completo + performance/carga + DAST básico + SBOM.  
- [ ] Observabilidad: logs JSON + métricas + trazas + alertas con runbooks.  
- [ ] Seguridad: TLS, secretos en variables, RBAC mínimo privilegio, CORS/CSP.  
- [ ] Backups probados; plan de rollback documentado.  
- [ ] Documentación actualizada (README, ARCHITECTURE, DEV_GUIDE, CHANGELOG).

---

## 17. Apéndice — Esqueleto de repositorio por sistema
```
sistema-x/
 ├─ backend/
 │  ├─ src/app/{api,application,domain,infrastructure}/
 │  ├─ alembic/
 │  ├─ tests/{unit,integration,contracts,e2e}
 │  ├─ seeds/
 │  ├─ pyproject.toml
 │  └─ Dockerfile
 ├─ web/
 │  ├─ src/{app,components,pages,services,state,utils}/
 │  ├─ public/
 │  ├─ vite.config.ts
 │  └─ Dockerfile
 ├─ ops/{nginx.conf, README_OPS.md}
 ├─ docs/{ARCHITECTURE.md, DEV_GUIDE.md}
 ├─ .cursor/{rules.md, rules.backend.md, rules.frontend.md, prompts/}
 ├─ docker-compose.yml
 ├─ .env.example
 └─ README.md
```

---

**Fin del documento — Arquitectura de Software (Rio Ancho SpA).**
