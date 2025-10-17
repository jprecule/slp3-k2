import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Building2, 
  Target, 
  Users, 
  TrendingUp, 
  BarChart3, 
  Zap, 
  Clock, 
  Eye, 
  MousePointer,
  Plus,
  CheckCircle,
  Mail,
  UserPlus
} from 'lucide-react'

function DashboardPage() {
  const [user, setUser] = useState<any>(null)
  const [companies, setCompanies] = useState<any[]>([])
  const [campaigns, setCampaigns] = useState<any[]>([])
  const [leads, setLeads] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    const token = localStorage.getItem('auth_token')
    const userData = localStorage.getItem('user')
    
    if (!token || !userData) {
      navigate('/login')
      return
    }

    setUser(JSON.parse(userData))
    loadDashboardData()
  }, [navigate])

  const loadDashboardData = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      
      // Cargar datos en paralelo
      const [companiesRes, campaignsRes, leadsRes] = await Promise.all([
        fetch('http://localhost:8000/api/v1/companies/', {
          headers: { 'Authorization': `Bearer ${token}` }
        }),
        fetch('http://localhost:8000/api/v1/campaigns/', {
          headers: { 'Authorization': `Bearer ${token}` }
        }),
        fetch('http://localhost:8000/api/v1/leads/', {
          headers: { 'Authorization': `Bearer ${token}` }
        })
      ])

      if (companiesRes.ok) {
        const companiesData = await companiesRes.json()
        setCompanies(companiesData)
      }

      if (campaignsRes.ok) {
        const campaignsData = await campaignsRes.json()
        setCampaigns(campaignsData)
      }

      if (leadsRes.ok) {
        const leadsData = await leadsRes.json()
        setLeads(leadsData)
      }
    } catch (error) {
      console.error('Error cargando datos del dashboard:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando dashboard ejecutivo...</p>
        </div>
      </div>
    )
  }

  // Calcular métricas
  const totalCompanies = companies.length
  const activeCampaigns = campaigns.filter(c => c.is_active).length
  const totalLeads = leads.length
  const conversions = Math.floor(totalLeads * 0.6) // Simulación de conversiones

  // Actividad reciente simulada
  const recentActivity = [
    {
      id: 1,
      type: 'lead',
      icon: UserPlus,
      title: 'Nuevo lead registrado',
      description: 'marketing@empresa.com',
      time: 'Hace 5 minutos',
      status: 'Nuevo',
      color: 'blue'
    },
    {
      id: 2,
      type: 'campaign',
      icon: CheckCircle,
      title: 'Campaña publicada',
      description: 'Campaña Verano 2025',
      time: 'Hace 1 hora',
      status: 'Activa',
      color: 'green'
    },
    {
      id: 3,
      type: 'email',
      icon: Mail,
      title: 'Email automatizado',
      description: 'enviado',
      details: '125 destinatarios',
      time: 'Hace 2 horas',
      status: 'Enviado',
      color: 'purple'
    }
  ]

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header Ejecutivo */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-700 rounded-b-2xl shadow-lg mb-8">
        <div className="px-8 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center">
                <BarChart3 className="w-6 h-6 text-white" />
              </div>
              <div>
                <h1 className="text-3xl font-bold text-white">Dashboard Ejecutivo</h1>
                <p className="text-blue-100">Panel de control y métricas en tiempo real</p>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              <div className="flex items-center space-x-2 bg-white/20 rounded-lg px-4 py-2">
                <Zap className="w-4 h-4 text-white" />
                <span className="text-white font-medium">Sistema Activo</span>
              </div>
              <div className="flex items-center space-x-2 bg-white/20 rounded-lg px-4 py-2">
                <Clock className="w-4 h-4 text-white" />
                <span className="text-white font-medium">Actualizado ahora</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="px-8 pb-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          
          {/* Contenido Principal */}
          <div className="lg:col-span-2 space-y-8">
            
            {/* Métricas Principales */}
            <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">
              
              {/* Total Empresas */}
              <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                    <Building2 className="w-6 h-6 text-blue-600" />
                  </div>
                  <div className="flex items-center space-x-1 text-green-600">
                    <TrendingUp className="w-4 h-4" />
                    <span className="text-sm font-medium">+5.2%</span>
                  </div>
                </div>
                <div className="text-3xl font-bold text-gray-900 mb-1">{totalCompanies}</div>
                <div className="text-sm text-gray-600">Activas en la plataforma</div>
              </div>

              {/* Campañas Activas */}
              <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-orange-100 rounded-xl flex items-center justify-center">
                    <Target className="w-6 h-6 text-orange-600" />
                  </div>
                  <div className="flex items-center space-x-1 text-red-600">
                    <TrendingUp className="w-4 h-4 rotate-180" />
                    <span className="text-sm font-medium">-2.1%</span>
                  </div>
                </div>
                <div className="text-3xl font-bold text-gray-900 mb-1">{activeCampaigns}</div>
                <div className="text-sm text-gray-600">En ejecución actualmente</div>
              </div>

              {/* Leads Este Mes */}
              <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center">
                    <Users className="w-6 h-6 text-green-600" />
                  </div>
                  <div className="flex items-center space-x-1 text-green-600">
                    <TrendingUp className="w-4 h-4" />
                    <span className="text-sm font-medium">+12.5%</span>
                  </div>
                </div>
                <div className="text-3xl font-bold text-gray-900 mb-1">{totalLeads}</div>
                <div className="text-sm text-gray-600">Nuevos prospectos</div>
              </div>

              {/* Conversiones */}
              <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-purple-100 rounded-xl flex items-center justify-center">
                    <TrendingUp className="w-6 h-6 text-purple-600" />
                  </div>
                  <div className="flex items-center space-x-1 text-green-600">
                    <TrendingUp className="w-4 h-4" />
                    <span className="text-sm font-medium">+8.1%</span>
                  </div>
                </div>
                <div className="text-3xl font-bold text-gray-900 mb-1">{conversions}</div>
                <div className="text-sm text-gray-600">Objetivos alcanzados</div>
              </div>
            </div>

            {/* Análisis de Tráfico */}
            <div className="bg-white rounded-2xl shadow-lg border border-gray-100">
              <div className="p-6 border-b border-gray-100">
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    <div className="w-10 h-10 bg-blue-100 rounded-xl flex items-center justify-center">
                      <BarChart3 className="w-5 h-5 text-blue-600" />
                    </div>
                    <div>
                      <h3 className="text-lg font-semibold text-gray-900">Análisis de Tráfico</h3>
                      <p className="text-sm text-gray-600">Visitas y conversiones en tiempo real</p>
                    </div>
                  </div>
                  <div className="flex items-center space-x-2 bg-green-100 text-green-800 px-3 py-1 rounded-full text-sm font-medium">
                    <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                    <span>En vivo</span>
                  </div>
                </div>
              </div>
              <div className="p-8">
                <div className="text-center py-12">
                  <div className="w-16 h-16 bg-blue-100 rounded-2xl flex items-center justify-center mx-auto mb-4">
                    <BarChart3 className="w-8 h-8 text-blue-600" />
                  </div>
                  <h4 className="text-lg font-semibold text-gray-900 mb-2">Gráfico Interactivo</h4>
                  <p className="text-gray-600">Los datos se cargarán aquí</p>
                </div>
              </div>
            </div>

            {/* Métricas de Engagement */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              
              {/* Engagement Rate */}
              <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
                <div className="flex items-center space-x-3 mb-4">
                  <div className="w-10 h-10 bg-green-100 rounded-xl flex items-center justify-center">
                    <Eye className="w-5 h-5 text-green-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold text-gray-900">Engagement Rate</h4>
                  </div>
                </div>
                <div className="text-3xl font-bold text-gray-900 mb-2">73.2%</div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div className="bg-green-500 h-2 rounded-full" style={{ width: '73.2%' }}></div>
                </div>
              </div>

              {/* Click Through Rate */}
              <div className="bg-white rounded-2xl shadow-lg p-6 border border-gray-100">
                <div className="flex items-center space-x-3 mb-4">
                  <div className="w-10 h-10 bg-purple-100 rounded-xl flex items-center justify-center">
                    <MousePointer className="w-5 h-5 text-purple-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold text-gray-900">Click Through Rate</h4>
                  </div>
                </div>
                <div className="text-3xl font-bold text-gray-900 mb-2">28.7%</div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div className="bg-purple-500 h-2 rounded-full" style={{ width: '28.7%' }}></div>
                </div>
              </div>
            </div>
          </div>

          {/* Sidebar Derecho */}
          <div className="space-y-8">
            
            {/* Actividad Reciente */}
            <div className="bg-white rounded-2xl shadow-lg border border-gray-100">
              <div className="p-6 border-b border-gray-100">
                <div className="flex items-center space-x-3">
                  <div className="w-10 h-10 bg-orange-100 rounded-xl flex items-center justify-center">
                    <Zap className="w-5 h-5 text-orange-600" />
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-gray-900">Actividad Reciente</h3>
                    <p className="text-sm text-gray-600">Últimas acciones del sistema</p>
                  </div>
                </div>
              </div>
              <div className="p-6 space-y-4">
                {recentActivity.map((activity) => {
                  const IconComponent = activity.icon
                  return (
                    <div key={activity.id} className="flex items-start space-x-3">
                      <div className={`w-8 h-8 rounded-lg flex items-center justify-center ${
                        activity.color === 'blue' ? 'bg-blue-100' :
                        activity.color === 'green' ? 'bg-green-100' :
                        'bg-purple-100'
                      }`}>
                        <IconComponent className={`w-4 h-4 ${
                          activity.color === 'blue' ? 'text-blue-600' :
                          activity.color === 'green' ? 'text-green-600' :
                          'text-purple-600'
                        }`} />
                      </div>
                      <div className="flex-1 min-w-0">
                        <p className="text-sm font-medium text-gray-900">{activity.title}</p>
                        <p className="text-sm text-gray-600">{activity.description}</p>
                        {activity.details && (
                          <p className="text-xs text-gray-500">{activity.details}</p>
                        )}
                        <p className="text-xs text-gray-500 mt-1">{activity.time}</p>
                      </div>
                      <div className={`px-2 py-1 rounded-full text-xs font-medium ${
                        activity.color === 'blue' ? 'bg-blue-100 text-blue-800' :
                        activity.color === 'green' ? 'bg-green-100 text-green-800' :
                        'bg-purple-100 text-purple-800'
                      }`}>
                        {activity.status}
                      </div>
                    </div>
                  )
                })}
              </div>
            </div>

            {/* Acciones Rápidas */}
            <div className="bg-white rounded-2xl shadow-lg border border-gray-100">
              <div className="p-6 border-b border-gray-100">
                <div className="flex items-center space-x-3">
                  <div className="w-10 h-10 bg-blue-100 rounded-xl flex items-center justify-center">
                    <Zap className="w-5 h-5 text-blue-600" />
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-gray-900">Acciones Rápidas</h3>
                    <p className="text-sm text-gray-600">Gestión rápida del sistema</p>
                  </div>
                </div>
              </div>
              <div className="p-6 space-y-4">
                <button 
                  onClick={() => navigate('/campaigns')}
                  className="w-full bg-green-600 hover:bg-green-700 text-white rounded-xl p-4 flex items-center justify-center space-x-3 transition-colors"
                >
                  <Plus className="w-5 h-5" />
                  <span className="font-medium">Crear Nueva Campaña</span>
                </button>
                
                <button 
                  onClick={() => navigate('/companies')}
                  className="w-full bg-white hover:bg-gray-50 text-gray-700 border border-gray-200 rounded-xl p-4 flex items-center justify-center space-x-3 transition-colors"
                >
                  <Building2 className="w-5 h-5" />
                  <span className="font-medium">Gestionar Empresas</span>
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default DashboardPage