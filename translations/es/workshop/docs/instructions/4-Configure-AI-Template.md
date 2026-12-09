# 4. Configurar una plantilla

> [!TIP]
> **Al finalizar este módulo, podrás:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. Empieza con la plantilla real

Abre el [`azure.yaml` en Introducción a los agentes de IA](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) en el repositorio que inicializaste. La plantilla original puede cambiar independientemente de este taller. El siguiente **fragmento** se verificó el 4 de noviembre de 2026; no sustituye al archivo completo:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` identifica el proyecto de AZD; `metadata.template` registra la versión de la plantilla.
- `requiredVersions.azd` es el mínimo requerido por la plantilla, no una recomendación para seguir usando una CLI antigua. Usa una versión actual de AZD que tenga soporte.
- `services` define los destinos de implementación de la aplicación. Esta plantilla implementa su API de Python y su frontend como un único servicio de Container Apps.
- `project` es relativo a `azure.yaml`.
- `remoteBuild` solicita una compilación remota del contenedor. Tu identidad aún necesita los permisos de Azure necesarios.

Los archivos Bicep de la plantilla en `infra/`, y no solo la lista de `services`, declaran recursos como Microsoft Foundry, implementaciones de modelos, almacenamiento y Azure AI Search opcional.

## 2. Comprende los hooks del ciclo de vida

Inspecciona la sección `hooks` y los scripts a los que hace referencia antes de ejecutar la plantilla. La versión revisada contiene:

| Hook | Propósito | Comportamiento importante |
|------|---------|--------------------|
| `preup` | Validar las entradas del entorno de la plantilla antes del flujo de trabajo de `up` | Los scripts de shell específicos de cada plataforma pueden detener el flujo de trabajo si se produce un error |
| `postdeploy` | Ejecutar la configuración específica de la plantilla después de implementar la aplicación | Inspecciona `continueOnError` y el resultado del script; una implementación correcta no demuestra que todas las tareas de configuración se hayan completado correctamente |

Esta versión **no** contiene el hook antiguo `postprovision` / `write_env` que aparece en material anterior del taller. No copies referencias a hooks para scripts que ya no existen.

Las claves de hook seleccionan eventos del ciclo de vida; `posix` y `windows` seleccionan implementaciones de plataforma. `shell`, `run`, `interactive` y `continueOnError` controlan la ejecución. Son scripts ejecutables con tus permisos, así que revísalos igual que revisarías el código de una aplicación.

Consulta la [documentación de hooks de AZD](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) para ver el ciclo de vida completo.

## 3. Rastrea las entradas del entorno hasta la infraestructura

Ejecuta estos comandos desde el repositorio de ejemplo inicializado:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

Inspecciona `infra/main.parameters.json` para ver qué variables de entorno consume realmente la plantilla. Establecer un nombre arbitrario con `azd env set` no cambia automáticamente un recurso de Azure.

Los valores predeterminados revisados incluyen:

| Entrada | Valor predeterminado / propósito |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; las unidades de cuota dependen del modelo y del tipo de implementación |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; déjalo deshabilitado a menos que se haya revisado el manejo de datos |

Estas son entradas específicas del ejemplo, no configuraciones globales de AZD. Consulta la [documentación de compatibilidad de modelos y regiones](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) y la cuota de tu suscripción antes de elegir un modelo, SKU, capacidad o ubicación. No interpretes cada unidad de capacidad como 1.000 tokens por minuto.

Para seleccionar otro modelo de chat, actualiza juntos su **nombre, versión, formato, SKU y capacidad** compatibles, siguiendo la [guía de personalización del ejemplo](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md). Si cambias solo el nombre, la versión o el tipo de implementación podrían quedar incompatibles.

## 4. Laboratorio: habilitar la búsqueda opcional y el seguimiento

> [!WARNING]
> **Esta configuración puede agregar recursos facturables**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

Los cambios en la infraestructura requieren aprovisionamiento; `azd deploy` por sí solo solo implementa servicios de aplicación. Para la indexación de búsqueda y las opciones de recuperación compatibles, sigue la [guía de AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md). Para la supervisión, sigue la [guía de observabilidad](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

No habilites la captura del contenido de indicaciones y respuestas con datos reales de clientes sin contar con el consentimiento necesario, los controles de acceso, la política de retención y la eliminación de datos sensibles.

## 5. Recursos existentes y CI/CD

Para reutilizar un proyecto de Foundry, sigue las [instrucciones para recursos existentes](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources) del ejemplo. Establecer `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` cambia la ruta de implementación; en ese caso, la plantilla no crea Application Insights ni AI Search. Verifica explícitamente las dependencias, las asignaciones de roles y las implementaciones de modelos.

La sección `pipeline.variables` controla los valores que se pasan a una canalización generada; no es un almacén de secretos ni crea recursos de Azure. Prefiere la identidad administrada en la aplicación y OIDC para CI/CD. Los archivos de entorno de AZD son texto sin formato y no deben confirmarse en el repositorio.

AZD admite la importación de un archivo dotenv confiable y preparado localmente:

```bash
azd env set --file .env
```

Revisa ese archivo antes de importarlo y no muestres archivos de entorno que contengan secretos en terminales compartidas ni en los registros de CI.

## 6. Comprueba lo que has aprendido

- ¿Qué servicio de `azure.yaml` implementa la aplicación?
- ¿Qué parámetro de infraestructura consume cada valor que cambiaste?
- ¿Qué cambios requieren aprovisionamiento en lugar de solo implementación?
- ¿La región y la suscripción seleccionadas admitían el modelo y la cuota?
- ¿Se completaron correctamente todos los hooks de configuración y puedes verificar el comportamiento de la aplicación implementada?

Continúa con [Personalizar una plantilla](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->