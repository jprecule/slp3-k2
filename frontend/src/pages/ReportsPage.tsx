import React, { useState, useEffect } from 'react'
import { 
  Download, 
  Calendar, 
  RefreshCw, 
  Users, 
  BarChart3, 
  Eye, 
  TrendingUp,
  ChevronDown,
  BarChart,
  LineChart,
  PieChart,
  FileText,
  Brain,
  Monitor
} from 'lucide-react'

function ReportsPage() {
  const [loading, setLoading] = useState(true)
  const [dateRange, setDateRange] = useState({
    start: '2025-09-15',
    end: '2025-10-15'
  })
  const [selectedMetric, setSelectedMetric] = useState('all')
  const [metrics, setMetrics] = useState({
    totalCompanies: 0,
    activeCampaigns: 0,
    totalLeads: 0,
    conversionRate: 0
  })

  useEffect(() => {
    loadAnalyticsData()
  }, [dateRange, selectedMetric])

  const loadAnalyticsData = async () => {
    try {
      setLoading(true)
      const token = localStorage.getItem('auth_token')
      
      // Simular carga de datos de analytics
      // En un sistema real, harías llamadas a la API
      await new Promise(resolve => setTimeout(resolve, 1000))
      
      setMetrics({
        totalCompanies: 0, // Datos de ejemplo como en la imagen
        activeCampaigns: 0,
        totalLeads: 0,
        conversionRate: 0
      })
    } catch (error) {
      console.error('Error cargando datos de analytics:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleExportCSV = () => {
    // Implementar exportación CSV
    console.log('Exportando CSV...')
  }

  const handleExportPDF = () => {
    // Implementar exportación PDF
    console.log('Exportando PDF...')
  }

  const handleRefresh = () => {
    loadAnalyticsData()
  }

  // Datos de ejemplo para gráficos
  const performanceData = [
    { month: 'Ene', campaigns: 0, leads: 100 },
    { month: 'Feb', campaigns: 0, leads: 200 },
    { month: 'Mar', campaigns: 0, leads: 280 },
    { month: 'Abr', campaigns: 0, leads: 450 },
    { month: 'May', campaigns: 0, leads: 380 },
    { month: 'Jun', campaigns: 0, leads: 520 }
  ]

  const conversionData = [
    { week: 'Sem 1', rate: 12.5 },
    { week: 'Sem 2', rate: 15.5 },
    { week: 'Sem 3', rate: 19.0 },
    { week: 'Sem 4', rate: 22.0 }
  ]

  const trafficSources = [
    { source: 'Orgánico', percentage: 35, color: 'bg-blue-600' },
    { source: 'Redes Sociales', percentage: 25, color: 'bg-blue-500' },
    { source: 'Email', percentage: 20, color: 'bg-blue-400' },
    { source: 'Directo', percentage: 15, color: 'bg-blue-300' },
    { source: 'Referidos', percentage: 5, color: 'bg-blue-200' }
  ]

  const maxLeads = Math.max(...performanceData.map(d => d.leads))
  const maxConversion = Math.max(...conversionData.map(d => d.rate))

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando analytics...</p>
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
              <h1 className="text-3xl font-bold text-gray-900 mb-2">Analytics</h1>
              <p className="text-gray-600">Análisis completo del rendimiento del sistema</p>
            </div>
            <div className="flex items-center space-x-4">
              <button 
                onClick={handleExportCSV}
                className="flex items-center space-x-2 px-4 py-2 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors"
              >
                <Download className="w-4 h-4 text-gray-600" />
                <span className="text-gray-700 font-medium">Exportar CSV</span>
              </button>
              <button 
                onClick={handleExportPDF}
                className="flex items-center space-x-2 px-4 py-2 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors"
              >
                <Download className="w-4 h-4 text-gray-600" />
                <span className="text-gray-700 font-medium">Exportar PDF</span>
              </button>
            </div>
          </div>
        </div>

        {/* Filtros */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-8">
          <div className="flex items-center space-x-6">
            <div className="flex items-center space-x-3">
              <span className="text-sm font-medium text-gray-700">Período:</span>
              <div className="flex items-center space-x-2">
                <div className="relative">
                  <input
                    type="date"
                    value={dateRange.start}
                    onChange={(e) => setDateRange({...dateRange, start: e.target.value})}
                    className="pl-10 pr-4 py-2 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  />
                  <Calendar className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4" />
                </div>
                <span className="text-gray-500">a</span>
                <div className="relative">
                  <input
                    type="date"
                    value={dateRange.end}
                    onChange={(e) => setDateRange({...dateRange, end: e.target.value})}
                    className="pl-10 pr-4 py-2 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  />
                  <Calendar className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4" />
                </div>
              </div>
            </div>
            
            <div className="flex items-center space-x-3">
              <span className="text-sm font-medium text-gray-700">Métrica:</span>
              <div className="relative">
                <select
                  value={selectedMetric}
                  onChange={(e) => setSelectedMetric(e.target.value)}
                  className="appearance-none bg-white border border-gray-200 rounded-xl px-4 py-2 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="all">Todas las métricas</option>
                  <option value="companies">Empresas</option>
                  <option value="campaigns">Campañas</option>
                  <option value="leads">Leads</option>
                  <option value="conversion">Conversión</option>
                </select>
                <ChevronDown className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4 pointer-events-none" />
              </div>
            </div>
            
            <button 
              onClick={handleRefresh}
              className="flex items-center space-x-2 px-4 py-2 bg-blue-600 text-white rounded-xl hover:bg-blue-700 transition-colors"
            >
              <RefreshCw className="w-4 h-4" />
              <span className="font-medium">Refrescar</span>
            </button>
          </div>
        </div>

        {/* Métricas Clave */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-8">
          
          {/* Total Empresas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Total Empresas</p>
                <p className="text-3xl font-bold text-gray-900">{metrics.totalCompanies}</p>
                <div className="flex items-center mt-2">
                  <TrendingUp className="w-4 h-4 text-green-500 mr-1" />
                  <span className="text-sm text-green-600 font-medium">+12%</span>
                </div>
              </div>
              <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                <Users className="w-6 h-6 text-blue-600" />
              </div>
            </div>
          </div>

          {/* Campañas Activas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Campañas Activas</p>
                <p className="text-3xl font-bold text-gray-900">{metrics.activeCampaigns}</p>
                <div className="flex items-center mt-2">
                  <TrendingUp className="w-4 h-4 text-green-500 mr-1" />
                  <span className="text-sm text-green-600 font-medium">+8%</span>
                </div>
              </div>
              <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center">
                <BarChart3 className="w-6 h-6 text-green-600" />
              </div>
            </div>
          </div>

          {/* Total Leads */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Total Leads</p>
                <p className="text-3xl font-bold text-gray-900">{metrics.totalLeads}</p>
                <div className="flex items-center mt-2">
                  <TrendingUp className="w-4 h-4 text-green-500 mr-1" />
                  <span className="text-sm text-green-600 font-medium">+15%</span>
                </div>
              </div>
              <div className="w-12 h-12 bg-purple-100 rounded-xl flex items-center justify-center">
                <Eye className="w-6 h-6 text-purple-600" />
              </div>
            </div>
          </div>

          {/* Tasa de Conversión */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Tasa de Conversión</p>
                <p className="text-3xl font-bold text-gray-900">{metrics.conversionRate}%</p>
                <div className="flex items-center mt-2">
                  <TrendingUp className="w-4 h-4 text-green-500 mr-1" />
                  <span className="text-sm text-green-600 font-medium">+2.1%</span>
                </div>
              </div>
              <div className="w-12 h-12 bg-orange-100 rounded-xl flex items-center justify-center">
                <TrendingUp className="w-6 h-6 text-orange-600" />
              </div>
            </div>
          </div>
        </div>

        {/* Gráficos */}
        <div className="grid grid-cols-1 xl:grid-cols-2 gap-8 mb-8">
          
          {/* Tendencias de Rendimiento */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-lg font-semibold text-gray-900">Tendencias de Rendimiento</h3>
              <div className="flex items-center space-x-4">
                <div className="flex items-center space-x-2">
                  <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
                  <span className="text-sm text-gray-600">Campañas</span>
                </div>
                <div className="flex items-center space-x-2">
                  <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                  <span className="text-sm text-gray-600">Leads</span>
                </div>
              </div>
            </div>
            
            <div className="h-64 relative">
              {/* Eje Y */}
              <div className="absolute left-0 top-0 bottom-8 w-8 flex flex-col justify-between text-xs text-gray-500">
                {[600, 500, 400, 300, 200, 100, 0].map(value => (
                  <span key={value}>{value}</span>
                ))}
              </div>
              
              {/* Gráfico de barras */}
              <div className="ml-8 h-full flex items-end space-x-2">
                {performanceData.map((data, index) => (
                  <div key={index} className="flex-1 flex flex-col items-center space-y-1">
                    <div className="w-full flex flex-col space-y-1">
                      {/* Barra de Campañas */}
                      <div 
                        className="w-full bg-blue-500 rounded-t"
                        style={{ height: `${(data.campaigns / 50) * 20}px` }}
                      ></div>
                      {/* Barra de Leads */}
                      <div 
                        className="w-full bg-green-500 rounded-b"
                        style={{ height: `${(data.leads / maxLeads) * 200}px` }}
                      ></div>
                    </div>
                    <span className="text-xs text-gray-600 mt-2">{data.month}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Evolución de Conversión */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-lg font-semibold text-gray-900">Evolución de Conversión</h3>
              <div className="flex items-center space-x-2">
                <div className="w-3 h-3 bg-orange-500 rounded-full"></div>
                <span className="text-sm text-gray-600">Tasa de Conversión (%)</span>
                <span className="text-xs text-gray-500">Últimas 4 semanas</span>
              </div>
            </div>
            
            <div className="h-64 relative">
              {/* Eje Y */}
              <div className="absolute left-0 top-0 bottom-8 w-8 flex flex-col justify-between text-xs text-gray-500">
                {[24, 22, 20, 18, 16, 14, 12].map(value => (
                  <span key={value}>{value}</span>
                ))}
              </div>
              
              {/* Gráfico de líneas */}
              <div className="ml-8 h-full relative">
                <svg className="w-full h-full" viewBox="0 0 200 200">
                  <polyline
                    fill="none"
                    stroke="#f97316"
                    strokeWidth="3"
                    points={conversionData.map((data, index) => 
                      `${(index * 50) + 25},${200 - ((data.rate - 12) / 12) * 200}`
                    ).join(' ')}
                  />
                  {conversionData.map((data, index) => (
                    <circle
                      key={index}
                      cx={(index * 50) + 25}
                      cy={200 - ((data.rate - 12) / 12) * 200}
                      r="4"
                      fill="#f97316"
                    />
                  ))}
                </svg>
                
                {/* Etiquetas de semanas */}
                <div className="absolute bottom-0 left-8 right-0 flex justify-between text-xs text-gray-600">
                  {conversionData.map((data, index) => (
                    <span key={index}>{data.week}</span>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Análisis de Fuentes de Tráfico */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-8">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-lg font-semibold text-gray-900">Análisis de Fuentes de Tráfico</h3>
            <button className="text-blue-600 hover:text-blue-800 text-sm font-medium">
              Ver Detalle
            </button>
          </div>
          
          <div className="flex items-center space-x-8">
            {/* Gráfico de dona */}
            <div className="w-48 h-48 relative">
              <svg className="w-full h-full" viewBox="0 0 100 100">
                <circle
                  cx="50"
                  cy="50"
                  r="40"
                  fill="none"
                  stroke="#e5e7eb"
                  strokeWidth="8"
                />
                {trafficSources.map((source, index) => {
                  const percentage = source.percentage
                  const circumference = 2 * Math.PI * 40
                  const strokeDasharray = `${(percentage / 100) * circumference} ${circumference}`
                  const strokeDashoffset = -((index * percentage) / 100) * circumference
                  
                  return (
                    <circle
                      key={index}
                      cx="50"
                      cy="50"
                      r="40"
                      fill="none"
                      stroke={source.color.replace('bg-', '#')}
                      strokeWidth="8"
                      strokeDasharray={strokeDasharray}
                      strokeDashoffset={strokeDashoffset}
                      transform="rotate(-90 50 50)"
                    />
                  )
                })}
              </svg>
            </div>
            
            {/* Lista de fuentes */}
            <div className="flex-1">
              <h4 className="text-sm font-medium text-gray-700 mb-4">Distribución por Fuente</h4>
              <div className="space-y-3">
                {trafficSources.map((source, index) => (
                  <div key={index} className="flex items-center justify-between">
                    <div className="flex items-center space-x-3">
                      <div className={`w-3 h-3 rounded-full ${source.color}`}></div>
                      <span className="text-sm text-gray-700">{source.source}</span>
                    </div>
                    <span className="text-sm font-medium text-gray-900">{source.percentage}%</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Herramientas Avanzadas */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-6">Herramientas Avanzadas</h3>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            
            {/* Reportes Personalizados */}
            <div className="text-center p-6 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors cursor-pointer">
              <div className="w-16 h-16 bg-blue-100 rounded-xl flex items-center justify-center mx-auto mb-4">
                <FileText className="w-8 h-8 text-blue-600" />
              </div>
              <h4 className="text-sm font-medium text-gray-900">Reportes Personalizados</h4>
            </div>
            
            {/* Predicciones */}
            <div className="text-center p-6 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors cursor-pointer">
              <div className="w-16 h-16 bg-green-100 rounded-xl flex items-center justify-center mx-auto mb-4">
                <Brain className="w-8 h-8 text-green-600" />
              </div>
              <h4 className="text-sm font-medium text-gray-900">Predicciones</h4>
            </div>
            
            {/* Monitoreo en Tiempo Real */}
            <div className="text-center p-6 border border-gray-200 rounded-xl hover:bg-gray-50 transition-colors cursor-pointer">
              <div className="w-16 h-16 bg-purple-100 rounded-xl flex items-center justify-center mx-auto mb-4">
                <Monitor className="w-8 h-8 text-purple-600" />
              </div>
              <h4 className="text-sm font-medium text-gray-900">Monitoreo en Tiempo Real</h4>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default ReportsPage
