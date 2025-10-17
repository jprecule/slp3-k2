# 🗄️ Fase 2: Capa de Datos

## 🎯 Objetivos de la Fase

### Objetivo Principal
**Implementar completamente la capa de datos del sistema basándose en el modelo definido en la Fase 0.**

### Objetivos Específicos
- ✅ Crear entidades SQLAlchemy desde el modelo
- ✅ Crear migraciones Alembic
- ✅ Validar modelos y relaciones
- ✅ Crear datos de prueba (seeds)
- ✅ Verificar integridad de datos

---

## 📥 Inputs Requeridos

### De la Fase 1
- ✅ Infraestructura Docker funcionando
- ✅ Base de datos PostgreSQL conectada
- ✅ Backend FastAPI configurado

### De la Fase 0
- ✅ `data-model.json` completo y validado
- ✅ Entidades definidas con campos y relaciones
- ✅ Índices y constraints especificados

---

## 🔧 Pasos Detallados

### Paso 1: Crear Entidades SQLAlchemy
**Tiempo estimado: 1 hora**

#### 1.1 Crear Estructura de Entidades
```bash
mkdir -p backend/app/models
```

#### 1.2 Crear Base de Entidades
```python
# backend/app/models/base.py
from sqlalchemy import Column, DateTime, Boolean, func
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.db.database import Base

class BaseEntity(Base):
    """Entidad base con campos comunes"""
    __abstract__ = True
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

#### 1.3 Crear Entidades desde Modelo
Para cada entidad en `data-model.json`:

```python
# backend/app/models/user.py
from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import relationship
from .base import BaseEntity

class User(BaseEntity):
    __tablename__ = "users"
    
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    
    # Relaciones
    posts = relationship("Post", back_populates="author")
    comments = relationship("Comment", back_populates="author")
```

#### 1.4 Crear __init__.py
```python
# backend/app/models/__init__.py
from .base import BaseEntity
from .user import User
from .post import Post
from .comment import Comment

__all__ = ["BaseEntity", "User", "Post", "Comment"]
```

### Paso 2: Configurar Alembic
**Tiempo estimado: 30 minutos**

#### 2.1 Inicializar Alembic
```bash
cd backend
alembic init alembic
```

#### 2.2 Configurar alembic.ini
```ini
# alembic.ini
[alembic]
script_location = alembic
prepend_sys_path = .
version_path_separator = os
sqlalchemy.url = postgresql://proyecto_user:proyecto_password@localhost:5432/proyecto_db
```

#### 2.3 Configurar env.py
```python
# alembic/env.py
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import os
import sys

# Agregar el directorio del proyecto al path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.models import Base
from app.core.config import settings

# Configurar URL de base de datos
config = context.config
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Importar todos los modelos
from app.models import *

target_metadata = Base.metadata

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

### Paso 3: Crear Migraciones
**Tiempo estimado: 30 minutos**

#### 3.1 Generar Migración Inicial
```bash
cd backend
alembic revision --autogenerate -m "Initial migration"
```

#### 3.2 Revisar Migración Generada
```python
# alembic/versions/001_initial_migration.py
"""Initial migration

Revision ID: 001
Revises: 
Create Date: 2024-01-01 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers
revision = '001'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    # Crear tablas
    op.create_table('users',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('username', sa.String(length=50), nullable=False),
        sa.Column('email', sa.String(length=255), nullable=False),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('first_name', sa.String(length=100), nullable=False),
        sa.Column('last_name', sa.String(length=100), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Crear índices
    op.create_index('idx_users_email', 'users', ['email'], unique=True)
    op.create_index('idx_users_username', 'users', ['username'], unique=True)
    
    # Crear constraints
    op.create_check_constraint('ck_users_email_format', 'users', "email ~ '^[^@]+@[^@]+\\.[^@]+$'")

def downgrade() -> None:
    # Eliminar tablas
    op.drop_table('users')
```

#### 3.3 Ejecutar Migración
```bash
cd backend
alembic upgrade head
```

### Paso 4: Crear Datos de Prueba
**Tiempo estimado: 45 minutos**

