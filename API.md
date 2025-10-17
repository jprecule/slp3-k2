# Documentación de API - Sistema LP3 v.K2-0.1

## 🌐 Información General

**Base URL:** `http://localhost:8000`  
**Versión:** 2.0.0  
**Título:** Sistema LP3 v.K2-0.1 API  
**Descripción:** Sistema SaaS multiempresa para creación, gestión y publicación de landing pages

## 🔐 Autenticación

### JWT Token

El sistema utiliza JWT (JSON Web Tokens) para autenticación. Todos los endpoints protegidos requieren un token válido en el header `Authorization`.

**Formato:**
```
Authorization: Bearer <token>
```

### Endpoints de Autenticación

#### POST /auth/login
Iniciar sesión y obtener token de acceso.

**Request:**
```json
{
  "email": "admin@slp3.com",
  "password": "admin123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": "uuid",
    "email": "admin@slp3.com",
    "first_name": "Super",
    "last_name": "Admin",
    "company_id": "uuid",
    "role_id": "uuid",
    "is_active": true,
    "is_verified": false,
    "created_at": "2025-10-15T01:00:00Z",
    "updated_at": "2025-10-15T01:00:00Z"
  }
}
```

#### GET /auth/me
Obtener información del usuario autenticado.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "id": "uuid",
  "email": "admin@slp3.com",
  "first_name": "Super",
  "last_name": "Admin",
  "company_id": "uuid",
  "role_id": "uuid",
  "is_active": true,
  "is_verified": false,
  "last_login": "2025-10-15T01:00:00Z",
  "created_at": "2025-10-15T01:00:00Z",
  "updated_at": "2025-10-15T01:00:00Z"
}
```

#### POST /auth/logout
Cerrar sesión (invalidar token).

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
{
  "message": "Successfully logged out"
}
```

## 🏢 Companies (Empresas)

### GET /companies/
Obtener lista de empresas.

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `skip` (int, opcional): Número de registros a omitir (default: 0)
- `limit` (int, opcional): Número máximo de registros (default: 100)

**Response:**
```json
[
  {
    "id": "uuid",
    "name": "Master Company",
    "slug": "master",
    "status": "active",
    "settings": {},
    "created_at": "2025-10-15T01:00:00Z",
    "updated_at": "2025-10-15T01:00:00Z"
  }
]
```

### GET /companies/{company_id}
Obtener empresa por ID.

**Headers:**
```
Authorization: Bearer <token>
```

**Path Parameters:**
- `company_id` (string): UUID de la empresa

**Response:**
```json
{
  "id": "uuid",
  "name": "Master Company",
  "slug": "master",
  "status": "active",
  "settings": {},
  "created_at": "2025-10-15T01:00:00Z",
  "updated_at": "2025-10-15T01:00:00Z"
}
```

**Error Responses:**
- `404 Not Found`: Empresa no encontrada

## 👥 Users (Usuarios)

### GET /users/
Obtener lista de usuarios.

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `skip` (int, opcional): Número de registros a omitir
- `limit` (int, opcional): Número máximo de registros

**Response:**
```json
[
  {
    "id": "uuid",
    "email": "admin@slp3.com",
    "first_name": "Super",
    "last_name": "Admin",
    "company_id": "uuid",
    "role_id": "uuid",
    "is_active": true,
    "is_verified": false,
    "last_login": "2025-10-15T01:00:00Z",
    "created_at": "2025-10-15T01:00:00Z",
    "updated_at": "2025-10-15T01:00:00Z"
  }
]
```

### POST /users/
Crear nuevo usuario.

**Headers:**
```
Authorization: Bearer <token>
```

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123",
  "first_name": "John",
  "last_name": "Doe",
  "company_id": "uuid",
  "role_id": "uuid"
}
```

**Response:**
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "company_id": "uuid",
  "role_id": "uuid",
  "is_active": true,
  "is_verified": false,
  "created_at": "2025-10-15T01:00:00Z",
  "updated_at": "2025-10-15T01:00:00Z"
}
```

## 🎯 Campaigns (Campañas)

