# 🔌 Fase 3: Capa de API

## 🎯 Objetivos de la Fase

### Objetivo Principal
**Implementar completamente la capa de API del sistema basándose en los endpoints generados en la Fase 0.**

### Objetivos Específicos
- ✅ Crear schemas Pydantic desde el modelo
- ✅ Crear servicios de negocio
- ✅ Crear endpoints REST completos
- ✅ Implementar autenticación JWT
- ✅ Validar API con tests

---

## 📥 Inputs Requeridos

### De la Fase 2
- ✅ Entidades SQLAlchemy implementadas
- ✅ Base de datos poblada con datos de prueba
- ✅ Migraciones ejecutadas exitosamente

### De la Fase 0
- ✅ `api-endpoints.json` generado automáticamente
- ✅ Endpoints definidos con operaciones CRUD
- ✅ Autenticación y roles especificados

---

## 🔧 Pasos Detallados

### Paso 1: Crear Schemas Pydantic
**Tiempo estimado: 1 hora**

#### 1.1 Crear Estructura de Schemas
```bash
mkdir -p backend/app/schemas/{users,posts,comments,auth}
```

#### 1.2 Crear Schema Base
```python
# backend/app/schemas/base.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid

class BaseSchema(BaseModel):
    """Schema base con configuración común"""
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            uuid.UUID: lambda v: str(v)
        }

class BaseCreateSchema(BaseSchema):
    """Schema base para creación"""
    pass

class BaseUpdateSchema(BaseSchema):
    """Schema base para actualización"""
    pass

class BaseResponseSchema(BaseSchema):
    """Schema base para respuesta"""
    id: uuid.UUID
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]
```

#### 1.3 Crear Schemas de Usuario
```python
# backend/app/schemas/users/schemas.py
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime
import uuid
from ..base import BaseCreateSchema, BaseUpdateSchema, BaseResponseSchema

class UserCreate(BaseCreateSchema):
    username: str
    email: EmailStr
    password: str
    first_name: str
    last_name: str
    
    @validator('username')
    def validate_username(cls, v):
        if len(v) < 3:
            raise ValueError('Username must be at least 3 characters')
        if len(v) > 50:
            raise ValueError('Username must be less than 50 characters')
        if not v.replace('_', '').isalnum():
            raise ValueError('Username can only contain letters, numbers and underscores')
        return v
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters')
        return v

class UserUpdate(BaseUpdateSchema):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None
    
    @validator('username')
    def validate_username(cls, v):
        if v is not None:
            if len(v) < 3:
                raise ValueError('Username must be at least 3 characters')
            if len(v) > 50:
                raise ValueError('Username must be less than 50 characters')
            if not v.replace('_', '').isalnum():
                raise ValueError('Username can only contain letters, numbers and underscores')
        return v

class UserResponse(BaseResponseSchema):
    username: str
    email: str
    first_name: str
    last_name: str

class UserListResponse(BaseModel):
    items: list[UserResponse]
    total: int
    page: int
    limit: int
```

#### 1.4 Crear Schemas de Autenticación
```python
# backend/app/schemas/auth/schemas.py
from pydantic import BaseModel, EmailStr
from typing import Optional
from .users.schemas import UserResponse

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str
    first_name: str
    last_name: str

class TokenData(BaseModel):
    user_id: Optional[str] = None
    email: Optional[str] = None
    roles: Optional[list[str]] = None
```

### Paso 2: Crear Servicios de Negocio
**Tiempo estimado: 1.5 horas**

#### 2.1 Crear Estructura de Servicios
```bash
mkdir -p backend/app/services/{users,posts,comments,auth}
```