#### 4.1 Crear Script de Seeds
```python
# backend/app/db/seeds.py
from sqlalchemy.orm import Session
from app.models import User, Post, Comment
from app.core.security import get_password_hash
import uuid

def seed_users(db: Session):
    """Crear usuarios de prueba"""
    users_data = [
        {
            "username": "admin",
            "email": "admin@proyecto.com",
            "password": "admin123",
            "first_name": "Administrador",
            "last_name": "Sistema"
        },
        {
            "username": "usuario1",
            "email": "usuario1@proyecto.com",
            "password": "usuario123",
            "first_name": "Usuario",
            "last_name": "Uno"
        }
    ]
    
    for user_data in users_data:
        # Verificar si el usuario ya existe
        existing_user = db.query(User).filter(User.email == user_data["email"]).first()
        if existing_user:
            continue
        
        # Crear usuario
        user = User(
            username=user_data["username"],
            email=user_data["email"],
            password_hash=get_password_hash(user_data["password"]),
            first_name=user_data["first_name"],
            last_name=user_data["last_name"]
        )
        
        db.add(user)
    
    db.commit()
    print("✅ Usuarios creados")

def seed_posts(db: Session):
    """Crear posts de prueba"""
    # Obtener usuario admin
    admin = db.query(User).filter(User.username == "admin").first()
    if not admin:
        print("❌ Usuario admin no encontrado")
        return
    
    posts_data = [
        {
            "title": "Bienvenido al Proyecto",
            "slug": "bienvenido-al-proyecto",
            "content": "Este es el primer post del proyecto. Aquí puedes escribir sobre cualquier tema.",
            "excerpt": "Primer post del proyecto",
            "status": "published"
        },
        {
            "title": "Cómo Usar el Sistema",
            "slug": "como-usar-el-sistema",
            "content": "Guía completa sobre cómo usar el sistema paso a paso.",
            "excerpt": "Guía de uso del sistema",
            "status": "published"
        }
    ]
    
    for post_data in posts_data:
        # Verificar si el post ya existe
        existing_post = db.query(Post).filter(Post.slug == post_data["slug"]).first()
        if existing_post:
            continue
        
        # Crear post
        post = Post(
            title=post_data["title"],
            slug=post_data["slug"],
            content=post_data["content"],
            excerpt=post_data["excerpt"],
            status=post_data["status"],
            author_id=admin.id
        )
        
        db.add(post)
    
    db.commit()
    print("✅ Posts creados")

def seed_all(db: Session):
    """Ejecutar todos los seeds"""
    print("🌱 Iniciando seeds...")
    seed_users(db)
    seed_posts(db)
    print("✅ Seeds completados")

if __name__ == "__main__":
    from app.db.database import SessionLocal
    db = SessionLocal()
    try:
        seed_all(db)
    finally:
        db.close()
```

#### 4.2 Crear Comando de Seeds
```python
# backend/app/cli.py
import click
from app.db.database import SessionLocal
from app.db.seeds import seed_all

@click.command()
def seed():
    """Ejecutar seeds de la base de datos"""
    db = SessionLocal()
    try:
        seed_all(db)
        click.echo("✅ Seeds ejecutados exitosamente")
    except Exception as e:
        click.echo(f"❌ Error ejecutando seeds: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
```

#### 4.3 Ejecutar Seeds
```bash
cd backend
python app/cli.py seed
```

### Paso 5: Validar Modelos
**Tiempo estimado: 30 minutos**

#### 5.1 Crear Tests de Modelos
```python
# backend/tests/test_models.py
import pytest
from sqlalchemy.orm import Session
from app.models import User, Post, Comment
from app.db.database import SessionLocal

def test_user_creation():
    """Test crear usuario"""
    db = SessionLocal()
    try:
        user = User(
            username="test_user",
            email="test@example.com",
            password_hash="hashed_password",
            first_name="Test",
            last_name="User"
        )
        
        db.add(user)
        db.commit()
        db.refresh(user)
        
        assert user.id is not None
        assert user.username == "test_user"
        assert user.email == "test@example.com"
        assert user.is_active == True
        
    finally:
        db.close()

def test_user_relationships():
    """Test relaciones de usuario"""
    db = SessionLocal()
    try:
        # Crear usuario
        user = User(
            username="test_user",
            email="test@example.com",
            password_hash="hashed_password",
            first_name="Test",
            last_name="User"
        )
        
        db.add(user)
        db.commit()
        db.refresh(user)
        
        # Crear post
        post = Post(
            title="Test Post",
            slug="test-post",
            content="Test content",
            author_id=user.id
        )
        
        db.add(post)
        db.commit()
        db.refresh(post)
        
        # Verificar relación
        assert len(user.posts) == 1
        assert user.posts[0].title == "Test Post"
        assert post.author.username == "test_user"
        
    finally:
        db.close()
```

