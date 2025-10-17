"""
Endpoints generados automáticamente
"""

from .base import create_base_router, get_service

# Importar todos los routers
from .auth_endpoints import router as auth_router
from .company_endpoints import router as company_router
from .user_endpoints import router as user_router
from .role_endpoints import router as role_router
from .campaign_endpoints import router as campaign_router
from .landing_endpoints import router as landing_router
from .asset_endpoints import router as asset_router
from .landingasset_endpoints import router as landingasset_router
from .landingfield_endpoints import router as landingfield_router
from .lead_endpoints import router as lead_router
from .leadevent_endpoints import router as leadevent_router
from .consent_endpoints import router as consent_router
from .captchalog_endpoints import router as captchalog_router
from .emailtemplate_endpoints import router as emailtemplate_router
from .emailqueue_endpoints import router as emailqueue_router
from .emailsend_endpoints import router as emailsend_router
from .exportjob_endpoints import router as exportjob_router
from .metricsdaily_endpoints import router as metricsdaily_router
from .auditlog_endpoints import router as auditlog_router

# Lista de routers para incluir en la aplicación principal
routers = [
    auth_router,
    company_router,
    user_router,
    role_router,
    campaign_router,
    landing_router,
    asset_router,
    landingasset_router,
    landingfield_router,
    lead_router,
    leadevent_router,
    consent_router,
    captchalog_router,
    emailtemplate_router,
    emailqueue_router,
    emailsend_router,
    exportjob_router,
    metricsdaily_router,
    auditlog_router,
]
