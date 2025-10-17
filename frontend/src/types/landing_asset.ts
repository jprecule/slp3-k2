// Tipos para LandingAsset entity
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

export interface LandingAsset extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la landing */
  landingId: string;
  /** ID del asset */
  assetId: string;
  /** Posición en el layout */
  position?: number;
  /** Tipo de uso del asset */
  usageType: string;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateLandingAsset {
  /** ID de la landing */
  landingId: string;
  /** ID del asset */
  assetId: string;
  /** Posición en el layout */
  position?: number;
  /** Tipo de uso del asset */
  usageType: string;
}

export interface UpdateLandingAsset {
  /** ID de la landing */
  landingId?: string;
  /** ID del asset */
  assetId?: string;
  /** Posición en el layout */
  position?: number;
  /** Tipo de uso del asset */
  usageType?: string;
}

export interface LandingAssetListResponse extends PaginatedResponse<LandingAsset> {
  // Lista paginada de LandingAsset
}