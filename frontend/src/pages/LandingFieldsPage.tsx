import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  FormInput, 
  FileText,
  Plus, 
  Search,
  Filter,
  ChevronDown,
  Calendar,
  Eye,
  Edit,
  Trash2,
  MoreVertical
} from 'lucide-react'
import { Modal } from '../components/ui/Modal'
import { LandingFieldService } from '../services/landingfieldService'
import { LandingService } from '../services/landingService'

function LandingFieldsPage() {
  const [landingFields, setLandingFields] = useState<any[]>([])
  const [landings, setLandings] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [landingFilter, setLandingFilter] = useState('all')
  const [typeFilter, setTypeFilter] = useState('all')
  const [showMoreFilters, setShowMoreFilters] = useState(false)
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [editingLandingField, setEditingLandingField] = useState<any>(null)
  const navigate = useNavigate()

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      setLoading(true)
      
      // Cargar datos usando servicios correctos
      const [landingFieldsData, landingsData] = await Promise.all([
        LandingFieldService.getAll(),
        LandingService.getAll()
      ])
      
      setLandingFields(landingFieldsData)
      setLandings(landingsData)
    } catch (error) {
      console.error('Error cargando datos:', error)
      // Datos de ejemplo si hay error
      setLandingFields([
        {
          id: '1',
          landing_id: '1',
          landing_name: 'Landing Principal',
          field_name: 'nombre',
          field_type: 'text',
          field_label: 'Nombre Completo',
          is_required: true,
          placeholder: 'Ingresa tu nombre',
          created_at: '2025-09-10T10:00:00Z'
        },
        {
          id: '2',
          landing_id: '1',
          landing_name: 'Landing Principal',
          field_name: 'email',
          field_type: 'email',
          field_label: 'Correo Electrónico',
          is_required: true,
          placeholder: 'tu@email.com',
          created_at: '2025-09-11T14:30:00Z'
        },
        {
          id: '3',
          landing_id: '2',
          landing_name: 'Landing Newsletter',
          field_name: 'telefono',
          field_type: 'tel',
          field_label: 'Teléfono',
          is_required: false,
          placeholder: '+56 9 1234 5678',
          created_at: '2025-09-12T09:15:00Z'
        }
      ])
      
      setLandings([
        { id: '1', name: 'Landing Principal' },
        { id: '2', name: 'Landing Newsletter' }
      ])
    } finally {
      setLoading(false)
    }
  }

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  const getFieldTypeIcon = (type: string) => {
    switch (type) {
      case 'text': return <FormInput className="w-4 h-4 text-blue-600" />
      case 'email': return <FormInput className="w-4 h-4 text-green-600" />
      case 'tel': return <FormInput className="w-4 h-4 text-purple-600" />
      case 'textarea': return <FileText className="w-4 h-4 text-orange-600" />
      case 'select': return <FormInput className="w-4 h-4 text-indigo-600" />
      default: return <FormInput className="w-4 h-4 text-gray-600" />
    }
  }

  const getFieldTypeColor = (type: string) => {
    switch (type) {
      case 'text': return 'text-blue-600 bg-blue-100'
      case 'email': return 'text-green-600 bg-green-100'
      case 'tel': return 'text-purple-600 bg-purple-100'
      case 'textarea': return 'text-orange-600 bg-orange-100'
      case 'select': return 'text-indigo-600 bg-indigo-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const handleDeleteLandingField = async (landingFieldId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este campo?')) {
      try {
        await LandingFieldService.delete(landingFieldId)
        setLandingFields(landingFields.filter(lf => lf.id !== landingFieldId))
      } catch (error) {
        console.error('Error eliminando campo:', error)
      }
    }
  }

  const filteredLandingFields = landingFields.filter(landingField => {
    const matchesSearch = landingField.field_name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         landingField.field_label.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         landingField.landing_name.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesLanding = landingFilter === 'all' || landingField.landing_id === landingFilter
    const matchesType = typeFilter === 'all' || landingField.field_type === typeFilter
    
    return matchesSearch && matchesLanding && matchesType
  })

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
      </div>
    )
  }

  return (
    <div className="p-6 max-w-7xl mx-auto">
      {/* Header */}
      <div className="mb-8">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Campos de Landing Pages</h1>
            <p className="text-gray-600">Gestiona los campos de formulario de tus landing pages</p>
          </div>
          <button
            onClick={() => setShowCreateModal(true)}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors shadow-lg hover:shadow-xl"
          >
            <Plus className="w-5 h-5" />
            <span className="font-medium">Nuevo Campo</span>
          </button>
        </div>
      </div>

      {/* Filtros */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between space-y-4 lg:space-y-0 lg:space-x-4">
          <div className="flex-1">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
              <input
                type="text"
                placeholder="Buscar por nombre de campo, etiqueta o landing..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>
          </div>
          
          <div className="flex flex-col sm:flex-row space-y-2 sm:space-y-0 sm:space-x-3">
            <select
              value={landingFilter}
              onChange={(e) => setLandingFilter(e.target.value)}
              className="px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option value="all">Todas las landings</option>
              {landings.map(landing => (
                <option key={landing.id} value={landing.id}>{landing.name}</option>
              ))}
            </select>
            
            <select
              value={typeFilter}
              onChange={(e) => setTypeFilter(e.target.value)}
              className="px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option value="all">Todos los tipos</option>
              <option value="text">Texto</option>
              <option value="email">Email</option>
              <option value="tel">Teléfono</option>
              <option value="textarea">Área de texto</option>
              <option value="select">Select</option>
            </select>
            
            <button
              onClick={() => setShowMoreFilters(!showMoreFilters)}
              className="px-4 py-3 border border-gray-300 rounded-lg hover:bg-gray-50 flex items-center space-x-2 transition-colors"
            >
              <Filter className="w-4 h-4" />
              <span>Más Filtros</span>
              <ChevronDown className={`w-4 h-4 transition-transform ${showMoreFilters ? 'rotate-180' : ''}`} />
            </button>
          </div>
        </div>
      </div>

      {/* Lista de Campos */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
        <div className="px-6 py-4 border-b border-gray-200">
          <h3 className="text-lg font-semibold text-gray-900">
            Lista de Campos ({filteredLandingFields.length})
          </h3>
        </div>
        
        {filteredLandingFields.length === 0 ? (
          <div className="text-center py-16">
            <FormInput className="w-16 h-16 text-gray-400 mx-auto mb-6" />
            <h3 className="text-xl font-semibold text-gray-900 mb-2">No hay campos registrados</h3>
            <p className="text-gray-500 mb-8">
              {searchTerm || landingFilter !== 'all' || typeFilter !== 'all'
                ? 'No se encontraron campos con los filtros aplicados' 
                : 'Comienza creando tu primer campo'
              }
            </p>
            {!searchTerm && landingFilter === 'all' && typeFilter === 'all' && (
              <button 
                onClick={() => setShowCreateModal(true)}
                className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl flex items-center space-x-3 mx-auto transition-colors shadow-lg hover:shadow-xl"
              >
                <Plus className="w-5 h-5" />
                <span className="font-medium">Crear Primer Campo</span>
              </button>
            )}
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">CAMPO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">LANDING</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TIPO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">REQUERIDO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA CREACIÓN</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200">
                {filteredLandingFields.map((landingField) => (
                  <tr key={landingField.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-3">
                        <div className="w-8 h-8 bg-gray-100 rounded-lg flex items-center justify-center">
                          {getFieldTypeIcon(landingField.field_type)}
                        </div>
                        <div>
                          <div className="text-sm font-medium text-gray-900">{landingField.field_name}</div>
                          <div className="text-sm text-gray-500">{landingField.field_label}</div>
                          <div className="text-xs text-gray-400">{landingField.placeholder}</div>
                        </div>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {landingField.landing_name}
                    </td>
                    <td className="px-6 py-4">
                      <span className={`inline-flex items-center px-3 py-1 text-xs font-semibold rounded-full ${getFieldTypeColor(landingField.field_type)}`}>
                        {landingField.field_type}
                      </span>
                    </td>
                    <td className="px-6 py-4">
                      <span className={`inline-flex px-3 py-1 text-xs font-semibold rounded-full ${
                        landingField.is_required 
                          ? 'bg-red-100 text-red-800' 
                          : 'bg-gray-100 text-gray-800'
                      }`}>
                        {landingField.is_required ? 'Sí' : 'No'}
                      </span>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {formatDate(landingField.created_at)}
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <button
                          onClick={() => navigate(`/landing-fields/${landingField.id}`)}
                          className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors"
                          title="Ver detalles"
                        >
                          <Eye className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => navigate(`/landing-fields/${landingField.id}/edit`)}
                          className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors"
                          title="Editar"
                        >
                          <Edit className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => handleDeleteLandingField(landingField.id)}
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
        )}
      </div>

      {/* Modal para crear/editar campo */}
      <Modal
        isOpen={showCreateModal}
        onClose={() => {
          setShowCreateModal(false)
          setEditingLandingField(null)
        }}
        title={editingLandingField ? 'Editar Campo' : 'Nuevo Campo'}
      >
        <div className="p-6">
          <p className="text-gray-600">Formulario de campo de landing (pendiente de implementar)</p>
        </div>
      </Modal>
    </div>
  )
}

export default LandingFieldsPage
