import { User } from '../types/user';
import { apiClient } from './apiClient';

export class UserService {
  private static baseUrl = '/users';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<User[]> {
    const response = await apiClient.get<User[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<User> {
    const response = await apiClient.get<User>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<User, 'id' | 'created_at' | 'updated_at'>): Promise<User> {
    const response = await apiClient.post<User>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<User>): Promise<User> {
    const response = await apiClient.put<User>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<User[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<User[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<User[]> {
    const response = await apiClient.get<User[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<User[]> {
    const response = await apiClient.get<User[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: uuid): Promise<User> {
    const response = await apiClient.get<User>(`${this.baseUrl}/company/${companyId}/${id}`);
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