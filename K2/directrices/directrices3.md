# Directrices de Desarrollo — Sistemas Independientes
**Fecha y Hora:** 11/09/2025  
**Autor:** Rio Ancho SpA  

> Este documento consolida y amplía las directrices de desarrollo de la empresa Rio Ancho SpA.  
> Define un marco común para el desarrollo **full‑stack SaaS** y **IoT con computación de borde (ESP32)**.  
> El principio rector es que **cada sistema se desarrolla de forma totalmente independiente**, con repositorio, dependencias, base de datos, pipelines y servicios propios.  
> Sólo un sistema se ejecuta a la vez, disponiendo de todos los recursos de la máquina.  
> Se utilizarán **contenedores Docker** para garantizar independencia, portabilidad y facilidad de migración entre entornos.  

Está alineado con **DDD**, **MVC**, principios **SOLID**, **Clean Code**, **DRY**, y el uso responsable de **AI‑assisted development en Cursor IDE**.  
Las tecnologías base son **Python (FastAPI + SQLAlchemy + Alembic)**, **PostgreSQL**, **React (Vite, TypeScript)**, **Docker**, **MQTT (Mosquitto)** y **Nginx**.  

---

## 1. Alcance y Objetivos
- Asegurar la **independencia total** de cada sistema, sin dependencias cruzadas.
- Garantizar que cada sistema pueda ser **iniciado, detenido o migrado** de forma autónoma.
- Reducir deuda técnica con **estándares de arquitectura y código** consistentes.
- Mantener **documentación viva** (Markdown, OpenAPI).
- Integrar **CI/CD por sistema**, con pipelines aislados.

**Resultados esperados**
- Sistemas autocontenidos y fáciles de replicar.
- Despliegue portátil en cualquier máquina con Docker.
- Código mantenible, probado y trazable desde requerimientos a despliegue.
- Observabilidad, seguridad y control de calidad uniformes.

---

## 2. Arquitectura de Referencia
### 2.1 Estilo
- **Arquitectura independiente**: cada sistema incluye backend, frontend, DB y servicios de soporte.
- **Microservicios** cuando corresponda, respetando límites de contexto (**DDD Bounded Contexts**).
- Comunicación **REST** (HTTP) y **WebSocket**; **MQTT** para telemetría IoT.
- **API Gateway** (Nginx) opcional, para TLS, enrutamiento y rate‑limit.

### 2.2 Capas (DDD + MVC)
- **Frontend (MVC-View)**: React SPA, accesible y performante.
- **Aplicación (DDD-Application)**: orquesta casos de uso, sin lógica de dominio.
- **Dominio (DDD-Domain)**: entidades, VO, agregados, invariantes, reglas.
- **Infraestructura**: repositorios, ORM, adaptadores, colas, MQTT, DB.

**Regla de dependencias**: `presentación → aplicación → dominio → infraestructura` (nunca al revés).

### 2.3 Contenedores
- Cada sistema define su **docker-compose.yml** con:
  - Backend (FastAPI)
  - Frontend (React)
  - Base de datos (PostgreSQL)
  - Servicios opcionales (MQTT, Redis, Nginx, etc.)
- **No se comparte infraestructura** entre sistemas.
- **Healthchecks** obligatorios en todos los servicios.

---

## 3. Repositorios y Organización
### 3.1 Polyrepo obligatorio
Cada sistema vive en su propio repositorio independiente, con estructura homogénea:

```
sistema-x/
 ├─ backend/
 ├─ web/
 ├─ docs/
 ├─ ops/
 ├─ .cursor/
 ├─ docker-compose.yml
 ├─ .env.example
 └─ README.md
```

### 3.2 Backend (FastAPI)
```
backend/
 ├─ src/app/
 │  ├─ api/
 │  ├─ application/
 │  ├─ domain/
 │  ├─ infrastructure/
 │  ├─ config.py
 │  └─ main.py
 ├─ alembic/
 ├─ tests/
 ├─ Dockerfile
 └─ pyproject.toml
```

