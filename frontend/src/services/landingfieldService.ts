import { LandingField } from '../types/landingfield';
import { apiClient } from './apiClient';

export class LandingFieldService {
  private static baseUrl = '/landing_fields';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<LandingField[]> {
    const response = await apiClient.get<LandingField[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<LandingField> {
    const response = await apiClient.get<LandingField>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<LandingField, 'id' | 'created_at' | 'updated_at'>): Promise<LandingField> {
    const response = await apiClient.post<LandingField>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<LandingField>): Promise<LandingField> {
    const response = await apiClient.put<LandingField>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<LandingField[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<LandingField[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<LandingField[]> {
    const response = await apiClient.get<LandingField[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }
}