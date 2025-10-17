import { ExportJob } from '../types/exportjob';
import { apiClient } from './apiClient';

export class ExportJobService {
  private static baseUrl = '/export_jobs';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<ExportJob[]> {
    const response = await apiClient.get<ExportJob[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<ExportJob> {
    const response = await apiClient.get<ExportJob>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<ExportJob, 'id' | 'created_at' | 'updated_at'>): Promise<ExportJob> {
    const response = await apiClient.post<ExportJob>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<ExportJob>): Promise<ExportJob> {
    const response = await apiClient.put<ExportJob>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<ExportJob[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<ExportJob[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<ExportJob[]> {
    const response = await apiClient.get<ExportJob[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<ExportJob[]> {
    const response = await apiClient.get<ExportJob[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: uuid): Promise<ExportJob> {
    const response = await apiClient.get<ExportJob>(`${this.baseUrl}/company/${companyId}/${id}`);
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