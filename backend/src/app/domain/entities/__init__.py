"""
Entidades del dominio SLP3-K2
Generadas automáticamente con K2
"""

from sqlalchemy.ext.declarative import declarative_base
from .company import Company
from .user import User
from .role import Role
from .campaign import Campaign
from .campaign_landing import CampaignLanding
from .landing import Landing
from .asset import Asset
from .landingasset import LandingAsset
from .landingfield import LandingField
from .lead import Lead
from .leadevent import LeadEvent
from .consent import Consent
from .captchalog import CaptchaLog
from .emailtemplate import EmailTemplate
from .emailqueue import EmailQueue
from .emailsend import EmailSend
from .exportjob import ExportJob
from .metricsdaily import MetricsDaily
from .auditlog import AuditLog
from .template import Template
from .template_variable import TemplateVariable

# Base para todas las entidades
Base = declarative_base()

# Lista de todas las entidades
__all__ = [
    "Base",
    "Company",
    "User", 
    "Role",
    "Campaign",
    "CampaignLanding",
    "Landing",
    "Asset",
    "LandingAsset",
    "LandingField",
    "Lead",
    "LeadEvent",
    "Consent",
    "CaptchaLog",
    "EmailTemplate",
    "EmailQueue",
    "EmailSend",
    "ExportJob",
    "MetricsDaily",
    "AuditLog",
    "Template",
    "TemplateVariable"
]