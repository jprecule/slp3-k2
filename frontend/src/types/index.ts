// Tipos generados automáticamente
// Generated from data-model.json

// Tipos generados automáticamente
// Generated from data-model.json

export interface BaseEntity {
  id: string;
  is_active: boolean;
  created_at: string;
  updated_at?: string;
}

export interface PaginationParams {
  page?: number;
  limit?: number;
  skip?: number;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  limit: number;
}

export interface ApiResponse<T> {
  data: T;
  status: number;
  message?: string;
}

export interface ApiError {
  detail: string;
  status_code: number;
}

export interface Company extends BaseEntity {
  /** Identificador único de la empresa */
  id: string;
  /** Nombre de la empresa */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la empresa */
  status: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateCompany {
  /** Nombre de la empresa */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la empresa */
  status: string;
}

export interface UpdateCompany {
  /** Nombre de la empresa */
  name?: string;
  /** Slug único para URLs */
  slug?: string;
  /** Estado de la empresa */
  status?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface CompanyListResponse extends PaginatedResponse<Company> {
  // Lista paginada de Company
}

export interface User extends BaseEntity {
  /** Identificador único del usuario */
  id: string;
  /** ID de la empresa a la que pertenece */
  companyId: string;
  /** ID del rol del usuario */
  roleId: string;
  /** Email del usuario */
  email: string;
  /** Nombre completo del usuario */
  name: string;
  /** Hash de la contraseña (opcional para SSO) */
  passwordHash?: string;
  /** Indica si el usuario está activo */
  isActive: boolean;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateUser {
  /** ID de la empresa a la que pertenece */
  companyId: string;
  /** ID del rol del usuario */
  roleId: string;
  /** Email del usuario */
  email: string;
  /** Nombre completo del usuario */
  name: string;
  /** Hash de la contraseña (opcional para SSO) */
  passwordHash?: string;
  /** Indica si el usuario está activo */
  isActive: boolean;
}

export interface UpdateUser {
  /** ID de la empresa a la que pertenece */
  companyId?: string;
  /** ID del rol del usuario */
  roleId?: string;
  /** Email del usuario */
  email?: string;
  /** Nombre completo del usuario */
  name?: string;
  /** Hash de la contraseña (opcional para SSO) */
  passwordHash?: string;
  /** Indica si el usuario está activo */
  isActive?: boolean;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface UserListResponse extends PaginatedResponse<User> {
  // Lista paginada de User
}

export interface Role extends BaseEntity {
  /** Identificador único del rol */
  id: string;
  /** Clave única del rol */
  key: string;
  /** Nombre del rol */
  name: string;
  /** Descripción del rol */
  description?: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateRole {
  /** Clave única del rol */
  key: string;
  /** Nombre del rol */
  name: string;
  /** Descripción del rol */
  description?: string;
}

export interface UpdateRole {
  /** Clave única del rol */
  key?: string;
  /** Nombre del rol */
  name?: string;
  /** Descripción del rol */
  description?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface RoleListResponse extends PaginatedResponse<Role> {
  // Lista paginada de Role
}

export interface Campaign extends BaseEntity {
  /** Identificador único de la campaña */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Nombre de la campaña */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la campaña */
  status: string;
  /** Fecha de inicio de la campaña */
  startsOn?: any;
  /** Fecha de fin de la campaña */
  endsOn?: any;
  /** Metadatos adicionales de la campaña */
  metadata?: Record<string, any>;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateCampaign {
  /** ID de la empresa propietaria */
  companyId: string;
  /** Nombre de la campaña */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la campaña */
  status: string;
  /** Fecha de inicio de la campaña */
  startsOn?: any;
  /** Fecha de fin de la campaña */
  endsOn?: any;
  /** Metadatos adicionales de la campaña */
  metadata?: Record<string, any>;
}

export interface UpdateCampaign {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Nombre de la campaña */
  name?: string;
  /** Slug único para URLs */
  slug?: string;
  /** Estado de la campaña */
  status?: string;
  /** Fecha de inicio de la campaña */
  startsOn?: any;
  /** Fecha de fin de la campaña */
  endsOn?: any;
  /** Metadatos adicionales de la campaña */
  metadata?: Record<string, any>;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface CampaignListResponse extends PaginatedResponse<Campaign> {
  // Lista paginada de Campaign
}

export interface Landing extends BaseEntity {
  /** Identificador único de la landing */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña asociada */
  campaignId: string;
  /** Nombre interno de la landing */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la landing */
  status: string;
  /** Dominio personalizado (opcional) */
  domain?: string;
  /** Ruta de la landing */
  routePath: string;
  /** Título de la página (HTML <title>) */
  pageTitle: string;
  /** Meta descripción para SEO */
  metaDescription?: string;
  /** Meta keywords para SEO */
  metaKeywords?: string;
  /** Título para Open Graph (Facebook, LinkedIn) */
  ogTitle?: string;
  /** Descripción para Open Graph */
  ogDescription?: string;
  /** URL de imagen para Open Graph (RRSS) */
  ogImageUrl?: string;
  /** Ancho de imagen OG en píxeles */
  ogImageWidth?: number;
  /** Alto de imagen OG en píxeles */
  ogImageHeight?: number;
  /** Tipo de Twitter Card */
  twitterCard?: string;
  /** Handle de Twitter del sitio (@usuario) */
  twitterSite?: string;
  /** Handle de Twitter del creador (@usuario) */
  twitterCreator?: string;
  /** URL del favicon */
  faviconUrl?: string;
  /** URL del icono para Apple Touch */
  appleTouchIconUrl?: string;
  /** Estructura rígida del layout (posiciones de assets) */
  structure: Record<string, any>;
  /** Contenido de textos (H1, CTA, etc.) */
  content: Record<string, any>;
  /** HTML plano generado automáticamente */
  generatedHtml?: string;
  /** Código único para URL pública */
  uniqueCode?: string;
  /** URL pública para RRSS */
  publicUrl?: string;
  /** Estado de publicación */
  isPublished: boolean;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateLanding {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña asociada */
  campaignId: string;
  /** Nombre interno de la landing */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la landing */
  status: string;
  /** Dominio personalizado (opcional) */
  domain?: string;
  /** Ruta de la landing */
  routePath: string;
  /** Título de la página (HTML <title>) */
  pageTitle: string;
  /** Meta descripción para SEO */
  metaDescription?: string;
  /** Meta keywords para SEO */
  metaKeywords?: string;
  /** Título para Open Graph (Facebook, LinkedIn) */
  ogTitle?: string;
  /** Descripción para Open Graph */
  ogDescription?: string;
  /** URL de imagen para Open Graph (RRSS) */
  ogImageUrl?: string;
  /** Ancho de imagen OG en píxeles */
  ogImageWidth?: number;
  /** Alto de imagen OG en píxeles */
  ogImageHeight?: number;
  /** Tipo de Twitter Card */
  twitterCard?: string;
  /** Handle de Twitter del sitio (@usuario) */
  twitterSite?: string;
  /** Handle de Twitter del creador (@usuario) */
  twitterCreator?: string;
  /** URL del favicon */
  faviconUrl?: string;
  /** URL del icono para Apple Touch */
  appleTouchIconUrl?: string;
  /** Estructura rígida del layout (posiciones de assets) */
  structure: Record<string, any>;
  /** Contenido de textos (H1, CTA, etc.) */
  content: Record<string, any>;
  /** HTML plano generado automáticamente */
  generatedHtml?: string;
  /** Código único para URL pública */
  uniqueCode?: string;
  /** URL pública para RRSS */
  publicUrl?: string;
  /** Estado de publicación */
  isPublished: boolean;
}

export interface UpdateLanding {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la campaña asociada */
  campaignId?: string;
  /** Nombre interno de la landing */
  name?: string;
  /** Slug único para URLs */
  slug?: string;
  /** Estado de la landing */
  status?: string;
  /** Dominio personalizado (opcional) */
  domain?: string;
  /** Ruta de la landing */
  routePath?: string;
  /** Título de la página (HTML <title>) */
  pageTitle?: string;
  /** Meta descripción para SEO */
  metaDescription?: string;
  /** Meta keywords para SEO */
  metaKeywords?: string;
  /** Título para Open Graph (Facebook, LinkedIn) */
  ogTitle?: string;
  /** Descripción para Open Graph */
  ogDescription?: string;
  /** URL de imagen para Open Graph (RRSS) */
  ogImageUrl?: string;
  /** Ancho de imagen OG en píxeles */
  ogImageWidth?: number;
  /** Alto de imagen OG en píxeles */
  ogImageHeight?: number;
  /** Tipo de Twitter Card */
  twitterCard?: string;
  /** Handle de Twitter del sitio (@usuario) */
  twitterSite?: string;
  /** Handle de Twitter del creador (@usuario) */
  twitterCreator?: string;
  /** URL del favicon */
  faviconUrl?: string;
  /** URL del icono para Apple Touch */
  appleTouchIconUrl?: string;
  /** Estructura rígida del layout (posiciones de assets) */
  structure?: Record<string, any>;
  /** Contenido de textos (H1, CTA, etc.) */
  content?: Record<string, any>;
  /** HTML plano generado automáticamente */
  generatedHtml?: string;
  /** Código único para URL pública */
  uniqueCode?: string;
  /** URL pública para RRSS */
  publicUrl?: string;
  /** Estado de publicación */
  isPublished?: boolean;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface LandingListResponse extends PaginatedResponse<Landing> {
  // Lista paginada de Landing
}

export interface Asset extends BaseEntity {
  /** Identificador único del asset */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Tipo de asset */
  assetType: string;
  /** Nombre del archivo */
  filename: string;
  /** Tipo de contenido MIME */
  contentType: string;
  /** URI de almacenamiento (S3/minio o ruta) */
  storageUri: string;
  /** Checksum del archivo */
  checksum?: string;
  /** Ancho en píxeles (si es imagen) */
  width?: number;
  /** Alto en píxeles (si es imagen) */
  height?: number;
  /** Tamaño del archivo en bytes */
  fileSize: number;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateAsset {
  /** ID de la empresa propietaria */
  companyId: string;
  /** Tipo de asset */
  assetType: string;
  /** Nombre del archivo */
  filename: string;
  /** Tipo de contenido MIME */
  contentType: string;
  /** URI de almacenamiento (S3/minio o ruta) */
  storageUri: string;
  /** Checksum del archivo */
  checksum?: string;
  /** Ancho en píxeles (si es imagen) */
  width?: number;
  /** Alto en píxeles (si es imagen) */
  height?: number;
  /** Tamaño del archivo en bytes */
  fileSize: number;
}

export interface UpdateAsset {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Tipo de asset */
  assetType?: string;
  /** Nombre del archivo */
  filename?: string;
  /** Tipo de contenido MIME */
  contentType?: string;
  /** URI de almacenamiento (S3/minio o ruta) */
  storageUri?: string;
  /** Checksum del archivo */
  checksum?: string;
  /** Ancho en píxeles (si es imagen) */
  width?: number;
  /** Alto en píxeles (si es imagen) */
  height?: number;
  /** Tamaño del archivo en bytes */
  fileSize?: number;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface AssetListResponse extends PaginatedResponse<Asset> {
  // Lista paginada de Asset
}

export interface LandingAsset extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la landing */
  landingId: string;
  /** ID del asset */
  assetId: string;
  /** Posición en el layout */
  position?: number;
  /** Tipo de uso del asset */
  usageType: string;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateLandingAsset {
  /** ID de la landing */
  landingId: string;
  /** ID del asset */
  assetId: string;
  /** Posición en el layout */
  position?: number;
  /** Tipo de uso del asset */
  usageType: string;
}

export interface UpdateLandingAsset {
  /** ID de la landing */
  landingId?: string;
  /** ID del asset */
  assetId?: string;
  /** Posición en el layout */
  position?: number;
  /** Tipo de uso del asset */
  usageType?: string;
}

export interface LandingAssetListResponse extends PaginatedResponse<LandingAsset> {
  // Lista paginada de LandingAsset
}

export interface LandingField extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la landing */
  landingId: string;
  /** Nombre del campo */
  fieldName: string;
  /** Tipo de campo */
  fieldType: string;
  /** Etiqueta del campo */
  label: string;
  /** Campo obligatorio */
  isRequired: boolean;
  /** Valor por defecto */
  defaultValue?: string;
  /** Texto de ayuda */
  helpText?: string;
  /** Posición en el formulario */
  position: number;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateLandingField {
  /** ID de la landing */
  landingId: string;
  /** Nombre del campo */
  fieldName: string;
  /** Tipo de campo */
  fieldType: string;
  /** Etiqueta del campo */
  label: string;
  /** Campo obligatorio */
  isRequired: boolean;
  /** Valor por defecto */
  defaultValue?: string;
  /** Texto de ayuda */
  helpText?: string;
  /** Posición en el formulario */
  position: number;
}

export interface UpdateLandingField {
  /** ID de la landing */
  landingId?: string;
  /** Nombre del campo */
  fieldName?: string;
  /** Tipo de campo */
  fieldType?: string;
  /** Etiqueta del campo */
  label?: string;
  /** Campo obligatorio */
  isRequired?: boolean;
  /** Valor por defecto */
  defaultValue?: string;
  /** Texto de ayuda */
  helpText?: string;
  /** Posición en el formulario */
  position?: number;
}

export interface LandingFieldListResponse extends PaginatedResponse<LandingField> {
  // Lista paginada de LandingField
}

export interface Lead extends BaseEntity {
  /** Identificador único del lead */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la landing donde se capturó el lead */
  landingId: string;
  /** Email del lead (campo base obligatorio) */
  email: string;
  /** Estado del lead */
  status: string;
  /** Nombre (si está en el formulario) */
  firstName?: string;
  /** Apellido (si está en el formulario) */
  lastName?: string;
  /** Teléfono (si está en el formulario) */
  phone?: string;
  /** Nombre de empresa (si está en el formulario) */
  companyName?: string;
  /** Cargo (si está en el formulario) */
  jobTitle?: string;
  /** Industria (si está en el formulario) */
  industry?: string;
  /** País (si está en el formulario) */
  country?: string;
  /** Ciudad (si está en el formulario) */
  city?: string;
  /** Sitio web (si está en el formulario) */
  website?: string;
  /** Presupuesto (si está en el formulario) */
  budget?: string;
  /** Mensaje/comentarios (si está en el formulario) */
  message?: string;
  /** Opt-in newsletter (si está en el formulario) */
  newsletterOptIn?: boolean;
  /** Opt-in marketing (si está en el formulario) */
  marketingOptIn?: boolean;
  /** Aceptación de política de privacidad */
  privacyPolicyAccepted?: boolean;
  /** Aceptación de términos y condiciones */
  termsAccepted?: boolean;
  /** Campos personalizados adicionales en formato JSON */
  customFields?: Record<string, any>;
  /** Dirección IP del visitante */
  ipAddress?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** UTM source */
  utmSource?: string;
  /** UTM medium */
  utmMedium?: string;
  /** UTM campaign */
  utmCampaign?: string;
  /** UTM term */
  utmTerm?: string;
  /** UTM content */
  utmContent?: string;
  /** URL de referencia */
  referrerUrl?: string;
  /** URL de la landing page donde se capturó */
  landingPageUrl?: string;
  /** Tipo de dispositivo */
  deviceType?: string;
  /** Navegador utilizado */
  browser?: string;
  /** Sistema operativo */
  operatingSystem?: string;
  /** Fecha y hora de envío del formulario */
  submittedAt: string;
  /** Fecha de creación del registro */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateLead {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la landing donde se capturó el lead */
  landingId: string;
  /** Email del lead (campo base obligatorio) */
  email: string;
  /** Estado del lead */
  status: string;
  /** Nombre (si está en el formulario) */
  firstName?: string;
  /** Apellido (si está en el formulario) */
  lastName?: string;
  /** Teléfono (si está en el formulario) */
  phone?: string;
  /** Nombre de empresa (si está en el formulario) */
  companyName?: string;
  /** Cargo (si está en el formulario) */
  jobTitle?: string;
  /** Industria (si está en el formulario) */
  industry?: string;
  /** País (si está en el formulario) */
  country?: string;
  /** Ciudad (si está en el formulario) */
  city?: string;
  /** Sitio web (si está en el formulario) */
  website?: string;
  /** Presupuesto (si está en el formulario) */
  budget?: string;
  /** Mensaje/comentarios (si está en el formulario) */
  message?: string;
  /** Opt-in newsletter (si está en el formulario) */
  newsletterOptIn?: boolean;
  /** Opt-in marketing (si está en el formulario) */
  marketingOptIn?: boolean;
  /** Aceptación de política de privacidad */
  privacyPolicyAccepted?: boolean;
  /** Aceptación de términos y condiciones */
  termsAccepted?: boolean;
  /** Campos personalizados adicionales en formato JSON */
  customFields?: Record<string, any>;
  /** Dirección IP del visitante */
  ipAddress?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** UTM source */
  utmSource?: string;
  /** UTM medium */
  utmMedium?: string;
  /** UTM campaign */
  utmCampaign?: string;
  /** UTM term */
  utmTerm?: string;
  /** UTM content */
  utmContent?: string;
  /** URL de referencia */
  referrerUrl?: string;
  /** URL de la landing page donde se capturó */
  landingPageUrl?: string;
  /** Tipo de dispositivo */
  deviceType?: string;
  /** Navegador utilizado */
  browser?: string;
  /** Sistema operativo */
  operatingSystem?: string;
  /** Fecha y hora de envío del formulario */
  submittedAt: string;
}

export interface UpdateLead {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la landing donde se capturó el lead */
  landingId?: string;
  /** Email del lead (campo base obligatorio) */
  email?: string;
  /** Estado del lead */
  status?: string;
  /** Nombre (si está en el formulario) */
  firstName?: string;
  /** Apellido (si está en el formulario) */
  lastName?: string;
  /** Teléfono (si está en el formulario) */
  phone?: string;
  /** Nombre de empresa (si está en el formulario) */
  companyName?: string;
  /** Cargo (si está en el formulario) */
  jobTitle?: string;
  /** Industria (si está en el formulario) */
  industry?: string;
  /** País (si está en el formulario) */
  country?: string;
  /** Ciudad (si está en el formulario) */
  city?: string;
  /** Sitio web (si está en el formulario) */
  website?: string;
  /** Presupuesto (si está en el formulario) */
  budget?: string;
  /** Mensaje/comentarios (si está en el formulario) */
  message?: string;
  /** Opt-in newsletter (si está en el formulario) */
  newsletterOptIn?: boolean;
  /** Opt-in marketing (si está en el formulario) */
  marketingOptIn?: boolean;
  /** Aceptación de política de privacidad */
  privacyPolicyAccepted?: boolean;
  /** Aceptación de términos y condiciones */
  termsAccepted?: boolean;
  /** Campos personalizados adicionales en formato JSON */
  customFields?: Record<string, any>;
  /** Dirección IP del visitante */
  ipAddress?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** UTM source */
  utmSource?: string;
  /** UTM medium */
  utmMedium?: string;
  /** UTM campaign */
  utmCampaign?: string;
  /** UTM term */
  utmTerm?: string;
  /** UTM content */
  utmContent?: string;
  /** URL de referencia */
  referrerUrl?: string;
  /** URL de la landing page donde se capturó */
  landingPageUrl?: string;
  /** Tipo de dispositivo */
  deviceType?: string;
  /** Navegador utilizado */
  browser?: string;
  /** Sistema operativo */
  operatingSystem?: string;
  /** Fecha y hora de envío del formulario */
  submittedAt?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface LeadListResponse extends PaginatedResponse<Lead> {
  // Lista paginada de Lead
}

export interface LeadEvent extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del lead */
  leadId: string;
  /** Tipo de evento */
  eventType: string;
  /** Datos adicionales del evento */
  data?: Record<string, any>;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateLeadEvent {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del lead */
  leadId: string;
  /** Tipo de evento */
  eventType: string;
  /** Datos adicionales del evento */
  data?: Record<string, any>;
}

export interface UpdateLeadEvent {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID del lead */
  leadId?: string;
  /** Tipo de evento */
  eventType?: string;
  /** Datos adicionales del evento */
  data?: Record<string, any>;
}

export interface LeadEventListResponse extends PaginatedResponse<LeadEvent> {
  // Lista paginada de LeadEvent
}

export interface Consent extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del lead (opcional) */
  leadId?: string;
  /** Tipo de consentimiento */
  consentType: string;
  /** Consentimiento otorgado */
  granted: boolean;
  /** Fecha de otorgamiento */
  grantedAt?: string;
  /** Fuente del consentimiento */
  source?: string;
  /** Evidencia del consentimiento */
  evidence?: Record<string, any>;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateConsent {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del lead (opcional) */
  leadId?: string;
  /** Tipo de consentimiento */
  consentType: string;
  /** Consentimiento otorgado */
  granted: boolean;
  /** Fecha de otorgamiento */
  grantedAt?: string;
  /** Fuente del consentimiento */
  source?: string;
  /** Evidencia del consentimiento */
  evidence?: Record<string, any>;
}

export interface UpdateConsent {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID del lead (opcional) */
  leadId?: string;
  /** Tipo de consentimiento */
  consentType?: string;
  /** Consentimiento otorgado */
  granted?: boolean;
  /** Fecha de otorgamiento */
  grantedAt?: string;
  /** Fuente del consentimiento */
  source?: string;
  /** Evidencia del consentimiento */
  evidence?: Record<string, any>;
}

export interface ConsentListResponse extends PaginatedResponse<Consent> {
  // Lista paginada de Consent
}

export interface CaptchaLog extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la landing */
  landingId: string;
  /** ID del lead (opcional) */
  leadId?: string;
  /** Proveedor de captcha */
  provider: string;
  /** Puntuación del captcha */
  score?: number;
  /** Hash del token */
  tokenHash?: string;
  /** Fecha de verificación */
  verifiedAt?: string;
  /** Dirección IP */
  ipAddress?: string;
  /** User agent */
  userAgent?: string;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateCaptchaLog {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la landing */
  landingId: string;
  /** ID del lead (opcional) */
  leadId?: string;
  /** Proveedor de captcha */
  provider: string;
  /** Puntuación del captcha */
  score?: number;
  /** Hash del token */
  tokenHash?: string;
  /** Fecha de verificación */
  verifiedAt?: string;
  /** Dirección IP */
  ipAddress?: string;
  /** User agent */
  userAgent?: string;
}

export interface UpdateCaptchaLog {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la landing */
  landingId?: string;
  /** ID del lead (opcional) */
  leadId?: string;
  /** Proveedor de captcha */
  provider?: string;
  /** Puntuación del captcha */
  score?: number;
  /** Hash del token */
  tokenHash?: string;
  /** Fecha de verificación */
  verifiedAt?: string;
  /** Dirección IP */
  ipAddress?: string;
  /** User agent */
  userAgent?: string;
}

export interface CaptchaLogListResponse extends PaginatedResponse<CaptchaLog> {
  // Lista paginada de CaptchaLog
}

export interface EmailTemplate extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Nombre de la plantilla */
  name: string;
  /** Asunto del email */
  subject: string;
  /** Cuerpo HTML del email */
  bodyHtml: string;
  /** Cuerpo texto plano del email */
  bodyText?: string;
  /** Adjuntos de la plantilla */
  attachments?: Record<string, any>;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateEmailTemplate {
  /** ID de la empresa propietaria */
  companyId: string;
  /** Nombre de la plantilla */
  name: string;
  /** Asunto del email */
  subject: string;
  /** Cuerpo HTML del email */
  bodyHtml: string;
  /** Cuerpo texto plano del email */
  bodyText?: string;
  /** Adjuntos de la plantilla */
  attachments?: Record<string, any>;
}

export interface UpdateEmailTemplate {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Nombre de la plantilla */
  name?: string;
  /** Asunto del email */
  subject?: string;
  /** Cuerpo HTML del email */
  bodyHtml?: string;
  /** Cuerpo texto plano del email */
  bodyText?: string;
  /** Adjuntos de la plantilla */
  attachments?: Record<string, any>;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface EmailTemplateListResponse extends PaginatedResponse<EmailTemplate> {
  // Lista paginada de EmailTemplate
}

export interface EmailQueue extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del lead destinatario */
  leadId: string;
  /** ID de la plantilla de email */
  templateId: string;
  /** Estado del email */
  status: string;
  /** ID del mensaje del proveedor */
  providerMsgId?: string;
  /** Número de intentos de envío */
  attempts: number;
  /** Último intento de envío */
  lastAttemptAt?: string;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateEmailQueue {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del lead destinatario */
  leadId: string;
  /** ID de la plantilla de email */
  templateId: string;
  /** Estado del email */
  status: string;
  /** ID del mensaje del proveedor */
  providerMsgId?: string;
  /** Número de intentos de envío */
  attempts: number;
  /** Último intento de envío */
  lastAttemptAt?: string;
}

export interface UpdateEmailQueue {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID del lead destinatario */
  leadId?: string;
  /** ID de la plantilla de email */
  templateId?: string;
  /** Estado del email */
  status?: string;
  /** ID del mensaje del proveedor */
  providerMsgId?: string;
  /** Número de intentos de envío */
  attempts?: number;
  /** Último intento de envío */
  lastAttemptAt?: string;
}

export interface EmailQueueListResponse extends PaginatedResponse<EmailQueue> {
  // Lista paginada de EmailQueue
}

export interface EmailSend extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la cola de email */
  emailQueueId: string;
  /** ID del lead destinatario */
  leadId: string;
  /** ID de la plantilla de email */
  templateId: string;
  /** Estado del envío */
  status: string;
  /** ID del mensaje del proveedor */
  providerMsgId?: string;
  /** Fecha de envío */
  sentAt?: string;
  /** Fecha de bounce */
  bouncedAt?: string;
  /** Fecha de apertura */
  openedAt?: string;
  /** Fecha de click */
  clickedAt?: string;
  /** Mensaje de error */
  errorMessage?: string;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateEmailSend {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la cola de email */
  emailQueueId: string;
  /** ID del lead destinatario */
  leadId: string;
  /** ID de la plantilla de email */
  templateId: string;
  /** Estado del envío */
  status: string;
  /** ID del mensaje del proveedor */
  providerMsgId?: string;
  /** Fecha de envío */
  sentAt?: string;
  /** Fecha de bounce */
  bouncedAt?: string;
  /** Fecha de apertura */
  openedAt?: string;
  /** Fecha de click */
  clickedAt?: string;
  /** Mensaje de error */
  errorMessage?: string;
}

export interface UpdateEmailSend {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la cola de email */
  emailQueueId?: string;
  /** ID del lead destinatario */
  leadId?: string;
  /** ID de la plantilla de email */
  templateId?: string;
  /** Estado del envío */
  status?: string;
  /** ID del mensaje del proveedor */
  providerMsgId?: string;
  /** Fecha de envío */
  sentAt?: string;
  /** Fecha de bounce */
  bouncedAt?: string;
  /** Fecha de apertura */
  openedAt?: string;
  /** Fecha de click */
  clickedAt?: string;
  /** Mensaje de error */
  errorMessage?: string;
}

export interface EmailSendListResponse extends PaginatedResponse<EmailSend> {
  // Lista paginada de EmailSend
}

export interface ExportJob extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Estado del trabajo */
  status: string;
  /** Filtros aplicados */
  filters?: Record<string, any>;
  /** URI del archivo generado */
  fileUri?: string;
  /** ID del usuario que creó el trabajo */
  createdBy: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de finalización */
  finishedAt?: string;
}

export interface CreateExportJob {
  /** ID de la empresa propietaria */
  companyId: string;
  /** Estado del trabajo */
  status: string;
  /** Filtros aplicados */
  filters?: Record<string, any>;
  /** URI del archivo generado */
  fileUri?: string;
  /** ID del usuario que creó el trabajo */
  createdBy: string;
  /** Fecha de finalización */
  finishedAt?: string;
}

export interface UpdateExportJob {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Estado del trabajo */
  status?: string;
  /** Filtros aplicados */
  filters?: Record<string, any>;
  /** URI del archivo generado */
  fileUri?: string;
  /** ID del usuario que creó el trabajo */
  createdBy?: string;
  /** Fecha de finalización */
  finishedAt?: string;
}

export interface ExportJobListResponse extends PaginatedResponse<ExportJob> {
  // Lista paginada de ExportJob
}

export interface MetricsDaily extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la landing (opcional) */
  landingId?: string;
  /** Fecha de las métricas */
  date: any;
  /** Número de vistas */
  views: number;
  /** Número de vistas del formulario */
  formViews: number;
  /** Número de envíos */
  submissions: number;
  /** Número de emails enviados */
  emailsSent: number;
  /** Número de bounces */
  bounces: number;
  /** Tasa de conversión */
  conversionRate?: number;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateMetricsDaily {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la landing (opcional) */
  landingId?: string;
  /** Fecha de las métricas */
  date: any;
  /** Número de vistas */
  views: number;
  /** Número de vistas del formulario */
  formViews: number;
  /** Número de envíos */
  submissions: number;
  /** Número de emails enviados */
  emailsSent: number;
  /** Número de bounces */
  bounces: number;
  /** Tasa de conversión */
  conversionRate?: number;
}

export interface UpdateMetricsDaily {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la landing (opcional) */
  landingId?: string;
  /** Fecha de las métricas */
  date?: any;
  /** Número de vistas */
  views?: number;
  /** Número de vistas del formulario */
  formViews?: number;
  /** Número de envíos */
  submissions?: number;
  /** Número de emails enviados */
  emailsSent?: number;
  /** Número de bounces */
  bounces?: number;
  /** Tasa de conversión */
  conversionRate?: number;
}

export interface MetricsDailyListResponse extends PaginatedResponse<MetricsDaily> {
  // Lista paginada de MetricsDaily
}

export interface AuditLog extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del usuario que realizó la acción */
  actorUserId?: string;
  /** Acción realizada */
  action: string;
  /** Entidad afectada */
  entity: string;
  /** ID de la entidad afectada */
  entityId?: string;
  /** Diferencias en los datos */
  diff?: Record<string, any>;
  /** Dirección IP */
  ip?: string;
  /** User agent */
  userAgent?: string;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateAuditLog {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID del usuario que realizó la acción */
  actorUserId?: string;
  /** Acción realizada */
  action: string;
  /** Entidad afectada */
  entity: string;
  /** ID de la entidad afectada */
  entityId?: string;
  /** Diferencias en los datos */
  diff?: Record<string, any>;
  /** Dirección IP */
  ip?: string;
  /** User agent */
  userAgent?: string;
}

export interface UpdateAuditLog {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID del usuario que realizó la acción */
  actorUserId?: string;
  /** Acción realizada */
  action?: string;
  /** Entidad afectada */
  entity?: string;
  /** ID de la entidad afectada */
  entityId?: string;
  /** Diferencias en los datos */
  diff?: Record<string, any>;
  /** Dirección IP */
  ip?: string;
  /** User agent */
  userAgent?: string;
}

export interface AuditLogListResponse extends PaginatedResponse<AuditLog> {
  // Lista paginada de AuditLog
}

// Tipos de autenticación
export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  expires_in: number;
  user: User;
}

export interface RegisterRequest {
  username: string;
  email: string;
  password: string;
  first_name: string;
  last_name: string;
}

export interface TokenData {
  user_id?: string;
  email?: string;
  roles?: string[];
}

export interface AuthState {
  isAuthenticated: boolean;
  user: User | null;
  token: string | null;
  loading: boolean;
  error: string | null;
}

// Tipos de formularios
export interface FormField {
  name: string;
  type: 'text' | 'email' | 'password' | 'number' | 'checkbox' | 'select' | 'textarea' | 'date';
  label: string;
  placeholder?: string;
  required?: boolean;
  validation?: {
    min?: number;
    max?: number;
    minLength?: number;
    maxLength?: number;
    pattern?: string;
    message?: string;
  };
  options?: Array<{ value: string; label: string }>;
}

export interface FormState {
  values: Record<string, any>;
  errors: Record<string, string>;
  touched: Record<string, boolean>;
  isSubmitting: boolean;
  isValid: boolean;
}

export interface FormProps {
  initialValues: Record<string, any>;
  onSubmit: (values: Record<string, any>) => void;
  validation?: (values: Record<string, any>) => Record<string, string>;
  fields: FormField[];
}

// Tipos de tablas
export interface TableColumn {
  key: string;
  title: string;
  dataIndex: string;
  sorter?: boolean;
  filterable?: boolean;
  render?: (value: any, record: any) => React.ReactNode;
}

export interface TableProps {
  columns: TableColumn[];
  data: any[];
  loading?: boolean;
  pagination?: {
    current: number;
    pageSize: number;
    total: number;
    onChange: (page: number, pageSize: number) => void;
  };
  rowKey: string;
  onRow?: (record: any) => {
    onClick?: () => void;
    onDoubleClick?: () => void;
  };
}

export interface TableState {
  data: any[];
  loading: boolean;
  pagination: {
    current: number;
    pageSize: number;
    total: number;
  };
  filters: Record<string, any>;
  sorter: {
    field: string;
    order: 'ascend' | 'descend';
  } | null;
}