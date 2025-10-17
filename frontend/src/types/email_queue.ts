// Tipos para EmailQueue entity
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