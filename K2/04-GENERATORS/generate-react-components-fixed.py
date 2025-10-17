#!/usr/bin/env python3
"""
Generador de componentes React desde data-model.json
"""

import json
import argparse
from pathlib import Path
from typing import Dict, List, Any

def generate_react_component(entity: Dict[str, Any]) -> str:
    """Generar componente React para una entidad"""
    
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
    
    # Generar componente de tabla
    table_component = f'''import React, {{ useState, useEffect }} from 'react';
import {{ {entity_name} }} from '../../types/{entity_name.lower()}';
import {{ {entity_name}Service }} from '../../services/{entity_name.lower()}Service';
import {{ Button }} from '../ui/Button';
import {{ Table }} from '../ui/Table';
import {{ Modal }} from '../ui/Modal';
import {{ {entity_name}Form }} from './{entity_name}Form';
import {{ toast }} from 'react-hot-toast';

interface {entity_name}TableProps {{
  companyId?: string;
}}

export const {entity_name}Table: React.FC<{entity_name}TableProps> = ({{ companyId }}) => {{
  const [{entity_name.lower()}s, set{entity_name}s] = useState<{entity_name}[]>([]);
  const [loading, setLoading] = useState(true);
  const [selected{entity_name}, setSelected{entity_name}] = useState<{entity_name} | null>(null);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [isEditMode, setIsEditMode] = useState(false);

  useEffect(() => {{
    load{entity_name}s();
  }}, [companyId]);

  const load{entity_name}s = async () => {{
    try {{
      setLoading(true);
      const data = companyId 
        ? await {entity_name}Service.getByCompany(companyId)
        : await {entity_name}Service.getAll();
      set{entity_name}s(data);
    }} catch (error) {{
      toast.error('Error al cargar {entity_name.lower()}s');
    }} finally {{
      setLoading(false);
    }}
  }};

  const handleCreate = () => {{
    setSelected{entity_name}(null);
    setIsEditMode(false);
    setIsModalOpen(true);
  }};

  const handleEdit = ({entity_name.lower()}: {entity_name}) => {{
    setSelected{entity_name}({entity_name.lower()});
    setIsEditMode(true);
    setIsModalOpen(true);
  }};

  const handleDelete = async ({entity_name.lower()}: {entity_name}) => {{
    if (window.confirm('¿Estás seguro de eliminar este {entity_name.lower()}?')) {{
      try {{
        await {entity_name}Service.delete({entity_name.lower()}.{pk_name});
        toast.success('{entity_name} eliminado correctamente');
        load{entity_name}s();
      }} catch (error) {{
        toast.error('Error al eliminar {entity_name.lower()}');
      }}
    }}
  }};

  const handleModalClose = () => {{
    setIsModalOpen(false);
    setSelected{entity_name}(null);
  }};

  const handleFormSubmit = async (data: any) => {{
    try {{
      if (isEditMode && selected{entity_name}) {{
        await {entity_name}Service.update(selected{entity_name}.{pk_name}, data);
        toast.success('{entity_name} actualizado correctamente');
      }} else {{
        await {entity_name}Service.create(data);
        toast.success('{entity_name} creado correctamente');
      }}
      handleModalClose();
      load{entity_name}s();
    }} catch (error) {{
      toast.error('Error al guardar {entity_name.lower()}');
    }}
  }};

  const columns = [
    {{
      key: 'name',
      title: 'Nombre',
      render: (item: {entity_name}) => item.name || item.{pk_name}
    }},
    {{
      key: 'created_at',
      title: 'Fecha de Creación',
      render: (item: {entity_name}) => new Date(item.created_at).toLocaleDateString()
    }},
    {{
      key: 'actions',
      title: 'Acciones',
      render: (item: {entity_name}) => (
        <div className="flex gap-2">
          <Button
            variant="outline"
            size="sm"
            onClick={{() => handleEdit(item)}}
          >
            Editar
          </Button>
          <Button
            variant="destructive"
            size="sm"
            onClick={{() => handleDelete(item)}}
          >
            Eliminar
          </Button>
        </div>
      )
    }}
  ];

  if (loading) {{
    return <div className="flex justify-center p-8">Cargando...</div>;
  }}

  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">{entity_name}s</h2>
        <Button onClick={{handleCreate}}>
          Crear {entity_name}
        </Button>
      </div>

      <Table
        data={{{entity_name.lower()}s}}
        columns={{{columns}}}
        emptyMessage="No hay {entity_name.lower()}s disponibles"
      />

      <Modal
        isOpen={{isModalOpen}}
        onClose={{handleModalClose}}
        title={{isEditMode ? 'Editar {entity_name}' : 'Crear {entity_name}'}}
      >
        <{entity_name}Form
          {entity_name.lower()}={{selected{entity_name}}}
          onSubmit={{handleFormSubmit}}
          onCancel={{handleModalClose}}
        />
      </Modal>
    </div>
  );
}};'''

    # Generar componente de formulario
    form_component = f'''import React, {{ useState, useEffect }} from 'react';
import {{ {entity_name} }} from '../../types/{entity_name.lower()}';
import {{ Button }} from '../ui/Button';
import {{ Input }} from '../ui/Input';
import {{ Select }} from '../ui/Select';

interface {entity_name}FormProps {{
  {entity_name.lower()}?: {entity_name} | null;
  onSubmit: (data: any) => void;
  onCancel: () => void;
}}

export const {entity_name}Form: React.FC<{entity_name}FormProps> = ({{
  {entity_name.lower()},
  onSubmit,
  onCancel
}}) => {{
  const [formData, setFormData] = useState<Partial<{entity_name}>>({{}});
  const [loading, setLoading] = useState(false);

  useEffect(() => {{
    if ({entity_name.lower()}) {{
      setFormData({entity_name.lower()});
    }}
  }}, [{entity_name.lower()}]);

  const handleChange = (field: string, value: any) => {{
    setFormData(prev => ({{
      ...prev,
      [field]: value
    }}));
  }};

  const handleSubmit = async (e: React.FormEvent) => {{
    e.preventDefault();
    setLoading(true);
    try {{
      await onSubmit(formData);
    }} finally {{
      setLoading(false);
    }}
  }};

  return (
    <form onSubmit={{handleSubmit}} className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Input
          label="Nombre"
          value={{formData.name || ''}}
          onChange={{e => handleChange('name', e.target.value)}}
          required
        />
        
        <Input
          label="Descripción"
          value={{formData.description || ''}}
          onChange={{e => handleChange('description', e.target.value)}}
        />
      </div>

      <div className="flex justify-end gap-2 pt-4">
        <Button
          type="button"
          variant="outline"
          onClick={{onCancel}}
          disabled={{loading}}
        >
          Cancelar
        </Button>
        <Button
          type="submit"
          disabled={{loading}}
        >
          {{loading ? 'Guardando...' : 'Guardar'}}
        </Button>
      </div>
    </form>
  );
}};'''

    return table_component, form_component

