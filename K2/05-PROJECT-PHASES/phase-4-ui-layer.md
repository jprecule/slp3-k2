# 🎨 Fase 4: Capa de UI

## 🎯 Objetivos de la Fase

### Objetivo Principal
**Implementar completamente la interfaz de usuario del sistema basándose en la especificación de la Fase 0.**

### Objetivos Específicos
- ✅ Crear types TypeScript desde el modelo
- ✅ Crear stores/states de gestión de estado
- ✅ Crear componentes UI reutilizables
- ✅ Crear páginas completas
- ✅ Implementar autenticación en frontend

---

## 📥 Inputs Requeridos

### De la Fase 3
- ✅ API REST funcionando correctamente
- ✅ Autenticación JWT implementada
- ✅ Endpoints probados y validados

### De la Fase 0
- ✅ `ui-specification.json` completo y validado
- ✅ Páginas y componentes especificados
- ✅ Rutas y navegación definidas

---

## 🔧 Pasos Detallados

### Paso 1: Crear Types TypeScript
**Tiempo estimado: 30 minutos**

#### 1.1 Generar Types Automáticamente
```bash
# Generar types desde modelo de datos
python 04-GENERATORS/generate-types-from-model.py --output frontend/src/types/
```

#### 1.2 Crear Types Adicionales
```typescript
// frontend/src/types/api.ts
export interface ApiResponse<T = any> {
  success: boolean;
  data?: T;
  error?: {
    code: string;
    message: string;
    details?: any;
  };
  timestamp: string;
}

export interface PaginationParams {
  page: number;
  limit: number;
}

export interface ErrorResponse {
  success: false;
  error: {
    code: string;
    message: string;
    details?: any;
  };
  timestamp: string;
}

export interface SuccessResponse {
  success: true;
  message: string;
  timestamp: string;
}
```

#### 1.3 Crear Types de Autenticación
```typescript
// frontend/src/types/auth.ts
import { User } from './user';

export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  expires_in: number;
  user: User;
}

export interface RegisterRequest {
  username: string;
  email: string;
  password: string;
  firstName: string;
  lastName: string;
}

export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
}
```

### Paso 2: Crear Stores/States
**Tiempo estimado: 1 hora**

#### 2.1 Crear Store de Autenticación
```typescript
// frontend/src/stores/authStore.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { User, LoginRequest, RegisterRequest } from '../types';
import { apiClient } from '../services/api';

interface AuthStore {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
  
  login: (credentials: LoginRequest) => Promise<void>;
  register: (userData: RegisterRequest) => Promise<void>;
  logout: () => void;
  clearError: () => void;
  checkAuth: () => Promise<void>;
}

export const useAuthStore = create<AuthStore>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      isAuthenticated: false,
      isLoading: false,
      error: null,
      
      login: async (credentials: LoginRequest) => {
        set({ isLoading: true, error: null });
        try {
          const response = await apiClient.post('/auth/login', credentials);
          const { access_token, user } = response.data;
          
          set({
            user,
            token: access_token,
            isAuthenticated: true,
            isLoading: false,
            error: null
          });
        } catch (error: any) {
          set({
            error: error.response?.data?.detail || 'Error de autenticación',
            isLoading: false
          });
        }
      },
      
      register: async (userData: RegisterRequest) => {
        set({ isLoading: true, error: null });
        try {
          const response = await apiClient.post('/auth/register', userData);
          const { access_token, user } = response.data;
          
          set({
            user,
            token: access_token,
            isAuthenticated: true,
            isLoading: false,
            error: null
          });
        } catch (error: any) {
          set({
            error: error.response?.data?.detail || 'Error de registro',
            isLoading: false
          });
        }
      },
      
      logout: () => {
        set({
          user: null,
          token: null,
          isAuthenticated: false,
          error: null
        });
      },
      
      clearError: () => {
        set({ error: null });
      },
      
      checkAuth: async () => {
        const { token } = get();
        if (!token) return;
        
        set({ isLoading: true });
        try {
          const response = await apiClient.get('/auth/me');
          set({
            user: response.data,
            isAuthenticated: true,
            isLoading: false
          });
        } catch (error) {
          set({
            user: null,
            token: null,
            isAuthenticated: false,
            isLoading: false
          });
        }
      }
    }),
    {
      name: 'auth-storage',
      partialize: (state) => ({
        user: state.user,
        token: state.token,
        isAuthenticated: state.isAuthenticated
      })
    }
  )
);
```