### 3.3 Frontend (React)
```
web/
 ├─ src/
 │  ├─ app/
 │  ├─ components/
 │  ├─ pages/
 │  ├─ services/
 │  ├─ state/
 │  └─ utils/
 ├─ public/
 ├─ vite.config.ts
 ├─ Dockerfile
 └─ README.md
```

---

## 4. Principios de Código
- **SOLID**, **DRY**, **Clean Code** aplicados en todo el ciclo.
- No lógica de negocio en controladores ni en ORM models.
- DTOs ≠ Entidades de dominio.
- Configuración en `.env`, nunca en código.
- Uso de UTC en backend; UI puede ajustar a local.
- Funciones pequeñas, nombres expresivos, sin efectos colaterales.

---

## 5. APIs y Contratos
- Cada sistema define sus endpoints en **OpenAPI 3.1**, versionados (SemVer).
- Convenciones REST (`/api/v1/...`).
- Idempotencia en `PUT/PATCH` críticos con `Idempotency-Key`.
- Errores estructurados con `trace_id`, `code`, `message`, `details`.
- Compatibilidad: nunca romper cambios en minor; usar deprecations.

---

## 6. Datos y Migraciones
- PostgreSQL por sistema; DB aislada.
- Migraciones con Alembic en cada backend.
- **Semillas solo en DEV/QA**; en PROD solo scripts auditables y reversibles.
- PK = `uuid`; timestamps `created_at`, `updated_at` automáticos.

---

## 7. Seguridad
- Secrets en variables de entorno; nunca en repos.
- TLS obligatorio en producción; HTTPS forzado.
- Autenticación JWT + RBAC granular.
- Escaneo de vulnerabilidades (SCA, CVE gating) antes de cada release.
- Principio de mínimo privilegio en accesos.

---

## 8. Observabilidad
- Logs en JSON con `trace_id`, niveles (DEBUG/INFO/WARN/ERROR).
- Métricas: latencia p95/p99, throughput, error rate.
- Trazas distribuidas con OpenTelemetry.
- Alertas por sistema con **runbooks documentados**.

---

## 9. Rendimiento y Fiabilidad
- API p95 < 300 ms.
- LCP frontend < 2.5s.
- Resiliencia: circuit breakers, timeouts, reintentos exponenciales.
- Stateless siempre que sea posible; cachés (Redis) en hot paths.
- Jobs largos → workers/colas.

---

## 10. Contenedores y Entornos
- **docker-compose.yml** independiente por sistema.
- Multi-stage builds; usuario no root; healthchecks.
- `.env.example` obligatorio en repositorio.
- Orquestación: k8s/nomad en STG/PROD.
- Backups gestionados por sistema.

---

## 11. CI/CD
- Pipelines **independientes por sistema**.
- CI: lint, typecheck, tests, build, SCA, SBOM.
- CD: canario/blue-green; migraciones automáticas con guardas.
- Artefactos versionados: `sistema-x:vX.Y.Z`.

---

## 12. Testing
- Unit, integración, contratos (Pact), E2E (Playwright/Cypress).
- Cobertura mínima 80%.
- Fixtures deterministas; regresión para bugs.
- Pruebas de performance básicas incluidas.

---

## 13. Gestión de Código y Revisiones
- Commits convencionales: `feat:`, `fix:`, `chore:`…
- Branching: `main` protegido; ramas `feat/*`, `fix/*`.
- PR con checklist y al menos 1 aprobador.
- Plantillas para issues/PRs; CHANGELOG automático.

---

## 14. Frontend – UX/UI
- Accesibilidad: WCAG 2.1 AA.
- Internacionalización opcional; ES‑CL por defecto.
- Rendimiento: code-split, lazy routes, imágenes optimizadas.
- Seguridad: CSP, SRI, cookies `SameSite=Strict`.

