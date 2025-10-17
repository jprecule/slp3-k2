import React, { useState, useEffect } from 'react'

interface LeadFormProps {
  lead?: any
  onSuccess: () => void
  onCancel: () => void
}

export const LeadForm: React.FC<LeadFormProps> = ({
  lead,
  onSuccess,
  onCancel
}) => {
  const [formData, setFormData] = useState<any>({})
  const [loading, setLoading] = useState(false)
  const [companies, setCompanies] = useState<any[]>([])
  const [landings, setLandings] = useState<any[]>([])
  const [loadingData, setLoadingData] = useState(true)

  useEffect(() => {
    if (lead) {
      setFormData(lead)
    }
  }, [lead])

  useEffect(() => {
    const loadData = async () => {
      try {
        const token = localStorage.getItem('auth_token')
        
        const [companiesRes, landingsRes] = await Promise.all([
          fetch('http://localhost:8000/api/v1/companies/', {
            headers: { 'Authorization': `Bearer ${token}` }
          }),
          fetch('http://localhost:8000/api/v1/landings/', {
            headers: { 'Authorization': `Bearer ${token}` }
          })
        ])

        if (companiesRes.ok) {
          const companiesData = await companiesRes.json()
          setCompanies(companiesData)
        }

        if (landingsRes.ok) {
          const landingsData = await landingsRes.json()
          setLandings(landingsData)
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
      const url = lead 
        ? `http://localhost:8000/api/v1/leads/${lead.id}`
        : `http://localhost:8000/api/v1/leads/`
      
      const method = lead ? 'PUT' : 'POST'
      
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
          <div className="text-sm text-gray-500">Cargando empresas y landing pages...</div>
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
            Landing Page *
          </label>
          <select
            value={formData.landing_id || ''}
            onChange={(e) => setFormData({...formData, landing_id: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            disabled={loadingData}
          >
            <option value="">Seleccionar landing page...</option>
            {landings.map((landing) => (
              <option key={landing.id} value={landing.id}>
                {landing.name} ({landing.slug})
              </option>
            ))}
          </select>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Email *
          </label>
          <input
            type="email"
            value={formData.email || ''}
            onChange={(e) => setFormData({...formData, email: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            required
            maxLength={255}
            placeholder="lead@ejemplo.com"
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
            <option value="new">Nuevo</option>
            <option value="contacted">Contactado</option>
            <option value="qualified">Calificado</option>
            <option value="converted">Convertido</option>
            <option value="lost">Perdido</option>
          </select>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Nombre
          </label>
          <input
            type="text"
            value={formData.first_name || ''}
            onChange={(e) => setFormData({...formData, first_name: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            maxLength={100}
            placeholder="Nombre"
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Apellido
          </label>
          <input
            type="text"
            value={formData.last_name || ''}
            onChange={(e) => setFormData({...formData, last_name: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            maxLength={100}
            placeholder="Apellido"
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Phone
            
          </label>
          <input
            type="text"
            value={formData.phone || ''}
            onChange={(e) => setFormData({...formData, phone: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={20}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Company Name
            
          </label>
          <input
            type="text"
            value={formData.company_name || ''}
            onChange={(e) => setFormData({...formData, company_name: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={255}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Job Title
            
          </label>
          <input
            type="text"
            value={formData.job_title || ''}
            onChange={(e) => setFormData({...formData, job_title: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Industry
            
          </label>
          <input
            type="text"
            value={formData.industry || ''}
            onChange={(e) => setFormData({...formData, industry: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Country
            
          </label>
          <input
            type="text"
            value={formData.country || ''}
            onChange={(e) => setFormData({...formData, country: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            City
            
          </label>
          <input
            type="text"
            value={formData.city || ''}
            onChange={(e) => setFormData({...formData, city: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Website
            
          </label>
          <input
            type="text"
            value={formData.website || ''}
            onChange={(e) => setFormData({...formData, website: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={255}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Budget
            
          </label>
          <input
            type="text"
            value={formData.budget || ''}
            onChange={(e) => setFormData({...formData, budget: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={50}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Message
            
          </label>
          <textarea
            value={formData.message || ''}
            onChange={(e) => setFormData({...formData, message: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            rows={4}
            
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Newsletter Opt In
            
          </label>
          <label className="flex items-center">
            <input
              type="checkbox"
              checked={formData.newsletter_opt_in || false}
              onChange={(e) => setFormData({...formData, newsletter_opt_in: e.target.checked})}
              className="mr-2"
            />
            <span className="text-sm font-medium text-gray-700">
              Newsletter Opt In
            </span>
          </label>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Marketing Opt In
            
          </label>
          <label className="flex items-center">
            <input
              type="checkbox"
              checked={formData.marketing_opt_in || false}
              onChange={(e) => setFormData({...formData, marketing_opt_in: e.target.checked})}
              className="mr-2"
            />
            <span className="text-sm font-medium text-gray-700">
              Marketing Opt In
            </span>
          </label>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Privacy Policy Accepted
            
          </label>
          <label className="flex items-center">
            <input
              type="checkbox"
              checked={formData.privacy_policy_accepted || false}
              onChange={(e) => setFormData({...formData, privacy_policy_accepted: e.target.checked})}
              className="mr-2"
            />
            <span className="text-sm font-medium text-gray-700">
              Privacy Policy Accepted
            </span>
          </label>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Terms Accepted
            
          </label>
          <label className="flex items-center">
            <input
              type="checkbox"
              checked={formData.terms_accepted || false}
              onChange={(e) => setFormData({...formData, terms_accepted: e.target.checked})}
              className="mr-2"
            />
            <span className="text-sm font-medium text-gray-700">
              Terms Accepted
            </span>
          </label>
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Custom Fields
            
          </label>
          <input
            type="text"
            value={formData.custom_fields || ''}
            onChange={(e) => setFormData({...formData, custom_fields: e.target.value})}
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
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Utm Source
            
          </label>
          <input
            type="text"
            value={formData.utm_source || ''}
            onChange={(e) => setFormData({...formData, utm_source: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Utm Medium
            
          </label>
          <input
            type="text"
            value={formData.utm_medium || ''}
            onChange={(e) => setFormData({...formData, utm_medium: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Utm Campaign
            
          </label>
          <input
            type="text"
            value={formData.utm_campaign || ''}
            onChange={(e) => setFormData({...formData, utm_campaign: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Utm Term
            
          </label>
          <input
            type="text"
            value={formData.utm_term || ''}
            onChange={(e) => setFormData({...formData, utm_term: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Utm Content
            
          </label>
          <input
            type="text"
            value={formData.utm_content || ''}
            onChange={(e) => setFormData({...formData, utm_content: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Referrer Url
            
          </label>
          <input
            type="text"
            value={formData.referrer_url || ''}
            onChange={(e) => setFormData({...formData, referrer_url: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={500}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Landing Page Url
            
          </label>
          <input
            type="text"
            value={formData.landing_page_url || ''}
            onChange={(e) => setFormData({...formData, landing_page_url: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={500}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Device Type
            
          </label>
          <input
            type="text"
            value={formData.device_type || ''}
            onChange={(e) => setFormData({...formData, device_type: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={50}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Browser
            
          </label>
          <input
            type="text"
            value={formData.browser || ''}
            onChange={(e) => setFormData({...formData, browser: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Operating System
            
          </label>
          <input
            type="text"
            value={formData.operating_system || ''}
            onChange={(e) => setFormData({...formData, operating_system: e.target.value})}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            
            maxLength={100}
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Submitted At
            *
          </label>
          <input
            type="datetime-local"
            value={formData.submitted_at || ''}
            onChange={(e) => setFormData({...formData, submitted_at: e.target.value})}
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
          {loading ? 'Guardando...' : (lead ? 'Actualizar' : 'Crear')}
        </button>
      </div>
    </form>
  )
}

export default LeadForm