import { 
  Template, 
  TemplateCreate, 
  TemplateUpdate, 
  TemplateCompileRequest, 
  TemplateCompileResponse,
  TemplateValidationResult,
  TemplateFilters,
  TemplateStats,
  TemplateExportOptions,
  TemplateVariable,
  VariableFormData
} from '../types/template';
import { apiClient } from './apiClient';

export class TemplateService {
  private static baseUrl = '/templates';

  // CRUD Operations
  static async getAll(params?: { skip?: number; limit?: number }): Promise<Template[]> {
    const response = await apiClient.get<Template[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: string): Promise<Template> {
    const response = await apiClient.get<Template>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: TemplateCreate): Promise<Template> {
    const response = await apiClient.post<Template>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: string, data: TemplateUpdate): Promise<Template> {
    const response = await apiClient.put<Template>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: string): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  // Company-specific operations
  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<Template[]> {
    const response = await apiClient.get<Template[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: string): Promise<Template> {
    const response = await apiClient.get<Template>(`${this.baseUrl}/company/${companyId}/${id}`);
    return response.data;
  }

  static async countByCompany(companyId: string): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/company/${companyId}/count`);
    return response.data.count;
  }

  static async deleteByCompanyAndId(companyId: string, id: string): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/company/${companyId}/${id}`);
  }

  // Search and filter operations
  static async search(query: string, fields?: string[]): Promise<Template[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<Template[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: TemplateFilters): Promise<Template[]> {
    const response = await apiClient.get<Template[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  // Template compilation and preview
  static async compile(id: string, variables: Record<string, any>): Promise<TemplateCompileResponse> {
    const compileRequest: TemplateCompileRequest = { variables };
    const response = await apiClient.post<TemplateCompileResponse>(`${this.baseUrl}/${id}/compile`, compileRequest);
    return response.data;
  }

  static async getPreview(id: string, variables?: Record<string, any>): Promise<string> {
    const params = variables ? { variables: JSON.stringify(variables) } : {};
    const response = await apiClient.get(`${this.baseUrl}/${id}/preview`, { 
      params,
      responseType: 'text'
    });
    return response.data;
  }

  static async export(id: string, variables?: Record<string, any>): Promise<string> {
    const params = variables ? { variables: JSON.stringify(variables) } : {};
    const response = await apiClient.get(`${this.baseUrl}/${id}/export`, { 
      params,
      responseType: 'text'
    });
    return response.data;
  }

  // Template validation
  static async validateTemplate(id: string): Promise<TemplateValidationResult> {
    const response = await apiClient.post<TemplateValidationResult>(`${this.baseUrl}/${id}/validate`);
    return response.data;
  }

  static async validateHtmlContent(htmlContent: string): Promise<TemplateValidationResult> {
    const response = await apiClient.post<TemplateValidationResult>(`${this.baseUrl}/validate-html`, {
      html_content: htmlContent
    });
    return response.data;
  }

  // Template variables management
  static async getTemplateVariables(templateId: string): Promise<TemplateVariable[]> {
    const response = await apiClient.get<TemplateVariable[]>(`${this.baseUrl}/${templateId}/variables`);
    return response.data;
  }

  static async createTemplateVariable(templateId: string, data: VariableFormData): Promise<TemplateVariable> {
    const response = await apiClient.post<TemplateVariable>(`${this.baseUrl}/${templateId}/variables`, data);
    return response.data;
  }

  static async updateTemplateVariable(templateId: string, variableId: string, data: VariableFormData): Promise<TemplateVariable> {
    const response = await apiClient.put<TemplateVariable>(`${this.baseUrl}/${templateId}/variables/${variableId}`, data);
    return response.data;
  }

  static async deleteTemplateVariable(templateId: string, variableId: string): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${templateId}/variables/${variableId}`);
  }

  // Utility methods
  static async duplicateTemplate(id: string, newName: string): Promise<Template> {
    const originalTemplate = await this.getById(id);
    const duplicateData: TemplateCreate = {
      ...originalTemplate,
      name: newName,
      status: 'draft' as any
    };
    delete (duplicateData as any).id;
    delete (duplicateData as any).created_at;
    delete (duplicateData as any).updated_at;
    
    return await this.create(duplicateData);
  }

  static async publishTemplate(id: string): Promise<Template> {
    return await this.update(id, { status: 'published' as any });
  }

  static async archiveTemplate(id: string): Promise<Template> {
    return await this.update(id, { status: 'archived' as any });
  }

  static async restoreTemplate(id: string): Promise<Template> {
    return await this.update(id, { status: 'draft' as any });
  }

  // Template statistics
  static async getStats(): Promise<TemplateStats> {
    const response = await apiClient.get<TemplateStats>(`${this.baseUrl}/stats`);
    return response.data;
  }

  // Template export with options
  static async exportWithOptions(id: string, options: TemplateExportOptions): Promise<Blob> {
    const response = await apiClient.post(`${this.baseUrl}/${id}/export-advanced`, options, {
      responseType: 'blob'
    });
    return response.data;
  }

  // Template import
  static async importTemplate(file: File, options?: any): Promise<Template> {
    const formData = new FormData();
    formData.append('file', file);
    if (options) {
      formData.append('options', JSON.stringify(options));
    }
    
    const response = await apiClient.post<Template>(`${this.baseUrl}/import`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  }

  // Template sharing
  static async shareTemplate(id: string, options: any): Promise<{ shareUrl: string; expiresAt?: string }> {
    const response = await apiClient.post(`${this.baseUrl}/${id}/share`, options);
    return response.data;
  }

  static async unshareTemplate(id: string): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}/share`);
  }

  // Template marketplace
  static async publishToMarketplace(id: string, marketplaceData: any): Promise<any> {
    const response = await apiClient.post(`${this.baseUrl}/${id}/marketplace`, marketplaceData);
    return response.data;
  }

  static async unpublishFromMarketplace(id: string): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}/marketplace`);
  }

  // Template analytics
  static async getAnalytics(id: string): Promise<any> {
    const response = await apiClient.get(`${this.baseUrl}/${id}/analytics`);
    return response.data;
  }

  // Helper methods for UI
  static getTemplateTypeLabel(type: string): string {
    const labels = {
      'landing_page': 'Landing Page',
      'lead_capture': 'Captura de Leads',
      'email': 'Email'
    };
    return labels[type] || type;
  }

  static getTemplateStatusLabel(status: string): string {
    const labels = {
      'draft': 'Borrador',
      'published': 'Publicado',
      'archived': 'Archivado'
    };
    return labels[status] || status;
  }

  static getVariableTypeLabel(type: string): string {
    const labels = {
      'text': 'Texto',
      'image': 'Imagen',
      'color': 'Color',
      'url': 'URL'
    };
    return labels[type] || type;
  }

  static formatFileSize(bytes: number): string {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  }

  static formatDate(dateString: string): string {
    const date = new Date(dateString);
    return date.toLocaleDateString('es-ES', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  }
}
