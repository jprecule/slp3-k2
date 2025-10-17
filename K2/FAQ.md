# FAQ - Preguntas Frecuentes

Preguntas frecuentes sobre el Project Starter Kit.

## 📋 Tabla de Contenidos

- [General](#general)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Uso](#uso)
- [Personalización](#personalización)
- [Problemas](#problemas)
- [Contribución](#contribución)

## 🤔 General

### ¿Qué es el Project Starter Kit?

El Project Starter Kit es una metodología completa y herramientas para crear sistemas fullstack (Frontend + Backend + Base de Datos) sin errores comunes y manteniendo coherencia total entre todas las capas.

### ¿Para qué tipo de proyectos está diseñado?

Está diseñado para proyectos fullstack que incluyan:
- Backend con API REST
- Frontend con interfaz de usuario
- Base de datos relacional
- Autenticación y autorización
- CRUD operations

### ¿Es obligatorio seguir todas las fases?

No, pero es recomendable. Las fases están diseñadas para evitar errores comunes. Puedes saltar fases si tienes experiencia, pero te arriesgas a introducir inconsistencias.

### ¿Puedo usar este kit con otros frameworks?

Sí, el kit es agnóstico al framework. Los generadores pueden adaptarse a otros frameworks modificando los templates. Actualmente está optimizado para:
- **Backend**: FastAPI + SQLAlchemy + PostgreSQL
- **Frontend**: React + TypeScript + Tailwind CSS

### ¿Qué pasa si mi proyecto ya está empezado?

Puedes usar el kit para validar y mejorar la coherencia de tu proyecto existente. Usa los validadores para identificar inconsistencias y los generadores para crear código faltante.

## 📦 Instalación

### ¿Qué versiones de Python y Node.js necesito?

- **Python**: 3.11 o superior
- **Node.js**: 18 o superior
- **Docker**: Cualquier versión reciente
- **Git**: Cualquier versión reciente

### ¿Puedo usar este kit sin Docker?

Sí, pero perderás la infraestructura automatizada. Tendrás que configurar manualmente PostgreSQL, Nginx, etc. El kit está diseñado para funcionar mejor con Docker.

### ¿Necesito instalar todas las dependencias manualmente?

No, el kit incluye archivos `requirements.txt` y `package.json` con todas las dependencias necesarias. Solo ejecuta:
```bash
pip install -r requirements.txt
npm install
```

### ¿Puedo usar yarn en lugar de npm?

Sí, puedes usar yarn:
```bash
yarn install
```

### ¿Qué pasa si tengo conflictos de versiones?

Usa entornos virtuales para Python:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

## ⚙️ Configuración

### ¿Qué archivos necesito configurar?

Los archivos principales son:
- `01-TEMPLATES/data-model.json` - Modelo de datos
- `01-TEMPLATES/project-config.json` - Configuración del proyecto
- `01-TEMPLATES/ui-specification.json` - Especificación de UI (opcional)
- `01-TEMPLATES/api-endpoints.json` - Endpoints de API (opcional)

### ¿Puedo usar los templates mínimos?

Sí, para proyectos simples usa los templates `-minimal.json`:
- `data-model-minimal.json`
- `project-config-minimal.json`
- `ui-specification-minimal.json`
- `api-endpoints-minimal.json`

### ¿Cómo valido mi configuración?

Ejecuta el validador:
```bash
python 02-SCHEMAS/validator.py
```

### ¿Qué pasa si la validación falla?

Revisa los errores y corrige la configuración. Los errores más comunes son:
- Propiedades requeridas faltantes
- Tipos de datos incorrectos
- Referencias cruzadas inconsistentes

### ¿Puedo personalizar las convenciones de nombres?

Sí, puedes modificar `03-GUIDELINES/02-naming-conventions.md` y adaptar los generadores. Sin embargo, se recomienda seguir las convenciones estándar para mantener consistencia.

## 🚀 Uso

### ¿Cómo empiezo un nuevo proyecto?

**Opción 1: Script interactivo (recomendado)**
```bash
python init_project.py
```

**Opción 2: Manual**
1. Copia los templates
2. Completa la configuración
3. Valida con el validador
4. Sigue las fases del proyecto

### ¿Qué hace el script interactivo?

El script `init_project.py` te guía paso a paso para:
1. Configurar información del proyecto
2. Seleccionar stack tecnológico
3. Definir estructura del proyecto
4. Crear entidades del modelo de datos
5. Generar código automáticamente
6. Validar la configuración

### ¿Cómo uso los generadores?

```bash
# Generar tipos TypeScript
python 04-GENERATORS/generate-types-from-model.py

# Generar schemas Pydantic
python 04-GENERATORS/generate-schemas-from-model.py

# Generar endpoints API
python 04-GENERATORS/generate-api-from-model.py

# Generar tests
python 04-GENERATORS/generate-tests.py
```

### ¿Puedo regenerar el código después de cambios?

Sí, puedes regenerar el código en cualquier momento. Los generadores sobrescribirán los archivos existentes.

### ¿Cómo ejecuto los tests?

```bash
# Todos los tests
python run_tests.py

# Test específico
python run_tests.py TestNamingConverter
```

## 🎨 Personalización

### ¿Puedo personalizar los generadores?

Sí, los generadores están diseñados para ser modificables. Puedes:
- Cambiar templates de código
- Agregar nuevas funcionalidades
- Adaptar a otros frameworks
- Modificar convenciones de nombres

### ¿Puedo agregar nuevos tipos de entidades?

Sí, puedes extender el modelo de datos agregando nuevos tipos de campos o relaciones. Modifica los schemas JSON y actualiza los generadores.

### ¿Puedo usar otros sistemas de base de datos?

Sí, pero tendrás que modificar:
- Configuración de conexión
- Generadores de migraciones
- Schemas de validación
- Templates de código

### ¿Puedo integrar con servicios externos?

Sí, puedes agregar integraciones en la configuración del proyecto:
- Servicios de email
- Almacenamiento en la nube
- Sistemas de monitoreo
- APIs externas

## 🐛 Problemas

### ¿Qué hago si encuentro un bug?

1. Revisa `TROUBLESHOOTING.md`
2. Ejecuta `python 02-SCHEMAS/validator.py`
3. Verifica que sigues las reglas de oro
4. Reporta el bug con detalles del error

### ¿Cómo reporto un problema?

Crea un issue con:
- Descripción del problema
- Pasos para reproducir
- Información del entorno
- Logs de error
- Screenshots si aplica

### ¿Qué pasa si el validador falla?

Revisa los errores y corrige la configuración. Los errores más comunes son:
- Archivos JSON malformados
- Propiedades requeridas faltantes
- Referencias cruzadas inconsistentes
- Tipos de datos incorrectos

### ¿Cómo soluciono problemas de Docker?

Revisa la sección de Docker en `TROUBLESHOOTING.md`. Los problemas más comunes son:
- Docker no iniciado
- Puertos en uso
- Permisos insuficientes
- Espacio en disco

### ¿Qué hago si los generadores fallan?

1. Verifica que estás en el directorio correcto
2. Revisa que los archivos de entrada existen
3. Verifica permisos de escritura
4. Revisa logs de error
5. Ejecuta con `--verbose` para más información

## 🤝 Contribución

### ¿Puedo contribuir al proyecto?

¡Por supuesto! Revisa `CONTRIBUTING.md` para las guías de contribución.

### ¿Qué tipo de contribuciones necesitas?

- Reportar bugs
- Sugerir mejoras
- Mejorar documentación
- Escribir código
- Escribir tests
- Crear ejemplos

### ¿Cómo empiezo a contribuir?

1. Fork el repositorio
2. Crea una rama para tu feature
3. Haz tus cambios
4. Ejecuta los tests
5. Envía un Pull Request

### ¿Hay algún código de conducta?

Sí, el proyecto sigue un código de conducta para asegurar un ambiente acogedor y respetuoso.

## 📚 Recursos Adicionales

### ¿Dónde encuentro más información?

- **README.md** - Introducción al proyecto
- **INSTALLATION.md** - Guía de instalación
- **TROUBLESHOOTING.md** - Solución de problemas
- **CONTRIBUTING.md** - Guía de contribución
- **00-METHODOLOGY/** - Metodología del proyecto
- **03-GUIDELINES/** - Reglas y convenciones

### ¿Hay ejemplos disponibles?

Sí, el kit incluye ejemplos completos en `01-TEMPLATES/`:
- Sistema de blog
- E-commerce simple
- Templates mínimos

### ¿Puedo obtener soporte?

- **Issues**: Para bugs y problemas técnicos
- **Discussions**: Para preguntas y dudas
- **Documentación**: Revisa las guías disponibles
- **Ejemplos**: Consulta los templates incluidos

---

## 💡 Consejos Útiles

### Para Principiantes

1. **Empieza simple** - Usa los templates mínimos
2. **Sigue las fases** - No saltes pasos
3. **Valida siempre** - Ejecuta el validador frecuentemente
4. **Lee la documentación** - Es tu mejor amiga

### Para Desarrolladores Experimentados

1. **Personaliza los generadores** - Adapta a tus necesidades
2. **Extiende la metodología** - Agrega tus propias reglas
3. **Contribuye** - Ayuda a mejorar el proyecto
4. **Comparte ejemplos** - Crea templates para otros

### Mejores Prácticas

1. **Usa entornos virtuales** - Para Python
2. **Mantén dependencias actualizadas** - Regularmente
3. **Ejecuta tests** - Antes de cada commit
4. **Documenta cambios** - Especialmente en generadores
5. **Sigue las convenciones** - Mantén consistencia

---

Si tu pregunta no está en esta FAQ, por favor crea un issue o inicia una discusión. ¡Estamos aquí para ayudar! 🚀
