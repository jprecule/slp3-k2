# 📋 Sistema de Iconos CRUD - SLP3-K2

## 🎯 Resumen Ejecutivo

**Proyecto:** SLP3-K2  
**Fecha:** 17 de Octubre 2025  
**Propósito:** Establecer estándares de iconografía para operaciones CRUD  
**Estado:** ✅ DOCUMENTADO Y LISTO PARA IMPLEMENTACIÓN  

---

## 🔍 Análisis de la Interfaz Actual

### Iconos Observados en la Página de Historial

#### **Iconos de Métricas/Estados**
- **📊 History** (`lucide-react`): Total Publicaciones
- **📤 Upload** (`lucide-react`): Publicaciones  
- **📄 FileText** (`lucide-react`): Actualizaciones
- **✅ CheckCircle** (`lucide-react`): Versiones Actuales

#### **Iconos de Acciones CRUD**
- **👁️ Eye** (`lucide-react`): Ver detalles
- **🔄 RotateCcw** (`lucide-react`): Revertir versión
- **🔍 Search** (`lucide-react`): Buscar
- **📋 Filter** (`lucide-react`): Filtrar
- **⬇️ ChevronDown** (`lucide-react`): Desplegables

---

## 📋 Lista Completa de Iconos CRUD

### **Operaciones Principales**

| Operación | Icono | Import | Color | Tamaño | Descripción |
|-----------|-------|--------|-------|--------|-------------|
| **Ver/Leer** | `Eye` | `lucide-react` | `text-blue-600` | `w-4 h-4` | Ver detalles del registro |
| **Crear** | `Plus` | `lucide-react` | `text-green-600` | `w-4 h-4` | Agregar nuevo registro |
| **Editar** | `Edit` | `lucide-react` | `text-gray-600` | `w-4 h-4` | Modificar registro existente |
| **Eliminar** | `Trash2` | `lucide-react` | `text-red-600` | `w-4 h-4` | Eliminar registro |
| **Actualizar** | `RefreshCw` | `lucide-react` | `text-blue-600` | `w-4 h-4` | Refrescar datos |

### **Operaciones Secundarias**

| Operación | Icono | Import | Color | Tamaño | Descripción |
|-----------|-------|--------|-------|--------|-------------|
| **Duplicar** | `Copy` | `lucide-react` | `text-purple-600` | `w-4 h-4` | Duplicar registro |
| **Exportar** | `Download` | `lucide-react` | `text-indigo-600` | `w-4 h-4` | Exportar datos |
| **Importar** | `Upload` | `lucide-react` | `text-indigo-600` | `w-4 h-4` | Importar datos |
| **Buscar** | `Search` | `lucide-react` | `text-gray-500` | `w-5 h-5` | Buscar registros |
| **Filtrar** | `Filter` | `lucide-react` | `text-gray-500` | `w-5 h-5` | Filtrar resultados |

### **Estados y Acciones Específicas**

| Operación | Icono | Import | Color | Tamaño | Descripción |
|-----------|-------|--------|-------|--------|-------------|
| **Activar** | `Play` | `lucide-react` | `text-green-600` | `w-4 h-4` | Activar registro |
| **Desactivar** | `Pause` | `lucide-react` | `text-yellow-600` | `w-4 h-4` | Pausar registro |
| **Aprobar** | `CheckCircle` | `lucide-react` | `text-green-600` | `w-4 h-4` | Aprobar registro |
| **Rechazar** | `XCircle` | `lucide-react` | `text-red-600` | `w-4 h-4` | Rechazar registro |
| **Revertir** | `RotateCcw` | `lucide-react` | `text-orange-600` | `w-4 h-4` | Revertir cambios |

### **Navegación y UI**

| Operación | Icono | Import | Color | Tamaño | Descripción |
|-----------|-------|--------|-------|--------|-------------|
| **Más opciones** | `MoreVertical` | `lucide-react` | `text-gray-500` | `w-4 h-4` | Menú de opciones |
| **Desplegar** | `ChevronDown` | `lucide-react` | `text-gray-400` | `w-5 h-5` | Desplegar menú |
| **Contraer** | `ChevronUp` | `lucide-react` | `text-gray-400` | `w-5 h-5` | Contraer menú |
| **Cerrar** | `X` | `lucide-react` | `text-gray-500` | `w-4 h-4` | Cerrar modal/ventana |

