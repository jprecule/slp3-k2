# 📦 Guía de Instalación - Project Starter Kit

## 🎯 Requisitos Previos

### Sistema Operativo
- **Linux**: Ubuntu 20.04+ / CentOS 8+ / Debian 11+
- **macOS**: 10.15+ (Catalina o superior)
- **Windows**: Windows 10+ con WSL2 (recomendado)

### Software Requerido
- **Python**: 3.11+ (recomendado 3.11.7)
- **Node.js**: 18+ (recomendado 18.17.0)
- **npm**: 9+ (incluido con Node.js)
- **Docker**: 24.0+ (recomendado)
- **Docker Compose**: 2.21+ (recomendado)
- **Git**: 2.30+ (para clonar repositorios)

### Hardware Mínimo
- **RAM**: 8GB (recomendado 16GB)
- **CPU**: 4 cores (recomendado 8 cores)
- **Disco**: 10GB libres (recomendado 20GB SSD)

---

## 🚀 Instalación Paso a Paso

### Paso 1: Verificar Requisitos

```bash
# Verificar Python
python3 --version
# Debe mostrar: Python 3.11.x o superior

# Verificar Node.js
node --version
# Debe mostrar: v18.x.x o superior

# Verificar npm
npm --version
# Debe mostrar: 9.x.x o superior

# Verificar Docker
docker --version
# Debe mostrar: Docker version 24.x.x o superior

# Verificar Docker Compose
docker-compose --version
# Debe mostrar: Docker Compose version 2.21.x o superior
```

### Paso 2: Clonar el Repositorio

```bash
# Clonar el Project Starter Kit
git clone https://github.com/your-org/project-starter-kit.git
cd project-starter-kit

# O si ya tienes el kit localmente
cd /ruta/a/tu/project-starter-kit
```

### Paso 3: Instalar Dependencias Python

```bash
# Crear entorno virtual (recomendado)
python3 -m venv venv

# Activar entorno virtual
# En Linux/macOS:
source venv/bin/activate
# En Windows:
# venv\Scripts\activate

# Actualizar pip
pip install --upgrade pip

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 4: Instalar Dependencias Node.js

```bash
# Instalar dependencias del frontend
npm install

# O si prefieres yarn:
# yarn install
```

### Paso 5: Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar variables de entorno
nano .env
# o
vim .env
```

**Variables mínimas requeridas en `.env`:**
```bash
# Base de datos
DB_NAME=mi_proyecto
DB_USER=postgres
DB_PASSWORD=password123

# JWT
JWT_SECRET_KEY=tu_secret_key_muy_seguro_aqui

# Proyecto
PROJECT_NAME=Mi Proyecto
```

### Paso 6: Configurar Base de Datos

```bash
# Opción 1: Usar Docker (recomendado)
docker-compose up -d postgres

# Opción 2: Instalar PostgreSQL localmente
# Ubuntu/Debian:
sudo apt update
sudo apt install postgresql postgresql-contrib

# macOS con Homebrew:
brew install postgresql
brew services start postgresql

# Crear base de datos
sudo -u postgres createdb mi_proyecto
```

### Paso 7: Validar Instalación

```bash
# Verificar que los generadores funcionen
python 04-GENERATORS/validate-coherence.py --verbose

# Verificar que los templates sean válidos
python 02-SCHEMAS/validator.py 01-TEMPLATES/data-model-minimal.json

# Ejecutar tests básicos
python -m pytest tests/ -v
```

---

## 🔧 Configuración Avanzada

### Configuración de Desarrollo

```bash
# Configurar pre-commit hooks
pre-commit install

# Configurar linting automático
npm run lint:fix

# Configurar formateo automático
npm run format
```

### Configuración de IDE

#### Visual Studio Code
```bash
# Instalar extensiones recomendadas
code --install-extension ms-python.python
code --install-extension ms-python.flake8
code --install-extension ms-python.black-formatter
code --install-extension bradlc.vscode-tailwindcss
code --install-extension esbenp.prettier-vscode
```

#### PyCharm
1. Configurar Python interpreter: `File > Settings > Project > Python Interpreter`
2. Configurar Black formatter: `File > Settings > Tools > External Tools`
3. Configurar ESLint: `File > Settings > Languages & Frameworks > JavaScript > Code Quality Tools > ESLint`

### Configuración de Docker