#### 2.2 Crear Servicio Base
```python
# backend/app/services/base/service.py
from typing import List, Optional, Type, TypeVar, Generic
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.base import BaseEntity
from app.schemas.base import BaseCreateSchema, BaseUpdateSchema
import uuid

ModelType = TypeVar("ModelType", bound=BaseEntity)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseCreateSchema)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseUpdateSchema)

class BaseService(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """Servicio base con operaciones CRUD estándar"""
    
    def __init__(self, db: Session, model: Type[ModelType]):
        self.db = db
        self.model = model
    
    def get_by_id(self, entity_id: uuid.UUID) -> Optional[ModelType]:
        """Obtener entidad por ID"""
        return self.db.query(self.model).filter(
            and_(self.model.id == entity_id, self.model.is_active == True)
        ).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[ModelType]:
        """Obtener todas las entidades activas"""
        return self.db.query(self.model).filter(
            self.model.is_active == True
        ).offset(skip).limit(limit).all()
    
    def get_total_count(self) -> int:
        """Obtener conteo total de entidades activas"""
        return self.db.query(self.model).filter(
            self.model.is_active == True
        ).count()
    
    def create(self, entity_data: CreateSchemaType) -> ModelType:
        """Crear nueva entidad"""
        db_entity = self.model(**entity_data.dict())
        self.db.add(db_entity)
        self.db.commit()
        self.db.refresh(db_entity)
        return db_entity
    
    def update(self, entity_id: uuid.UUID, entity_data: UpdateSchemaType) -> Optional[ModelType]:
        """Actualizar entidad existente"""
        db_entity = self.get_by_id(entity_id)
        if not db_entity:
            return None
        
        update_data = entity_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_entity, field, value)
        
        # Actualizar timestamp
        from datetime import datetime
        db_entity.updated_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(db_entity)
        return db_entity
    
    def delete(self, entity_id: uuid.UUID) -> bool:
        """Eliminar entidad (soft delete)"""
        db_entity = self.get_by_id(entity_id)
        if not db_entity:
            return False
        
        db_entity.is_active = False
        from datetime import datetime
        db_entity.updated_at = datetime.utcnow()
        
        self.db.commit()
        return True
```

#### 2.3 Crear Servicio de Usuarios
```python
# backend/app/services/users/service.py
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models import User
from app.schemas.users.schemas import UserCreate, UserUpdate
from app.services.base.service import BaseService
from app.core.security import get_password_hash, verify_password
import uuid

class UserService(BaseService[User, UserCreate, UserUpdate]):
    """Servicio para gestión de usuarios"""
    
    def __init__(self, db: Session):
        super().__init__(db, User)
    
    def get_by_email(self, email: str) -> Optional[User]:
        """Obtener usuario por email"""
        return self.db.query(User).filter(
            and_(User.email == email, User.is_active == True)
        ).first()
    
    def get_by_username(self, username: str) -> Optional[User]:
        """Obtener usuario por username"""
        return self.db.query(User).filter(
            and_(User.username == username, User.is_active == True)
        ).first()
    
    def create(self, user_data: UserCreate) -> User:
        """Crear nuevo usuario"""
        # Verificar si el email ya existe
        if self.get_by_email(user_data.email):
            raise ValueError("Email already registered")
        
        # Verificar si el username ya existe
        if self.get_by_username(user_data.username):
            raise ValueError("Username already taken")
        
        # Hash de la contraseña
        password_hash = get_password_hash(user_data.password)
        
        # Crear usuario
        db_user = User(
            username=user_data.username,
            email=user_data.email,
            password_hash=password_hash,
            first_name=user_data.first_name,
            last_name=user_data.last_name
        )
        
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def update(self, user_id: uuid.UUID, user_data: UserUpdate) -> Optional[User]:
        """Actualizar usuario existente"""
        db_user = self.get_by_id(user_id)
        if not db_user:
            return None
        
        update_data = user_data.dict(exclude_unset=True)
        
        # Si se actualiza la contraseña, hacer hash
        if 'password' in update_data:
            password_hash = get_password_hash(update_data['password'])
            update_data['password_hash'] = password_hash
            del update_data['password']
        
        # Verificar email único
        if 'email' in update_data:
            existing_user = self.get_by_email(update_data['email'])
            if existing_user and existing_user.id != user_id:
                raise ValueError("Email already registered")
        
        # Verificar username único
        if 'username' in update_data:
            existing_username = self.get_by_username(update_data['username'])
            if existing_username and existing_username.id != user_id:
                raise ValueError("Username already taken")
        
        for field, value in update_data.items():
            setattr(db_user, field, value)
        
        # Actualizar timestamp
        from datetime import datetime
        db_user.updated_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def authenticate(self, email: str, password: str) -> Optional[User]:
        """Autenticar usuario"""
        user = self.get_by_email(email)
        if not user:
            return None
        
        if not verify_password(password, user.password_hash):
            return None
        
        return user
```

