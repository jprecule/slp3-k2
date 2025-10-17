"""
Middleware de autorización para SLP3-K2
Implementa restricciones por roles y empresa
"""

from fastapi import HTTPException, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional, Dict, Any
from jose import jwt, JWTError
import json

from ..dependencies import get_db
from ..core.permissions import role_manager, Permission
from ..domain.entities.user import User
from ..domain.entities.role import Role

security = HTTPBearer()

class AuthorizationError(HTTPException):
    """Excepción personalizada para errores de autorización"""
    def __init__(self, detail: str = "Acceso denegado"):
        super().__init__(status_code=403, detail=detail)

class CurrentUser:
    """Clase para manejar el usuario actual autenticado"""
    
    def __init__(self, user: User, role: Role):
        self.user = user
        self.role = role
        self.permissions = role_manager.get_role_permissions(role.slug)
    
    @property
    def company_id(self) -> str:
        return str(self.user.company_id)
    
    @property
    def role_slug(self) -> str:
        return self.role.slug
    
    def has_permission(self, permission: Permission) -> bool:
        """Verificar si el usuario tiene un permiso específico"""
        return role_manager.has_permission(self.role_slug, permission)
    
    def can_access_company(self, target_company_id: str) -> bool:
        """Verificar si el usuario puede acceder a datos de una empresa específica"""
        return role_manager.can_access_company_data(
            self.role_slug, 
            self.company_id, 
            target_company_id
        )
    
    def is_restricted_to_own_company(self) -> bool:
        """Verificar si el usuario está restringido a su propia empresa"""
        return role_manager.is_restricted_to_own_company(self.role_slug)
    
    def is_read_only(self) -> bool:
        """Verificar si el usuario tiene acceso de solo lectura"""
        return role_manager.is_read_only(self.role_slug)

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> CurrentUser:
    """Obtener el usuario actual autenticado"""
    
    try:
        # Decodificar el token JWT
        token = credentials.credentials
        from ..config import settings
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        
        user_id = payload.get("sub")
        if not user_id:
            raise AuthorizationError("Token inválido")
        
        # Obtener usuario de la base de datos
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise AuthorizationError("Usuario no encontrado")
        
        if not user.is_active:
            raise AuthorizationError("Usuario inactivo")
        
        # Obtener rol del usuario
        role = db.query(Role).filter(Role.id == user.role_id).first()
        if not role:
            raise AuthorizationError("Rol no encontrado")
        
        return CurrentUser(user, role)
        
    except JWTError as e:
        raise AuthorizationError(f"Token inválido: {str(e)}")
    except Exception as e:
        raise AuthorizationError(f"Error de autenticación: {str(e)}")

def require_permission(permission: Permission):
    """Decorador para requerir un permiso específico"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get('current_user')
            if not current_user:
                raise AuthorizationError("Usuario no autenticado")
            
            if not current_user.has_permission(permission):
                raise AuthorizationError(f"Permiso requerido: {permission.value}")
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def require_company_access():
    """Decorador para requerir acceso a datos de empresa específica"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get('current_user')
            if not current_user:
                raise AuthorizationError("Usuario no autenticado")
            
            # Obtener company_id del parámetro de la función
            company_id = kwargs.get('company_id')
            if not company_id:
                # Intentar obtener de los argumentos posicionales
                for arg in args:
                    if hasattr(arg, 'company_id'):
                        company_id = str(arg.company_id)
                        break
            
            if company_id and not current_user.can_access_company(company_id):
                raise AuthorizationError("Acceso denegado a datos de esta empresa")
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def require_sys_admin():
    """Decorador para requerir rol de administrador del sistema"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get('current_user')
            if not current_user:
                raise AuthorizationError("Usuario no autenticado")
            
            if current_user.role_slug != 'sys_admin':
                raise AuthorizationError("Se requiere rol de administrador del sistema")
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def require_company_admin():
    """Decorador para requerir rol de administrador de empresa o superior"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get('current_user')
            if not current_user:
                raise AuthorizationError("Usuario no autenticado")
            
            allowed_roles = ['sys_admin', 'company_admin']
            if current_user.role_slug not in allowed_roles:
                raise AuthorizationError("Se requiere rol de administrador de empresa o superior")
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

def require_write_access():
    """Decorador para requerir permisos de escritura"""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            current_user = kwargs.get('current_user')
            if not current_user:
                raise AuthorizationError("Usuario no autenticado")
            
            if current_user.is_read_only():
                raise AuthorizationError("Acceso de solo lectura")
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

class CompanyFilter:
    """Filtro para restringir datos por empresa"""
    
    @staticmethod
    def apply_company_filter(query, current_user: CurrentUser, model_class):
        """Aplicar filtro de empresa a una consulta"""
        
        # Si es sys_admin, no aplicar filtro (puede ver todo)
        if current_user.role_slug == 'sys_admin':
            return query
        
        # Para otros roles, filtrar por empresa del usuario
        if hasattr(model_class, 'company_id'):
            return query.filter(model_class.company_id == current_user.company_id)
        
        return query

def get_company_filtered_query(query, current_user: CurrentUser, model_class):
    """Obtener consulta filtrada por empresa"""
    return CompanyFilter.apply_company_filter(query, current_user, model_class)

# Dependencias comunes para endpoints
async def get_current_user_dependency(
    current_user: CurrentUser = Depends(get_current_user)
) -> CurrentUser:
    """Dependencia para obtener el usuario actual"""
    return current_user

async def require_sys_admin_dependency(
    current_user: CurrentUser = Depends(get_current_user)
) -> CurrentUser:
    """Dependencia que requiere rol de administrador del sistema"""
    if current_user.role_slug != 'sys_admin':
        raise AuthorizationError("Se requiere rol de administrador del sistema")
    return current_user

async def require_company_admin_dependency(
    current_user: CurrentUser = Depends(get_current_user)
) -> CurrentUser:
    """Dependencia que requiere rol de administrador de empresa o superior"""
    allowed_roles = ['sys_admin', 'company_admin']
    if current_user.role_slug not in allowed_roles:
        raise AuthorizationError("Se requiere rol de administrador de empresa o superior")
    return current_user

async def require_write_access_dependency(
    current_user: CurrentUser = Depends(get_current_user)
) -> CurrentUser:
    """Dependencia que requiere permisos de escritura"""
    if current_user.is_read_only():
        raise AuthorizationError("Acceso de solo lectura")
    return current_user
