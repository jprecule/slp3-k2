// Tipos de UI
// Generated from data-model.json

// Tipos de formularios
export interface FormField {
  name: string;
  type: 'text' | 'email' | 'password' | 'number' | 'checkbox' | 'select' | 'textarea' | 'date';
  label: string;
  placeholder?: string;
  required?: boolean;
  validation?: {
    min?: number;
    max?: number;
    minLength?: number;
    maxLength?: number;
    pattern?: string;
    message?: string;
  };
  options?: Array<{ value: string; label: string }>;
}

export interface FormState {
  values: Record<string, any>;
  errors: Record<string, string>;
  touched: Record<string, boolean>;
  isSubmitting: boolean;
  isValid: boolean;
}

export interface FormProps {
  initialValues: Record<string, any>;
  onSubmit: (values: Record<string, any>) => void;
  validation?: (values: Record<string, any>) => Record<string, string>;
  fields: FormField[];
}

// Tipos de tablas
export interface TableColumn {
  key: string;
  title: string;
  dataIndex: string;
  sorter?: boolean;
  filterable?: boolean;
  render?: (value: any, record: any) => React.ReactNode;
}

export interface TableProps {
  columns: TableColumn[];
  data: any[];
  loading?: boolean;
  pagination?: {
    current: number;
    pageSize: number;
    total: number;
    onChange: (page: number, pageSize: number) => void;
  };
  rowKey: string;
  onRow?: (record: any) => {
    onClick?: () => void;
    onDoubleClick?: () => void;
  };
}

export interface TableState {
  data: any[];
  loading: boolean;
  pagination: {
    current: number;
    pageSize: number;
    total: number;
  };
  filters: Record<string, any>;
  sorter: {
    field: string;
    order: 'ascend' | 'descend';
  } | null;
}