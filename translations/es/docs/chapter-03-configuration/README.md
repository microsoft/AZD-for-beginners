# Capítulo 3: Configuración y autenticación

**📚 Curso**: [AZD For Beginners](../../README.md) | **⏱️ Duración**: 90-150 minutos, incluida la práctica de integración | **⭐ Complejidad**: Intermedio

---

## Descripción general

Este capítulo abarca la configuración del entorno, los patrones de autenticación y las prácticas recomendadas de seguridad para las implementaciones con Azure Developer CLI.

> **Alcance de la revisión:** Los comandos del capítulo se revisaron con respecto a `azd 1.37.2` en noviembre.
> La validación independiente de [la validación de ejemplo de diciembre](../../examples/VALIDATION.md) usa
> `azd 1.40.2` e incluye algunas comprobaciones seleccionadas en Azure en vivo, no todos los fragmentos de las lecciones.

## Objetivos de aprendizaje

Al completar este capítulo, podrás:
- Dominar la jerarquía de configuración de AZD
- Administrar varios entornos (desarrollo, preparación, producción)
- Implementar autenticación segura con identidades administradas
- Configurar ajustes específicos del entorno

---

## 📚 Lecciones

| # | Lección | Descripción | Tiempo |
|---|--------|-------------|------|
| 1 | [Guía de configuración](configuration.md) | Configuración y administración del entorno | 30 min |
| 2 | [Autenticación y seguridad](authsecurity.md) | Patrones de identidad administrada y RBAC | 30 min |

---

## 🚀 Inicio rápido

Ejecuta desde la raíz de una aplicación de **azd ya inicializada**, no desde el repositorio del curso. Usa nombres de entorno que no estén en uso si estos ya existen.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` es ilustrativo: solo afecta a la infraestructura si tu plantilla lo utiliza explícitamente. Los valores normales de `azd env set` se guardan localmente en texto sin cifrar; no son un almacenamiento seguro de secretos.

---

## 🔧 Jerarquía de configuración

Mantén separadas estas tres superficies de configuración: las preferencias globales (`azd config`), la estructura del proyecto (`azure.yaml`), y los valores específicos de cada entorno (`azd env`). Las marcas solo anulan los ajustes que admiten; no existe una superposición universal de variables de entorno arbitrarias sobre `azure.yaml` o Bicep.

---

## 🔐 Prácticas recomendadas de seguridad

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Navegación

| Dirección | Capítulo |
|-----------|---------|
| **Anterior** | [Capítulo 2: Desarrollo con IA](../chapter-02-ai-development/README.md) |
| **Siguiente** | [Capítulo 4: Infraestructura](../chapter-04-infrastructure/README.md) |

---

## 📖 Recursos relacionados

- [Comprobaciones previas a la implementación](../chapter-06-pre-deployment/README.md)
- [Solución de problemas](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->