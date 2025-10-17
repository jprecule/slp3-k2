import React, { useState, useEffect } from 'react'

interface CaptchaLogFormProps {
  captchalog?: any
  onSuccess: () => void
  onCancel: () => void
}

export const CaptchaLogForm: React.FC<CaptchaLogFormProps> = ({
  captchalog,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (captchalog) {
      setFormData(captchalog)
    }
  }, [captchalog])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = captchalog 
        ? `http://localhost:8000/captchalogs/${captchalog.id}`
        : `http://localhost:8000/captchalogs/`
      
      const method = captchalog ? 'PUT' : 'POST'
      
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
            Provider
            *
          </label>
          <input
            type="text"
            value={formData.provider || ''}
            onChange={(e) => setFormData({...formData, provider: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={50}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Score
            
          </label>
          <input
            type="number"
            value={formData.score || ''}
            onChange={(e) => setFormData({...formData, score: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Token Hash
            
          </label>
          <input
            type="text"
            value={formData.token_hash || ''}
            onChange={(e) => setFormData({...formData, token_hash: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={255}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Verified At
            
          </label>
          <input
            type="datetime-local"
            value={formData.verified_at || ''}
            onChange={(e) => setFormData({...formData, verified_at: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Ip Address
            
          </label>
          <input
            type="text"
            value={formData.ip_address || ''}
            onChange={(e) => setFormData({...formData, ip_address: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={45}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            User Agent
            
          </label>
          <textarea
            value={formData.user_agent || ''}
            onChange={(e) => setFormData({...formData, user_agent: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            rows={4}
            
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
          {loading ? 'Guardando...' : (captchalog ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default CaptchaLogForm