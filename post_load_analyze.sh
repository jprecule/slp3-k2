#!/bin/bash

# Script de Post-Carga: Actualizar Estadísticas PostgreSQL
# Sistema: SLP3-K2
# Propósito: Ejecutar después de cargas masivas de datos para prevenir "datos fantasma"

set -e

# Colores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuración
DB_CONTAINER="slp3k2-postgres"
DB_USER="slp3_user"
DB_NAME="slp3_k2"

echo -e "${BLUE}🔄 POST-CARGA: ACTUALIZANDO ESTADÍSTICAS POSTGRESQL${NC}"
echo "====================================================="

# Función para ejecutar comandos SQL
execute_sql() {
    docker exec $DB_CONTAINER psql -U $DB_USER -d $DB_NAME -c "$1"
}

# Verificar que el contenedor está corriendo
if ! docker ps | grep -q $DB_CONTAINER; then
    echo -e "${RED}❌ Error: Contenedor $DB_CONTAINER no está corriendo${NC}"
    echo "Ejecuta: docker-compose up -d"
    exit 1
fi

echo -e "${GREEN}✅ Contenedor $DB_CONTAINER está corriendo${NC}"

# Mostrar estado antes de la actualización
echo -e "\n${YELLOW}📊 ESTADO ANTES DE LA ACTUALIZACIÓN${NC}"
echo "------------------------------------"
execute_sql "
SELECT 
    relname as tabla,
    n_live_tup as estadisticas,
    last_analyze
FROM pg_stat_user_tables 
WHERE relname IN ('companies', 'users', 'roles', 'campaigns', 'landings', 'assets')
ORDER BY relname;
"

# Ejecutar ANALYZE VERBOSE
echo -e "\n${YELLOW}🔧 EJECUTANDO ANALYZE VERBOSE${NC}"
echo "----------------------------"
execute_sql "ANALYZE VERBOSE;"

# Mostrar estado después de la actualización
echo -e "\n${YELLOW}📊 ESTADO DESPUÉS DE LA ACTUALIZACIÓN${NC}"
echo "--------------------------------------"
execute_sql "
SELECT 
    relname as tabla,
    n_live_tup as estadisticas,
    last_analyze
FROM pg_stat_user_tables 
WHERE relname IN ('companies', 'users', 'roles', 'campaigns', 'landings', 'assets')
ORDER BY relname;
"

# Verificar que los endpoints del backend funcionan
echo -e "\n${YELLOW}🌐 VERIFICANDO ENDPOINTS DEL BACKEND${NC}"
echo "--------------------------------------"

if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✅ Backend respondiendo${NC}"
    
    # Verificar endpoints principales
    endpoints=("users" "companies" "roles" "campaigns" "landings" "assets")
    
    for endpoint in "${endpoints[@]}"; do
        count=$(curl -s http://localhost:8000/api/v1/$endpoint/ | jq 'length' 2>/dev/null || echo "ERROR")
        if [ "$count" != "ERROR" ]; then
            echo -e "✅ $endpoint: $count registros"
        else
            echo -e "${RED}❌ $endpoint: Error en endpoint${NC}"
        fi
    done
else
    echo -e "${RED}❌ Backend no está respondiendo${NC}"
fi

echo -e "\n${GREEN}✅ POST-CARGA COMPLETADA${NC}"
echo "================================"
echo -e "${BLUE}💡 Ahora puedes refrescar DBeaver para ver los datos actualizados${NC}"
echo -e "${BLUE}💡 Las estadísticas de PostgreSQL están sincronizadas con los datos reales${NC}"

# Mostrar comandos útiles
echo -e "\n${YELLOW}📋 COMANDOS ÚTILES${NC}"
echo "----------------"
echo "• Verificar estado: ./diagnose_ghost_data.sh check"
echo "• Reporte completo: ./diagnose_ghost_data.sh report"
echo "• Actualizar manualmente: docker exec $DB_CONTAINER psql -U $DB_USER -d $DB_NAME -c 'ANALYZE;'"
