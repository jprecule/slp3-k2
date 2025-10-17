# Base de Experiencias K2 - SLP3

## Propósito
Este documento almacena problemas resueltos exitosamente siguiendo la metodología K2, incluyendo síntomas, causas identificadas y soluciones implementadas. Solo se registran soluciones que han funcionado completamente.

## Formato de Entrada
- **Problema**: Descripción clara del problema
- **Síntomas**: Manifestaciones específicas observadas
- **Causas Identificadas**: Factores que generaron el problema
- **Solución K2**: Acciones implementadas siguiendo metodología K2
- **Resultado**: Estado final exitoso
- **Fecha**: Fecha de resolución

---

## Entradas de Experiencia

### Entrada #001 - ✅ RESUELTO
**Problema**: Registros Fantasmas persistentes e incongruencia entre BD directa y el Sistema
**Síntomas**: 
- Usuario ve 1 registro en DBeaver (admin@slp3.com)
- Sistema muestra 7 registros en consultas terminal
- Login falla con credenciales creadas
- Inconsistencia entre BD local y BD contenedor Docker

**Causas Identificadas**: 
- Existen lecturas dentro o fuera de contenedores
- Conexiones a diferentes instancias de PostgreSQL
- Conflicto de puertos (5432) entre PostgreSQL local y Docker
- Falta de coherencia en configuración de conexión según K2

**Solución K2**: 
1. Aplicar Checkpoint 1.1 K2: Verificar estado Docker con `docker-compose ps`
2. Resolver conflictos de puertos según TROUBLESHOOTING.md K2:
   - PostgreSQL: cambiar puerto externo de 5432 a 5433
   - Redis: cambiar puerto externo de 6379 a 6380  
   - Backend: cambiar puerto externo de 8000 a 8001
   - Frontend: mantener puerto 3001 (detener contenedor conflictivo slp3-k2-frontend)
3. Aplicar Checkpoint 1.2 K2: Verificar conectividad BD con `docker-compose exec backend python -c "from app.infrastructure.database.config import engine; print('DB OK' if engine else 'DB ERROR')"`
4. Aplicar Checkpoint 1.3 K2: Verificar servicios con `curl http://localhost:8001/health` y `curl http://localhost:3001`
5. Usar solo Docker Compose para toda la infraestructura según reglas K2
6. Conectar desde fuera usando puertos mapeados (5433, 8001, 3001)
7. Mantener conexiones internas con nombres de servicio (postgres:5432, backend:8000)

**Resultado**: 
- ✅ Todos los servicios Docker ejecutándose correctamente
- ✅ Conectividad BD verificada con checkpoint K2
- ✅ Backend respondiendo en puerto 8001
- ✅ Frontend respondiendo en puerto 3001
- ✅ Login funcionando: admin@rioancho.cl / admin123
- ✅ 14 usuarios disponibles en BD del contenedor
- ✅ Sistema completamente operativo siguiendo metodología K2

**Fecha**: 2025-10-15

### Entrada #002 - ✅ RESUELTO
**Problema**: Error de importación en Frontend - Violación de Reglas de Oro K2
**Síntomas**: 
- Error: "The requested module doesn't provide an export named: 'Table'"
- Frontend carga pero falla en FieldsPage.tsx línea 20
- Importación incorrecta de componente Table

**Causas Identificadas**: 
- Violación de Regla 1 K2: Inconsistencia en exportaciones/importaciones
- No aplicar Checkpoint 1.3 K2 antes de declarar funcionamiento
- Importación nombrada vs exportación default

**Solución K2**: 
1. Aplicar Checkpoint 1.3 K2: Verificar funcionamiento real del frontend
2. Identificar error específico de importación
3. Corregir importación: `import Table from '../../components/ui/Table'` (default)
4. Separar tipos: `import { TableColumn, TableAction } from '../../types'`
5. Verificar que el frontend funcione completamente

**Resultado**: 
- ✅ Error de importación corregido
- ✅ Frontend funcionando correctamente
- ✅ Login page accesible
- ✅ Reglas de Oro K2 aplicadas correctamente

**Fecha**: 2025-10-15

---

## Notas de Metodología K2
- Siempre verificar conectividad con checkpoints oficiales K2
- Usar solo Docker Compose para infraestructura según reglas K2
- Conectar backend a `postgres:5432` (nombre del servicio)
- Conectar desde fuera a `localhost:5432` (puerto mapeado)
- Validar con `docker-compose exec backend python -c "from app.infrastructure.database.config import engine; print('DB OK' if engine else 'DB ERROR')"`
