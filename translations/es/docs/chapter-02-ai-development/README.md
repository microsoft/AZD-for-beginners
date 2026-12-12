# Capítulo 2: Desarrollo centrado en la IA

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duración**: 4-5 horas, incluido el taller | **⭐ Complejidad**: Intermedio

---

## Descripción general

Este capítulo se centra en implementar aplicaciones con IA mediante Azure Developer CLI y los servicios de Microsoft Foundry. Desde aplicaciones sencillas de chat con IA hasta agentes inteligentes con herramientas.

> **Actualización de disponibilidad general de Foundry (2026-11-09):** El `microsoft.foundry` paquete 1.0 está [disponible de forma general](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Usa `azd >= 1.37.0`; las evaluaciones siguen requiriendo una instalación independiente. El [recorrido guiado del agente hospedado](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) incluye pruebas locales con Agent Inspector e implementación remota del código. Esta es una revisión de la documentación, no una validación de una implementación en vivo; las funciones de vista previa opcionales conservan su propio estado.

> **Evidencia de ejemplo (2026-12-10):** El [registro de validación de azd 1.40.2](../../examples/VALIDATION.md)
> incluye inferencia local sin contraseña mediante la CLI de chat. Eso no valida las
> aplicaciones de agente del recorrido guiado del agente hospedado, las evaluaciones ni las aplicaciones completas de RAG externo/.

## Objetivos de aprendizaje

Al completar este capítulo, podrás:
- Implementar aplicaciones de IA mediante plantillas prediseñadas de AZD
- Comprender la integración de Microsoft Foundry con AZD
- Instalar el paquete de disponibilidad general y probar localmente un agente hospedado antes de implementar su código fuente en Foundry
- Revisar `azure.yaml`, los recursos de evaluación y la limpieza de proyectos nuevos frente a proyectos reutilizados
- Configurar y personalizar agentes de IA con herramientas
- Implementar aplicaciones de RAG (generación aumentada por recuperación) aplicaciones

---

## 📚 Lecciones

| # | Lección | Descripción | Duración |
|---|--------|-------------|------|
| 1 | [Integración con Microsoft Foundry](microsoft-foundry-integration.md) | Paquete de disponibilidad general, flujo de trabajo del agente hospedado de local a la nube y evaluaciones | 60 min |
| 2 | [Guía de agentes de IA](agents.md) | Implementa agentes inteligentes con herramientas | 45 min |
| 3 | [Implementación de modelos de IA](ai-model-deployment.md) | Implementa y configura modelos de IA | 30 min |
| 4 | [Laboratorio práctico de IA](ai-workshop-lab.md) | Práctica: explora una plantilla y planifica su conversión | 2-3 horas |

---

## 🚀 Inicio rápido

Elige una opción en un directorio nuevo y vacío. El argumento final `.` inicializa el directorio actual; de lo contrario, AZD puede crear un subdirectorio sin cambiar el directorio de trabajo de tu shell.

Para la ruta de **implementación del código de un agente hospedado de disponibilidad general**, empieza con el [recorrido guiado](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Requiere AZD 1.37.0 o posterior, la versión actual de uv, Python 3.13 o posterior, permisos de Foundry y cuota de modelos. Las plantillas de aplicaciones completas de abajo son alternativas, no requisitos previos para ese recorrido.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Plantillas de IA destacadas

| Plantilla | Descripción | Servicios |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Chat RAG con citas | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agente de IA con herramientas | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Chat básico con IA | OpenAI + Container Apps |

---

## 💰 Consideraciones sobre los costos

Son rangos ilustrativos, no presupuestos ni límites; el tráfico de modelos, las SKU de proceso de Search/y la región, así como las funciones opcionales, pueden hacer que se superen. Revisa las indicaciones de precios actuales de la muestra que elijas antes de aprovisionar recursos.

| Entorno | Costo mensual estimado |
|-------------|----------------------|
| Desarrollo | $80-150 |
| Pruebas | $150-300 |
| Producción | $300-3,500+ |

**Limpieza:** Revisa `azd down` antes de confirmar: si se trata de un proyecto de Foundry recién creado, se elimina el grupo de recursos y todo lo que contiene. Si se trata de un proyecto de Foundry reutilizado, el proyecto y los recursos del agente permanecen; sigue las [indicaciones de limpieza del recorrido guiado](microsoft-foundry-integration.md#7-clean-up-deliberately) para quitar por separado los recursos que no quieras.

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 1: Fundamentos](../chapter-01-foundation/README.md) |
| **Siguiente** | [Capítulo 3: Configuración](../chapter-03-configuration/README.md) |
| **Ir directamente a** | [Capítulo 8: Patrones de producción](../chapter-08-production/README.md) |

---

## 📖 Recursos relacionados

- [Solución de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Prácticas de IA para producción](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->