def generate_react_components(data_model: Dict[str, Any], output_dir: Path):
    """Generar todos los componentes React"""
    
    entities = data_model["entities"]
    
    # Crear directorio si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generar archivo base
    base_content = '''"""
Componentes base para React
"""

import React from 'react';

export interface BaseComponentProps {
  className?: string;
  children?: React.ReactNode;
}

export const BaseComponent: React.FC<BaseComponentProps> = ({ 
  className = '', 
  children 
}) => {
  return (
    <div className={`base-component ${className}`}>
      {children}
    </div>
  );
};
'''
    
    with open(output_dir / "BaseComponent.tsx", "w", encoding="utf-8") as f:
        f.write(base_content)
    
    # Generar cada componente
    for entity in entities:
        entity_name = entity["name"]
        table_component, form_component = generate_react_component(entity)
        
        # Crear directorio para la entidad
        entity_dir = output_dir / entity_name.lower()
        entity_dir.mkdir(exist_ok=True)
        
        # Guardar componente de tabla
        table_filepath = entity_dir / f"{entity_name}Table.tsx"
        with open(table_filepath, "w", encoding="utf-8") as f:
            f.write(table_component)
        
        # Guardar componente de formulario
        form_filepath = entity_dir / f"{entity_name}Form.tsx"
        with open(form_filepath, "w", encoding="utf-8") as f:
            f.write(form_component)
        
        # Crear archivo index
        index_content = f'''export {{ {entity_name}Table }} from './{entity_name}Table';
export {{ {entity_name}Form }} from './{entity_name}Form';
'''
        index_filepath = entity_dir / "index.ts"
        with open(index_filepath, "w", encoding="utf-8") as f:
            f.write(index_content)
        
        print(f"✅ Generado: {entity_dir}/")

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Generador de componentes React desde modelo de datos")
    parser.add_argument("--input", "-i", required=True, help="Archivo de modelo de datos de entrada")
    parser.add_argument("--output", "-o", required=True, help="Directorio de salida para los componentes")
    parser.add_argument("--verbose", "-v", action="store_true", help="Mostrar información detallada")
    
    args = parser.parse_args()
    
    # Leer modelo de datos
    with open(args.input, 'r', encoding='utf-8') as f:
        data_model = json.load(f)
    
    # Generar componentes
    output_dir = Path(args.output)
    generate_react_components(data_model, output_dir)
    
    print(f"\n✅ Generación completada!")
    print(f"📁 Directorio de salida: {output_dir}")
    print(f"📊 Componentes generados: {len(data_model['entities'])}")

if __name__ == "__main__":
    main()
