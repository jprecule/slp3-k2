# PRD — Sistema de Landing Pages (SLP)

**Fecha:** 11/09/2025  
**Versión:** 1.0  
**Owner:** Product/Tech Lead (SLP)  
**Stack Base:** Python 3.11 · FastAPI · PostgreSQL · Docker/Compose · React · Nginx · DigitalOcean

---

## 1. Propósito y Objetivos

El **Sistema de Landing Pages (SLP)** es una plataforma **SaaS multiempresa** orientada a la **creación, gestión y publicación de landing pages (LPs)** optimizadas para la captura de leads y entrega de recompensas digitales.  
Se construye bajo las **directrices de Rio Ancho SpA**【17】, la **arquitectura de software corporativa**【18】 y las **buenas prácticas de pruebas**【21】.

**Objetivos clave:**
- Permitir a empresas clientes crear campañas digitales con LPs de estructura rígida.  
- Capturar datos con validaciones estrictas (email, teléfono E.164, RUT CL).  
- Registrar consentimiento (opt-in) y evidencias de privacidad.  
- Entregar **premios opcionales** (archivo, URL o texto) vía correo de agradecimiento.  
- Medir desempeño con métricas segmentadas y exportación CSV.  
- Operar con independencia total entre entornos (DEV → QA → PRO) usando contenedores.  

---

## 2. Flujo de Alto Nivel (E2E)

1. Administrador de empresa/gestor crea campaña y LP.  
2. La LP se publica en **056.cl** bajo un subdominio seguro (TLS).  
3. Visitante externo accede al enlace, completa formulario y envía.  
4. El backend registra datos, validaciones y consentimiento en PostgreSQL.  
5. Se muestra mensaje de “envío satisfactorio” y se redirige a la URL configurada.  
6. Opcionalmente, se envía un **correo de agradecimiento** con premio.  
7. El envío queda registrado en el `email_outbox`.  
8. El sistema expone métricas y permite exportación de leads.  

---

## 3. Roles y Permisos

- **Administrador del Sistema**: acceso completo a todas las empresas y recursos.  
- **Administrador de Empresa**: acceso limitado a su propia empresa.  
- **Gestor de Campañas**: crea, edita y administra campañas y LPs de su empresa.  
- **Visualizador de Datos**: accede solo a métricas y exportaciones de su empresa.  
- **Usuario Externo (Visitante de LP)**: accede solo al formulario y feedback de la LP.  

---

## 4. Requerimientos Funcionales (RF)

### Gestión de Empresas y Usuarios
- Crear empresas y asignar usuarios con roles definidos.  
- Control de acceso mediante JWT y RBAC.  

### Gestión de Campañas y LPs
- Crear, editar, activar y cerrar campañas.  
- Crear LPs con estructura rígida (piezas gráficas, textos, botones, campos).  
- Publicar LPs en URLs bajo **056.cl**.  
- Configurar correo y premio **opcional** por LP.  

### Formularios y Leads
- Validaciones: email, teléfono E.164, RUT CL.  
- Registro de consentimiento con IP, user-agent, timestamp.  
- Mensaje de “envío satisfactorio” y redirección configurada.  

### Correos y Premios
- Plantillas HTML reutilizables de correo.  
- Premio configurable: archivo, texto o URL.  
- Registro de envíos en `email_outbox`.  

### Métricas y Exportaciones
- Registro de visitas, leads y conversiones.  
- Exportación CSV con segmentación avanzada (campaña, LP, fechas, estado de correo).  

---

## 5. Requerimientos No Funcionales (RNF)

- **Rendimiento**:  
  - Tiempo de carga LP ≤ 5s.  
  - API p95 ≤ 400 ms.  
  - ≥ 500 usuarios concurrentes.  

- **Seguridad**:  
  - TLS obligatorio.  
  - JWT + RBAC.  
  - Cumplimiento **OWASP ASVS L1+**.  
  - Protección anti-spam (captcha invisible, rate-limit, honeypot).  

- **Disponibilidad**:  
  - SLA ≥ 99,5%.  
  - Backups automáticos diarios.  
  - Procedimientos probados de restauración.  

- **Usabilidad e Idioma**:  
  - Interfaz clara, responsiva, accesible (WCAG 2.1 AA).  
  - Idioma inicial: **español**.  

- **Portabilidad y despliegue**:  
  - Contenedores Docker (`docker-compose`).  
  - Infraestructura portable entre DEV, QA y PRO.  

---

## 6. Modelo de Datos (Resumen)

Entidades principales:  
- **Empresas clientes** → campañas → LPs (estructura rígida con piezas gráficas/textos).  
- **Leads** asociados a LPs, con consentimiento registrado.  
- **Usuarios internos y de empresa**, con roles.  
- **Premios** y **plantillas de correo**, vinculadas a LPs.  
- **Email outbox** para trazabilidad de envíos.  

---

## 7. Arquitectura de Referencia

- **Frontend interno**: React (Vite + TypeScript).  
- **LP públicas**: HTML estático servidas con Nginx.  
- **Backend**: FastAPI (Python 3.11) con Pydantic, SQLAlchemy, Alembic.  
- **Base de datos**: PostgreSQL (UUID PKs, citext, JSONB).  
- **Correo**: SMTP externo (ej. SendGrid) + `email_outbox`.  
- **Proxy**: Nginx con TLS (wildcard SSL).  
- **Contenedores**: Docker, aislados por sistema (`docker-compose`).  
- **Infraestructura**: DigitalOcean (Droplet/App Platform), dominio **056.cl**.  

---

## 8. Entornos

- **DEV**: Mailhog, TLS local, datos semilla controlados.  
- **QA**: TLS real, backups diarios.  
- **PRO**: proveedor correo productivo, TLS completo, observabilidad activa.  

Regla corporativa: **semillas solo en DEV/QA**【18】.  

---

## 9. Criterios de Aceptación (DoD)

- Publicar LP activa con imágenes/textos desde tabla `landingpages`.  
- Capturar leads con validaciones y consentimiento.  
- Configurar premio y correo opcional por LP.  
- Registrar envíos en `email_outbox`.  
- Exportar leads en CSV segmentado.  
- Cumplir SLA de tiempos de respuesta y carga.  
- Despliegue validado en DEV, QA y PRO.  

---

## 10. Checklist de Verificación

- [x] Objetivos y flujo E2E definidos.  
- [x] Roles y permisos confirmados.  
- [x] RF y RNF completos, medibles y alineados a normas【17】【18】【21】.  
- [x] Modelo de datos resumido.  
- [x] Arquitectura y stack tecnológico definidos.  
- [x] Entornos y reglas de semillas documentados.  
- [x] Criterios de aceptación claros.  
