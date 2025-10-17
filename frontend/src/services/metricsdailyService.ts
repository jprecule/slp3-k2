import { MetricsDaily } from '../types/metricsdaily';
import { apiClient } from './apiClient';

export class MetricsDailyService {
  private static baseUrl = '/metrics_daily';

  static async getAll(params?: { skip?: number; limit?: number }): Promise<MetricsDaily[]> {
    const response = await apiClient.get<MetricsDaily[]>(this.baseUrl, { params });
    return response.data;
  }

  static async getById(id: uuid): Promise<MetricsDaily> {
    const response = await apiClient.get<MetricsDaily>(`${this.baseUrl}/${id}`);
    return response.data;
  }

  static async create(data: Omit<MetricsDaily, 'id' | 'created_at' | 'updated_at'>): Promise<MetricsDaily> {
    const response = await apiClient.post<MetricsDaily>(this.baseUrl, data);
    return response.data;
  }

  static async update(id: uuid, data: Partial<MetricsDaily>): Promise<MetricsDaily> {
    const response = await apiClient.put<MetricsDaily>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }

  static async delete(id: uuid): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }

  static async count(): Promise<number> {
    const response = await apiClient.get<{ count: number }>(`${this.baseUrl}/count`);
    return response.data.count;
  }

  static async search(query: string, fields?: string[]): Promise<MetricsDaily[]> {
    const params = { q: query };
    if (fields) {
      params.fields = fields.join(',');
    }
    const response = await apiClient.get<MetricsDaily[]>(`${this.baseUrl}/search`, { params });
    return response.data;
  }

  static async filter(filters: Record<string, any>): Promise<MetricsDaily[]> {
    const response = await apiClient.get<MetricsDaily[]>(`${this.baseUrl}/filter`, { params: filters });
    return response.data;
  }

  static async getByCompany(companyId: string, params?: { skip?: number; limit?: number }): Promise<MetricsDaily[]> {
    const response = await apiClient.get<MetricsDaily[]>(`${this.baseUrl}/company/${companyId}`, { params });
    return response.data;
  }

  static async getByCompanyAndId(companyId: string, id: uuid): Promise<MetricsDaily> {
    const response = await apiClient.get<MetricsDaily>(`${this.baseUrl}/company/${companyId}/${id}`);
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