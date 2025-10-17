# Schemas generados automáticamente
# Generated from data-model.json

from pydantic import BaseModel, validator
from typing import Optional, List, Any, Union
from datetime import datetime
import uuid
from uuid import UUID

class BaseSchema(BaseModel):
    """Schema base con configuración común"""
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
            uuid.UUID: lambda v: str(v)
        }

class BaseCreateSchema(BaseSchema):
    """Schema base para creación"""
    pass

class BaseUpdateSchema(BaseSchema):
    """Schema base para actualización"""
    pass

class BaseResponseSchema(BaseSchema):
    """Schema base para respuesta"""
    id: uuid.UUID
    created_at: datetime
    updated_at: Optional[datetime]

class CompanyCreate(BaseCreateSchema):
    """Nombre de la empresa"""
    name: str

    @validator('name')
    def validate_name(cls, v):
        if len(v) < 1:
            raise ValueError('name must be at least 1 characters')
        if len(v) > 255:
            raise ValueError('name must be less than 255 characters')
        return v
    """Slug único para URLs"""
    slug: str

    @validator('slug')
    def validate_slug(cls, v):
        if not re.match(r"^[a-z0-9-]+$", v):
            raise ValueError('slug format is invalid')
        return v
    """Estado de la empresa"""
    status: str

    @validator('status')
    def validate_status(cls, v):
        return v

class CompanyUpdate(BaseUpdateSchema):
    """Nombre de la empresa"""
    name: Optional[str] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if len(v) < 1:
                raise ValueError('name must be at least 1 characters')
            if len(v) > 255:
                raise ValueError('name must be less than 255 characters')
        return v
    """Slug único para URLs"""
    slug: Optional[str] = None

    @validator('slug')
    def validate_slug(cls, v):
        if v is not None:
            if not re.match(r"^[a-z0-9-]+$", v):
                raise ValueError('slug format is invalid')
        return v
    """Estado de la empresa"""
    status: Optional[str] = None

    @validator('status')
    def validate_status(cls, v):
        if v is not None:
            return v
        return v
    """Fecha de última actualización"""
    updated_at: Optional[datetime] = None

class CompanyResponse(BaseResponseSchema):
    """Identificador único de la empresa"""
    id: UUID
    """Nombre de la empresa"""
    name: str
    """Slug único para URLs"""
    slug: str
    """Estado de la empresa"""
    status: str
    """Fecha de creación"""
    created_at: datetime
    """Fecha de última actualización"""
    updated_at: datetime

class CompanyListResponse(BaseModel):
    items: List[CompanyResponse]
    total: int
    page: int
    limit: int

class UserCreate(BaseCreateSchema):
    """ID de la empresa a la que pertenece"""
    company_id: UUID
    """ID del rol del usuario"""
    role_id: UUID
    """Email del usuario"""
    email: str

    @validator('email')
    def validate_email(cls, v):
        if not re.match(r"^[^@]+@[^@]+\.[^@]+$", v):
            raise ValueError('email format is invalid')
        return v
    """Nombre completo del usuario"""
    name: str

    @validator('name')
    def validate_name(cls, v):
        if len(v) < 1:
            raise ValueError('name must be at least 1 characters')
        if len(v) > 255:
            raise ValueError('name must be less than 255 characters')
        return v
    """Hash de la contraseña (opcional para SSO)"""
    password_hash: str = None
    """Indica si el usuario está activo"""
    is_active: bool

class UserUpdate(BaseUpdateSchema):
    """ID de la empresa a la que pertenece"""
    company_id: Optional[UUID] = None
    """ID del rol del usuario"""
    role_id: Optional[UUID] = None
    """Email del usuario"""
    email: Optional[str] = None

    @validator('email')
    def validate_email(cls, v):
        if v is not None:
            if not re.match(r"^[^@]+@[^@]+\.[^@]+$", v):
                raise ValueError('email format is invalid')
        return v
    """Nombre completo del usuario"""
    name: Optional[str] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if len(v) < 1:
                raise ValueError('name must be at least 1 characters')
            if len(v) > 255:
                raise ValueError('name must be less than 255 characters')
        return v
    """Hash de la contraseña (opcional para SSO)"""
    password_hash: Optional[str] = None
    """Indica si el usuario está activo"""
    is_active: Optional[bool] = None
    """Fecha de última actualización"""
    updated_at: Optional[datetime] = None

