#!/usr/bin/env python3
"""
Generador de páginas React desde data-model.json
"""

import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

def generate_react_page(entity: Dict[str, Any]) -> str:
    """Generar página React para una entidad"""
    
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
    
    # Encontrar campos de empresa (company_id)
    company_field = None
    for field in fields:
        if field["name"] == "company_id":
            company_field = field
            break
    
    # Generar página
    page_content = f'''import React, {{ useState, useEffect }} from 'react';
import {{ useParams, useNavigate }} from 'react-router-dom';
import {{ {entity_name}Table }} from '../components/{entity_name.lower()}/{entity_name}Table';
import {{ {entity_name}Service }} from '../services/{entity_name.lower()}Service';
import {{ {entity_name} }} from '../types/{entity_name.lower()}';
import {{ Button }} from '../components/ui/Button';
import {{ Card }} from '../components/ui/Card';
import {{ toast }} from 'react-hot-toast';

export const {entity_name}Page: React.FC = () => {{
  const {{ companyId }} = useParams<{{ companyId?: string }}>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({{
    total: 0,
    active: 0,
    inactive: 0
  }});

  useEffect(() => {{
    loadStats();
  }}, [companyId]);

  const loadStats = async () => {{
    try {{
      setLoading(true);
      const [total, active, inactive] = await Promise.all([
        companyId 
          ? {entity_name}Service.countByCompany(companyId)
          : {entity_name}Service.count(),
        // Agregar más estadísticas según sea necesario
        0, // active count
        0  // inactive count
      ]);
      
      setStats({{ total, active, inactive }});
    }} catch (error) {{
      toast.error('Error al cargar estadísticas');
    }} finally {{
      setLoading(false);
    }}
  }};

  const handleRefresh = () => {{
    loadStats();
  }};

  const handleExport = async () => {{
    try {{
      const data = companyId 
        ? await {entity_name}Service.getByCompany(companyId)
        : await {entity_name}Service.getAll();
      
      // Crear CSV
      const csvContent = generateCSV(data);
      downloadCSV(csvContent, '{entity_name.lower()}s.csv');
      
      toast.success('Exportación completada');
    }} catch (error) {{
      toast.error('Error al exportar datos');
    }}
  }};

  const generateCSV = (data: {entity_name}[]): string => {{
    if (data.length === 0) return '';
    
    const headers = Object.keys(data[0]).join(',');
    const rows = data.map(item => 
      Object.values(item).map(value => 
        typeof value === 'string' && value.includes(',') 
          ? `"${{value}}"` 
          : value
      ).join(',')
    );
    
    return [headers, ...rows].join('\\n');
  }};

  const downloadCSV = (content: string, filename: string) => {{
    const blob = new Blob([content], {{ type: 'text/csv' }});
    const url = window.URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    link.click();
    window.URL.revokeObjectURL(url);
  }};

  if (loading) {{
    return (
      <div className="flex justify-center items-center h-64">
        <div className="text-lg">Cargando...</div>
      </div>
    );
  }}

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">{entity_name}s</h1>
          <p className="text-gray-600">
            Gestiona todos los {entity_name.lower()}s del sistema
          </p>
        </div>
        <div className="flex gap-2">
          <Button
            variant="outline"
            onClick={{handleRefresh}}
          >
            Actualizar
          </Button>
          <Button
            variant="outline"
            onClick={{handleExport}}
          >
            Exportar CSV
          </Button>
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card className="p-6">
          <div className="flex items-center">
            <div className="p-2 bg-blue-100 rounded-lg">
              <svg className="w-6 h-6 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
              </svg>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Total</p>
              <p className="text-2xl font-semibold text-gray-900">{{stats.total}}</p>
            </div>
          </div>
        </Card>

        <Card className="p-6">
          <div className="flex items-center">
            <div className="p-2 bg-green-100 rounded-lg">
              <svg className="w-6 h-6 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Activos</p>
              <p className="text-2xl font-semibold text-gray-900">{{stats.active}}</p>
            </div>
          </div>
        </Card>

        <Card className="p-6">
          <div className="flex items-center">
            <div className="p-2 bg-red-100 rounded-lg">
              <svg className="w-6 h-6 text-red-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Inactivos</p>
              <p className="text-2xl font-semibold text-gray-900">{{stats.inactive}}</p>
            </div>
          </div>
        </Card>
      </div>

      {/* Table */}
      <Card className="p-6">
        <{entity_name}Table companyId={{companyId}} />
      </Card>
    </div>
  );
}};

export default {entity_name}Page;
'''
    
    return page_content

def generate_react_pages(data_model: Dict[str, Any], output_dir: Path):
    """Generar todas las páginas React"""
    
    entities = data_model["entities"]
    
    # Crear directorio si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar archivo index
    index_content = '''// Páginas generadas automáticamente
'''
    
    for entity in entities:
        entity_name = entity["name"]
        index_content += f"export {{ {entity_name}Page }} from './{entity_name}Page';\n"
    
    with open(output_dir / "index.ts", "w", encoding="utf-8") as f:
        f.write(index_content)
    
    # Generar cada página
    for entity in entities:
        entity_name = entity["name"]
        page_content = generate_react_page(entity)
        
        filename = f"{entity_name}Page.tsx"
        filepath = output_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(page_content)
        
        print(f"✅ Generado: {filepath}")

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Generador de páginas React desde modelo de datos")
    parser.add_argument("--input", "-i", required=True, help="Archivo de modelo de datos de entrada")
    parser.add_argument("--output", "-o", required=True, help="Directorio de salida para las páginas")
    parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    
    # Leer modelo de datos
    with open(args.input, 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Generar páginas
    output_dir = Path(args.output)
    generate_react_pages(data_model, output_dir)
    
    print(f"\n✅ Generación completada!")
    print(f"📁 Directorio de salida: {output_dir}")
    print(f"📊 Páginas generadas: {len(data_model['entities'])}")

if __name__ == "__main__":
    main()
