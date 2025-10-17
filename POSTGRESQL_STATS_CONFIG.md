# Configuración PostgreSQL para Prevenir Datos Fantasma - SLP3-K2

## Problema
Las estadísticas de PostgreSQL se desactualizan después de cargas masivas de datos, causando que DBeaver muestre la base de datos como vacía.

## Solución Preventiva

### 1. Configuración de Auto-Analyze Más Agresiva

```sql
-- Ejecutar en PostgreSQL para configurar auto-analyze más frecuente
ALTER SYSTEM SET autovacuum_analyze_scale_factor = 0.01;  -- Analizar cuando 1% de datos cambien
ALTER SYSTEM SET autovacuum_analyze_threshold = 10;      -- Analizar después de 10 cambios
ALTER SYSTEM SET autovacuum_max_workers = 3;             -- Más workers para auto-vacuum
ALTER SYSTEM SET autovacuum_naptime = '30s';             -- Verificar cada 30 segundos
SELECT pg_reload_conf();
```

### 2. Script de Post-Carga Automático

Crear un script que se ejecute automáticamente después de cargas de datos:

```bash
#!/bin/bash
# post_load_analyze.sh - Ejecutar después de cargas masivas

echo "🔄 Actualizando estadísticas de PostgreSQL..."
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "ANALYZE VERBOSE;"

echo "✅ Estadísticas actualizadas - DBeaver debería mostrar datos correctamente"
```

### 3. Integración en Scripts de Seed Data

Modificar todos los scripts de carga de datos para incluir ANALYZE al final:

```python
# Al final de create_seed_data.py y otros scripts similares
def update_postgresql_statistics():
    """Actualizar estadísticas de PostgreSQL después de carga masiva"""
    try:
        conn.execute(text("ANALYZE VERBOSE;"))
        print("✅ Estadísticas de PostgreSQL actualizadas")
    except Exception as e:
        print(f"⚠️  Error actualizando estadísticas: {e}")

# Llamar al final del script
if __name__ == "__main__":
    # ... código de carga de datos ...
    update_postgresql_statistics()
```

### 4. Monitoreo Automático

Crear un job cron que verifique las estadísticas periódicamente:

```bash
# Crontab entry - ejecutar cada hora
0 * * * * /home/jpri/dev/SLP3-K2/diagnose_ghost_data.sh check > /tmp/postgres_stats.log 2>&1
```

### 5. Configuración de DBeaver

Configurar DBeaver para refrescar automáticamente:

1. **Auto-refresh**: Habilitar refresh automático cada 30 segundos
2. **Cache**: Deshabilitar cache de metadatos
3. **Connection pooling**: Usar conexiones nuevas para estadísticas

### 6. Script de Verificación Pre-Deploy

```bash
#!/bin/bash
# pre_deploy_check.sh - Verificar antes de deploy

echo "🔍 Verificando estado de la base de datos..."

# Verificar estadísticas
./diagnose_ghost_data.sh check

# Si hay problemas, corregir automáticamente
if [ $? -ne 0 ]; then
    echo "🔧 Corrigiendo estadísticas desactualizadas..."
    ./diagnose_ghost_data.sh fix
fi

echo "✅ Base de datos lista para deploy"
```

## Comandos de Mantenimiento

### Verificar Estado Actual
```bash
./diagnose_ghost_data.sh check
```

### Corregir Problemas
```bash
./diagnose_ghost_data.sh fix
```

### Reporte Completo
```bash
./diagnose_ghost_data.sh report
```

### Actualizar Estadísticas Manualmente
```bash
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "ANALYZE VERBOSE;"
```

## Configuración Recomendada para Producción

```sql
-- Configuración optimizada para producción
ALTER SYSTEM SET autovacuum = on;
ALTER SYSTEM SET autovacuum_analyze_scale_factor = 0.05;
ALTER SYSTEM SET autovacuum_analyze_threshold = 50;
ALTER SYSTEM SET autovacuum_max_workers = 3;
ALTER SYSTEM SET autovacuum_naptime = '1min';
ALTER SYSTEM SET log_autovacuum_min_duration = 0;
SELECT pg_reload_conf();
```

## Alertas y Monitoreo

### Script de Alerta
```bash
#!/bin/bash
# check_stats_alert.sh

STATS_OUTPUT=$(./diagnose_ghost_data.sh check 2>&1)

if echo "$STATS_OUTPUT" | grep -q "❌ Desactualizado"; then
    echo "🚨 ALERTA: Estadísticas de PostgreSQL desactualizadas"
    echo "$STATS_OUTPUT"
    # Enviar notificación por email/Slack/etc.
fi
```

## Documentación para el Equipo

### Para Desarrolladores
1. **Siempre ejecutar ANALYZE** después de cargas masivas
2. **Usar el script de diagnóstico** antes de reportar problemas
3. **No confiar únicamente en DBeaver** para verificar datos
4. **Verificar endpoints del backend** para confirmar datos

### Para DevOps
1. **Configurar auto-analyze** apropiadamente
2. **Monitorear estadísticas** regularmente
3. **Tener scripts de corrección** listos
4. **Documentar procesos** de carga de datos

### Para QA
1. **Verificar datos con múltiples métodos** (DBeaver + endpoints + SQL directo)
2. **Reportar problemas de estadísticas** como bugs de infraestructura
3. **Usar scripts de verificación** en pruebas automatizadas

---

**Archivo**: `/home/jpri/dev/SLP3-K2/POSTGRESQL_STATS_CONFIG.md`  
**Fecha**: 2025-01-08  
**Sistema**: SLP3-K2  
**Estado**: Implementado ✅
