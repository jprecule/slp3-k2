import React, { useState, useEffect } from 'react'
import { 
  Monitor, 
  Tablet, 
  Smartphone, 
  RefreshCw, 
  Maximize2, 
  Minimize2,
  Download,
  ExternalLink,
  Loader2
} from 'lucide-react'
import { TemplateService } from '../services/templateService'
import { Template } from '../types/template'

interface TemplatePreviewProps {
  template: Template
  variables?: Record<string, any>
  className?: string
}

type DeviceType = 'desktop' | 'tablet' | 'mobile'

const deviceSizes = {
  desktop: { width: '100%', height: '600px' },
  tablet: { width: '768px', height: '1024px' },
  mobile: { width: '375px', height: '667px' }
}

export const TemplatePreview: React.FC<TemplatePreviewProps> = ({
  template,
  variables = {},
  className = ''
}) => {
  const [device, setDevice] = useState<DeviceType>('desktop')
  const [isFullscreen, setIsFullscreen] = useState(false)
  const [isLoading, setIsLoading] = useState(false)
  const [previewHtml, setPreviewHtml] = useState<string>('')
  const [error, setError] = useState<string>('')

  useEffect(() => {
    loadPreview()
  }, [template, variables])

  const loadPreview = async () => {
    try {
      setIsLoading(true)
      setError('')
      
      const html = await TemplateService.getPreview(template.id, variables)
      setPreviewHtml(html)
    } catch (err) {
      setError('Error cargando preview de la plantilla')
      console.error('Error loading preview:', err)
    } finally {
      setIsLoading(false)
    }
  }

  const handleRefresh = () => {
    loadPreview()
  }

  const handleExport = async () => {
    try {
      const html = await TemplateService.export(template.id, variables)
      
      // Crear y descargar archivo
      const blob = new Blob([html], { type: 'text/html' })
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `${template.name}.html`
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      URL.revokeObjectURL(url)
    } catch (err) {
      console.error('Error exporting template:', err)
    }
  }

  const toggleFullscreen = () => {
    setIsFullscreen(!isFullscreen)
  }

  const getPreviewStyle = () => {
    const size = deviceSizes[device]
    return {
      width: device === 'desktop' ? size.width : size.width,
      height: size.height,
      maxWidth: '100%',
      margin: '0 auto',
      border: '1px solid #e5e7eb',
      borderRadius: '8px',
      overflow: 'hidden',
      backgroundColor: '#f9fafb'
    }
  }

  const renderPreview = () => {
    if (isLoading) {
      return (
        <div className="flex items-center justify-center h-full">
          <div className="text-center">
            <Loader2 className="w-8 h-8 animate-spin text-blue-600 mx-auto mb-4" />
            <p className="text-gray-600">Cargando preview...</p>
          </div>
        </div>
      )
    }

    if (error) {
      return (
        <div className="flex items-center justify-center h-full">
          <div className="text-center">
            <p className="text-red-600 mb-4">{error}</p>
            <button 
              onClick={handleRefresh}
              className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
            >
              Reintentar
            </button>
          </div>
        </div>
      )
    }

    return (
      <iframe
        srcDoc={previewHtml}
        style={getPreviewStyle()}
        title={`Preview de ${template.name}`}
        sandbox="allow-scripts allow-same-origin"
        className="w-full"
      />
    )
  }

  const renderControls = () => (
    <div className="flex items-center justify-between p-4 bg-white border-b border-gray-200">
      <div className="flex items-center space-x-2">
        <h3 className="text-lg font-semibold text-gray-900">
          Preview: {template.name}
        </h3>
        <span className="px-2 py-1 bg-gray-100 text-gray-600 text-xs rounded-full">
          {TemplateService.getTemplateTypeLabel(template.template_type)}
        </span>
      </div>
      
      <div className="flex items-center space-x-2">
        {/* Device Controls */}
        <div className="flex items-center border border-gray-200 rounded-lg overflow-hidden">
          <button
            onClick={() => setDevice('desktop')}
            className={`px-3 py-2 flex items-center space-x-1 transition-colors ${
              device === 'desktop' 
                ? 'bg-blue-600 text-white' 
                : 'bg-white text-gray-700 hover:bg-gray-50'
            }`}
            title="Desktop"
          >
            <Monitor className="w-4 h-4" />
          </button>
          <button
            onClick={() => setDevice('tablet')}
            className={`px-3 py-2 flex items-center space-x-1 transition-colors ${
              device === 'tablet' 
                ? 'bg-blue-600 text-white' 
                : 'bg-white text-gray-700 hover:bg-gray-50'
            }`}
            title="Tablet"
          >
            <Tablet className="w-4 h-4" />
          </button>
          <button
            onClick={() => setDevice('mobile')}
            className={`px-3 py-2 flex items-center space-x-1 transition-colors ${
              device === 'mobile' 
                ? 'bg-blue-600 text-white' 
                : 'bg-white text-gray-700 hover:bg-gray-50'
            }`}
            title="Mobile"
          >
            <Smartphone className="w-4 h-4" />
          </button>
        </div>

        {/* Action Controls */}
        <div className="flex items-center space-x-1">
          <button
            onClick={handleRefresh}
            className="p-2 text-gray-600 hover:text-blue-600 hover:bg-blue-50 rounded-lg transition-colors"
            title="Refrescar"
          >
            <RefreshCw className="w-4 h-4" />
          </button>
          
          <button
            onClick={handleExport}
            className="p-2 text-gray-600 hover:text-green-600 hover:bg-green-50 rounded-lg transition-colors"
            title="Exportar HTML"
          >
            <Download className="w-4 h-4" />
          </button>
          
          <button
            onClick={toggleFullscreen}
            className="p-2 text-gray-600 hover:text-purple-600 hover:bg-purple-50 rounded-lg transition-colors"
            title={isFullscreen ? "Salir de pantalla completa" : "Pantalla completa"}
          >
            {isFullscreen ? <Minimize2 className="w-4 h-4" /> : <Maximize2 className="w-4 h-4" />}
          </button>
        </div>
      </div>
    </div>
  )

  if (isFullscreen) {
    return (
      <div className="fixed inset-0 z-50 bg-white">
        {renderControls()}
        <div className="h-full overflow-auto p-4">
          {renderPreview()}
        </div>
      </div>
    )
  }

  return (
    <div className={`bg-white rounded-lg shadow-sm border border-gray-200 ${className}`}>
      {renderControls()}
      <div className="p-4">
        {renderPreview()}
      </div>
    </div>
  )
}

export default TemplatePreview
