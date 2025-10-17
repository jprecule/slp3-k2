import React, { useState, useEffect } from 'react'

interface ExportJobFormProps {
  exportjob?: any
  onSuccess: () => void
  onCancel: () => void
}

export const ExportJobForm: React.FC<ExportJobFormProps> = ({
  exportjob,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (exportjob) {
      setFormData(exportjob)
    }
  }, [exportjob])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = exportjob 
        ? `http://localhost:8000/exportjobs/${exportjob.id}`
        : `http://localhost:8000/exportjobs/`
      
      const method = exportjob ? 'PUT' : 'POST'
      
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
            Filters
            
          </label>
          <input
            type="text"
            value={formData.filters || ''}
            onChange={(e) => setFormData({...formData, filters: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            File Uri
            
          </label>
          <input
            type="text"
            value={formData.file_uri || ''}
            onChange={(e) => setFormData({...formData, file_uri: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={500}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Created By
            *
          </label>
          <input
            type="text"
            value={formData.created_by || ''}
            onChange={(e) => setFormData({...formData, created_by: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Finished At
            
          </label>
          <input
            type="datetime-local"
            value={formData.finished_at || ''}
            onChange={(e) => setFormData({...formData, finished_at: e.target.value})}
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
          {loading ? 'Guardando...' : (exportjob ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default ExportJobForm