class UserResponse(BaseResponseSchema):
    """Identificador único del usuario"""
    id: UUID
    """ID de la empresa a la que pertenece"""
    company_id: UUID
    """ID del rol del usuario"""
    role_id: UUID
    """Email del usuario"""
    email: str
    """Hash de la contraseña"""
    password_hash: str
    """Nombre del usuario"""
    first_name: str
    """Apellido del usuario"""
    last_name: str
    """Indica si el usuario está activo"""
    is_active: bool
    """Indica si el usuario está verificado"""
    is_verified: bool
    """Fecha del último login"""
    last_login: Optional[datetime] = None
    """Fecha de creación"""
    created_at: datetime
    """Fecha de última actualización"""
    updated_at: datetime

class UserListResponse(BaseModel):
    items: List[UserResponse]
    total: int
    page: int
    limit: int

class RoleCreate(BaseCreateSchema):
    """Clave única del rol"""
    key: str

    @validator('key')
    def validate_key(cls, v):
        return v
    """Nombre del rol"""
    name: str

    @validator('name')
    def validate_name(cls, v):
        if len(v) < 1:
            raise ValueError('name must be at least 1 characters')
        if len(v) > 100:
            raise ValueError('name must be less than 100 characters')
        return v
    """Descripción del rol"""
    description: str = None

    @validator('description')
    def validate_description(cls, v):
        if len(v) > 500:
            raise ValueError('description must be less than 500 characters')
        return v

class RoleUpdate(BaseUpdateSchema):
    """Clave única del rol"""
    key: Optional[str] = None

    @validator('key')
    def validate_key(cls, v):
        if v is not None:
            return v
        return v
    """Nombre del rol"""
    name: Optional[str] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if len(v) < 1:
                raise ValueError('name must be at least 1 characters')
            if len(v) > 100:
                raise ValueError('name must be less than 100 characters')
        return v
    """Descripción del rol"""
    description: Optional[str] = None

    @validator('description')
    def validate_description(cls, v):
        if v is not None:
            if len(v) > 500:
                raise ValueError('description must be less than 500 characters')
        return v
    """Fecha de última actualización"""
    updated_at: Optional[datetime] = None

