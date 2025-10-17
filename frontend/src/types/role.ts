// Tipos para Role entity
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

export interface Role extends BaseEntity {
  /** Identificador único del rol */
  id: string;
  /** Clave única del rol */
  key: string;
  /** Nombre del rol */
  name: string;
  /** Descripción del rol */
  description?: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateRole {
  /** Clave única del rol */
  key: string;
  /** Nombre del rol */
  name: string;
  /** Descripción del rol */
  description?: string;
}

export interface UpdateRole {
  /** Clave única del rol */
  key?: string;
  /** Nombre del rol */
  name?: string;
  /** Descripción del rol */
  description?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface RoleListResponse extends PaginatedResponse<Role> {
  // Lista paginada de Role
}