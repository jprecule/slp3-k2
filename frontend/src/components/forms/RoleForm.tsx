import React, { useState, useEffect } from 'react'

interface RoleFormProps {
  role?: any
  onSuccess: () => void
  onCancel: () => void
}

export const RoleForm: React.FC<RoleFormProps> = ({
  role,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)
  const [companies, setCompanies] = useState<any[]>([])
  const [loadingData, setLoadingData] = useState(true)

  useEffect(() => {
    if (role) {
      setFormData(role)
    }
  }, [role])

  useEffect(() => {
    const loadData = async () => {
      try {
        const token = localStorage.getItem('auth_token')
        
        const companiesRes = await fetch('http://localhost:8000/api/v1/companies/', {
          headers: { 'Authorization': `Bearer ${token}` }
        })

        if (companiesRes.ok) {
          const companiesData = await companiesRes.json()
          setCompanies(companiesData)
        }
      } catch (error) {
        console.error('Error loading companies:', error)
      } finally {
        setLoadingData(false)
      }
    }

    loadData()
  }, [])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      const url = role 
        ? `http://localhost:8000/api/v1/roles/${role.id}`
        : `http://localhost:8000/api/v1/roles/`
      
      const method = role ? 'PUT' : 'POST'
      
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
      {loadingData && (
        <div className="text-center py-4">
          <div className="text-sm text-gray-500">Cargando empresas...</div>
        </div>
      )}
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Empresa *
          </label>
          <select
            value={formData.company_id || ''}
            onChange={(e) => setFormData({...formData, company_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            disabled={loadingData}
          >
            <option value="">Seleccionar empresa...</option>
            {companies.map((company) => (
              <option key={company.id} value={company.id}>
                {company.name} ({company.slug})
              </option>
            ))}
          </select>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Clave del Rol *
          </label>
          <input
            type="text"
            value={formData.key || ''}
            onChange={(e) => setFormData({...formData, key: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={50}
            placeholder="admin, user, manager"
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Nombre del Rol *
          </label>
          <input
            type="text"
            value={formData.name || ''}
            onChange={(e) => setFormData({...formData, name: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={100}
            placeholder="Administrador, Usuario, Manager"
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Descripción
          </label>
          <textarea
            value={formData.description || ''}
            onChange={(e) => setFormData({...formData, description: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            rows={4}
            placeholder="Descripción del rol y sus permisos..."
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
          {loading ? 'Guardando...' : (role ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default RoleForm