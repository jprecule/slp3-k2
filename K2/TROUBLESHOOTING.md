# Troubleshooting Guide

Guía completa para resolver problemas comunes del Project Starter Kit.

## 📋 Tabla de Contenidos

- [Problemas de Instalación](#problemas-de-instalación)
- [Problemas de Configuración](#problemas-de-configuración)
- [Problemas de Validación](#problemas-de-validación)
- [Problemas de Generación](#problemas-de-generación)
- [Problemas de Docker](#problemas-de-docker)
- [Problemas de Dependencias](#problemas-de-dependencias)
- [Problemas de Permisos](#problemas-de-permisos)
- [Problemas de Red](#problemas-de-red)
- [Problemas de Rendimiento](#problemas-de-rendimiento)

## 🔧 Problemas de Instalación

### Error: "Python not found"

**Síntomas:**
```bash
python: command not found
```

**Soluciones:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip

# macOS
brew install python3

# Windows
# Descargar desde python.org
```

**Verificación:**
```bash
python3 --version  # Debe ser 3.11+
```

### Error: "Node.js not found"

**Síntomas:**
```bash
node: command not found
```

**Soluciones:**
```bash
# Ubuntu/Debian
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# macOS
brew install node

# Windows
# Descargar desde nodejs.org
```

**Verificación:**
```bash
node --version  # Debe ser 18+
npm --version
```

### Error: "Docker not found"

**Síntomas:**
```bash
docker: command not found
```

**Soluciones:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker $USER

# macOS
brew install docker docker-compose

# Windows
# Descargar Docker Desktop
```

**Verificación:**
```bash
docker --version
docker-compose --version
```

## ⚙️ Problemas de Configuración

### Error: "FileNotFoundError: data-model.json"

**Síntomas:**
```bash
FileNotFoundError: [Errno 2] No such file or directory: '01-TEMPLATES/data-model.json'
```

**Soluciones:**
```bash
# Crear archivo desde template mínimo
cp 01-TEMPLATES/data-model-minimal.json 01-TEMPLATES/data-model.json

# O desde template completo
cp 01-TEMPLATES/data-model-example.json 01-TEMPLATES/data-model.json

# Editar el archivo con tu configuración
nano 01-TEMPLATES/data-model.json
```

### Error: "ValidationError: 'project' is a required property"

**Síntomas:**
```bash
ValidationError: 'project' is a required property
```

**Soluciones:**
```bash
# Verificar estructura del archivo
cat 01-TEMPLATES/data-model.json | jq '.project'

# Si no existe, agregar:
{
  "project": {
    "name": "Mi Proyecto",
    "version": "1.0.0",
    "description": "Descripción del proyecto"
  },
  "entities": []
}
```

### Error: "Invalid JSON format"

**Síntomas:**
```bash
json.decoder.JSONDecodeError: Expecting ',' delimiter
```

**Soluciones:**
```bash
# Validar JSON
python -m json.tool 01-TEMPLATES/data-model.json

# Usar herramienta online
# https://jsonlint.com/

# Verificar comas y llaves
```

## 🔍 Problemas de Validación

### Error: "Schema validation failed"

**Síntomas:**
```bash
ValidationError: 'entities' is a required property
```

**Soluciones:**
```bash
# Verificar schema
python 02-SCHEMAS/validator.py --verbose

# Revisar archivo de schema
cat 02-SCHEMAS/data-model.schema.json | jq '.required'

# Corregir archivo de datos
```

### Error: "Cross-reference validation failed"

**Síntomas:**
```bash
Error: Entity 'User' referenced in UI but not defined in data model
```

**Soluciones:**
```bash
# Verificar entidades en data-model.json
cat 01-TEMPLATES/data-model.json | jq '.entities[].name'

# Verificar referencias en ui-specification.json
cat 01-TEMPLATES/ui-specification.json | jq '.pages[].entity'

# Corregir inconsistencias
```

## 🏗️ Problemas de Generación

### Error: "ModuleNotFoundError: No module named 'naming_utils'"

**Síntomas:**
```bash
ModuleNotFoundError: No module named 'naming_utils'
```

**Soluciones:**
```bash
# Verificar que estás en el directorio correcto
pwd  # Debe ser PROJECT_STARTER_KIT

# Verificar que el archivo existe
ls 04-GENERATORS/naming_utils.py

# Ejecutar desde el directorio correcto
cd 04-GENERATORS
python generate-types-from-model.py
```

### Error: "Permission denied"

**Síntomas:**
```bash
PermissionError: [Errno 13] Permission denied: 'types/'
```

**Soluciones:**
```bash
# Verificar permisos
ls -la types/

# Cambiar permisos
chmod 755 types/

# Crear directorio si no existe
mkdir -p types/
```

### Error: "Output directory not writable"

**Síntomas:**
```bash
OSError: [Errno 30] Read-only file system
```

**Soluciones:**
```bash
# Verificar espacio en disco
df -h

# Verificar permisos del directorio
ls -la

# Cambiar directorio de salida
python generate-types-from-model.py --output /tmp/types/
```

## 🐳 Problemas de Docker

### Error: "Cannot connect to Docker daemon"

**Síntomas:**
```bash
Cannot connect to the Docker daemon at unix:///var/run/docker.sock
```

**Soluciones:**
```bash
# Iniciar Docker
sudo systemctl start docker

# Verificar estado
sudo systemctl status docker

# Agregar usuario al grupo docker
sudo usermod -aG docker $USER
# Reiniciar sesión
```

### Error: "Port already in use"

**Síntomas:**
```bash
bind: address already in use
```

**Soluciones:**
```bash
# Verificar puertos en uso
netstat -tulpn | grep :8000
netstat -tulpn | grep :3001

# Cambiar puertos en configuración
# Editar 01-TEMPLATES/project-config.json
{
  "api_config": {
    "port": 8001  # Cambiar de 8000 a 8001
  },
  "frontend_config": {
    "port": 3002  # Cambiar de 3001 a 3002
  }
}
```

### Error: "Container failed to start"

**Síntomas:**
```bash
ERROR: for backend  Cannot start service backend
```

**Soluciones:**
```bash
# Verificar logs
docker-compose logs backend

# Verificar configuración
docker-compose config

# Reconstruir contenedores
docker-compose down
docker-compose build --no-cache
docker-compose up
```

## 📦 Problemas de Dependencias

### Error: "pip install failed"

**Síntomas:**
```bash
ERROR: Could not find a version that satisfies the requirement
```

**Soluciones:**
```bash
# Actualizar pip
pip install --upgrade pip

# Instalar con verbose
pip install -r requirements.txt -v

# Instalar una por una
pip install fastapi
pip install uvicorn
# etc.
```

### Error: "npm install failed"

**Síntomas:**
```bash
npm ERR! code ENOENT
```

**Soluciones:**
```bash
# Limpiar cache
npm cache clean --force

# Eliminar node_modules
rm -rf node_modules package-lock.json

# Reinstalar
npm install

# Usar yarn como alternativa
yarn install
```

### Error: "Version conflict"

**Síntomas:**
```bash
ERROR: pip's dependency resolver does not currently take into account all the packages
```

**Soluciones:**
```bash
# Usar entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows

# Instalar en entorno virtual
pip install -r requirements.txt
```

## 🔐 Problemas de Permisos

### Error: "Permission denied"

**Síntomas:**
```bash
PermissionError: [Errno 13] Permission denied
```

**Soluciones:**
```bash
# Verificar permisos
ls -la

# Cambiar permisos
chmod 755 archivo.py
chmod 644 archivo.json

# Cambiar propietario
sudo chown $USER:$USER archivo.py
```

### Error: "Cannot write to directory"

**Síntomas:**
```bash
OSError: [Errno 30] Read-only file system
```

**Soluciones:**
```bash
# Verificar montaje
mount | grep "ro,"

# Remontar como lectura-escritura
sudo mount -o remount,rw /

# Verificar espacio en disco
df -h
```

## 🌐 Problemas de Red

### Error: "Connection refused"

**Síntomas:**
```bash
ConnectionRefusedError: [Errno 111] Connection refused
```

**Soluciones:**
```bash
# Verificar servicios
sudo systemctl status postgresql
sudo systemctl status nginx

# Verificar puertos
netstat -tulpn | grep :5432
netstat -tulpn | grep :80

# Verificar firewall
sudo ufw status
```

### Error: "DNS resolution failed"

**Síntomas:**
```bash
NameResolutionError: [Errno -2] Name or service not known
```

**Soluciones:**
```bash
# Verificar DNS
nslookup google.com

# Cambiar DNS
echo "nameserver 8.8.8.8" | sudo tee /etc/resolv.conf

# Verificar conectividad
ping google.com
```

## ⚡ Problemas de Rendimiento

### Error: "Out of memory"

**Síntomas:**
```bash
MemoryError: Unable to allocate array
```

**Soluciones:**
```bash
# Verificar memoria
free -h

# Aumentar swap
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

# Optimizar Docker
docker system prune -a
```

### Error: "Process timeout"

**Síntomas:**
```bash
TimeoutError: Process timed out
```

**Soluciones:**
```bash
# Aumentar timeout en configuración
# Editar 01-TEMPLATES/project-config.json
{
  "testing_config": {
    "backend": {
      "test_timeout": 60  # Aumentar de 30 a 60
    }
  }
}

# Usar procesos en paralelo
python -m pytest -n auto
```

## 🆘 Obtener Ayuda

### Antes de Pedir Ayuda

1. **Revisa esta guía** - Busca tu problema específico
2. **Ejecuta validación** - `python 02-SCHEMAS/validator.py`
3. **Revisa logs** - Busca mensajes de error específicos
4. **Verifica configuración** - Asegúrate de seguir las reglas de oro

### Información para Reportar

```bash
# Información del sistema
uname -a
python --version
node --version
docker --version

# Estado del proyecto
python 02-SCHEMAS/validator.py --verbose

# Logs de error
python init_project.py 2>&1 | tee error.log
```

### Canales de Ayuda

- **Issues**: Para bugs y problemas técnicos
- **Discussions**: Para preguntas y dudas
- **Documentación**: Revisa README.md y guías
- **Ejemplos**: Consulta templates en 01-TEMPLATES/

### Comandos de Diagnóstico

```bash
# Verificar instalación
python --version && node --version && docker --version

# Verificar configuración
python 02-SCHEMAS/validator.py

# Verificar generadores
python 04-GENERATORS/generate-types-from-model.py --help

# Verificar tests
python run_tests.py

# Verificar Docker
docker-compose config
docker-compose ps
```

---

## 📝 Notas Adicionales

- **Siempre** usa entornos virtuales para Python
- **Verifica** que tienes permisos de escritura en el directorio del proyecto
- **Mantén** las dependencias actualizadas
- **Revisa** los logs para información detallada de errores
- **Usa** `--verbose` para obtener más información de los comandos

Si tu problema no está en esta guía, por favor crea un issue con la información de diagnóstico completa.