```bash
# Construir todas las imágenes
docker-compose build

# Ejecutar servicios en desarrollo
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar servicios
docker-compose down
```

---

## 🧪 Verificación de Instalación

### Test de Funcionalidad Básica

```bash
# 1. Verificar generadores
python 04-GENERATORS/generate-types-from-model.py --input 01-TEMPLATES/data-model-minimal.json --output /tmp/test-types
python 04-GENERATORS/generate-api-from-model.py --input 01-TEMPLATES/data-model-minimal.json --output /tmp/test-api
python 04-GENERATORS/generate-schemas-from-model.py --input 01-TEMPLATES/data-model-minimal.json --output /tmp/test-schemas

# 2. Verificar validación
python 02-SCHEMAS/validator.py 01-TEMPLATES/data-model-minimal.json
python 02-SCHEMAS/validator.py 01-TEMPLATES/project-config-minimal.json
python 02-SCHEMAS/validator.py 01-TEMPLATES/ui-specification-minimal.json

# 3. Verificar coherencia
python 04-GENERATORS/validate-coherence.py --verbose
```

### Test de Integración

```bash
# Ejecutar tests completos
python -m pytest tests/ -v --cov=app --cov-report=html

# Verificar frontend
npm run test
npm run type-check
npm run build
```

---

## 🚨 Resolución de Problemas

### Problema: Python no encontrado
```bash
# Solución: Instalar Python 3.11+
# Ubuntu/Debian:
sudo apt update
sudo apt install python3.11 python3.11-venv python3.11-pip

# macOS:
brew install python@3.11

# Windows:
# Descargar desde python.org
```

### Problema: Node.js no encontrado
```bash
# Solución: Instalar Node.js 18+
# Ubuntu/Debian:
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# macOS:
brew install node@18

# Windows:
# Descargar desde nodejs.org
```

### Problema: Docker no funciona
```bash
# Verificar que Docker esté ejecutándose
sudo systemctl status docker

# Iniciar Docker si está parado
sudo systemctl start docker

# Agregar usuario al grupo docker
sudo usermod -aG docker $USER
# Reiniciar sesión después de esto
```

### Problema: Puerto ocupado
```bash
# Verificar puertos en uso
netstat -tulpn | grep :8000
netstat -tulpn | grep :3001
netstat -tulpn | grep :5432

# Cambiar puertos en .env si es necesario
echo "BACKEND_PORT=8001" >> .env
echo "FRONTEND_PORT=3002" >> .env
echo "DB_PORT=5433" >> .env
```

### Problema: Permisos de archivos
```bash
# Dar permisos de ejecución a scripts
chmod +x 04-GENERATORS/*.py
chmod +x 02-SCHEMAS/validator.py

# Verificar permisos de directorios
ls -la 01-TEMPLATES/
ls -la 02-SCHEMAS/
ls -la 04-GENERATORS/
```

---

## 📚 Recursos Adicionales

### Documentación
- [Guía de Uso](README.md)
- [Metodología](00-METHODOLOGY/)
- [Guías de Desarrollo](03-GUIDELINES/)
- [Fases del Proyecto](05-PROJECT-PHASES/)

### Comandos Útiles
```bash
# Desarrollo rápido
python 04-GENERATORS/generate-types-from-model.py --input 01-TEMPLATES/data-model-minimal.json
python 04-GENERATORS/validate-coherence.py --verbose

# Limpieza
docker-compose down -v
docker system prune -a
rm -rf node_modules/
rm -rf venv/
```

### Soporte
- **Issues**: [GitHub Issues](https://github.com/your-org/project-starter-kit/issues)
- **Discusiones**: [GitHub Discussions](https://github.com/your-org/project-starter-kit/discussions)
- **Documentación**: [Wiki del Proyecto](https://github.com/your-org/project-starter-kit/wiki)

---

## ✅ Checklist de Instalación

- [ ] Python 3.11+ instalado y funcionando
- [ ] Node.js 18+ instalado y funcionando
- [ ] Docker y Docker Compose instalados
- [ ] Repositorio clonado
- [ ] Dependencias Python instaladas
- [ ] Dependencias Node.js instaladas
- [ ] Variables de entorno configuradas
- [ ] Base de datos configurada
- [ ] Generadores funcionando
- [ ] Validación pasando
- [ ] Tests ejecutándose

**¡Felicitaciones! 🎉 Tu Project Starter Kit está listo para usar.**
