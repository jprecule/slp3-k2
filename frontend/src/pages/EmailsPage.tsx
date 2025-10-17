import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Mail, 
  Send, 
  Clock, 
  FileText, 
  TrendingUp, 
  Plus, 
  Search,
  Filter,
  ChevronDown,
  Eye,
  Edit,
  Trash2,
  MoreVertical
} from 'lucide-react'

function EmailsPage() {
  const [emails, setEmails] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('all')
  const [showAdvancedFilters, setShowAdvancedFilters] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    loadEmails()
  }, [])

  const loadEmails = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch('http://localhost:8000/api/v1/emailtemplates/', {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      })

      if (response.ok) {
        const data = await response.json()
        setEmails(data)
      } else {
        // Si no existe el endpoint, crear datos de ejemplo
        setEmails([
          {
            id: '1',
            title: 'Bienvenida a la plataforma',
            template: 'welcome',
            status: 'sent',
            recipients: 245,
            open_rate: 68.5,
            created_at: '2025-09-10T10:00:00Z'
          },
          {
            id: '2',
            title: 'Recordatorio de campaña',
            template: 'reminder',
            status: 'scheduled',
            recipients: 150,
            open_rate: null,
            created_at: '2025-09-11T14:30:00Z'
          },
          {
            id: '3',
            title: 'Newsletter semanal',
            template: 'newsletter',
            status: 'draft',
            recipients: 0,
            open_rate: null,
            created_at: '2025-09-12T09:15:00Z'
          }
        ])
      }
    } catch (error) {
      console.error('Error cargando emails:', error)
      // Datos de ejemplo en caso de error
      setEmails([
        {
          id: '1',
          title: 'Bienvenida a la plataforma',
          template: 'welcome',
          status: 'sent',
          recipients: 245,
          open_rate: 68.5,
          created_at: '2025-09-10T10:00:00Z'
        },
        {
          id: '2',
          title: 'Recordatorio de campaña',
          template: 'reminder',
          status: 'scheduled',
          recipients: 150,
          open_rate: null,
          created_at: '2025-09-11T14:30:00Z'
        },
        {
          id: '3',
          title: 'Newsletter semanal',
          template: 'newsletter',
          status: 'draft',
          recipients: 0,
          open_rate: null,
          created_at: '2025-09-12T09:15:00Z'
        }
      ])
    } finally {
      setLoading(false)
    }
  }

  // Calcular métricas específicas
  const totalEmails = emails.length
  const sentEmails = emails.filter(e => e.status === 'sent').length
  const scheduledEmails = emails.filter(e => e.status === 'scheduled').length
  const draftEmails = emails.filter(e => e.status === 'draft').length
  
  // Calcular tasa de apertura promedio
  const sentEmailsWithOpenRate = emails.filter(e => e.status === 'sent' && e.open_rate !== null)
  const averageOpenRate = sentEmailsWithOpenRate.length > 0 
    ? sentEmailsWithOpenRate.reduce((sum, e) => sum + e.open_rate, 0) / sentEmailsWithOpenRate.length
    : 0

  // Filtrar emails
  const filteredEmails = emails.filter(email => {
    const matchesSearch = email.title?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         email.template?.toLowerCase().includes(searchTerm.toLowerCase())
    
    const matchesStatus = statusFilter === 'all' || email.status === statusFilter
    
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
      case 'sent': return 'text-green-600 bg-green-100'
      case 'scheduled': return 'text-orange-600 bg-orange-100'
      case 'draft': return 'text-gray-600 bg-gray-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const getStatusLabel = (status: string) => {
    switch (status) {
      case 'sent': return 'Enviado'
      case 'scheduled': return 'Programado'
      case 'draft': return 'Borrador'
      default: return 'Desconocido'
    }
  }

  const handleDeleteEmail = async (emailId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este email?')) {
      try {
        const token = localStorage.getItem('auth_token')
        const response = await fetch(`http://localhost:8000/api/v1/emailtemplates/${emailId}`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${token}`,
          },
        })

        if (response.ok) {
          await loadEmails() // Recargar datos
        }
      } catch (error) {
        console.error('Error eliminando email:', error)
      }
    }
  }

  const handleSendEmail = async (emailId: string) => {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch(`http://localhost:8000/api/v1/emailtemplates/${emailId}/send`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      })

      if (response.ok) {
        await loadEmails() // Recargar datos
      }
    } catch (error) {
      console.error('Error enviando email:', error)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando emails...</p>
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
              <h1 className="text-3xl font-bold text-gray-900 mb-2">Emails</h1>
              <p className="text-gray-600">Gestiona templates y campañas de email marketing</p>
            </div>
            <button 
              onClick={() => navigate('/emails/new')}
              className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
            >
              <Plus className="w-5 h-5" />
              <span className="font-medium">+ Nuevo Email</span>
            </button>
          </div>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-5 gap-6 mb-8">
          
          {/* Total Emails */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-gray-900 mb-1">{totalEmails}</div>
              <div className="text-sm text-gray-600">Total Emails</div>
            </div>
          </div>

          {/* Enviados */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600 mb-1">{sentEmails}</div>
              <div className="text-sm text-green-600">Enviados</div>
            </div>
          </div>

          {/* Programados */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-orange-600 mb-1">{scheduledEmails}</div>
              <div className="text-sm text-orange-600">Programados</div>
            </div>
          </div>

          {/* Borradores */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-gray-600 mb-1">{draftEmails}</div>
              <div className="text-sm text-gray-600">Borradores</div>
            </div>
          </div>

          {/* Tasa Apertura */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="text-center">
              <div className="text-3xl font-bold text-blue-600 mb-1">{averageOpenRate.toFixed(1)}%</div>
              <div className="text-sm text-blue-600">Tasa Apertura</div>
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
                placeholder="Buscar emails..."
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
                <option value="sent">Enviados</option>
                <option value="scheduled">Programados</option>
                <option value="draft">Borradores</option>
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
        </div>

        {/* Lista de Emails */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h3 className="text-lg font-semibold text-gray-900">
              Lista de Emails ({filteredEmails.length})
            </h3>
          </div>
          
          {filteredEmails.length === 0 ? (
            <div className="text-center py-16">
              <Mail className="w-16 h-16 text-gray-400 mx-auto mb-6" />
              <h3 className="text-xl font-semibold text-gray-900 mb-2">No hay emails registrados</h3>
              <p className="text-gray-500 mb-8">
                {searchTerm || statusFilter !== 'all'
                  ? 'No se encontraron emails con los filtros aplicados' 
                  : 'Comienza creando tu primer email'
                }
              </p>
              {!searchTerm && statusFilter === 'all' && (
                <button 
                  onClick={() => navigate('/emails/new')}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl flex items-center space-x-3 mx-auto transition-colors shadow-lg hover:shadow-xl"
                >
                  <Plus className="w-5 h-5" />
                  <span className="font-medium">Crear Primer Email</span>
                </button>
              )}
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">EMAIL</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ESTADO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">DESTINATARIOS</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TASA DE APERTURA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">CREADO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {filteredEmails.map((email) => (
                    <tr key={email.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <div className="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center">
                            <Mail className="w-4 h-4 text-blue-600" />
                          </div>
                          <div>
                            <div className="text-sm font-medium text-gray-900">{email.title}</div>
                            <div className="text-sm text-gray-500">Template: {email.template}</div>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-4">
                        <span className={`inline-flex px-3 py-1 text-xs font-semibold rounded-full ${getStatusColor(email.status)}`}>
                          {getStatusLabel(email.status)}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {email.recipients}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {email.open_rate !== null ? `${email.open_rate}%` : '-'}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {formatDate(email.created_at)}
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <button 
                            onClick={() => navigate(`/emails/${email.id}`)}
                            className="text-blue-600 hover:text-blue-800 text-sm font-medium"
                          >
                            Ver detalles
                          </button>
                          <button 
                            onClick={() => navigate(`/emails/${email.id}/edit`)}
                            className="text-gray-600 hover:text-gray-800 text-sm font-medium"
                          >
                            Editar
                          </button>
                          {email.status === 'draft' && (
                            <button 
                              onClick={() => handleSendEmail(email.id)}
                              className="text-green-600 hover:text-green-800 text-sm font-medium"
                            >
                              Enviar
                            </button>
                          )}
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

export default EmailsPage
