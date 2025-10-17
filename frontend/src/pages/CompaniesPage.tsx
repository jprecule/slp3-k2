import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Building2, 
  CheckCircle, 
  XCircle, 
  Users, 
  Plus, 
  Search, 
  Filter,
  Eye,
  Edit,
  MoreVertical,
  Globe,
  Calendar,
  Activity,
  Target,
  FileText,
  X
} from 'lucide-react'
import { Modal } from '../components/ui/Modal'
import { CompanyForm } from '../components/forms/CompanyForm'

function CompaniesPage() {
  const [companies, setCompanies] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [showFilters, setShowFilters] = useState(false)
  const [showAllCompanies, setShowAllCompanies] = useState(false)
  const [statusFilter, setStatusFilter] = useState<string>('')
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [showViewModal, setShowViewModal] = useState(false)
  const [editingCompany, setEditingCompany] = useState<any>(null)
  const [viewingCompany, setViewingCompany] = useState<any>(null)
  const navigate = useNavigate()

  useEffect(() => {
    loadCompanies()
  }, [])

  const loadCompanies = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch('http://localhost:8000/api/v1/companies/with-counts', {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      })

      if (response.ok) {
        const data = await response.json()
        setCompanies(data)
      }
    } catch (error) {
      console.error('Error cargando empresas:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleCreate = () => {
    setEditingCompany(null)
    setShowCreateModal(true)
  }

  const handleEdit = (company: any) => {
    setEditingCompany(company)
    setShowCreateModal(true)
  }

  const handleViewDetails = (company: any) => {
    setViewingCompany(company)
    setShowViewModal(true)
  }

  const handleModalClose = () => {
    setShowCreateModal(false)
    setEditingCompany(null)
  }

  const handleViewModalClose = () => {
    setShowViewModal(false)
    setViewingCompany(null)
  }

  const handleFormSuccess = () => {
    setShowCreateModal(false)
    setEditingCompany(null)
    loadCompanies() // Recargar lista
  }

  const handleStatusChange = async (companyId: string, isActive: boolean) => {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch(`http://localhost:8000/api/v1/companies/${companyId}`, {
        method: 'PUT',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          status: isActive ? 'inactive' : 'active'
        }),
      })

      if (response.ok) {
        loadCompanies() // Recargar lista
      } else {
        console.error('Error actualizando estado de empresa')
      }
    } catch (error) {
      console.error('Error actualizando estado de empresa:', error)
    }
  }

  // Calcular métricas
  const totalCompanies = companies.length
  const activeCompanies = companies.filter(c => c.status === 'active').length
  const inactiveCompanies = companies.filter(c => c.status === 'inactive').length
  const withDomain = companies.filter(c => c.domain && c.domain.trim() !== '').length

  // Filtrar y ordenar empresas
  const filteredCompanies = companies
    .filter(company => {
      // Filtro por búsqueda
      const matchesSearch = company.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        company.slug.toLowerCase().includes(searchTerm.toLowerCase()) ||
        (company.domain && company.domain.toLowerCase().includes(searchTerm.toLowerCase()))
      
      // Filtro por estado
      let matchesStatus
      if (statusFilter) {
        // Si hay filtro de estado específico, usar ese
        matchesStatus = company.status === statusFilter
      } else if (showAllCompanies) {
        // En modo "Ver Todas", mostrar todas excepto las eliminadas
        matchesStatus = company.status !== 'deleted'
      } else {
        // En modo normal, mostrar solo las activas
        matchesStatus = company.status === 'active'
      }
      
      return matchesSearch && matchesStatus
    })
    .sort((a, b) => {
      // Primero ordenar por estado: activas primero
      if (a.status === 'active' && b.status !== 'active') return -1
      if (a.status !== 'active' && b.status === 'active') return 1
      
      // Luego ordenar alfabéticamente por nombre
      return a.name.localeCompare(b.name, 'es', { sensitivity: 'base' })
    })

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  const getInitials = (name: string) => {
    return name.split(' ').map(word => word.charAt(0)).join('').toUpperCase().slice(0, 2)
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando empresas...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="p-8">
        
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Empresas</h1>
          <p className="text-gray-600">Gestiona las empresas del sistema</p>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-8">
          
          {/* Total Empresas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Total Empresas</p>
                <p className="text-3xl font-bold text-gray-900">{totalCompanies}</p>
              </div>
              <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                <Building2 className="w-6 h-6 text-blue-600" />
              </div>
            </div>
          </div>

          {/* Empresas Activas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Empresas Activas</p>
                <p className="text-3xl font-bold text-gray-900">{activeCompanies}</p>
              </div>
              <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center">
                <CheckCircle className="w-6 h-6 text-green-600" />
              </div>
            </div>
          </div>

          {/* Empresas Inactivas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Empresas Inactivas</p>
                <p className="text-3xl font-bold text-gray-900">{inactiveCompanies}</p>
              </div>
              <div className="w-12 h-12 bg-red-100 rounded-xl flex items-center justify-center">
                <XCircle className="w-6 h-6 text-red-600" />
              </div>
            </div>
          </div>

          {/* Con Dominio */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Con Dominio</p>
                <p className="text-3xl font-bold text-gray-900">{withDomain}</p>
              </div>
              <div className="w-12 h-12 bg-purple-100 rounded-xl flex items-center justify-center">
                <Globe className="w-6 h-6 text-purple-600" />
              </div>
            </div>
          </div>
        </div>

        {/* Botón Nueva Empresa */}
        <div className="mb-6">
          <button 
            onClick={handleCreate}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors shadow-sm"
          >
            <Plus className="w-5 h-5" />
            <span className="font-medium">+ Nueva Empresa</span>
          </button>
        </div>

        {/* Búsqueda y Filtros */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
          <div className="flex items-center space-x-4">
            <div className="flex-1 relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
              <input
                type="text"
                placeholder="Buscar empresas..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>
            <button 
              onClick={() => setShowFilters(!showFilters)}
              className={`flex items-center space-x-2 px-4 py-3 border rounded-xl transition-colors ${
                statusFilter 
                  ? 'border-blue-500 bg-blue-50 text-blue-700' 
                  : 'border-gray-200 hover:bg-gray-50 text-gray-700'
              }`}
            >
              <Filter className="w-5 h-5" />
              <span className="font-medium">Filtros</span>
              {statusFilter && (
                <span className="bg-blue-600 text-white text-xs px-2 py-1 rounded-full">
                  {statusFilter === 'active' ? 'Activa' : 
                   statusFilter === 'inactive' ? 'Inactiva' :
                   statusFilter === 'suspended' ? 'Suspendida' :
                   statusFilter === 'pending' ? 'Pendiente' :
                   statusFilter === 'deleted' ? 'Eliminada' : statusFilter}
                </span>
              )}
            </button>
            <button 
              onClick={() => setShowAllCompanies(!showAllCompanies)}
              className={`flex items-center space-x-2 px-4 py-3 border rounded-xl transition-colors ${
                showAllCompanies 
                  ? 'border-blue-500 bg-blue-50 text-blue-700' 
                  : 'border-gray-200 hover:bg-gray-50 text-gray-700'
              }`}
            >
              <Building2 className="w-5 h-5" />
              <span className="font-medium">Ver Todas</span>
            </button>
          </div>
        </div>

        {/* Panel de Filtros */}
        {showFilters && (
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-semibold text-gray-900">Filtros</h3>
              <button 
                onClick={() => setShowFilters(false)}
                className="text-gray-400 hover:text-gray-600"
              >
                <X className="w-5 h-5" />
              </button>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {/* Filtro por Estado */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Estado
                </label>
                <select
                  value={statusFilter}
                  onChange={(e) => setStatusFilter(e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="">Todos los estados</option>
                  <option value="active">Activa</option>
                  <option value="inactive">Inactiva</option>
                  <option value="suspended">Suspendida</option>
                  <option value="pending">Pendiente</option>
                  <option value="deleted">Eliminada</option>
                </select>
              </div>
            </div>
            
            {/* Botones de acción */}
            <div className="flex justify-end space-x-3 mt-4 pt-4 border-t border-gray-200">
              <button
                onClick={() => {
                  setStatusFilter('')
                  setShowAllCompanies(false)
                }}
                className="px-4 py-2 text-gray-600 border border-gray-300 rounded-lg hover:bg-gray-50"
              >
                Limpiar Filtros
              </button>
              <button
                onClick={() => setShowFilters(false)}
                className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
              >
                Aplicar Filtros
              </button>
            </div>
          </div>
        )}

        {/* Tabla de Empresas */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-semibold text-gray-900">
              Lista de Empresas ({filteredCompanies.length})
            </h3>
          </div>
          
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700">EMPRESA</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700">ESTADO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700">USUARIOS</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700">CAMPAÑAS</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700">LANDINGS</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700">FECHA DE CREACIÓN</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700">ACCIONES</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200">
                {filteredCompanies.map((company) => (
                  <tr key={company.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-3">
                        <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
                          <span className="text-sm font-semibold text-blue-600">
                            {getInitials(company.name)}
                          </span>
                        </div>
                        <div>
                          <div className="text-sm font-medium text-gray-900">{company.name}</div>
                          <div className="text-sm text-gray-500">{company.slug}</div>
                        </div>
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <span className={`inline-flex px-3 py-1 text-xs font-semibold rounded-full ${
                        company.status === 'active' 
                          ? 'bg-green-100 text-green-800' 
                          : company.status === 'inactive'
                          ? 'bg-red-100 text-red-800'
                          : company.status === 'suspended'
                          ? 'bg-yellow-100 text-yellow-800'
                          : company.status === 'pending'
                          ? 'bg-blue-100 text-blue-800'
                          : company.status === 'deleted'
                          ? 'bg-gray-100 text-gray-800'
                          : 'bg-gray-100 text-gray-800'
                      }`}>
                        {company.status === 'active' ? 'Activa' : 
                         company.status === 'inactive' ? 'Inactiva' :
                         company.status === 'suspended' ? 'Suspendida' :
                         company.status === 'pending' ? 'Pendiente' :
                         company.status === 'deleted' ? 'Eliminada' : company.status}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <Users className="w-4 h-4 text-blue-600" />
                        <span className="text-sm text-gray-900">{company.user_count || 0}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <Target className="w-4 h-4 text-purple-600" />
                        <span className="text-sm text-gray-900">{company.campaign_count || 0}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <FileText className="w-4 h-4 text-green-600" />
                        <span className="text-sm text-gray-900">{company.landing_count || 0}</span>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {formatDate(company.created_at)}
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <button 
                          onClick={() => handleViewDetails(company)}
                          className="text-blue-600 hover:text-blue-800 p-1 rounded"
                          title="Ver detalles"
                        >
                          <Eye className="w-4 h-4" />
                        </button>
                        <button 
                          onClick={() => handleEdit(company)}
                          className="text-gray-600 hover:text-gray-800 p-1 rounded"
                          title="Editar"
                        >
                          <Edit className="w-4 h-4" />
                        </button>
                        <button 
                          onClick={() => handleStatusChange(company.id, company.status === 'active')}
                          className={`p-1 rounded-lg transition-colors ${
                            company.status === 'active' 
                              ? 'text-red-600 hover:bg-red-50' 
                              : 'text-green-600 hover:bg-green-50'
                          }`}
                          title={company.status === 'active' ? 'Desactivar empresa' : 'Activar empresa'}
                        >
                          <Activity className="w-4 h-4" />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {filteredCompanies.length === 0 && (
            <div className="text-center py-12">
              <Building2 className="w-12 h-12 text-gray-400 mx-auto mb-4" />
              <h3 className="text-lg font-medium text-gray-900 mb-2">No se encontraron empresas</h3>
              <p className="text-gray-500 mb-6">
                {searchTerm ? 'Intenta con otros términos de búsqueda' : 'Comienza creando tu primera empresa'}
              </p>
              {!searchTerm && (
                <button 
                  onClick={() => navigate('/companies/new')}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 mx-auto transition-colors"
                >
                  <Plus className="w-5 h-5" />
                  <span>Crear Primera Empresa</span>
                </button>
              )}
            </div>
          )}
        </div>
      </div>

      {/* Modal para crear/editar empresa */}
      <Modal
        isOpen={showCreateModal}
        onClose={handleModalClose}
        title={editingCompany ? 'Editar Empresa' : 'Nueva Empresa'}
      >
        <CompanyForm
          company={editingCompany}
          onSuccess={handleFormSuccess}
          onCancel={handleModalClose}
        />
      </Modal>

      {/* Modal para ver detalles de empresa */}
      <Modal
        isOpen={showViewModal}
        onClose={handleViewModalClose}
        title="Detalles de la Empresa"
      >
        <CompanyForm
          company={viewingCompany}
          onSuccess={() => {}} // No hacer nada en vista
          onCancel={handleViewModalClose}
          readOnly={true}
        />
      </Modal>
    </div>
  )
}

export default CompaniesPage