"""
Excepciones personalizadas para SLP3-K2
"""

class SLP3Exception(Exception):
    """Excepción base para SLP3-K2"""
    pass

class NotFoundError(SLP3Exception):
    """Recurso no encontrado"""
    pass

class ValidationError(SLP3Exception):
    """Error de validación"""
    pass

class AuthenticationError(SLP3Exception):
    """Error de autenticación"""
    pass

class AuthorizationError(SLP3Exception):
    """Error de autorización"""
    pass

class BusinessLogicError(SLP3Exception):
    """Error de lógica de negocio"""
    pass
