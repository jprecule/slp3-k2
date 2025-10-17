"""
SLP3-K2 Backend - Sistema de Landing Pages
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import uvicorn

from .database import engine, Base
from .api.v1 import auth_endpoints
from .api.v1.company_endpoints import router as company_router
from .api.v1.user_endpoints import router as user_router
from .api.v1.role_endpoints import router as role_router
from .api.v1.campaign_endpoints import router as campaign_router
from .api.v1.landing_endpoints import router as landing_router
from .api.v1.asset_endpoints import router as asset_router
from .api.v1.landingasset_endpoints import router as landingasset_router
from .api.v1.landingfield_endpoints import router as landingfield_router
from .api.v1.lead_endpoints import router as lead_router
from .api.v1.leadevent_endpoints import router as leadevent_router
from .api.v1.consent_endpoints import router as consent_router
from .api.v1.captchalog_endpoints import router as captchalog_router
from .api.v1.emailtemplate_endpoints import router as emailtemplate_router
from .api.v1.emailqueue_endpoints import router as emailqueue_router
from .api.v1.emailsend_endpoints import router as emailsend_router
from .api.v1.exportjob_endpoints import router as exportjob_router
from .api.v1.metricsdaily_endpoints import router as metricsdaily_router
from .api.v1.template_endpoints import router as template_router

# Crear tablas de base de datos
Base.metadata.create_all(bind=engine)

# Crear aplicación FastAPI
app = FastAPI(
    title="Sistema LP3 v.K2-0.1 API",
    description="Sistema SaaS multiempresa para creación, gestión y publicación de landing pages",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://192.168.0.100:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configurar TrustedHostMiddleware
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "192.168.0.100", "*.localhost"]
)

# Incluir routers
app.include_router(auth_endpoints.router, prefix="/auth", tags=["auth"])
app.include_router(company_router, prefix="/api/v1", tags=["companies"])
app.include_router(user_router, prefix="/api/v1", tags=["users"])
app.include_router(role_router, prefix="/api/v1", tags=["roles"])
app.include_router(campaign_router, prefix="/api/v1", tags=["campaigns"])
app.include_router(landing_router, prefix="/api/v1", tags=["landings"])
app.include_router(asset_router, prefix="/api/v1", tags=["assets"])
app.include_router(landingasset_router, prefix="/api/v1", tags=["landingassets"])
app.include_router(landingfield_router, prefix="/api/v1", tags=["landingfields"])
app.include_router(lead_router, prefix="/api/v1", tags=["leads"])
app.include_router(leadevent_router, prefix="/api/v1", tags=["leadevents"])
app.include_router(consent_router, prefix="/api/v1", tags=["consents"])
app.include_router(captchalog_router, prefix="/api/v1", tags=["captchalogs"])
app.include_router(emailtemplate_router, prefix="/api/v1", tags=["emailtemplates"])
app.include_router(emailqueue_router, prefix="/api/v1", tags=["emailqueues"])
app.include_router(emailsend_router, prefix="/api/v1", tags=["emailsends"])
app.include_router(exportjob_router, prefix="/api/v1", tags=["exportjobs"])
app.include_router(metricsdaily_router, prefix="/api/v1", tags=["metricsdaily"])
app.include_router(template_router, prefix="/api/v1", tags=["templates"])

@app.get("/")
async def root():
    return {
        "message": "Sistema LP3 v.K2-0.1 API",
        "version": "2.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "Sistema LP3 v.K2-0.1 Backend"
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
