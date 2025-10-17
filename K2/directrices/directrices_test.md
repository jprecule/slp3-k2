# Directrices de Pruebas — Rio Ancho SpA (Sistemas Independientes)
**Fecha y Hora:** 11/09/2025  
**Autor:** Rio Ancho SpA  

> Este documento define las directrices para el **aseguramiento de calidad** mediante pruebas automatizadas en sistemas **full‑stack** e **IoT** bajo el principio rector de **independencia total por sistema** (polyrepo, docker‑compose, DB y servicios aislados).  
> Aplica a proyectos con **FastAPI + PostgreSQL + React**, y a flujos IoT con **MQTT (Mosquitto)** y microcontroladores **ESP32** (computación de borde).

---

## 1. Objetivos y Alcance
- Asegurar **confiabilidad, seguridad y mantenibilidad** mediante una estrategia de pruebas reproducible y trazable.
- Estandarizar **tipos de pruebas**, **criterios de aceptación**, **gates de calidad** y **ciclos de ejecución** en **DEV → QA → STG → PROD**.
- Integrar pruebas a **CI/CD por sistema**, con evidencias y métricas.
- Cubrir las capas **backend**, **frontend**, **infraestructura** (DB/brokers) y **borde IoT**.

**Resultados esperados**
- Detección temprana de fallas (shift‑left) con **piramide de pruebas** balanceada.
- Releases con **riesgo controlado** y **rollback documentado**.
- Evidencias auditable de calidad (reportes y trazas).

---

## 2. Pirámide de Pruebas (prioridad y costo)
1. **Unitarias** (alta prioridad / bajo costo): lógica pura del dominio y utilidades.
2. **Integración** (media prioridad / costo moderado): DB, ORM, brokers, HTTP.
3. **Contratos** (prioridad media): compatibilidad API (consumidor‑productor).
4. **End‑to‑End (E2E)** (menor cantidad / mayor costo): flujos críticos usuario‑sistema.
5. **No funcionales** (métricas y seguridad): performance, carga, estrés, seguridad básica.

**Regla**: maximizar unitarias e integración; ejecutar E2E **en flujos críticos** con datos representativos.

---

## 3. Tipos de Prueba y Responsabilidades
### 3.1 Unitarias (Backend y Frontend)
- **Qué cubren**: funciones puras, servicios de dominio, validaciones, hooks, helpers.
- **Criterios**:
  - Sin acceso real a red/DB/brokers (mock/fakes).
  - Por función/regla de negocio/valor límite.
- **Objetivo de cobertura**: ≥ **80% líneas** y **70% ramas** por módulo crítico.
- **Folder**: `backend/src/tests/unit/`, `web/src/__tests__/unit/`.

### 3.2 Integración
- **Qué cubren**: repositorios SQLAlchemy, migraciones, endpoints FastAPI, colas/mensajería, WebSocket, MQTT (cuando aplique).
- **Ambiente**: **docker‑compose** con **PostgreSQL**, **Mosquitto**, **Redis** (si aplica).
- **Requisitos**:
  - Migraciones Alembic aplicadas al iniciar.
  - Datos **semilla controlados** (solo DEV/QA).
- **Folder**: `backend/src/tests/integration/`, `web/src/__tests__/integration/`.

### 3.3 Contratos (API)
- **Qué cubren**: compatibilidad entre **proveedor** (servicio) y **consumidor** (web/otros servicios).
- **Práctica**: Pact (o equivalente). Publicar/verificar contratos en CI.
- **Regla**: cambios incompatibles requieren **versión mayor**.

### 3.4 End‑to‑End (E2E)
- **Qué cubren**: flujos críticos de usuario (login, CRUD centrales, pagos/eventos clave, ingestión IoT→API→DB→UI).
- **Herramientas**: Playwright/Cypress (web), scripts de simulación IoT (publicaciones MQTT).
- **Datos**: fixtures deterministas y **idempotentes**; no usar datos productivos.
- **Ejecución**: suite corta en cada PR; suite completa nocturna/previa a release.

### 3.5 Performance/Carga
- **Métricas meta**: API p95 < **300 ms**; TTFB < **200 ms**; LCP < **2.5 s**.
- **Ejemplos**: ramp‑up gradual, picos, estabilidad (soak).
- **Cuándo**: en **STG** antes del “go/no‑go”.

### 3.6 Seguridad (básica en pruebas)
- **Escaneo SCA** (dependencias), **lint de seguridad**, **análisis DAST** básico sobre STG.
- **Reglas**: **0 vulnerabilidades críticas** para releasar.

---

## 4. Cuándo escribir y ejecutar pruebas (ciclo de vida)
| Etapa | Actividades de prueba | Gates |
|---|---|---|
| **Diseño** | Definir **criterios de aceptación** y escenarios (BDD/ATDD). Identificar flujos E2E críticos. | Revisión de QA/arquitectura. |
| **Antes de codificar** | (Opcional) **TDD** en módulos de dominio/servicios. Bocetar fixtures y mocks. | — |
| **Durante el desarrollo (DEV)** | Escribir **unitarias** + **integración** junto al código. Ejecutar localmente y en CI por PR. | CI verde + cobertura mínima. |
| **QA** | Ejecutar **integración** completa, **contratos**, **E2E corto** (smoke). | Gates de CI/CD superados. |
| **STG** | **E2E completo**, **performance/carga**, **DAST** básico. | Aprobación “go/no‑go”. |
| **PROD** | **Smoke post‑deploy**, monitores sintéticos básicos. | Rollback automático si falla smoke. |

**Regla**: ninguna funcionalidad se considera “lista” sin pruebas unitarias e integración. E2E requerido en módulos de negocio críticos.

---

