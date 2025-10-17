#!/bin/bash

# Script de Diagnóstico y Corrección: Datos Fantasma en PostgreSQL
# Sistema: SLP3-K2
# Propósito: Detectar y corregir estadísticas desactualizadas que causan "datos fantasma" en DBeaver

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuración
DB_CONTAINER="slp3k2-postgres"
DB_USER="slp3_user"
DB_NAME="slp3_k2"

echo -e "${BLUE}🔍 DIAGNÓSTICO DE DATOS FANTASMA - SLP3-K2${NC}"
echo "=================================================="

# Función para ejecutar comandos SQL
execute_sql() {
    docker exec $DB_CONTAINER psql -U $DB_USER -d $DB_NAME -c "$1"
}

# Función para verificar si el contenedor está corriendo
check_container() {
    if ! docker ps | grep -q $DB_CONTAINER; then
        echo -e "${RED}❌ Error: Contenedor $DB_CONTAINER no está corriendo${NC}"
        echo "Ejecuta: docker-compose up -d"
        exit 1
    fi
    echo -e "${GREEN}✅ Contenedor $DB_CONTAINER está corriendo${NC}"
}

# Función para verificar estadísticas de tablas
check_statistics() {
    echo -e "\n${YELLOW}📊 VERIFICANDO ESTADÍSTICAS DE TABLAS${NC}"
    echo "----------------------------------------"
    
    execute_sql "
    SELECT 
        schemaname,
        relname as tablename,
        n_live_tup as estadisticas,
        last_analyze,
        last_autoanalyze
    FROM pg_stat_user_tables 
    WHERE relname IN ('companies', 'users', 'roles', 'campaigns', 'landings', 'assets')
    ORDER BY relname;
    "
}

# Función para verificar conteos reales
check_real_counts() {
    echo -e "\n${YELLOW}📈 VERIFICANDO CONTEOS REALES${NC}"
    echo "--------------------------------"
    
    execute_sql "
    SELECT 'companies' as tabla, COUNT(*) as conteo_real FROM companies
    UNION ALL SELECT 'users', COUNT(*) FROM users
    UNION ALL SELECT 'roles', COUNT(*) FROM roles
    UNION ALL SELECT 'campaigns', COUNT(*) FROM campaigns
    UNION ALL SELECT 'landings', COUNT(*) FROM landings
    UNION ALL SELECT 'assets', COUNT(*) FROM assets
    ORDER BY tabla;
    "
}

# Función para comparar estadísticas vs realidad
compare_stats_vs_reality() {
    echo -e "\n${YELLOW}⚖️  COMPARANDO ESTADÍSTICAS VS REALIDAD${NC}"
    echo "--------------------------------------------"
    
    execute_sql "
    WITH real_counts AS (
        SELECT 'companies' as tabla, COUNT(*) as real_count FROM companies
        UNION ALL SELECT 'users', COUNT(*) FROM users
        UNION ALL SELECT 'roles', COUNT(*) FROM roles
        UNION ALL SELECT 'campaigns', COUNT(*) FROM campaigns
        UNION ALL SELECT 'landings', COUNT(*) FROM landings
        UNION ALL SELECT 'assets', COUNT(*) FROM assets
    ),
    stats AS (
        SELECT relname as tablename, n_live_tup as stats_count
        FROM pg_stat_user_tables 
        WHERE relname IN ('companies', 'users', 'roles', 'campaigns', 'landings', 'assets')
    )
    SELECT 
        r.tabla,
        r.real_count,
        COALESCE(s.stats_count, 0) as stats_count,
        CASE 
            WHEN r.real_count = COALESCE(s.stats_count, 0) THEN '✅ OK'
            WHEN s.stats_count IS NULL THEN '⚠️  Sin estadísticas'
            ELSE '❌ Desactualizado'
        END as estado
    FROM real_counts r
    LEFT JOIN stats s ON r.tabla = s.tablename
    ORDER BY r.tabla;
    "
}

# Función para corregir estadísticas
fix_statistics() {
    echo -e "\n${YELLOW}🔧 CORRIGIENDO ESTADÍSTICAS${NC}"
    echo "----------------------------"
    
    echo "Ejecutando ANALYZE..."
    execute_sql "ANALYZE VERBOSE;"
    
    echo -e "${GREEN}✅ Estadísticas actualizadas${NC}"
    
    # Verificar que se actualizaron
    echo -e "\n${BLUE}📅 FECHAS DE ÚLTIMO ANALYZE${NC}"
    execute_sql "
    SELECT 
        relname as tablename,
        last_analyze,
        last_autoanalyze
    FROM pg_stat_user_tables 
    WHERE relname IN ('companies', 'users', 'roles', 'campaigns', 'landings', 'assets')
    ORDER BY relname;
    "
}

# Función para verificar endpoints del backend
check_backend_endpoints() {
    echo -e "\n${YELLOW}🌐 VERIFICANDO ENDPOINTS DEL BACKEND${NC}"
    echo "--------------------------------------"
    
    if ! curl -s http://localhost:8000/health > /dev/null; then
        echo -e "${RED}❌ Backend no está respondiendo${NC}"
        return 1
    fi
    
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
}

# Función para generar reporte completo
generate_report() {
    echo -e "\n${BLUE}📋 REPORTE COMPLETO${NC}"
    echo "=================="
    
    echo -e "\n${YELLOW}1. ESTADO DEL SISTEMA${NC}"
    check_container
    
    echo -e "\n${YELLOW}2. ESTADÍSTICAS DE POSTGRESQL${NC}"
    check_statistics
    
    echo -e "\n${YELLOW}3. CONTEOS REALES${NC}"
    check_real_counts
    
    echo -e "\n${YELLOW}4. COMPARACIÓN ESTADÍSTICAS VS REALIDAD${NC}"
    compare_stats_vs_reality
    
    echo -e "\n${YELLOW}5. ENDPOINTS DEL BACKEND${NC}"
    check_backend_endpoints
    
    echo -e "\n${GREEN}✅ Diagnóstico completado${NC}"
}

# Función para mostrar ayuda
show_help() {
    echo "Uso: $0 [OPCIÓN]"
    echo ""
    echo "Opciones:"
    echo "  check     - Solo verificar estado (no corregir)"
    echo "  fix       - Corregir estadísticas desactualizadas"
    echo "  report    - Generar reporte completo"
    echo "  help      - Mostrar esta ayuda"
    echo ""
    echo "Ejemplos:"
    echo "  $0 check    # Verificar si hay problemas"
    echo "  $0 fix      # Corregir problemas encontrados"
    echo "  $0 report   # Reporte completo del sistema"
}

# Función principal
main() {
    case "${1:-report}" in
        "check")
            check_container
            check_statistics
            check_real_counts
            compare_stats_vs_reality
            check_backend_endpoints
            ;;
        "fix")
            check_container
            fix_statistics
            echo -e "\n${GREEN}✅ Corrección completada${NC}"
            echo "Ahora puedes refrescar DBeaver para ver los datos actualizados"
            ;;
        "report")
            generate_report
            ;;
        "help"|"-h"|"--help")
            show_help
            ;;
        *)
            echo -e "${RED}❌ Opción no válida: $1${NC}"
            show_help
            exit 1
            ;;
    esac
}

# Ejecutar función principal
main "$@"
