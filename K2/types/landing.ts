// Tipos para Landing entity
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

export interface Landing extends BaseEntity {
  /** Identificador único del landing */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña asociada */
  campaignId: string;
  /** Dominio del landing */
  domain: string;
  /** Ruta del landing */
  routePath: string;
  /** ID de la versión actual publicada */
  currentVersionId?: string;
  /** Metadatos SEO (title, description, og:image, etc.) */
  seo?: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateLanding {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña asociada */
  campaignId: string;
  /** Dominio del landing */
  domain: string;
  /** Ruta del landing */
  routePath: string;
  /** ID de la versión actual publicada */
  currentVersionId?: string;
  /** Metadatos SEO (title, description, og:image, etc.) */
  seo?: string;
}

export interface UpdateLanding {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la campaña asociada */
  campaignId?: string;
  /** Dominio del landing */
  domain?: string;
  /** Ruta del landing */
  routePath?: string;
  /** ID de la versión actual publicada */
  currentVersionId?: string;
  /** Metadatos SEO (title, description, og:image, etc.) */
  seo?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface LandingListResponse extends PaginatedResponse<Landing> {
  // Lista paginada de Landing
}