## 5. Datos de prueba y fixtures
- **Determinismo**: datos controlados, IDs estables (UUID), tiempo congelado cuando aplique.
- **Semillas**: **solo en DEV/QA**; en STG usar scripts auditable; en PROD jamás.
- **Aislamiento**: un **schema/DB por suite** (migraciones al iniciar) o transacciones rollback.
- **Privacidad**: datos sintéticos; jamás productivos.

---

## 6. Naming, estructura y estilo
- **Nombres**: `test_<modulo>__<comportamiento>__<caso>()`.
- **Estructura**:
  ```
  backend/src/tests/
   ├─ unit/
   ├─ integration/
   ├─ contracts/
   └─ e2e/            # si aplica a backend (p.ej. workers)
  web/src/__tests__/
   ├─ unit/
   ├─ integration/
   └─ e2e/
  ```
- **Convenciones**:
  - Un **assert principal** por caso (y asserts secundarios claros).
  - **Arrange‑Act‑Assert** en cada test.
  - Reutilizar **fixtures**; evitar duplicación (DRY).

---

## 7. Mocking y dobles de prueba
- **Mocks** para HTTP externos, brokers y reloj.
- **Spies/Stubs/Fakes** según necesidad (registrar interacciones clave).
- **Regla**: no sobre‑mockear lógica de dominio (pierde valor).

---

## 8. Integración con IoT (ESP32, MQTT)
- **Simuladores** de dispositivos para publicar en **topics MQTT** y validar ingestión.
- **Contratos de mensajes** (payload JSON, QoS, retención) versionados y probados.
- **Pruebas de resiliencia**: pérdida de red, reintentos, idempotencia, duplicados.
- **Borde**: cuando aplique, pruebas en hardware de laboratorio (testbeds) con escenarios reproducibles.

---

## 9. CI/CD — Estrategia y Gates
- **CI por PR**: lint, typecheck, **unit + integration**, contratos, build, SCA, reportes de cobertura.
- **Ramas protegidas**: `main` y release branches requieren CI verde.
- **CD a QA**: E2E **smoke** + verificación de migraciones.
- **CD a STG**: E2E completo + performance/carga + DAST; generar **SBOM**.
- **CD a PROD**: despliegue **canario/blue‑green** + **smoke**; rollback automático si fallan monitores.
- **Umbrales**:
  - Cobertura global **≥ 80%** (líneas) y **≥ 70%** (ramas).
  - **0 vulnerabilidades críticas**; **≤ 0** altas pendientes.
  - P95 API **< 300 ms**; LCP **< 2.5 s**.

---

## 10. Reportes, observabilidad y flakiness
- **Reportes**: HTML/JUnit + cobertura (lcov/cobertura) publicados en CI.
- **Trazas**: correlacionar `trace_id` en logs de pruebas E2E con backend.
- **Flaky tests**: cuarentena temporal + seguimiento; eliminar o estabilizar antes del release.
- **Métricas de calidad**: tasa de fallos por suite, tiempo medio de corrección (MTTR), deuda de pruebas abierta.

---

## 11. Entornos y datos (por sistema)
| Entorno | DB | Brokers | Datos | Ejecución recomendada |
|---|---|---|---|---|
| **DEV** | Local docker | Mosquitto local | Semillas controladas | Unit + Integration por PR |
| **QA** | Aislada | Aislado | Semillas controladas | Integration + Contratos + E2E smoke |
| **STG** | Réplica cercana a PROD | Réplica | Scripts auditables | E2E completo + Performance + DAST |
| **PROD** | Gestionada | Gestionado | Reales | Smoke + Monitores sintéticos |

---

## 12. Criterios de aceptación y definición de listo (DoD)
- **Criterios** redactados por historia/tarea y trazados a casos de prueba.
- **DoD** por PR: tests unitarios/integración agregados, CI verde, cobertura ≥ 80%, actualización de docs.
- **DoD** por release: E2E completo, performance validado en STG, seguridad sin críticos, plan de rollback.

---

## 13. Checklist operativo por PR (por sistema)
- [ ] Tests **unitarios** añadidos/actualizados.
- [ ] Tests de **integración** para DB/brokers/endpoints afectados.
- [ ] **Contratos** verificados (si aplica).
- [ ] **E2E smoke** pasa en QA.
- [ ] Cobertura global **≥ 80%** (líneas) y **≥ 70%** (ramas).
- [ ] **SCA** sin críticos.
- [ ] Documentación y **CHANGELOG** actualizados.

---

## 14. Buenas prácticas complementarias
- **Shift‑left**: pruebas desde el diseño; TDD en módulos complejos.
- **Idempotencia**: claves de deduplicación en endpoints/eventos críticos.
- **Reloj**: inyectar clock para controlar tiempo en pruebas.
- **Paralelismo**: aislar DB/test containers para suites concurrentes.
- **Accesibilidad**: E2E con checks básicos de WCAG (etiquetas, foco, contraste).

---

## 15. Ejemplos de comandos (referenciales)
> Los comandos exactos pueden variar según las herramientas elegidas en cada sistema; se sugiere estandarizar scripts en `package.json` (web) y `pyproject.toml`/`Makefile` (backend).

- **Backend (ejemplo):** `make test-unit`, `make test-integration`, `make test-all`, `make coverage`
- **Web (ejemplo):** `npm run test:unit`, `npm run test:integration`, `npm run test:e2e`
- **E2E CI (ejemplo):** `npm run e2e:ci` (headless, reporte JUnit)

---

## 16. Mantenimiento y mejora continua
- Revisar trimestralmente **umbrales** y **flujos E2E**.
- Mantener **test data factories** y **generadores de payloads** para IoT.
- Incorporar nuevas vulnerabilidades y aprendizajes (post‑mortems → pruebas de regresión).

---

**Fin del documento – “Directrices de Pruebas”.**
