# 📝 Convenciones de Nombres

## 🎯 Introducción

Las convenciones de nombres son **fundamentales** para mantener coherencia en el sistema. Cada capa tiene sus propias convenciones, pero todas deben ser **consistentes** y **predecibles**.

**❌ Nombres inconsistentes = Código difícil de mantener**
**✅ Nombres consistentes = Código profesional y mantenible**

---

## 🗄️ Base de Datos (PostgreSQL/MySQL)

### Convención: `snake_case` + `singular`

#### Tablas
```sql
-- ✅ Correcto
users
user_profiles
order_items
product_categories

-- ❌ Incorrecto
Users
userProfiles
order-items
product_categories_table
```

#### Campos
```sql
-- ✅ Correcto
id
user_id
first_name
last_name
email_address
created_at
updated_at
is_active

-- ❌ Incorrecto
ID
userId
firstName
lastName
emailAddress
createdAt
updatedAt
isActive
```

#### Índices
```sql
-- ✅ Correcto
idx_users_email
idx_posts_author_id
idx_orders_created_at
idx_users_email_unique

-- ❌ Incorrecto
UsersEmailIndex
posts_author_id_index
orders_created_at_idx
```

#### Constraints
```sql
-- ✅ Correcto
fk_posts_author_id
uk_users_email
ck_users_age_positive

-- ❌ Incorrecto
posts_author_id_fk
users_email_unique_key
users_age_check_constraint
```

---

## 🐍 Backend Python (FastAPI/Django)

### Convención: `snake_case`

#### Archivos y Módulos
```python
# ✅ Correcto
user_service.py
order_management.py
email_notifications.py
database_config.py

# ❌ Incorrecto
UserService.py
orderManagement.py
emailNotifications.py
databaseConfig.py
```

#### Clases
```python
# ✅ Correcto
class UserService:
    pass

class OrderManagement:
    pass

class EmailNotification:
    pass

# ❌ Incorrecto
class user_service:
    pass

class orderManagement:
    pass
```

#### Funciones y Variables
```python
# ✅ Correcto
def get_user_by_id(user_id: str):
    pass

def create_new_order(order_data: dict):
    pass

user_email = "user@example.com"
is_user_active = True

# ❌ Incorrecto
def getUserById(userId: str):
    pass

def createNewOrder(orderData: dict):
    pass

userEmail = "user@example.com"
isUserActive = True
```

#### Constantes
```python
# ✅ Correcto
MAX_RETRY_ATTEMPTS = 3
DEFAULT_PAGE_SIZE = 20
API_VERSION = "v1"

# ❌ Incorrecto
maxRetryAttempts = 3
defaultPageSize = 20
apiVersion = "v1"
```

---

## 🌐 Endpoints API (REST)

### Convención: `kebab-case` + `plural`

#### Rutas
```python
# ✅ Correcto
/api/v1/users
/api/v1/user-profiles
/api/v1/order-items
/api/v1/product-categories

# ❌ Incorrecto
/api/v1/Users
/api/v1/userProfiles
/api/v1/order_items
/api/v1/productCategories
```

#### Parámetros de Query
```python
# ✅ Correcto
/api/v1/users?page=1&limit=20&is-active=true
/api/v1/posts?author-id=123&status=published

# ❌ Incorrecto
/api/v1/users?page=1&limit=20&isActive=true
/api/v1/posts?authorId=123&status=published
```

#### Headers
```python
# ✅ Correcto
Authorization: Bearer token
Content-Type: application/json
X-Request-ID: uuid

# ❌ Incorrecto
authorization: Bearer token
content-type: application/json
xRequestId: uuid
```

---

## ⚛️ Frontend TypeScript/JavaScript

### Convención: `camelCase` + `PascalCase`

#### Variables y Funciones
```typescript
// ✅ Correcto
const userId = "123";
const userEmail = "user@example.com";
const isUserActive = true;

function getUserById(id: string) {
  return null;
}

function createNewUser(userData: UserData) {
  return null;
}

// ❌ Incorrecto
const user_id = "123";
const user_email = "user@example.com";
const is_user_active = true;

function get_user_by_id(id: string) {
  return null;
}
```

#### Interfaces y Types
```typescript
// ✅ Correcto
interface User {
  id: string;
  firstName: string;
  lastName: string;
  email: string;
  isActive: boolean;
  createdAt: string;
  updatedAt: string;
}

type UserStatus = "active" | "inactive" | "pending";

// ❌ Incorrecto
interface user {
  id: string;
  first_name: string;
  last_name: string;
  email: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}
```

#### Componentes React
```typescript
// ✅ Correcto
function UserProfile({ userId }: { userId: string }) {
  return <div>User Profile</div>;
}

function OrderManagement() {
  return <div>Order Management</div>;
}

// ❌ Incorrecto
function user_profile({ user_id }: { user_id: string }) {
  return <div>User Profile</div>;
}

function orderManagement() {
  return <div>Order Management</div>;
}
```

#### Archivos de Componentes
```typescript
// ✅ Correcto
UserProfile.tsx
OrderManagement.tsx
EmailNotification.tsx
DatabaseConfig.tsx

// ❌ Incorrecto
user_profile.tsx
orderManagement.tsx
email-notification.tsx
database_config.tsx
```

