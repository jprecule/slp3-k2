// Tipos para Lead entity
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