class RoleResponse(BaseResponseSchema):
    """Identificador único del rol"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """Nombre del rol"""
    name: str
    """Slug único para URLs"""
    slug: str
    """Descripción del rol"""
    description: Optional[str] = None
    """Permisos del rol"""
    permissions: Optional[Union[dict, List[str]]] = None
    """Fecha de creación"""
    created_at: datetime
    """Fecha de última actualización"""
    updated_at: datetime

class RoleListResponse(BaseModel):
    items: List[RoleResponse]
    total: int
    page: int
    limit: int

class CampaignCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """Nombre de la campaña"""
    name: str

    @validator('name')
    def validate_name(cls, v):
        if len(v) < 1:
            raise ValueError('name must be at least 1 characters')
        if len(v) > 255:
            raise ValueError('name must be less than 255 characters')
        return v
    """Slug único para URLs"""
    slug: str

    @validator('slug')
    def validate_slug(cls, v):
        if not re.match(r"^[a-z0-9-]+$", v):
            raise ValueError('slug format is invalid')
        return v
    """Estado de la campaña"""
    status: str

    @validator('status')
    def validate_status(cls, v):
        return v
    """Fecha de inicio de la campaña"""
    starts_on: Any = None
    """Fecha de fin de la campaña"""
    ends_on: Any = None
    """Metadatos adicionales de la campaña"""
    metadata: dict = None

class CampaignUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """Nombre de la campaña"""
    name: Optional[str] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if len(v) < 1:
                raise ValueError('name must be at least 1 characters')
            if len(v) > 255:
                raise ValueError('name must be less than 255 characters')
        return v
    """Slug único para URLs"""
    slug: Optional[str] = None

    @validator('slug')
    def validate_slug(cls, v):
        if v is not None:
            if not re.match(r"^[a-z0-9-]+$", v):
                raise ValueError('slug format is invalid')
        return v
    """Estado de la campaña"""
    status: Optional[str] = None

    @validator('status')
    def validate_status(cls, v):
        if v is not None:
            return v
        return v
    """Fecha de inicio de la campaña"""
    starts_on: Optional[Any] = None
    """Fecha de fin de la campaña"""
    ends_on: Optional[Any] = None
    """Metadatos adicionales de la campaña"""
    metadata: Optional[dict] = None
    """Fecha de última actualización"""
    updated_at: Optional[datetime] = None

class CampaignResponse(BaseResponseSchema):
    """Identificador único de la campaña"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """Nombre de la campaña"""
    name: str
    """Slug único para URLs"""
    slug: str
    """Estado de la campaña"""
    status: str
    """Fecha de inicio de la campaña"""
    starts_on: Any
    """Fecha de fin de la campaña"""
    ends_on: Any
    """Metadatos adicionales de la campaña"""
    metadata: dict
    """Fecha de creación"""
    created_at: datetime
    """Fecha de última actualización"""
    updated_at: datetime

class CampaignListResponse(BaseModel):
    items: List[CampaignResponse]
    total: int
    page: int
    limit: int

class LandingCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la campaña asociada"""
    campaign_id: UUID
    """Nombre interno de la landing"""
    name: str

    @validator('name')
    def validate_name(cls, v):
        if len(v) < 1:
            raise ValueError('name must be at least 1 characters')
        if len(v) > 255:
            raise ValueError('name must be less than 255 characters')
        return v
    """Slug único para URLs"""
    slug: str

    @validator('slug')
    def validate_slug(cls, v):
        if not re.match(r"^[a-z0-9-]+$", v):
            raise ValueError('slug format is invalid')
        return v
    """Estado de la landing"""
    status: str

    @validator('status')
    def validate_status(cls, v):
        return v
    """Dominio personalizado (opcional)"""
    domain: str = None
    """Ruta de la landing"""
    route_path: str
    """Título de la página (HTML <title>)"""
    page_title: str
    """Meta descripción para SEO"""
    meta_description: str = None
    """Meta keywords para SEO"""
    meta_keywords: str = None
    """Título para Open Graph (Facebook, LinkedIn)"""
    og_title: str = None
    """Descripción para Open Graph"""
    og_description: str = None
    """URL de imagen para Open Graph (RRSS)"""
    og_image_url: str = None
    """Ancho de imagen OG en píxeles"""
    og_image_width: int = None
    """Alto de imagen OG en píxeles"""
    og_image_height: int = None
    """Tipo de Twitter Card"""
    twitter_card: str = None

    @validator('twitter_card')
    def validate_twitter_card(cls, v):
        return v
    """Handle de Twitter del sitio (@usuario)"""
    twitter_site: str = None
    """Handle de Twitter del creador (@usuario)"""
    twitter_creator: str = None
    """URL del favicon"""
    favicon_url: str = None
    """URL del icono para Apple Touch"""
    apple_touch_icon_url: str = None
    """Estructura rígida del layout (posiciones de assets)"""
    structure: dict
    """Contenido de textos (H1, CTA, etc.)"""
    content: dict
    """HTML plano generado automáticamente"""
    generated_html: str = None
    """Código único para URL pública"""
    unique_code: str = None
    """URL pública para RRSS"""
    public_url: str = None
    """Estado de publicación"""
    is_published: bool

class LandingUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID de la campaña asociada"""
    campaign_id: Optional[UUID] = None
    """Nombre interno de la landing"""
    name: Optional[str] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None:
            if len(v) < 1:
                raise ValueError('name must be at least 1 characters')
            if len(v) > 255:
                raise ValueError('name must be less than 255 characters')
        return v
    """Slug único para URLs"""
    slug: Optional[str] = None

    @validator('slug')
    def validate_slug(cls, v):
        if v is not None:
            if not re.match(r"^[a-z0-9-]+$", v):
                raise ValueError('slug format is invalid')
        return v
    """Estado de la landing"""
    status: Optional[str] = None

    @validator('status')
    def validate_status(cls, v):
        if v is not None:
            return v
        return v
    """Dominio personalizado (opcional)"""
    domain: Optional[str] = None
    """Ruta de la landing"""
    route_path: Optional[str] = None
    """Título de la página (HTML <title>)"""
    page_title: Optional[str] = None
    """Meta descripción para SEO"""
    meta_description: Optional[str] = None
    """Meta keywords para SEO"""
    meta_keywords: Optional[str] = None
    """Título para Open Graph (Facebook, LinkedIn)"""
    og_title: Optional[str] = None
    """Descripción para Open Graph"""
    og_description: Optional[str] = None
    """URL de imagen para Open Graph (RRSS)"""
    og_image_url: Optional[str] = None
    """Ancho de imagen OG en píxeles"""
    og_image_width: Optional[int] = None
    """Alto de imagen OG en píxeles"""
    og_image_height: Optional[int] = None
    """Tipo de Twitter Card"""
    twitter_card: Optional[str] = None

    @validator('twitter_card')
    def validate_twitter_card(cls, v):
        if v is not None:
            return v
        return v
    """Handle de Twitter del sitio (@usuario)"""
    twitter_site: Optional[str] = None
    """Handle de Twitter del creador (@usuario)"""
    twitter_creator: Optional[str] = None
    """URL del favicon"""
    favicon_url: Optional[str] = None
    """URL del icono para Apple Touch"""
    apple_touch_icon_url: Optional[str] = None
    """Estructura rígida del layout (posiciones de assets)"""
    structure: Optional[dict] = None
    """Contenido de textos (H1, CTA, etc.)"""
    content: Optional[dict] = None
    """HTML plano generado automáticamente"""
    generated_html: Optional[str] = None
    """Código único para URL pública"""
    unique_code: Optional[str] = None
    """URL pública para RRSS"""
    public_url: Optional[str] = None
    """Estado de publicación"""
    is_published: Optional[bool] = None
    """Fecha de última actualización"""
    updated_at: Optional[datetime] = None

class LandingResponse(BaseResponseSchema):
    """Identificador único de la landing"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la campaña asociada"""
    campaign_id: Optional[UUID] = None
    """Nombre interno de la landing"""
    name: str
    """Slug único para URLs"""
    slug: str
    """Estado de la landing"""
    status: str
    """Contenido HTML"""
    html_content: Optional[str] = None
    """Contenido CSS"""
    css_content: Optional[str] = None
    """Contenido JavaScript"""
    js_content: Optional[str] = None
    """Título SEO"""
    seo_title: Optional[str] = None
    """Descripción SEO"""
    seo_description: Optional[str] = None
    """Título para Open Graph"""
    og_title: Optional[str] = None
    """Descripción para Open Graph"""
    og_description: Optional[str] = None
    """Imagen para Open Graph"""
    og_image: Optional[str] = None
    """Título para Twitter"""
    twitter_title: Optional[str] = None
    """Descripción para Twitter"""
    twitter_description: Optional[str] = None
    """Imagen para Twitter"""
    twitter_image: Optional[str] = None
    """Fecha de creación"""
    created_at: datetime
    """Fecha de última actualización"""
    updated_at: datetime

class LandingListResponse(BaseModel):
    items: List[LandingResponse]
    total: int
    page: int
    limit: int

class AssetCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """Tipo de asset"""
    asset_type: str

    @validator('asset_type')
    def validate_asset_type(cls, v):
        return v
    """Nombre del archivo"""
    filename: str
    """Tipo de contenido MIME"""
    content_type: str
    """URI de almacenamiento (S3/minio o ruta)"""
    storage_uri: str
    """Checksum del archivo"""
    checksum: str = None
    """Ancho en píxeles (si es imagen)"""
    width: int = None
    """Alto en píxeles (si es imagen)"""
    height: int = None
    """Tamaño del archivo en bytes"""
    file_size: int

class AssetUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """Tipo de asset"""
    asset_type: Optional[str] = None

    @validator('asset_type')
    def validate_asset_type(cls, v):
        if v is not None:
            return v
        return v
    """Nombre del archivo"""
    filename: Optional[str] = None
    """Tipo de contenido MIME"""
    content_type: Optional[str] = None
    """URI de almacenamiento (S3/minio o ruta)"""
    storage_uri: Optional[str] = None
    """Checksum del archivo"""
    checksum: Optional[str] = None
    """Ancho en píxeles (si es imagen)"""
    width: Optional[int] = None
    """Alto en píxeles (si es imagen)"""
    height: Optional[int] = None
    """Tamaño del archivo en bytes"""
    file_size: Optional[int] = None
    """Fecha de última actualización"""
    updated_at: Optional[datetime] = None

