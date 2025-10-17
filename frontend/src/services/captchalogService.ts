import { CaptchaLog } from '../types/captchalog';
import { apiClient } from './apiClient';

export class CaptchaLogService {
  private static baseUrl = '/captcha_logs';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<CaptchaLog[]> {
    const response = await apiClient.get<CaptchaLog[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<CaptchaLog> {
    const response = await apiClient.get<CaptchaLog>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<CaptchaLog, 'id' | 'created_at' | 'updated_at'>): Promise<CaptchaLog> {
    const response = await apiClient.post<CaptchaLog>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<CaptchaLog>): Promise<CaptchaLog> {
    const response = await apiClient.put<CaptchaLog>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<CaptchaLog[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<CaptchaLog[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<CaptchaLog[]> {
    const response = await apiClient.get<CaptchaLog[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<CaptchaLog[]> {
    const response = await apiClient.get<CaptchaLog[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: uuid): Promise<CaptchaLog> {
    const response = await apiClient.get<CaptchaLog>(`${this.baseUrl}/company/${companyId}/${id}`);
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