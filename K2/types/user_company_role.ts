// Tipos para UserCompanyRole entity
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

export interface UserCompanyRole extends BaseEntity {
  /** Identificador único de la asignación */
  id: string;
  /** ID de la empresa */
  companyId: string;
  /** ID del usuario */
  userId: string;
  /** ID del rol */
  roleId: string;
  /** Fecha de asignación */
  createdAt: string;
}

export interface CreateUserCompanyRole {
  /** ID de la empresa */
  companyId: string;
  /** ID del usuario */
  userId: string;
  /** ID del rol */
  roleId: string;
}

export interface UpdateUserCompanyRole {
  /** ID de la empresa */
  companyId?: string;
  /** ID del usuario */
  userId?: string;
  /** ID del rol */
  roleId?: string;
}

export interface UserCompanyRoleListResponse extends PaginatedResponse<UserCompanyRole> {
  // Lista paginada de UserCompanyRole
}