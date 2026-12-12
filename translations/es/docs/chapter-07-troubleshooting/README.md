# Capítulo 7: Solución de problemas y depuración

**📚 Curso**: [AZD para principiantes](../../README.md) | **⏱️ Duración**: 1-1,5 horas | **⭐ Complejidad**: Intermedio

---

## Descripción general

Este capítulo te ayuda a diagnosticar y resolver problemas comunes al trabajar con Azure Developer CLI, desde errores de implementación hasta problemas específicos de IA.

> **Alcance de la revisión:** La guía de comandos del capítulo se revisó con respecto a `azd 1.37.2`
> en noviembre. La validación independiente de ejemplos de [diciembre](../../examples/VALIDATION.md)
> utiliza `azd 1.40.2` y registra los errores y límites reales de los servicios.
> Sustituye los nombres e identificadores de recursos de ejemplo; nunca publiques diagnósticos privados sin depurar.

## Objetivos de aprendizaje

Al completar este capítulo, podrás:
- Diagnosticar errores comunes de implementación de AZD
- Depurar problemas de autenticación y permisos
- Resolver problemas de conectividad de servicios de IA
- Usar Azure Portal y la CLI para solucionar problemas

---

## 📚 Lecciones

| # | Lección | Descripción | Duración |
|---|--------|-------------|------|
| 1 | [Problemas comunes](common-issues.md) | Problemas frecuentes | 30 min |
| 2 | [Guía de depuración](debugging.md) | Estrategias de depuración paso a paso | 45 min |
| 3 | [Solución de problemas de IA](ai-troubleshooting.md) | Problemas específicos de IA | 30 min |

---

## 🚨 Soluciones rápidas

### Problemas de autenticación
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Errores de aprovisionamiento
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Conflictos de recursos
Primero, inspecciona el recurso existente y los errores de implementación. No elimines un entorno compartido o de producción para resolver un conflicto de nombres. Para un **entorno desechable nuevo**, usa un nombre único:

```bash
azd env new different-name
azd up
```

### Cuota excedida
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Cambiar `AZURE_LOCATION` no traslada los recursos existentes y puede causar conflictos de ubicación al volver a implementar.

---

## 📋 Referencia de códigos de error

| Error | Causa | Solución |
|-------|-------|----------|
| `AuthenticationError` | No has iniciado sesión | `azd auth login` |
| `ResourceNotFound` | Falta un recurso | Comprueba los nombres de los recursos |
| `QuotaExceeded` | Límites de la suscripción | Solicita un aumento de cuota |
| `InvalidTemplate` | Error de sintaxis de Bicep | `az bicep build` |
| `Conflict` | El recurso ya existe | Usa un nombre nuevo o elimina el recurso |
| `Forbidden` | Permisos insuficientes | Comprueba los roles de RBAC |

---

## 🔄 Restablecimiento y recuperación

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

El restablecimiento completo elimina datos y puede cambiar los puntos de conexión. Haz una copia de seguridad primero y revisa las indicaciones interactivas de eliminación. `--force --purge` solo resulta apropiado para entornos desechables cuando se pretende realizar una eliminación irreversible.

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 6: Antes de la implementación](../chapter-06-pre-deployment/README.md) |
| **Siguiente** | [Capítulo 8: Producción](../chapter-08-production/README.md) |

---

## 📖 Recursos relacionados

- [Comprobaciones previas a la implementación](../chapter-06-pre-deployment/preflight-checks.md)
- [Guía de configuración](../chapter-03-configuration/configuration.md)
- [Incidencias de AZD en GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->