import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Shield, 
  CheckCircle, 
  XCircle, 
  Users, 
  Plus, 
  Search,
  Filter,
  Download,
  ChevronDown,
  ChevronLeft,
  ChevronRight,
  Eye,
  Edit,
  Trash2
} from 'lucide-react'
import { Modal } from '../components/ui/Modal'
import { RoleForm } from '../components/forms/RoleForm'
import { RoleService } from '../services/roleService'
import { UserService } from '../services/userService'

function RolesPage() {
  const [roles, setRoles] = useState<any[]>([])
  const [users, setUsers] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [showFilters, setShowFilters] = useState(false)
  const [selectedRoles, setSelectedRoles] = useState<string[]>([])
  const [currentPage, setCurrentPage] = useState(1)
  const [itemsPerPage, setItemsPerPage] = useState(10)
  const [sortField, setSortField] = useState('created_at')
  const [sortDirection, setSortDirection] = useState<'asc' | 'desc'>('desc')
  const navigate = useNavigate()
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [editingRole, setEditingRole] = useState<any>(null)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      setLoading(true)
      
      // Cargar datos usando servicios correctos
      const [rolesData, usersData] = await Promise.all([
        RoleService.getAll(),
        UserService.getAll()
      ])
      
      setRoles(rolesData)
      setUsers(usersData)
    } catch (error) {
      console.error('Error cargando datos:', error)
      // Datos de ejemplo si hay error
      setRoles([
        {
          id: '1',
          name: 'Administrador',
          description: 'Acceso completo al sistema',
          permissions: ['read', 'write', 'delete', 'admin'],
          user_count: 2,
          created_at: '2025-09-10T10:00:00Z',
          updated_at: '2025-09-10T10:00:00Z'
        },
        {
          id: '2',
          name: 'Editor',
          description: 'Puede crear y editar contenido',
          permissions: ['read', 'write'],
          user_count: 5,
          created_at: '2025-09-11T14:30:00Z',
          updated_at: '2025-09-11T14:30:00Z'
        },
        {
          id: '3',
          name: 'Lector',
          description: 'Solo lectura',
          permissions: ['read'],
          user_count: 8,
          created_at: '2025-09-12T09:15:00Z',
          updated_at: '2025-09-12T09:15:00Z'
        }
      ])
      
      setUsers([
        { id: '1', name: 'Admin User', email: 'admin@slp3.com' },
        { id: '2', name: 'Editor User', email: 'editor@slp3.com' }
      ])
    } finally {
      setLoading(false)
    }
  }

  // Calcular métricas
  const totalRoles = roles.length
  const activeRoles = roles.filter(r => r.is_active).length
  const inactiveRoles = roles.filter(r => !r.is_active).length
  const customRoles = roles.filter(r => r.type === 'custom').length

  // Filtrar roles por búsqueda
  const filteredRoles = roles.filter(role =>
    role.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    role.display_name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
    role.description?.toLowerCase().includes(searchTerm.toLowerCase())
  )

  // Ordenar roles
  const sortedRoles = [...filteredRoles].sort((a, b) => {
    const aValue = a[sortField] || ''
    const bValue = b[sortField] || ''
    
    if (sortDirection === 'asc') {
      return aValue > bValue ? 1 : -1
    } else {
      return aValue < bValue ? 1 : -1
    }
  })

  // Paginación
  const startIndex = (currentPage - 1) * itemsPerPage
  const endIndex = startIndex + itemsPerPage
  const paginatedRoles = sortedRoles.slice(startIndex, endIndex)
  const totalPages = Math.ceil(sortedRoles.length / itemsPerPage)

  const getUserCount = (roleId: string) => {
    return users.filter(u => u.role_id === roleId).length
  }

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  const handleSelectAll = () => {
    if (selectedRoles.length === paginatedRoles.length) {
      setSelectedRoles([])
    } else {
      setSelectedRoles(paginatedRoles.map(role => role.id))
    }
  }

  const handleSelectRole = (roleId: string) => {
    setSelectedRoles(prev => 
      prev.includes(roleId) 
        ? prev.filter(id => id !== roleId)
        : [...prev, roleId]
    )
  }

  const handleSort = (field: string) => {
    if (sortField === field) {
      setSortDirection(sortDirection === 'asc' ? 'desc' : 'asc')
    } else {
      setSortField(field)
      setSortDirection('asc')
    }
  }

  const handleExport = () => {
    const csvContent = generateCSV(filteredRoles)
    downloadCSV(csvContent, 'roles.csv')
  }

  const handleCreate = () => {
    setShowCreateModal(true)
  }

  const handleEdit = (role: any) => {
    setEditingRole(role)
    setShowCreateModal(true)
  }

  const handleDelete = async (roleId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este rol?')) {
      try {
        await RoleService.delete(roleId)
        setRoles(roles.filter(role => role.id !== roleId))
      } catch (error) {
        console.error('Error eliminando rol:', error)
      }
    }
  }

  const handleModalClose = () => {
    setShowCreateModal(false)
    setEditingRole(null)
  }

  const handleFormSuccess = () => {
    setShowCreateModal(false)
    setEditingRole(null)
    loadRoles()
  }

  const generateCSV = (data: any[]): string => {
    if (data.length === 0) return ''
    
    const headers = ['Nombre', 'Nombre Técnico', 'Descripción', 'Tipo', 'Estado', 'Usuarios', 'Creado']
    const rows = data.map(role => [
      role.name || '',
      role.display_name || '',
      role.description || '',
      role.type || '',
      role.is_active ? 'Activo' : 'Inactivo',
      getUserCount(role.id),
      formatDate(role.created_at)
    ])
    
    const csvRows = [headers, ...rows].map(row => 
      row.map(field => 
        typeof field === 'string' && field.includes(',') 
          ? `"${field}"` 
          : field
      ).join(',')
    )
    
    return csvRows.join('\n')
  }

  const downloadCSV = (content: string, filename: string) => {
    const blob = new Blob([content], { type: 'text/csv;charset=utf-8;' })
    const link = document.createElement('a')
    const url = URL.createObjectURL(blob)
    link.setAttribute('href', url)
    link.setAttribute('download', filename)
    link.style.visibility = 'hidden'
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando roles...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="p-8">
        
        {/* Header */}
        <div className="mb-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="w-12 h-12 bg-gray-100 rounded-xl flex items-center justify-center">
                <Shield className="w-6 h-6 text-gray-600" />
              </div>
              <div>
                <h1 className="text-3xl font-bold text-gray-900">Gestión de Roles</h1>
                <p className="text-gray-600">Administra los roles y permisos del sistema</p>
              </div>
            </div>
            <button 
              onClick={handleCreate}
              className="bg-gray-800 hover:bg-gray-900 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
            >
              <Plus className="w-5 h-5" />
              <span className="font-medium">+ Crear Rol</span>
            </button>
          </div>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-8">
          
          {/* Total Roles */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Total Roles</p>
                <p className="text-3xl font-bold text-gray-900">{totalRoles}</p>
              </div>
              <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                <Shield className="w-6 h-6 text-blue-600" />
              </div>
            </div>
          </div>

          {/* Roles Activos */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Roles Activos</p>
                <p className="text-3xl font-bold text-gray-900">{activeRoles}</p>
              </div>
              <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center">
                <CheckCircle className="w-6 h-6 text-green-600" />
              </div>
            </div>
          </div>

          {/* Roles Inactivos */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Roles Inactivos</p>
                <p className="text-3xl font-bold text-gray-900">{inactiveRoles}</p>
              </div>
              <div className="w-12 h-12 bg-red-100 rounded-xl flex items-center justify-center">
                <XCircle className="w-6 h-6 text-red-600" />
              </div>
            </div>
          </div>

          {/* Roles Personalizados */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Roles Personalizados</p>
                <p className="text-3xl font-bold text-gray-900">{customRoles}</p>
              </div>
              <div className="w-12 h-12 bg-purple-100 rounded-xl flex items-center justify-center">
                <Users className="w-6 h-6 text-purple-600" />
              </div>
            </div>
          </div>
        </div>

        {/* Tabla de Roles */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-semibold text-gray-900">
              Roles ({filteredRoles.length})
            </h3>
          </div>

          {/* Búsqueda y Acciones */}
          <div className="px-6 py-4 border-b border-gray-200">
            <div className="flex items-center space-x-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
                <input
                  type="text"
                  placeholder="Buscar por nombre, nombre mostrado o descripción..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>
              <button 
                onClick={() => setShowFilters(!showFilters)}
                className="flex items-center space-x-2 px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors"
              >
                <Filter className="w-5 h-5 text-gray-600" />
                <span className="text-gray-700 font-medium">Filtros</span>
              </button>
              <button 
                onClick={handleExport}
                className="flex items-center space-x-2 px-4 py-3 bg-green-100 text-green-700 rounded-xl hover:bg-green-200 transition-colors"
              >
                <Download className="w-5 h-5" />
                <span className="font-medium">Exportar</span>
              </button>
            </div>
          </div>

          {/* Tabla */}
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-4 text-left">
                    <input
                      type="checkbox"
                      checked={selectedRoles.length === paginatedRoles.length && paginatedRoles.length > 0}
                      onChange={handleSelectAll}
                      className="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
                    />
                  </th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ROL</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">NOMBRE TÉCNICO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">DESCRIPCIÓN</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TIPO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ESTADO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">USUARIOS</th>
                  <th 
                    className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase cursor-pointer hover:bg-gray-100"
                    onClick={() => handleSort('created_at')}
                  >
                    CREADO {sortField === 'created_at' && (sortDirection === 'desc' ? '↓' : '↑')}
                  </th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase"></th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200">
                {paginatedRoles.map((role) => (
                  <tr key={role.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4">
                      <input
                        type="checkbox"
                        checked={selectedRoles.includes(role.id)}
                        onChange={() => handleSelectRole(role.id)}
                        className="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
                      />
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-3">
                        <div className="w-8 h-8 bg-purple-100 rounded-lg flex items-center justify-center">
                          <Shield className="w-4 h-4 text-purple-600" />
                        </div>
                        <div>
                          <div className="text-sm font-medium text-gray-900">{role.name}</div>
                          <div className="text-xs text-gray-500">ID: {role.id.slice(0, 8)}...</div>
                        </div>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">{role.display_name || role.name}</td>
                    <td className="px-6 py-4 text-sm text-gray-900">{role.description || 'Sin descripción'}</td>
                    <td className="px-6 py-4">
                      <span className="inline-flex px-3 py-1 text-xs font-semibold rounded-full bg-purple-100 text-purple-800">
                        {role.type || 'Sistema'}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <span className={`inline-flex px-3 py-1 text-xs font-semibold rounded-full ${
                        role.is_active 
                          ? 'bg-green-100 text-green-800' 
                          : 'bg-red-100 text-red-800'
                      }`}>
                        {role.is_active ? 'Activo' : 'Inactivo'}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <Users className="w-4 h-4 text-gray-400" />
                        <span className="text-sm text-gray-900">{getUserCount(role.id)}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {formatDate(role.created_at)}
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <button
                          onClick={() => navigate(`/roles/${role.id}`)}
                          className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors"
                          title="Ver detalles"
                        >
                          <Eye className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => handleEdit(role)}
                          className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors"
                          title="Editar"
                        >
                          <Edit className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => handleDelete(role.id)}
                          className="p-2 text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors"
                          title="Eliminar"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {/* Paginación */}
          <div className="px-6 py-4 border-t border-gray-200">
            <div className="flex items-center justify-between">
              <div className="text-sm text-gray-700">
                Mostrando {startIndex + 1} a {Math.min(endIndex, filteredRoles.length)} de {filteredRoles.length} roles
              </div>
              
              <div className="flex items-center space-x-4">
                <div className="flex items-center space-x-2">
                  <span className="text-sm text-gray-700">10 por página</span>
                  <ChevronDown className="w-4 h-4 text-gray-400" />
                </div>
                
                <div className="flex items-center space-x-2">
                  <button
                    onClick={() => setCurrentPage(Math.max(1, currentPage - 1))}
                    disabled={currentPage === 1}
                    className="px-3 py-2 text-sm text-gray-700 hover:bg-gray-100 rounded-lg disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    Anterior
                  </button>
                  
                  <button className="px-3 py-2 text-sm bg-blue-600 text-white rounded-lg">
                    {currentPage}
                  </button>
                  
                  <button
                    onClick={() => setCurrentPage(Math.min(totalPages, currentPage + 1))}
                    disabled={currentPage === totalPages}
                    className="px-3 py-2 text-sm text-gray-700 hover:bg-gray-100 rounded-lg disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    Siguiente
                  </button>
                </div>
              </div>
            </div>
          </div>

          {filteredRoles.length === 0 && (
            <div className="text-center py-12">
              <Shield className="w-12 h-12 text-gray-400 mx-auto mb-4" />
              <h3 className="text-lg font-medium text-gray-900 mb-2">No se encontraron roles</h3>
              <p className="text-gray-500 mb-6">
                {searchTerm ? 'Intenta con otros términos de búsqueda' : 'Comienza creando tu primer rol'}
              </p>
              {!searchTerm && (
                <button 
                  onClick={handleCreate}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 mx-auto transition-colors"
                >
                  <Plus className="w-5 h-5" />
                  <span>Crear Primer Rol</span>
                </button>
              )}
            </div>
          )}
        </div>
      </div>

      {/* Modal para crear/editar rol */}
      <Modal
        isOpen={showCreateModal}
        onClose={handleModalClose}
        title={editingRole ? 'Editar Rol' : 'Nuevo Rol'}
      >
        <RoleForm
          role={editingRole}
          onSuccess={handleFormSuccess}
          onCancel={handleModalClose}
        />
      </Modal>
    </div>
  )
}

export default RolesPage
