import React, { useState, useRef } from 'react'
import { Upload, FileText, Image, Video, File } from 'lucide-react'

interface AssetFormProps {
  asset?: any
  onSuccess: () => void
  onCancel: () => void
}

export const AssetForm: React.FC<AssetFormProps> = ({
  asset,
  onSuccess,
  onCancel
}) => {
  const [loading, setLoading] = useState(false)
  const [assetType, setAssetType] = useState('images')
  const [dragActive, setDragActive] = useState(false)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!fileInputRef.current?.files?.[0]) {
      alert('Por favor selecciona un archivo')
      return
    }

    setLoading(true)

    try {
      const formData = new FormData()
      formData.append('file', fileInputRef.current.files[0])
      formData.append('asset_type', assetType)
      
      const token = localStorage.getItem('auth_token')
      const response = await fetch('http://localhost:8000/api/v1/assets/upload', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`
        },
        body: formData
      })
      
      if (response.ok) {
        onSuccess()
      } else {
        const error = await response.json()
        console.error('Error:', error)
        alert(`Error al subir archivo: ${error.detail || 'Error desconocido'}`)
      }
    } catch (error) {
      console.error('Error:', error)
      alert('Error al subir archivo')
    } finally {
      setLoading(false)
    }
  }

  const handleDrag = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true)
    } else if (e.type === "dragleave") {
      setDragActive(false)
    }
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
    setDragActive(false)
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      if (fileInputRef.current) {
        fileInputRef.current.files = e.dataTransfer.files
      }
    }
  }

  const getFileIcon = (type: string) => {
    switch (type) {
      case 'images':
        return <Image className="w-6 h-6 text-blue-600" />
      case 'documents':
        return <FileText className="w-6 h-6 text-green-600" />
      case 'videos':
        return <Video className="w-6 h-6 text-purple-600" />
      default:
        return <File className="w-6 h-6 text-gray-600" />
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      {/* Tipo de Asset */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Tipo de Asset *
        </label>
        <div className="grid grid-cols-2 gap-3">
          {[
            { value: 'images', label: 'Imágenes', icon: <Image className="w-4 h-4" /> },
            { value: 'documents', label: 'Documentos', icon: <FileText className="w-4 h-4" /> },
            { value: 'videos', label: 'Videos', icon: <Video className="w-4 h-4" /> },
            { value: 'other', label: 'Otros', icon: <File className="w-4 h-4" /> }
          ].map((type) => (
            <button
              key={type.value}
              type="button"
              onClick={() => setAssetType(type.value)}
              className={`flex items-center justify-center space-x-2 p-3 border rounded-lg transition-colors ${
                assetType === type.value
                  ? 'border-blue-500 bg-blue-50 text-blue-700'
                  : 'border-gray-300 hover:border-gray-400'
              }`}
            >
              {type.icon}
              <span className="text-sm font-medium">{type.label}</span>
            </button>
          ))}
        </div>
      </div>

      {/* Upload Area */}
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Archivo *
        </label>
        <div
          className={`relative border-2 border-dashed rounded-lg p-6 text-center transition-colors ${
            dragActive
              ? 'border-blue-500 bg-blue-50'
              : 'border-gray-300 hover:border-gray-400'
          }`}
          onDragEnter={handleDrag}
          onDragLeave={handleDrag}
          onDragOver={handleDrag}
          onDrop={handleDrop}
        >
          <input
            ref={fileInputRef}
            type="file"
            className="absolute inset-0 w-full h-full opacity-0 cursor-pointer"
            accept="image/*,application/pdf,.doc,.docx,.xls,.xlsx,.txt,.csv"
            required
          />
          
          <div className="flex flex-col items-center space-y-3">
            {getFileIcon(assetType)}
            <div>
              <p className="text-sm text-gray-600">
                Arrastra y suelta tu archivo aquí, o{' '}
                <span className="text-blue-600 font-medium">haz clic para seleccionar</span>
              </p>
              <p className="text-xs text-gray-500 mt-1">
                Tipos permitidos: JPG, PNG, GIF, WebP, PDF, DOC, DOCX, XLS, XLSX, TXT, CSV
              </p>
              <p className="text-xs text-gray-500">
                Tamaño máximo: 10MB
              </p>
            </div>
          </div>
        </div>
        
        {fileInputRef.current?.files?.[0] && (
          <div className="mt-3 p-3 bg-gray-50 rounded-lg">
            <div className="flex items-center space-x-2">
              {getFileIcon(assetType)}
              <div className="flex-1">
                <p className="text-sm font-medium text-gray-900">
                  {fileInputRef.current.files[0].name}
                </p>
                <p className="text-xs text-gray-500">
                  {(fileInputRef.current.files[0].size / 1024 / 1024).toFixed(2)} MB
                </p>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Botones */}
      <div className="flex justify-end space-x-3 pt-4">
        <button
          type="button"
          onClick={onCancel}
          className="px-4 py-2 text-gray-600 border border-gray-300 rounded-lg hover:bg-gray-50"
        >
          Cancelar
        </button>
        <button
          type="submit"
          disabled={loading || !fileInputRef.current?.files?.[0]}
          className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 flex items-center space-x-2"
        >
          <Upload className="w-4 h-4" />
          <span>{loading ? 'Subiendo...' : 'Subir Archivo'}</span>
        </button>
      </div>
    </form>
  )
}

export default AssetForm