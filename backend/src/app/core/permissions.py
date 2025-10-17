"""
Sistema de autorización y permisos por roles para SLP3-K2
"""

from typing import Dict, List, Optional, Any
from enum import Enum
import json

class Permission(Enum):
    """Permisos disponibles en el sistema"""
    
    # Permisos globales (solo sys_admin)
    CREATE_USERS_ANY_COMPANY = "can_create_users_any_company"
    VIEW_ALL_COMPANIES = "can_view_all_companies"
    MANAGE_ALL_COMPANIES = "can_manage_all_companies"
    ACCESS_GLOBAL_METRICS = "can_access_global_metrics"
    MANAGE_SYSTEM_SETTINGS = "can_manage_system_settings"
    AUDIT_ALL_ACTIONS = "can_audit_all_actions"
    
    # Permisos de empresa
    CREATE_USERS_OWN_COMPANY = "can_create_users_own_company"
    MANAGE_OWN_COMPANY = "can_manage_own_company"
    VIEW_OWN_COMPANY_DATA = "can_view_own_company_data"
    MANAGE_COMPANY_USERS = "can_manage_company_users"
    MANAGE_COMPANY_CAMPAIGNS = "can_manage_company_campaigns"
    MANAGE_COMPANY_LANDINGS = "can_manage_company_landings"
    MANAGE_COMPANY_ASSETS = "can_manage_company_assets"
    VIEW_COMPANY_METRICS = "can_view_company_metrics"
    EXPORT_COMPANY_DATA = "can_export_company_data"
    
    # Permisos específicos
    MANAGE_EMAIL_TEMPLATES = "can_manage_email_templates"
    VIEW_LEADS = "can_view_leads"
    MANAGE_LEAD_STATUS = "can_manage_lead_status"
    MANAGE_LANDING_CONTENT = "can_manage_landing_content"
    MANAGE_FORM_FIELDS = "can_manage_form_fields"
    SEND_EMAILS_TO_LEADS = "can_send_emails_to_leads"
    TRACK_LEAD_INTERACTIONS = "can_track_lead_interactions"
    
    # Restricciones
    RESTRICTED_TO_OWN_COMPANY = "restricted_to_own_company"
    READ_ONLY_ACCESS = "read_only_access"

