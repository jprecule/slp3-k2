import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  Image, 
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
import { LandingAssetService } from '../services/landingassetService'
import { LandingService } from '../services/landingService'

function LandingAssetsPage() {
  const [landingAssets, setLandingAssets] = useState<any[]>([])
  const [landings, setLandings] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [landingFilter, setLandingFilter] = useState('all')
  const [typeFilter, setTypeFilter] = useState('all')
  const [showMoreFilters, setShowMoreFilters] = useState(false)
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [editingLandingAsset, setEditingLandingAsset] = useState<any>(null)
  const navigate = useNavigate()

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      setLoading(true)
      
      // Cargar datos usando servicios correctos
      const [landingAssetsData, landingsData] = await Promise.all([
        LandingAssetService.getAll(),
        LandingService.getAll()
      ])
      
      setLandingAssets(landingAssetsData)
      setLandings(landingsData)
    } catch (error) {
      console.error('Error cargando datos:', error)
      // Datos de ejemplo si hay error
      setLandingAssets([
        {
          id: '1',
          landing_id: '1',
          landing_name: 'Landing Principal',
          asset_type: 'image',
          file_name: 'banner-principal.jpg',
          file_path: '/assets/banner-principal.jpg',
          file_size: 245760,
          created_at: '2025-09-10T10:00:00Z'
        },
        {
          id: '2',
          landing_id: '1',
          landing_name: 'Landing Principal',
          asset_type: 'css',
          file_name: 'styles.css',
          file_path: '/assets/styles.css',
          file_size: 15360,
          created_at: '2025-09-11T14:30:00Z'
        },
        {
          id: '3',
          landing_id: '2',
          landing_name: 'Landing Newsletter',
          asset_type: 'image',
          file_name: 'logo-newsletter.png',
          file_path: '/assets/logo-newsletter.png',
          file_size: 128640,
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

  const formatFileSize = (bytes: number) => {
    if (bytes === 0) return '0 Bytes'
    const k = 1024
    const sizes = ['Bytes', 'KB', 'MB', 'GB']
    const i = Math.floor(Math.log(bytes) / Math.log(k))
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
  }

  const getAssetTypeIcon = (type: string) => {
    switch (type) {
      case 'image': return <Image className="w-4 h-4 text-green-600" />
      case 'css': return <FileText className="w-4 h-4 text-blue-600" />
      case 'js': return <FileText className="w-4 h-4 text-yellow-600" />
      case 'html': return <FileText className="w-4 h-4 text-orange-600" />
      default: return <FileText className="w-4 h-4 text-gray-600" />
    }
  }

  const getAssetTypeColor = (type: string) => {
    switch (type) {
      case 'image': return 'text-green-600 bg-green-100'
      case 'css': return 'text-blue-600 bg-blue-100'
      case 'js': return 'text-yellow-600 bg-yellow-100'
      case 'html': return 'text-orange-600 bg-orange-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const handleDeleteLandingAsset = async (landingAssetId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este asset?')) {
      try {
        await LandingAssetService.delete(landingAssetId)
        setLandingAssets(landingAssets.filter(la => la.id !== landingAssetId))
      } catch (error) {
        console.error('Error eliminando asset:', error)
      }
    }
  }

  const filteredLandingAssets = landingAssets.filter(landingAsset => {
    const matchesSearch = landingAsset.file_name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         landingAsset.landing_name.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesLanding = landingFilter === 'all' || landingAsset.landing_id === landingFilter
    const matchesType = typeFilter === 'all' || landingAsset.asset_type === typeFilter
    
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
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Assets de Landing Pages</h1>
            <p className="text-gray-600">Gestiona los archivos multimedia de tus landing pages</p>
          </div>
          <button
            onClick={() => setShowCreateModal(true)}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors shadow-lg hover:shadow-xl"
          >
            <Plus className="w-5 h-5" />
            <span className="font-medium">Nuevo Asset</span>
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
                placeholder="Buscar por nombre de archivo o landing..."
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
              <option value="image">Imagen</option>
              <option value="css">CSS</option>
              <option value="js">JavaScript</option>
              <option value="html">HTML</option>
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

      {/* Lista de Assets */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
        <div className="px-6 py-4 border-b border-gray-200">
          <h3 className="text-lg font-semibold text-gray-900">
            Lista de Assets ({filteredLandingAssets.length})
          </h3>
        </div>
        
        {filteredLandingAssets.length === 0 ? (
          <div className="text-center py-16">
            <Image className="w-16 h-16 text-gray-400 mx-auto mb-6" />
            <h3 className="text-xl font-semibold text-gray-900 mb-2">No hay assets registrados</h3>
            <p className="text-gray-500 mb-8">
              {searchTerm || landingFilter !== 'all' || typeFilter !== 'all'
                ? 'No se encontraron assets con los filtros aplicados' 
                : 'Comienza subiendo tu primer asset'
              }
            </p>
            {!searchTerm && landingFilter === 'all' && typeFilter === 'all' && (
              <button 
                onClick={() => setShowCreateModal(true)}
                className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl flex items-center space-x-3 mx-auto transition-colors shadow-lg hover:shadow-xl"
              >
                <Plus className="w-5 h-5" />
                <span className="font-medium">Subir Primer Asset</span>
              </button>
            )}
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ARCHIVO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">LANDING</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TIPO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TAMAÑO</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA CREACIÓN</th>
                  <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200">
                {filteredLandingAssets.map((landingAsset) => (
                  <tr key={landingAsset.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-3">
                        <div className="w-8 h-8 bg-gray-100 rounded-lg flex items-center justify-center">
                          {getAssetTypeIcon(landingAsset.asset_type)}
                        </div>
                        <div>
                          <div className="text-sm font-medium text-gray-900">{landingAsset.file_name}</div>
                          <div className="text-sm text-gray-500">{landingAsset.file_path}</div>
                        </div>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {landingAsset.landing_name}
                    </td>
                    <td className="px-6 py-4">
                      <span className={`inline-flex items-center px-3 py-1 text-xs font-semibold rounded-full ${getAssetTypeColor(landingAsset.asset_type)}`}>
                        {landingAsset.asset_type}
                      </span>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {formatFileSize(landingAsset.file_size)}
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {formatDate(landingAsset.created_at)}
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center space-x-2">
                        <button
                          onClick={() => navigate(`/landing-assets/${landingAsset.id}`)}
                          className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors"
                          title="Ver detalles"
                        >
                          <Eye className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => navigate(`/landing-assets/${landingAsset.id}/edit`)}
                          className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors"
                          title="Editar"
                        >
                          <Edit className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => handleDeleteLandingAsset(landingAsset.id)}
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

      {/* Modal para crear/editar asset */}
      <Modal
        isOpen={showCreateModal}
        onClose={() => {
          setShowCreateModal(false)
          setEditingLandingAsset(null)
        }}
        title={editingLandingAsset ? 'Editar Asset' : 'Nuevo Asset'}
      >
        <div className="p-6">
          <p className="text-gray-600">Formulario de asset de landing (pendiente de implementar)</p>
        </div>
      </Modal>
    </div>
  )
}

export default LandingAssetsPage