#### 2.2 Crear Store de Usuarios
```typescript
// frontend/src/stores/userStore.ts
import { create } from 'zustand';
import { User, UserCreate, UserUpdate, UserFilters } from '../types';
import { apiClient } from '../services/api';

interface UserStore {
  users: User[];
  currentUser: User | null;
  loading: boolean;
  error: string | null;
  filters: UserFilters;
  pagination: {
    page: number;
    limit: number;
    total: number;
  };
  
  fetchUsers: () => Promise<void>;
  fetchUserById: (id: string) => Promise<void>;
  createUser: (userData: UserCreate) => Promise<void>;
  updateUser: (id: string, userData: UserUpdate) => Promise<void>;
  deleteUser: (id: string) => Promise<void>;
  setFilters: (filters: UserFilters) => void;
  setPagination: (page: number, limit: number) => void;
  clearError: () => void;
}

export const useUserStore = create<UserStore>((set, get) => ({
  users: [],
  currentUser: null,
  loading: false,
  error: null,
  filters: {},
  pagination: {
    page: 1,
    limit: 10,
    total: 0
  },
  
  fetchUsers: async () => {
    set({ loading: true, error: null });
    try {
      const { pagination, filters } = get();
      const params = new URLSearchParams({
        page: pagination.page.toString(),
        limit: pagination.limit.toString(),
        ...filters
      });
      
      const response = await apiClient.get(`/users?${params}`);
      const { items, total } = response.data;
      
      set({
        users: items,
        pagination: {
          ...pagination,
          total
        },
        loading: false
      });
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || 'Error cargando usuarios',
        loading: false
      });
    }
  },
  
  fetchUserById: async (id: string) => {
    set({ loading: true, error: null });
    try {
      const response = await apiClient.get(`/users/${id}`);
      set({
        currentUser: response.data,
        loading: false
      });
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || 'Error cargando usuario',
        loading: false
      });
    }
  },
  
  createUser: async (userData: UserCreate) => {
    set({ loading: true, error: null });
    try {
      const response = await apiClient.post('/users', userData);
      const newUser = response.data;
      
      set(state => ({
        users: [...state.users, newUser],
        loading: false
      }));
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || 'Error creando usuario',
        loading: false
      });
    }
  },
  
  updateUser: async (id: string, userData: UserUpdate) => {
    set({ loading: true, error: null });
    try {
      const response = await apiClient.put(`/users/${id}`, userData);
      const updatedUser = response.data;
      
      set(state => ({
        users: state.users.map(user => 
          user.id === id ? updatedUser : user
        ),
        currentUser: state.currentUser?.id === id ? updatedUser : state.currentUser,
        loading: false
      }));
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || 'Error actualizando usuario',
        loading: false
      });
    }
  },
  
  deleteUser: async (id: string) => {
    set({ loading: true, error: null });
    try {
      await apiClient.delete(`/users/${id}`);
      
      set(state => ({
        users: state.users.filter(user => user.id !== id),
        currentUser: state.currentUser?.id === id ? null : state.currentUser,
        loading: false
      }));
    } catch (error: any) {
      set({
        error: error.response?.data?.detail || 'Error eliminando usuario',
        loading: false
      });
    }
  },
  
  setFilters: (filters: UserFilters) => {
    set({ filters, pagination: { ...get().pagination, page: 1 } });
  },
  
  setPagination: (page: number, limit: number) => {
    set({ pagination: { ...get().pagination, page, limit } });
  },
  
  clearError: () => {
    set({ error: null });
  }
}));
```

### Paso 3: Crear Servicios de API
**Tiempo estimado: 30 minutos**

#### 3.1 Crear Cliente API
```typescript
// frontend/src/services/api.ts
import axios from 'axios';
import { useAuthStore } from '../stores/authStore';

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api/v1';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Interceptor para agregar token
apiClient.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Interceptor para manejar errores
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      useAuthStore.getState().logout();
    }
    return Promise.reject(error);
  }
);
```

### Paso 4: Crear Componentes UI
**Tiempo estimado: 2 horas**

