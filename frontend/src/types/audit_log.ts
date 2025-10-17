// Tipos para AuditLog entity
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