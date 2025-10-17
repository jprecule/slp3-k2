// Tipos para Company entity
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

export interface Company extends BaseEntity {
  /** Identificador único de la empresa */
  id: string;
  /** Nombre de la empresa */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la empresa */
  status: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateCompany {
  /** Nombre de la empresa */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la empresa */
  status: string;
}

export interface UpdateCompany {
  /** Nombre de la empresa */
  name?: string;
  /** Slug único para URLs */
  slug?: string;
  /** Estado de la empresa */
  status?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface CompanyListResponse extends PaginatedResponse<Company> {
  // Lista paginada de Company
}