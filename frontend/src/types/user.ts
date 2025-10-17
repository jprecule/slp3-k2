// Tipos para User entity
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

export interface User extends BaseEntity {
  /** Identificador único del usuario */
  id: string;
  /** ID de la empresa a la que pertenece */
  companyId: string;
  /** ID del rol del usuario */
  roleId: string;
  /** Email del usuario */
  email: string;
  /** Nombre completo del usuario */
  name: string;
  /** Hash de la contraseña (opcional para SSO) */
  passwordHash?: string;
  /** Indica si el usuario está activo */
  isActive: boolean;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateUser {
  /** ID de la empresa a la que pertenece */
  companyId: string;
  /** ID del rol del usuario */
  roleId: string;
  /** Email del usuario */
  email: string;
  /** Nombre completo del usuario */
  name: string;
  /** Hash de la contraseña (opcional para SSO) */
  passwordHash?: string;
  /** Indica si el usuario está activo */
  isActive: boolean;
}

export interface UpdateUser {
  /** ID de la empresa a la que pertenece */
  companyId?: string;
  /** ID del rol del usuario */
  roleId?: string;
  /** Email del usuario */
  email?: string;
  /** Nombre completo del usuario */
  name?: string;
  /** Hash de la contraseña (opcional para SSO) */
  passwordHash?: string;
  /** Indica si el usuario está activo */
  isActive?: boolean;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface UserListResponse extends PaginatedResponse<User> {
  // Lista paginada de User
}