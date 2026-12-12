# Capítulo 8: Patrones de producción y empresariales

**📚 Curso**: [AZD For Beginners](../../README.md) | **⏱Duración**: 2-3 horas | **⭐ Complejidad**: Avanzado

---

## Descripción general

Este capítulo abarca patrones de implementación listos para empresas, refuerzo de la seguridad, supervisión y optimización de costos para cargas de trabajo de IA en producción.

Esta es una referencia arquitectónica, no una plantilla de producción completa lista para implementar. Los ejemplos omiten detalles de integración que deberá proporcionar y probar en su propia aplicación; leer la lista de verificación no certifica que esté lista para producción.

> **Actualización de Foundry GA (2026-11-09):** Utilice `azd >= 1.37.0` y el paquete 1.0 de disponibilidad general `microsoft.foundry` para el flujo de trabajo de Foundry; las evaluaciones se instalan por separado. Consulte [el alcance de la versión y la migración](production-ai-practices.md#recent-release-changes-and-fixes) y el [ejemplo de canalización autenticada](production-ai-practices.md#cicd-pipeline-configuration). Esta es una revisión de la documentación, no una validación de una implementación activa ni una declaración general de disponibilidad para las características opcionales en versión preliminar.

> **Evidencia de ejemplo (2026-12-10):** Consulte el [registro de validación de azd 1.40.2](../../examples/VALIDATION.md)
> para ver comprobaciones específicas de aplicaciones activas y las brechas restantes. Estas comprobaciones no
> demuestran que esté lista para producción, su resiliencia ni la implementación de los patrones aquí descritos.

## Objetivos de aprendizaje

Al completar este capítulo, podrá:
- Implementar aplicaciones resilientes en varias regiones
- Implementar patrones de seguridad empresariales
- Configurar una supervisión integral
- Optimizar los costos a escala
- Configurar canalizaciones de CI/CD con AZD

---

## 📚 Lecciones

| # | Lección | Descripción | Duración |
|---|--------|-------------|------|
| 1 | [Prácticas de IA para producción](production-ai-practices.md) | Patrones de implementación empresarial | 90 min |

---

## 🚀 Lista de verificación para producción

- [ ] Implementación en varias regiones para mayor resiliencia
- [ ] Identidad administrada para la autenticación (sin claves)
- [ ] Application Insights para la supervisión
- [ ] Presupuestos y alertas de costos configurados
- [ ] Análisis de seguridad habilitado
- [ ] Canalización de CI/Integración de canalizaciones de CD
- [ ] Plan de recuperación ante desastres

---

## 🏗️ Patrones de arquitectura

### Patrón 1: IA de microservicios

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Patrón 2: IA basada en eventos

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Prácticas recomendadas de seguridad

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Optimización de costos

| Estrategia | Restricción principal |
|----------|---------|
| Escalado a cero (Container Apps) | Requiere un desencadenador adecuado; otros servicios siguen generando costos |
| Usar niveles de consumo para desarrollo | Comparar los precios de los servicios seleccionados y la carga de trabajo |
| Escalado programado | Escalado mediante la infraestructura admitida/automatización |
| Reservas/capacidad aprovisionada | Solo cuando sea compatible; los compromisos pueden aumentar los costos por capacidad inactiva |

Utilice el [patrón completo de recurso de presupuesto](production-ai-practices.md#2-cost-monitoring-and-budgets) con una fecha de inicio válida, un ámbito de facturación, destinatarios y permisos. Un presupuesto envía alertas; no limita el gasto. Los ahorros dependen de la utilización medida y no se garantizan porcentajes de ahorro.

---

## 📊 Configuración de la supervisión

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 7: Solución de problemas](../chapter-07-troubleshooting/README.md) |
| **Curso completado** | [Inicio del curso](../../README.md) |

---

## 📖 Recursos relacionados

- [Guía de agentes de IA](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Soluciones multiagente](../chapter-05-multi-agent/README.md)
- [Ejemplo de microservicios](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->