#### 4.1 Crear Componentes Base
```typescript
// frontend/src/components/ui/Button.tsx
import React from 'react';

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'danger';
  size?: 'sm' | 'md' | 'lg';
  loading?: boolean;
}

export const Button: React.FC<ButtonProps> = ({
  variant = 'primary',
  size = 'md',
  loading = false,
  children,
  className = '',
  disabled,
  ...props
}) => {
  const baseClasses = 'font-medium rounded-lg transition-colors focus:outline-none focus:ring-2 focus:ring-offset-2';
  
  const variantClasses = {
    primary: 'bg-blue-600 text-white hover:bg-blue-700 focus:ring-blue-500',
    secondary: 'bg-gray-200 text-gray-900 hover:bg-gray-300 focus:ring-gray-500',
    danger: 'bg-red-600 text-white hover:bg-red-700 focus:ring-red-500'
  };
  
  const sizeClasses = {
    sm: 'px-3 py-1.5 text-sm',
    md: 'px-4 py-2 text-base',
    lg: 'px-6 py-3 text-lg'
  };
  
  const classes = `${baseClasses} ${variantClasses[variant]} ${sizeClasses[size]} ${className}`;
  
  return (
    <button
      className={classes}
      disabled={disabled || loading}
      {...props}
    >
      {loading ? 'Cargando...' : children}
    </button>
  );
};
```

#### 4.2 Crear Componente de Formulario
```typescript
// frontend/src/components/forms/UserForm.tsx
import React, { useState } from 'react';
import { User, UserCreate, UserUpdate } from '../../types';
import { Button } from '../ui/Button';

interface UserFormProps {
  user?: User;
  onSubmit: (userData: UserCreate | UserUpdate) => Promise<void>;
  onCancel: () => void;
  loading?: boolean;
}

export const UserForm: React.FC<UserFormProps> = ({
  user,
  onSubmit,
  onCancel,
  loading = false
}) => {
  const [formData, setFormData] = useState({
    username: user?.username || '',
    email: user?.email || '',
    password: '',
    firstName: user?.firstName || '',
    lastName: user?.lastName || ''
  });
  
  const [errors, setErrors] = useState<Record<string, string>>({});
  
  const validateForm = () => {
    const newErrors: Record<string, string> = {};
    
    if (!formData.username.trim()) {
      newErrors.username = 'El nombre de usuario es requerido';
    } else if (formData.username.length < 3) {
      newErrors.username = 'El nombre de usuario debe tener al menos 3 caracteres';
    }
    
    if (!formData.email.trim()) {
      newErrors.email = 'El email es requerido';
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
      newErrors.email = 'El email debe tener un formato válido';
    }
    
    if (!user && !formData.password.trim()) {
      newErrors.password = 'La contraseña es requerida';
    } else if (formData.password && formData.password.length < 6) {
      newErrors.password = 'La contraseña debe tener al menos 6 caracteres';
    }
    
    if (!formData.firstName.trim()) {
      newErrors.firstName = 'El nombre es requerido';
    }
    
    if (!formData.lastName.trim()) {
      newErrors.lastName = 'El apellido es requerido';
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };
  
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!validateForm()) return;
    
    const userData = {
      username: formData.username,
      email: formData.email,
      firstName: formData.firstName,
      lastName: formData.lastName,
      ...(formData.password && { password: formData.password })
    };
    
    await onSubmit(userData);
  };
  
  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
    
    // Limpiar error del campo
    if (errors[name]) {
      setErrors(prev => ({ ...prev, [name]: '' }));
    }
  };
  
  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label htmlFor="username" className="block text-sm font-medium text-gray-700">
          Nombre de Usuario
        </label>
        <input
          type="text"
          id="username"
          name="username"
          value={formData.username}
          onChange={handleChange}
          className={`mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 ${
            errors.username ? 'border-red-300' : ''
          }`}
          placeholder="Ingresa el nombre de usuario"
        />
        {errors.username && (
          <p className="mt-1 text-sm text-red-600">{errors.username}</p>
        )}
      </div>
      
      <div>
        <label htmlFor="email" className="block text-sm font-medium text-gray-700">
          Email
        </label>
        <input
          type="email"
          id="email"
          name="email"
          value={formData.email}
          onChange={handleChange}
          className={`mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 ${
            errors.email ? 'border-red-300' : ''
          }`}
          placeholder="Ingresa el email"
        />
        {errors.email && (
          <p className="mt-1 text-sm text-red-600">{errors.email}</p>
        )}
      </div>
      
      <div>
        <label htmlFor="password" className="block text-sm font-medium text-gray-700">
          Contraseña {user && '(dejar vacío para mantener la actual)'}
        </label>
        <input
          type="password"
          id="password"
          name="password"
          value={formData.password}
          onChange={handleChange}
          className={`mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 ${
            errors.password ? 'border-red-300' : ''
          }`}
          placeholder="Ingresa la contraseña"
        />
        {errors.password && (
          <p className="mt-1 text-sm text-red-600">{errors.password}</p>
        )}
      </div>
      
      <div>
        <label htmlFor="firstName" className="block text-sm font-medium text-gray-700">
          Nombre
        </label>
        <input
          type="text"
          id="firstName"
          name="firstName"
          value={formData.firstName}
          onChange={handleChange}
          className={`mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 ${
            errors.firstName ? 'border-red-300' : ''
          }`}
          placeholder="Ingresa el nombre"
        />
        {errors.firstName && (
          <p className="mt-1 text-sm text-red-600">{errors.firstName}</p>
        )}
      </div>
      
      <div>
        <label htmlFor="lastName" className="block text-sm font-medium text-gray-700">
          Apellido
        </label>
        <input
          type="text"
          id="lastName"
          name="lastName"
          value={formData.lastName}
          onChange={handleChange}
          className={`mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 ${
            errors.lastName ? 'border-red-300' : ''
          }`}
          placeholder="Ingresa el apellido"
        />
        {errors.lastName && (
          <p className="mt-1 text-sm text-red-600">{errors.lastName}</p>
        )}
      </div>
      
      <div className="flex justify-end space-x-3">
        <Button
          type="button"
          variant="secondary"
          onClick={onCancel}
          disabled={loading}
        >
          Cancelar
        </Button>
        <Button
          type="submit"
          loading={loading}
        >
          {user ? 'Actualizar' : 'Crear'}
        </Button>
      </div>
    </form>
  );
};
```

