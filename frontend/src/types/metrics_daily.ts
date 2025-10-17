// Tipos para MetricsDaily entity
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