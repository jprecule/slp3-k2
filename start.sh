#!/bin/bash

# SLP3-K2 - Script de Inicio
# Este script facilita el inicio del sistema SLP3-K2

set -e

echo "🚀 Sistema LP3 v.K2-0.1 - Sistema de Landing Pages"
echo "======================================"

# Función para mostrar ayuda
show_help() {
    echo "Uso: $0 [comando]"
    echo ""
    echo "Comandos disponibles:"
    echo "  start     - Iniciar el sistema completo con Docker Compose"
    echo "  stop      - Detener el sistema"
    echo "  restart   - Reiniciar el sistema"
    echo "  logs      - Ver logs del sistema"
    echo "  status    - Ver estado de los servicios"
    echo "  clean     - Limpiar contenedores y volúmenes"
    echo "  dev       - Iniciar en modo desarrollo"
    echo "  build     - Construir imágenes Docker"
    echo "  help      - Mostrar esta ayuda"
    echo ""
    echo "Ejemplos:"
    echo "  $0 start"
    echo "  $0 logs"
    echo "  $0 dev"
}

# Función para verificar Docker
check_docker() {
    if ! command -v docker &> /dev/null; then
        echo "❌ Docker no está instalado"
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        echo "❌ Docker Compose no está instalado"
        exit 1
    fi
}

# Función para iniciar el sistema
start_system() {
    echo "🔄 Iniciando Sistema LP3 v.K2-0.1..."
    check_docker
    
    # Verificar si existe .env
    if [ ! -f .env ]; then
        echo "⚠️  Archivo .env no encontrado, copiando desde env.example"
        cp env.example .env
        echo "📝 Por favor, edita el archivo .env con tus configuraciones"
    fi
    
    docker-compose up -d
    echo "✅ Sistema iniciado correctamente"
    echo ""
    echo "🌐 Servicios disponibles:"
    echo "  Frontend: http://localhost:3001"
    echo "  Backend:  http://localhost:8000"
    echo "  API Docs: http://localhost:8000/docs"
    echo "  Database: localhost:5432"
}

# Función para detener el sistema
stop_system() {
    echo "🛑 Deteniendo Sistema LP3 v.K2-0.1..."
    docker-compose down
    echo "✅ Sistema detenido"
}

# Función para reiniciar el sistema
restart_system() {
    echo "🔄 Reiniciando Sistema LP3 v.K2-0.1..."
    stop_system
    start_system
}

# Función para ver logs
show_logs() {
    echo "📋 Mostrando logs del sistema..."
    docker-compose logs -f
}

# Función para ver estado
show_status() {
    echo "📊 Estado de los servicios:"
    docker-compose ps
}

# Función para limpiar
clean_system() {
    echo "🧹 Limpiando sistema..."
    docker-compose down -v --remove-orphans
    docker system prune -f
    echo "✅ Sistema limpiado"
}

# Función para modo desarrollo
dev_mode() {
    echo "🔧 Iniciando en modo desarrollo..."
    check_docker
    
    # Iniciar solo base de datos y Redis
    docker-compose up -d postgres redis
    
    echo "✅ Servicios de desarrollo iniciados"
    echo ""
    echo "Para iniciar el backend:"
    echo "  cd backend && pip install -r requirements.txt && uvicorn src.app.main:app --reload"
    echo ""
    echo "Para iniciar el frontend:"
    echo "  cd frontend && npm install && npm run dev"
}

# Función para construir imágenes
build_images() {
    echo "🔨 Construyendo imágenes Docker..."
    docker-compose build
    echo "✅ Imágenes construidas"
}

# Función principal
main() {
    case "${1:-help}" in
        start)
            start_system
            ;;
        stop)
            stop_system
            ;;
        restart)
            restart_system
            ;;
        logs)
            show_logs
            ;;
        status)
            show_status
            ;;
        clean)
            clean_system
            ;;
        dev)
            dev_mode
            ;;
        build)
            build_images
            ;;
        help|--help|-h)
            show_help
            ;;
        *)
            echo "❌ Comando desconocido: $1"
            echo ""
            show_help
            exit 1
            ;;
    esac
}

# Ejecutar función principal
main "$@"
