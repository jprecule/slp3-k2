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
  /** ID de la campaña */
  campaignId: string;
  /** ID del landing */
  landingId: string;
  /** Estado del lead */
  status: string;
  /** Email del lead */
  email: string;
  /** IP del visitante */
  ip?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** Parámetros UTM de tracking */
  utm?: string;
  /** Datos geográficos del visitante */
  geo?: string;
  /** Fecha de envío del formulario */
  submittedAt: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateLead {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña */
  campaignId: string;
  /** ID del landing */
  landingId: string;
  /** Estado del lead */
  status: string;
  /** Email del lead */
  email: string;
  /** IP del visitante */
  ip?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** Parámetros UTM de tracking */
  utm?: string;
  /** Datos geográficos del visitante */
  geo?: string;
  /** Fecha de envío del formulario */
  submittedAt: string;
}

export interface UpdateLead {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la campaña */
  campaignId?: string;
  /** ID del landing */
  landingId?: string;
  /** Estado del lead */
  status?: string;
  /** Email del lead */
  email?: string;
  /** IP del visitante */
  ip?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** Parámetros UTM de tracking */
  utm?: string;
  /** Datos geográficos del visitante */
  geo?: string;
  /** Fecha de envío del formulario */
  submittedAt?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface LeadListResponse extends PaginatedResponse<Lead> {
  // Lista paginada de Lead
}