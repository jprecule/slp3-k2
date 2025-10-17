# Getting Started - SLP3-K2

## Ubicación del Proyecto

```bash
cd /home/jpri/dev/SLP3-K2
```

## Comandos Comunes

### Iniciar Sistema
```bash
docker-compose up -d
```

### Ver Logs
```bash
docker-compose logs -f
```

### Detener Sistema
```bash
docker-compose down
```

### Rebuild Completo
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## Accesos

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Base de Datos: localhost:5432

## Credenciales

- Email: admin@slp3.com
- Password: admin123

## Estado del Proyecto

Este sistema ha sido migrado desde `/home/jpri/dev/SLP3/SLP3-K2` para trabajar de forma independiente.

### Progreso Actual
- ✅ Fase 1-3: Completadas (42%)
- ⏳ Fase 4-7: Pendientes (58%)

### Próximos Pasos
1. Completar servicios backend (Fase 4)
2. Completar endpoints backend (Fase 5)
3. Actualizar formularios frontend (Fase 6)
4. Testing completo (Fase 7)
