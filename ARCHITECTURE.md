# Arquitectura del Sistema - Sistema LP3 v.K2-0.1

## 🏗️ Visión General

El Sistema LP3 v.K2-0.1 es una plataforma SaaS multiempresa construida con arquitectura moderna y metodología K2 (Coherencia Frontend-Backend). La arquitectura está diseñada para ser escalable, mantenible y coherente entre todas las capas del sistema.

## 🎯 Principios Arquitectónicos

### 1. Metodología K2
- **Modelo de Datos Central** - Una sola fuente de verdad
- **Generación Automática** - Código generado desde el modelo
- **Coherencia Garantizada** - Frontend y backend siempre sincronizados
- **Validación Continua** - Verificación automática de integridad

### 2. Arquitectura Multiempresa
- **Aislamiento de Datos** - Cada empresa ve solo sus datos
- **RLS (Row-Level Security)** - Seguridad a nivel de fila
- **Escalabilidad Horizontal** - Soporte para múltiples empresas

### 3. Separación de Responsabilidades
- **Frontend** - Interfaz de usuario y experiencia
- **Backend** - Lógica de negocio y API
- **Base de Datos** - Persistencia y consultas
- **Generadores K2** - Automatización y coherencia

## 🏛️ Arquitectura de Alto Nivel

```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[React UI]
        TS[TypeScript Types]
        API_SVC[API Services]
    end
    
    subgraph "Backend Layer"
        API[FastAPI REST API]
        AUTH[JWT Authentication]
        BL[Business Logic]
        VAL[Validation]
    end
    
    subgraph "Data Layer"
        DB[(PostgreSQL)]
        CACHE[(Redis Cache)]
    end
    
    subgraph "K2 Methodology"
        DM[Data Model]
        GEN[Generators]
        VAL_K2[Validators]
    end
    
    UI --> API_SVC
    API_SVC --> API
    API --> AUTH
    API --> BL
    BL --> VAL
    BL --> DB
    BL --> CACHE
    
    DM --> GEN
    GEN --> TS
    GEN --> API
    GEN --> BL
    VAL_K2 --> DM
```

## 🔧 Arquitectura del Backend

### Estructura de Capas

```
Backend/
├── API Layer (FastAPI)
│   ├── Authentication (JWT)
│   ├── CORS & Middleware
│   └── REST Endpoints
├── Business Logic Layer
│   ├── Services
│   ├── Validation
│   └── Business Rules
├── Data Access Layer
│   ├── Repositories
│   ├── SQLAlchemy Models
│   └── Database Queries
└── Infrastructure Layer
    ├── Database Connection
    ├── Configuration
    └── Logging
```

### Patrones de Diseño

**Repository Pattern:**
```python
class CompanyRepository:
    def get_by_id(self, id: UUID) -> Optional[Company]:
        return self.db.query(Company).filter(Company.id == id).first()
    
    def create(self, company_data: CompanyCreate) -> Company:
        company = Company(**company_data.dict())
        self.db.add(company)
        self.db.commit()
        return company
```

**Service Pattern:**
```python
class CompanyService:
    def __init__(self, db: Session):
        self.repository = CompanyRepository(db)
    
    def create_company(self, company_data: CompanyCreate) -> CompanyResponse:
        # Business logic
        if self.repository.exists_by_slug(company_data.slug):
            raise ValueError("Slug already exists")
        
        company = self.repository.create(company_data)
        return CompanyResponse.from_orm(company)
```

**Dependency Injection:**
```python
@router.post("/companies/")
async def create_company(
    company_data: CompanyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = CompanyService(db)
    return service.create_company(company_data)
```

### Autenticación y Autorización

**JWT Authentication:**
```python
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
```

**RBAC (Role-Based Access Control):**
```python
def require_role(required_role: str):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            user = kwargs.get('current_user')
            if not user.has_role(required_role):
                raise HTTPException(status_code=403, detail="Insufficient permissions")
            return await func(*args, **kwargs)
        return wrapper
    return decorator
```

**Multiempresa con RLS:**
```python
def get_companies_for_user(user: User, db: Session):
    if user.is_super_admin():
        return db.query(Company).all()
    else:
        return db.query(Company).filter(Company.id == user.company_id).all()
```

## 🎨 Arquitectura del Frontend

### Estructura de Componentes

