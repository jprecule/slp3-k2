# Directrices Gráficas - Sistema SLP3
## Manual de Diseño Gráfico Web y Frontend

**Versión:** 1.0  
**Fecha:** Septiembre 2025  
**Proyecto:** Sistema de Landing Pages v3 (SLP3)  

---

## 📋 Índice

1. [Filosofía de Diseño](#filosofía-de-diseño)
2. [Paleta de Colores](#paleta-de-colores)
3. [Tipografía](#tipografía)
4. [Arquitectura de Layout](#arquitectura-de-layout)
5. [Componentes UI](#componentes-ui)
6. [Sistema de Grillas](#sistema-de-grillas)
7. [Elementos Interactivos](#elementos-interactivos)
8. [Animaciones y Transiciones](#animaciones-y-transiciones)
9. [Estados y Feedback](#estados-y-feedback)
10. [Responsividad](#responsividad)
11. [Accesibilidad](#accesibilidad)
12. [Implementación Técnica](#implementación-técnica)

---

## 🎨 Filosofía de Diseño

### Principios Fundamentales

**Elegancia Corporativa**
- Diseño moderno y sofisticado
- Enfoque en gradientes sutiles y sombras elegantes
- Iconografía prominente y monocromática
- Acabados profesionales con glassmorphism

**Paleta Blue & Gray**
- Azul corporativo como color principal de marca
- Grises neutrales como base fundamental
- Sin modo oscuro - enfoque en claridad visual
- Contraste optimizado para legibilidad

**Minimalismo Funcional**
- Animaciones sutiles y funcionales
- Espaciado generoso y respiración visual
- Jerarquía clara de información
- Elementos visuales con propósito específico

---

## 🎨 Paleta de Colores

### Colores Primarios

#### Azul Corporativo (Primary)
```css
primary-50:  #eff8ff   /* Fondos muy sutiles */
primary-100: #dbeafe   /* Fondos suaves */
primary-200: #bfdbfe   /* Bordes suaves */
primary-300: #93c5fd   /* Elementos secundarios */
primary-400: #60a5fa   /* Estados hover */
primary-500: #1e40af   /* Color principal de marca */
primary-600: #1d4ed8   /* Color principal oscuro */
primary-700: #1e3a8a   /* Estados activos */
primary-800: #1e293b   /* Elementos prominentes */
primary-900: #0f172a   /* Textos de alto contraste */
```

#### Grises Neutrales (Base Principal)
```css
neutral-50:  #f8fafc   /* Fondo de página */
neutral-100: #f1f5f9   /* Fondos de cards */
neutral-200: #e2e8f0   /* Bordes principales */
neutral-300: #cbd5e1   /* Bordes secundarios */
neutral-400: #94a3b8   /* Texto terciario */
neutral-500: #64748b   /* Texto secundario */
neutral-600: #475569   /* Texto secundario fuerte */
neutral-700: #334155   /* Texto principal */
neutral-800: #1e293b   /* Texto de alto contraste */
neutral-900: #0f172a   /* Texto máximo contraste */
```

### Colores de Estado

#### Verde (Success)
```css
success-50:  #ecfdf5
success-100: #d1fae5
success-500: #10b981   /* Principal */
success-600: #059669
success-700: #047857
```

#### Amarillo (Warning)
```css
warning-50:  #fffbeb
warning-100: #fef3c7
warning-500: #f59e0b   /* Principal */
warning-600: #d97706
warning-700: #b45309
```

#### Rojo (Error)
```css
error-50:  #fef2f2
error-100: #fee2e2
error-500: #ef4444     /* Principal */
error-600: #dc2626
error-700: #b91c1c
```

#### Cyan (Info)
```css
info-50:  #eff6ff
info-100: #dbeafe
info-500: #3b82f6      /* Principal */
info-600: #2563eb
info-700: #1d4ed8
```

### Gradientes Corporativos

```css
/* Gradiente Principal */
primary-gradient: linear-gradient(135deg, #1e40af 0%, #1d4ed8 100%)

/* Gradiente Secundario */
secondary-gradient: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%)

/* Gradiente de Acento */
accent-gradient: linear-gradient(135deg, #eff8ff 0%, #dbeafe 100%)
```

---

## ✍️ Tipografía

### Familia Tipográfica

**Fuente Principal:** Inter
```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
```

**Fuente Monoespaciada:** SF Mono
```css
font-family: 'SF Mono', 'Monaco', 'Inconsolata', monospace;
```

### Importación de Fuentes

```css
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
```

### Jerarquía Tipográfica

#### Títulos y Encabezados
```css
/* H1 - Títulos principales */
font-size: 2rem;        /* 32px */
font-weight: 700;       /* Bold */
line-height: 1.2;
color: #1e293b;         /* neutral-800 */

/* H2 - Títulos de sección */
font-size: 1.5rem;      /* 24px */
font-weight: 600;       /* Semibold */
line-height: 1.3;
color: #1e293b;

/* H3 - Subtítulos */
font-size: 1.125rem;    /* 18px */
font-weight: 600;
line-height: 1.4;
color: #1e293b;
```

#### Texto de Cuerpo
```css
/* Texto principal */
font-size: 1rem;        /* 16px */
font-weight: 400;       /* Regular */
line-height: 1.6;
color: #475569;         /* neutral-600 */

/* Texto secundario */
font-size: 0.875rem;    /* 14px */
font-weight: 400;
line-height: 1.5;
color: #94a3b8;         /* neutral-400 */

/* Texto pequeño */
font-size: 0.75rem;     /* 12px */
font-weight: 400;
line-height: 1.4;
color: #94a3b8;
```

---

## 🏗️ Arquitectura de Layout

### Estructura Principal

```
┌─────────────────────────────────────────────┐
│ Header (Sticky)                             │
├─────────┬───────────────────────────────────┤
│ Sidebar │ Main Content Area                 │
│ (Fixed) │                                   │
│         │ ┌─────────────────────────────┐   │
│         │ │ Container Responsive        │   │
│         │ │ (max-width: 7xl)           │   │
│         │ │                           │   │
│         │ │ Page Content              │   │
│         │ │                           │   │
│         │ └─────────────────────────────┘   │
├─────────┴───────────────────────────────────┤
│ Mobile Navigation (Fixed Bottom)            │
└─────────────────────────────────────────────┘
```

### Configuraciones de Layout

#### Desktop (≥1024px)
- Sidebar fijo de 64px (colapsado) o 256px (expandido)
- Header sticky de altura 64px
- Contenido principal responsivo
- Transiciones suaves en cambios de estado

#### Tablet (768px - 1023px)
- Sidebar colapsado automáticamente
- Header adaptativo
- Contenido en una columna principal

#### Mobile (≤767px)
- Sidebar oculto
- Header simplificado
- Navegación bottom-fixed
- Contenido full-width con padding lateral

---

## 🧩 Componentes UI

### Cards (Tarjetas)

#### Card Moderna
```css
.card-modern {
  background: white;
  border: 1px solid #e2e8f0;    /* neutral-200 */
  border-radius: 1rem;          /* 16px */
  box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1);
  transition: all 300ms ease;
  transform: translateY(0);
}

.card-modern:hover {
  box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.1);
  transform: translateY(-4px);
}
```

#### Card con Gradiente
```css
.card-gradient {
  background: linear-gradient(to bottom right, #eff8ff, white);
  border: 1px solid #bfdbfe;    /* primary-200 */
  border-radius: 1rem;
  box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1);
}
```

#### Card de Estadísticas
```css
.card-stats {
  background: linear-gradient(to bottom right, white, #eff8ff);
  border: 1px solid #dbeafe;    /* primary-100 */
  border-radius: 1rem;
  padding: 1.5rem;
  transition: all 300ms ease;
}

.card-stats:hover {
  transform: scale(1.05);
}
```

### Botones

#### Botón Primario
```css
.btn-primary {
  background: linear-gradient(to right, #1d4ed8, #1e3a8a);
  color: white;
  font-weight: 600;
  padding: 0.75rem 1.5rem;
  border-radius: 0.75rem;      /* 12px */
  border: none;
  box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1);
  transition: all 300ms ease;
  transform: translateY(0);
}

.btn-primary:hover {
  background: linear-gradient(to right, #1e3a8a, #1e293b);
  box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.1);
  transform: translateY(-2px);
}
```

#### Botón Secundario
```css
.btn-secondary {
  background: white;
  color: #1e3a8a;              /* primary-700 */
  font-weight: 600;
  padding: 0.75rem 1.5rem;
  border: 2px solid #bfdbfe;   /* primary-200 */
  border-radius: 0.75rem;
  transition: all 300ms ease;
}

.btn-secondary:hover {
  background: #eff8ff;         /* primary-50 */
  border-color: #93c5fd;       /* primary-300 */
}
```

#### Botones de Acción

**Crear (Verde)**
```css
.btn-create {
  background: linear-gradient(to right, #10b981, #059669);
  color: white;
  /* Resto igual al primario */
}
```

**Editar (Ámbar)**
```css
.btn-edit {
  background: linear-gradient(to right, #f59e0b, #d97706);
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 0.75rem;
}
```

**Eliminar (Rojo)**
```css
.btn-delete {
  background: linear-gradient(to right, #ef4444, #dc2626);
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 0.75rem;
}
```

### Formularios

#### Campos de Entrada
```css
.form-input {
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid #cbd5e1;    /* neutral-300 */
  border-radius: 0.5rem;        /* 8px */
  font-size: 0.875rem;
  background: white;
  transition: all 200ms ease;
}

.form-input:focus {
  outline: none;
  border-color: #1e40af;        /* primary-500 */
  box-shadow: 0 0 0 3px rgb(30 64 175 / 0.1);
}
```

#### Campos con Iconos
```css
/* Container */
.input-with-icon {
  position: relative;
}

/* Campo con padding izquierdo para el ícono */
.input-with-icon input {
  padding-left: 3rem;           /* 48px para ícono */
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(12px);
  border: 2px solid #e2e8f0;
  border-radius: 1rem;          /* 16px más redondeado */
}

/* Ícono posicionado */
.input-icon {
  position: absolute;
  left: 1rem;
  top: 50%;
  transform: translateY(-50%);
  color: #94a3b8;               /* neutral-400 */
  width: 1.25rem;
  height: 1.25rem;
}
```

### Badges de Estado

```css
.badge {
  display: inline-flex;
  align-items: center;
  padding: 0.25rem 0.625rem;
  border-radius: 9999px;        /* Completamente redondeado */
  font-size: 0.75rem;
  font-weight: 500;
}

.badge-success {
  background: #d1fae5;          /* success-100 */
  color: #047857;               /* success-700 */
}

.badge-warning {
  background: #fef3c7;          /* warning-100 */
  color: #b45309;               /* warning-700 */
}

.badge-error {
  background: #fee2e2;          /* error-100 */
  color: #b91c1c;               /* error-700 */
}

.badge-info {
  background: #dbeafe;          /* info-100 */
  color: #1d4ed8;               /* info-700 */
}
```

---

## 📐 Sistema de Grillas

### Grilla Principal
```css
.grid-responsive {
  display: grid;
  gap: 1rem;
  grid-template-columns: 1fr;
}

/* Tablet */
@media (min-width: 768px) {
  .grid-responsive {
    gap: 1.5rem;
    grid-template-columns: repeat(2, 1fr);
  }
}

/* Desktop */
@media (min-width: 1024px) {
  .grid-responsive {
    gap: 2rem;
    grid-template-columns: repeat(3, 1fr);
  }
}

/* Desktop XL */
@media (min-width: 1280px) {
  .grid-responsive {
    grid-template-columns: repeat(4, 1fr);
  }
}
```

### Grilla de Estadísticas
```css
.stats-grid {
  display: grid;
  gap: 1rem;
  grid-template-columns: 1fr;
}

@media (min-width: 640px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
  }
}

@media (min-width: 1024px) {
  .stats-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}
```

### Grilla de Dashboard
```css
.content-grid {
  display: grid;
  gap: 1.5rem;
}

@media (min-width: 1024px) {
  .content-grid {
    grid-template-columns: 2fr 1fr;
  }
}

/* Contenido principal ocupa 2/3 */
.main-content {
  grid-column: 1;
}

/* Sidebar ocupa 1/3 */
.sidebar-content {
  grid-column: 2;
}
```

---

## ⚡ Elementos Interactivos

### Estados de Hover

#### Cards
```css
.card:hover {
  transform: translateY(-4px);
  box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.1), 
              0 8px 10px -6px rgb(0 0 0 / 0.1);
}
```

#### Botones
```css
.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.1);
}
```

### Estados de Focus

```css
.focus-ring {
  outline: none;
  box-shadow: 0 0 0 3px rgb(30 64 175 / 0.1);  /* primary-500 con alfa */
}

/* Para campos de formulario */
.form-control:focus {
  border-color: #1e40af;                         /* primary-500 */
  box-shadow: 0 0 0 3px rgb(30 64 175 / 0.1);
}
```

### Estados de Carga

#### Skeleton Loading
```css
.skeleton {
  background: #e2e8f0;          /* neutral-200 */
  border-radius: 0.25rem;
  animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}
```

#### Spinner de Carga
```css
.spinner {
  width: 1.25rem;
  height: 1.25rem;
  border: 2px solid currentColor;
  border-top-color: transparent;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}
```

---

## 🎬 Animaciones y Transiciones

### Transiciones Base

```css
/* Transición estándar para la mayoría de elementos */
.transition-standard {
  transition: all 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

/* Transición rápida para elementos pequeños */
.transition-fast {
  transition: all 150ms cubic-bezier(0.4, 0, 0.2, 1);
}

/* Transición lenta para cambios importantes */
.transition-slow {
  transition: all 500ms cubic-bezier(0.4, 0, 0.2, 1);
}
```

### Animaciones de Entrada

#### Fade In
```css
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-fade-in {
  animation: fadeIn 300ms cubic-bezier(0, 0, 0.2, 1);
}
```

#### Slide In
```css
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-10px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.animate-slide-in {
  animation: slideIn 300ms cubic-bezier(0, 0, 0.2, 1);
}
```

#### Scale In
```css
@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.animate-scale-in {
  animation: scaleIn 200ms cubic-bezier(0, 0, 0.2, 1);
}
```

### Efectos Glassmorphism

```css
.glass-effect {
  background: rgba(255, 255, 255, 0.8);
  backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
}

/* Variante más sutil */
.glass-subtle {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(255, 255, 255, 0.3);
}
```

---

## 📱 Responsividad

### Breakpoints

```css
/* Móvil pequeño */
@media (min-width: 320px) { /* xs */ }

/* Móvil */
@media (min-width: 640px) { /* sm */ }

/* Tablet */
@media (min-width: 768px) { /* md */ }

/* Desktop */
@media (min-width: 1024px) { /* lg */ }

/* Desktop grande */
@media (min-width: 1280px) { /* xl */ }

/* Desktop extra grande */
@media (min-width: 1536px) { /* 2xl */ }
```

### Adaptaciones por Dispositivo

#### Mobile (≤767px)
```css
@media (max-width: 767px) {
  .container-responsive {
    padding-left: 0.75rem;
    padding-right: 0.75rem;
  }
  
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 0.75rem;
  }
  
  .card {
    padding: 1rem;
  }
  
  .page-title {
    font-size: 1.25rem;          /* Reducir de 2rem a 1.25rem */
  }
  
  /* Ocultar sidebar desktop */
  .sidebar-desktop {
    display: none;
  }
  
  /* Mostrar navegación móvil */
  .mobile-navigation {
    display: block;
  }
}
```

#### Tablet (768px - 1023px)
```css
@media (min-width: 768px) and (max-width: 1023px) {
  .sidebar {
    width: 4rem;                 /* Sidebar colapsado */
  }
  
  .main-content {
    margin-left: 4rem;
  }
  
  .grid-responsive {
    grid-template-columns: repeat(2, 1fr);
  }
}
```

#### Desktop (≥1024px)
```css
@media (min-width: 1024px) {
  .sidebar {
    width: 16rem;                /* 256px - Sidebar expandido */
  }
  
  .main-content {
    margin-left: 16rem;
  }
  
  .mobile-navigation {
    display: none;
  }
}
```

---

## ♿ Accesibilidad

### Contraste de Colores

Todos los colores cumplen con WCAG 2.1 AA:

```css
/* Textos principales */
color: #1e293b;                  /* neutral-800 sobre blanco = 12.9:1 */

/* Textos secundarios */
color: #475569;                  /* neutral-600 sobre blanco = 7.5:1 */

/* Textos sobre fondos de color */
color: white;                    /* Blanco sobre primary-600 = 8.2:1 */
```

### Estados de Focus

```css
.focus-visible:focus {
  outline: 2px solid #1e40af;    /* primary-500 */
  outline-offset: 2px;
}

/* Para elementos con fondo oscuro */
.focus-visible-light:focus {
  outline: 2px solid #60a5fa;    /* primary-400 */
  outline-offset: 2px;
}
```

### Tamaños Mínimos de Interacción

```css
/* Todos los elementos clickeables tienen mínimo 44px */
.clickable {
  min-width: 44px;
  min-height: 44px;
}

/* Botones pequeños para desktop pueden ser 32px */
@media (min-width: 1024px) {
  .btn-sm {
    min-width: 32px;
    min-height: 32px;
  }
}
```

---

## 💻 Implementación Técnica

### Stack Tecnológico Requerido

```json
{
  "framework": "React 18+",
  "styling": "Tailwind CSS 3.3+",
  "icons": "Lucide React",
  "fonts": "Google Fonts (Inter)",
  "postprocessor": "PostCSS",
  "build": "Vite"
}
```

### Configuración Tailwind

```javascript
// tailwind.config.js
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        mono: ['SF Mono', 'Monaco', 'Inconsolata', 'monospace'],
      },
      colors: {
        // Neutral grays - Primary palette
        neutral: {
          50: '#f8fafc',
          100: '#f1f5f9',
          200: '#e2e8f0',
          300: '#cbd5e1',
          400: '#94a3b8',
          500: '#64748b',
          600: '#475569',
          700: '#334155',
          800: '#1e293b',
          900: '#0f172a',
        },
        // Corporate Blue - Primary Brand
        primary: {
          50: '#eff8ff',
          100: '#dbeafe',
          200: '#bfdbfe',
          300: '#93c5fd',
          400: '#60a5fa',
          500: '#1e40af',
          600: '#1d4ed8',
          700: '#1e3a8a',
          800: '#1e293b',
          900: '#0f172a',
        },
        // Status colors
        success: {
          50: '#ecfdf5',
          100: '#d1fae5',
          500: '#10b981',
          600: '#059669',
          700: '#047857',
        },
        warning: {
          50: '#fffbeb',
          100: '#fef3c7',
          500: '#f59e0b',
          600: '#d97706',
          700: '#b45309',
        },
        error: {
          50: '#fef2f2',
          100: '#fee2e2',
          500: '#ef4444',
          600: '#dc2626',
          700: '#b91c1c',
        }
      },
      borderRadius: {
        'sm': '0.125rem',
        'base': '0.25rem',
        'md': '0.375rem',
        'lg': '0.5rem',
        'xl': '0.75rem',
        '2xl': '1rem',
      },
      boxShadow: {
        'sm': '0 1px 2px 0 rgb(0 0 0 / 0.05)',
        'base': '0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)',
        'md': '0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)',
        'lg': '0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)',
        'xl': '0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)',
      },
      animation: {
        'fade-in': 'fadeIn 0.3s ease-out',
        'slide-in': 'slideIn 0.3s ease-out',
        'scale-in': 'scaleIn 0.2s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0', transform: 'translateY(10px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        slideIn: {
          '0%': { opacity: '0', transform: 'translateX(-10px)' },
          '100%': { opacity: '1', transform: 'translateX(0)' },
        },
        scaleIn: {
          '0%': { opacity: '0', transform: 'scale(0.95)' },
          '100%': { opacity: '1', transform: 'scale(1)' },
        },
      },
    },
  },
  plugins: [],
}
```

### CSS Base (index.css)

```css
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
@tailwind base;
@tailwind components;
@tailwind utilities;

/* Variables CSS Globales */
:root {
  /* Corporate Blue - Primary Brand */
  --primary-50: #eff8ff;
  --primary-100: #dbeafe;
  --primary-200: #bfdbfe;
  --primary-300: #93c5fd;
  --primary-400: #60a5fa;
  --primary-500: #1e40af;
  --primary-600: #1d4ed8;
  --primary-700: #1e3a8a;
  --primary-800: #1e293b;
  --primary-900: #0f172a;

  /* Tipografía */
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --font-mono: 'SF Mono', 'Monaco', 'Inconsolata', monospace;

  /* Espaciado */
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
}

/* Reset Base */
* {
  box-sizing: border-box;
}

html {
  font-family: var(--font-sans);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

body {
  margin: 0;
  padding: 0;
  background-color: #f8fafc;
  color: #1e293b;
  line-height: 1.6;
}

/* Componentes Utilitarios */
.btn-primary {
  @apply bg-gradient-to-r from-blue-600 to-blue-700 text-white hover:from-blue-700 hover:to-blue-800 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 rounded-xl px-6 py-3 transition-all duration-300 font-semibold shadow-lg hover:shadow-xl transform hover:-translate-y-0.5;
}

.card-modern {
  @apply bg-white border border-gray-200 rounded-2xl shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1 backdrop-blur-sm;
}

.container-responsive {
  @apply px-4 md:px-6 lg:px-8 max-w-7xl mx-auto w-full;
}
```

### Estructura de Componentes React

```typescript
// Layout Principal
interface LayoutProps {
  children: React.ReactNode;
}

const Layout: React.FC<LayoutProps> = ({ children }) => {
  return (
    <div className="min-h-screen bg-gray-50 flex">
      {/* Sidebar Desktop */}
      <div className="hidden md:flex fixed left-0 top-0 h-full z-30">
        <Sidebar />
      </div>

      {/* Main Content */}
      <div className="flex-1 flex flex-col md:ml-64">
        <Header />
        <main className="flex-1 overflow-auto">
          <div className="container-responsive py-6">
            {children}
          </div>
        </main>
      </div>

      {/* Mobile Navigation */}
      <div className="md:hidden fixed bottom-0 left-0 right-0">
        <MobileNavigation />
      </div>
    </div>
  );
};
```

---

## 📖 Guía de Uso

### Páginas Principales

#### 1. Página de Login
- **Layout:** Dos columnas (branding + formulario)
- **Fondo:** Gradiente azul suave con glassmorphism
- **Elementos:** Logo, features destacadas, formulario con iconos integrados
- **Credenciales:** Cards elegantes con tipografía monoespaciada

#### 2. Dashboard
- **Layout:** Sidebar + content area
- **Header:** Gradiente corporativo con métricas en vivo
- **Stats:** Grid 4 columnas con cards animadas
- **Contenido:** Grid 2/3 + 1/3 (main content + sidebar)

#### 3. Páginas CRUD
- **Header:** Título + botón de acción principal
- **Filtros:** Cards con búsqueda y selectores
- **Tablas:** Cards con datos y acciones por fila
- **Modales:** Formularios con validación visual

### Patrones de Interacción

#### Estados de Botones
1. **Normal:** Gradiente con sombra
2. **Hover:** Elevación y transformación
3. **Active:** Presión visual
4. **Disabled:** Opacidad reducida
5. **Loading:** Spinner integrado

#### Estados de Cards
1. **Normal:** Sombra base
2. **Hover:** Elevación suave
3. **Focus:** Ring de enfoque
4. **Loading:** Skeleton animation

#### Feedback Visual
- **Éxito:** Toast verde con ícono
- **Error:** Toast rojo con detalles
- **Warning:** Badge amarillo
- **Info:** Mensaje azul sutil

---

## 🎯 Casos de Uso Específicos

### Login Page

```jsx
<div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-100 flex items-center justify-center p-4">
  <div className="w-full max-w-6xl grid lg:grid-cols-2 gap-8 items-center">
    {/* Branding Side */}
    <div className="hidden lg:block space-y-8 px-8">
      <div className="flex items-center space-x-3">
        <div className="w-12 h-12 bg-gradient-to-r from-blue-600 to-blue-700 rounded-2xl flex items-center justify-center shadow-lg">
          <Zap className="w-6 h-6 text-white" />
        </div>
        <div>
          <h1 className="text-3xl font-bold text-gray-900">SLP3</h1>
          <p className="text-gray-600">Sistema de Landing Pages</p>
        </div>
      </div>
    </div>
    
    {/* Form Side */}
    <div className="bg-white/80 backdrop-blur-xl rounded-3xl shadow-2xl border border-white/20 p-8">
      {/* Form content */}
    </div>
  </div>
</div>
```

### Dashboard Stats

```jsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
  <div className="card-stats">
    <div className="flex items-center justify-between mb-4">
      <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-blue-600 rounded-2xl flex items-center justify-center shadow-lg">
        <Building2 className="w-6 h-6 text-white" />
      </div>
      <div className="flex items-center space-x-1 text-green-500">
        <ArrowUpRight className="w-4 h-4" />
        <span className="text-sm font-bold">+5.2%</span>
      </div>
    </div>
    <div>
      <p className="text-sm font-semibold text-gray-600 mb-1">Total Empresas</p>
      <p className="text-3xl font-bold text-gray-900">3</p>
    </div>
  </div>
</div>
```

### Form with Icons

```jsx
<div className="space-y-2">
  <label className="block text-sm font-semibold text-gray-700">
    Correo Electrónico
  </label>
  <div className="relative">
    <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
      <Mail className="w-5 h-5 text-gray-400" />
    </div>
    <input
      type="email"
      className="w-full pl-12 pr-4 py-4 bg-white/70 border-2 rounded-2xl focus:ring-4 focus:ring-blue-100 transition-all duration-300"
      placeholder="tu@empresa.com"
    />
  </div>
</div>
```

---

## 🔧 Herramientas de Desarrollo

### VS Code Extensions Recomendadas
- Tailwind CSS IntelliSense
- Prettier - Code formatter
- ES7+ React/Redux/React-Native snippets
- Auto Rename Tag
- Bracket Pair Colorizer

### Scripts de Desarrollo

```json
{
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "format": "prettier --write \"src/**/*.{js,jsx,ts,tsx,css,md}\"",
    "lint": "eslint src --ext .js,.jsx,.ts,.tsx"
  }
}
```

### Configuración PostCSS

```javascript
// postcss.config.cjs
module.exports = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

---

## ✅ Checklist de Implementación

### Setup Inicial
- [ ] Instalar dependencias (React, Tailwind, Lucide)
- [ ] Configurar Tailwind con colores corporativos
- [ ] Importar fuente Inter de Google Fonts
- [ ] Configurar PostCSS
- [ ] Establecer estructura de carpetas

### Componentes Base
- [ ] Layout principal con sidebar responsive
- [ ] Sistema de cards (modern, gradient, stats)
- [ ] Botones con gradientes y estados
- [ ] Formularios con iconos integrados
- [ ] Sistema de navegación (desktop + mobile)

### Páginas Principales
- [ ] Login con glassmorphism y dos columnas
- [ ] Dashboard con header gradiente y stats cards
- [ ] Páginas CRUD con filtros y tablas
- [ ] Modales y formularios de edición

### Estados y Animaciones
- [ ] Transiciones suaves (300ms estándar)
- [ ] Estados hover con elevación
- [ ] Focus rings accesibles
- [ ] Loading states con skeletons
- [ ] Animaciones de entrada (fade, slide, scale)

### Responsividad
- [ ] Breakpoints configurados correctamente
- [ ] Sidebar colapsable en tablet
- [ ] Navegación móvil en bottom
- [ ] Grillas adaptativas
- [ ] Contenedores responsivos

### Accesibilidad
- [ ] Contraste de colores WCAG AA
- [ ] Estados de focus visibles
- [ ] Tamaños mínimos de interacción
- [ ] Navegación por teclado
- [ ] Textos alternativos para iconos

---

## 📚 Referencias y Recursos

### Documentación
- [Tailwind CSS](https://tailwindcss.com/)
- [Lucide React Icons](https://lucide.dev/)
- [React Hook Form](https://react-hook-form.com/)
- [Headless UI](https://headlessui.com/)

### Inspiración de Diseño
- [Dribbble - Admin Dashboards](https://dribbble.com/tags/admin_dashboard)
- [UI Movement](https://uimovement.com/)
- [Page Flows](https://pageflows.com/)

### Herramientas
- [Coolors.co](https://coolors.co/) - Paletas de colores
- [Contrast Ratio](https://contrast-ratio.com/) - Verificación de contraste
- [CSS Gradient](https://cssgradient.io/) - Generador de gradientes

---

*© 2025 Rio Ancho SpA - Sistema SLP3*  
*Documento versión 1.0 - Septiembre 2025*
