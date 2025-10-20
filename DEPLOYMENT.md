# 🚀 Deployment SLP3-K2 en Digital Ocean

## 📋 Información del Deployment

- **Dominio:** slp3-k2.mejordigital.cl
- **Servidor:** Digital Ocean Droplet
- **Tecnologías:** Docker, Nginx, PostgreSQL, Redis
- **SSL:** Let's Encrypt

## 🛠️ Configuración Inicial

### 1. Preparar la Droplet

```bash
# Actualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Instalar Git
sudo apt install git -y
```

### 2. Clonar el Repositorio

```bash
git clone https://github.com/jprecule/slp3-k2.git
cd slp3-k2
```

### 3. Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp env.prod.example .env.prod

# Editar con tus valores reales
nano .env.prod
```

**Variables importantes a configurar:**
- `POSTGRES_PASSWORD`: Password seguro para PostgreSQL
- `SECRET_KEY`: Clave secreta para JWT (generar una segura)
- `SENDGRID_API_KEY`: API key de SendGrid
- `SENDGRID_DEFAULT_FROM_EMAIL`: Email de envío
- `BREVO_API_KEY`: API key de Brevo (si usas Brevo)

### 4. Configurar DNS

En tu proveedor de DNS, configura:
- `A` record: `slp3-k2.mejordigital.cl` → IP de tu droplet
- `A` record: `www.slp3-k2.mejordigital.cl` → IP de tu droplet

## 🚀 Deployment

### 1. Ejecutar Deployment

```bash
./deploy.sh
```

Este script:
- Construye las imágenes de producción
- Inicia todos los servicios
- Verifica que estén funcionando
- Muestra el estado del sistema

### 2. Configurar SSL

```bash
./setup-ssl.sh
```

Este script:
- Instala certbot
- Obtiene certificados SSL de Let's Encrypt
- Configura nginx con SSL
- Configura renovación automática

## 📊 Verificación del Sistema

### URLs de Verificación

- **Frontend:** https://slp3-k2.mejordigital.cl
- **Backend API:** https://slp3-k2.mejordigital.cl/api
- **Health Check:** https://slp3-k2.mejordigital.cl/health

### Comandos Útiles

```bash
# Ver logs de todos los servicios
docker-compose -f docker-compose.prod.yml logs -f

# Ver logs de un servicio específico
docker-compose -f docker-compose.prod.yml logs -f backend

# Ver estado de los servicios
docker-compose -f docker-compose.prod.yml ps

# Reiniciar un servicio
docker-compose -f docker-compose.prod.yml restart backend

# Detener todos los servicios
docker-compose -f docker-compose.prod.yml down

# Actualizar el sistema
git pull
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml up -d
```

## 🔧 Mantenimiento

### Renovación de Certificados SSL

Los certificados se renuevan automáticamente, pero puedes hacerlo manualmente:

```bash
certbot renew
docker-compose -f docker-compose.prod.yml restart nginx
```

### Backup de Base de Datos

```bash
# Crear backup
docker-compose -f docker-compose.prod.yml exec postgres pg_dump -U slp3_user_prod slp3_k2_prod > backup_$(date +%Y%m%d_%H%M%S).sql

# Restaurar backup
docker-compose -f docker-compose.prod.yml exec -T postgres psql -U slp3_user_prod -d slp3_k2_prod < backup_file.sql
```

### Monitoreo

```bash
# Ver uso de recursos
docker stats

# Ver espacio en disco
df -h

# Ver logs del sistema
journalctl -f
```

## 🚨 Solución de Problemas

### Problema: Servicios no inician

```bash
# Ver logs detallados
docker-compose -f docker-compose.prod.yml logs

# Verificar configuración
docker-compose -f docker-compose.prod.yml config

# Reiniciar todo
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml up -d
```

### Problema: SSL no funciona

```bash
# Verificar certificados
ls -la nginx/ssl/

# Renovar certificados
certbot renew --force-renewal

# Reiniciar nginx
docker-compose -f docker-compose.prod.yml restart nginx
```

### Problema: Base de datos no conecta

```bash
# Verificar estado de PostgreSQL
docker-compose -f docker-compose.prod.yml exec postgres pg_isready -U slp3_user_prod

# Ver logs de PostgreSQL
docker-compose -f docker-compose.prod.yml logs postgres

# Reiniciar PostgreSQL
docker-compose -f docker-compose.prod.yml restart postgres
```

## 📞 Soporte

Si tienes problemas con el deployment:

1. Revisa los logs: `docker-compose -f docker-compose.prod.yml logs -f`
2. Verifica la configuración: `docker-compose -f docker-compose.prod.yml config`
3. Consulta este README
4. Contacta al equipo de desarrollo

## 🔄 Actualizaciones

Para actualizar el sistema:

```bash
# 1. Hacer backup de la base de datos
docker-compose -f docker-compose.prod.yml exec postgres pg_dump -U slp3_user_prod slp3_k2_prod > backup_$(date +%Y%m%d_%H%M%S).sql

# 2. Actualizar código
git pull

# 3. Reconstruir y reiniciar
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml up -d

# 4. Verificar que todo funciona
curl -f https://slp3-k2.mejordigital.cl/health
```

---

**¡El sistema SLP3-K2 está listo para producción en Digital Ocean!** 🎉
