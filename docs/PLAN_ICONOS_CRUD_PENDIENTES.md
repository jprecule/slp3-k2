# Script para implementar iconos CRUD en páginas pendientes

## Páginas que necesitan implementación de iconos CRUD:

### ✅ Ya implementadas correctamente:
- CampaignsPage (✅)
- AssetsPage (✅) 
- LeadsPage (✅)
- LandingPublishHistoryPage (✅)
- CompaniesPage (✅)
- UsersPage (✅)
- RolesPage (✅ - recién corregida)
- LandingsPage (✅ - usa ActionIcons)
- TemplatesPage (✅ - recién corregida)
- CampaignLandingPage (✅ - recién creada)
- TemplateVariablePage (✅ - recién creada)

### ⚠️ Pendientes de implementar:
- LandingAssetPage
- LandingFieldPage  
- LeadEventPage
- ConsentPage
- CaptchaLogPage
- EmailQueuePage
- EmailSendPage
- EmailAttachmentPage
- EmailSettingsPage
- AuditLogPage
- LandingVisitsPage
- LandingPreviewCachePage
- MetricsDailyPage
- ExportJobPage

## Patrón estándar a implementar:

```typescript
// Imports necesarios
import { Eye, Edit, Trash2, Plus, Search, Filter } from 'lucide-react'

// En la tabla, columna de acciones:
<td className="px-6 py-4">
  <div className="flex items-center space-x-2">
    <button
      onClick={() => navigate(`/entity/${entity.id}`)}
      className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors"
      title="Ver detalles"
    >
      <Eye className="w-4 h-4" />
    </button>
    <button
      onClick={() => navigate(`/entity/${entity.id}/edit`)}
      className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors"
      title="Editar"
    >
      <Edit className="w-4 h-4" />
    </button>
    <button
      onClick={() => handleDelete(entity.id)}
      className="p-2 text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors"
      title="Eliminar"
    >
      <Trash2 className="w-4 h-4" />
    </button>
  </div>
</td>
```

## Funciones necesarias:

```typescript
const handleDelete = async (entityId: string) => {
  if (window.confirm('¿Estás seguro de que quieres eliminar este elemento?')) {
    try {
      const token = localStorage.getItem('auth_token')
      const response = await fetch(`http://localhost:8000/api/v1/entities/${entityId}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      })

      if (response.ok) {
        setEntities(entities.filter(entity => entity.id !== entityId))
      }
    } catch (error) {
      console.error('Error eliminando elemento:', error)
    }
  }
}
```