### Paso 5: Crear Páginas Completas
**Tiempo estimado: 1.5 horas**

#### 5.1 Crear Página de Usuarios
```typescript
// frontend/src/pages/UsersPage.tsx
import React, { useEffect, useState } from 'react';
import { useUserStore } from '../stores/userStore';
import { useAuthStore } from '../stores/authStore';
import { User, UserCreate, UserUpdate } from '../types';
import { Button } from '../components/ui/Button';
import { UserForm } from '../components/forms/UserForm';

export const UsersPage: React.FC = () => {
  const {
    users,
    loading,
    error,
    filters,
    pagination,
    fetchUsers,
    createUser,
    updateUser,
    deleteUser,
    setFilters,
    setPagination,
    clearError
  } = useUserStore();
  
  const { isAuthenticated } = useAuthStore();
  
  const [showForm, setShowForm] = useState(false);
  const [editingUser, setEditingUser] = useState<User | null>(null);
  
  useEffect(() => {
    if (isAuthenticated) {
      fetchUsers();
    }
  }, [isAuthenticated, filters, pagination.page, pagination.limit]);
  
  const handleCreateUser = async (userData: UserCreate) => {
    await createUser(userData);
    setShowForm(false);
  };
  
  const handleUpdateUser = async (userData: UserUpdate) => {
    if (editingUser) {
      await updateUser(editingUser.id, userData);
      setEditingUser(null);
    }
  };
  
  const handleDeleteUser = async (id: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este usuario?')) {
      await deleteUser(id);
    }
  };
  
  const handleFilterChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFilters({ ...filters, [name]: value });
  };
  
  const handlePageChange = (page: number) => {
    setPagination(page, pagination.limit);
  };
  
  if (!isAuthenticated) {
    return <div>Debes iniciar sesión para ver esta página</div>;
  }
  
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-gray-900">Usuarios</h1>
        <Button onClick={() => setShowForm(true)}>
          Crear Usuario
        </Button>
      </div>
      
      {error && (
        <div className="mb-4 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
          {error}
          <button onClick={clearError} className="ml-2 text-red-500 hover:text-red-700">
            ×
          </button>
        </div>
      )}
      
      {/* Filtros */}
      <div className="mb-6 p-4 bg-gray-50 rounded-lg">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label htmlFor="username" className="block text-sm font-medium text-gray-700">
              Buscar por nombre de usuario
            </label>
            <input
              type="text"
              id="username"
              name="username"
              value={filters.username || ''}
              onChange={handleFilterChange}
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
              placeholder="Filtrar por nombre de usuario"
            />
          </div>
          
          <div>
            <label htmlFor="email" className="block text-sm font-medium text-gray-700">
              Buscar por email
            </label>
            <input
              type="text"
              id="email"
              name="email"
              value={filters.email || ''}
              onChange={handleFilterChange}
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
              placeholder="Filtrar por email"
            />
          </div>
          
          <div>
            <label htmlFor="isActive" className="block text-sm font-medium text-gray-700">
              Estado
            </label>
            <select
              id="isActive"
              name="isActive"
              value={filters.isActive?.toString() || ''}
              onChange={(e) => setFilters({ 
                ...filters, 
                isActive: e.target.value ? e.target.value === 'true' : undefined 
              })}
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
            >
              <option value="">Todos</option>
              <option value="true">Activos</option>
              <option value="false">Inactivos</option>
            </select>
          </div>
        </div>
      </div>
      
      {/* Tabla */}
      <div className="bg-white shadow overflow-hidden sm:rounded-md">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Usuario
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Email
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Estado
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Creado
              </th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                Acciones
              </th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {loading ? (
              <tr>
                <td colSpan={5} className="px-6 py-4 text-center text-gray-500">
                  Cargando...
                </td>
              </tr>
            ) : users.length === 0 ? (
              <tr>
                <td colSpan={5} className="px-6 py-4 text-center text-gray-500">
                  No hay usuarios
                </td>
              </tr>
            ) : (
              users.map((user) => (
                <tr key={user.id}>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="text-sm font-medium text-gray-900">
                      {user.firstName} {user.lastName}
                    </div>
                    <div className="text-sm text-gray-500">
                      @{user.username}
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {user.email}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${
                      user.isActive 
                        ? 'bg-green-100 text-green-800' 
                        : 'bg-red-100 text-red-800'
                    }`}>
                      {user.isActive ? 'Activo' : 'Inactivo'}
                    </span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    {new Date(user.createdAt).toLocaleDateString()}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <div className="flex space-x-2">
                      <Button
                        size="sm"
                        variant="secondary"
                        onClick={() => setEditingUser(user)}
                      >
                        Editar
                      </Button>
                      <Button
                        size="sm"
                        variant="danger"
                        onClick={() => handleDeleteUser(user.id)}
                      >
                        Eliminar
                      </Button>
                    </div>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
      
      {/* Paginación */}
      <div className="mt-6 flex justify-between items-center">
        <div className="text-sm text-gray-700">
          Mostrando {users.length} de {pagination.total} usuarios
        </div>
        <div className="flex space-x-2">
          <Button
            size="sm"
            variant="secondary"
            disabled={pagination.page === 1}
            onClick={() => handlePageChange(pagination.page - 1)}
          >
            Anterior
          </Button>
          <span className="px-3 py-1 text-sm text-gray-700">
            Página {pagination.page} de {Math.ceil(pagination.total / pagination.limit)}
          </span>
          <Button
            size="sm"
            variant="secondary"
            disabled={pagination.page >= Math.ceil(pagination.total / pagination.limit)}
            onClick={() => handlePageChange(pagination.page + 1)}
          >
            Siguiente
          </Button>
        </div>
      </div>
      
      {/* Formularios */}
      {showForm && (
        <div className="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
          <div className="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
            <div className="mt-3">
              <h3 className="text-lg font-medium text-gray-900 mb-4">
                Crear Usuario
              </h3>
              <UserForm
                onSubmit={handleCreateUser}
                onCancel={() => setShowForm(false)}
                loading={loading}
              />
            </div>
          </div>
        </div>
      )}
      
      {editingUser && (
        <div className="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50">
          <div className="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white">
            <div className="mt-3">
              <h3 className="text-lg font-medium text-gray-900 mb-4">
                Editar Usuario
              </h3>
              <UserForm
                user={editingUser}
                onSubmit={handleUpdateUser}
                onCancel={() => setEditingUser(null)}
                loading={loading}
              />
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
```

### Paso 6: Implementar Autenticación en Frontend
**Tiempo estimado: 45 minutos**

#### 6.1 Crear Página de Login
```typescript
// frontend/src/pages/LoginPage.tsx
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuthStore } from '../stores/authStore';
import { Button } from '../components/ui/Button';

export const LoginPage: React.FC = () => {
  const navigate = useNavigate();
  const { login, loading, error, clearError } = useAuthStore();
  
  const [formData, setFormData] = useState({
    email: '',
    password: ''
  });
  
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    await login(formData);
    navigate('/');
  };
  
  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
    if (error) clearError();
  };
  
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full space-y-8">
        <div>
          <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
            Iniciar Sesión
          </h2>
        </div>
        
        <form className="mt-8 space-y-6" onSubmit={handleSubmit}>
          {error && (
            <div className="p-4 bg-red-100 border border-red-400 text-red-700 rounded">
              {error}
            </div>
          )}
          
          <div>
            <label htmlFor="email" className="block text-sm font-medium text-gray-700">
              Email
            </label>
            <input
              type="email"
              id="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              required
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
              placeholder="Ingresa tu email"
            />
          </div>
          
          <div>
            <label htmlFor="password" className="block text-sm font-medium text-gray-700">
              Contraseña
            </label>
            <input
              type="password"
              id="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              required
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500"
              placeholder="Ingresa tu contraseña"
            />
          </div>
          
          <Button
            type="submit"
            className="w-full"
            loading={loading}
          >
            Iniciar Sesión
          </Button>
        </form>
      </div>
    </div>
  );
};
```

#### 6.2 Crear Router con Protección
```typescript
// frontend/src/App.tsx
import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { useAuthStore } from './stores/authStore';
import { LoginPage } from './pages/LoginPage';
import { UsersPage } from './pages/UsersPage';

