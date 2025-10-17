# 🔄 Patrón CRUD Estándar

## 🎯 Introducción

El patrón CRUD (Create, Read, Update, Delete) es **fundamental** para cualquier entidad del sistema. Este documento define el patrón **completo y estándar** que debes seguir para cada entidad.

**❌ CRUD incompleto = Sistema parcialmente funcional**
**✅ CRUD completo = Sistema robusto y profesional**

---

## 📋 Estructura del Patrón CRUD

### Para Cada Entidad Necesitas:

1. **Backend**:
   - Entidad SQLAlchemy
   - Schemas Pydantic (Create, Update, Response)
   - Servicio con métodos estándar
   - Endpoints REST completos

2. **Frontend**:
   - Types TypeScript
   - Store/State de gestión
   - Componentes UI (List, Detail, Create, Update)
   - Páginas completas

3. **Validaciones**:
   - Backend: Validaciones de negocio
   - Frontend: Validaciones de UX
   - Ambas deben ser idénticas

---

## 🗄️ Backend: Entidad SQLAlchemy

### Template Estándar

```python
from sqlalchemy import Column, String, Boolean, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
import uuid

class EntityName(Base):
    __tablename__ = "entity_names"
    
    # Campo ID obligatorio
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Campos específicos de la entidad
    name = Column(String(255), nullable=False)
    description = Column(String(500), nullable=True)
    
    # Campos de auditoría obligatorios
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relaciones (si aplica)
    # relationships = relationship("RelatedEntity", back_populates="entity_name")
```

### Ejemplo: Entidad User

```python
from sqlalchemy import Column, String, Boolean, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
import uuid

class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

---

## 📝 Backend: Schemas Pydantic

### Template Estándar

```python
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime
import uuid

# Schema para crear
class EntityNameCreate(BaseModel):
    name: str
    description: Optional[str] = None
    
    @validator('name')
    def validate_name(cls, v):
        if len(v) < 1:
            raise ValueError('Name must be at least 1 character')
        if len(v) > 255:
            raise ValueError('Name must be less than 255 characters')
        return v

# Schema para actualizar
class EntityNameUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    
    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if len(v) < 1:
                raise ValueError('Name must be at least 1 character')
            if len(v) > 255:
                raise ValueError('Name must be less than 255 characters')
        return v

# Schema para respuesta
class EntityNameResponse(BaseModel):
    id: uuid.UUID
    name: str
    description: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

# Schema para lista
class EntityNameListResponse(BaseModel):
    items: list[EntityNameResponse]
    total: int
    page: int
    limit: int
```

### Ejemplo: Schemas User

```python
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime
import uuid

class UserCreate(BaseModel):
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

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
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

class UserResponse(BaseModel):
    id: uuid.UUID
    username: str
    email: str
    first_name: str
    last_name: str
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class UserListResponse(BaseModel):
    items: list[UserResponse]
    total: int
    page: int
    limit: int
```

---

## 🔧 Backend: Servicio

### Template Estándar

```python
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_
from ..domain.entities.entity_name import EntityName
from ..schemas.entity_name.schemas import EntityNameCreate, EntityNameUpdate
import uuid

class EntityNameService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, entity_id: uuid.UUID) -> Optional[EntityName]:
        """Obtener entidad por ID"""
        return self.db.query(EntityName).filter(
            and_(EntityName.id == entity_id, EntityName.is_active == True)
        ).first()
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[EntityName]:
        """Obtener todas las entidades activas"""
        return self.db.query(EntityName).filter(
            EntityName.is_active == True
        ).offset(skip).limit(limit).all()
    
    def get_total_count(self) -> int:
        """Obtener conteo total de entidades activas"""
        return self.db.query(EntityName).filter(
            EntityName.is_active == True
        ).count()
    
    def create(self, entity_data: EntityNameCreate) -> EntityName:
        """Crear nueva entidad"""
        db_entity = EntityName(**entity_data.dict())
        self.db.add(db_entity)
        self.db.commit()
        self.db.refresh(db_entity)
        return db_entity
    
    def update(self, entity_id: uuid.UUID, entity_data: EntityNameUpdate) -> Optional[EntityName]:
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
    
    def hard_delete(self, entity_id: uuid.UUID) -> bool:
        """Eliminar entidad físicamente (solo para casos especiales)"""
        db_entity = self.get_by_id(entity_id)
        if not db_entity:
            return False
        
        self.db.delete(db_entity)
        self.db.commit()
        return True
```

### Ejemplo: Servicio User

```python
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_
from ..domain.entities.user import User
from ..schemas.users.schemas import UserCreate, UserUpdate
import uuid
import bcrypt

