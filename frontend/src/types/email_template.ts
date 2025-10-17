// Tipos para EmailTemplate entity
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