import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Plus, 
  Search, 
  Filter, 
  ChevronDown,
  Eye,
  Edit,
  Trash2,
  MoreVertical,
  Globe,
  Target,
  Users,
  Calendar,
  BarChart3,
  FileText,
  Play,
  Pause,
  Archive
} from 'lucide-react'
import { Modal } from '../components/ui/Modal'
import { LandingForm } from '../components/forms/LandingForm'
import { ActionIcons } from '../components/ui/ActionIcons'

function LandingsPage() {
  const [landings, setLandings] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('all')
  const [showAdvancedFilters, setShowAdvancedFilters] = useState(false)
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [editingLanding, setEditingLanding] = useState<any>(null)
  const navigate = useNavigate()

  useEffect(() => {
    loadLandings()
  }, [])

  const loadLandings = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch('http://localhost:8000/api/v1/landings/', {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      })

      if (response.ok) {
        const data = await response.json()
        setLandings(data)
      } else {
        // Si no existe el endpoint, crear datos de ejemplo
        setLandings([
          {
            id: '1',
            name: 'Landing de Bienvenida',
            url: 'https://ejemplo.com/bienvenida',
            campaign_name: 'Campaña de Onboarding',
            status: 'published',
            created_at: '2025-09-10T10:00:00Z',
            leads_count: 45,
            conversion_rate: 12.5
          },
          {
            id: '2',
            name: 'Landing de Producto',
            url: 'https://ejemplo.com/producto',
            campaign_name: 'Campaña de Ventas',
            status: 'draft',
            created_at: '2025-09-11T14:30:00Z',
            leads_count: 0,
            conversion_rate: 0
          },
          {
            id: '3',
            name: 'Landing de Newsletter',
            url: 'https://ejemplo.com/newsletter',
            campaign_name: 'Campaña de Email',
            status: 'paused',
            created_at: '2025-09-12T09:15:00Z',
            leads_count: 23,
            conversion_rate: 8.2
          }
        ])
      }
    } catch (error) {
      console.error('Error cargando landings:', error)
      // Datos de ejemplo en caso de error
      setLandings([
        {
          id: '1',
          name: 'Landing de Bienvenida',
          url: 'https://ejemplo.com/bienvenida',
          campaign_name: 'Campaña de Onboarding',
          status: 'published',
          created_at: '2025-09-10T10:00:00Z',
          leads_count: 45,
          conversion_rate: 12.5
        },
        {
          id: '2',
          name: 'Landing de Producto',
          url: 'https://ejemplo.com/producto',
          campaign_name: 'Campaña de Ventas',
          status: 'draft',
          created_at: '2025-09-11T14:30:00Z',
          leads_count: 0,
          conversion_rate: 0
        },
        {
          id: '3',
          name: 'Landing de Newsletter',
          url: 'https://ejemplo.com/newsletter',
          campaign_name: 'Campaña de Email',
          status: 'paused',
          created_at: '2025-09-12T09:15:00Z',
          leads_count: 23,
          conversion_rate: 8.2
        }
      ])
    } finally {
      setLoading(false)
    }
  }

  const handleCreate = () => {
    setEditingLanding(null)
    setShowCreateModal(true)
  }

  const handleEdit = (landing: any) => {
    setEditingLanding(landing)
    setShowCreateModal(true)
  }

  const handleModalClose = () => {
    setShowCreateModal(false)
    setEditingLanding(null)
  }

  const handleFormSuccess = () => {
    setShowCreateModal(false)
    setEditingLanding(null)
    loadLandings()
  }

  // Calcular métricas específicas
  const totalLandings = landings.length
  const publishedLandings = landings.filter(l => l.status === 'published').length
  const draftLandings = landings.filter(l => l.status === 'draft').length
  const pausedLandings = landings.filter(l => l.status === 'paused').length
  const archivedLandings = landings.filter(l => l.status === 'archived').length

  // Filtrar landings
  const filteredLandings = landings.filter(landing => {
    const matchesSearch = landing.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         landing.url?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         landing.campaign_name?.toLowerCase().includes(searchTerm.toLowerCase())
    
    const matchesStatus = statusFilter === 'all' || landing.status === statusFilter
    
    return matchesSearch && matchesStatus
  })

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'published': return 'text-green-600 bg-green-100'
      case 'draft': return 'text-orange-600 bg-orange-100'
      case 'paused': return 'text-yellow-600 bg-yellow-100'
      case 'archived': return 'text-red-600 bg-red-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const getStatusLabel = (status: string) => {
    switch (status) {
      case 'published': return 'Publicada'
      case 'draft': return 'Borrador'
      case 'paused': return 'Pausada'
      case 'archived': return 'Archivada'
      default: return 'Desconocido'
    }
  }

  const handleDeleteLanding = async (landingId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar esta landing page?')) {
      try {
        const token = localStorage.getItem('auth_token')
        const response = await fetch(`http://localhost:8000/api/v1/landings/${landingId}`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${token}`,
          },
        })

        if (response.ok) {
          await loadLandings() // Recargar datos
        }
      } catch (error) {
        console.error('Error eliminando landing:', error)
      }
    }
  }

  const handleToggleStatus = async (landingId: string, currentStatus: string) => {
    const newStatus = currentStatus === 'published' ? 'paused' : 'published'
    
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch(`http://localhost:8000/api/v1/landings/${landingId}`, {
        method: 'PATCH',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ status: newStatus }),
      })

      if (response.ok) {
        await loadLandings() // Recargar datos
      }
    } catch (error) {
      console.error('Error actualizando estado:', error)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando landing pages...</p>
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
            <div>
              <h1 className="text-3xl font-bold text-gray-900 mb-2">Landing Pages</h1>
              <p className="text-gray-600">Gestiona las landing pages de marketing</p>
            </div>
            <button 
              onClick={handleCreate}
              className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
            >
              <Plus className="w-5 h-5" />
              <span className="font-medium">+ Nueva Landing Page</span>
            </button>
          </div>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-5 gap-6 mb-8">
          
          {/* Total */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-gray-900 mb-1">{totalLandings}</div>
              <div className="text-sm text-gray-600">Total</div>
            </div>
          </div>

          {/* Publicadas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-1">{publishedLandings}</div>
              <div className="text-sm text-green-600">Publicadas</div>
            </div>
          </div>

          {/* Borradores */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-orange-600 mb-1">{draftLandings}</div>
              <div className="text-sm text-orange-600">Borradores</div>
            </div>
          </div>

          {/* Pausadas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-yellow-600 mb-1">{pausedLandings}</div>
              <div className="text-sm text-yellow-600">Pausadas</div>
            </div>
          </div>

          {/* Archivadas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-red-600 mb-1">{archivedLandings}</div>
              <div className="text-sm text-red-600">Archivadas</div>
            </div>
          </div>
        </div>

        {/* Búsqueda y Filtros */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
          <div className="flex items-center space-x-4">
            <div className="flex-1 relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
              <input
                type="text"
                placeholder="Buscar landing pages..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>
            
            <div className="relative">
              <select
                value={statusFilter}
                onChange={(e) => setStatusFilter(e.target.value)}
                className="appearance-none bg-white border border-gray-200 rounded-xl px-4 py-3 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="all">Todos los estados</option>
                <option value="published">Publicadas</option>
                <option value="draft">Borradores</option>
                <option value="paused">Pausadas</option>
                <option value="archived">Archivadas</option>
              </select>
              <ChevronDown className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5 pointer-events-none" />
            </div>
            
            <button 
              onClick={() => setShowAdvancedFilters(!showAdvancedFilters)}
              className="flex items-center space-x-2 px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors"
            >
              <Filter className="w-5 h-5 text-gray-600" />
              <span className="text-gray-700 font-medium">Más Filtros</span>
            </button>
          </div>
        </div>

        {/* Lista de Landing Pages */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-semibold text-gray-900">
              Lista de Landing Pages ({filteredLandings.length})
            </h3>
          </div>
          
          {filteredLandings.length === 0 ? (
            <div className="text-center py-16">
              <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-6">
                <Target className="w-8 h-8 text-gray-400" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">No hay landing pages registradas</h3>
              <p className="text-gray-500 mb-8">
                {searchTerm || statusFilter !== 'all'
                  ? 'No se encontraron landing pages con los filtros aplicados' 
                  : 'Comienza creando tu primera landing page de marketing'
                }
              </p>
              {!searchTerm && statusFilter === 'all' && (
                <button 
                  onClick={() => navigate('/landings/new')}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl flex items-center space-x-3 mx-auto transition-colors shadow-lg hover:shadow-xl"
                >
                  <Plus className="w-5 h-5" />
                  <span className="font-medium">Crear Primera Landing Page</span>
                </button>
              )}
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">NOMBRE</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">URL</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">CAMPAÑA ASOCIADA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ESTADO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA CREACIÓN</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">LEADS</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">CONVERSIÓN</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {filteredLandings.map((landing) => (
                    <tr key={landing.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <div className="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center">
                            <FileText className="w-4 h-4 text-blue-600" />
                          </div>
                          <div>
                            <div className="text-sm font-medium text-gray-900">{landing.name}</div>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-2">
                          <Globe className="w-4 h-4 text-gray-400" />
                          <a 
                            href={landing.url} 
                            target="_blank" 
                            rel="noopener noreferrer"
                            className="text-blue-600 hover:text-blue-800 text-sm truncate max-w-xs"
                          >
                            {landing.url}
                          </a>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {landing.campaign_name}
                      </td>
                      <td className="px-6 py-4">
                        <span className={`inline-flex px-3 py-1 text-xs font-semibold rounded-full ${getStatusColor(landing.status)}`}>
                          {getStatusLabel(landing.status)}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {formatDate(landing.created_at)}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        <div className="flex items-center space-x-1">
                          <Users className="w-4 h-4 text-gray-400" />
                          <span>{landing.leads_count}</span>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        <div className="flex items-center space-x-1">
                          <BarChart3 className="w-4 h-4 text-gray-400" />
                          <span>{landing.conversion_rate}%</span>
                        </div>
                      </td>
                      <td className="px-6 py-4">
                        <ActionIcons
                          onView={() => navigate(`/landings/${landing.id}`)}
                          onEdit={() => navigate(`/landings/${landing.id}/edit`)}
                          onPlay={() => handleToggleStatus(landing.id, landing.status)}
                          onPause={() => handleToggleStatus(landing.id, landing.status)}
                          onDelete={() => handleDeleteLanding(landing.id)}
                          status={landing.status}
                        />
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>

      {/* Modal para crear/editar landing */}
      <Modal
        isOpen={showCreateModal}
        onClose={handleModalClose}
        title={editingLanding ? 'Editar Landing Page' : 'Nueva Landing Page'}
      >
        <LandingForm
          landing={editingLanding}
          onSuccess={handleFormSuccess}
          onCancel={handleModalClose}
        />
      </Modal>
    </div>
  )
}

export default LandingsPage