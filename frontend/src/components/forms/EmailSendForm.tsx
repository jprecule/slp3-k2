import React, { useState, useEffect } from 'react'

interface EmailSendFormProps {
  emailsend?: any
  onSuccess: () => void
  onCancel: () => void
}

export const EmailSendForm: React.FC<EmailSendFormProps> = ({
  emailsend,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (emailsend) {
      setFormData(emailsend)
    }
  }, [emailsend])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = emailsend 
        ? `http://localhost:8000/emailsends/${emailsend.id}`
        : `http://localhost:8000/emailsends/`
      
      const method = emailsend ? 'PUT' : 'POST'
      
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
            Email Queue Id
            *
          </label>
          <input
            type="text"
            value={formData.email_queue_id || ''}
            onChange={(e) => setFormData({...formData, email_queue_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Lead Id
            *
          </label>
          <input
            type="text"
            value={formData.lead_id || ''}
            onChange={(e) => setFormData({...formData, lead_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Template Id
            *
          </label>
          <input
            type="text"
            value={formData.template_id || ''}
            onChange={(e) => setFormData({...formData, template_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Status
            *
          </label>
          <input
            type="text"
            value={formData.status || ''}
            onChange={(e) => setFormData({...formData, status: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Provider Msg Id
            
          </label>
          <input
            type="text"
            value={formData.provider_msg_id || ''}
            onChange={(e) => setFormData({...formData, provider_msg_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={255}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Sent At
            
          </label>
          <input
            type="datetime-local"
            value={formData.sent_at || ''}
            onChange={(e) => setFormData({...formData, sent_at: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Bounced At
            
          </label>
          <input
            type="datetime-local"
            value={formData.bounced_at || ''}
            onChange={(e) => setFormData({...formData, bounced_at: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Opened At
            
          </label>
          <input
            type="datetime-local"
            value={formData.opened_at || ''}
            onChange={(e) => setFormData({...formData, opened_at: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Clicked At
            
          </label>
          <input
            type="datetime-local"
            value={formData.clicked_at || ''}
            onChange={(e) => setFormData({...formData, clicked_at: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Error Message
            
          </label>
          <textarea
            value={formData.error_message || ''}
            onChange={(e) => setFormData({...formData, error_message: e.target.value})}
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
          {loading ? 'Guardando...' : (emailsend ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default EmailSendForm