#!/bin/bash

# Script de Configuración de Acceso - SLP3-K2
# Propósito: Configurar y verificar acceso al sistema SLP3-K2

set -e

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuración
SERVER_IP="192.168.0.100"
FRONTEND_PORT="3000"
BACKEND_PORT="8000"
ADMIN_EMAIL="admin@slp3.com"
ADMIN_PASSWORD="admin123"

echo -e "${BLUE}🚀 CONFIGURACIÓN DE ACCESO SLP3-K2${NC}"
echo "====================================="

# Función para verificar estado de contenedores
check_containers() {
    echo -e "\n${YELLOW}📊 VERIFICANDO CONTENEDORES${NC}"
    echo "------------------------"
    
    if docker ps | grep -q slp3k2-frontend && docker ps | grep -q slp3k2-backend; then
        echo -e "${GREEN}✅ Contenedores funcionando correctamente${NC}"
        docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" | grep slp3k2
    else
        echo -e "${RED}❌ Contenedores no están funcionando${NC}"
        echo "Ejecuta: docker-compose up -d"
        exit 1
    fi
}

# Función para verificar conectividad local
check_local_connectivity() {
    echo -e "\n${YELLOW}🔍 VERIFICANDO CONECTIVIDAD LOCAL${NC}"
    echo "--------------------------------"
    
    # Verificar frontend
    if curl -s http://localhost:$FRONTEND_PORT > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Frontend localhost:$FRONTEND_PORT - OK${NC}"
    else
        echo -e "${RED}❌ Frontend localhost:$FRONTEND_PORT - Error${NC}"
    fi
    
    # Verificar backend
    if curl -s http://localhost:$BACKEND_PORT/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Backend localhost:$BACKEND_PORT - OK${NC}"
    else
        echo -e "${RED}❌ Backend localhost:$BACKEND_PORT - Error${NC}"
    fi
}

# Función para verificar conectividad externa
check_external_connectivity() {
    echo -e "\n${YELLOW}🌐 VERIFICANDO CONECTIVIDAD EXTERNA${NC}"
    echo "-----------------------------------"
    
    # Verificar frontend
    if curl -s http://$SERVER_IP:$FRONTEND_PORT > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Frontend $SERVER_IP:$FRONTEND_PORT - OK${NC}"
    else
        echo -e "${RED}❌ Frontend $SERVER_IP:$FRONTEND_PORT - Error${NC}"
    fi
    
    # Verificar backend
    if curl -s http://$SERVER_IP:$BACKEND_PORT/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Backend $SERVER_IP:$BACKEND_PORT - OK${NC}"
    else
        echo -e "${RED}❌ Backend $SERVER_IP:$BACKEND_PORT - Error${NC}"
    fi
}

# Función para probar login
test_login() {
    echo -e "\n${YELLOW}🔐 PROBANDO LOGIN${NC}"
    echo "---------------"
    
    # Probar login local
    echo "Probando login local..."
    local_response=$(curl -s http://localhost:$BACKEND_PORT/auth/login -X POST -H "Content-Type: application/json" -d "{\"email\":\"$ADMIN_EMAIL\",\"password\":\"$ADMIN_PASSWORD\"}")
    
    if echo "$local_response" | grep -q "access_token"; then
        echo -e "${GREEN}✅ Login local - OK${NC}"
    else
        echo -e "${RED}❌ Login local - Error: $local_response${NC}"
    fi
    
    # Probar login externo
    echo "Probando login externo..."
    external_response=$(curl -s http://$SERVER_IP:$BACKEND_PORT/auth/login -X POST -H "Content-Type: application/json" -d "{\"email\":\"$ADMIN_EMAIL\",\"password\":\"$ADMIN_PASSWORD\"}")
    
    if echo "$external_response" | grep -q "access_token"; then
        echo -e "${GREEN}✅ Login externo - OK${NC}"
    else
        echo -e "${RED}❌ Login externo - Error: $external_response${NC}"
    fi
}

# Función para mostrar opciones de acceso
show_access_options() {
    echo -e "\n${BLUE}🌐 OPCIONES DE ACCESO${NC}"
    echo "====================="
    
    echo -e "\n${YELLOW}OPCIÓN 1: SSH TUNNEL (Recomendado)${NC}"
    echo "1. En tu máquina local, ejecuta:"
    echo "   ${GREEN}ssh -L 3000:localhost:3000 -L 8000:localhost:8000 $(whoami)@$SERVER_IP${NC}"
    echo "2. Luego accede a:"
    echo "   Frontend: ${GREEN}http://localhost:3000${NC}"
    echo "   Usuario: ${GREEN}$ADMIN_EMAIL${NC}"
    echo "   Contraseña: ${GREEN}$ADMIN_PASSWORD${NC}"
    
    echo -e "\n${YELLOW}OPCIÓN 2: ACCESO DIRECTO${NC}"
    echo "Frontend: ${GREEN}http://$SERVER_IP:$FRONTEND_PORT${NC}"
    echo "Backend: ${GREEN}http://$SERVER_IP:$BACKEND_PORT${NC}"
    echo "Usuario: ${GREEN}$ADMIN_EMAIL${NC}"
    echo "Contraseña: ${GREEN}$ADMIN_PASSWORD${NC}"
    
    echo -e "\n${YELLOW}OPCIÓN 3: DESDE EL SERVIDOR${NC}"
    echo "Si tienes acceso gráfico al servidor:"
    echo "Frontend: ${GREEN}http://localhost:3000${NC}"
    echo "Usuario: ${GREEN}$ADMIN_EMAIL${NC}"
    echo "Contraseña: ${GREEN}$ADMIN_PASSWORD${NC}"
}

# Función para diagnosticar problemas
diagnose_issues() {
    echo -e "\n${YELLOW}🔧 DIAGNÓSTICO DE PROBLEMAS${NC}"
    echo "----------------------------"
    
    # Verificar configuración del frontend
    echo "Configuración del frontend:"
    docker exec slp3k2-frontend env | grep VITE || echo "No se encontró configuración VITE"
    
    # Verificar configuración del backend
    echo -e "\nConfiguración del backend:"
    docker exec slp3k2-backend env | grep CORS || echo "No se encontró configuración CORS"
    
    # Verificar logs recientes
    echo -e "\nLogs recientes del frontend:"
    docker logs slp3k2-frontend --tail 5
    
    echo -e "\nLogs recientes del backend:"
    docker logs slp3k2-backend --tail 5
}

# Función principal
main() {
    case "${1:-all}" in
        "check")
            check_containers
            check_local_connectivity
            check_external_connectivity
            test_login
            ;;
        "options")
            show_access_options
            ;;
        "diagnose")
            diagnose_issues
            ;;
        "all")
            check_containers
            check_local_connectivity
            check_external_connectivity
            test_login
            show_access_options
            ;;
        "help"|"-h"|"--help")
            echo "Uso: $0 [OPCIÓN]"
            echo ""
            echo "Opciones:"
            echo "  check     - Solo verificar conectividad"
            echo "  options   - Mostrar opciones de acceso"
            echo "  diagnose  - Diagnosticar problemas"
            echo "  all       - Verificación completa (default)"
            echo "  help      - Mostrar esta ayuda"
            ;;
        *)
            echo -e "${RED}❌ Opción no válida: $1${NC}"
            echo "Usa '$0 help' para ver las opciones disponibles"
            exit 1
            ;;
    esac
}

# Ejecutar función principal
main "$@"
