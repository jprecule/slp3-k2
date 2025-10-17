// Tipos para Asset entity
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

export interface Asset extends BaseEntity {
  /** Identificador único del asset */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Tipo de asset */
  assetType: string;
  /** Nombre del archivo */
  filename: string;
  /** Tipo de contenido MIME */
  contentType: string;
  /** URI de almacenamiento (S3/minio o ruta) */
  storageUri: string;
  /** Checksum del archivo */
  checksum?: string;
  /** Ancho en píxeles (si es imagen) */
  width?: number;
  /** Alto en píxeles (si es imagen) */
  height?: number;
  /** Tamaño del archivo en bytes */
  fileSize: number;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateAsset {
  /** ID de la empresa propietaria */
  companyId: string;
  /** Tipo de asset */
  assetType: string;
  /** Nombre del archivo */
  filename: string;
  /** Tipo de contenido MIME */
  contentType: string;
  /** URI de almacenamiento (S3/minio o ruta) */
  storageUri: string;
  /** Checksum del archivo */
  checksum?: string;
  /** Ancho en píxeles (si es imagen) */
  width?: number;
  /** Alto en píxeles (si es imagen) */
  height?: number;
  /** Tamaño del archivo en bytes */
  fileSize: number;
}

export interface UpdateAsset {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Tipo de asset */
  assetType?: string;
  /** Nombre del archivo */
  filename?: string;
  /** Tipo de contenido MIME */
  contentType?: string;
  /** URI de almacenamiento (S3/minio o ruta) */
  storageUri?: string;
  /** Checksum del archivo */
  checksum?: string;
  /** Ancho en píxeles (si es imagen) */
  width?: number;
  /** Alto en píxeles (si es imagen) */
  height?: number;
  /** Tamaño del archivo en bytes */
  fileSize?: number;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface AssetListResponse extends PaginatedResponse<Asset> {
  // Lista paginada de Asset
}