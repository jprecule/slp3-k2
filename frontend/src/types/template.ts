// Types for Template system
export interface Template {
  id: string;
  name: string;
  description?: string;
  template_type: TemplateType;
  html_content: string;
  css_content?: string;
  js_content?: string;
  variables?: Record<string, any>;
  preview_image?: string;
  company_id: string;
  is_active: boolean;
  status: TemplateStatus;
  created_at: string;
  updated_at: string;
  template_variables?: TemplateVariable[];
}

export interface TemplateVariable {
  id: string;
  template_id: string;
  variable_name: string;
  variable_type: VariableType;
  default_value?: string;
  is_required: boolean;
  placeholder?: string;
  created_at: string;
  updated_at: string;
}

export enum TemplateType {
  LANDING_PAGE = 'landing_page',
  LEAD_CAPTURE = 'lead_capture',
  EMAIL = 'email'
}

export enum TemplateStatus {
  DRAFT = 'draft',
  PUBLISHED = 'published',
  ARCHIVED = 'archived'
}

export enum VariableType {
  TEXT = 'text',
  IMAGE = 'image',
  COLOR = 'color',
  URL = 'url'
}

export interface TemplateCreate {
  name: string;
  description?: string;
  template_type: TemplateType;
  html_content: string;
  css_content?: string;
  js_content?: string;
  variables?: Record<string, any>;
  preview_image?: string;
  company_id: string;
  is_active?: boolean;
  status?: TemplateStatus;
}

export interface TemplateUpdate {
  name?: string;
  description?: string;
  template_type?: TemplateType;
  html_content?: string;
  css_content?: string;
  js_content?: string;
  variables?: Record<string, any>;
  preview_image?: string;
  is_active?: boolean;
  status?: TemplateStatus;
}

export interface TemplateCompileRequest {
  variables: Record<string, any>;
}

export interface TemplateCompileResponse {
  compiled_html: string;
  compiled_css?: string;
  compiled_js?: string;
}

export interface TemplateValidationResult {
  valid: boolean;
  errors: string[];
  warnings: string[];
}

// Template form data for UI
export interface TemplateFormData {
  name: string;
  description: string;
  template_type: TemplateType;
  html_content: string;
  css_content: string;
  js_content: string;
  variables: Record<string, any>;
  preview_image?: string;
  status: TemplateStatus;
}

// Variable form data for UI
export interface VariableFormData {
  variable_name: string;
  variable_type: VariableType;
  default_value: string;
  is_required: boolean;
  placeholder: string;
}

// Template preview settings
export interface TemplatePreviewSettings {
  device: 'desktop' | 'tablet' | 'mobile';
  width: number;
  height: number;
  showGrid: boolean;
  showRuler: boolean;
}

// Template editor state
export interface TemplateEditorState {
  template: Template | null;
  variables: Record<string, any>;
  previewSettings: TemplatePreviewSettings;
  isCompiling: boolean;
  isSaving: boolean;
  hasUnsavedChanges: boolean;
  lastSaved: Date | null;
}

// Template list filters
export interface TemplateFilters {
  search?: string;
  template_type?: TemplateType;
  status?: TemplateStatus;
  is_active?: boolean;
  created_after?: string;
  created_before?: string;
}

// Template statistics
export interface TemplateStats {
  total: number;
  by_type: Record<TemplateType, number>;
  by_status: Record<TemplateStatus, number>;
  active: number;
  draft: number;
  published: number;
  archived: number;
}

// Template export options
export interface TemplateExportOptions {
  format: 'html' | 'zip' | 'json';
  include_css: boolean;
  include_js: boolean;
  minify: boolean;
  variables: Record<string, any>;
}

// Template import options
export interface TemplateImportOptions {
  overwrite_existing: boolean;
  validate_html: boolean;
  sanitize_content: boolean;
}

// Template sharing options
export interface TemplateSharingOptions {
  public: boolean;
  allow_copy: boolean;
  allow_modify: boolean;
  expires_at?: string;
}

// Template version control
export interface TemplateVersion {
  id: string;
  template_id: string;
  version: string;
  changes: string;
  created_at: string;
  created_by: string;
  html_content: string;
  css_content?: string;
  js_content?: string;
}

// Template collaboration
export interface TemplateCollaborator {
  id: string;
  template_id: string;
  user_id: string;
  role: 'owner' | 'editor' | 'viewer';
  permissions: string[];
  added_at: string;
  added_by: string;
}

// Template analytics
export interface TemplateAnalytics {
  template_id: string;
  views: number;
  uses: number;
  conversions: number;
  last_viewed: string;
  last_used: string;
  performance_score: number;
}

// Template marketplace
export interface TemplateMarketplaceItem {
  id: string;
  template_id: string;
  name: string;
  description: string;
  preview_image: string;
  category: string;
  tags: string[];
  price: number;
  currency: string;
  rating: number;
  downloads: number;
  created_by: string;
  created_at: string;
  updated_at: string;
}
