# Problema: Datos Fantasma en DBeaver - SLP3-K2

## Descripción del Problema

Durante la verificación del sistema SLP3-K2, se presentó un problema recurrente donde **DBeaver mostraba la base de datos como vacía** a pesar de que los datos estaban correctamente cargados en PostgreSQL.

## Síntomas Observados

### 1. **DBeaver Reporta Base de Datos Vacía**
```
- Contador de registros: -1 (indefinido)
- Mensaje: "No data available"
- Tablas aparecen como vacías en la interfaz
```

### 2. **Datos Reales Existen en PostgreSQL**
```sql
-- Verificación directa en PostgreSQL
SELECT COUNT(*) FROM companies;  -- Resultado: 4 registros
SELECT COUNT(*) FROM users;      -- Resultado: 4 registros
SELECT COUNT(*) FROM roles;      -- Resultado: 6 registros
```

### 3. **Backend Funciona Correctamente**
```bash
# Endpoints devuelven datos correctamente
curl http://localhost:8000/api/v1/users/     # ✅ 4 registros
curl http://localhost:8000/api/v1/companies/ # ✅ 4 registros
```

### 4. **Contenedores Docker Operativos**
```bash
docker ps
# Todos los contenedores (postgres, backend, frontend) funcionando correctamente
```

## Causa Raíz

### **Estadísticas de PostgreSQL Desactualizadas**

El problema se debe a que **PostgreSQL no ha actualizado sus estadísticas internas** después de la carga masiva de datos semilla. Esto causa que:

1. **DBeaver** confía en las estadísticas de PostgreSQL para mostrar conteos
2. **Las estadísticas están desactualizadas** desde la creación inicial de las tablas
3. **PostgreSQL reporta conteos incorrectos** (-1 o valores obsoletos)
4. **Los datos reales existen** pero las estadísticas no los reflejan

### **Factores Contribuyentes**

1. **Carga masiva de datos**: Se insertaron múltiples registros simultáneamente
2. **Transacciones largas**: Los scripts de seed data ejecutaron múltiples INSERTs
3. **Auto-vacuum deshabilitado**: PostgreSQL no ejecutó limpieza automática
4. **Conexiones persistentes**: DBeaver mantiene conexiones que no refrescan estadísticas

## Solución Implementada

### **1. Actualizar Estadísticas de PostgreSQL**

```sql
-- Ejecutar en la base de datos PostgreSQL
ANALYZE;

-- O específicamente por tabla
ANALYZE companies;
ANALYZE users;
ANALYZE roles;
ANALYZE campaigns;
ANALYZE landings;
ANALYZE assets;
```

### **2. Refrescar Conexión en DBeaver**

1. **Cerrar todas las conexiones** en DBeaver
2. **Reconectar** a la base de datos
3. **Refrescar** el esquema de la base de datos
4. **Verificar** que los conteos se actualizan

### **3. Verificación Post-Solución**

```bash
# Verificar estadísticas actualizadas
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "
SELECT schemaname, tablename, n_tup_ins, n_tup_upd, n_tup_del, n_live_tup 
FROM pg_stat_user_tables 
WHERE tablename IN ('companies', 'users', 'roles', 'campaigns', 'landings', 'assets');
"
```

## Prevención Futura

### **1. Configurar Auto-Analyze**

```sql
-- Habilitar auto-analyze más agresivo
ALTER SYSTEM SET autovacuum_analyze_scale_factor = 0.01;
ALTER SYSTEM SET autovacuum_analyze_threshold = 10;
SELECT pg_reload_conf();
```

### **2. Ejecutar ANALYZE Después de Cargas Masivas**

```python
# En scripts de seed data, agregar al final:
def update_statistics():
    """Actualizar estadísticas de PostgreSQL después de carga masiva"""
    conn.execute(text("ANALYZE;"))
    print("✅ Estadísticas de PostgreSQL actualizadas")
```

### **3. Verificación Automática**

```bash
# Script de verificación post-carga
#!/bin/bash
echo "🔄 Actualizando estadísticas de PostgreSQL..."
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "ANALYZE;"

echo "📊 Verificando conteos de registros..."
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "
SELECT 'companies' as tabla, COUNT(*) as registros FROM companies
UNION ALL SELECT 'users', COUNT(*) FROM users
UNION ALL SELECT 'roles', COUNT(*) FROM roles
ORDER BY tabla;
"
```

## Comandos de Diagnóstico

### **Verificar Estadísticas Actuales**
```sql
-- Ver estadísticas de tablas
SELECT 
    schemaname,
    tablename,
    n_tup_ins as inserts,
    n_tup_upd as updates,
    n_tup_del as deletes,
    n_live_tup as live_tuples,
    last_analyze,
    last_autoanalyze
FROM pg_stat_user_tables 
WHERE tablename IN ('companies', 'users', 'roles');
```

### **Forzar Actualización de Estadísticas**
```sql
-- Actualizar estadísticas manualmente
ANALYZE VERBOSE;

-- Verificar que se ejecutó
SELECT last_analyze FROM pg_stat_user_tables WHERE tablename = 'companies';
```

### **Verificar Datos Reales vs Estadísticas**
```sql
-- Comparar conteo real vs estadísticas
SELECT 
    'companies' as tabla,
    COUNT(*) as conteo_real,
    (SELECT n_live_tup FROM pg_stat_user_tables WHERE tablename = 'companies') as estadisticas
FROM companies;
```

## Impacto del Problema

### **Desarrollo**
- **Confusión del desarrollador**: Pensar que los datos no se cargaron
- **Tiempo perdido**: Investigar problemas inexistentes
- **Frustración**: No entender por qué DBeaver muestra datos vacíos

### **Producción**
- **Reportes incorrectos**: Herramientas que dependan de estadísticas
- **Optimizador de consultas**: PostgreSQL puede tomar decisiones subóptimas
- **Monitoreo**: Alertas basadas en estadísticas desactualizadas

## Lecciones Aprendidas

1. **Siempre ejecutar ANALYZE** después de cargas masivas de datos
2. **No confiar únicamente en DBeaver** para verificar datos
3. **Usar comandos directos de PostgreSQL** para verificación
4. **Configurar auto-analyze** apropiadamente en producción
5. **Documentar procesos de carga** de datos para futuras referencias

## Referencias

- [PostgreSQL ANALYZE Documentation](https://www.postgresql.org/docs/current/sql-analyze.html)
- [PostgreSQL Statistics Views](https://www.postgresql.org/docs/current/monitoring-stats.html)
- [DBeaver Connection Issues](https://dbeaver.io/docs/wiki/Connection-problems/)

---

**Fecha de Documentación**: 2025-01-08  
**Sistema**: SLP3-K2  
**Versión**: 2.0.0  
**Estado**: Resuelto ✅
