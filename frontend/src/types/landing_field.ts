// Tipos para LandingField entity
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

export interface LandingField extends BaseEntity {
  /** Identificador único */
  id: string;
  /** ID de la landing */
  landingId: string;
  /** Nombre del campo */
  fieldName: string;
  /** Tipo de campo */
  fieldType: string;
  /** Etiqueta del campo */
  label: string;
  /** Campo obligatorio */
  isRequired: boolean;
  /** Valor por defecto */
  defaultValue?: string;
  /** Texto de ayuda */
  helpText?: string;
  /** Posición en el formulario */
  position: number;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateLandingField {
  /** ID de la landing */
  landingId: string;
  /** Nombre del campo */
  fieldName: string;
  /** Tipo de campo */
  fieldType: string;
  /** Etiqueta del campo */
  label: string;
  /** Campo obligatorio */
  isRequired: boolean;
  /** Valor por defecto */
  defaultValue?: string;
  /** Texto de ayuda */
  helpText?: string;
  /** Posición en el formulario */
  position: number;
}

export interface UpdateLandingField {
  /** ID de la landing */
  landingId?: string;
  /** Nombre del campo */
  fieldName?: string;
  /** Tipo de campo */
  fieldType?: string;
  /** Etiqueta del campo */
  label?: string;
  /** Campo obligatorio */
  isRequired?: boolean;
  /** Valor por defecto */
  defaultValue?: string;
  /** Texto de ayuda */
  helpText?: string;
  /** Posición en el formulario */
  position?: number;
}

export interface LandingFieldListResponse extends PaginatedResponse<LandingField> {
  // Lista paginada de LandingField
}