class UserService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        """Obtener usuario por ID"""
        return self.db.query(User).filter(
            and_(User.id == user_id, User.is_active == True)
        ).first()
    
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
    
    def get_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Obtener todos los usuarios activos"""
        return self.db.query(User).filter(
            User.is_active == True
        ).offset(skip).limit(limit).all()
    
    def get_total_count(self) -> int:
        """Obtener conteo total de usuarios activos"""
        return self.db.query(User).filter(
            User.is_active == True
        ).count()
    
    def create(self, user_data: UserCreate) -> User:
        """Crear nuevo usuario"""
        # Hash de la contraseña
        password_hash = bcrypt.hashpw(
            user_data.password.encode('utf-8'), 
            bcrypt.gensalt()
        ).decode('utf-8')
        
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
            password_hash = bcrypt.hashpw(
                update_data['password'].encode('utf-8'), 
                bcrypt.gensalt()
            ).decode('utf-8')
            update_data['password_hash'] = password_hash
            del update_data['password']
        
        for field, value in update_data.items():
            setattr(db_user, field, value)
        
        # Actualizar timestamp
        from datetime import datetime
        db_user.updated_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def delete(self, user_id: uuid.UUID) -> bool:
        """Eliminar usuario (soft delete)"""
        db_user = self.get_by_id(user_id)
        if not db_user:
            return False
        
        db_user.is_active = False
        from datetime import datetime
        db_user.updated_at = datetime.utcnow()
        
        self.db.commit()
        return True
    
    def verify_password(self, user: User, password: str) -> bool:
        """Verificar contraseña"""
        return bcrypt.checkpw(
            password.encode('utf-8'), 
            user.password_hash.encode('utf-8')
        )
```

---

## 🌐 Backend: Endpoints REST

### Template Estándar

```python
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
import uuid

from ...infrastructure.database.config import get_db
from ...schemas.entity_name.schemas import (
    EntityNameCreate, EntityNameUpdate, EntityNameResponse, EntityNameListResponse
)
from ...services.entity_name.service import EntityNameService

router = APIRouter()

@router.get("/", response_model=EntityNameListResponse)
def get_entities(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, ge=1, le=1000, description="Número máximo de registros"),
    db: Session = Depends(get_db)
):
    """Listar todas las entidades"""
    service = EntityNameService(db)
    entities = service.get_all(skip=skip, limit=limit)
    total = service.get_total_count()
    
    return EntityNameListResponse(
        items=entities,
        total=total,
        page=skip // limit + 1,
        limit=limit
    )

@router.get("/{entity_id}", response_model=EntityNameResponse)
def get_entity(
    entity_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    """Obtener entidad por ID"""
    service = EntityNameService(db)
    entity = service.get_by_id(entity_id)
    
    if not entity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Entity with id {entity_id} not found"
        )
    
    return entity

@router.post("/", response_model=EntityNameResponse, status_code=status.HTTP_201_CREATED)
def create_entity(
    entity_data: EntityNameCreate,
    db: Session = Depends(get_db)
):
    """Crear nueva entidad"""
    service = EntityNameService(db)
    
    try:
        entity = service.create(entity_data)
        return entity
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error creating entity: {str(e)}"
        )

@router.put("/{entity_id}", response_model=EntityNameResponse)
def update_entity(
    entity_id: uuid.UUID,
    entity_data: EntityNameUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar entidad existente"""
    service = EntityNameService(db)
    entity = service.update(entity_id, entity_data)
    
    if not entity:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Entity with id {entity_id} not found"
        )
    
    return entity

@router.delete("/{entity_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_entity(
    entity_id: uuid.UUID,
    db: Session = Depends(get_db)
):
    """Eliminar entidad (soft delete)"""
    service = EntityNameService(db)
    success = service.delete(entity_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Entity with id {entity_id} not found"
        )
```

### Ejemplo: Endpoints User

```python
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
import uuid

from ...infrastructure.database.config import get_db
from ...schemas.users.schemas import (
    UserCreate, UserUpdate, UserResponse, UserListResponse
)
from ...services.users.service import UserService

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
    
    # Verificar si el email ya existe
    existing_user = service.get_by_email(user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Verificar si el username ya existe
    existing_username = service.get_by_username(user_data.username)
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    try:
        user = service.create(user_data)
        return user
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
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
    
    # Verificar si el email ya existe (si se está actualizando)
    if user_data.email:
        existing_user = service.get_by_email(user_data.email)
        if existing_user and existing_user.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
    
    # Verificar si el username ya existe (si se está actualizando)
    if user_data.username:
        existing_username = service.get_by_username(user_data.username)
        if existing_username and existing_username.id != user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already taken"
            )
    
    user = service.update(user_id, user_data)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    return user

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

