# Contributing to Project Starter Kit

¡Gracias por tu interés en contribuir al Project Starter Kit! Este documento te guiará a través del proceso de contribución.

## 📋 Tabla de Contenidos

- [Código de Conducta](#código-de-conducta)
- [Cómo Contribuir](#cómo-contribuir)
- [Configuración del Entorno](#configuración-del-entorno)
- [Proceso de Desarrollo](#proceso-de-desarrollo)
- [Estándares de Código](#estándares-de-código)
- [Testing](#testing)
- [Pull Requests](#pull-requests)
- [Reportar Issues](#reportar-issues)

## 🤝 Código de Conducta

Este proyecto sigue un código de conducta para asegurar un ambiente acogedor y respetuoso para todos los contribuidores.

### Nuestros Compromisos

- Ser respetuosos y inclusivos
- Aceptar críticas constructivas
- Enfocarse en lo que es mejor para la comunidad
- Mostrar empatía hacia otros miembros de la comunidad

### Comportamiento Inaceptable

- Uso de lenguaje o imágenes sexualizadas
- Trolling, comentarios insultantes o despectivos
- Acoso público o privado
- Publicar información privada sin permiso
- Cualquier conducta inapropiada en un contexto profesional

## 🚀 Cómo Contribuir

### Tipos de Contribuciones

1. **Reportar bugs** - Ayúdanos a mejorar la calidad
2. **Sugerir mejoras** - Propón nuevas funcionalidades
3. **Mejorar documentación** - Haz el proyecto más accesible
4. **Escribir código** - Implementa nuevas funcionalidades
5. **Escribir tests** - Mejora la cobertura de tests

### Proceso de Contribución

1. **Fork** el repositorio
2. **Crea** una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. **Commit** tus cambios (`git commit -m 'Agrega nueva funcionalidad'`)
4. **Push** a la rama (`git push origin feature/nueva-funcionalidad`)
5. **Abre** un Pull Request

## ⚙️ Configuración del Entorno

### Requisitos

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- Git

### Instalación

```bash
# Clona tu fork
git clone https://github.com/tu-usuario/project-starter-kit.git
cd project-starter-kit

# Instala dependencias Python
pip install -r requirements.txt

# Instala dependencias Node.js
npm install

# Ejecuta tests para verificar instalación
python run_tests.py
```

### Estructura del Proyecto

```
PROJECT_STARTER_KIT/
├── 00-METHODOLOGY/     # Metodología y filosofía
├── 01-TEMPLATES/       # Templates y ejemplos
├── 02-SCHEMAS/         # Validación y schemas
├── 03-GUIDELINES/      # Reglas y convenciones
├── 04-GENERATORS/      # Generadores de código
├── 05-PROJECT-PHASES/  # Fases del proyecto
└── tests/              # Tests automatizados
```

## 🔧 Proceso de Desarrollo

### 1. Entender la Filosofía

Antes de contribuir, lee estos archivos:
- `00-METHODOLOGY/01-overview.md` - Filosofía del proyecto
- `03-GUIDELINES/01-golden-rules.md` - Reglas fundamentales
- `03-GUIDELINES/02-naming-conventions.md` - Convenciones de nombres

### 2. Identificar el Área de Trabajo

- **Metodología**: Mejorar la filosofía y procesos
- **Templates**: Crear nuevos templates o mejorar existentes
- **Schemas**: Mejorar validación y schemas JSON
- **Generadores**: Mejorar o crear nuevos generadores
- **Documentación**: Mejorar guías y ejemplos
- **Tests**: Aumentar cobertura de tests

### 3. Desarrollo Incremental

Sigue el principio de desarrollo incremental:
1. **Planifica** el cambio
2. **Implementa** la funcionalidad mínima
3. **Valida** con tests
4. **Itera** y mejora
5. **Documenta** los cambios

## 📝 Estándares de Código

### Python

```python
# Usar type hints
def process_data(data: Dict[str, Any]) -> List[str]:
    """Procesa datos y retorna lista de strings."""
    pass

# Documentar funciones
def generate_types(entity: Dict[str, Any]) -> str:
    """
    Genera tipos TypeScript para una entidad.
    
    Args:
        entity: Diccionario con información de la entidad
        
    Returns:
        String con tipos TypeScript generados
    """
    pass

# Usar naming_utils para consistencia
from naming_utils import EntityNaming
entity_names = EntityNaming.get_entity_names("UserProfile")
```

### JavaScript/TypeScript

```typescript
// Usar interfaces
interface UserData {
  id: string;
  name: string;
  email: string;
}

// Documentar funciones
/**
 * Procesa datos de usuario
 * @param userData - Datos del usuario
 * @returns Datos procesados
 */
function processUserData(userData: UserData): ProcessedUserData {
  // Implementación
}
```

### JSON

```json
{
  "project": {
    "name": "Example Project",
    "version": "1.0.0",
    "description": "Example project description"
  },
  "entities": [
    {
      "name": "User",
      "description": "User entity",
      "fields": [
        {
          "name": "username",
          "type": "string",
          "required": true,
          "description": "Username field"
        }
      ]
    }
  ]
}
```

### Markdown

```markdown
# Título Principal

## Subtítulo

### Sub-subtítulo

- Lista con viñetas
- Otro elemento

1. Lista numerada
2. Segundo elemento

**Texto en negrita**
*Texto en cursiva*
`Código inline`

```python
# Bloque de código
def example():
    pass
```
```

## 🧪 Testing

### Ejecutar Tests

```bash
# Todos los tests
python run_tests.py

# Test específico
python run_tests.py TestNamingConverter

# Con verbose
python run_tests.py -v
```

### Escribir Tests

```python
import unittest
from naming_utils import NamingConverter

class TestNamingConverter(unittest.TestCase):
    def test_snake_to_camel(self):
        """Test conversión snake_case a camelCase"""
        converter = NamingConverter()
        result = converter.snake_to_camel("user_profile")
        self.assertEqual(result, "userProfile")
    
    def test_edge_cases(self):
        """Test casos límite"""
        converter = NamingConverter()
        self.assertEqual(converter.snake_to_camel(""), "")
        self.assertEqual(converter.snake_to_camel("single"), "single")
```

### Cobertura de Tests

- **Mínimo**: 80% de cobertura
- **Objetivo**: 90% de cobertura
- **Crítico**: 100% para funciones core

## 🔄 Pull Requests

### Antes de Enviar

- [ ] Tests pasan (`python run_tests.py`)
- [ ] Código sigue estándares
- [ ] Documentación actualizada
- [ ] Commits descriptivos
- [ ] Branch actualizada con main

### Estructura del PR

```markdown
## Descripción
Breve descripción de los cambios

## Tipo de Cambio
- [ ] Bug fix
- [ ] Nueva funcionalidad
- [ ] Mejora de documentación
- [ ] Refactoring
- [ ] Test

## Cambios Realizados
- Cambio 1
- Cambio 2
- Cambio 3

## Testing
- [ ] Tests unitarios
- [ ] Tests de integración
- [ ] Tests manuales

## Checklist
- [ ] Código sigue estándares
- [ ] Documentación actualizada
- [ ] Tests pasan
- [ ] No hay breaking changes
```

### Proceso de Review

1. **Automático**: Tests y validación
2. **Review**: Al menos 1 aprobación
3. **Merge**: Solo después de aprobación

## 🐛 Reportar Issues

### Antes de Reportar

1. Busca en issues existentes
2. Verifica que no esté reportado
3. Revisa documentación

### Información Requerida

```markdown
## Descripción
Descripción clara del problema

## Pasos para Reproducir
1. Paso 1
2. Paso 2
3. Paso 3

## Comportamiento Esperado
Qué debería pasar

## Comportamiento Actual
Qué está pasando

## Información del Entorno
- OS: [e.g. Ubuntu 20.04]
- Python: [e.g. 3.11.0]
- Node.js: [e.g. 18.17.0]
- Docker: [e.g. 24.0.7]

## Logs/Errores
```
Error completo aquí
```

## Screenshots
Si aplica, adjunta screenshots
```

### Tipos de Issues

- **Bug**: Comportamiento incorrecto
- **Enhancement**: Mejora de funcionalidad
- **Documentation**: Mejora de documentación
- **Question**: Pregunta o duda

## 📚 Recursos Adicionales

### Documentación

- [README.md](README.md) - Introducción al proyecto
- [INSTALLATION.md](INSTALLATION.md) - Guía de instalación
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - Solución de problemas
- [FAQ.md](FAQ.md) - Preguntas frecuentes

### Enlaces Útiles

- [Guía de Git](https://git-scm.com/docs)
- [Python Style Guide](https://pep8.org/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [JSON Schema](https://json-schema.org/)

### Comunidad

- **Discussions**: Para preguntas y discusiones
- **Issues**: Para bugs y mejoras
- **Pull Requests**: Para contribuciones de código

## 🎉 Reconocimientos

Gracias a todos los contribuidores que hacen posible este proyecto:

- [Lista de contribuidores](CONTRIBUTORS.md)

## 📞 Contacto

Si tienes preguntas sobre contribuir:

- **Issues**: Para preguntas públicas
- **Discussions**: Para discusiones generales
- **Email**: [tu-email@ejemplo.com]

---

¡Gracias por contribuir al Project Starter Kit! 🚀
