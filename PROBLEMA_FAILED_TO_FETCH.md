# Documentación: Problema "Failed to fetch" en Login SLP3-K2

**Fecha**: 16 de octubre de 2025  
**Estado**: PENDIENTE - Problema persistente  
**Prioridad**: ALTA

## Situación Actual

### Estado del Sistema
- **Frontend**: http://localhost:3000 ✅ Funcionando
- **Backend**: http://127.0.0.1:8000 ✅ Funcionando  
- **Base de Datos**: 4 usuarios cargados correctamente ✅
- **Contenedores Docker**: Todos funcionando ✅

### Configuración Actual
```yaml
# docker-compose.yml
frontend:
  environment:
    - VITE_API_URL=http://127.0.0.1:8000  # Cambiado de localhost
    - VITE_APP_NAME=Sistema LP3 v.K2-0.1
    - VITE_HOST=0.0.0.0

backend:
  environment:
    - CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000,http://192.168.0.100:3000
```

### Usuarios en Base de Datos
```sql
-- 4 usuarios disponibles (todos con password: admin123)
admin@slp3.com    (Super Admin) - ID: e3852d6e-14cb-4175-98a5-4e1bdd8508fa
manager@slp3.com  (Manager User)
editor@slp3.com   (Editor User)  
viewer@slp3.com   (Viewer User)
```

## Problema Identificado

### Error Específico
- **Error**: "Failed to fetch" en el login
- **Ubicación**: Frontend → Backend API call
- **Endpoint**: POST /auth/login
- **Configuración**: Frontend usa `http://127.0.0.1:8000`

### Diagnóstico Realizado

1. **✅ Backend funciona**: 
   ```bash
   curl -s http://127.0.0.1:8000/auth/login -X POST \
     -H "Content-Type: application/json" \
     -d '{"email":"admin@slp3.com","password":"admin123"}'
   # Respuesta: ✅ Login funciona perfectamente
   ```

2. **✅ CORS configurado**: Backend permite orígenes correctos

3. **✅ Variables de entorno**: Frontend configurado con `VITE_API_URL=http://127.0.0.1:8000`

4. **✅ Contenedores**: Todos funcionando correctamente

### Posibles Causas del "Failed to fetch"

1. **Problema de DNS**: El navegador no puede resolver `127.0.0.1:8000`
2. **Firewall**: Puerto 8000 bloqueado localmente
3. **Caché del navegador**: Código JavaScript anterior en caché
4. **Problema de red Docker**: Conectividad entre contenedores
5. **Configuración del navegador**: Extensiones o configuración bloqueando requests

## Acciones Realizadas

### ✅ Completadas
1. **Restaurado usuario original**: admin@slp3.com con ID correcto
2. **Cargados 4 usuarios**: Todos con password `admin123`
3. **Corregido apiClient.ts**: Usa `import.meta.env.VITE_API_URL`
4. **Actualizado docker-compose.yml**: `VITE_API_URL=http://127.0.0.1:8000`
5. **Configurado CORS**: Múltiples orígenes permitidos
6. **Reconstruido frontend**: Para aplicar nuevas variables de entorno
7. **Verificado conectividad**: Backend responde correctamente

### ❌ Pendientes
1. **Resolver "Failed to fetch"**: Problema persistente
2. **Verificar conectividad real**: Desde navegador hacia backend
3. **Probar alternativas**: Diferentes configuraciones de red

## Próximos Pasos (Para Continuar Mañana)

### Opción 1: Diagnóstico de Red
```bash
# Verificar si el puerto está realmente accesible
netstat -tlnp | grep :8000
ss -tlnp | grep :8000

# Probar desde diferentes IPs
curl http://localhost:8000/health
curl http://127.0.0.1:8000/health
curl http://0.0.0.0:8000/health
```

### Opción 2: Configuración Alternativa
```yaml
# Probar con configuración de red Docker
frontend:
  environment:
    - VITE_API_URL=http://slp3k2-backend:8000  # Nombre del servicio
```

### Opción 3: SSH Tunnel
```bash
# Crear túnel SSH para evitar problemas de red
ssh -L 3000:localhost:3000 -L 8000:localhost:8000 usuario@servidor
# Luego acceder a http://localhost:3000
```

### Opción 4: Verificar Navegador
1. **Probar en modo incógnito**
2. **Desactivar extensiones**
3. **Probar en otro navegador**
4. **Verificar configuración de proxy**

## Archivos Modificados

### `/home/jpri/dev/SLP3-K2/docker-compose.yml`
- Cambiado `VITE_API_URL` de `localhost:8000` a `127.0.0.1:8000`
- Agregado `http://127.0.0.1:3000` a CORS_ORIGINS

### `/home/jpri/dev/SLP3-K2/frontend/src/services/apiClient.ts`
- Corregido para usar `import.meta.env.VITE_API_URL`
- Fallback a `http://localhost:8000`

## Estado de la Base de Datos

```sql
-- Usuarios actuales (verificados)
SELECT id, email, first_name, last_name, is_active, created_at 
FROM users ORDER BY created_at;

-- Resultado:
e3852d6e-14cb-4175-98a5-4e1bdd8508fa | admin@slp3.com    | Super  | Admin | t | 2025-10-15 00:52:41.073
97104b86-3953-4628-b2f6-68961dd1520f | manager@slp3.com  | Manager| User  | t | 2025-10-16 00:37:27.098
d6d3f6be-b139-457d-b43a-274d9f50c647 | editor@slp3.com   | Editor | User  | t | 2025-10-16 00:37:27.098
ff47e65d-5454-46e1-9255-afd2ab55bab7 | viewer@slp3.com   | Viewer | User  | t | 2025-10-16 00:37:27.098
```

## Comandos Útiles para Continuar

```bash
# Verificar estado actual
cd /home/jpri/dev/SLP3-K2
docker ps --format "table {{.Names}}\t{{.Status}}"

# Verificar configuración
docker exec slp3k2-frontend env | grep VITE
docker exec slp3k2-backend env | grep CORS

# Probar conectividad
curl -s http://127.0.0.1:8000/health | jq
curl -s http://127.0.0.1:8000/auth/login -X POST \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@slp3.com","password":"admin123"}' | jq

# Reiniciar servicios si es necesario
docker-compose restart frontend backend
```

## Notas Importantes

1. **El backend funciona perfectamente** - El problema está en la conectividad del navegador
2. **Los usuarios están correctos** - admin@slp3.com con ID original preservado
3. **La configuración está actualizada** - Variables de entorno aplicadas
4. **El problema es específico del navegador** - No del sistema backend/frontend

---

**Próxima sesión**: Continuar con diagnóstico de conectividad del navegador y probar alternativas de configuración de red.