---

## ⚛️ Frontend: Types TypeScript

### Template Estándar

```typescript
export interface EntityName {
  id: string;
  name: string;
  description?: string;
  isActive: boolean;
  createdAt: string;
  updatedAt?: string;
}

export interface EntityNameCreate {
  name: string;
  description?: string;
}

export interface EntityNameUpdate {
  name?: string;
  description?: string;
  isActive?: boolean;
}

export interface EntityNameListResponse {
  items: EntityName[];
  total: number;
  page: number;
  limit: number;
}

export interface EntityNameFilters {
  name?: string;
  isActive?: boolean;
}
```

### Ejemplo: Types User

```typescript
export interface User {
  id: string;
  username: string;
  email: string;
  firstName: string;
  lastName: string;
  isActive: boolean;
  createdAt: string;
  updatedAt?: string;
}

export interface UserCreate {
  username: string;
  email: string;
  password: string;
  firstName: string;
  lastName: string;
}

export interface UserUpdate {
  username?: string;
  email?: string;
  password?: string;
  firstName?: string;
  lastName?: string;
  isActive?: boolean;
}

export interface UserListResponse {
  items: User[];
  total: number;
  page: number;
  limit: number;
}

export interface UserFilters {
  username?: string;
  email?: string;
  isActive?: boolean;
}
```

---

## 🔄 Frontend: Store/State

### Template Estándar

```typescript
import { create } from 'zustand';
import { EntityName, EntityNameCreate, EntityNameUpdate, EntityNameFilters } from '../types/entityName';

interface EntityNameStore {
  // Estado
  entities: EntityName[];
  currentEntity: EntityName | null;
  loading: boolean;
  error: string | null;
  filters: EntityNameFilters;
  pagination: {
    page: number;
    limit: number;
    total: number;
  };
  
  // Acciones
  fetchEntities: () => Promise<void>;
  fetchEntityById: (id: string) => Promise<void>;
  createEntity: (data: EntityNameCreate) => Promise<void>;
  updateEntity: (id: string, data: EntityNameUpdate) => Promise<void>;
  deleteEntity: (id: string) => Promise<void>;
  setFilters: (filters: EntityNameFilters) => void;
  setPagination: (page: number, limit: number) => void;
  clearError: () => void;
}

export const useEntityNameStore = create<EntityNameStore>((set, get) => ({
  // Estado inicial
  entities: [],
  currentEntity: null,
  loading: false,
  error: null,
  filters: {},
  pagination: {
    page: 1,
    limit: 10,
    total: 0
  },
  
  // Acciones
  fetchEntities: async () => {
    set({ loading: true, error: null });
    try {
      const { pagination, filters } = get();
      const params = new URLSearchParams({
        page: pagination.page.toString(),
        limit: pagination.limit.toString(),
        ...filters
      });
      
      const response = await fetch(`/api/v1/entity-names?${params}`);
      if (!response.ok) throw new Error('Failed to fetch entities');
      
      const data = await response.json();
      set({
        entities: data.items,
        pagination: {
          ...pagination,
          total: data.total
        },
        loading: false
      });
    } catch (error) {
      set({ error: error.message, loading: false });
    }
  },
  
  fetchEntityById: async (id: string) => {
    set({ loading: true, error: null });
    try {
      const response = await fetch(`/api/v1/entity-names/${id}`);
      if (!response.ok) throw new Error('Failed to fetch entity');
      
      const entity = await response.json();
      set({ currentEntity: entity, loading: false });
    } catch (error) {
      set({ error: error.message, loading: false });
    }
  },
  
  createEntity: async (data: EntityNameCreate) => {
    set({ loading: true, error: null });
    try {
      const response = await fetch('/api/v1/entity-names', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });
      
      if (!response.ok) throw new Error('Failed to create entity');
      
      const newEntity = await response.json();
      set(state => ({
        entities: [...state.entities, newEntity],
        loading: false
      }));
    } catch (error) {
      set({ error: error.message, loading: false });
    }
  },
  
  updateEntity: async (id: string, data: EntityNameUpdate) => {
    set({ loading: true, error: null });
    try {
      const response = await fetch(`/api/v1/entity-names/${id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });
      
      if (!response.ok) throw new Error('Failed to update entity');
      
      const updatedEntity = await response.json();
      set(state => ({
        entities: state.entities.map(entity => 
          entity.id === id ? updatedEntity : entity
        ),
        currentEntity: state.currentEntity?.id === id ? updatedEntity : state.currentEntity,
        loading: false
      }));
    } catch (error) {
      set({ error: error.message, loading: false });
    }
  },
  
  deleteEntity: async (id: string) => {
    set({ loading: true, error: null });
    try {
      const response = await fetch(`/api/v1/entity-names/${id}`, {
        method: 'DELETE'
      });
      
      if (!response.ok) throw new Error('Failed to delete entity');
      
      set(state => ({
        entities: state.entities.filter(entity => entity.id !== id),
        currentEntity: state.currentEntity?.id === id ? null : state.currentEntity,
        loading: false
      }));
    } catch (error) {
      set({ error: error.message, loading: false });
    }
  },
  
  setFilters: (filters: EntityNameFilters) => {
    set({ filters, pagination: { ...get().pagination, page: 1 } });
  },
  
  setPagination: (page: number, limit: number) => {
    set({ pagination: { ...get().pagination, page, limit } });
  },
  
  clearError: () => {
    set({ error: null });
  }
}));
```

---

## 🎨 Frontend: Componentes UI

### Template: Lista de Entidades

```typescript
import React, { useEffect } from 'react';
import { useEntityNameStore } from '../stores/entityNameStore';
import { EntityNameFilters } from '../types/entityName';

