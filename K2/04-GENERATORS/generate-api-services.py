#!/usr/bin/env python3
"""
Generador de servicios API para frontend desde data-model.json
"""

import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

def generate_api_service(entity: Dict[str, Any]) -> str:
    """Generar servicio API para una entidad"""
    
    entity_name = entity["name"]
    table_name = entity["table_name"]
    fields = entity["fields"]
    
    # Encontrar campo primary key
    primary_key_field = None
    for field in fields:
        if field.get("primary_key", False):
            primary_key_field = field
            break
    
    if not primary_key_field:
        primary_key_field = fields[0]  # Asumir que el primer campo es la PK
    
    pk_name = primary_key_field["name"]
    pk_type = primary_key_field["type"]
    
    # Encontrar campos de empresa (company_id)
    company_field = None
    for field in fields:
        if field["name"] == "company_id":
            company_field = field
            break
    
    # Generar servicio API
    service_content = f'''import {{ {entity_name} }} from '../types/{entity_name.lower()}';
import {{ apiClient }} from './apiClient';

export class {entity_name}Service {{
  private static baseUrl = '/{table_name}';

  static async getAll(params?: {{ skip?: number; limit?: number }}): Promise<{entity_name}[]> {{
    const response = await apiClient.get<{entity_name}[]>(this.baseUrl, {{ params }});
    return response.data;
  }}

  static async getById({pk_name}: {pk_type}): Promise<{entity_name}> {{
    const response = await apiClient.get<{entity_name}>(`${{this.baseUrl}}/${{{pk_name}}}`);
    return response.data;
  }}

  static async create(data: Omit<{entity_name}, '{pk_name}' | 'created_at' | 'updated_at'>): Promise<{entity_name}> {{
    const response = await apiClient.post<{entity_name}>(this.baseUrl, data);
    return response.data;
  }}

  static async update({pk_name}: {pk_type}, data: Partial<{entity_name}>): Promise<{entity_name}> {{
    const response = await apiClient.put<{entity_name}>(`${{this.baseUrl}}/${{{pk_name}}}`, data);
    return response.data;
  }}

  static async delete({pk_name}: {pk_type}): Promise<void> {{
    await apiClient.delete(`${{this.baseUrl}}/${{{pk_name}}}`);
  }}

  static async count(): Promise<number> {{
    const response = await apiClient.get<{{ count: number }}>(`${{this.baseUrl}}/count`);
    return response.data.count;
  }}

  static async search(query: string, fields?: string[]): Promise<{entity_name}[]> {{
    const params = {{ q: query }};
    if (fields) {{
      params.fields = fields.join(',');
    }}
    const response = await apiClient.get<{entity_name}[]>(`${{this.baseUrl}}/search`, {{ params }});
    return response.data;
  }}

  static async filter(filters: Record<string, any>): Promise<{entity_name}[]> {{
    const response = await apiClient.get<{entity_name}[]>(`${{this.baseUrl}}/filter`, {{ params: filters }});
    return response.data;
  }}'''

    # Agregar métodos específicos por empresa si existe company_id
    if company_field:
        company_methods = f'''

  static async getByCompany(companyId: string, params?: {{ skip?: number; limit?: number }}): Promise<{entity_name}[]> {{
    const response = await apiClient.get<{entity_name}[]>(`${{this.baseUrl}}/company/${{companyId}}`, {{ params }});
    return response.data;
  }}

  static async getByCompanyAndId(companyId: string, {pk_name}: {pk_type}): Promise<{entity_name}> {{
    const response = await apiClient.get<{entity_name}>(`${{this.baseUrl}}/company/${{companyId}}/${{{pk_name}}}`);
    return response.data;
  }}

  static async countByCompany(companyId: string): Promise<number> {{
    const response = await apiClient.get<{{ count: number }}>(`${{this.baseUrl}}/company/${{companyId}}/count`);
    return response.data.count;
  }}

  static async deleteByCompanyAndId(companyId: string, {pk_name}: {pk_type}): Promise<void> {{
    await apiClient.delete(`${{this.baseUrl}}/company/${{companyId}}/${{{pk_name}}}`);
  }}'''
        service_content += company_methods
    
    service_content += "\n}"
    
    return service_content

def generate_api_client() -> str:
    """Generar cliente API base"""
    
    return '''import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse } from 'axios';

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: process.env.REACT_APP_API_URL || 'http://localhost:8001',
      timeout: 10000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Interceptor para agregar token de autenticación
    this.client.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('auth_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Interceptor para manejar respuestas
    this.client.interceptors.response.use(
      (response: AxiosResponse) => {
        return response;
      },
      (error) => {
        if (error.response?.status === 401) {
          // Token expirado o inválido
          localStorage.removeItem('auth_token');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  async get<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.get<T>(url, config);
  }

  async post<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.post<T>(url, data, config);
  }

  async put<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.put<T>(url, data, config);
  }

  async delete<T>(url: string, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.delete<T>(url, config);
  }

  async patch<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<AxiosResponse<T>> {
    return this.client.patch<T>(url, data, config);
  }
}

export const apiClient = new ApiClient();
'''

def generate_api_services(data_model: Dict[str, Any], output_dir: Path):
    """Generar todos los servicios API"""
    
    entities = data_model["entities"]
    
    # Crear directorio si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar cliente API base
    api_client_content = generate_api_client()
    with open(output_dir / "apiClient.ts", "w", encoding="utf-8") as f:
        f.write(api_client_content)
    
    # Generar archivo index
    index_content = '''export { apiClient } from './apiClient';

// Importar todos los servicios
'''
    
    for entity in entities:
        entity_name = entity["name"]
        index_content += f"export {{ {entity_name}Service }} from './{entity_name.lower()}Service';\n"
    
    with open(output_dir / "index.ts", "w", encoding="utf-8") as f:
        f.write(index_content)
    
    # Generar cada servicio
    for entity in entities:
        entity_name = entity["name"]
        service_content = generate_api_service(entity)
        
        filename = f"{entity_name.lower()}Service.ts"
        filepath = output_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(service_content)
        
        print(f"✅ Generado: {filepath}")

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Generador de servicios API desde modelo de datos")
    parser.add_argument("--input", "-i", required=True, help="Archivo de modelo de datos de entrada")
    parser.add_argument("--output", "-o", required=True, help="Directorio de salida para los servicios")
    parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    
    # Leer modelo de datos
    with open(args.input, 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Generar servicios
    output_dir = Path(args.output)
    generate_api_services(data_model, output_dir)
    
    print(f"\n✅ Generación completada!")
    print(f"📁 Directorio de salida: {output_dir}")
    print(f"📊 Servicios generados: {len(data_model['entities'])}")

if __name__ == "__main__":
    main()
