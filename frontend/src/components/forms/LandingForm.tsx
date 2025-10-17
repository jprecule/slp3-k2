import React, { useState, useEffect } from 'react'

interface LandingFormProps {
  landing?: any
  onSuccess: () => void
  onCancel: () => void
}

export const LandingForm: React.FC<LandingFormProps> = ({
  landing,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (landing) {
      setFormData(landing)
    }
  }, [landing])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = landing 
        ? `http://localhost:8000/api/v1/landings/${landing.id}`
        : `http://localhost:8000/api/v1/landings/`
      
      const method = landing ? 'PUT' : 'POST'
      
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
    <form onSubmit={handleSubmit} className="space-y-4">
      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Nombre de la Landing Page *
        </label>
        <input
          type="text"
          value={formData.name || ''}
          onChange={(e) => setFormData({...formData, name: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
          maxLength={255}
          placeholder="Nombre de la landing page"
        />
      </div>
      
      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Slug (Identificador único) *
        </label>
        <input
          type="text"
          value={formData.slug || ''}
          onChange={(e) => setFormData({...formData, slug: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
          maxLength={100}
          placeholder="landing-slug"
        />
      </div>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          SEO Title *
        </label>
        <input
          type="text"
          value={formData.seo_title || ''}
          onChange={(e) => setFormData({...formData, seo_title: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
          maxLength={255}
          placeholder="Título SEO"
        />
      </div>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          SEO Description *
        </label>
        <textarea
          value={formData.seo_description || ''}
          onChange={(e) => setFormData({...formData, seo_description: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
          rows={3}
          maxLength={500}
          placeholder="Descripción SEO"
        />
      </div>
      
      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Estado *
        </label>
        <select
          value={formData.status || ''}
          onChange={(e) => setFormData({...formData, status: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
        >
          <option value="">Seleccionar estado...</option>
          <option value="draft">Borrador</option>
          <option value="active">Activa</option>
          <option value="inactive">Inactiva</option>
          <option value="archived">Archivada</option>
        </select>
      </div>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Dominio
        </label>
        <input
          type="text"
          value={formData.domain || ''}
          onChange={(e) => setFormData({...formData, domain: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          maxLength={255}
          placeholder="ejemplo.com"
        />
      </div>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Route Path *
        </label>
        <input
          type="text"
          value={formData.route_path || ''}
          onChange={(e) => setFormData({...formData, route_path: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
          maxLength={255}
          placeholder="/landing-path"
        />
      </div>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Page Title *
        </label>
        <input
          type="text"
          value={formData.page_title || ''}
          onChange={(e) => setFormData({...formData, page_title: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
          maxLength={255}
          placeholder="Título de la página"
        />
      </div>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Meta Description
        </label>
        <textarea
          value={formData.meta_description || ''}
          onChange={(e) => setFormData({...formData, meta_description: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          rows={3}
          maxLength={500}
          placeholder="Descripción meta"
        />
      </div>

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Content *
        </label>
        <textarea
          value={formData.content || ''}
          onChange={(e) => setFormData({...formData, content: e.target.value})}
          className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          required
          rows={6}
          placeholder="Contenido de la landing page"
        />
      </div>

      <div className="mb-4">
        <label className="flex items-center">
          <input
            type="checkbox"
            checked={formData.is_published || false}
            onChange={(e) => setFormData({...formData, is_published: e.target.checked})}
            className="mr-2"
          />
          <span className="text-sm font-medium text-gray-700">
            Publicada
          </span>
        </label>
      </div>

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
          {loading ? 'Guardando...' : (landing ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default LandingForm