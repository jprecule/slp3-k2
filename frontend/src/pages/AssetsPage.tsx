import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  FileText, 
  Image, 
  Video, 
  File, 
  Download, 
  Plus, 
  Upload,
  Search,
  ChevronDown,
  Grid3X3,
  List,
  Eye,
  Edit,
  Trash2,
  MoreVertical
} from 'lucide-react'
import { Modal } from '../components/ui/Modal'
import { AssetForm } from '../components/forms/AssetForm'
import { ActionIcons } from '../components/ui/ActionIcons'

function AssetsPage() {
  const [assets, setAssets] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [typeFilter, setTypeFilter] = useState('all')
  const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid')
  const [showCreateModal, setShowCreateModal] = useState(false)
  const [editingAsset, setEditingAsset] = useState<any>(null)
  const navigate = useNavigate()

  useEffect(() => {
    loadAssets()
  }, [])

  const loadAssets = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch('http://localhost:8000/api/v1/assets/', {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      })

      if (response.ok) {
        const data = await response.json()
        setAssets(data)
      }
    } catch (error) {
      console.error('Error cargando assets:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleCreate = () => {
    setEditingAsset(null)
    setShowCreateModal(true)
  }

  const handleEdit = (asset: any) => {
    setEditingAsset(asset)
    setShowCreateModal(true)
  }

  const handleModalClose = () => {
    setShowCreateModal(false)
    setEditingAsset(null)
  }

  const handleFormSuccess = () => {
    setShowCreateModal(false)
    setEditingAsset(null)
    loadAssets()
  }

  // Calcular métricas específicas
  const totalAssets = assets.length
  const imageAssets = assets.filter(a => a.type === 'image' || a.file_type?.startsWith('image/')).length
  const videoAssets = assets.filter(a => a.type === 'video' || a.file_type?.startsWith('video/')).length
  const documentAssets = assets.filter(a => a.type === 'document' || a.file_type?.includes('pdf') || a.file_type?.includes('doc')).length
  
  // Calcular tamaño total
  const totalSize = assets.reduce((sum, asset) => sum + (asset.file_size || 0), 0)
  const formatFileSize = (bytes: number) => {
    if (bytes === 0) return '0 Bytes'
    const k = 1024
    const sizes = ['Bytes', 'KB', 'MB', 'GB']
    const i = Math.floor(Math.log(bytes) / Math.log(k))
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
  }

  // Filtrar assets
  const filteredAssets = assets.filter(asset => {
    const matchesSearch = asset.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         asset.description?.toLowerCase().includes(searchTerm.toLowerCase())
    
    const matchesType = typeFilter === 'all' || 
                       (typeFilter === 'image' && (asset.type === 'image' || asset.file_type?.startsWith('image/'))) ||
                       (typeFilter === 'video' && (asset.type === 'video' || asset.file_type?.startsWith('video/'))) ||
                       (typeFilter === 'document' && (asset.type === 'document' || asset.file_type?.includes('pdf') || asset.file_type?.includes('doc')))
    
    return matchesSearch && matchesType
  })

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('es-ES', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  const getFileIcon = (asset: any) => {
    if (asset.type === 'image' || asset.file_type?.startsWith('image/')) {
      return <Image className="w-8 h-8 text-blue-500" />
    } else if (asset.type === 'video' || asset.file_type?.startsWith('video/')) {
      return <Video className="w-8 h-8 text-blue-500" />
    } else if (asset.type === 'document' || asset.file_type?.includes('pdf') || asset.file_type?.includes('doc')) {
      return <File className="w-8 h-8 text-orange-500" />
    } else {
      return <FileText className="w-8 h-8 text-gray-500" />
    }
  }

  const handleDeleteAsset = async (assetId: string) => {
    if (window.confirm('¿Estás seguro de que quieres eliminar este asset?')) {
      try {
        const token = localStorage.getItem('auth_token')
        const response = await fetch(`http://localhost:8000/assets/${assetId}`, {
          method: 'DELETE',
          headers: {
            'Authorization': `Bearer ${token}`,
          },
        })

        if (response.ok) {
          await loadAssets() // Recargar datos
        }
      } catch (error) {
        console.error('Error eliminando asset:', error)
      }
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando assets...</p>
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
              <h1 className="text-3xl font-bold text-gray-900 mb-2">Assets</h1>
              <p className="text-gray-600">Gestiona archivos multimedia y documentos</p>
            </div>
            <div className="flex items-center space-x-3">
              <button 
                onClick={handleCreate}
                className="bg-gray-800 hover:bg-gray-900 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
              >
                <Plus className="w-5 h-5" />
                <span className="font-medium">Nuevo Asset</span>
              </button>
              <button 
                onClick={() => navigate('/assets/upload')}
                className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl flex items-center space-x-2 transition-colors"
              >
                <Upload className="w-5 h-5" />
                <span className="font-medium">Subir Archivo</span>
              </button>
            </div>
          </div>
        </div>

        {/* Métricas Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-5 gap-6 mb-8">
          
          {/* Total Assets */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Total Assets</p>
                <p className="text-3xl font-bold text-gray-900">{totalAssets}</p>
              </div>
              <div className="w-12 h-12 bg-gray-100 rounded-xl flex items-center justify-center">
                <FileText className="w-6 h-6 text-gray-500" />
              </div>
            </div>
          </div>

          {/* Imágenes */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Imágenes</p>
                <p className="text-3xl font-bold text-gray-900">{imageAssets}</p>
              </div>
              <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                <Image className="w-6 h-6 text-blue-500" />
              </div>
            </div>
          </div>

          {/* Videos */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Videos</p>
                <p className="text-3xl font-bold text-gray-900">{videoAssets}</p>
              </div>
              <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                <Video className="w-6 h-6 text-blue-500" />
              </div>
            </div>
          </div>

          {/* Documentos */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Documentos</p>
                <p className="text-3xl font-bold text-gray-900">{documentAssets}</p>
              </div>
              <div className="w-12 h-12 bg-orange-100 rounded-xl flex items-center justify-center">
                <File className="w-6 h-6 text-orange-500" />
              </div>
            </div>
          </div>

          {/* Tamaño Total */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600 mb-1">Tamaño Total</p>
                <p className="text-3xl font-bold text-green-600">{formatFileSize(totalSize)}</p>
              </div>
              <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center">
                <Download className="w-6 h-6 text-green-500" />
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
                placeholder="Buscar assets..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
            </div>
            
            <div className="relative">
              <select
                value={typeFilter}
                onChange={(e) => setTypeFilter(e.target.value)}
                className="appearance-none bg-white border border-gray-200 rounded-xl px-4 py-3 pr-10 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="all">Todos los tipos</option>
                <option value="image">Imágenes</option>
                <option value="video">Videos</option>
                <option value="document">Documentos</option>
              </select>
              <ChevronDown className="absolute right-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5 pointer-events-none" />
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

        {/* Lista de Assets */}
        <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
          {filteredAssets.length === 0 ? (
            <div className="text-center py-16">
              <FileText className="w-16 h-16 text-gray-400 mx-auto mb-6" />
              <h3 className="text-xl font-semibold text-gray-900 mb-2">No hay assets</h3>
              <p className="text-gray-500 mb-8">Comienza subiendo tu primer archivo</p>
              <button 
                onClick={() => navigate('/assets/upload')}
                className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-xl flex items-center space-x-3 mx-auto transition-colors shadow-lg hover:shadow-xl"
              >
                <Upload className="w-5 h-5" />
                <span className="font-medium">Subir Primer Archivo</span>
              </button>
            </div>
          ) : viewMode === 'grid' ? (
            <div className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                {filteredAssets.map((asset) => (
                  <div key={asset.id} className="bg-gray-50 rounded-xl p-4 hover:bg-gray-100 transition-colors">
                    <div className="flex items-center justify-between mb-3">
                      {getFileIcon(asset)}
                      <button className="p-1 text-gray-400 hover:text-gray-600 rounded-lg transition-colors">
                        <MoreVertical className="w-4 h-4" />
                      </button>
                    </div>
                    <div className="mb-2">
                      <h4 className="text-sm font-medium text-gray-900 truncate">{asset.name}</h4>
                      <p className="text-xs text-gray-500">{formatFileSize(asset.file_size || 0)}</p>
                    </div>
                    <div className="flex items-center justify-between text-xs text-gray-500">
                      <span>{formatDate(asset.created_at)}</span>
                      <div className="flex items-center space-x-2">
                        <ActionIcons
                          onView={() => navigate(`/assets/${asset.id}`)}
                          onEdit={() => navigate(`/assets/${asset.id}/edit`)}
                          onDelete={() => handleDeleteAsset(asset.id)}
                          showPlayPause={false}
                        />
                      </div>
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
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ASSET</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TIPO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">TAMAÑO</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">FECHA</th>
                    <th className="px-6 py-4 text-left text-sm font-medium text-gray-700 uppercase">ACCIONES</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {filteredAssets.map((asset) => (
                    <tr key={asset.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          {getFileIcon(asset)}
                          <div>
                            <div className="text-sm font-medium text-gray-900">{asset.name}</div>
                            <div className="text-sm text-gray-500">{asset.description}</div>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {asset.type || 'Archivo'}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {formatFileSize(asset.file_size || 0)}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-900">
                        {formatDate(asset.created_at)}
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-3">
                          <ActionIcons
                            onView={() => navigate(`/assets/${asset.id}`)}
                            onEdit={() => navigate(`/assets/${asset.id}/edit`)}
                            onDelete={() => handleDeleteAsset(asset.id)}
                            showPlayPause={false}
                          />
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

      {/* Modal para crear/editar asset */}
      <Modal
        isOpen={showCreateModal}
        onClose={handleModalClose}
        title={editingAsset ? 'Editar Asset' : 'Nuevo Asset'}
      >
        <AssetForm
          asset={editingAsset}
          onSuccess={handleFormSuccess}
          onCancel={handleModalClose}
        />
      </Modal>
    </div>
  )
}

export default AssetsPage
