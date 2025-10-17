// Tipos para ExportJob entity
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

export interface ExportJob extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Estado del trabajo */
  status: string;
  /** Filtros aplicados */
  filters?: Record<string, any>;
  /** URI del archivo generado */
  fileUri?: string;
  /** ID del usuario que creó el trabajo */
  createdBy: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de finalización */
  finishedAt?: string;
}

export interface CreateExportJob {
  /** ID de la empresa propietaria */
  companyId: string;
  /** Estado del trabajo */
  status: string;
  /** Filtros aplicados */
  filters?: Record<string, any>;
  /** URI del archivo generado */
  fileUri?: string;
  /** ID del usuario que creó el trabajo */
  createdBy: string;
  /** Fecha de finalización */
  finishedAt?: string;
}

export interface UpdateExportJob {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Estado del trabajo */
  status?: string;
  /** Filtros aplicados */
  filters?: Record<string, any>;
  /** URI del archivo generado */
  fileUri?: string;
  /** ID del usuario que creó el trabajo */
  createdBy?: string;
  /** Fecha de finalización */
  finishedAt?: string;
}

export interface ExportJobListResponse extends PaginatedResponse<ExportJob> {
  // Lista paginada de ExportJob
}