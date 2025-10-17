// Tipos para CaptchaLog entity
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