---

## 🔄 Tabla de Conversiones Automáticas

### De Base de Datos a Frontend

| Base de Datos | Frontend | Conversión |
|---------------|----------|------------|
| `user_id` | `userId` | snake_case → camelCase |
| `first_name` | `firstName` | snake_case → camelCase |
| `is_active` | `isActive` | snake_case → camelCase |
| `created_at` | `createdAt` | snake_case → camelCase |

### De Frontend a API

| Frontend | API | Conversión |
|----------|-----|------------|
| `userId` | `user-id` | camelCase → kebab-case |
| `firstName` | `first-name` | camelCase → kebab-case |
| `isActive` | `is-active` | camelCase → kebab-case |
| `createdAt` | `created-at` | camelCase → kebab-case |

### De API a Base de Datos

| API | Base de Datos | Conversión |
|-----|---------------|------------|
| `user-id` | `user_id` | kebab-case → snake_case |
| `first-name` | `first_name` | kebab-case → snake_case |
| `is-active` | `is_active` | kebab-case → snake_case |
| `created-at` | `created_at` | kebab-case → snake_case |

---

## 📋 Checklist de Convenciones

### ✅ Base de Datos
- [ ] Tablas en `snake_case` singular
- [ ] Campos en `snake_case`
- [ ] Índices con prefijo `idx_`
- [ ] Constraints con prefijo `fk_`, `uk_`, `ck_`

### ✅ Backend Python
- [ ] Archivos en `snake_case`
- [ ] Clases en `PascalCase`
- [ ] Funciones en `snake_case`
- [ ] Variables en `snake_case`
- [ ] Constantes en `UPPER_SNAKE_CASE`

### ✅ API Endpoints
- [ ] Rutas en `kebab-case` plural
- [ ] Parámetros en `kebab-case`
- [ ] Headers en `kebab-case`

### ✅ Frontend TypeScript
- [ ] Variables en `camelCase`
- [ ] Funciones en `camelCase`
- [ ] Componentes en `PascalCase`
- [ ] Interfaces en `PascalCase`
- [ ] Archivos en `PascalCase.tsx`

---

## 🛠️ Herramientas de Conversión

### Script de Conversión Automática

```python
def convert_snake_to_camel(snake_str):
    """Convierte snake_case a camelCase"""
    components = snake_str.split('_')
    return components[0] + ''.join(x.capitalize() for x in components[1:])

def convert_camel_to_snake(camel_str):
    """Convierte camelCase a snake_case"""
    import re
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', camel_str)
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

def convert_to_kebab_case(snake_str):
    """Convierte snake_case a kebab-case"""
    return snake_str.replace('_', '-')
```

### Uso en el Proyecto

```python
# En el generador de tipos
def generate_typescript_interface(entity):
    fields = []
    for field in entity['fields']:
        camel_name = convert_snake_to_camel(field['name'])
        fields.append(f"  {camel_name}: {field['type']};")
    return f"interface {entity['name']} {{\n" + "\n".join(fields) + "\n}"
```

---

## 🚨 Errores Comunes

### ❌ Error 1: Mezclar Convenciones
```python
# ❌ Incorrecto - Mezcla snake_case y camelCase
def getUserById(user_id: str):
    user_email = getEmailById(user_id)
    return user_email
```

### ❌ Error 2: Inconsistencia en APIs
```python
# ❌ Incorrecto - Mezcla kebab-case y snake_case
/api/v1/users
/api/v1/user_profiles
/api/v1/order-items
```

### ❌ Error 3: Componentes con Nombres Incorrectos
```typescript
// ❌ Incorrecto - Componente en camelCase
function userProfile() {
  return <div>Profile</div>;
}
```

---

## ✅ Ejemplos Correctos Completos

### Entidad User Completa

#### Base de Datos
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);
```

#### Backend Python
```python
class UserService:
    def get_user_by_id(self, user_id: str) -> User:
        pass
    
    def create_new_user(self, user_data: dict) -> User:
        pass
    
    def update_user_email(self, user_id: str, email: str) -> User:
        pass
```

#### API Endpoints
```python
@app.get("/api/v1/users/{user-id}")
def get_user(user_id: str):
    pass

@app.post("/api/v1/users")
def create_user(user_data: UserCreate):
    pass

@app.put("/api/v1/users/{user-id}")
def update_user(user_id: str, user_data: UserUpdate):
    pass
```

#### Frontend TypeScript
```typescript
interface User {
  id: string;
  firstName: string;
  lastName: string;
  email: string;
  isActive: boolean;
  createdAt: string;
  updatedAt: string;
}

function UserProfile({ userId }: { userId: string }) {
  const [user, setUser] = useState<User | null>(null);
  
  const getUserById = async (id: string) => {
    const response = await fetch(`/api/v1/users/${id}`);
    const userData = await response.json();
    setUser(userData);
  };
  
  return <div>User Profile</div>;
}
```

---

## 🎯 Próximos Pasos

1. **Memoriza** las convenciones de cada capa
2. **Usa** la tabla de conversiones automáticas
3. **Aplica** el checklist antes de cada desarrollo
4. **Valida** con los generadores automáticos

**¡Las convenciones correctas hacen que tu código sea profesional y mantenible!** 🎉
