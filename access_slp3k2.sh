#!/bin/bash

# Script de Acceso Local - SLP3-K2
# Ejecutar en tu máquina local para acceder al sistema SLP3-K2

set -e

# Colores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuración
SERVER_IP="192.168.0.100"
SERVER_USER="jpri"
FRONTEND_PORT="3000"
BACKEND_PORT="8000"
ADMIN_EMAIL="admin@slp3.com"
ADMIN_PASSWORD="admin123"

echo -e "${BLUE}🚀 ACCESO LOCAL A SLP3-K2${NC}"
echo "=========================="

# Función para verificar SSH
check_ssh() {
    echo -e "\n${YELLOW}🔍 VERIFICANDO CONEXIÓN SSH${NC}"
    echo "------------------------"
    
    if ssh -o ConnectTimeout=5 -o BatchMode=yes $SERVER_USER@$SERVER_IP "echo 'SSH OK'" 2>/dev/null; then
        echo -e "${GREEN}✅ Conexión SSH funcionando${NC}"
        return 0
    else
        echo -e "${RED}❌ No se puede conectar por SSH${NC}"
        echo "Verifica que:"
        echo "1. El servidor esté encendido"
        echo "2. SSH esté habilitado"
        echo "3. Tengas acceso SSH al servidor"
        return 1
    fi
}

# Función para crear túnel SSH
create_tunnel() {
    echo -e "\n${YELLOW}🔗 CREANDO TÚNEL SSH${NC}"
    echo "------------------"
    
    echo "Creando túnel SSH..."
    echo "Frontend: localhost:$FRONTEND_PORT -> $SERVER_IP:$FRONTEND_PORT"
    echo "Backend: localhost:$BACKEND_PORT -> $SERVER_IP:$BACKEND_PORT"
    echo ""
    echo -e "${BLUE}Ejecutando comando SSH...${NC}"
    echo "Comando: ssh -L $FRONTEND_PORT:localhost:$FRONTEND_PORT -L $BACKEND_PORT:localhost:$BACKEND_PORT $SERVER_USER@$SERVER_IP"
    echo ""
    echo -e "${YELLOW}⚠️  IMPORTANTE:${NC}"
    echo "- Mantén esta terminal abierta mientras uses el sistema"
    echo "- Para cerrar el túnel, presiona Ctrl+C"
    echo "- Luego abre tu navegador en: http://localhost:$FRONTEND_PORT"
    echo ""
    
    # Ejecutar SSH tunnel
    ssh -L $FRONTEND_PORT:localhost:$FRONTEND_PORT -L $BACKEND_PORT:localhost:$BACKEND_PORT $SERVER_USER@$SERVER_IP
}

# Función para mostrar instrucciones
show_instructions() {
    echo -e "\n${BLUE}📋 INSTRUCCIONES DE ACCESO${NC}"
    echo "========================="
    echo ""
    echo "1. Ejecuta este script:"
    echo "   ${GREEN}./access_slp3k2.sh${NC}"
    echo ""
    echo "2. Mantén la terminal abierta (no la cierres)"
    echo ""
    echo "3. Abre tu navegador y ve a:"
    echo "   ${GREEN}http://localhost:$FRONTEND_PORT${NC}"
    echo ""
    echo "4. Usa estas credenciales:"
    echo "   Usuario: ${GREEN}$ADMIN_EMAIL${NC}"
    echo "   Contraseña: ${GREEN}$ADMIN_PASSWORD${NC}"
    echo ""
    echo "5. Para cerrar el túnel, presiona Ctrl+C en la terminal"
    echo ""
    echo -e "${GREEN}✅ ¡Listo para usar el sistema SLP3-K2!${NC}"
}

# Función para verificar conectividad local
test_local_access() {
    echo -e "\n${YELLOW}🔍 PROBANDO ACCESO LOCAL${NC}"
    echo "------------------------"
    
    # Esperar un momento para que el túnel se establezca
    sleep 2
    
    # Probar frontend
    if curl -s http://localhost:$FRONTEND_PORT > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Frontend localhost:$FRONTEND_PORT - OK${NC}"
    else
        echo -e "${RED}❌ Frontend localhost:$FRONTEND_PORT - No disponible${NC}"
    fi
    
    # Probar backend
    if curl -s http://localhost:$BACKEND_PORT/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Backend localhost:$BACKEND_PORT - OK${NC}"
    else
        echo -e "${RED}❌ Backend localhost:$BACKEND_PORT - No disponible${NC}"
    fi
}

# Función principal
main() {
    case "${1:-tunnel}" in
        "check")
            check_ssh
            ;;
        "tunnel")
            if check_ssh; then
                create_tunnel
            else
                echo -e "\n${RED}❌ No se puede establecer conexión SSH${NC}"
                echo "Verifica la conectividad al servidor $SERVER_IP"
                exit 1
            fi
            ;;
        "instructions")
            show_instructions
            ;;
        "test")
            test_local_access
            ;;
        "help"|"-h"|"--help")
            echo "Uso: $0 [OPCIÓN]"
            echo ""
            echo "Opciones:"
            echo "  check        - Solo verificar conexión SSH"
            echo "  tunnel       - Crear túnel SSH (default)"
            echo "  instructions - Mostrar instrucciones"
            echo "  test         - Probar acceso local"
            echo "  help         - Mostrar esta ayuda"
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
