// Tipos generados automáticamente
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

export interface User extends BaseEntity {
  /** Identificador único del usuario */
  id: string;
  /** ID de la empresa a la que pertenece */
  companyId: string;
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

export interface Campaign extends BaseEntity {
  /** Identificador único de la campaña */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** Nombre de la campaña */
  name: string;
  /** Slug único de la campaña */
  slug: string;
  /** Estado de la campaña */
  status: string;
  /** Fecha de inicio de la campaña */
  startsOn?: string;
  /** Fecha de fin de la campaña */
  endsOn?: string;
  /** Metadatos adicionales de la campaña */
  metadata?: string;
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
  /** Slug único de la campaña */
  slug: string;
  /** Estado de la campaña */
  status: string;
  /** Fecha de inicio de la campaña */
  startsOn?: string;
  /** Fecha de fin de la campaña */
  endsOn?: string;
  /** Metadatos adicionales de la campaña */
  metadata?: string;
}

export interface UpdateCampaign {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** Nombre de la campaña */
  name?: string;
  /** Slug único de la campaña */
  slug?: string;
  /** Estado de la campaña */
  status?: string;
  /** Fecha de inicio de la campaña */
  startsOn?: string;
  /** Fecha de fin de la campaña */
  endsOn?: string;
  /** Metadatos adicionales de la campaña */
  metadata?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface CampaignListResponse extends PaginatedResponse<Campaign> {
  // Lista paginada de Campaign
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

export interface Lead extends BaseEntity {
  /** Identificador único del lead */
  id: string;
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña */
  campaignId: string;
  /** ID del landing */
  landingId: string;
  /** Estado del lead */
  status: string;
  /** Email del lead */
  email: string;
  /** IP del visitante */
  ip?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** Parámetros UTM de tracking */
  utm?: string;
  /** Datos geográficos del visitante */
  geo?: string;
  /** Fecha de envío del formulario */
  submittedAt: string;
  /** Fecha de creación */
  createdAt: string;
  /** Fecha de última actualización */
  updatedAt: string;
}

export interface CreateLead {
  /** ID de la empresa propietaria */
  companyId: string;
  /** ID de la campaña */
  campaignId: string;
  /** ID del landing */
  landingId: string;
  /** Estado del lead */
  status: string;
  /** Email del lead */
  email: string;
  /** IP del visitante */
  ip?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** Parámetros UTM de tracking */
  utm?: string;
  /** Datos geográficos del visitante */
  geo?: string;
  /** Fecha de envío del formulario */
  submittedAt: string;
}

export interface UpdateLead {
  /** ID de la empresa propietaria */
  companyId?: string;
  /** ID de la campaña */
  campaignId?: string;
  /** ID del landing */
  landingId?: string;
  /** Estado del lead */
  status?: string;
  /** Email del lead */
  email?: string;
  /** IP del visitante */
  ip?: string;
  /** User agent del navegador */
  userAgent?: string;
  /** Parámetros UTM de tracking */
  utm?: string;
  /** Datos geográficos del visitante */
  geo?: string;
  /** Fecha de envío del formulario */
  submittedAt?: string;
  /** Fecha de última actualización */
  updatedAt?: string;
}

export interface LeadListResponse extends PaginatedResponse<Lead> {
  // Lista paginada de Lead
}

export interface Auth extends BaseEntity {
  /** Identificador único de la sesión */
  id: string;
  /** ID del usuario */
  userId: string;
  /** Token JWT */
  token: string;
  /** Fecha de expiración del token */
  expiresAt: string;
  /** Fecha de creación */
  createdAt: string;
}

export interface CreateAuth {
  /** ID del usuario */
  userId: string;
  /** Token JWT */
  token: string;
  /** Fecha de expiración del token */
  expiresAt: string;
}

export interface UpdateAuth {
  /** ID del usuario */
  userId?: string;
  /** Token JWT */
  token?: string;
  /** Fecha de expiración del token */
  expiresAt?: string;
}

export interface AuthListResponse extends PaginatedResponse<Auth> {
  // Lista paginada de Auth
}

// Tipos de autenticación
export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  expires_in: number;
  user: User;
}

export interface RegisterRequest {
  username: string;
  email: string;
  password: string;
  first_name: string;
  last_name: string;
}

export interface TokenData {
  user_id?: string;
  email?: string;
  roles?: string[];
}

export interface AuthState {
  isAuthenticated: boolean;
  user: User | null;
  token: string | null;
  loading: boolean;
  error: string | null;
}

// Tipos de formularios
export interface FormField {
  name: string;
  type: 'text' | 'email' | 'password' | 'number' | 'checkbox' | 'select' | 'textarea' | 'date';
  label: string;
  placeholder?: string;
  required?: boolean;
  validation?: {
    min?: number;
    max?: number;
    minLength?: number;
    maxLength?: number;
    pattern?: string;
    message?: string;
  };
  options?: Array<{ value: string; label: string }>;
}

export interface FormState {
  values: Record<string, any>;
  errors: Record<string, string>;
  touched: Record<string, boolean>;
  isSubmitting: boolean;
  isValid: boolean;
}

export interface FormProps {
  initialValues: Record<string, any>;
  onSubmit: (values: Record<string, any>) => void;
  validation?: (values: Record<string, any>) => Record<string, string>;
  fields: FormField[];
}

// Tipos de tablas
export interface TableColumn {
  key: string;
  title: string;
  dataIndex: string;
  sorter?: boolean;
  filterable?: boolean;
  render?: (value: any, record: any) => React.ReactNode;
}

export interface TableProps {
  columns: TableColumn[];
  data: any[];
  loading?: boolean;
  pagination?: {
    current: number;
    pageSize: number;
    total: number;
    onChange: (page: number, pageSize: number) => void;
  };
  rowKey: string;
  onRow?: (record: any) => {
    onClick?: () => void;
    onDoubleClick?: () => void;
  };
}

export interface TableState {
  data: any[];
  loading: boolean;
  pagination: {
    current: number;
    pageSize: number;
    total: number;
  };
  filters: Record<string, any>;
  sorter: {
    field: string;
    order: 'ascend' | 'descend';
  } | null;
}