### GET /campaigns/
Obtener lista de campañas.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "uuid",
    "company_id": "uuid",
    "name": "Campaña de Verano",
    "slug": "campana-verano",
    "status": "active",
    "starts_on": "2025-06-01T00:00:00Z",
    "ends_on": "2025-08-31T23:59:59Z",
    "campaign_metadata": {},
    "created_at": "2025-10-15T01:00:00Z",
    "updated_at": "2025-10-15T01:00:00Z"
  }
]
```

### POST /campaigns/
Crear nueva campaña.

**Headers:**
```
Authorization: Bearer <token>
```

**Request:**
```json
{
  "company_id": "uuid",
  "name": "Campaña de Verano",
  "slug": "campana-verano",
  "status": "active",
  "starts_on": "2025-06-01T00:00:00Z",
  "ends_on": "2025-08-31T23:59:59Z",
  "campaign_metadata": {
    "budget": 10000,
    "target_audience": "jóvenes"
  }
}
```

## 🏠 Landings (Landing Pages)

### GET /landings/
Obtener lista de landing pages.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "uuid",
    "company_id": "uuid",
    "campaign_id": "uuid",
    "name": "Landing de Verano",
    "slug": "landing-verano",
    "status": "active",
    "domain": "example.com",
    "route_path": "/summer",
    "page_title": "Oferta de Verano",
    "meta_description": "Descubre nuestras ofertas de verano",
    "meta_keywords": "verano, ofertas, descuentos",
    "og_title": "Oferta de Verano",
    "og_description": "Descubre nuestras ofertas de verano",
    "og_image_url": "https://example.com/summer.jpg",
    "og_image_width": 1200,
    "og_image_height": 630,
    "twitter_card": "summary_large_image",
    "twitter_site": "@example",
    "twitter_creator": "@example",
    "favicon_url": "https://example.com/favicon.ico",
    "apple_touch_icon_url": "https://example.com/apple-touch-icon.png",
    "structure": {},
    "content": {},
    "generated_html": "<html>...</html>",
    "unique_code": "abc123",
    "public_url": "https://example.com/summer",
    "is_published": true,
    "created_at": "2025-10-15T01:00:00Z",
    "updated_at": "2025-10-15T01:00:00Z"
  }
]
```

## 📁 Assets (Archivos)