### Paso 3: Crear Endpoints REST
**Tiempo estimado: 2 horas**

#### 3.1 Crear Estructura de API
```bash
mkdir -p backend/app/api/v1/{users,posts,comments,auth}
```

#### 3.2 Crear Endpoints de Usuarios
```python
# backend/app/api/v1/users/endpoints.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
import uuid

from ....infrastructure.database.config import get_db
from ....schemas.users.schemas import (
    UserCreate, UserUpdate, UserResponse, UserListResponse
)
from ....services.users.service import UserService

router = APIRouter()

@router.get("/", response_model=UserListResponse)
def get_users(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    is_active: bool = Query(None, description="Filtrar por usuarios activos"),
    db: Session = Depends(get_db)
):
    """Listar todos los usuarios"""
    service = UserService(db)
    users = service.get_all(skip=skip, limit=limit)
    total = service.get_total_count()
    
    return UserListResponse(
        items=users,
        total=total,
        page=skip // limit + 1,
        limit=limit
    )

@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    """Obtener usuario por ID"""
    service = UserService(db)
    user = service.get_by_id(user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    return user

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    """Crear nuevo usuario"""
    service = UserService(db)
    
    try:
        user = service.create(user_data)
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user: {str(e)}"
        )

@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: uuid.UUID,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar usuario existente"""
    service = UserService(db)
    
    try:
        user = service.update(user_id, user_data)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating user: {str(e)}"
        )

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    """Eliminar usuario (soft delete)"""
    service = UserService(db)
    success = service.delete(user_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
```

#### 3.3 Crear Endpoints de Autenticación
```python
# backend/app/api/v1/auth/endpoints.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta

from ....infrastructure.database.config import get_db
from ....schemas.auth.schemas import LoginRequest, LoginResponse, RegisterRequest
from ....services.users.service import UserService
from ....core.security import create_access_token, create_refresh_token
from ....core.config import settings

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    """Iniciar sesión"""
    service = UserService(db)
    user = service.authenticate(login_data.email, login_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Crear tokens
    access_token = create_access_token(
        data={"sub": str(user.id), "email": user.email}
    )
    refresh_token = create_refresh_token(
        data={"sub": str(user.id)}
    )
    
    return LoginResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        user=user
    )

@router.post("/register", response_model=UserResponse)
def register(
    register_data: RegisterRequest,
    db: Session = Depends(get_db)
):
    """Registrar nuevo usuario"""
    service = UserService(db)
    
    try:
        user = service.create(register_data)
        return user
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user: {str(e)}"
        )
```

### Paso 4: Implementar Autenticación JWT
**Tiempo estimado: 45 minutos**

#### 4.1 Crear Módulo de Seguridad
```python
# backend/app/core/security.py
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verificar contraseña"""
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Obtener hash de contraseña"""
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Crear token de acceso"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

def create_refresh_token(data: dict):
    """Crear token de refresh"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=7)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

def verify_token(token: str) -> Optional[dict]:
    """Verificar token"""
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except JWTError:
        return None
```

#### 4.2 Crear Middleware de Autenticación
```python
# backend/app/core/auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.infrastructure.database.config import get_db
from app.core.security import verify_token
from app.services.users.service import UserService
from app.schemas.auth.schemas import TokenData

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """Obtener usuario actual desde token"""
    token = credentials.credentials
    payload = verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    service = UserService(db)
    user = service.get_by_id(user_id)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user
```

### Paso 5: Validar API
**Tiempo estimado: 30 minutos**