---

## 🎨 Especificaciones de Implementación

### **1. Librería de Iconos**
```typescript
// Usar exclusivamente lucide-react
import { 
  Eye, Plus, Edit, Trash2, RefreshCw, Copy, Download, Upload,
  Search, Filter, Play, Pause, CheckCircle, XCircle, RotateCcw,
  MoreVertical, ChevronDown, ChevronUp, X
} from 'lucide-react';
```

### **2. Colores Estándar**
```css
/* Colores principales */
.text-blue-600    /* Ver, Actualizar */
.text-green-600   /* Crear, Activar, Aprobar */
.text-red-600     /* Eliminar, Rechazar */
.text-gray-600    /* Editar */
.text-purple-600  /* Duplicar */
.text-indigo-600  /* Exportar, Importar */
.text-orange-600  /* Revertir */
.text-yellow-600  /* Desactivar */
.text-gray-500    /* Buscar, Filtrar, Más opciones */
.text-gray-400    /* Desplegables */
```

### **3. Tamaños Estándar**
```css
/* Tamaños según contexto */
.w-4 h-4    /* Botones de acción en tablas */
.w-5 h-5    /* Iconos en formularios y búsqueda */
.w-6 h-6    /* Iconos en métricas/cards */
```

### **4. Estados Hover**
```css
/* Estados hover para botones */
.hover:text-blue-700    /* Azul */
.hover:text-green-700   /* Verde */
.hover:text-red-700     /* Rojo */
.hover:text-gray-700    /* Gris */
.hover:bg-blue-50       /* Fondo azul claro */
.hover:bg-green-50      /* Fondo verde claro */
.hover:bg-red-50        /* Fondo rojo claro */
```

---

## 🔧 Implementación en Componentes

### **1. Botones de Acción Individuales**
```typescript
// Botón Ver
<button
  onClick={() => navigate(`/items/${item.id}`)}
  className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors"
  title="Ver detalles"
>
  <Eye className="w-4 h-4" />
</button>

// Botón Editar
<button
  onClick={() => navigate(`/items/${item.id}/edit`)}
  className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors"
  title="Editar"
>
  <Edit className="w-4 h-4" />
</button>

// Botón Eliminar
<button
  onClick={() => handleDelete(item.id)}
  className="p-2 text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors"
  title="Eliminar"
>
  <Trash2 className="w-4 h-4" />
</button>
```

### **2. Componente ActionIcons Reutilizable**
```typescript
interface ActionIconsProps {
  onView?: () => void;
  onEdit?: () => void;
  onDelete?: () => void;
  onDuplicate?: () => void;
  showPlayPause?: boolean;
  isActive?: boolean;
  onToggleActive?: () => void;
}

export const ActionIcons: React.FC<ActionIconsProps> = ({
  onView, onEdit, onDelete, onDuplicate, 
  showPlayPause = false, isActive = true, onToggleActive
}) => {
  return (
    <div className="flex items-center space-x-2">
      {onView && (
        <button onClick={onView} className="p-2 text-blue-600 hover:text-blue-700 hover:bg-blue-50 rounded-lg transition-colors" title="Ver">
          <Eye className="w-4 h-4" />
        </button>
      )}
      {onEdit && (
        <button onClick={onEdit} className="p-2 text-gray-600 hover:text-gray-700 hover:bg-gray-50 rounded-lg transition-colors" title="Editar">
          <Edit className="w-4 h-4" />
        </button>
      )}
      {onDelete && (
        <button onClick={onDelete} className="p-2 text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors" title="Eliminar">
          <Trash2 className="w-4 h-4" />
        </button>
      )}
      {onDuplicate && (
        <button onClick={onDuplicate} className="p-2 text-purple-600 hover:text-purple-700 hover:bg-purple-50 rounded-lg transition-colors" title="Duplicar">
          <Copy className="w-4 h-4" />
        </button>
      )}
      {showPlayPause && onToggleActive && (
        <button onClick={onToggleActive} className={`p-2 rounded-lg transition-colors ${isActive ? 'text-yellow-600 hover:text-yellow-700 hover:bg-yellow-50' : 'text-green-600 hover:text-green-700 hover:bg-green-50'}`} title={isActive ? 'Pausar' : 'Activar'}>
          {isActive ? <Pause className="w-4 h-4" /> : <Play className="w-4 h-4" />}
        </button>
      )}
    </div>
  );
};
```

