import { EmailTemplate } from '../types/emailtemplate';
import { apiClient } from './apiClient';

export class EmailTemplateService {
  private static baseUrl = '/email_templates';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<EmailTemplate[]> {
    const response = await apiClient.get<EmailTemplate[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<EmailTemplate> {
    const response = await apiClient.get<EmailTemplate>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<EmailTemplate, 'id' | 'created_at' | 'updated_at'>): Promise<EmailTemplate> {
    const response = await apiClient.post<EmailTemplate>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<EmailTemplate>): Promise<EmailTemplate> {
    const response = await apiClient.put<EmailTemplate>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<EmailTemplate[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<EmailTemplate[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<EmailTemplate[]> {
    const response = await apiClient.get<EmailTemplate[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<EmailTemplate[]> {
    const response = await apiClient.get<EmailTemplate[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: uuid): Promise<EmailTemplate> {
    const response = await apiClient.get<EmailTemplate>(`${this.baseUrl}/company/${companyId}/${id}`);
    return response.data;
  }

  static async countByCompany(companyId: string): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/company/${companyId}/count`);
    return response.data.count;
  }

  static async deleteByCompanyAndId(companyId: string, id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/company/${companyId}/${id}`);
  }
}