import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Target, 
  Play, 
  FileText, 
  Pause, 
  Archive, 
  Plus, 
  Search,
  Filter,
  ChevronDown,
  Calendar,
  Users,
  Eye,
  Edit,
  MoreVertical
} from 'lucide-react'
import { Modal } from '../components/ui/Modal'
import { CampaignForm } from '../components/forms/CampaignForm'

function CampaignsPage() {
  const [campaigns, setCampaigns] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('all')
  const [showMoreFilters, setShowMoreFilters] = useState(false)
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [editingCampaign, setEditingCampaign] = useState<any>(null)
  const navigate = useNavigate()

  useEffect(() => {
    loadCampaigns()
  }, [])

  const loadCampaigns = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch('http://localhost:8000/api/v1/campaigns/', {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      })

      if (response.ok) {
        const data = await response.json()
        setCampaigns(data)
      }
    } catch (error) {
      console.error('Error cargando campañas:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleCreate = () => {
    setEditingCampaign(null)
    setShowCreateModal(true)
  }

  const handleEdit = (campaign: any) => {
    setEditingCampaign(campaign)
    setShowCreateModal(true)
  }

  const handleModalClose = () => {
    setShowCreateModal(false)
    setEditingCampaign(null)
  }

  const handleFormSuccess = () => {
    setShowCreateModal(false)
    setEditingCampaign(null)
    loadCampaigns() // Recargar lista
  }

  // Calcular métricas específicas
  const totalCampaigns = campaigns.length
  const activeCampaigns = campaigns.filter(c => c.status === 'active').length
  const draftCampaigns = campaigns.filter(c => c.status === 'draft').length
  const pausedCampaigns = campaigns.filter(c => c.status === 'paused').length
  const archivedCampaigns = campaigns.filter(c => c.status === 'archived').length

  // Filtrar campañas
  const filteredCampaigns = campaigns.filter(campaign => {
    const matchesSearch = campaign.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         campaign.description?.toLowerCase().includes(searchTerm.toLowerCase())
    
    const matchesStatus = statusFilter === 'all' || campaign.status === statusFilter
    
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
      case 'active': return 'text-green-600 bg-green-100'
      case 'draft': return 'text-orange-600 bg-orange-100'
      case 'paused': return 'text-orange-600 bg-orange-100'
      case 'archived': return 'text-red-600 bg-red-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const getStatusLabel = (status: string) => {
    switch (status) {
      case 'active': return 'Activa'
      case 'draft': return 'Borrador'
      case 'paused': return 'Pausada'
      case 'archived': return 'Archivada'
      default: return 'Desconocido'
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando campañas...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="p-8">
        
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Campañas</h1>
          <p className="text-gray-600 mb-6">Gestiona las campañas de marketing</p>
          
          {/* Botón Nueva Campaña */}
          <button 
            onClick={handleCreate}
            className="bg-gradient-to-r from-blue-500 to-blue-600 hover:from-blue-600 hover:to-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-all duration-200 shadow-lg hover:shadow-xl"
          >
            <Plus className="w-5 h-5" />
            <span className="font-medium">+ Nueva Campaña</span>
          </button>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-5 gap-6 mb-8">
          
          {/* Total */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-gray-900 mb-1">{totalCampaigns}</div>
              <div className="text-sm text-gray-600">Total</div>
            </div>
          </div>

          {/* Activas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-1">{activeCampaigns}</div>
              <div className="text-sm text-green-600">Activas</div>
            </div>
          </div>

          {/* Borradores */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-orange-600 mb-1">{draftCampaigns}</div>
              <div className="text-sm text-orange-600">Borradores</div>
            </div>
          </div>

          {/* Pausadas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-orange-600 mb-1">{pausedCampaigns}</div>
              <div className="text-sm text-orange-600">Pausadas</div>
            </div>
          </div>

          {/* Archivadas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-red-600 mb-1">{archivedCampaigns}</div>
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
                placeholder="Buscar campañas..."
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
                <option value="active">Activas</option>
                <option value="draft">Borradores</option>
                <option value="paused">Pausadas</option>
                <option value="archived">Archivadas</option>
              </select>
              <ChevronDown className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5 pointer-events-none" />
            </div>
            
            <button 
              onClick={() => setShowMoreFilters(!showMoreFilters)}
              className="flex items-center space-x-2 px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors"
            >
              <Filter className="w-5 h-5 text-gray-600" />
              <span className="text-gray-700 font-medium">Más Filtros</span>
            </button>
          </div>
        </div>

        {/* Lista de Campañas */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-semibold text-gray-900">
              Lista de Campañas ({filteredCampaigns.length})
            </h3>
          </div>

          {filteredCampaigns.length === 0 ? (
            <div className="text-center py-12">
              <Target className="w-12 h-12 text-gray-400 mx-auto mb-4" />
              <h3 className="text-lg font-medium text-gray-900 mb-2">No hay campañas registradas</h3>
              <p className="text-gray-500 mb-6">
                {searchTerm || statusFilter !== 'all' 
                  ? 'No se encontraron campañas con los filtros aplicados' 
                  : 'Comienza creando tu primera campaña de marketing'
                }
              </p>
              {!searchTerm && statusFilter === 'all' && (
                <button 
                  onClick={() => navigate('/campaigns/new')}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 mx-auto transition-colors"
                >
                  <Plus className="w-5 h-5" />
                  <span>Crear Primera Campaña</span>
                </button>
              )}
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">CAMPAÑA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ESTADO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA INICIO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA FIN</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">LEADS</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">CONVERSIONES</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {filteredCampaigns.map((campaign) => (
                    <tr key={campaign.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
                            <Target className="w-5 h-5 text-blue-600" />
                          </div>
                          <div>
                            <div className="text-sm font-medium text-gray-900">{campaign.name}</div>
                            <div className="text-sm text-gray-500">{campaign.description}</div>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-4">
                        <span className={`inline-flex px-3 py-1 text-xs font-semibold rounded-full ${getStatusColor(campaign.status)}`}>
                          {getStatusLabel(campaign.status)}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {campaign.start_date ? formatDate(campaign.start_date) : '-'}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {campaign.end_date ? formatDate(campaign.end_date) : '-'}
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-2">
                          <Users className="w-4 h-4 text-gray-400" />
                          <span className="text-sm text-gray-900">{campaign.leads_count || 0}</span>
                        </div>
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-2">
                          <Eye className="w-4 h-4 text-gray-400" />
                          <span className="text-sm text-gray-900">{campaign.conversions_count || 0}</span>
                        </div>
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <button 
                            onClick={() => navigate(`/campaigns/${campaign.id}`)}
                            className="text-blue-600 hover:text-blue-800 text-sm font-medium"
                          >
                            Ver detalles
                          </button>
                          <button 
                            onClick={() => navigate(`/campaigns/${campaign.id}/edit`)}
                            className="text-gray-600 hover:text-gray-800 text-sm font-medium"
                          >
                            Editar
                          </button>
                          <button className="p-1 text-gray-400 hover:text-gray-600 rounded-lg transition-colors">
                            <MoreVertical className="w-4 h-4" />
                          </button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>

      {/* Modal para crear/editar campaña */}
      <Modal
        isOpen={showCreateModal}
        onClose={handleModalClose}
        title={editingCampaign ? 'Editar Campaña' : 'Nueva Campaña'}
      >
        <CampaignForm
          campaign={editingCampaign}
          onSuccess={handleFormSuccess}
          onCancel={handleModalClose}
        />
      </Modal>
    </div>
  )
}

export default CampaignsPage
