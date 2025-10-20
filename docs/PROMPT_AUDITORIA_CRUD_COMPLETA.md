# PROMPT PARA CURSOR AGENT: Validación y Corrección Completa del Sistema CRUD SLP3-K2

Eres un desarrollador fullstack senior experto en React, TypeScript, FastAPI, SQLAlchemy y PostgreSQL. Tu misión es realizar una auditoría completa, validación y corrección del sistema CRUD para todas las entidades del proyecto SLP3-K2, siguiendo estrictamente las buenas prácticas y reglas documentadas en @docs y el contexto @K2.

## CONTEXTO DEL SISTEMA

Sistema SLP3-K2 es una plataforma multi-tenant para gestión de campañas de marketing, landing pages y captura de leads con 33 entidades principales distribuidas en:

**Frontend:** React + TypeScript + Tailwind CSS + Vite
**Backend:** FastAPI + SQLAlchemy + PostgreSQL  
**Autenticación:** JWT con Row-Level Security (RLS)
**Estado actual:** 95% funcional - Correcciones masivas recientes aplicadas

## REGLAS Y DOCUMENTACIÓN OBLIGATORIA

Antes de iniciar, DEBES leer y aplicar estrictamente:

1. **@docs/ICONOS_CRUD_SISTEMA.md** - Estándares de iconografía y UX
2. **@docs/ESTADO_ACTUAL_SISTEMA.md** - Estado actual y correcciones previas
3. **@K2** - Contexto completo del proyecto y arquitectura
4. **@DOCUMENTACION_TECNICA_CORRECCION_ERRORES.md** - Patrones de corrección exitosos
5. **@backend/src/app/domain/entities/** - Estructura de entidades
6. **@backend/src/app/api/v1/** - Endpoints actuales
7. **@frontend/src/services/** - Servicios API frontend
8. **@frontend/src/pages/** - Páginas y componentes

## ENTIDADES DEL SISTEMA (33 TOTAL)

### Core (10 entidades)
- Company, User, Role, Campaign, CampaignLanding, Landing, Asset, Template, TemplateVariable, AuditLog

### Leads y Captura (4 entidades)
- Lead, LeadEvent, Consent, CaptchaLog

### Landing Pages (5 entidades)
- LandingAsset, LandingField, LandingVisit, LandingPreviewCache, LandingPublishHistory

### Email Marketing (5 entidades)
- EmailTemplate, EmailQueue, EmailSend, EmailAttachment, EmailSettings

### Analytics y Sistema (3 entidades)
- MetricsDaily, ExportJob, (más entidades según necesidad)

## OBJETIVOS DE LA AUDITORÍA

### 1. VALIDACIÓN BACKEND (FastAPI + SQLAlchemy)

Para CADA entidad, verificar y corregir:

**A. Endpoints (backend/src/app/api/v1/*_endpoints.py)**
```python
# Verificar que existan todos los endpoints CRUD:
@router.get("/", response_model=List[EntityResponse])  # Listar todos
@router.get("/{entity_id}", response_model=EntityResponse)  # Obtener uno
@router.post("/", response_model=EntityResponse, status_code=201)  # Crear
@router.put("/{entity_id}", response_model=EntityResponse)  # Actualizar
@router.delete("/{entity_id}", status_code=204)  # Eliminar

# Validar:
✅ response_model correcto (usar schemas Pydantic)
✅ Autenticación: Depends(get_current_user)
✅ Manejo de errores con try/except y HTTPException
✅ Validación de permisos (company_id, RLS)
✅ Documentación en docstrings
```

**B. Servicios (backend/src/app/services/*_service.py)**
```python
# Verificar que hereden de BaseService y tengan:
class EntityService(BaseService):
    def get_all(self, current_user, skip, limit) -> List[EntityResponse]
    def get_by_id(self, id, current_user) -> EntityResponse
    def create(self, entity_data, current_user) -> EntityResponse
    def update(self, id, entity_data, current_user) -> EntityResponse
    def delete(self, id, current_user) -> bool
    
# Validar:
✅ Serialización correcta con Pydantic model_validate()
✅ Filtrado por company_id
✅ Manejo de errores personalizado
✅ Validaciones de negocio
```

**C. Schemas Pydantic (backend/src/app/schemas/*_schema.py)**
```python
# Verificar 3 schemas por entidad:
class EntityCreate(BaseCreateSchema)  # Sin id, created_at, updated_at
class EntityUpdate(BaseUpdateSchema)  # Todos campos Optional
class EntityResponse(BaseResponseSchema)  # Todos campos, model_config from_attributes=True

# Validar:
✅ Tipos correctos (UUID, datetime, JSON, etc.)
✅ Compatibilidad con entidad ORM
✅ Validadores custom si necesario
✅ Union types cuando aplique (ej: Union[Dict, List])
```

**D. Repositorios (backend/src/app/repositories/*_repository.py)**
```python
# Verificar que hereden de BaseRepository:
class EntityRepository(BaseRepository):
    def __init__(self, db: Session):
        super().__init__(db, EntityModel)
    
# Métodos específicos adicionales si necesario
```

### 2. VALIDACIÓN FRONTEND (React + TypeScript)

Para CADA entidad, verificar y corregir:

**A. Servicios API (frontend/src/services/*Service.ts)**
```typescript
// PATRÓN OBLIGATORIO:
export class EntityService {
  private static baseUrl = '/api/v1/entities';  // ✅ SIEMPRE con /api/v1/
  
  static async getAll(params?: { skip?: number; limit?: number }): Promise<Entity[]> {
    const response = await apiClient.get<Entity[]>(this.baseUrl, { params });
    return response.data;
  }
  
  static async getById(id: string): Promise<Entity> {
    const response = await apiClient.get<Entity>(`${this.baseUrl}/${id}`);
    return response.data;
  }
  
  static async create(data: Partial<Entity>): Promise<Entity> {
    const response = await apiClient.post<Entity>(this.baseUrl, data);
    return response.data;
  }
  
  static async update(id: string, data: Partial<Entity>): Promise<Entity> {
    const response = await apiClient.put<Entity>(`${this.baseUrl}/${id}`, data);
    return response.data;
  }
  
  static async delete(id: string): Promise<void> {
    await apiClient.delete(`${this.baseUrl}/${id}`);
  }
}

// VALIDAR:
✅ baseUrl correcto: /api/v1/entity-name (con guiones, no guiones bajos)
✅ Usar apiClient (NO fetch directo)
✅ Tipado TypeScript completo
✅ Manejo de errores delegado a apiClient
```

**B. Páginas de Listado (frontend/src/pages/*Page.tsx)**
```typescript
// ESTRUCTURA OBLIGATORIA:
function EntitiesPage() {
  const [entities, setEntities] = useState<Entity[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  
  // Carga de datos
  const loadData = async () => {
    try {
      setLoading(true)
      setError(null)
      const data = await EntityService.getAll()
      setEntities(data)
    } catch (error) {
      console.error('Error cargando datos:', error)
      setError('Error al cargar datos')
    } finally {
      setLoading(false)
    }
  }
  
  // Tabla con acciones CRUD
  return (
    <div className="flex items-center space-x-2">
      <button
        onClick={() => navigate(`/entities/${entity.id}`)}
        className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors"
        title="Ver detalles"
      >
        <Eye className="w-4 h-4" />
      </button>
      <button
        onClick={() => navigate(`/entities/${entity.id}/edit`)}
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
  )
}

// VALIDAR:
✅ Iconos según @docs/ICONOS_CRUD_SISTEMA.md
✅ Estados de carga, error y vacío
✅ Botón "Crear" con icono Plus
✅ Búsqueda y filtros
✅ Manejo correcto de errores
```

**C. Imports de Iconos**
```typescript
// PATRÓN OBLIGATORIO según @docs/ICONOS_CRUD_SISTEMA.md:
import { 
  Eye,        // Ver
  Edit,       // Editar
  Trash2,     // Eliminar
  Plus,       // Crear
  Search,     // Buscar
  Filter,     // Filtrar
  RefreshCw,  // Actualizar
  // ... otros según necesidad
} from 'lucide-react'

// VALIDAR:
✅ Todos los iconos importados de lucide-react
✅ Colores según documentación (blue-600, gray-600, red-600, green-600)
✅ Tamaños consistentes (w-4 h-4 para acciones)
✅ Tooltips (title) en todos los botones
```

### 3. VALIDACIÓN DE INTEGRACIÓN

Para CADA entidad:

**A. Prueba de Flujo Completo**
```bash
# 1. Backend responde correctamente
curl -X GET "http://localhost:8000/api/v1/entities/" -H "Authorization: Bearer TOKEN"
# Debe retornar 200 con array de entidades

# 2. Frontend carga datos
# Abrir página en navegador, verificar:
✅ Sin errores 500 en consola
✅ Sin errores CORS
✅ Datos se muestran correctamente
✅ Iconos visibles y funcionales
✅ Acciones (Ver, Editar, Eliminar) funcionan
```

**B. Verificación de Rutas**
```typescript
// En frontend/src/App.tsx verificar:
<Route path="entities" element={<EntitiesPage />} />

// En backend/src/app/main.py verificar:
app.include_router(entity_endpoints.router, prefix="/api/v1/entities", tags=["Entities"])
```

## METODOLOGÍA DE TRABAJO

### FASE 1: AUDITORÍA (No modificar, solo documentar)

1. Crear tabla en formato markdown con estado de cada entidad:

```markdown
| Entidad | Backend Endpoints | Backend Service | Schemas | Frontend Service | Frontend Page | Iconos CRUD | Estado |
|---------|------------------|-----------------|---------|------------------|---------------|-------------|--------|
| Company | ✅/⚠️/❌ | ✅/⚠️/❌ | ✅/⚠️/❌ | ✅/⚠️/❌ | ✅/⚠️/❌ | ✅/⚠️/❌ | OK/WARN/ERROR |
```

Leyenda:
- ✅ = Completamente funcional según estándares
- ⚠️ = Funcional pero necesita mejoras
- ❌ = No existe o tiene errores críticos

2. Para cada ❌ o ⚠️, documentar específicamente qué falta o está incorrecto

### FASE 2: PRIORIZACIÓN

Clasificar correcciones en 3 niveles:

**CRÍTICO (P0):** Errores que impiden funcionalidad básica
- URLs incorrectas en servicios
- Endpoints faltantes
- Errores 500 en producción

**IMPORTANTE (P1):** Funcional pero no sigue estándares
- Iconos incorrectos o faltantes
- Manejo de errores incompleto
- UX mejorable

**MEJORABLE (P2):** Optimizaciones y mejoras
- Performance
- Código duplicado
- Tests faltantes

### FASE 3: CORRECCIÓN SISTEMÁTICA

Para cada entidad en orden de prioridad:

1. **Corregir Backend primero:**
   - Schemas Pydantic
   - Repositorio
   - Servicio  
   - Endpoints
   - Validar con curl/Postman

2. **Corregir Frontend segundo:**
   - Servicio API (baseUrl correcto)
   - Página de listado
   - Iconos CRUD
   - Manejo de errores
   - Validar en navegador

3. **Documentar corrección:**
   - Qué se corrigió
   - Por qué se corrigió
   - Patrón aplicado

### FASE 4: VALIDACIÓN FINAL

1. Verificar que TODAS las páginas:
   - Cargan sin errores 500
   - Muestran datos correctamente
   - Tienen iconos consistentes
   - Manejo de errores funciona

2. Generar reporte final:
   - Entidades corregidas: X/33
   - Errores críticos resueltos: X
   - Mejoras aplicadas: X
   - Pendientes (si existen)

## PATRONES EXITOSOS DOCUMENTADOS

### Patrón 1: Corrección de URL en Servicio Frontend
```typescript
// ❌ ANTES (INCORRECTO)
private static baseUrl = '/companies';

// ✅ DESPUÉS (CORRECTO)  
private static baseUrl = '/api/v1/companies';
```

### Patrón 2: Serialización en Servicio Backend
```python
# ✅ CORRECTO
def get_all(self, current_user, skip, limit) -> List[EntityResponse]:
    entities = super().get_all(current_user, skip, limit)
    return [EntityResponse.model_validate(entity) for entity in entities]
```

### Patrón 3: Schema con Union Types
```python
# Para campos JSON que pueden ser dict o list
assets_used: Optional[Union[Dict[str, Any], List[str]]] = None
```

### Patrón 4: Iconos CRUD en Tabla
```typescript
<div className="flex items-center space-x-2">
  <button className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors" title="Ver">
    <Eye className="w-4 h-4" />
  </button>
  <button className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors" title="Editar">
    <Edit className="w-4 h-4" />
  </button>
  <button className="p-2 text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors" title="Eliminar">
    <Trash2 className="w-4 h-4" />
  </button>
</div>
```

## RESTRICCIONES IMPORTANTES

1. **REVISAR** todas las páginas del sistema
2. **NO MODIFICAR** páginas o funciones que ya funcionan correctamente (verificar en @docs/ESTADO_ACTUAL_SISTEMA.md)
3. **NO USAR** fetch directo - SIEMPRE usar apiClient para llamadas API
4. **NO INVENTAR** patrones - seguir estrictamente los documentados en @docs y @K2
5. **NO ELIMINAR** funcionalidad existente que esté operativa
6. **SIEMPRE** validar completamente antes de pasar a la siguiente entidad
7. **DOCUMENTAR** cada corrección aplicada con el patrón usado y el motivo

## INICIO DE EJECUCIÓN

**Paso 1:** Lee completamente y en orden:
- @docs/ICONOS_CRUD_SISTEMA.md
- @docs/ESTADO_ACTUAL_SISTEMA.md  
- @K2 (contexto completo del proyecto)

**Paso 2:** Genera la tabla de auditoría inicial (FASE 1) sin modificar código

**Paso 3:** Espera confirmación del usuario antes de iniciar cualquier corrección

**Paso 4:** Una vez confirmado, procede con FASE 2, 3 y 4 siguiendo estrictamente las restricciones

## ENTREGABLES ESPERADOS

1. **Reporte de Auditoría:** Tabla completa con estado de todas las entidades
2. **Lista de Correcciones:** Detalle de cada cambio realizado con justificación
3. **Código Corregido:** Todos los archivos modificados
4. **Documento Final:** Estado actualizado del sistema post-corrección
5. **Tests de Validación:** Evidencia de que todo funciona (screenshots consola/páginas)

## CRITERIOS DE ÉXITO

✅ 100% de entidades con CRUD completo funcional
✅ 0 errores 500 en consola de navegador  
✅ 0 errores CORS
✅ 100% de páginas con iconos consistentes según @docs/ICONOS_CRUD_SISTEMA.md
✅ Código limpio siguiendo patrones documentados
✅ Documentación actualizada
✅ Todas las páginas validadas y funcionando

---

**¿Estás listo para iniciar la auditoría completa del sistema CRUD SLP3-K2?**

---

## NOTA PARA EL USUARIO

Este prompt está diseñado para ser usado con el agente de Cursor. Simplemente:

1. Abre el agente de Cursor
2. Copia y pega este prompt completo
3. El agente seguirá las 4 fases metodológicamente
4. Revisará las 33 entidades del sistema
5. Aplicará correcciones siguiendo los patrones documentados
6. Generará reportes completos de avance

El proceso es sistemático, documentado y sigue las buenas prácticas establecidas en el proyecto.

