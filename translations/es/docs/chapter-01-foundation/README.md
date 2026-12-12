# Capítulo 1: Fundamentos e inicio rápido

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duración**: 75-120 minutos, incluido el primer despliegue; los ejercicios adicionales llevan más tiempo | **⭐ Complejidad**: Principiante

---

## Descripción general

Este capítulo presenta Azure Developer CLI (azd) y sus conceptos fundamentales. Aprenderás los conceptos básicos, instalarás las herramientas y desplegarás tu primera aplicación en Azure.

> **Alcance de la revisión:** Los comandos del capítulo se revisaron con `azd 1.37.2` en noviembre.
> La [validación independiente de los ejemplos de diciembre](../../examples/VALIDATION.md) usa
> `azd 1.40.2` e incluye algunas comprobaciones en Azure en vivo, no todos los fragmentos de las lecciones.

## Objetivos de aprendizaje

Al completar este capítulo, podrás:
- Entender qué es Azure Developer CLI y en qué se diferencia de Azure CLI
- Instalar y configurar AZD en tu plataforma
- Desplegar tu primera aplicación en Azure con `azd up`
- Limpiar los recursos con `azd down`

---

## 📚 Lecciones

| # | Lección | Descripción | Duración |
|---|--------|-------------|------|
| 1 | [Conceptos básicos de AZD](azd-basics.md) | Conceptos básicos, terminología y estructura del proyecto | 15 min |
| 2 | [Instalación y configuración](installation.md) | Guías de instalación específicas para cada plataforma | 10 min |
| 3 | [Tu primer proyecto](first-project.md) | Práctica: desplegar una aplicación web en Azure | 20 min |
| 4 | [Usa tu propia aplicación](bring-your-own-app.md) | Añade azd a un proyecto existente | 15 min |
| 5 | [Contenedores de desarrollo y Codespaces](dev-containers.md) | Entornos azd reproducibles con contenedores de desarrollo | 15 min |

---

## ✅ Empieza aquí: valida tu configuración

Antes de empezar, confirma que tu equipo local está listo para la plantilla del capítulo 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Si el script indica que faltan herramientas, instálalas primero y luego continúa con el capítulo.

---

## 🚀 Inicio rápido

Ejecuta estos comandos de Bash desde la raíz del repositorio con Docker en ejecución. Usa el
ejemplo local de Flask mantenido; las plantillas antiguas de tareas pendientes están archivadas.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Respuesta de estado esperada: HTTP 200 con `"status": "healthy"`. Sigue la
[guía del ejemplo](../../../../examples/container-app/simple-flask-api) para comprobar las operaciones CRUD.
Confirma la eliminación de los recursos en Azure; no uses force ni purge como opción predeterminada.

---

## ✅ Criterios de éxito

Al completar este capítulo, deberías poder:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Siguiente** | [Capítulo 2: Desarrollo con IA como prioridad](../chapter-02-ai-development/README.md) |
| **Ir a** | [Capítulo 3: Configuración](../chapter-03-configuration/README.md) |

---

## 📖 Recursos relacionados

- [Hoja de referencia de comandos](../../resources/cheat-sheet.md)
- [Preguntas frecuentes](../../resources/faq.md)
- [Glosario](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->