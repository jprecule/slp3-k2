import { Landing } from '../types/landing';
import { apiClient } from './apiClient';

export class LandingService {
  private static baseUrl = '/landings';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<Landing[]> {
    const response = await apiClient.get<Landing[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<Landing> {
    const response = await apiClient.get<Landing>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<Landing, 'id' | 'created_at' | 'updated_at'>): Promise<Landing> {
    const response = await apiClient.post<Landing>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<Landing>): Promise<Landing> {
    const response = await apiClient.put<Landing>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<Landing[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<Landing[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<Landing[]> {
    const response = await apiClient.get<Landing[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<Landing[]> {
    const response = await apiClient.get<Landing[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: uuid): Promise<Landing> {
    const response = await apiClient.get<Landing>(`${this.baseUrl}/company/${companyId}/${id}`);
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