class RoleManager:
    """Gestor de roles y permisos"""
    
    def __init__(self):
        self.role_permissions = self._load_role_permissions()
    
    def _load_role_permissions(self) -> Dict[str, Dict[str, bool]]:
        """Cargar permisos de roles desde la base de datos"""
        # En una implementación real, esto vendría de la BD
        # Por ahora, definimos los permisos estáticamente
        return {
            'sys_admin': {
                Permission.CREATE_USERS_ANY_COMPANY.value: True,
                Permission.VIEW_ALL_COMPANIES.value: True,
                Permission.MANAGE_ALL_COMPANIES.value: True,
                Permission.ACCESS_GLOBAL_METRICS.value: True,
                Permission.MANAGE_SYSTEM_SETTINGS.value: True,
                Permission.AUDIT_ALL_ACTIONS.value: True,
                Permission.RESTRICTED_TO_OWN_COMPANY.value: False,
                # Todos los permisos están habilitados para sys_admin
                **{perm.value: True for perm in Permission}
            },
            'company_admin': {
                Permission.CREATE_USERS_OWN_COMPANY.value: True,
                Permission.MANAGE_OWN_COMPANY.value: True,
                Permission.VIEW_OWN_COMPANY_DATA.value: True,
                Permission.MANAGE_COMPANY_USERS.value: True,
                Permission.MANAGE_COMPANY_CAMPAIGNS.value: True,
                Permission.MANAGE_COMPANY_LANDINGS.value: True,
                Permission.MANAGE_COMPANY_ASSETS.value: True,
                Permission.VIEW_COMPANY_METRICS.value: True,
                Permission.EXPORT_COMPANY_DATA.value: True,
                Permission.MANAGE_EMAIL_TEMPLATES.value: True,
                Permission.VIEW_LEADS.value: True,
                Permission.MANAGE_LEAD_STATUS.value: True,
                Permission.RESTRICTED_TO_OWN_COMPANY.value: True,
                # Permisos globales deshabilitados
                Permission.CREATE_USERS_ANY_COMPANY.value: False,
                Permission.VIEW_ALL_COMPANIES.value: False,
                Permission.MANAGE_ALL_COMPANIES.value: False,
                Permission.ACCESS_GLOBAL_METRICS.value: False,
                Permission.MANAGE_SYSTEM_SETTINGS.value: False,
                Permission.AUDIT_ALL_ACTIONS.value: False,
            },
            'campaign_manager': {
                Permission.VIEW_OWN_COMPANY_DATA.value: True,
                Permission.MANAGE_COMPANY_CAMPAIGNS.value: True,
                Permission.MANAGE_COMPANY_LANDINGS.value: True,
                Permission.MANAGE_COMPANY_ASSETS.value: True,
                Permission.VIEW_COMPANY_METRICS.value: True,
                Permission.MANAGE_EMAIL_TEMPLATES.value: True,
                Permission.VIEW_LEADS.value: True,
                Permission.MANAGE_LEAD_STATUS.value: True,
                Permission.RESTRICTED_TO_OWN_COMPANY.value: True,
                # Permisos deshabilitados
                Permission.CREATE_USERS_OWN_COMPANY.value: False,
                Permission.MANAGE_OWN_COMPANY.value: False,
                Permission.MANAGE_COMPANY_USERS.value: False,
                Permission.EXPORT_COMPANY_DATA.value: False,
                Permission.CREATE_USERS_ANY_COMPANY.value: False,
                Permission.VIEW_ALL_COMPANIES.value: False,
                Permission.MANAGE_ALL_COMPANIES.value: False,
                Permission.ACCESS_GLOBAL_METRICS.value: False,
                Permission.MANAGE_SYSTEM_SETTINGS.value: False,
                Permission.AUDIT_ALL_ACTIONS.value: False,
            },
            'designer': {
                Permission.VIEW_OWN_COMPANY_DATA.value: True,
                Permission.MANAGE_COMPANY_LANDINGS.value: True,
                Permission.MANAGE_COMPANY_ASSETS.value: True,
                Permission.VIEW_COMPANY_METRICS.value: True,
                Permission.MANAGE_EMAIL_TEMPLATES.value: True,
                Permission.VIEW_LEADS.value: True,
                Permission.MANAGE_LANDING_CONTENT.value: True,
                Permission.MANAGE_FORM_FIELDS.value: True,
                Permission.RESTRICTED_TO_OWN_COMPANY.value: True,
                # Permisos deshabilitados
                Permission.CREATE_USERS_OWN_COMPANY.value: False,
                Permission.MANAGE_OWN_COMPANY.value: False,
                Permission.MANAGE_COMPANY_USERS.value: False,
                Permission.MANAGE_COMPANY_CAMPAIGNS.value: False,
                Permission.EXPORT_COMPANY_DATA.value: False,
                Permission.MANAGE_LEAD_STATUS.value: False,
                Permission.CREATE_USERS_ANY_COMPANY.value: False,
                Permission.VIEW_ALL_COMPANIES.value: False,
                Permission.MANAGE_ALL_COMPANIES.value: False,
                Permission.ACCESS_GLOBAL_METRICS.value: False,
                Permission.MANAGE_SYSTEM_SETTINGS.value: False,
                Permission.AUDIT_ALL_ACTIONS.value: False,
            },
            'data_viewer': {
                Permission.VIEW_OWN_COMPANY_DATA.value: True,
                Permission.VIEW_COMPANY_METRICS.value: True,
                Permission.EXPORT_COMPANY_DATA.value: True,
                Permission.VIEW_LEADS.value: True,
                Permission.READ_ONLY_ACCESS.value: True,
                Permission.RESTRICTED_TO_OWN_COMPANY.value: True,
                # Todos los permisos de escritura deshabilitados
                Permission.CREATE_USERS_OWN_COMPANY.value: False,
                Permission.MANAGE_OWN_COMPANY.value: False,
                Permission.MANAGE_COMPANY_USERS.value: False,
                Permission.MANAGE_COMPANY_CAMPAIGNS.value: False,
                Permission.MANAGE_COMPANY_LANDINGS.value: False,
                Permission.MANAGE_COMPANY_ASSETS.value: False,
                Permission.MANAGE_EMAIL_TEMPLATES.value: False,
                Permission.MANAGE_LEAD_STATUS.value: False,
                Permission.MANAGE_LANDING_CONTENT.value: False,
                Permission.MANAGE_FORM_FIELDS.value: False,
                Permission.SEND_EMAILS_TO_LEADS.value: False,
                Permission.TRACK_LEAD_INTERACTIONS.value: False,
                Permission.CREATE_USERS_ANY_COMPANY.value: False,
                Permission.VIEW_ALL_COMPANIES.value: False,
                Permission.MANAGE_ALL_COMPANIES.value: False,
                Permission.ACCESS_GLOBAL_METRICS.value: False,
                Permission.MANAGE_SYSTEM_SETTINGS.value: False,
                Permission.AUDIT_ALL_ACTIONS.value: False,
            },
            'lead_follower': {
                Permission.VIEW_OWN_COMPANY_DATA.value: True,
                Permission.VIEW_COMPANY_METRICS.value: True,
                Permission.VIEW_LEADS.value: True,
                Permission.MANAGE_LEAD_STATUS.value: True,
                Permission.SEND_EMAILS_TO_LEADS.value: True,
                Permission.TRACK_LEAD_INTERACTIONS.value: True,
                Permission.RESTRICTED_TO_OWN_COMPANY.value: True,
                # Permisos deshabilitados
                Permission.CREATE_USERS_OWN_COMPANY.value: False,
                Permission.MANAGE_OWN_COMPANY.value: False,
                Permission.MANAGE_COMPANY_USERS.value: False,
                Permission.MANAGE_COMPANY_CAMPAIGNS.value: False,
                Permission.MANAGE_COMPANY_LANDINGS.value: False,
                Permission.MANAGE_COMPANY_ASSETS.value: False,
                Permission.EXPORT_COMPANY_DATA.value: False,
                Permission.MANAGE_EMAIL_TEMPLATES.value: False,
                Permission.MANAGE_LANDING_CONTENT.value: False,
                Permission.MANAGE_FORM_FIELDS.value: False,
                Permission.CREATE_USERS_ANY_COMPANY.value: False,
                Permission.VIEW_ALL_COMPANIES.value: False,
                Permission.MANAGE_ALL_COMPANIES.value: False,
                Permission.ACCESS_GLOBAL_METRICS.value: False,
                Permission.MANAGE_SYSTEM_SETTINGS.value: False,
                Permission.AUDIT_ALL_ACTIONS.value: False,
            }
        }
    
    def has_permission(self, role_slug: str, permission: Permission) -> bool:
        """Verificar si un rol tiene un permiso específico"""
        role_perms = self.role_permissions.get(role_slug, {})
        return role_perms.get(permission.value, False)
    
    def is_restricted_to_own_company(self, role_slug: str) -> bool:
        """Verificar si un rol está restringido a su propia empresa"""
        return self.has_permission(role_slug, Permission.RESTRICTED_TO_OWN_COMPANY)
    
    def is_read_only(self, role_slug: str) -> bool:
        """Verificar si un rol tiene acceso de solo lectura"""
        return self.has_permission(role_slug, Permission.READ_ONLY_ACCESS)
    
    def can_access_company_data(self, role_slug: str, user_company_id: str, target_company_id: str) -> bool:
        """Verificar si un rol puede acceder a datos de una empresa específica"""
        # sys_admin puede acceder a cualquier empresa
        if role_slug == 'sys_admin':
            return True
        
        # Otros roles solo pueden acceder a su propia empresa
        if self.is_restricted_to_own_company(role_slug):
            return user_company_id == target_company_id
        
        return False
    
    def get_role_permissions(self, role_slug: str) -> Dict[str, bool]:
        """Obtener todos los permisos de un rol"""
        return self.role_permissions.get(role_slug, {})

# Instancia global del gestor de roles
role_manager = RoleManager()

def require_permission(permission: Permission):
    """Decorador para requerir un permiso específico"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Aquí se implementaría la lógica de verificación
            # En una implementación real, se obtendría el rol del usuario autenticado
            pass
        return wrapper
    return decorator

def require_company_access():
    """Decorador para requerir acceso a datos de empresa"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Aquí se implementaría la lógica de verificación de acceso a empresa
            pass
        return wrapper
    return decorator
