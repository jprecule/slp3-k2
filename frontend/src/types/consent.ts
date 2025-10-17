// Tipos para Consent entity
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