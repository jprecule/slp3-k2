# 🌊 Instrucciones para Digital Ocean - SLP3-K2

## 📋 Pasos para Publicar en Digital Ocean

### 1. Crear Droplet en Digital Ocean

1. **Accede a Digital Ocean:**
   - Ve a https://cloud.digitalocean.com/
   - Inicia sesión en tu cuenta

2. **Crear nueva Droplet:**
   - Click en "Create" → "Droplets"
   - **Imagen:** Ubuntu 22.04 LTS
   - **Plan:** Basic (mínimo 2GB RAM, 1 CPU)
   - **Región:** Elige la más cercana a tu audiencia
   - **Autenticación:** SSH Key (recomendado) o Password
   - **Hostname:** slp3-k2-prod
   - **Etiquetas:** slp3-k2, production

3. **Configurar Dominio:**
   - Ve a "Networking" → "Domains"
   - Agrega el dominio: `slp3-k2.mejordigital.cl`
   - Configura los registros DNS:
     - `A` record: `@` → IP de tu droplet
     - `A` record: `www` → IP de tu droplet

### 2. Conectar a la Droplet

```bash
# Conectar por SSH
ssh root@TU_IP_DROPLET

# O si usas clave SSH
ssh -i ~/.ssh/tu_clave root@TU_IP_DROPLET
```

### 3. Configurar la Droplet

```bash
# Descargar y ejecutar script de configuración
wget https://raw.githubusercontent.com/jprecule/slp3-k2/main/setup-droplet.sh
chmod +x setup-droplet.sh
sudo ./setup-droplet.sh
```

### 4. Clonar el Repositorio

```bash
# Clonar el proyecto
git clone https://github.com/jprecule/slp3-k2.git
cd slp3-k2
```

### 5. Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp env.prod.example .env.prod

# Editar con tus valores
nano .env.prod
```

**Configuración mínima requerida:**
```bash
# Base de datos
POSTGRES_PASSWORD=tu_password_muy_seguro_aqui

# Backend
SECRET_KEY=tu_secret_key_muy_seguro_aqui

# Email (configura al menos uno)
SENDGRID_API_KEY=tu_sendgrid_api_key
SENDGRID_DEFAULT_FROM_EMAIL=noreply@slp3-k2.mejordigital.cl
SENDGRID_DEFAULT_FROM_NAME=Sistema SLP3-K2
SENDGRID_ENABLED=true

# Proveedor activo
EMAIL_PROVIDER_ACTIVE=sendgrid
```

### 6. Desplegar la Aplicación

```bash
# Ejecutar deployment
./deploy.sh
```

### 7. Configurar SSL

```bash
# Configurar SSL con Let's Encrypt
./setup-ssl.sh
```

### 8. Verificar el Deployment

```bash
# Verificar que todo funciona
curl -f https://slp3-k2.mejordigital.cl/health

# Ver logs
docker-compose -f docker-compose.prod.yml logs -f
```

## 🔧 Configuración Adicional

### Configurar Renovación Automática de SSL

```bash
# Agregar cron job para renovación automática
crontab -e

# Agregar esta línea:
0 12 * * * /usr/bin/certbot renew --quiet && cd /root/slp3-k2 && docker-compose -f docker-compose.prod.yml restart nginx
```

### Configurar Backup Automático

```bash
# Crear script de backup
cat > /root/backup-slp3k2.sh << 'EOF'
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/root/backups"
mkdir -p $BACKUP_DIR

# Backup de base de datos
cd /root/slp3-k2
docker-compose -f docker-compose.prod.yml exec -T postgres pg_dump -U slp3_user_prod slp3_k2_prod > $BACKUP_DIR/slp3k2_db_$DATE.sql

# Backup de archivos
tar -czf $BACKUP_DIR/slp3k2_files_$DATE.tar.gz -C /root/slp3-k2 nginx/ssl .env.prod

# Limpiar backups antiguos (mantener últimos 7 días)
find $BACKUP_DIR -name "slp3k2_*" -mtime +7 -delete

echo "Backup completado: $DATE"
EOF

chmod +x /root/backup-slp3k2.sh

# Agregar cron job para backup diario
crontab -e
# Agregar: 0 2 * * * /root/backup-slp3k2.sh
```

### Configurar Monitoreo

```bash
# Instalar herramientas de monitoreo
apt install -y htop iotop nethogs

# Crear script de monitoreo
cat > /root/monitor-slp3k2.sh << 'EOF'
#!/bin/bash
echo "=== SLP3-K2 Status ==="
echo "Fecha: $(date)"
echo "Uptime: $(uptime)"
echo "Memoria: $(free -h | grep Mem)"
echo "Disco: $(df -h / | tail -1)"
echo "Docker: $(docker-compose -f /root/slp3-k2/docker-compose.prod.yml ps)"
echo "SSL: $(certbot certificates | grep slp3-k2.mejordigital.cl)"
EOF

chmod +x /root/monitor-slp3k2.sh
```

## 🚨 Solución de Problemas Comunes

### Problema: No se puede conectar por SSH

```bash
# Verificar que el puerto 22 está abierto
ufw status

# Si no está abierto:
ufw allow ssh
ufw reload
```

### Problema: Docker no funciona

```bash
# Verificar que Docker está instalado
docker --version

# Si no está instalado:
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
```

### Problema: SSL no funciona

```bash
# Verificar que el dominio apunta a la IP correcta
nslookup slp3-k2.mejordigital.cl

# Verificar certificados
certbot certificates

# Renovar certificados
certbot renew --force-renewal
```

### Problema: Aplicación no carga

```bash
# Verificar logs
docker-compose -f docker-compose.prod.yml logs -f

# Verificar estado de servicios
docker-compose -f docker-compose.prod.yml ps

# Reiniciar servicios
docker-compose -f docker-compose.prod.yml restart
```

## 📊 URLs de Verificación

Una vez desplegado, verifica que estas URLs funcionan:

- **Frontend:** https://slp3-k2.mejordigital.cl
- **Backend API:** https://slp3-k2.mejordigital.cl/api
- **Health Check:** https://slp3-k2.mejordigital.cl/health
- **Documentación API:** https://slp3-k2.mejordigital.cl/docs

## 🔄 Actualizaciones

Para actualizar la aplicación:

```bash
cd /root/slp3-k2

# Hacer backup
./backup-slp3k2.sh

# Actualizar código
git pull

# Reconstruir y reiniciar
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml up -d

# Verificar que funciona
curl -f https://slp3-k2.mejordigital.cl/health
```

## 📞 Soporte

Si tienes problemas:

1. Revisa los logs: `docker-compose -f docker-compose.prod.yml logs -f`
2. Verifica el estado: `docker-compose -f docker-compose.prod.yml ps`
3. Ejecuta el monitor: `./monitor-slp3k2.sh`
4. Consulta este archivo
5. Contacta al equipo de desarrollo

---

**¡Tu sistema SLP3-K2 estará funcionando en https://slp3-k2.mejordigital.cl!** 🎉
