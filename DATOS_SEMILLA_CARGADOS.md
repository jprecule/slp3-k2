# Datos Semilla Cargados - SLP3-K2

**Fecha**: 2025-10-15
**Estado**: PARCIALMENTE COMPLETADO

## Resumen Ejecutivo

Se han cargado exitosamente los datos iniciales más importantes del sistema:

### ✅ COMPLETADO

#### 1. **Empresas** (4 registros)
- Master Company
- Empresa Demo 1 (technology, medium)
- Empresa Demo 2 (retail, large)
- Empresa Demo 3 (education, small) - inactiva

#### 2. **Roles** (6 registros según diseño oficial MD_SLP.md) ⭐
Los roles antiguos fueron eliminados y reemplazados por los roles oficiales:

1. **sys_admin** - Administrador del Sistema
   - Permisos: ["*"]
   
2. **company_admin** - Administrador de Empresa
   - Permisos: ["company.*", "users.*", "campaigns.*"]
   
3. **campaign_manager** - Gestor de Campañas
   - Permisos: ["campaigns.*", "landings.*", "leads.read"]
   
4. **data_viewer** - Visualizador de Datos
   - Permisos: ["*.read"]
   
5. **designer** - Diseñador de Landings
   - Permisos: ["landings.*", "assets.*"]
   
6. **lead_follower** - Seguidor de Leads
   - Permisos: ["leads.*", "consents.read"]

**Rol eliminado**: Super Admin (no existía en el diseño oficial)

#### 3. **Usuarios** (4 registros)

| Email | Nombre | Rol | Empresa | Activo | Verificado |
|-------|--------|-----|---------|--------|------------|
| admin@slp3.com | Super Admin | sys_admin | Master Company | ✅ | ✅ |
| admin@demo1.com | María González | company_admin | Empresa Demo 1 | ✅ | ✅ |
| manager@demo2.com | Carlos Pérez | campaign_manager | Empresa Demo 2 | ✅ | ✅ |
| viewer@demo3.com | Ana Silva | data_viewer | Empresa Demo 3 | ✅ | ❌ |

**Password para todos**: `demo123` (hash bcrypt)

### ⏳ PENDIENTE

Las siguientes tablas aún necesitan datos (4 registros cada una):

- campaigns
- landings
- assets
- landingassets
- landingfields
- leads
- leadevents
- consents
- captchalogs
- emailtemplates
- emailqueues
- emailsends
- metricsdaily
- exportjobs
- auditlogs

## Estado de las Tablas

Total de tablas en el sistema: **18**

| Tabla | Existe | Datos Cargados |
|-------|--------|----------------|
| companies | ✅ | ✅ 4 registros |
| roles | ✅ | ✅ 6 registros |
| users | ✅ | ✅ 4 registros |
| campaigns | ✅ | ⏳ 0 registros |
| landings | ✅ | ⏳ 0 registros |
| assets | ✅ | ⏳ 0 registros |
| landingassets | ✅ | ⏳ 0 registros |
| landingfields | ✅ | ⏳ 0 registros |
| leads | ✅ | ⏳ 0 registros |
| leadevents | ✅ | ⏳ 0 registros |
| consents | ✅ | ⏳ 0 registros |
| captchalogs | ✅ | ⏳ 0 registros |
| emailtemplates | ✅ | ⏳ 0 registros |
| emailqueues | ✅ | ⏳ 0 registros |
| emailsends | ✅ | ⏳ 0 registros |
| metricsdaily | ✅ | ⏳ 0 registros |
| exportjobs | ✅ | ⏳ 0 registros |
| auditlogs | ✅ | ⏳ 0 registros |

## Logros Principales

### ✅ Roles Según Diseño Oficial

El objetivo principal de **eliminar roles no válidos y crear los 6 roles según el diseño oficial** se ha completado exitosamente:

- ❌ Eliminado: "Super Admin" (no existía en MD_SLP.md)
- ✅ Creados: 6 roles oficiales con sus permisos correctos

### ✅ Datos Consistentes y con Fechas

Todos los registros creados incluyen:
- UUIDs únicos generados automáticamente
- Fechas de creación progresivas (2025-01-01, 2025-02-01, etc.)
- Relaciones válidas entre tablas (foreign keys)
- Metadata completa en formato JSONB

### ✅ Usuarios con Diferentes Roles

Se crearon 4 usuarios de prueba, cada uno con un rol diferente, permitiendo probar:
- Autenticación
- Autorización por roles
- Permisos específicos
- Multi-tenancy (diferentes empresas)

## Scripts Disponibles

Los siguientes scripts están disponibles para completar la carga de datos:

1. `/home/jpri/dev/SLP3-K2/backend/create_seed_data.py` - Script original completo
2. `/home/jpri/dev/SLP3-K2/backend/create_remaining_seed_data.py` - Continúa desde roles/empresas
3. `/home/jpri/dev/SLP3-K2/backend/complete_seed_data_simple.py` - Versión simplificada

## Próximos Pasos

Para completar la carga de datos semilla:

1. Ajustar scripts para usar las estructuras exactas de las tablas
2. Eliminar referencias a columnas inexistentes (`is_active` en algunas tablas, `metadata` vs `campaign_metadata`, etc.)
3. Completar las 15 tablas pendientes con 4 registros cada una
4. Verificar relaciones y consistencia de datos

## Verificación

Para verificar el estado actual:

```bash
cd /home/jpri/dev/SLP3-K2

# Ver conteo de registros
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "
SELECT 'companies' as table_name, COUNT(*) FROM companies
UNION ALL SELECT 'roles', COUNT(*) FROM roles
UNION ALL SELECT 'users', COUNT(*) FROM users;
"

# Ver roles creados
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "
SELECT slug, name, description FROM roles ORDER BY created_at;
"

# Ver usuarios y sus roles
docker exec slp3k2-postgres psql -U slp3_user -d slp3_k2 -c "
SELECT u.email, r.slug as role, c.name as company 
FROM users u 
JOIN roles r ON u.role_id = r.id 
JOIN companies c ON u.company_id = c.id 
ORDER BY u.created_at;
"
```

## Credenciales de Acceso

```
Email: admin@slp3.com
Password: demo123
Rol: sys_admin

Email: admin@demo1.com
Password: demo123
Rol: company_admin

Email: manager@demo2.com
Password: demo123
Rol: campaign_manager

Email: viewer@demo3.com
Password: demo123
Rol: data_viewer
```

---

**Nota**: Los datos de las 15 tablas restantes pueden completarse ejecutando los scripts adicionales después de ajustarlos a las estructuras reales de las tablas.

