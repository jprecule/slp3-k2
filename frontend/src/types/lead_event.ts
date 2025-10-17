// Tipos para LeadEvent entity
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