```
Frontend/
├── Pages (Route Components)
│   ├── LoginPage
│   ├── DashboardPage
│   ├── CompaniesPage
│   └── UsersPage
├── Components (Reusable UI)
│   ├── Layout
│   ├── Sidebar
│   ├── Forms
│   └── Tables
├── Services (API Integration)
│   ├── AuthService
│   ├── CompanyService
│   └── UserService
├── Types (TypeScript Definitions)
│   ├── Company
│   ├── User
│   └── API Responses
└── Hooks (Custom React Hooks)
    ├── useAuth
    ├── useApi
    └── useForm
```

### Patrones de Diseño Frontend

**Service Layer Pattern:**
```typescript
class CompanyService {
  private baseUrl = 'http://localhost:8000';
  
  async getCompanies(): Promise<Company[]> {
    const response = await fetch(`${this.baseUrl}/companies/`, {
      headers: {
        'Authorization': `Bearer ${getToken()}`
      }
    });
    return response.json();
  }
  
  async createCompany(company: CompanyCreate): Promise<Company> {
    const response = await fetch(`${this.baseUrl}/companies/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${getToken()}`
      },
      body: JSON.stringify(company)
    });
    return response.json();
  }
}
```

**Custom Hooks Pattern:**
```typescript
function useCompanies() {
  const [companies, setCompanies] = useState<Company[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  
  useEffect(() => {
    const fetchCompanies = async () => {
      try {
        setLoading(true);
        const data = await companyService.getCompanies();
        setCompanies(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };
    
    fetchCompanies();
  }, []);
  
  return { companies, loading, error };
}
```

**Form Handling Pattern:**
```typescript
function CompanyForm({ onSubmit }: { onSubmit: (company: CompanyCreate) => void }) {
  const { register, handleSubmit, formState: { errors } } = useForm<CompanyCreate>();
  
  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input
        {...register('name', { required: 'Name is required' })}
        placeholder="Company Name"
      />
      {errors.name && <span>{errors.name.message}</span>}
      
      <button type="submit">Create Company</button>
    </form>
  );
}
```

## 🗄️ Arquitectura de Base de Datos

### Diseño Multiempresa

**Estrategia de Aislamiento:**
```sql
-- RLS Policy para Companies
CREATE POLICY company_isolation ON companies
  FOR ALL TO authenticated_users
  USING (id = current_setting('app.current_company_id')::uuid);

-- RLS Policy para Users
CREATE POLICY user_isolation ON users
  FOR ALL TO authenticated_users
  USING (company_id = current_setting('app.current_company_id')::uuid);
```

**Estructura de Tablas:**
```sql
-- Tabla Companies (Empresa Master)
CREATE TABLE companies (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  name VARCHAR(255) NOT NULL,
  slug VARCHAR(100) UNIQUE NOT NULL,
  status VARCHAR(50) DEFAULT 'active',
  settings JSONB,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla Users (con referencia a Company)
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  company_id UUID NOT NULL REFERENCES companies(id),
  role_id UUID REFERENCES roles(id),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  first_name VARCHAR(255),
  last_name VARCHAR(255),
  is_active BOOLEAN DEFAULT true,
  is_verified BOOLEAN DEFAULT false,
  last_login TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

### Índices y Optimización

**Índices Críticos:**
```sql
-- Índices para performance
CREATE INDEX idx_users_company_id ON users(company_id);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_leads_company_id ON leads(company_id);
CREATE INDEX idx_leads_landing_id ON leads(landing_id);
CREATE INDEX idx_leads_submitted_at ON leads(submitted_at);

