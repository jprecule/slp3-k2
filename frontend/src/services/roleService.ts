import { Role } from '../types/role';
import { apiClient } from './apiClient';

export class RoleService {
  private static baseUrl = '/roles';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<Role[]> {
    const response = await apiClient.get<Role[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<Role> {
    const response = await apiClient.get<Role>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<Role, 'id' | 'created_at' | 'updated_at'>): Promise<Role> {
    const response = await apiClient.post<Role>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<Role>): Promise<Role> {
    const response = await apiClient.put<Role>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<Role[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<Role[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<Role[]> {
    const response = await apiClient.get<Role[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }
}