import { Campaign } from '../types/campaign';
import { apiClient } from './apiClient';

export class CampaignService {
  private static baseUrl = '/campaigns';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<Campaign[]> {
    const response = await apiClient.get<Campaign[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<Campaign> {
    const response = await apiClient.get<Campaign>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<Campaign, 'id' | 'created_at' | 'updated_at'>): Promise<Campaign> {
    const response = await apiClient.post<Campaign>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<Campaign>): Promise<Campaign> {
    const response = await apiClient.put<Campaign>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<Campaign[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<Campaign[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<Campaign[]> {
    const response = await apiClient.get<Campaign[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<Campaign[]> {
    const response = await apiClient.get<Campaign[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: uuid): Promise<Campaign> {
    const response = await apiClient.get<Campaign>(`${this.baseUrl}/company/${companyId}/${id}`);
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