---

## 15. AI‑Assisted Development en Cursor IDE
- Uso responsable: las sugerencias se revisan y se citan fuentes si aplica.
- Privacidad: no enviar secrets ni datos sensibles a prompts.
- Trazabilidad: indicar en PR si hubo ayuda AI.
- Prompts versionados en `.cursor/prompts/`.

---

## 16. Gestión de Configuración
- **12‑factor app**: config por entorno, no hardcode.
- Feature flags para rollout gradual.
- OpenAPI/Alembic sincronizados por release.

---

## 17. Plantillas Rápidas
### 17.1 Respuesta de Error
```json
{"trace_id":"d5a1...","code":"ANIMALS_001","message":"Animal no encontrado","details":{"id":"uuid"}}
```
### 17.2 Healthcheck
```json
{"status":"ok","version":"1.0.0","uptime_sec":12345}
```
### 17.3 Dockerfile Python
```dockerfile
FROM python:3.12-slim AS base
WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir uv && uv pip install -r <(uv pip compile pyproject.toml)
COPY src ./src
CMD ["python","-m","src.app.main"]
```

---

## 18. Seguridad de Datos y Cumplimiento
- Políticas de retención y eliminación claras por tipo de dato.
- Auditoría de accesos y cambios en datos sensibles.
- Backups cifrados y probados regularmente.

---

## 19. Operación y Runbooks
- Runbooks por alerta crítica: impacto, diagnóstico, pasos de mitigación, rollback.
- Tablero de SLO por sistema con objetivos y error budget.

---

## 20. Checklist por Release (sistema independiente)
- [ ] OpenAPI actualizado.
- [ ] Migraciones aplicadas en STG y validadas.
- [ ] Cobertura ≥ 80% y CI verde.
- [ ] Imágenes Docker escaneadas y firmadas.
- [ ] Backups probados.
- [ ] Observabilidad habilitada.
- [ ] Documentación actualizada.
- [ ] Variables `.env` revisadas.
- [ ] Plan de rollback definido.

---

## 21. Glosario
- **Sistema independiente**: solución autocontenida con backend, frontend y servicios propios.
- **Bounded Context**: límite lógico del dominio con lenguaje ubicuo propio.
- **DTO**: objeto de transferencia de datos entre capas.
- **Idempotencia**: repetir una operación produce el mismo resultado.
- **Polyrepo**: un repositorio por sistema.

---

## 22. Anexos
### 22.1 Política de versionado
- **SemVer**: `MAJOR.MINOR.PATCH`.
### 22.2 Nomenclatura de servicios
- `svc-<dominio>` (backend), `web-<dominio>` (frontend).
### 22.3 Variables mínimas
- `DATABASE_URL`, `JWT_SECRET`, `MQTT_URL`, `OTEL_EXPORTER_OTLP_ENDPOINT`, `LOG_LEVEL`.

---

## 📌 23. Principios Clave (Resumen Ejecutivo)
1. **Independencia total**: cada sistema vive en polyrepo propio, con DB y servicios aislados.  
2. **Portabilidad**: todos los sistemas corren en Docker, con docker-compose.yml propio.  
3. **Calidad de código**: SOLID, Clean Code, DRY. Separación estricta de capas (DDD + MVC).  
4. **Seguridad**: secrets en variables, TLS en producción, RBAC mínimo privilegio.  
5. **Observabilidad**: logs, métricas, trazas y alertas por sistema.  
6. **CI/CD aislado**: pipelines y artefactos independientes.  
7. **Testing fuerte**: unit, integración, E2E. Cobertura mínima 80%.  
8. **AI asistido responsable**: revisado, trazable, sin exponer secretos.  
9. **Datos protegidos**: políticas de retención, auditoría y backups probados.  
10. **Documentación viva**: Markdown, OpenAPI, changelogs actualizados.  

---

**Fin del documento – “directrices3”.**
