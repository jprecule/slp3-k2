# Documentación: Problema Real de Conectividad BE-FE SLP3-K2

**Fecha**: 16 de octubre de 2025  
**Estado**: PROBLEMA IDENTIFICADO - Conectividad BE-FE  
**Prioridad**: CRÍTICA

## Problema Real Identificado

### ❌ Problema Principal
**El frontend NO puede conectar al backend**, causando que las tablas se vean vacías.

### 🔍 Diagnóstico Realizado

#### 1. Conectividad Frontend → Backend
```bash
# Desde dentro del contenedor frontend
docker exec slp3k2-frontend wget -q -O- http://slp3k2-backend:8000/health
# Resultado: ❌ Frontend NO puede conectar al backend
```

#### 2. Conectividad Backend Interna
```bash
# Desde dentro del contenedor backend
docker exec slp3k2-backend curl -s http://localhost:8000/health
# Resultado: ❌ Backend no puede conectarse a sí mismo
```

#### 3. Conectividad Externa
```bash
# Desde el host
curl -s http://localhost:8000/health
# Resultado: ✅ Backend funciona perfectamente desde el host
```

### 🎯 Problema Específico

**El backend está configurado para escuchar en `0.0.0.0:8000` pero:**
- ✅ Funciona desde el host (localhost:8000)
- ❌ NO funciona desde dentro del contenedor
- ❌ Frontend NO puede conectar al backend
- ❌ Las tablas del frontend se ven vacías

### 📊 Estado Actual del Sistema

#### Contenedores
```bash
slp3k2-frontend   Up 4 minutes   0.0.0.0:3000->3000/tcp
slp3k2-backend    Up 5 minutes   0.0.0.0:8000->8000/tcp
slp3k2-postgres   Up 9 minutes   0.0.0.0:5432->5432/tcp
slp3k2-redis      Up 9 minutes   0.0.0.0:6379->6379/tcp
```

#### Configuración Actual
```yaml
# docker-compose.yml
frontend:
  environment:
    - VITE_API_URL=http://127.0.0.1:8000  # ❌ No funciona
    - VITE_APP_NAME=Sistema LP3 v.K2-0.1
    - VITE_HOST=0.0.0.0

backend:
  environment:
    - CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000,http://192.168.0.100:3000
```

#### Base de Datos
```sql
-- 4 usuarios disponibles (todos con password: admin123)
admin@slp3.com    (Super Admin) - ID: e3852d6e-14cb-4175-98a5-4e1bdd8508fa
manager@slp3.com  (Manager User)
editor@slp3.com   (Editor User)  
viewer@slp3.com   (Viewer User)
```

## Causa Raíz del Problema

### 🔧 Configuración del Backend
```python
# main.py
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",  # ✅ Correcto para acceso externo
        port=8000,
        reload=True
    )
```

**El problema NO está en el código del backend**, sino en la configuración de red Docker.

### 🌐 Problema de Red Docker

1. **Backend escucha en**: `0.0.0.0:8000` (correcto)
2. **Frontend intenta conectar a**: `http://127.0.0.1:8000` (desde el navegador)
3. **El navegador ejecuta**: Código JavaScript que intenta conectar a `127.0.0.1:8000`
4. **Problema**: El navegador no puede resolver `127.0.0.1:8000` correctamente

## Soluciones Propuestas

### Opción 1: Configuración de Red Docker (Recomendada)
```yaml
# Cambiar configuración del frontend
frontend:
  environment:
    - VITE_API_URL=http://localhost:8000  # Usar localhost en lugar de 127.0.0.1
```

### Opción 2: Configuración de Host
```yaml
# Agregar configuración de host
backend:
  environment:
    - HOST=0.0.0.0
    - PORT=8000
```

### Opción 3: Verificar Configuración de Red
```bash
# Verificar que los contenedores están en la misma red
docker network inspect slp3-k2_slp3k2-network

# Verificar conectividad entre contenedores
docker exec slp3k2-frontend ping slp3k2-backend
```

## Próximos Pasos (Para Continuar)

### 1. Verificar Configuración de Red Docker
```bash
cd /home/jpri/dev/SLP3-K2
docker network inspect slp3-k2_slp3k2-network
```

### 2. Probar Diferentes Configuraciones de API URL
```yaml
# Opción A: localhost
- VITE_API_URL=http://localhost:8000

# Opción B: IP del host
- VITE_API_URL=http://192.168.0.100:8000

# Opción C: IP del contenedor backend
- VITE_API_URL=http://172.18.0.4:8000
```

### 3. Verificar Configuración del Backend
```bash
# Verificar que el backend está realmente escuchando
docker exec slp3k2-backend netstat -tlnp | grep :8000
# O alternativamente:
docker exec slp3k2-backend ss -tlnp | grep :8000
```

### 4. Probar Conectividad Paso a Paso
```bash
# 1. Desde el host
curl http://localhost:8000/health

# 2. Desde el contenedor frontend
docker exec slp3k2-frontend wget -q -O- http://slp3k2-backend:8000/health

# 3. Desde el contenedor backend
docker exec slp3k2-backend curl http://localhost:8000/health
```

## Archivos Modificados

### `/home/jpri/dev/SLP3-K2/docker-compose.yml`
- Configuración actual: `VITE_API_URL=http://127.0.0.1:8000`
- CORS configurado para múltiples orígenes

### `/home/jpri/dev/SLP3-K2/frontend/src/services/apiClient.ts`
- Configurado para usar `import.meta.env.VITE_API_URL`
- Fallback a `http://localhost:8000`

## Comandos Útiles para Continuar

```bash
# Verificar estado actual
cd /home/jpri/dev/SLP3-K2
docker ps --format "table {{.Names}}\t{{.Status}}"

# Verificar configuración de red
docker network inspect slp3-k2_slp3k2-network

# Probar conectividad
docker exec slp3k2-frontend wget -q -O- http://slp3k2-backend:8000/health

# Reiniciar servicios
docker-compose restart frontend backend
```

## Notas Importantes

1. **El backend funciona perfectamente** - El problema está en la conectividad
2. **Los usuarios están correctos** - admin@slp3.com con ID original preservado
3. **El problema es de configuración de red** - No del código
4. **Las tablas vacías son síntoma** - No la causa del problema

---

**Próxima sesión**: Resolver la configuración de red Docker para permitir conectividad entre frontend y backend.