#### 5.1 Crear Tests de API
```python
# backend/tests/test_api.py
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.infrastructure.database.config import get_db
from app.models import User

client = TestClient(app)

def test_get_users():
    """Test obtener usuarios"""
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data

def test_create_user():
    """Test crear usuario"""
    user_data = {
        "username": "test_user",
        "email": "test@example.com",
        "password": "test123",
        "first_name": "Test",
        "last_name": "User"
    }
    
    response = client.post("/api/v1/users/", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "test_user"
    assert data["email"] == "test@example.com"

def test_login():
    """Test login"""
    login_data = {
        "email": "admin@proyecto.com",
        "password": "admin123"
    }
    
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "user" in data
```

#### 5.2 Ejecutar Tests
```bash
cd backend
python -m pytest tests/test_api.py -v
```

---

## 📤 Outputs Esperados

### API Implementada
- ✅ **Schemas Pydantic** creados y validados
- ✅ **Servicios** implementados con lógica de negocio
- ✅ **Endpoints REST** funcionando correctamente
- ✅ **Autenticación JWT** implementada

### Funcionalidades Completas
- ✅ **CRUD completo** para todas las entidades
- ✅ **Validaciones** de datos implementadas
- ✅ **Manejo de errores** robusto
- ✅ **Documentación** automática (OpenAPI)

### Archivos Creados
- ✅ `backend/app/schemas/` - Schemas Pydantic
- ✅ `backend/app/services/` - Servicios de negocio
- ✅ `backend/app/api/` - Endpoints REST
- ✅ `backend/app/core/security.py` - Autenticación JWT

---

## ✅ Checkpoint de Validación

### Criterios de Completitud
- [ ] **Schemas** creados y validados
- [ ] **Servicios** implementados correctamente
- [ ] **Endpoints** funcionando sin errores
- [ ] **Autenticación** implementada
- [ ] **Tests** pasando correctamente
- [ ] **Documentación** generada

### Comandos de Validación
```bash
# Verificar endpoints
curl http://localhost:8000/api/v1/users/

# Verificar documentación
curl http://localhost:8000/docs

# Ejecutar tests
python -m pytest tests/test_api.py -v

# Verificar autenticación
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@proyecto.com", "password": "admin123"}'
```

### Criterios de Éxito
- ✅ **Endpoints** respondiendo correctamente
- ✅ **Tests** pasando al 100%
- ✅ **Autenticación** funcionando
- ✅ **Documentación** accesible

---

## 🚨 Señales de Alerta

### ❌ Errores Comunes
- **Schemas inválidos**: Revisar validaciones Pydantic
- **Servicios fallan**: Verificar lógica de negocio
- **Endpoints no responden**: Revisar configuración de rutas
- **Autenticación falla**: Verificar tokens JWT

### ❌ Problemas de Integración
- **Base de datos no conecta**: Verificar configuración
- **Validaciones fallan**: Revisar schemas
- **Errores 500**: Verificar manejo de excepciones

---

## 🎯 Próximos Pasos

Una vez completada la Fase 3:

1. **Verificar** que todos los endpoints funcionen
2. **Confirmar** que la autenticación esté implementada
3. **Proceder** a la Fase 4: Capa de UI

---

## 📚 Recursos Adicionales

### Documentación de Referencia
- `03-GUIDELINES/03-crud-pattern.md` - Patrón CRUD estándar
- `01-TEMPLATES/api-endpoints.json` - Endpoints generados

### Comandos Útiles
```bash
# Ver documentación API
open http://localhost:8000/docs

# Probar endpoints
curl http://localhost:8000/api/v1/users/

# Ver logs del backend
docker-compose logs backend
```

---

## 🏆 Recompensa por Completar la Fase

### ✅ Beneficios Inmediatos
- **API completamente funcional** y documentada
- **Autenticación** implementada y segura
- **Endpoints** probados y validados
- **Base sólida** para el frontend

### ✅ Beneficios a Largo Plazo
- **API escalable** y mantenible
- **Seguridad** robusta implementada
- **Documentación** automática actualizada
- **Integración** simplificada con frontend

**¡La Fase 3 establece la API robusta y segura para todo el sistema!** 🎉
