// Tipos para Campaign entity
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

export interface Campaign extends BaseEntity {
  /** Identificador único de la campaña */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Nombre de la campaña */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la campaña */
  status: string;
  /** Fecha de inicio de la campaña */
  startsOn?: any;
  /** Fecha de fin de la campaña */
  endsOn?: any;
  /** Metadatos adicionales de la campaña */
  metadata?: Record<string, any>;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateCampaign {
  /** ID de la empresa propietaria */
  companyId: string;
  /** Nombre de la campaña */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la campaña */
  status: string;
  /** Fecha de inicio de la campaña */
  startsOn?: any;
  /** Fecha de fin de la campaña */
  endsOn?: any;
  /** Metadatos adicionales de la campaña */
  metadata?: Record<string, any>;
}

export interface UpdateCampaign {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Nombre de la campaña */
  name?: string;
  /** Slug único para URLs */
  slug?: string;
  /** Estado de la campaña */
  status?: string;
  /** Fecha de inicio de la campaña */
  startsOn?: any;
  /** Fecha de fin de la campaña */
  endsOn?: any;
  /** Metadatos adicionales de la campaña */
  metadata?: Record<string, any>;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface CampaignListResponse extends PaginatedResponse<Campaign> {
  // Lista paginada de Campaign
}