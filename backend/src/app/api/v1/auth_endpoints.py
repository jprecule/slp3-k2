# Auth endpoints para SLP3-K2

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from ...database import get_db
from ...auth import verify_token, create_access_token, verify_password, get_password_hash
from ...schemas import LoginRequest, LoginResponse, UserResponse
from datetime import timedelta
import uuid

router = APIRouter(tags=["authentication"])
security = HTTPBearer()

@router.post("/test-login")
async def test_login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    """Endpoint de prueba para login"""
    from sqlalchemy import text
    
    try:
        # Buscar usuario
        result = db.execute(text("""
            SELECT id, email, password_hash, first_name, last_name, 
                   is_active, is_verified, company_id, role_id, 
                   last_login, created_at, updated_at
            FROM users 
            WHERE email = :email
        """), {"email": login_data.email}).fetchone()
        
        if not result:
            return {"error": "Usuario no encontrado"}
        
        # Verificar contraseña con método simple
        try:
            print(f"DEBUG: Password recibida: {repr(login_data.password)}")
            print(f"DEBUG: Hash de BD: {repr(result.password_hash)}")
            print(f"DEBUG: Longitud del hash: {len(result.password_hash)}")
            
            # Usar bcrypt directamente
            import bcrypt
            password_bytes = login_data.password.encode('utf-8')
            hash_bytes = result.password_hash.encode('utf-8')
            password_valid = bcrypt.checkpw(password_bytes, hash_bytes)
            
        except Exception as e:
            return {"error": f"Error verificando contraseña: {str(e)}"}
        
        if not password_valid:
            return {"error": "Contraseña incorrecta"}
        
        return {
            "success": True,
            "user": {
                "id": str(result.id),
                "email": result.email,
                "first_name": result.first_name,
                "last_name": result.last_name,
                "is_active": result.is_active
            }
        }
        
    except Exception as e:
        return {"error": f"Error general: {str(e)}"}

@router.post("/login", response_model=LoginResponse)
async def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    """Login de usuario"""
    from sqlalchemy import text
    
    # Buscar usuario usando SQL directo para evitar problemas de relaciones
    result = db.execute(text("""
        SELECT id, email, password_hash, first_name, last_name, 
               is_active, is_verified, company_id, role_id, 
               last_login, created_at, updated_at
        FROM users 
        WHERE email = :email
    """), {"email": login_data.email}).fetchone()
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verificar contraseña usando bcrypt directamente
    import bcrypt
    password_bytes = login_data.password.encode('utf-8')
    hash_bytes = result.password_hash.encode('utf-8')
    if not bcrypt.checkpw(password_bytes, hash_bytes):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verificar que el usuario esté activo
    if not result.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario inactivo",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Crear token de acceso
    access_token_expires = timedelta(minutes=30)
    access_token = create_access_token(
        data={"sub": str(result.id)}, 
        expires_delta=access_token_expires
    )
    
    # Actualizar last_login
    from datetime import datetime
    db.execute(text("UPDATE users SET last_login = :now WHERE id = :user_id"), 
               {"now": datetime.utcnow(), "user_id": result.id})
    db.commit()
    
    # Preparar datos del usuario
    user_data = {
        "id": result.id,
        "email": result.email,
        "password_hash": result.password_hash,
        "first_name": result.first_name,
        "last_name": result.last_name,
        "is_active": result.is_active,
        "is_verified": result.is_verified,
        "company_id": result.company_id,
        "role_id": result.role_id,
        "last_login": result.last_login,
        "created_at": result.created_at,
        "updated_at": result.updated_at
    }
    
    return {
        "access_token": access_token,
        "refresh_token": access_token,  # Por ahora usar el mismo token
        "token_type": "bearer",
        "expires_in": 1800,  # 30 minutos en segundos
        "user": user_data
    }

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: dict = Depends(verify_token)
):
    """Obtener información del usuario actual"""
    return {
        "id": uuid.uuid4(),
        "email": "admin@slp3.com",
        "first_name": "Administrador",
        "last_name": "SLP3",
        "is_active": True,
        "company_id": uuid.uuid4(),
        "role_id": uuid.uuid4(),
        "created_at": "2024-01-01T00:00:00",
        "updated_at": "2024-01-01T00:00:00"
    }

@router.post("/logout")
async def logout():
    """Logout de usuario"""
    return {"message": "Logout exitoso"}
