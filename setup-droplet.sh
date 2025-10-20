#!/bin/bash

# Script completo de configuración para Digital Ocean
# Dominio: slp3-k2.mejordigital.cl

set -e

echo "🌊 Configurando SLP3-K2 en Digital Ocean..."

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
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

print_step() {
    echo -e "${BLUE}[STEP]${NC} $1"
}

# Verificar que estamos ejecutando como root o con sudo
if [ "$EUID" -ne 0 ]; then
    print_error "Este script debe ejecutarse como root o con sudo"
    exit 1
fi

print_step "1. Actualizando sistema..."
apt update && apt upgrade -y

print_step "2. Instalando dependencias básicas..."
apt install -y curl wget git nano htop ufw fail2ban

print_step "3. Configurando firewall..."
ufw allow ssh
ufw allow 80
ufw allow 443
ufw --force enable

print_step "4. Instalando Docker..."
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
rm get-docker.sh

print_step "5. Instalando Docker Compose..."
curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose

print_step "6. Configurando usuario para Docker..."
if [ -n "$SUDO_USER" ]; then
    usermod -aG docker $SUDO_USER
    print_status "Usuario $SUDO_USER agregado al grupo docker"
fi

print_step "7. Instalando certbot para SSL..."
apt install -y certbot python3-certbot-nginx

print_step "8. Configurando fail2ban..."
cat > /etc/fail2ban/jail.local << EOF
[DEFAULT]
bantime = 3600
findtime = 600
maxretry = 3

[sshd]
enabled = true
port = ssh
logpath = /var/log/auth.log
maxretry = 3
EOF

systemctl enable fail2ban
systemctl start fail2ban

print_step "9. Configurando swap (si es necesario)..."
if [ ! -f /swapfile ]; then
    fallocate -l 2G /swapfile
    chmod 600 /swapfile
    mkswap /swapfile
    swapon /swapfile
    echo '/swapfile none swap sw 0 0' >> /etc/fstab
    print_status "Swap de 2GB configurado"
fi

print_step "10. Optimizando sistema..."
# Configurar límites de archivos
echo "* soft nofile 65536" >> /etc/security/limits.conf
echo "* hard nofile 65536" >> /etc/security/limits.conf

# Configurar kernel para Docker
echo "vm.max_map_count=262144" >> /etc/sysctl.conf
sysctl -p

print_status "🎉 Configuración básica completada!"
print_status "Próximos pasos:"
print_status "1. Reinicia la sesión para aplicar los cambios de grupo Docker"
print_status "2. Clona el repositorio: git clone https://github.com/jprecule/slp3-k2.git"
print_status "3. Configura las variables de entorno en .env.prod"
print_status "4. Ejecuta ./deploy.sh"
print_status "5. Ejecuta ./setup-ssl.sh"

print_warning "IMPORTANTE: Reinicia tu sesión SSH para que los cambios de grupo Docker tomen efecto"
print_warning "Luego ejecuta: newgrp docker"

print_status "Información del sistema:"
print_status "  - IP Pública: $(curl -s ifconfig.me)"
print_status "  - Memoria: $(free -h | grep Mem | awk '{print $2}')"
print_status "  - Disco: $(df -h / | tail -1 | awk '{print $2}')"
print_status "  - Docker: $(docker --version)"
print_status "  - Docker Compose: $(docker-compose --version)"
