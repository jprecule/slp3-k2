import { LandingAsset } from '../types/landingasset';
import { apiClient } from './apiClient';

export class LandingAssetService {
  private static baseUrl = '/landing_assets';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<LandingAsset[]> {
    const response = await apiClient.get<LandingAsset[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<LandingAsset> {
    const response = await apiClient.get<LandingAsset>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<LandingAsset, 'id' | 'created_at' | 'updated_at'>): Promise<LandingAsset> {
    const response = await apiClient.post<LandingAsset>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<LandingAsset>): Promise<LandingAsset> {
    const response = await apiClient.put<LandingAsset>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<LandingAsset[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<LandingAsset[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<LandingAsset[]> {
    const response = await apiClient.get<LandingAsset[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }
}