export function EntityNameList() {
  const {
    entities,
    loading,
    error,
    filters,
    pagination,
    fetchEntities,
    setFilters,
    setPagination,
    clearError
  } = useEntityNameStore();
  
  useEffect(() => {
    fetchEntities();
  }, [filters, pagination.page, pagination.limit]);
  
  const handleFilterChange = (newFilters: EntityNameFilters) => {
    setFilters(newFilters);
  };
  
  const handlePageChange = (page: number) => {
    setPagination(page, pagination.limit);
  };
  
  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error}</div>;
  
  return (
    <div>
      <h2>Entity Names</h2>
      
      {/* Filtros */}
      <div className="filters">
        <input
          type="text"
          placeholder="Search by name"
          value={filters.name || ''}
          onChange={(e) => handleFilterChange({ ...filters, name: e.target.value })}
        />
        <select
          value={filters.isActive?.toString() || ''}
          onChange={(e) => handleFilterChange({ 
            ...filters, 
            isActive: e.target.value ? e.target.value === 'true' : undefined 
          })}
        >
          <option value="">All</option>
          <option value="true">Active</option>
          <option value="false">Inactive</option>
        </select>
      </div>
      
      {/* Tabla */}
      <table>
        <thead>
          <tr>
            <th>Name</th>
            <th>Description</th>
            <th>Status</th>
            <th>Created</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {entities.map(entity => (
            <tr key={entity.id}>
              <td>{entity.name}</td>
              <td>{entity.description}</td>
              <td>{entity.isActive ? 'Active' : 'Inactive'}</td>
              <td>{new Date(entity.createdAt).toLocaleDateString()}</td>
              <td>
                <button onClick={() => {/* Navigate to detail */}}>View</button>
                <button onClick={() => {/* Navigate to edit */}}>Edit</button>
                <button onClick={() => {/* Delete */}}>Delete</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      
      {/* Paginación */}
      <div className="pagination">
        <button 
          disabled={pagination.page === 1}
          onClick={() => handlePageChange(pagination.page - 1)}
        >
          Previous
        </button>
        <span>Page {pagination.page} of {Math.ceil(pagination.total / pagination.limit)}</span>
        <button 
          disabled={pagination.page >= Math.ceil(pagination.total / pagination.limit)}
          onClick={() => handlePageChange(pagination.page + 1)}
        >
          Next
        </button>
      </div>
    </div>
  );
}
```

---

## 📋 Checklist CRUD Completo

### ✅ Backend
- [ ] Entidad SQLAlchemy creada
- [ ] Schemas Pydantic (Create, Update, Response)
- [ ] Servicio con métodos estándar
- [ ] Endpoints REST completos
- [ ] Validaciones de negocio
- [ ] Manejo de errores
- [ ] Tests unitarios

### ✅ Frontend
- [ ] Types TypeScript definidos
- [ ] Store/State implementado
- [ ] Componente de lista
- [ ] Componente de detalle
- [ ] Componente de creación
- [ ] Componente de edición
- [ ] Validaciones de UX
- [ ] Manejo de errores

### ✅ Integración
- [ ] Conexión Frontend-Backend
- [ ] Validaciones duplicadas
- [ ] Manejo de estados de carga
- [ ] Notificaciones de éxito/error
- [ ] Tests end-to-end

---

## 🎯 Próximos Pasos

1. **Copia** los templates para tu entidad
2. **Personaliza** según tus necesidades específicas
3. **Implementa** en el orden: Backend → Frontend → Integración
4. **Valida** que el CRUD completo funcione

**¡El patrón CRUD estándar garantiza funcionalidad completa y profesional!** 🎉
