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
  /** Identificador único de la landing */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña asociada */
  campaignId: string;
  /** Nombre interno de la landing */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la landing */
  status: string;
  /** Dominio personalizado (opcional) */
  domain?: string;
  /** Ruta de la landing */
  routePath: string;
  /** Título de la página (HTML <title>) */
  pageTitle: string;
  /** Meta descripción para SEO */
  metaDescription?: string;
  /** Meta keywords para SEO */
  metaKeywords?: string;
  /** Título para Open Graph (Facebook, LinkedIn) */
  ogTitle?: string;
  /** Descripción para Open Graph */
  ogDescription?: string;
  /** URL de imagen para Open Graph (RRSS) */
  ogImageUrl?: string;
  /** Ancho de imagen OG en píxeles */
  ogImageWidth?: number;
  /** Alto de imagen OG en píxeles */
  ogImageHeight?: number;
  /** Tipo de Twitter Card */
  twitterCard?: string;
  /** Handle de Twitter del sitio (@usuario) */
  twitterSite?: string;
  /** Handle de Twitter del creador (@usuario) */
  twitterCreator?: string;
  /** URL del favicon */
  faviconUrl?: string;
  /** URL del icono para Apple Touch */
  appleTouchIconUrl?: string;
  /** Estructura rígida del layout (posiciones de assets) */
  structure: Record<string, any>;
  /** Contenido de textos (H1, CTA, etc.) */
  content: Record<string, any>;
  /** HTML plano generado automáticamente */
  generatedHtml?: string;
  /** Código único para URL pública */
  uniqueCode?: string;
  /** URL pública para RRSS */
  publicUrl?: string;
  /** Estado de publicación */
  isPublished: boolean;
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
  /** Nombre interno de la landing */
  name: string;
  /** Slug único para URLs */
  slug: string;
  /** Estado de la landing */
  status: string;
  /** Dominio personalizado (opcional) */
  domain?: string;
  /** Ruta de la landing */
  routePath: string;
  /** Título de la página (HTML <title>) */
  pageTitle: string;
  /** Meta descripción para SEO */
  metaDescription?: string;
  /** Meta keywords para SEO */
  metaKeywords?: string;
  /** Título para Open Graph (Facebook, LinkedIn) */
  ogTitle?: string;
  /** Descripción para Open Graph */
  ogDescription?: string;
  /** URL de imagen para Open Graph (RRSS) */
  ogImageUrl?: string;
  /** Ancho de imagen OG en píxeles */
  ogImageWidth?: number;
  /** Alto de imagen OG en píxeles */
  ogImageHeight?: number;
  /** Tipo de Twitter Card */
  twitterCard?: string;
  /** Handle de Twitter del sitio (@usuario) */
  twitterSite?: string;
  /** Handle de Twitter del creador (@usuario) */
  twitterCreator?: string;
  /** URL del favicon */
  faviconUrl?: string;
  /** URL del icono para Apple Touch */
  appleTouchIconUrl?: string;
  /** Estructura rígida del layout (posiciones de assets) */
  structure: Record<string, any>;
  /** Contenido de textos (H1, CTA, etc.) */
  content: Record<string, any>;
  /** HTML plano generado automáticamente */
  generatedHtml?: string;
  /** Código único para URL pública */
  uniqueCode?: string;
  /** URL pública para RRSS */
  publicUrl?: string;
  /** Estado de publicación */
  isPublished: boolean;
}

export interface UpdateLanding {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la campaña asociada */
  campaignId?: string;
  /** Nombre interno de la landing */
  name?: string;
  /** Slug único para URLs */
  slug?: string;
  /** Estado de la landing */
  status?: string;
  /** Dominio personalizado (opcional) */
  domain?: string;
  /** Ruta de la landing */
  routePath?: string;
  /** Título de la página (HTML <title>) */
  pageTitle?: string;
  /** Meta descripción para SEO */
  metaDescription?: string;
  /** Meta keywords para SEO */
  metaKeywords?: string;
  /** Título para Open Graph (Facebook, LinkedIn) */
  ogTitle?: string;
  /** Descripción para Open Graph */
  ogDescription?: string;
  /** URL de imagen para Open Graph (RRSS) */
  ogImageUrl?: string;
  /** Ancho de imagen OG en píxeles */
  ogImageWidth?: number;
  /** Alto de imagen OG en píxeles */
  ogImageHeight?: number;
  /** Tipo de Twitter Card */
  twitterCard?: string;
  /** Handle de Twitter del sitio (@usuario) */
  twitterSite?: string;
  /** Handle de Twitter del creador (@usuario) */
  twitterCreator?: string;
  /** URL del favicon */
  faviconUrl?: string;
  /** URL del icono para Apple Touch */
  appleTouchIconUrl?: string;
  /** Estructura rígida del layout (posiciones de assets) */
  structure?: Record<string, any>;
  /** Contenido de textos (H1, CTA, etc.) */
  content?: Record<string, any>;
  /** HTML plano generado automáticamente */
  generatedHtml?: string;
  /** Código único para URL pública */
  uniqueCode?: string;
  /** URL pública para RRSS */
  publicUrl?: string;
  /** Estado de publicación */
  isPublished?: boolean;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface LandingListResponse extends PaginatedResponse<Landing> {
  // Lista paginada de Landing
}