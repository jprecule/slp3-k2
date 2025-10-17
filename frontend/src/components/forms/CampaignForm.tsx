import React, { useState, useEffect } from 'react'
import LandingAssociationModal from '../modals/LandingAssociationModal'

interface CampaignFormProps {
  campaign?: any
  onSuccess: () => void
  onCancel: () => void
}

export const CampaignForm: React.FC<CampaignFormProps> = ({
  campaign,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)
  const [companies, setCompanies] = useState<any[]>([])
  const [loadingData, setLoadingData] = useState(true)
  const [showLandingModal, setShowLandingModal] = useState(false)

  useEffect(() => {
    if (campaign) {
      setFormData(campaign)
    }
  }, [campaign])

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
        console.error('Error loading data:', error)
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
      const url = campaign 
        ? `http://localhost:8000/api/v1/campaigns/${campaign.id}`
        : `http://localhost:8000/api/v1/campaigns/`
      
      const method = campaign ? 'PUT' : 'POST'
      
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

  const handleLandingModalSuccess = () => {
    setShowLandingModal(false)
    onSuccess() // Refrescar la lista de campañas
  }

  return (
    <>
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
            Nombre de la Campaña *
          </label>
          <input
            type="text"
            value={formData.name || ''}
            onChange={(e) => setFormData({...formData, name: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={255}
            placeholder="Nombre de la campaña"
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
            placeholder="campaña-slug"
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
            <option value="paused">Pausada</option>
            <option value="completed">Completada</option>
            <option value="cancelled">Cancelada</option>
          </select>
        </div>
        
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Fecha de Inicio
          </label>
          <input
            type="datetime-local"
            value={formData.starts_on || ''}
            onChange={(e) => setFormData({...formData, starts_on: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>
        
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Fecha de Fin
          </label>
          <input
            type="datetime-local"
            value={formData.ends_on || ''}
            onChange={(e) => setFormData({...formData, ends_on: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>
        
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Metadatos (JSON)
          </label>
          <textarea
            value={formData.metadata || ''}
            onChange={(e) => setFormData({...formData, metadata: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            rows={4}
            placeholder='{"key": "value"}'
          />
        </div>

        {/* Botón para gestionar Landing Pages - solo para campañas existentes */}
        {campaign && (
          <div className="mb-4">
            <button
              type="button"
              onClick={() => setShowLandingModal(true)}
              className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 flex items-center space-x-2"
            >
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
              </svg>
              <span>Gestionar Landing Pages</span>
            </button>
            <p className="text-xs text-gray-500 mt-1">
              Asocia landing pages a esta campaña
            </p>
          </div>
        )}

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
            {loading ? 'Guardando...' : (campaign ? 'Actualizar' : 'Crear')}
          </button>
        </div>
      </form>

      {/* Modal para gestionar Landing Pages */}
      {showLandingModal && campaign && (
        <LandingAssociationModal
          campaignId={campaign.id}
          onSuccess={handleLandingModalSuccess}
          onCancel={() => setShowLandingModal(false)}
        />
      )}
    </>
  )
}

export default CampaignForm