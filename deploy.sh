#!/bin/bash

# Script de deployment para SLP3-K2 en Digital Ocean
# Dominio: slp3-k2.mejordigital.cl

set -e

echo "🚀 Iniciando deployment de SLP3-K2 en Digital Ocean..."

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Función para imprimir mensajes
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Verificar que estamos en el directorio correcto
if [ ! -f "docker-compose.prod.yml" ]; then
    print_error "No se encontró docker-compose.prod.yml. Ejecuta este script desde la raíz del proyecto."
    exit 1
fi

# Verificar que existe el archivo de variables de entorno
if [ ! -f ".env.prod" ]; then
    print_warning "No se encontró .env.prod. Creando desde ejemplo..."
    cp env.prod.example .env.prod
    print_warning "Por favor, edita .env.prod con tus valores reales antes de continuar."
    exit 1
fi

# Verificar que Docker está instalado
if ! command -v docker &> /dev/null; then
    print_error "Docker no está instalado. Instálalo primero."
    exit 1
fi

# Verificar que Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    print_error "Docker Compose no está instalado. Instálalo primero."
    exit 1
fi

print_status "Deteniendo contenedores existentes..."
docker-compose -f docker-compose.prod.yml down

print_status "Limpiando imágenes antiguas..."
docker system prune -f

print_status "Construyendo imágenes de producción..."
docker-compose -f docker-compose.prod.yml build --no-cache

print_status "Iniciando servicios..."
docker-compose -f docker-compose.prod.yml up -d

print_status "Esperando que los servicios estén listos..."
sleep 30

# Verificar que los servicios están funcionando
print_status "Verificando estado de los servicios..."

# Verificar PostgreSQL
if docker-compose -f docker-compose.prod.yml exec -T postgres pg_isready -U slp3_user_prod -d slp3_k2_prod; then
    print_status "✅ PostgreSQL está funcionando"
else
    print_error "❌ PostgreSQL no está funcionando"
fi

# Verificar Backend
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    print_status "✅ Backend está funcionando"
else
    print_error "❌ Backend no está funcionando"
fi

# Verificar Frontend
if curl -f http://localhost:3000 > /dev/null 2>&1; then
    print_status "✅ Frontend está funcionando"
else
    print_error "❌ Frontend no está funcionando"
fi

print_status "🎉 Deployment completado!"
print_status "El sistema está disponible en:"
print_status "  - Frontend: http://localhost:3000"
print_status "  - Backend API: http://localhost:8000"
print_status "  - Health Check: http://localhost:8000/health"

print_status "Para configurar el dominio slp3-k2.mejordigital.cl:"
print_status "1. Configura el DNS para apuntar a esta IP"
print_status "2. Instala certificados SSL"
print_status "3. Configura Nginx para el dominio"

print_status "Para ver los logs:"
print_status "  docker-compose -f docker-compose.prod.yml logs -f"

print_status "Para detener los servicios:"
print_status "  docker-compose -f docker-compose.prod.yml down"