class AssetResponse(BaseResponseSchema):
    """Identificador único del asset"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """Nombre del asset"""
    name: str
    """Ruta del archivo"""
    file_path: str
    """Tipo de archivo"""
    file_type: str
    """Tamaño del archivo en bytes"""
    file_size: Optional[int] = None
    """Tipo MIME del archivo"""
    mime_type: Optional[str] = None
    """Fecha de creación"""
    created_at: datetime
    """Fecha de última actualización"""
    updated_at: datetime

class AssetListResponse(BaseModel):
    items: List[AssetResponse]
    total: int
    page: int
    limit: int

class LandingAssetCreate(BaseCreateSchema):
    """ID de la landing"""
    landing_id: UUID
    """ID del asset"""
    asset_id: UUID
    """Posición en el layout"""
    position: int = None
    """Tipo de uso del asset"""
    usage_type: str

    @validator('usage_type')
    def validate_usage_type(cls, v):
        return v

class LandingAssetUpdate(BaseUpdateSchema):
    """ID de la landing"""
    landing_id: Optional[UUID] = None
    """ID del asset"""
    asset_id: Optional[UUID] = None
    """Posición en el layout"""
    position: Optional[int] = None
    """Tipo de uso del asset"""
    usage_type: Optional[str] = None

    @validator('usage_type')
    def validate_usage_type(cls, v):
        if v is not None:
            return v
        return v

class LandingAssetResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la landing"""
    landing_id: UUID
    """ID del asset"""
    asset_id: UUID
    """Posición en el layout"""
    position: int
    """Tipo de uso del asset"""
    usage_type: str
    """Fecha de creación"""
    created_at: datetime

class LandingAssetListResponse(BaseModel):
    items: List[LandingAssetResponse]
    total: int
    page: int
    limit: int

class LandingFieldCreate(BaseCreateSchema):
    """ID de la landing"""
    landing_id: UUID
    """Nombre del campo"""
    field_name: str
    """Tipo de campo"""
    field_type: str

    @validator('field_type')
    def validate_field_type(cls, v):
        return v
    """Etiqueta del campo"""
    label: str
    """Campo obligatorio"""
    is_required: bool
    """Valor por defecto"""
    default_value: str = None
    """Texto de ayuda"""
    help_text: str = None
    """Posición en el formulario"""
    position: int

class LandingFieldUpdate(BaseUpdateSchema):
    """ID de la landing"""
    landing_id: Optional[UUID] = None
    """Nombre del campo"""
    field_name: Optional[str] = None
    """Tipo de campo"""
    field_type: Optional[str] = None

    @validator('field_type')
    def validate_field_type(cls, v):
        if v is not None:
            return v
        return v
    """Etiqueta del campo"""
    label: Optional[str] = None
    """Campo obligatorio"""
    is_required: Optional[bool] = None
    """Valor por defecto"""
    default_value: Optional[str] = None
    """Texto de ayuda"""
    help_text: Optional[str] = None
    """Posición en el formulario"""
    position: Optional[int] = None

class LandingFieldResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la landing"""
    landing_id: UUID
    """Nombre del campo"""
    field_name: str
    """Tipo de campo"""
    field_type: str
    """Etiqueta del campo"""
    label: str
    """Campo obligatorio"""
    is_required: bool
    """Valor por defecto"""
    default_value: str
    """Texto de ayuda"""
    help_text: str
    """Posición en el formulario"""
    position: int
    """Fecha de creación"""
    created_at: datetime

class LandingFieldListResponse(BaseModel):
    items: List[LandingFieldResponse]
    total: int
    page: int
    limit: int

class LeadCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la landing page"""
    landing_id: UUID
    """Email del lead"""
    email: str
    """Nombre del lead"""
    first_name: Optional[str] = None
    """Apellido del lead"""
    last_name: Optional[str] = None
    """Datos adicionales del lead"""
    data: dict = None

class LeadUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID de la landing page"""
    landing_id: Optional[UUID] = None
    """Email del lead"""
    email: Optional[str] = None
    """Nombre del lead"""
    first_name: Optional[str] = None
    """Apellido del lead"""
    last_name: Optional[str] = None
    """Datos adicionales del lead"""
    data: Optional[dict] = None

class LeadResponse(BaseResponseSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la landing page"""
    landing_id: UUID
    """Email del lead"""
    email: str
    """Nombre del lead"""
    first_name: Optional[str] = None
    """Apellido del lead"""
    last_name: Optional[str] = None
    """Datos adicionales del lead"""
    data: Optional[dict] = None
    """Fecha de creación"""
    created_at: datetime

class LeadListResponse(BaseModel):
    items: List[LeadResponse]
    total: int
    page: int
    limit: int

class LeadEventCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del lead"""
    lead_id: UUID
    """Tipo de evento"""
    event_type: str
    """Datos adicionales del evento"""
    data: dict = None

class LeadEventUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID del lead"""
    lead_id: Optional[UUID] = None
    """Tipo de evento"""
    event_type: Optional[str] = None
    """Datos adicionales del evento"""
    data: Optional[dict] = None

class LeadEventResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del lead"""
    lead_id: UUID
    """Tipo de evento"""
    event_type: str
    """Datos adicionales del evento"""
    data: dict
    """Fecha de creación"""
    created_at: datetime

class LeadEventListResponse(BaseModel):
    items: List[LeadEventResponse]
    total: int
    page: int
    limit: int

class ConsentCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del lead (opcional)"""
    lead_id: UUID = None
    """Tipo de consentimiento"""
    consent_type: str

    @validator('consent_type')
    def validate_consent_type(cls, v):
        return v
    """Consentimiento otorgado"""
    granted: bool
    """Fecha de otorgamiento"""
    granted_at: datetime = None
    """Fuente del consentimiento"""
    source: str = None
    """Evidencia del consentimiento"""
    evidence: dict = None

class ConsentUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID del lead (opcional)"""
    lead_id: Optional[UUID] = None
    """Tipo de consentimiento"""
    consent_type: Optional[str] = None

    @validator('consent_type')
    def validate_consent_type(cls, v):
        if v is not None:
            return v
        return v
    """Consentimiento otorgado"""
    granted: Optional[bool] = None
    """Fecha de otorgamiento"""
    granted_at: Optional[datetime] = None
    """Fuente del consentimiento"""
    source: Optional[str] = None
    """Evidencia del consentimiento"""
    evidence: Optional[dict] = None

class ConsentResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del lead (opcional)"""
    lead_id: UUID
    """Tipo de consentimiento"""
    consent_type: str
    """Consentimiento otorgado"""
    granted: bool
    """Fecha de otorgamiento"""
    granted_at: datetime
    """Fuente del consentimiento"""
    source: str
    """Evidencia del consentimiento"""
    evidence: dict
    """Fecha de creación"""
    created_at: datetime

class ConsentListResponse(BaseModel):
    items: List[ConsentResponse]
    total: int
    page: int
    limit: int

class CaptchaLogCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la landing"""
    landing_id: UUID
    """ID del lead (opcional)"""
    lead_id: UUID = None
    """Proveedor de captcha"""
    provider: str
    """Puntuación del captcha"""
    score: float = None
    """Hash del token"""
    token_hash: str = None
    """Fecha de verificación"""
    verified_at: datetime = None
    """Dirección IP"""
    ip_address: str = None
    """User agent"""
    user_agent: str = None

class CaptchaLogUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID de la landing"""
    landing_id: Optional[UUID] = None
    """ID del lead (opcional)"""
    lead_id: Optional[UUID] = None
    """Proveedor de captcha"""
    provider: Optional[str] = None
    """Puntuación del captcha"""
    score: Optional[float] = None
    """Hash del token"""
    token_hash: Optional[str] = None
    """Fecha de verificación"""
    verified_at: Optional[datetime] = None
    """Dirección IP"""
    ip_address: Optional[str] = None
    """User agent"""
    user_agent: Optional[str] = None

class CaptchaLogResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la landing"""
    landing_id: UUID
    """ID del lead (opcional)"""
    lead_id: UUID
    """Proveedor de captcha"""
    provider: str
    """Puntuación del captcha"""
    score: float
    """Hash del token"""
    token_hash: str
    """Fecha de verificación"""
    verified_at: datetime
    """Dirección IP"""
    ip_address: str
    """User agent"""
    user_agent: str
    """Fecha de creación"""
    created_at: datetime

class CaptchaLogListResponse(BaseModel):
    items: List[CaptchaLogResponse]
    total: int
    page: int
    limit: int

class EmailTemplateCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """Nombre de la plantilla"""
    name: str
    """Asunto del email"""
    subject: str
    """Cuerpo HTML del email"""
    body_html: str
    """Cuerpo texto plano del email"""
    body_text: str = None
    """Adjuntos de la plantilla"""
    attachments: dict = None

class EmailTemplateUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """Nombre de la plantilla"""
    name: Optional[str] = None
    """Asunto del email"""
    subject: Optional[str] = None
    """Cuerpo HTML del email"""
    body_html: Optional[str] = None
    """Cuerpo texto plano del email"""
    body_text: Optional[str] = None
    """Adjuntos de la plantilla"""
    attachments: Optional[dict] = None
    """Fecha de última actualización"""
    updated_at: Optional[datetime] = None

class EmailTemplateResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """Nombre de la plantilla"""
    name: str
    """Asunto del email"""
    subject: str
    """Cuerpo HTML del email"""
    body_html: str
    """Cuerpo texto plano del email"""
    body_text: str
    """Adjuntos de la plantilla"""
    attachments: dict
    """Fecha de creación"""
    created_at: datetime
    """Fecha de última actualización"""
    updated_at: datetime

class EmailTemplateListResponse(BaseModel):
    items: List[EmailTemplateResponse]
    total: int
    page: int
    limit: int

class EmailQueueCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del lead destinatario"""
    lead_id: UUID
    """ID de la plantilla de email"""
    template_id: UUID
    """Estado del email"""
    status: str

    @validator('status')
    def validate_status(cls, v):
        return v
    """ID del mensaje del proveedor"""
    provider_msg_id: str = None
    """Número de intentos de envío"""
    attempts: int
    """Último intento de envío"""
    last_attempt_at: datetime = None

class EmailQueueUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID del lead destinatario"""
    lead_id: Optional[UUID] = None
    """ID de la plantilla de email"""
    template_id: Optional[UUID] = None
    """Estado del email"""
    status: Optional[str] = None

    @validator('status')
    def validate_status(cls, v):
        if v is not None:
            return v
        return v
    """ID del mensaje del proveedor"""
    provider_msg_id: Optional[str] = None
    """Número de intentos de envío"""
    attempts: Optional[int] = None
    """Último intento de envío"""
    last_attempt_at: Optional[datetime] = None

class EmailQueueResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del lead destinatario"""
    lead_id: UUID
    """ID de la plantilla de email"""
    template_id: UUID
    """Estado del email"""
    status: str
    """ID del mensaje del proveedor"""
    provider_msg_id: str
    """Número de intentos de envío"""
    attempts: int
    """Último intento de envío"""
    last_attempt_at: datetime
    """Fecha de creación"""
    created_at: datetime

class EmailQueueListResponse(BaseModel):
    items: List[EmailQueueResponse]
    total: int
    page: int
    limit: int

class EmailSendCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la cola de email"""
    email_queue_id: UUID
    """ID del lead destinatario"""
    lead_id: UUID
    """ID de la plantilla de email"""
    template_id: UUID
    """Estado del envío"""
    status: str

    @validator('status')
    def validate_status(cls, v):
        return v
    """ID del mensaje del proveedor"""
    provider_msg_id: str = None
    """Fecha de envío"""
    sent_at: datetime = None
    """Fecha de bounce"""
    bounced_at: datetime = None
    """Fecha de apertura"""
    opened_at: datetime = None
    """Fecha de click"""
    clicked_at: datetime = None
    """Mensaje de error"""
    error_message: str = None

class EmailSendUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID de la cola de email"""
    email_queue_id: Optional[UUID] = None
    """ID del lead destinatario"""
    lead_id: Optional[UUID] = None
    """ID de la plantilla de email"""
    template_id: Optional[UUID] = None
    """Estado del envío"""
    status: Optional[str] = None

    @validator('status')
    def validate_status(cls, v):
        if v is not None:
            return v
        return v
    """ID del mensaje del proveedor"""
    provider_msg_id: Optional[str] = None
    """Fecha de envío"""
    sent_at: Optional[datetime] = None
    """Fecha de bounce"""
    bounced_at: Optional[datetime] = None
    """Fecha de apertura"""
    opened_at: Optional[datetime] = None
    """Fecha de click"""
    clicked_at: Optional[datetime] = None
    """Mensaje de error"""
    error_message: Optional[str] = None

class EmailSendResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la cola de email"""
    email_queue_id: UUID
    """ID del lead destinatario"""
    lead_id: UUID
    """ID de la plantilla de email"""
    template_id: UUID
    """Estado del envío"""
    status: str
    """ID del mensaje del proveedor"""
    provider_msg_id: str
    """Fecha de envío"""
    sent_at: datetime
    """Fecha de bounce"""
    bounced_at: datetime
    """Fecha de apertura"""
    opened_at: datetime
    """Fecha de click"""
    clicked_at: datetime
    """Mensaje de error"""
    error_message: str
    """Fecha de creación"""
    created_at: datetime

class EmailSendListResponse(BaseModel):
    items: List[EmailSendResponse]
    total: int
    page: int
    limit: int

class ExportJobCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """Estado del trabajo"""
    status: str

    @validator('status')
    def validate_status(cls, v):
        return v
    """Filtros aplicados"""
    filters: dict = None
    """URI del archivo generado"""
    file_uri: str = None
    """ID del usuario que creó el trabajo"""
    created_by: UUID
    """Fecha de finalización"""
    finished_at: datetime = None

class ExportJobUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """Estado del trabajo"""
    status: Optional[str] = None

    @validator('status')
    def validate_status(cls, v):
        if v is not None:
            return v
        return v
    """Filtros aplicados"""
    filters: Optional[dict] = None
    """URI del archivo generado"""
    file_uri: Optional[str] = None
    """ID del usuario que creó el trabajo"""
    created_by: Optional[UUID] = None
    """Fecha de finalización"""
    finished_at: Optional[datetime] = None

class ExportJobResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """Estado del trabajo"""
    status: str
    """Filtros aplicados"""
    filters: dict
    """URI del archivo generado"""
    file_uri: str
    """ID del usuario que creó el trabajo"""
    created_by: UUID
    """Fecha de creación"""
    created_at: datetime
    """Fecha de finalización"""
    finished_at: datetime

class ExportJobListResponse(BaseModel):
    items: List[ExportJobResponse]
    total: int
    page: int
    limit: int

class MetricsDailyCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la landing (opcional)"""
    landing_id: UUID = None
    """Fecha de las métricas"""
    date: Any
    """Número de vistas"""
    views: int
    """Número de vistas del formulario"""
    form_views: int
    """Número de envíos"""
    submissions: int
    """Número de emails enviados"""
    emails_sent: int
    """Número de bounces"""
    bounces: int
    """Tasa de conversión"""
    conversion_rate: float = None

class MetricsDailyUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID de la landing (opcional)"""
    landing_id: Optional[UUID] = None
    """Fecha de las métricas"""
    date: Optional[Any] = None
    """Número de vistas"""
    views: Optional[int] = None
    """Número de vistas del formulario"""
    form_views: Optional[int] = None
    """Número de envíos"""
    submissions: Optional[int] = None
    """Número de emails enviados"""
    emails_sent: Optional[int] = None
    """Número de bounces"""
    bounces: Optional[int] = None
    """Tasa de conversión"""
    conversion_rate: Optional[float] = None

class MetricsDailyResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID de la landing (opcional)"""
    landing_id: UUID
    """Fecha de las métricas"""
    date: Any
    """Número de vistas"""
    views: int
    """Número de vistas del formulario"""
    form_views: int
    """Número de envíos"""
    submissions: int
    """Número de emails enviados"""
    emails_sent: int
    """Número de bounces"""
    bounces: int
    """Tasa de conversión"""
    conversion_rate: float
    """Fecha de creación"""
    created_at: datetime

class MetricsDailyListResponse(BaseModel):
    items: List[MetricsDailyResponse]
    total: int
    page: int
    limit: int

class AuditLogCreate(BaseCreateSchema):
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del usuario que realizó la acción"""
    actor_user_id: UUID = None
    """Acción realizada"""
    action: str
    """Entidad afectada"""
    entity: str
    """ID de la entidad afectada"""
    entity_id: UUID = None
    """Diferencias en los datos"""
    diff: dict = None
    """Dirección IP"""
    ip: str = None
    """User agent"""
    user_agent: str = None

class AuditLogUpdate(BaseUpdateSchema):
    """ID de la empresa propietaria"""
    company_id: Optional[UUID] = None
    """ID del usuario que realizó la acción"""
    actor_user_id: Optional[UUID] = None
    """Acción realizada"""
    action: Optional[str] = None
    """Entidad afectada"""
    entity: Optional[str] = None
    """ID de la entidad afectada"""
    entity_id: Optional[UUID] = None
    """Diferencias en los datos"""
    diff: Optional[dict] = None
    """Dirección IP"""
    ip: Optional[str] = None
    """User agent"""
    user_agent: Optional[str] = None

class AuditLogResponse(BaseResponseSchema):
    """Identificador único"""
    id: UUID
    """ID de la empresa propietaria"""
    company_id: UUID
    """ID del usuario que realizó la acción"""
    actor_user_id: UUID
    """Acción realizada"""
    action: str
    """Entidad afectada"""
    entity: str
    """ID de la entidad afectada"""
    entity_id: UUID
    """Diferencias en los datos"""
    diff: dict
    """Dirección IP"""
    ip: str
    """User agent"""
    user_agent: str
    """Fecha de creación"""
    created_at: datetime

class AuditLogListResponse(BaseModel):
    items: List[AuditLogResponse]
    total: int
    page: int
    limit: int

from pydantic import BaseModel
from typing import Optional

class LoginRequest(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str
    first_name: str
    last_name: str

class TokenData(BaseModel):
    user_id: Optional[str] = None
    email: Optional[str] = None
    roles: Optional[List[str]] = None