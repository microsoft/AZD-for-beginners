# Capítulo 5: Soluciones de IA multiagente

**📚 Curso**: [AZD For Beginners](../../README.md) | **⏱️ Duración**: 2-3 horas | **⭐ Complejidad**: Avanzado

---

## Descripción general

Este capítulo abarca patrones avanzados de arquitectura multiagente, orquestación de agentes y el trabajo de diseño necesario para implementaciones en producción.

> **Alcance de la revisión:** La orientación sobre los comandos del capítulo se revisó con respecto a `azd 1.37.2`
> en noviembre. La [validación de ejemplo de diciembre](../../examples/VALIDATION.md)
> usa `azd 1.40.2`; las llamadas al modelo de retail no certifican una aplicación multiagente funcional.

## Objetivos de aprendizaje

Al completar este capítulo, podrás:
- Comprender patrones de arquitectura multiagente
- Implementar sistemas coordinados de agentes de IA
- Implementar la comunicación entre agentes
- Identificar los requisitos de implementación y operaciones antes de producción

---

## 📚 Lecciones

| # | Lección | Descripción | Tiempo |
|---|--------|-------------|------|
| 1 | [Fundamentos multiagente](multi-agent-basics.md) | Práctica: implementa una aplicación multiagente funcional con `azd up` | 45 min |
| 2 | [Patrones de coordinación](../chapter-06-pre-deployment/coordination-patterns.md) | Estrategias de orquestación de agentes (continúa en el capítulo 6) | 30 min |
| 3 | [Implementación de plantilla ARM](../../examples/retail-multiagent-arm-template/README.md) | Esqueleto de infraestructura y comprobaciones de modelos sintéticos; no es una aplicación de agente | Depende del plan |

> **Empieza con la lección 1.** Es la única lección totalmente práctica e implementable de este capítulo. La lección 2 está en el capítulo 6 (se comparte con la planificación previa a la implementación), y la [Solución multiagente de Retail](../../examples/retail-scenario.md) es un plano de arquitectura: una referencia de diseño, no una plantilla de un solo comando.

---

## 🚀 Inicio rápido

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **¿Qué enfoque?** Usa `azd init --template` de forma interactiva, o `azd ai agent init` para adoptar un proyecto de agente actual. Consulta la `azd ai agent init --template <path-to-azure.yaml>` referencia de AZD AI CLI [referencia de AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) para conocer los requisitos de versión y la migración de evaluación.

Ejecuta estas alternativas en carpetas vacías independientes. El flujo de trabajo de Foundry GA requiere `azd >= 1.37.0`; su flujo interactivo no genera la canalización personalizada de Service Bus de la lección sobre coordinación. Para pruebas locales, implementación de código y limpieza de proyectos nuevos o reutilizados, sigue el [tutorial de agente hospedado](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Arquitectura multiagente

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Solución destacada: Multiagente de Retail

La [Solución multiagente de Retail](../../examples/retail-scenario.md) propone
la siguiente arquitectura; estos agentes no están implementados por sus
contenedores de marcador de posición:

- **Agente de cliente**: Gestiona las interacciones y preferencias del usuario
- **Agente de inventario**: Gestiona el inventario y el procesamiento de pedidos
- **Orquestador**: Coordina a los agentes
- **Memoria compartida**: Gestión del contexto entre agentes

### Servicios utilizados

| Servicio | Propósito |
|---------|---------|
| Modelos de Microsoft Foundry | Comprensión del lenguaje |
| Azure AI Search | Catálogo de productos |
| Cosmos DB | Estado y memoria del agente |
| Container Apps | Alojamiento de agentes |
| Application Insights | Supervisión |

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 4: Infraestructura](../chapter-04-infrastructure/README.md) |
| **Siguiente** | [Capítulo 6: Antes de la implementación](../chapter-06-pre-deployment/README.md) |

---

## 📖 Recursos relacionados

- [Guía de agentes de IA](../chapter-02-ai-development/agents.md)
- [Prácticas de IA para producción](../chapter-08-production/production-ai-practices.md)
- [Solución de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->