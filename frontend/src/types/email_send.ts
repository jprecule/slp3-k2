// Tipos para EmailSend entity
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