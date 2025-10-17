import React, { useState, useEffect } from 'react'

interface LandingFieldFormProps {
  landingfield?: any
  onSuccess: () => void
  onCancel: () => void
}

export const LandingFieldForm: React.FC<LandingFieldFormProps> = ({
  landingfield,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (landingfield) {
      setFormData(landingfield)
    }
  }, [landingfield])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = landingfield 
        ? `http://localhost:8000/landingfields/${landingfield.id}`
        : `http://localhost:8000/landingfields/`
      
      const method = landingfield ? 'PUT' : 'POST'
      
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
            Landing Id
            *
          </label>
          <input
            type="text"
            value={formData.landing_id || ''}
            onChange={(e) => setFormData({...formData, landing_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Field Name
            *
          </label>
          <input
            type="text"
            value={formData.field_name || ''}
            onChange={(e) => setFormData({...formData, field_name: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Field Type
            *
          </label>
          <input
            type="text"
            value={formData.field_type || ''}
            onChange={(e) => setFormData({...formData, field_type: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={50}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Label
            *
          </label>
          <input
            type="text"
            value={formData.label || ''}
            onChange={(e) => setFormData({...formData, label: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={255}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Is Required
            *
          </label>
          <label className="flex items-center">
            <input
              type="checkbox"
              checked={formData.is_required || false}
              onChange={(e) => setFormData({...formData, is_required: e.target.checked})}
              className="mr-2"
            />
            <span className="text-sm font-medium text-gray-700">
              Is Required
            </span>
          </label>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Default Value
            
          </label>
          <input
            type="text"
            value={formData.default_value || ''}
            onChange={(e) => setFormData({...formData, default_value: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={500}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Help Text
            
          </label>
          <textarea
            value={formData.help_text || ''}
            onChange={(e) => setFormData({...formData, help_text: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            rows={4}
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Position
            *
          </label>
          <input
            type="number"
            value={formData.position || ''}
            onChange={(e) => setFormData({...formData, position: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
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
          {loading ? 'Guardando...' : (landingfield ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default LandingFieldForm