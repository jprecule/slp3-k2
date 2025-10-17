import { Company } from '../types/company';
import { apiClient } from './apiClient';

export class CompanyService {
  private static baseUrl = '/companies';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<Company[]> {
    const response = await apiClient.get<Company[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<Company> {
    const response = await apiClient.get<Company>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<Company, 'id' | 'created_at' | 'updated_at'>): Promise<Company> {
    const response = await apiClient.post<Company>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<Company>): Promise<Company> {
    const response = await apiClient.put<Company>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<Company[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<Company[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<Company[]> {
    const response = await apiClient.get<Company[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }
}