-- Índices compuestos
CREATE INDEX idx_leads_company_date ON leads(company_id, submitted_at);
CREATE INDEX idx_metrics_company_date ON metricsdaily(company_id, date);
```

**Constraints y Validaciones:**
```sql
-- Constraints de integridad
ALTER TABLE users ADD CONSTRAINT users_email_format 
  CHECK (email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$');

ALTER TABLE companies ADD CONSTRAINT companies_slug_format 
  CHECK (slug ~* '^[a-z0-9-]+$');

-- Constraints de negocio
ALTER TABLE leads ADD CONSTRAINT leads_email_required 
  CHECK (email IS NOT NULL AND email != '');
```

## 🔄 Metodología K2

### Generación Automática

**Flujo de Generación:**
```mermaid
graph LR
    DM[Data Model JSON] --> GEN[Generators]
    GEN --> BE[Backend Code]
    GEN --> FE[Frontend Code]
    BE --> VAL[Validation]
    FE --> VAL
    VAL --> DEPLOY[Deploy]
```

**Generadores Implementados:**

1. **Backend Generators:**
   - `generate-models-sqlalchemy.py` - Modelos SQLAlchemy
   - `generate-schemas-from-model.py` - Schemas Pydantic
   - `generate-repositories.py` - Repositorios
   - `generate-services.py` - Servicios de negocio
   - `generate-endpoints.py` - Endpoints FastAPI

2. **Frontend Generators:**
   - `generate-types-from-model.py` - Tipos TypeScript
   - `generate-api-services.py` - Servicios API
   - `generate-react-components.py` - Componentes React
   - `generate-react-pages.py` - Páginas React

### Validación Continua

**Validadores K2:**
```python
def validate_coherence():
    """Valida coherencia entre frontend y backend"""
    backend_fields = extract_backend_fields()
    frontend_types = extract_frontend_types()
    
    for entity in backend_fields:
        if entity not in frontend_types:
            raise ValidationError(f"Entity {entity} missing in frontend")
        
        for field in backend_fields[entity]:
            if field not in frontend_types[entity]:
                raise ValidationError(f"Field {field} missing in frontend")
```

## 🚀 Escalabilidad

### Escalabilidad Horizontal

**Estrategias de Escalamiento:**

1. **Base de Datos:**
   - Read Replicas para consultas
   - Sharding por company_id
   - Connection Pooling

2. **Backend:**
   - Load Balancing
   - Microservicios por dominio
   - Caching con Redis

3. **Frontend:**
   - CDN para assets estáticos
   - Code Splitting
   - Lazy Loading

### Monitoreo y Observabilidad

**Métricas Clave:**
- Response Time (p95 < 300ms)
- Throughput (requests/second)
- Error Rate (< 1%)
- Database Connections
- Memory Usage

**Logging:**
```python
import structlog

logger = structlog.get_logger()

@logger.bind(company_id=company.id, user_id=user.id)
def create_company(company_data: CompanyCreate):
    logger.info("Creating company", company_name=company_data.name)
    # ... business logic
    logger.info("Company created successfully", company_id=company.id)
```

## 🔒 Seguridad

### Estrategias de Seguridad

**Autenticación:**
- JWT con expiración corta
- Refresh tokens
- Rate limiting por IP

**Autorización:**
- RBAC con roles granulares
- RLS en base de datos
- Validación de permisos en cada endpoint

**Protección de Datos:**
- Encriptación en tránsito (HTTPS)
- Encriptación en reposo
- Sanitización de inputs
- Validación estricta de tipos

### Compliance y Privacidad

**GDPR Compliance:**
- Consentimiento explícito
- Derecho al olvido
- Portabilidad de datos
- Auditoría completa

**Auditoría:**
```python
class AuditLog:
    def log_action(self, user: User, action: str, entity: str, entity_id: UUID):
        audit_entry = AuditLogEntry(
            company_id=user.company_id,
            actor_user_id=user.id,
            action=action,
            entity=entity,
            entity_id=entity_id,
            ip=request.client.host,
            user_agent=request.headers.get("user-agent")
        )
        self.db.add(audit_entry)
        self.db.commit()
```

## 📊 Performance

### Optimizaciones Implementadas

**Backend:**
- Async/await para operaciones I/O
- Connection pooling
- Query optimization
- Caching estratégico

**Frontend:**
- Virtual scrolling para listas grandes
- Memoización de componentes
- Bundle splitting
- Image optimization

**Base de Datos:**
- Índices optimizados
- Query analysis
- Partitioning por fecha
- Vacuum automático

### Benchmarks Objetivo

- **API Response Time:** < 300ms (p95)
- **Frontend Load Time:** < 3s
- **Database Query Time:** < 100ms
- **Concurrent Users:** 1000+
- **Throughput:** 10000 requests/hour

---

**Arquitectura del Sistema LP3 v.K2-0.1** - Diseñada para escalabilidad, mantenibilidad y coherencia.

*Última actualización: 15 de Octubre de 2025*
