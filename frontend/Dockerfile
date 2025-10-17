FROM node:18-alpine

WORKDIR /app

# Copiar package.json y package-lock.json
COPY package*.json ./

# Instalar dependencias
RUN npm install

# Copiar código fuente
COPY . .

# Exponer puerto
EXPOSE 3000

# Comando por defecto (usando root para evitar problemas de permisos)
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "3000"]