#### 5.2 Ejecutar Tests
```bash
cd backend
python -m pytest tests/test_models.py -v
```

### Paso 6: Verificar Integridad
**Tiempo estimado: 20 minutos**

#### 6.1 Verificar Tablas Creadas
```bash
# Conectar a base de datos
docker-compose exec postgres psql -U proyecto_user -d proyecto_db

# Verificar tablas
\dt

# Verificar estructura de tabla
\d users

# Verificar datos
SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM posts;
```

#### 6.2 Verificar Índices y Constraints
```sql
-- Verificar índices
SELECT indexname, indexdef FROM pg_indexes WHERE tablename = 'users';

-- Verificar constraints
SELECT conname, contype FROM pg_constraint WHERE conrelid = 'users'::regclass;
```

---

## 📤 Outputs Esperados

### Entidades Creadas
- ✅ **Entidades SQLAlchemy** implementadas
- ✅ **Relaciones** configuradas correctamente
- ✅ **Campos** con tipos y validaciones correctos
- ✅ **Índices** y constraints aplicados

### Base de Datos Poblada
- ✅ **Migraciones** ejecutadas exitosamente
- ✅ **Tablas** creadas con estructura correcta
- ✅ **Datos de prueba** insertados
- ✅ **Integridad** verificada

### Archivos Creados
- ✅ `backend/app/models/` - Entidades SQLAlchemy
- ✅ `backend/alembic/` - Migraciones
- ✅ `backend/app/db/seeds.py` - Datos de prueba
- ✅ `backend/tests/test_models.py` - Tests de modelos

---

## ✅ Checkpoint de Validación

### Criterios de Completitud
- [ ] **Entidades** creadas desde modelo de datos
- [ ] **Migraciones** ejecutadas sin errores
- [ ] **Datos de prueba** insertados
- [ ] **Tests** pasando correctamente
- [ ] **Integridad** de datos verificada
- [ ] **Relaciones** funcionando correctamente

### Comandos de Validación
```bash
# Verificar migraciones
alembic current
alembic history

# Verificar datos
python app/cli.py seed

# Ejecutar tests
python -m pytest tests/test_models.py -v

# Verificar base de datos
docker-compose exec postgres psql -U proyecto_user -d proyecto_db -c "SELECT COUNT(*) FROM users;"
```

### Criterios de Éxito
- ✅ **Migraciones** ejecutadas exitosamente
- ✅ **Tests** pasando al 100%
- ✅ **Datos** insertados correctamente
- ✅ **Relaciones** funcionando

---

## 🚨 Señales de Alerta

### ❌ Errores Comunes
- **Migraciones fallan**: Revisar modelos y configuración
- **Relaciones incorrectas**: Verificar foreign keys
- **Datos no se insertan**: Revisar seeds y validaciones
- **Tests fallan**: Verificar lógica de modelos

### ❌ Problemas de Integridad
- **Foreign keys rotas**: Verificar referencias
- **Datos duplicados**: Revisar constraints únicos
- **Relaciones incorrectas**: Verificar back_populates

---

## 🎯 Próximos Pasos

Una vez completada la Fase 2:

1. **Verificar** que todos los modelos funcionen correctamente
2. **Confirmar** que los datos estén insertados
3. **Proceder** a la Fase 3: Capa de API

---

## 📚 Recursos Adicionales

### Documentación de Referencia
- `03-GUIDELINES/03-crud-pattern.md` - Patrón CRUD estándar
- `01-TEMPLATES/data-model.json` - Modelo de datos

### Comandos Útiles
```bash
# Crear nueva migración
alembic revision --autogenerate -m "Descripción"

# Ejecutar migración
alembic upgrade head

# Revertir migración
alembic downgrade -1

# Ver estado actual
alembic current
```

---

## 🏆 Recompensa por Completar la Fase

### ✅ Beneficios Inmediatos
- **Base de datos** completamente funcional
- **Modelos** implementados correctamente
- **Datos de prueba** disponibles
- **Integridad** verificada

### ✅ Beneficios a Largo Plazo
- **Datos consistentes** en todo el sistema
- **Relaciones** funcionando correctamente
- **Escalabilidad** preparada
- **Mantenimiento** simplificado

**¡La Fase 2 establece la base de datos sólida para todo el sistema!** 🎉