const ProtectedRoute: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated } = useAuthStore();
  return isAuthenticated ? <>{children}</> : <Navigate to="/login" />;
};

export const App: React.FC = () => {
  const { checkAuth } = useAuthStore();
  
  React.useEffect(() => {
    checkAuth();
  }, []);
  
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route 
            path="/users" 
            element={
              <ProtectedRoute>
                <UsersPage />
              </ProtectedRoute>
            } 
          />
          <Route path="/" element={<Navigate to="/users" />} />
        </Routes>
      </div>
    </Router>
  );
};
```

---

## 📤 Outputs Esperados

### UI Implementada
- ✅ **Types TypeScript** generados y personalizados
- ✅ **Stores/States** implementados con Zustand
- ✅ **Componentes UI** reutilizables creados
- ✅ **Páginas completas** implementadas

### Funcionalidades Completas
- ✅ **Autenticación** en frontend implementada
- ✅ **CRUD completo** para todas las entidades
- ✅ **Validaciones** de formularios implementadas
- ✅ **Manejo de errores** robusto

### Archivos Creados
- ✅ `frontend/src/types/` - Types TypeScript
- ✅ `frontend/src/stores/` - Stores de estado
- ✅ `frontend/src/components/` - Componentes UI
- ✅ `frontend/src/pages/` - Páginas completas

---

## ✅ Checkpoint de Validación

### Criterios de Completitud
- [ ] **Types** generados y personalizados
- [ ] **Stores** implementados correctamente
- [ ] **Componentes** funcionando sin errores
- [ ] **Páginas** implementadas completamente
- [ ] **Autenticación** funcionando
- [ ] **Navegación** implementada

### Comandos de Validación
```bash
# Verificar compilación
npm run build

