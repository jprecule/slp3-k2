import React, { useState, useEffect } from 'react'

interface CompanyFormProps {
  company?: any
  onSuccess: () => void
  onCancel: () => void
  readOnly?: boolean
}

export const CompanyForm: React.FC<CompanyFormProps> = ({
  company,
  onSuccess,
  onCancel,
  readOnly = false
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)

  const generateSlug = (name: string) => {
    return name
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '') // Remove accents
      .replace(/[^a-z0-9\s-]/g, '') // Remove special characters
      .replace(/\s+/g, '-') // Replace spaces with hyphens
      .replace(/-+/g, '-') // Replace multiple hyphens with single
      .trim()
  }

  const handleNameChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const name = e.target.value
    setFormData({...formData, name})
    
    // Auto-generate slug if it's empty or if we're creating a new company
    if (!company && (!formData.slug || formData.slug === '')) {
      const slug = generateSlug(name)
      setFormData(prev => ({...prev, name, slug}))
    }
  }

  useEffect(() => {
    if (company) {
      setFormData(company)
    }
  }, [company])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = company 
        ? `http://localhost:8000/api/v1/companies/${company.id}`
        : `http://localhost:8000/api/v1/companies/`
      
      const method = company ? 'PUT' : 'POST'
      
      const response = await fetch(url, {
        method,
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify(formData),
      })

      if (response.ok) {
        onSuccess()
      } else {
        const error = await response.json()
        console.error('Error:', error)
        alert('Error al guardar')
      }
    } catch (error) {
      console.error('Error:', error)
      alert('Error al guardar')
    } finally {
      setLoading(false)
    }
  }

  return (
    <form onSubmit={readOnly ? (e) => e.preventDefault() : handleSubmit} className="space-y-4">
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Nombre de la Empresa *
          </label>
          <input
            type="text"
            value={formData.name || ''}
            onChange={readOnly ? undefined : handleNameChange}
            className={`w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${readOnly ? 'bg-gray-50 cursor-not-allowed' : ''}`}
            required={!readOnly}
            maxLength={255}
            placeholder="Nombre de la empresa"
            readOnly={readOnly}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Slug (Identificador único) *
          </label>
          <div className="flex items-center space-x-2">
            <input
              type="text"
              value={formData.slug || ''}
              onChange={readOnly ? undefined : (e) => setFormData({...formData, slug: e.target.value})}
              className={`flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${readOnly ? 'bg-gray-50 cursor-not-allowed' : ''}`}
              required={!readOnly}
              maxLength={100}
              placeholder="empresa-slug"
              readOnly={readOnly}
            />
            {!readOnly && (
              <button
                type="button"
                onClick={() => {
                  if (formData.name) {
                    const slug = generateSlug(formData.name)
                    setFormData({...formData, slug})
                  }
                }}
                className="px-3 py-2 text-sm text-blue-600 border border-blue-300 rounded-lg hover:bg-blue-50 transition-colors"
                title="Generar slug desde el nombre"
              >
                Generar
              </button>
            )}
          </div>
          <p className="text-xs text-gray-500 mt-1">
            El slug se genera automáticamente al escribir el nombre. Puedes editarlo manualmente.
          </p>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Estado *
          </label>
          <select
            value={formData.status || ''}
            onChange={readOnly ? undefined : (e) => setFormData({...formData, status: e.target.value})}
            className={`w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${readOnly ? 'bg-gray-50 cursor-not-allowed' : ''}`}
            required={!readOnly}
            disabled={readOnly}
          >
            <option value="">Seleccionar estado...</option>
            <option value="active">Activa</option>
            <option value="inactive">Inactiva</option>
            <option value="suspended">Suspendida</option>
            <option value="pending">Pendiente</option>
            <option value="deleted">Eliminada</option>
          </select>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Cuota de Almacenamiento (GB)
          </label>
          <div className="flex items-center space-x-2">
            <input
              type="number"
              value={formData.storage_quota ? Math.round(formData.storage_quota / (1024 * 1024 * 1024)) : 2}
              onChange={readOnly ? undefined : (e) => {
                const gb = parseInt(e.target.value) || 2
                setFormData({...formData, storage_quota: gb * 1024 * 1024 * 1024})
              }}
              className={`flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent ${readOnly ? 'bg-gray-50 cursor-not-allowed' : ''}`}
              min="1"
              max="100"
              placeholder="2"
              readOnly={readOnly}
            />
            <span className="text-sm text-gray-500">GB</span>
          </div>
          <p className="text-xs text-gray-500 mt-1">
            Límite de almacenamiento para archivos de la empresa (1-100 GB)
          </p>
        </div>

      {!readOnly && (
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
            disabled={loading}
            className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50"
          >
            {loading ? 'Guardando...' : (company ? 'Actualizar' : 'Crear')}
          </button>
        </div>
      )}
      
      {readOnly && (
        <div className="flex justify-end space-x-3 pt-4">
          <button
            type="button"
            onClick={onCancel}
            className="px-4 py-2 text-gray-600 border border-gray-300 rounded-lg hover:bg-gray-50"
          >
            Cerrar
          </button>
        </div>
      )}
    </form>
  )
}

export default CompanyForm