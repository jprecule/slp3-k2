import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Users, 
  UserPlus, 
  CheckCircle, 
  Truck, 
  XCircle, 
  Plus, 
  Download,
  Search,
  Filter,
  ChevronDown,
  Calendar,
  Building2,
  Target,
  Globe,
  Eye,
  Edit,
  Trash2,
  MoreVertical
} from 'lucide-react'

function LeadsPage() {
  const [leads, setLeads] = useState<any[]>([])
  const [companies, setCompanies] = useState<any[]>([])
  const [campaigns, setCampaigns] = useState<any[]>([])
  const [landings, setLandings] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('all')
  const [companyFilter, setCompanyFilter] = useState('all')
  const [campaignFilter, setCampaignFilter] = useState('all')
  const [landingFilter, setLandingFilter] = useState('all')
  const [dateRange, setDateRange] = useState({ start: '', end: '' })
  const [showAdvancedFilters, setShowAdvancedFilters] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      
      // Cargar datos en paralelo
      const [leadsRes, companiesRes, campaignsRes, landingsRes] = await Promise.all([
        fetch('http://localhost:8000/api/v1/leads/', {
          headers: { 'Authorization': `Bearer ${token}` }
        }),
        fetch('http://localhost:8000/api/v1/companies/', {
          headers: { 'Authorization': `Bearer ${token}` }
        }),
        fetch('http://localhost:8000/api/v1/campaigns/', {
          headers: { 'Authorization': `Bearer ${token}` }
        }),
        fetch('http://localhost:8000/api/v1/landings/', {
          headers: { 'Authorization': `Bearer ${token}` }
        })
      ])

      if (leadsRes.ok) {
        const leadsData = await leadsRes.json()
        setLeads(leadsData)
      }

      if (companiesRes.ok) {
        const companiesData = await companiesRes.json()
        setCompanies(companiesData)
      }

      if (campaignsRes.ok) {
        const campaignsData = await campaignsRes.json()
        setCampaigns(campaignsData)
      }

      if (landingsRes.ok) {
        const landingsData = await landingsRes.json()
        setLandings(landingsData)
      }
    } catch (error) {
      console.error('Error cargando datos:', error)
    } finally {
      setLoading(false)
    }
  }

  // Calcular métricas específicas
  const totalLeads = leads.length
  const newLeads = leads.filter(l => l.status === 'new').length
  const contactedLeads = leads.filter(l => l.status === 'contacted').length
  const deliveredLeads = leads.filter(l => l.status === 'delivered').length
  const bouncedLeads = leads.filter(l => l.status === 'bounced').length

  // Filtrar leads
  const filteredLeads = leads.filter(lead => {
    const matchesSearch = lead.email?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         lead.first_name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         lead.last_name?.toLowerCase().includes(searchTerm.toLowerCase())
    
    const matchesStatus = statusFilter === 'all' || lead.status === statusFilter
    const matchesCompany = companyFilter === 'all' || lead.company_id === companyFilter
    const matchesCampaign = campaignFilter === 'all' || lead.campaign_id === campaignFilter
    const matchesLanding = landingFilter === 'all' || lead.landing_id === landingFilter
    
    const matchesDateRange = (!dateRange.start || new Date(lead.created_at) >= new Date(dateRange.start)) &&
                           (!dateRange.end || new Date(lead.created_at) <= new Date(dateRange.end))
    
    return matchesSearch && matchesStatus && matchesCompany && matchesCampaign && matchesLanding && matchesDateRange
  })

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  const formatDateTime = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'new': return 'text-blue-600 bg-blue-100'
      case 'contacted': return 'text-green-600 bg-green-100'
      case 'delivered': return 'text-green-600 bg-green-100'
      case 'bounced': return 'text-red-600 bg-red-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const getStatusLabel = (status: string) => {
    switch (status) {
      case 'new': return 'Nuevo'
      case 'contacted': return 'Contactado'
      case 'delivered': return 'Entregado'
      case 'bounced': return 'Rebotado'
      default: return 'Desconocido'
    }
  }

  const getCompanyName = (companyId: string) => {
    const company = companies.find(c => c.id === companyId)
    return company?.name || 'Sin empresa'
  }

  const getCampaignName = (campaignId: string) => {
    const campaign = campaigns.find(c => c.id === campaignId)
    return campaign?.name || 'Sin campaña'
  }

  const getLandingName = (landingId: string) => {
    const landing = landings.find(l => l.id === landingId)
    return landing?.name || 'Sin landing'
  }

  const handleDeleteLead = async (leadId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este lead?')) {
      try {
        const token = localStorage.getItem('auth_token')
        const response = await fetch(`http://localhost:8000/api/v1/leads/${leadId}`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${token}`,
          },
        })

        if (response.ok) {
          await loadData() // Recargar datos
        }
      } catch (error) {
        console.error('Error eliminando lead:', error)
      }
    }
  }

  const handleExportCSV = () => {
    const csvContent = generateCSV(filteredLeads)
    downloadCSV(csvContent, 'leads.csv')
  }

  const generateCSV = (data: any[]): string => {
    if (data.length === 0) return ''
    
    const headers = ['Email', 'Nombre', 'Apellido', 'Empresa', 'Campaña', 'Landing', 'Estado', 'Fecha Creación']
    const rows = data.map(lead => [
      lead.email || '',
      lead.first_name || '',
      lead.last_name || '',
      getCompanyName(lead.company_id),
      getCampaignName(lead.campaign_id),
      getLandingName(lead.landing_id),
      getStatusLabel(lead.status),
      formatDateTime(lead.created_at)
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
          <p className="mt-4 text-gray-600">Cargando leads...</p>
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
              <h1 className="text-3xl font-bold text-gray-900 mb-2">Leads</h1>
              <p className="text-gray-600">Gestiona los leads</p>
            </div>
            <div className="flex items-center space-x-3">
              <button 
                onClick={handleExportCSV}
                className="bg-gray-200 hover:bg-gray-300 text-gray-700 px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
              >
                <Download className="w-5 h-5" />
                <span className="font-medium">Exportar CSV</span>
              </button>
              <button 
                onClick={() => navigate('/leads/new')}
                className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
              >
                <Plus className="w-5 h-5" />
                <span className="font-medium">+ Nuevo Lead</span>
              </button>
            </div>
          </div>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-5 gap-6 mb-8">
          
          {/* Total */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-gray-900 mb-1">{totalLeads}</div>
              <div className="text-sm text-gray-600">Total</div>
            </div>
          </div>

          {/* Nuevos */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-blue-600 mb-1">{newLeads}</div>
              <div className="text-sm text-blue-600">Nuevos</div>
            </div>
          </div>

          {/* Contactados */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-1">{contactedLeads}</div>
              <div className="text-sm text-green-600">Contactados</div>
            </div>
          </div>

          {/* Entregados */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-1">{deliveredLeads}</div>
              <div className="text-sm text-green-600">Entregados</div>
            </div>
          </div>

          {/* Rebotados */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-red-600 mb-1">{bouncedLeads}</div>
              <div className="text-sm text-red-600">Rebotados</div>
            </div>
          </div>
        </div>

        {/* Búsqueda y Filtros */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
          <div className="space-y-4">
            {/* Fila principal de filtros */}
            <div className="flex items-center space-x-4">
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
                <input
                  type="text"
                  placeholder="Buscar por email..."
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
                  <option value="new">Nuevos</option>
                  <option value="contacted">Contactados</option>
                  <option value="delivered">Entregados</option>
                  <option value="bounced">Rebotados</option>
                </select>
                <ChevronDown className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5 pointer-events-none" />
              </div>
              
              <button 
                onClick={() => setShowAdvancedFilters(!showAdvancedFilters)}
                className="flex items-center space-x-2 px-4 py-3 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors"
              >
                <Filter className="w-5 h-5 text-gray-600" />
                <span className="text-gray-700 font-medium">Filtros Avanzados</span>
              </button>
            </div>

            {/* Filtros avanzados */}
            {showAdvancedFilters && (
              <div className="border-t border-gray-200 pt-4">
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                  
                  {/* Filtro por Empresa */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Empresa</label>
                    <div className="relative">
                      <select
                        value={companyFilter}
                        onChange={(e) => setCompanyFilter(e.target.value)}
                        className="w-full appearance-none bg-white border border-gray-200 rounded-xl px-4 py-3 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                      >
                        <option value="all">Todas las empresas</option>
                        {companies.map(company => (
                          <option key={company.id} value={company.id}>{company.name}</option>
                        ))}
                      </select>
                      <Building2 className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5 pointer-events-none" />
                    </div>
                  </div>

                  {/* Filtro por Campaña */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Campaña</label>
                    <div className="relative">
                      <select
                        value={campaignFilter}
                        onChange={(e) => setCampaignFilter(e.target.value)}
                        className="w-full appearance-none bg-white border border-gray-200 rounded-xl px-4 py-3 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                      >
                        <option value="all">Todas las campañas</option>
                        {campaigns.map(campaign => (
                          <option key={campaign.id} value={campaign.id}>{campaign.name}</option>
                        ))}
                      </select>
                      <Target className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5 pointer-events-none" />
                    </div>
                  </div>

                  {/* Filtro por Landing Page */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Landing Page</label>
                    <div className="relative">
                      <select
                        value={landingFilter}
                        onChange={(e) => setLandingFilter(e.target.value)}
                        className="w-full appearance-none bg-white border border-gray-200 rounded-xl px-4 py-3 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                      >
                        <option value="all">Todas las landing pages</option>
                        {landings.map(landing => (
                          <option key={landing.id} value={landing.id}>{landing.name}</option>
                        ))}
                      </select>
                      <Globe className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5 pointer-events-none" />
                    </div>
                  </div>

                  {/* Filtro por Rango de Fechas */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">Rango de Fechas</label>
                    <div className="space-y-2">
                      <input
                        type="date"
                        value={dateRange.start}
                        onChange={(e) => setDateRange(prev => ({ ...prev, start: e.target.value }))}
                        className="w-full border border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                        placeholder="Fecha inicio"
                      />
                      <input
                        type="date"
                        value={dateRange.end}
                        onChange={(e) => setDateRange(prev => ({ ...prev, end: e.target.value }))}
                        className="w-full border border-gray-200 rounded-xl px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                        placeholder="Fecha fin"
                      />
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Lista de Leads */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-semibold text-gray-900">
              Lista de Leads ({filteredLeads.length})
            </h3>
          </div>
          
          {filteredLeads.length === 0 ? (
            <div className="text-center py-16">
              <Users className="w-16 h-16 text-gray-400 mx-auto mb-6" />
              <h3 className="text-xl font-semibold text-gray-900 mb-2">No hay leads registrados</h3>
              <p className="text-gray-500 mb-8">
                {searchTerm || statusFilter !== 'all' || companyFilter !== 'all' || campaignFilter !== 'all' || landingFilter !== 'all' || dateRange.start || dateRange.end
                  ? 'No se encontraron leads con los filtros aplicados' 
                  : 'Comienza capturando tu primer lead'
                }
              </p>
              {!searchTerm && statusFilter === 'all' && companyFilter === 'all' && campaignFilter === 'all' && landingFilter === 'all' && !dateRange.start && !dateRange.end && (
                <button 
                  onClick={() => navigate('/leads/new')}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl flex items-center space-x-3 mx-auto transition-colors shadow-lg hover:shadow-xl"
                >
                  <Plus className="w-5 h-5" />
                  <span className="font-medium">Crear Primer Lead</span>
                </button>
              )}
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">LEAD</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">EMPRESA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">CAMPAÑA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">LANDING</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ESTADO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {filteredLeads.map((lead) => (
                    <tr key={lead.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
                            <span className="text-sm font-semibold text-blue-600">
                              {lead.first_name?.charAt(0) || lead.email?.charAt(0) || 'L'}
                            </span>
                          </div>
                          <div>
                            <div className="text-sm font-medium text-gray-900">{lead.email}</div>
                            <div className="text-sm text-gray-500">
                              {lead.first_name} {lead.last_name}
                            </div>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {getCompanyName(lead.company_id)}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {getCampaignName(lead.campaign_id)}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {getLandingName(lead.landing_id)}
                      </td>
                      <td className="px-6 py-4">
                        <span className={`inline-flex px-3 py-1 text-xs font-semibold rounded-full ${getStatusColor(lead.status)}`}>
                          {getStatusLabel(lead.status)}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {formatDateTime(lead.created_at)}
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <button 
                            onClick={() => navigate(`/leads/${lead.id}`)}
                            className="text-blue-600 hover:text-blue-800 text-sm font-medium"
                          >
                            Ver
                          </button>
                          <button 
                            onClick={() => navigate(`/leads/${lead.id}/edit`)}
                            className="text-gray-600 hover:text-gray-800 text-sm font-medium"
                          >
                            Editar
                          </button>
                          <button 
                            onClick={() => handleDeleteLead(lead.id)}
                            className="text-red-600 hover:text-red-800 text-sm font-medium"
                          >
                            Eliminar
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
    </div>
  )
}

export default LeadsPage