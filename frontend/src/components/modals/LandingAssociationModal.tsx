import React, { useState, useEffect } from 'react'

interface LandingAssociationModalProps {
  campaignId: string
  onSuccess: () => void
  onCancel: () => void
}

export const LandingAssociationModal: React.FC<LandingAssociationModalProps> = ({
  campaignId,
  onSuccess,
  onCancel
}) => {
  const [availableLandings, setAvailableLandings] = useState<any[]>([])
  const [selectedLandings, setSelectedLandings] = useState<string[]>([])
  const [loading, setLoading] = useState(false)
  const [loadingData, setLoadingData] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState('')

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const token = localStorage.getItem('auth_token')
      
      // Cargar landings disponibles
      const landingsRes = await fetch('http://localhost:8000/api/v1/landings/', {
        headers: { 'Authorization': `Bearer ${token}` }
      })

      if (landingsRes.ok) {
        const landingsData = await landingsRes.json()
        setAvailableLandings(landingsData)
      }

      // Cargar landings ya asociadas a la campaña
      const campaignLandingsRes = await fetch(`http://localhost:8000/api/v1/campaigns/${campaignId}/landings/`, {
        headers: { 'Authorization': `Bearer ${token}` }
      })

      if (campaignLandingsRes.ok) {
        const campaignLandingsData = await campaignLandingsRes.json()
        setSelectedLandings(campaignLandingsData.map((landing: any) => landing.id))
      }
    } catch (error) {
      console.error('Error loading data:', error)
    } finally {
      setLoadingData(false)
    }
  }

  const handleLandingToggle = (landingId: string) => {
    setSelectedLandings(prev => 
      prev.includes(landingId) 
        ? prev.filter(id => id !== landingId)
        : [...prev, landingId]
    )
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)

    try {
      const token = localStorage.getItem('auth_token')
      
      const response = await fetch(`http://localhost:8000/api/v1/campaigns/${campaignId}/landings/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify(selectedLandings),
      })

      if (response.ok) {
        onSuccess()
      } else {
        const error = await response.json()
        console.error('Error:', error)
        alert('Error al guardar asociaciones')
      }
    } catch (error) {
      console.error('Error:', error)
      alert('Error al guardar asociaciones')
    } finally {
      setLoading(false)
    }
  }

  const filteredLandings = availableLandings.filter(landing => {
    const matchesSearch = landing.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         landing.slug.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesStatus = !statusFilter || landing.status === statusFilter
    return matchesSearch && matchesStatus
  })

  if (loadingData) {
    return (
      <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
        <div className="bg-white rounded-lg p-6 max-w-md w-full mx-4">
          <div className="text-center">
            <div className="text-sm text-gray-500">Cargando landings...</div>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg p-6 max-w-4xl w-full mx-4 max-h-[80vh] overflow-hidden flex flex-col">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-xl font-semibold text-gray-900">
            Gestionar Landing Pages
          </h2>
          <button
            onClick={onCancel}
            className="text-gray-400 hover:text-gray-600"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <form onSubmit={handleSubmit} className="flex flex-col flex-1">
          {/* Filtros */}
          <div className="mb-4 space-y-3">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Buscar Landing Pages
              </label>
              <input
                type="text"
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                placeholder="Buscar por nombre o slug..."
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Filtrar por Estado
              </label>
              <select
                value={statusFilter}
                onChange={(e) => setStatusFilter(e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Todos los estados</option>
                <option value="draft">Borrador</option>
                <option value="active">Activa</option>
                <option value="inactive">Inactiva</option>
                <option value="archived">Archivada</option>
              </select>
            </div>
          </div>

          {/* Lista de Landings */}
          <div className="flex-1 overflow-y-auto mb-4">
            <div className="space-y-2">
              {filteredLandings.length === 0 ? (
                <div className="text-center py-8 text-gray-500">
                  No se encontraron landing pages
                </div>
              ) : (
                filteredLandings.map((landing) => (
                  <div
                    key={landing.id}
                    className={`p-3 border rounded-lg cursor-pointer transition-colors ${
                      selectedLandings.includes(landing.id)
                        ? 'border-blue-500 bg-blue-50'
                        : 'border-gray-200 hover:border-gray-300'
                    }`}
                    onClick={() => handleLandingToggle(landing.id)}
                  >
                    <div className="flex items-center justify-between">
                      <div className="flex items-center">
                        <input
                          type="checkbox"
                          checked={selectedLandings.includes(landing.id)}
                          onChange={() => handleLandingToggle(landing.id)}
                          className="mr-3"
                        />
                        <div>
                          <div className="font-medium text-gray-900">
                            {landing.name}
                          </div>
                          <div className="text-sm text-gray-500">
                            Slug: {landing.slug} | Estado: {landing.status}
                          </div>
                          {landing.domain && (
                            <div className="text-sm text-gray-500">
                              Dominio: {landing.domain}
                            </div>
                          )}
                        </div>
                      </div>
                      <div className={`px-2 py-1 rounded-full text-xs font-medium ${
                        landing.status === 'active' ? 'bg-green-100 text-green-800' :
                        landing.status === 'draft' ? 'bg-yellow-100 text-yellow-800' :
                        landing.status === 'inactive' ? 'bg-red-100 text-red-800' :
                        'bg-gray-100 text-gray-800'
                      }`}>
                        {landing.status}
                      </div>
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>

          {/* Resumen */}
          <div className="mb-4 p-3 bg-gray-50 rounded-lg">
            <div className="text-sm text-gray-600">
              <strong>{selectedLandings.length}</strong> landing page(s) seleccionada(s) de <strong>{filteredLandings.length}</strong> disponibles
            </div>
          </div>

          {/* Botones */}
          <div className="flex justify-end space-x-3">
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
              {loading ? 'Guardando...' : 'Guardar Asociaciones'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default LandingAssociationModal
