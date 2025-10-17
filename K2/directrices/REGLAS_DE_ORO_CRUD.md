# 🏆 11 REGLAS DE ORO - DESARROLLO CRUD SLP3

> **Directrices esenciales** derivadas de la experiencia real en el desarrollo del sistema SLP3.
> Estas reglas previenen los errores más comunes y aseguran la calidad del código.

---

## 📋 Índice
1. [Rutas y URLs](#1-rutas-y-urls)
2. [Imports en Backend](#2-imports-en-backend)
3. [Estructura de Respuestas API](#3-estructura-de-respuestas-api)
4. [Exportaciones de Componentes](#4-exportaciones-de-componentes)
5. [Variables de Entorno](#5-variables-de-entorno)
6. [Arquitectura de Capas](#6-arquitectura-de-capas)
7. [useEffect y Dependencias](#7-useeffect-y-dependencias)
8. [Validaciones](#8-validaciones)
9. [Cache y Troubleshooting](#9-cache-y-troubleshooting)
10. [Documentación](#10-documentación)
11. [Una Sola Fuente de Verdad](#11-una-sola-fuente-de-verdad) ⭐ **NUEVO**

---

## 1️⃣ Rutas y URLs

### ⚠️ NUNCA duplicar `/api/v1` en las rutas de servicios

**❌ INCORRECTO:**
```typescript
// web/src/services/roles.ts
private baseUrl = '/api/v1/roles'  // ❌ DUPLICA /api/v1
```

**✅ CORRECTO:**
```typescript
// web/src/services/roles.ts
private baseUrl = '/roles'  // ✅ Ruta relativa
```

**Razón:**
- `VITE_API_URL` en `.env` ya incluye `http://localhost:8000/api/v1`
- El `apiWrapper` agrega automáticamente este prefijo
- Duplicarlo resulta en: `/api/v1/api/v1/roles/` → 404 Error

**Verificación:**
```bash
# Comprobar la variable de entorno
grep VITE_API_URL /home/jpri/dev/SLP3/.env
# Debe mostrar: VITE_API_URL=http://localhost:8000/api/v1
```

---

## 2️⃣ Imports en Backend

### ✅ Usar SIEMPRE imports ABSOLUTOS en el backend Python

**❌ INCORRECTO:**
```python
# backend/src/app/api/v1/user_assignments/endpoints.py
from ...core.dependencies import get_current_user  # ❌ Import relativo
from ....models.user_company_role import UserCompanyRole
```

**✅ CORRECTO:**
```python
# backend/src/app/api/v1/user_assignments/endpoints.py
from app.core.dependencies import get_current_user  # ✅ Import absoluto
from app.models.user_company_role import UserCompanyRole
```

**Razón:**
- Los imports relativos causan `ModuleNotFoundError`
- La estructura de paquetes de Python requiere paths absolutos
- El backend está configurado con `PYTHONPATH` que incluye `/app/src`

**Verificación:**
```bash
# Buscar imports relativos problemáticos
grep -r "from \.\.\." backend/src/app/api/
```

---

## 3️⃣ Estructura de Respuestas API

### ✅ Mantener consistencia entre Backend y Frontend

**Backend retorna datos directamente:**
```python
# backend/src/app/api/v1/roles/endpoints.py
@router.get("/", response_model=list[Role])
async def get_roles():
    return roles  # ✅ Retorna lista directamente
```

**Frontend consume datos directamente:**
```typescript
// web/src/services/roles.ts
async getRoles(): Promise<RoleListResponse> {
  const response = await this.api.get<RoleListResponse>(`${this.baseUrl}/`)
  return response  // ✅ Retorna respuesta directa, no response.data
}
```

**❌ INCORRECTO:**
```typescript
// ❌ NO usar *WithMeta cuando el backend no envuelve la respuesta
const response = await this.api.getWithMeta<RoleListResponse>(...)
return response.data  // ❌ Falla: response.data es undefined
```

**Razón:**
- El backend de SLP3 NO envuelve respuestas en `{data: {...}}`
- Usar `.getWithMeta()` asume estructura `ApiResponse<T>` que no existe
- Causa errores: "can't access property 'roles', response is undefined"

---

## 4️⃣ Exportaciones de Componentes

### ✅ TODAS las páginas deben tener exportación por defecto

**✅ CORRECTO:**
```typescript
// web/src/pages/campaigns/CampaignFieldsPage.tsx
export const CampaignFieldsPage: React.FC = () => {
  // ... componente
};

export default CampaignFieldsPage;  // ✅ Exportación por defecto
```

**❌ INCORRECTO:**
```typescript
// ❌ Solo exportación nombrada
export const CampaignFieldsPage: React.FC = () => {
  // ...
};
// ❌ Falta: export default CampaignFieldsPage;
```

**Razón:**
- React Router usa imports por defecto: `import Page from './Page'`
- Sin exportación por defecto: `doesn't provide an export named: 'default'`
- Resulta en página en blanco

**Verificación:**
```bash
# Buscar páginas sin export default
grep -L "export default" web/src/pages/**/*.tsx
```

---

## 5️⃣ Variables de Entorno

### ✅ Reiniciar contenedor frontend tras cambios en `.env`

**Proceso correcto:**
```bash
# 1. Editar .env
nano /home/jpri/dev/SLP3/.env

# 2. Detener frontend
docker-compose stop frontend

# 3. Eliminar contenedor (para forzar rebuild)
docker-compose rm -f frontend

# 4. Levantar frontend
docker-compose up -d frontend

# 5. Verificar logs
docker-compose logs frontend --tail=20 -f
```

**Razón:**
- Las variables `VITE_*` se embeben en tiempo de BUILD, no de ejecución
- Docker Compose puede cachear el contenedor anterior
- Sin rebuild, los cambios no se aplican

**Variables críticas:**
```bash
VITE_API_URL=http://localhost:8000/api/v1  # ⚠️ Requiere rebuild si cambia
```

---

## 6️⃣ Arquitectura de Capas

### ✅ Seguir SIEMPRE el patrón de 4 capas

```
┌─────────────────────────────────────────┐
│  1. PÁGINA (Page Component)             │
│  - Orquestación                         │
│  - Layout                               │
│  - Lógica de negocio de UI              │
│  Ejemplo: RolesPageEnhanced.tsx         │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│  2. TABLA (Table Component)             │
│  - Renderizado de datos                 │
│  - Interacciones (botones, filtros)     │
│  - Modales                              │
│  Ejemplo: RolesTableEnhanced.tsx        │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│  3. STORE (Zustand State)               │
│  - Estado global                        │
│  - Lógica de negocio                    │
│  - Manejo de errores                    │
│  Ejemplo: roles.ts (state/)             │
└─────────────────┬───────────────────────┘
                  │
┌─────────────────▼───────────────────────┐
│  4. SERVICE (API Service)               │
│  - Llamadas HTTP                        │
│  - Transformación de datos              │
│  - Manejo de responses                  │
│  Ejemplo: roles.ts (services/)          │
└─────────────────────────────────────────┘
```

**Responsabilidades:**
- **Página**: Orquesta componentes, maneja layout
- **Tabla**: Presenta datos, captura interacciones
- **Store**: Mantiene estado, ejecuta lógica de negocio
- **Service**: Comunica con API, transforma datos

**❌ Anti-patrón:**
- Llamar API directamente desde componentes
- Mezclar lógica de negocio en la tabla
- Duplicar estado entre componentes

---

## 7️⃣ useEffect y Dependencias

### ⚠️ Evitar dependencias circulares en `useEffect`

**❌ INCORRECTO:**
```typescript
const { fetchRoles, notify } = useRolesStore()

useEffect(() => {
  fetchRoles()
}, [fetchRoles, notify])  // ❌ Cambian en cada render → Loop infinito
```

**✅ CORRECTO:**
```typescript
const { fetchRoles } = useRolesStore()

useEffect(() => {
  fetchRoles()
}, [])  // ✅ Solo ejecuta al montar el componente
```

**Razón:**
- Funciones de Zustand se recrean en cada render
- Incluirlas en deps causa re-ejecución infinita
- El navegador se cuelga por requests continuos

**Excepciones:**
```typescript
// ✅ Correcto: Dependencia de estado primitivo
useEffect(() => {
  if (error) {
    notify({ type: 'error', message: error })
    clearError()
  }
}, [error])  // ✅ 'error' es un valor primitivo
```

---

## 8️⃣ Validaciones

### ✅ Validar SIEMPRE en Frontend Y Backend

**Frontend (React Hook Form):**
```typescript
// web/src/components/modals/CreateRoleModal.tsx
const schema = z.object({
  name: z.string().min(3, 'Mínimo 3 caracteres'),
  description: z.string().optional(),
})
```

**Backend (Pydantic):**
```python
# backend/src/app/schemas/role.py
class RoleCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: str | None = None
```

**Razón:**
- Frontend: Mejor UX, feedback inmediato
- Backend: Seguridad, datos consistentes
- Nunca confiar solo en validación del cliente

**Validaciones críticas:**
- ✅ Longitud de strings
- ✅ Formato de emails
- ✅ Relaciones (foreign keys)
- ✅ Reglas de negocio (ej: un usuario no puede tener el mismo rol dos veces)

---

## 9️⃣ Cache y Troubleshooting

### ✅ Limpiar cache de Vite ante problemas extraños

**Síntomas que requieren limpieza:**
- Página en blanco sin errores claros
- "Module not found" de archivos que SÍ existen
- Cambios en código que no se reflejan
- `EACCES: permission denied` en `/app/node_modules/.vite/`

**Proceso de limpieza completa:**
```bash
# 1. Detener frontend
docker-compose stop frontend

# 2. Eliminar contenedor
docker-compose rm -f frontend

# 3. (Opcional) Limpiar volúmenes
docker volume ls | grep slp3
docker volume rm slp3_node_modules  # Si existe

# 4. Rebuild desde cero
docker-compose build --no-cache frontend

# 5. Levantar
docker-compose up -d frontend

# 6. Verificar
docker-compose logs frontend --tail=50 -f
```

**Razón:**
- Vite cachea módulos para Hot Module Replacement (HMR)
- Cambios en estructura de archivos pueden dejar cache corrupto
- Docker puede tener permisos inconsistentes en volúmenes

---

## 🔟 Documentación

### ✅ Documentar TODO cambio importante

**Qué documentar:**
1. **Errores encontrados** y sus soluciones
2. **Decisiones arquitectónicas** (por qué se eligió X sobre Y)
3. **Prompts actualizados** para generación de CRUD
4. **Estado del sistema** antes de terminar la sesión
5. **Cambios en configuración** (`.env`, `docker-compose.yml`)

**Dónde documentar:**
```
/home/jpri/dev/SLP3/
├── directrices/           # Reglas y guías permanentes
├── memory-bank/           # Estado del proyecto
│   ├── tasks.md          # Tareas en progreso
│   ├── progress.md       # Historial de avances
│   └── archive/          # Documentación de features completados
└── docs/                  # Documentación técnica
```

**Formato de documentación:**
```markdown
# [TIPO] Título Descriptivo

## Contexto
¿Qué estábamos intentando hacer?

## Problema
¿Qué falló o qué descubrimos?

## Solución
¿Cómo lo resolvimos?

## Lecciones Aprendidas
¿Qué aprendimos para el futuro?

## Referencias
- Archivos modificados
- Commits relacionados
- Issues o PRs
```

**Razón:**
- Evitar repetir los mismos errores
- Facilitar onboarding de nuevos desarrolladores
- Mantener contexto entre sesiones
- Crear base de conocimiento del proyecto

---

## 📊 Checklist de Cumplimiento

Antes de dar por completada cualquier tarea de CRUD, verificar:

- [ ] ✅ URLs sin duplicación de `/api/v1`
- [ ] ✅ Imports absolutos en backend
- [ ] ✅ Estructura de respuestas consistente
- [ ] ✅ Exportaciones por defecto en páginas
- [ ] ✅ Variables de entorno actualizadas (si aplica)
- [ ] ✅ Arquitectura de 4 capas respetada
- [ ] ✅ `useEffect` sin dependencias circulares
- [ ] ✅ Validaciones en frontend y backend
- [ ] ✅ Cache limpio y funcionando
- [ ] ✅ Cambios documentados

---

## 🚀 Referencia Rápida

### Comandos Útiles

```bash
# Verificar estado del sistema
docker-compose ps

# Ver logs en tiempo real
docker-compose logs frontend --tail=20 -f
docker-compose logs backend --tail=20 -f

# Reiniciar frontend limpio
docker-compose stop frontend && docker-compose rm -f frontend && docker-compose up -d frontend

# Verificar variables de entorno
grep VITE_API_URL .env

# Buscar imports relativos problemáticos
grep -r "from \.\.\." backend/src/app/api/

# Buscar páginas sin export default
grep -L "export default" web/src/pages/**/*.tsx
```

### Archivos de Referencia (Patrones Correctos)

```
Frontend:
- Página:   web/src/pages/system/RolesPageEnhanced.tsx
- Tabla:    web/src/components/tables/RolesTableEnhanced.tsx
- Store:    web/src/state/roles.ts
- Service:  web/src/services/roles.ts

Backend:
- Router:   backend/src/app/api/v1/roles/endpoints.py
- Schema:   backend/src/app/schemas/role.py
- Model:    backend/src/app/models/role.py
```

---

## 📝 Historial de Versiones

- **v1.0** (2025-01-08): Versión inicial basada en experiencias del desarrollo de CRUD de Roles, Usuarios, Empresas y Asignaciones.

---

## 🤝 Contribuciones

Estas reglas son un documento vivo. Si encuentras:
- ✨ Nuevos patrones útiles
- ⚠️ Errores recurrentes
- 💡 Mejores prácticas

Actualiza este documento para mantener la base de conocimiento.

---

---

## 1️⃣1️⃣ Una Sola Fuente de Verdad

### ⚠️ SIEMPRE cargar datos de TODAS las fuentes necesarias

**❌ INCORRECTO:**
```typescript
// ❌ Solo carga usuarios de UNA empresa
const usersResponse = await fetch('/api/v1/users/companies/ABC-123/users')
const users = usersResponse.data
// Problema: Asignaciones con usuarios de OTRAS empresas mostrarán "Usuario desconocido"
```

**✅ CORRECTO:**
```typescript
// ✅ Cargar usuarios de TODAS las empresas
const allUsersPromises = companies.map(company =>
  fetch(`/api/v1/users/companies/${company.id}/users?limit=100`)
    .then(res => res.json())
    .then(data => data.data || [])
)
const allUsers = (await Promise.all(allUsersPromises)).flat()

// Eliminar duplicados
const uniqueUsers = allUsers.filter((user, index, self) =>
  index === self.findIndex(u => u.id === user.id)
)
```

**Razón:**
- **Junction Tables** relacionan datos de múltiples entidades
- Cargar solo un subconjunto causa **datos fantasma** (IDs sin nombres)
- La UI mostrará "Usuario desconocido" o campos vacíos

**Ejemplo Real:**
```
Tabla user_company_roles: 13 asignaciones
Usuarios de 1 empresa: 3 usuarios
Resultado: 10 asignaciones con "Usuario desconocido" ❌

Usuarios de TODAS empresas: 14 usuarios  
Resultado: 13 asignaciones con nombres reales ✅
```

**Verificación:**
```typescript
// ✅ Validar datos completos
const assignmentUserIds = new Set(assignments.map(a => a.user_id))
const loadedUserIds = new Set(users.map(u => u.id))
const missingUsers = [...assignmentUserIds].filter(id => !loadedUserIds.has(id))

if (missingUsers.length > 0) {
  console.error(`❌ Usuarios faltantes: ${missingUsers.length}`)
}
```

---

**Última actualización**: 2025-10-08  
**Autor**: Equipo SLP3  
**Estado**: ✅ Activo y en uso