### **3. Botones de Acción Masiva**
```typescript
// Botón Crear Nuevo
<button 
  onClick={handleCreate}
  className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-lg flex items-center space-x-2 transition-colors"
>
  <Plus className="w-4 h-4" />
  <span>Nuevo</span>
</button>

// Botón Exportar
<button 
  onClick={handleExport}
  className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg flex items-center space-x-2 transition-colors"
>
  <Download className="w-4 h-4" />
  <span>Exportar</span>
</button>

// Botón Actualizar
<button 
  onClick={handleRefresh}
  className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg flex items-center space-x-2 transition-colors"
>
  <RefreshCw className="w-4 h-4" />
  <span>Actualizar</span>
</button>
```

---

## 📝 Reglas de Uso

### **1. Consistencia**
- ✅ Usar **exclusivamente** `lucide-react`
- ✅ Mantener colores estándar según operación
- ✅ Tamaños consistentes según contexto
- ✅ Tooltips descriptivos en todos los botones

### **2. Accesibilidad**
- ✅ Siempre incluir `title` o `aria-label`
- ✅ Contraste adecuado de colores
- ✅ Estados hover claramente diferenciados
- ✅ Tamaños mínimos de 44px para touch

### **3. UX**
- ✅ Agrupar acciones relacionadas
- ✅ Usar colores intuitivos (rojo=eliminar, verde=crear)
- ✅ Transiciones suaves en hover
- ✅ Feedback visual inmediato

### **4. Responsive**
- ✅ Iconos escalables en diferentes pantallas
- ✅ Espaciado adecuado en móviles
- ✅ Menús colapsables en pantallas pequeñas

---

## 🚀 Implementación por Páginas

### **Páginas que Requieren Actualización**
1. **CompaniesPage** - Implementar ActionIcons
2. **UsersPage** - Implementar ActionIcons  
3. **CampaignsPage** - Implementar ActionIcons
4. **LandingsPage** - Implementar ActionIcons
5. **LeadsPage** - Implementar ActionIcons
6. **AssetsPage** - ✅ Ya implementado
7. **TemplatesPage** - Implementar ActionIcons
8. **EmailAttachmentsPage** - Implementar ActionIcons
9. **LandingVisitsPage** - Implementar ActionIcons
10. **LandingPublishHistoryPage** - ✅ Ya implementado

### **Prioridad de Implementación**
1. **Alta**: Páginas principales (Companies, Users, Campaigns, Landings)
2. **Media**: Páginas secundarias (Leads, Templates, Assets)
3. **Baja**: Páginas especializadas (Visits, History, Attachments)

---

## 📊 Métricas de Éxito

### **Objetivos**
- ✅ 100% de páginas con iconos consistentes
- ✅ 0 botones de texto en acciones CRUD
- ✅ Tiempo de carga < 100ms para iconos
- ✅ Accesibilidad WCAG 2.1 AA

### **Validación**
- ✅ Revisión visual de todas las páginas
- ✅ Pruebas de accesibilidad
- ✅ Pruebas en diferentes dispositivos
- ✅ Feedback de usuarios

---

## 📚 Referencias

### **Documentación Técnica**
- **Librería**: [Lucide React](https://lucide.dev/)
- **Colores**: Tailwind CSS Color Palette
- **Accesibilidad**: [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)

### **Archivos Relacionados**
- `frontend/src/components/ui/ActionIcons.tsx`
- `frontend/src/pages/AssetsPage.tsx` (referencia)
- `frontend/src/pages/LandingPublishHistoryPage.tsx` (referencia)

---

**Documento creado**: 17 de Octubre 2025  
**Versión**: 1.0  
**Estado**: ✅ LISTO PARA IMPLEMENTACIÓN
