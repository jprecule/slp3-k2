#!/bin/bash

# Script para configurar SSL con Let's Encrypt en Digital Ocean
# Dominio: slp3-k2.mejordigital.cl

set -e

echo "🔒 Configurando SSL con Let's Encrypt para slp3-k2.mejordigital.cl..."

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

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

# Verificar que certbot está instalado
if ! command -v certbot &> /dev/null; then
    print_status "Instalando certbot..."
    apt-get update
    apt-get install -y certbot python3-certbot-nginx
fi

# Crear directorio para certificados SSL
mkdir -p nginx/ssl

print_status "Obteniendo certificado SSL con Let's Encrypt..."

# Detener nginx temporalmente para obtener el certificado
docker-compose -f docker-compose.prod.yml stop nginx

# Obtener certificado
certbot certonly --standalone \
    --email jeanpierre.recule@gmail.com \
    --agree-tos \
    --no-eff-email \
    -d slp3-k2.mejordigital.cl \
    -d www.slp3-k2.mejordigital.cl

# Copiar certificados al directorio del proyecto
cp /etc/letsencrypt/live/slp3-k2.mejordigital.cl/fullchain.pem nginx/ssl/cert.pem
cp /etc/letsencrypt/live/slp3-k2.mejordigital.cl/privkey.pem nginx/ssl/key.pem

# Configurar permisos
chmod 644 nginx/ssl/cert.pem
chmod 600 nginx/ssl/key.pem

print_status "✅ Certificados SSL obtenidos y copiados"

# Reiniciar nginx con SSL
print_status "Reiniciando nginx con SSL..."
docker-compose -f docker-compose.prod.yml up -d nginx

print_status "🎉 SSL configurado exitosamente!"
print_status "El sitio está disponible en:"
print_status "  - https://slp3-k2.mejordigital.cl"
print_status "  - https://www.slp3-k2.mejordigital.cl"

print_status "Para renovar automáticamente los certificados:"
print_status "1. Agrega este cron job:"
print_status "   0 12 * * * /usr/bin/certbot renew --quiet && docker-compose -f /home/jpri/dev/SLP3-K2/docker-compose.prod.yml restart nginx"
print_status "2. O ejecuta manualmente:"
print_status "   certbot renew && docker-compose -f docker-compose.prod.yml restart nginx"