### GET /assets/
Obtener lista de assets.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "uuid",
    "company_id": "uuid",
    "asset_type": "image",
    "filename": "summer-banner.jpg",
    "content_type": "image/jpeg",
    "storage_uri": "https://storage.example.com/summer-banner.jpg",
    "checksum": "abc123def456",
    "width": 1920,
    "height": 1080,
    "file_size": 2048576,
    "created_at": "2025-10-15T01:00:00Z",
    "updated_at": "2025-10-15T01:00:00Z"
  }
]
```

### POST /assets/
Subir nuevo asset.

**Headers:**
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Request:**
```
file: [archivo]
asset_type: "image"
```

## 📊 Leads (Captura de Leads)

### GET /leads/
Obtener lista de leads.

**Headers:**
```
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "uuid",
    "company_id": "uuid",
    "landing_id": "uuid",
    "email": "lead@example.com",
    "status": "new",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "+1234567890",
    "company_name": "Example Corp",
    "job_title": "Manager",
    "industry": "Technology",
    "country": "USA",
    "city": "New York",
    "website": "https://example.com",
    "budget": "10000-50000",
    "message": "Interested in your services",
    "newsletter_opt_in": true,
    "marketing_opt_in": false,
    "privacy_policy_accepted": true,
    "terms_accepted": true,
    "custom_fields": {},
    "ip_address": "192.168.1.1",
    "user_agent": "Mozilla/5.0...",
    "utm_source": "google",
    "utm_medium": "cpc",
    "utm_campaign": "summer2025",
    "utm_term": "landing pages",
    "utm_content": "banner",
    "referrer_url": "https://google.com",
    "landing_page_url": "https://example.com/summer",
    "device_type": "desktop",
    "browser": "Chrome",
    "operating_system": "Windows",
    "submitted_at": "2025-10-15T01:00:00Z",
    "created_at": "2025-10-15T01:00:00Z",
    "updated_at": "2025-10-15T01:00:00Z"
  }
]
```

### POST /leads/
Crear nuevo lead.

**Headers:**
```
Authorization: Bearer <token>
```

**Request:**
```json
{
  "company_id": "uuid",
  "landing_id": "uuid",
  "email": "lead@example.com",
  "status": "new",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890",
  "newsletter_opt_in": true,
  "privacy_policy_accepted": true,
  "terms_accepted": true,
  "ip_address": "192.168.1.1",
  "user_agent": "Mozilla/5.0...",
  "utm_source": "google",
  "utm_medium": "cpc",
  "utm_campaign": "summer2025",
  "submitted_at": "2025-10-15T01:00:00Z"
}
```

## 📧 Email System

### GET /email-templates/
Obtener plantillas de email.

**Headers:**
```
Authorization: Bearer <token>
```

### GET /email-queues/
Obtener cola de emails.

**Headers:**
```
Authorization: Bearer <token>
```

### GET /email-sends/
Obtener historial de emails enviados.

**Headers:**
```
Authorization: Bearer <token>
```

## 📈 Analytics

### GET /metrics-daily/
Obtener métricas diarias.

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `date_from` (string, opcional): Fecha inicio (YYYY-MM-DD)
- `date_to` (string, opcional): Fecha fin (YYYY-MM-DD)
- `landing_id` (string, opcional): Filtrar por landing específica

**Response:**
```json
[
  {
    "id": "uuid",
    "company_id": "uuid",
    "landing_id": "uuid",
    "date": "2025-10-15",
    "views": 1500,
    "form_views": 300,
    "submissions": 45,
    "emails_sent": 40,
    "bounces": 2,
    "conversion_rate": 0.15,
    "created_at": "2025-10-15T01:00:00Z"
  }
]
```

## 🔍 Search y Filtros

### GET /leads/search
Buscar leads.

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `q` (string): Término de búsqueda
- `fields` (string, opcional): Campos a buscar (separados por coma)

### GET /leads/filter
Filtrar leads por campos específicos.

**Headers:**
```
Authorization: Bearer <token>
```

**Query Parameters:**
- `status` (string, opcional): Estado del lead
- `landing_id` (string, opcional): ID de landing
- `date_from` (string, opcional): Fecha inicio
- `date_to` (string, opcional): Fecha fin

## 📤 Exportaciones

### GET /export-jobs/
Obtener trabajos de exportación.

**Headers:**
```
Authorization: Bearer <token>
```

### POST /export-jobs/
Crear nuevo trabajo de exportación.

**Headers:**
```
Authorization: Bearer <token>
```

**Request:**
```json
{
  "company_id": "uuid",
  "status": "pending",
  "filters": {
    "date_from": "2025-10-01",
    "date_to": "2025-10-31",
    "status": "new"
  },
  "created_by": "uuid"
}
```

## 🔒 Seguridad

### Headers Requeridos

Todos los endpoints protegidos requieren:
```
Authorization: Bearer <jwt_token>
```

### Códigos de Error

- `200 OK` - Operación exitosa
- `201 Created` - Recurso creado exitosamente
- `400 Bad Request` - Datos de entrada inválidos
- `401 Unauthorized` - Token inválido o expirado
- `403 Forbidden` - Sin permisos para la operación
- `404 Not Found` - Recurso no encontrado
- `422 Unprocessable Entity` - Error de validación
- `500 Internal Server Error` - Error interno del servidor

### Rate Limiting

- **Límite:** 1000 requests por hora por IP
- **Headers de respuesta:**
  ```
  X-RateLimit-Limit: 1000
  X-RateLimit-Remaining: 999
  X-RateLimit-Reset: 1640995200
  ```

## 📚 Documentación Interactiva

### Swagger UI
Accede a la documentación interactiva en:
**http://localhost:8000/docs**

### ReDoc
Documentación alternativa en:
**http://localhost:8000/redoc**

## 🧪 Testing

### Postman Collection

Importa la colección de Postman desde:
`docs/postman/SLP3-K2-API.postman_collection.json`

### Ejemplos de cURL

**Login:**
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@slp3.com", "password": "admin123"}'
```

**Obtener empresas:**
```bash
curl -X GET "http://localhost:8000/companies/" \
  -H "Authorization: Bearer <token>"
```

**Crear lead:**
```bash
curl -X POST "http://localhost:8000/leads/" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "company_id": "uuid",
    "landing_id": "uuid",
    "email": "lead@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

---

**API del Sistema LP3 v.K2-0.1** - Desarrollada con metodología K2 para máxima coherencia.

*Última actualización: 15 de Octubre de 2025*
