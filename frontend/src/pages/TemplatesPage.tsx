import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  FileText, 
  Plus, 
  Search,
  Filter,
  Grid3X3,
  List,
  Eye,
  Edit,
  Copy,
  Trash2,
  MoreVertical,
  Download,
  Upload,
  Settings,
  Calendar,
  User,
  Tag
} from 'lucide-react'
import { Modal } from '../components/ui/Modal'
import { TemplateService } from '../services/templateService'
import { Template, TemplateType, TemplateStatus } from '../types/template'

function TemplatesPage() {
  const [templates, setTemplates] = useState<Template[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [typeFilter, setTypeFilter] = useState<TemplateType | 'all'>('all')
  const [statusFilter, setStatusFilter] = useState<TemplateStatus | 'all'>('all')
  const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid')
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [editingTemplate, setEditingTemplate] = useState<Template | null>(null)
  const navigate = useNavigate()

  useEffect(() => {
    loadTemplates()
  }, [])

  const loadTemplates = async () => {
    try {
      setLoading(true)
      const data = await TemplateService.getAll()
      setTemplates(data)
    } catch (error) {
      console.error('Error cargando plantillas:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleCreate = () => {
    setEditingTemplate(null)
    setShowCreateModal(true)
  }

  const handleEdit = (template: Template) => {
    setEditingTemplate(template)
    navigate(`/templates/${template.id}/edit`)
  }

  const handleDuplicate = async (template: Template) => {
    try {
      const newName = `${template.name} (Copia)`
      await TemplateService.duplicateTemplate(template.id, newName)
      await loadTemplates()
    } catch (error) {
      console.error('Error duplicando plantilla:', error)
    }
  }

  const handleDelete = async (templateId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar esta plantilla?')) {
      try {
        await TemplateService.delete(templateId)
        await loadTemplates()
      } catch (error) {
        console.error('Error eliminando plantilla:', error)
      }
    }
  }

  const handlePublish = async (templateId: string) => {
    try {
      await TemplateService.publishTemplate(templateId)
      await loadTemplates()
    } catch (error) {
      console.error('Error publicando plantilla:', error)
    }
  }

  const handleArchive = async (templateId: string) => {
    try {
      await TemplateService.archiveTemplate(templateId)
      await loadTemplates()
    } catch (error) {
      console.error('Error archivando plantilla:', error)
    }
  }

  // Calcular métricas
  const totalTemplates = templates.length
  const publishedTemplates = templates.filter(t => t.status === TemplateStatus.PUBLISHED).length
  const draftTemplates = templates.filter(t => t.status === TemplateStatus.DRAFT).length
  const archivedTemplates = templates.filter(t => t.status === TemplateStatus.ARCHIVED).length

  // Filtrar plantillas
  const filteredTemplates = templates.filter(template => {
    const matchesSearch = template.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         template.description?.toLowerCase().includes(searchTerm.toLowerCase())
    
    const matchesType = typeFilter === 'all' || template.template_type === typeFilter
    const matchesStatus = statusFilter === 'all' || template.status === statusFilter
    
    return matchesSearch && matchesType && matchesStatus
  })

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  const getTemplateTypeIcon = (type: TemplateType) => {
    switch (type) {
      case TemplateType.LANDING_PAGE:
        return <FileText className="w-5 h-5 text-blue-500" />
      case TemplateType.LEAD_CAPTURE:
        return <User className="w-5 h-5 text-green-500" />
      case TemplateType.EMAIL:
        return <Tag className="w-5 h-5 text-purple-500" />
      default:
        return <FileText className="w-5 h-5 text-gray-500" />
    }
  }

  const getStatusBadge = (status: TemplateStatus) => {
    const badges = {
      [TemplateStatus.DRAFT]: 'bg-gray-100 text-gray-800',
      [TemplateStatus.PUBLISHED]: 'bg-green-100 text-green-800',
      [TemplateStatus.ARCHIVED]: 'bg-red-100 text-red-800'
    }
    
    const labels = {
      [TemplateStatus.DRAFT]: 'Borrador',
      [TemplateStatus.PUBLISHED]: 'Publicado',
      [TemplateStatus.ARCHIVED]: 'Archivado'
    }

    return (
      <span className={`px-2 py-1 rounded-full text-xs font-medium ${badges[status]}`}>
        {labels[status]}
      </span>
    )
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando plantillas...</p>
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
              <h1 className="text-3xl font-bold text-gray-900 mb-2">Plantillas HTML5</h1>
              <p className="text-gray-600">Gestiona tus plantillas reutilizables</p>
            </div>
            <div className="flex items-center space-x-3">
              <button 
                onClick={handleCreate}
                className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
              >
                <Plus className="w-5 h-5" />
                <span className="font-medium">Nueva Plantilla</span>
              </button>
            </div>
          </div>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6 mb-8">
          
          {/* Total Plantillas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Total Plantillas</p>
                <p className="text-3xl font-bold text-gray-900">{totalTemplates}</p>
              </div>
              <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                <FileText className="w-6 h-6 text-blue-500" />
              </div>
            </div>
          </div>

          {/* Publicadas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Publicadas</p>
                <p className="text-3xl font-bold text-green-600">{publishedTemplates}</p>
              </div>
              <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center">
                <Eye className="w-6 h-6 text-green-500" />
              </div>
            </div>
          </div>

          {/* Borradores */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Borradores</p>
                <p className="text-3xl font-bold text-gray-600">{draftTemplates}</p>
              </div>
              <div className="w-12 h-12 bg-gray-100 rounded-xl flex items-center justify-center">
                <Edit className="w-6 h-6 text-gray-500" />
              </div>
            </div>
          </div>

          {/* Archivadas */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Archivadas</p>
                <p className="text-3xl font-bold text-red-600">{archivedTemplates}</p>
              </div>
              <div className="w-12 h-12 bg-red-100 rounded-xl flex items-center justify-center">
                <Trash2 className="w-6 h-6 text-red-500" />
              </div>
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
                placeholder="Buscar plantillas..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>
            
            <div className="relative">
              <select
                value={typeFilter}
                onChange={(e) => setTypeFilter(e.target.value as TemplateType | 'all')}
                className="appearance-none bg-white border border-gray-200 rounded-xl px-4 py-3 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="all">Todos los tipos</option>
                <option value={TemplateType.LANDING_PAGE}>Landing Page</option>
                <option value={TemplateType.LEAD_CAPTURE}>Captura de Leads</option>
                <option value={TemplateType.EMAIL}>Email</option>
              </select>
            </div>

            <div className="relative">
              <select
                value={statusFilter}
                onChange={(e) => setStatusFilter(e.target.value as TemplateStatus | 'all')}
                className="appearance-none bg-white border border-gray-200 rounded-xl px-4 py-3 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="all">Todos los estados</option>
                <option value={TemplateStatus.DRAFT}>Borrador</option>
                <option value={TemplateStatus.PUBLISHED}>Publicado</option>
                <option value={TemplateStatus.ARCHIVED}>Archivado</option>
              </select>
            </div>
            
            <div className="flex items-center border border-gray-200 rounded-xl overflow-hidden">
              <button 
                onClick={() => setViewMode('grid')}
                className={`px-4 py-3 flex items-center space-x-2 transition-colors ${
                  viewMode === 'grid' 
                    ? 'bg-blue-600 text-white' 
                    : 'bg-white text-gray-700 hover:bg-gray-50'
                }`}
              >
                <Grid3X3 className="w-4 h-4" />
                <span className="text-sm font-medium">Grid</span>
              </button>
              <button 
                onClick={() => setViewMode('list')}
                className={`px-4 py-3 flex items-center space-x-2 transition-colors ${
                  viewMode === 'list' 
                    ? 'bg-blue-600 text-white' 
                    : 'bg-white text-gray-700 hover:bg-gray-50'
                }`}
              >
                <List className="w-4 h-4" />
                <span className="text-sm font-medium">Lista</span>
              </button>
            </div>
          </div>
        </div>

        {/* Lista de Plantillas */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          {filteredTemplates.length === 0 ? (
            <div className="text-center py-16">
              <FileText className="w-16 h-16 text-gray-400 mx-auto mb-6" />
              <h3 className="text-xl font-semibold text-gray-900 mb-2">No hay plantillas</h3>
              <p className="text-gray-500 mb-8">Comienza creando tu primera plantilla HTML5</p>
              <button 
                onClick={handleCreate}
                className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl flex items-center space-x-3 mx-auto transition-colors shadow-lg hover:shadow-xl"
              >
                <Plus className="w-5 h-5" />
                <span className="font-medium">Crear Primera Plantilla</span>
              </button>
            </div>
          ) : viewMode === 'grid' ? (
            <div className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                {filteredTemplates.map((template) => (
                  <div key={template.id} className="bg-gray-50 rounded-xl p-4 hover:bg-gray-100 transition-colors">
                    <div className="flex items-center justify-between mb-3">
                      {getTemplateTypeIcon(template.template_type)}
                      <div className="flex items-center space-x-1">
                        <button 
                          onClick={() => handleEdit(template)}
                          className="p-1 text-gray-400 hover:text-blue-600 rounded-lg transition-colors"
                          title="Editar"
                        >
                          <Edit className="w-4 h-4" />
                        </button>
                        <button 
                          onClick={() => handleDuplicate(template)}
                          className="p-1 text-gray-400 hover:text-green-600 rounded-lg transition-colors"
                          title="Duplicar"
                        >
                          <Copy className="w-4 h-4" />
                        </button>
                        <button 
                          onClick={() => handleDelete(template.id)}
                          className="p-1 text-gray-400 hover:text-red-600 rounded-lg transition-colors"
                          title="Eliminar"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </div>
                    </div>
                    <div className="mb-2">
                      <h4 className="text-sm font-medium text-gray-900 truncate">{template.name}</h4>
                      <p className="text-xs text-gray-500 truncate">{template.description}</p>
                    </div>
                    <div className="flex items-center justify-between text-xs text-gray-500 mb-2">
                      <span>{formatDate(template.created_at)}</span>
                      {getStatusBadge(template.status)}
                    </div>
                    <div className="flex items-center space-x-2">
                      <button 
                        onClick={() => navigate(`/templates/${template.id}/preview`)}
                        className="flex-1 bg-blue-600 text-white text-xs py-1 px-2 rounded hover:bg-blue-700 transition-colors"
                      >
                        <Eye className="w-3 h-3 inline mr-1" />
                        Preview
                      </button>
                      {template.status === TemplateStatus.DRAFT && (
                        <button 
                          onClick={() => handlePublish(template.id)}
                          className="bg-green-600 text-white text-xs py-1 px-2 rounded hover:bg-green-700 transition-colors"
                        >
                          Publicar
                        </button>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">PLANTILLA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TIPO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ESTADO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {filteredTemplates.map((template) => (
                    <tr key={template.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          {getTemplateTypeIcon(template.template_type)}
                          <div>
                            <div className="text-sm font-medium text-gray-900">{template.name}</div>
                            <div className="text-sm text-gray-500">{template.description}</div>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {TemplateService.getTemplateTypeLabel(template.template_type)}
                      </td>
                      <td className="px-6 py-4">
                        {getStatusBadge(template.status)}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {formatDate(template.created_at)}
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <button 
                            onClick={() => navigate(`/templates/${template.id}/preview`)}
                            className="text-blue-600 hover:text-blue-800"
                            title="Preview"
                          >
                            <Eye className="w-4 h-4" />
                          </button>
                          <button 
                            onClick={() => handleEdit(template)}
                            className="text-gray-600 hover:text-gray-800"
                            title="Editar"
                          >
                            <Edit className="w-4 h-4" />
                          </button>
                          <button 
                            onClick={() => handleDuplicate(template)}
                            className="text-green-600 hover:text-green-800"
                            title="Duplicar"
                          >
                            <Copy className="w-4 h-4" />
                          </button>
                          <button 
                            onClick={() => handleDelete(template.id)}
                            className="text-red-600 hover:text-red-800"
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
      </div>
    </div>
  )
}

export default TemplatesPage