# Ejecutar tests
npm run test

# Verificar linting
npm run lint

# Verificar aplicación
open http://localhost:3001
```

### Criterios de Éxito
- ✅ **Aplicación** compilando sin errores
- ✅ **Tests** pasando al 100%
- ✅ **Linting** sin errores
- ✅ **UI** funcionando correctamente

---

## 🚨 Señales de Alerta

### ❌ Errores Comunes
- **Types incorrectos**: Revisar generación automática
- **Stores no funcionan**: Verificar configuración de Zustand
- **Componentes no renderizan**: Revisar props y estado
- **Autenticación falla**: Verificar tokens y API

### ❌ Problemas de Integración
- **API no conecta**: Verificar configuración del cliente
- **Estados no se actualizan**: Revisar stores y efectos
- **Navegación falla**: Verificar rutas y protección

---

## 🎯 Próximos Pasos

Una vez completada la Fase 4:

1. **Verificar** que toda la UI funcione correctamente
2. **Confirmar** que la autenticación esté implementada
3. **Proceder** a la Fase 5: Integración

---

## 📚 Recursos Adicionales

### Documentación de Referencia
- `03-GUIDELINES/03-crud-pattern.md` - Patrón CRUD estándar
- `01-TEMPLATES/ui-specification.json` - Especificación UI

### Comandos Útiles
```bash
# Desarrollo
npm run dev

# Construcción
npm run build

# Tests
npm run test

# Linting
npm run lint
```

---

## 🏆 Recompensa por Completar la Fase

### ✅ Beneficios Inmediatos
- **UI completamente funcional** y responsive
- **Autenticación** implementada y segura
- **Componentes** reutilizables y mantenibles
- **Experiencia de usuario** optimizada

### ✅ Beneficios a Largo Plazo
- **Frontend escalable** y modular
- **Mantenimiento** simplificado
- **Desarrollo** más rápido
- **Calidad** de código profesional

**¡La Fase 4 establece la interfaz de usuario completa y profesional!** 🎉
