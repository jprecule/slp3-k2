import React, { useState, useEffect } from 'react'

interface ConsentFormProps {
  consent?: any
  onSuccess: () => void
  onCancel: () => void
}

export const ConsentForm: React.FC<ConsentFormProps> = ({
  consent,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (consent) {
      setFormData(consent)
    }
  }, [consent])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = consent 
        ? `http://localhost:8000/consents/${consent.id}`
        : `http://localhost:8000/consents/`
      
      const method = consent ? 'PUT' : 'POST'
      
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
            Company Id
            *
          </label>
          <input
            type="text"
            value={formData.company_id || ''}
            onChange={(e) => setFormData({...formData, company_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Lead Id
            
          </label>
          <input
            type="text"
            value={formData.lead_id || ''}
            onChange={(e) => setFormData({...formData, lead_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Consent Type
            *
          </label>
          <input
            type="text"
            value={formData.consent_type || ''}
            onChange={(e) => setFormData({...formData, consent_type: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={50}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Granted
            *
          </label>
          <label className="flex items-center">
            <input
              type="checkbox"
              checked={formData.granted || false}
              onChange={(e) => setFormData({...formData, granted: e.target.checked})}
              className="mr-2"
            />
            <span className="text-sm font-medium text-gray-700">
              Granted
            </span>
          </label>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Granted At
            
          </label>
          <input
            type="datetime-local"
            value={formData.granted_at || ''}
            onChange={(e) => setFormData({...formData, granted_at: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Source
            
          </label>
          <input
            type="text"
            value={formData.source || ''}
            onChange={(e) => setFormData({...formData, source: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Evidence
            
          </label>
          <input
            type="text"
            value={formData.evidence || ''}
            onChange={(e) => setFormData({...formData, evidence: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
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
          {loading ? 'Guardando...' : (consent ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default ConsentForm