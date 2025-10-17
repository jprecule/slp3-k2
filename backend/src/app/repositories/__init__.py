"""
Repositorios generados automáticamente
"""

from .base import BaseRepository

# Importar todos los repositorios
from .company_repository import CompanyRepository
from .user_repository import UserRepository
from .role_repository import RoleRepository
from .campaign_repository import CampaignRepository
from .landing_repository import LandingRepository
from .asset_repository import AssetRepository
from .landingasset_repository import LandingAssetRepository
from .landingfield_repository import LandingFieldRepository
from .lead_repository import LeadRepository
from .leadevent_repository import LeadEventRepository
from .consent_repository import ConsentRepository
from .captchalog_repository import CaptchaLogRepository
from .emailtemplate_repository import EmailTemplateRepository
from .emailqueue_repository import EmailQueueRepository
from .emailsend_repository import EmailSendRepository
from .exportjob_repository import ExportJobRepository
from .metricsdaily_repository import MetricsDailyRepository
from .auditlog_repository import AuditLogRepository

__all__ = [
    'BaseRepository',
    'CompanyRepository',
    'UserRepository',
    'RoleRepository',
    'CampaignRepository',
    'LandingRepository',
    'AssetRepository',
    'LandingAssetRepository',
    'LandingFieldRepository',
    'LeadRepository',
    'LeadEventRepository',
    'ConsentRepository',
    'CaptchaLogRepository',
    'EmailTemplateRepository',
    'EmailQueueRepository',
    'EmailSendRepository',
    'ExportJobRepository',
    'MetricsDailyRepository',
    'AuditLogRepository',
]
