# Implementación de modelos de IA con Azure Developer CLI

**Navegación por capítulos:**
- **📚 Página principal del curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo actual**: Capítulo 2: Desarrollo centrado en la IA
- **⬅️ Anterior**: [Agentes de IA](agents.md)
- **➡️ Siguiente**: [Laboratorio práctico de IA](ai-workshop-lab.md)
- **🚀 Capítulo siguiente**: [Capítulo 3: Configuración](../chapter-03-configuration/configuration.md)

Esta guía ofrece instrucciones completas para implementar modelos de IA mediante plantillas de AZD y abarca desde la selección del modelo hasta los patrones de implementación en producción.

> **Revisión de la versión (2026-11-04):** Los cambios relacionados de CLI se revisaron según las `azd` `1.37.2`; la disponibilidad de modelos, las versiones y la cuota dependen de la región y la suscripción. `azd deploy --timeout <seconds>` controla la ventana de implementación del servicio, no garantiza la activación del agente. Consulta las [notas de la versión actuales y la guía de migración de IA](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Actualización de modelos (2026-12-10):** Los ejemplos siguientes usan modelos GA verificados en el catálogo,
> no las versiones de GPT-4.1 que ahora figuran como `Legacy`. Comprueba el ciclo de vida **y la** cuota de SKU/antes de
> cada implementación; excluye las versiones heredadas, obsoletas y retiradas. Para un proyecto sin contraseña y un cliente v1 actual, usa el
> ejemplo de chat local
> [ejemplo de chat local](../../examples/azure-openai-chat/README.md).

## Índice

- [Estrategia de selección de modelos](#model-selection-strategy)
- [Configuración de AZD para modelos de IA](#azd-configuration-for-ai-models)
- [Patrones de implementación](#deployment-patterns)
- [Administración de modelos](#model-management)
- [Consideraciones para producción](#production-considerations)
- [Supervisión y observabilidad](#monitoring-and-observability)

## Estrategia de selección de modelos

### Modelos de Azure OpenAI en Microsoft Foundry

Elige el modelo adecuado para tu caso de uso:

Declara las implementaciones de modelos en Bicep (a continuación), no en `services.*.config.AZURE_OPENAI_MODELS` configuraciones arbitrarias. AZD no interpreta una configuración de este tipo como una lista de recursos de modelos. El `project` de un servicio apunta al código fuente de la aplicación, no a su `infra/` directorio.

Los ejemplos usan la `gpt-5.4-mini` versión **`2026-03-17`**, `gpt-6.1-sol` versión
**`2026-09-29`**, y la versión de inserción **`1`**. Figuraban como
`GenerallyAvailable` en East US 2 en el momento de la revisión. Confirma la versión exacta de cada modelo
y el SKU de implementación en la región de tu/cuenta antes de aprovisionar.

### Planificación de la capacidad de los modelos

| Tipo de modelo | Caso de uso | Demanda ilustrativa de tokens | Consideraciones de costos |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, preguntas y respuestas | 10 000-50 000 TPM | Compara el costo y la calidad para tu carga de trabajo |
| gpt-6.1-sol | Tareas complejas | 20 000-100 000 TPM | Evalúa las mejoras de calidad en relación con el costo de los tokens |
| text-embedding-3-large | Búsqueda, RAG | 30 000-120 000 TPM | Ten en cuenta tanto la ingesta como el tráfico de consultas |
| Whisper | Conversión de voz a texto | Planifica en función de la duración del audio y los límites de solicitudes | No apliques una fórmula de capacidad TPM para modelos de texto |

TPM significa tokens por minuto. ARM `sku.capacity` usa **unidades específicas del/SKU del modelo**,
no TPM sin procesar. No supongas que una unidad siempre equivale a 1000 TPM para un modelo de razonamiento moderno. Comprueba tanto los TPM por unidad como los RPM por unidad en la
documentación de cuotas
[Estos rangos son una demanda ilustrativa, no recomendaciones de dimensionamiento.](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Estos rangos son una demanda ilustrativa, no recomendaciones de dimensionamiento.

## Configuración de AZD para modelos de IA

### Configuración de plantillas de Bicep

Crea implementaciones de modelos mediante plantillas de Bicep:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

Este es un ejemplo de infraestructura con ámbito de grupo de recursos para **desarrollo**, no una plantilla completa de aplicación AZD. La cuenta permite el acceso a la red pública y requiere autenticación de RBAC de/Microsoft Entra ID (`Cognitive Services OpenAI User` para los llamadores). En producción se necesitan el punto de conexión privado, DNS y la conectividad de la aplicación descritos en el capítulo 8. AZD también necesita una plantilla principal/con asignación de parámetros y recursos de alojamiento de aplicaciones; usa un ejemplo funcional para una implementación completa.

### Variables de entorno

Configura el entorno de la aplicación:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Estos nombres los define la aplicación; conéctalos a la configuración del host. El punto de conexión v1 de Azure OpenAI que usa la comprobación de estado siguiente no requiere el `api-version` parámetro de consulta; los `AzureOpenAI` clientes más antiguos sí lo requieren, así que sigue la generación de API que use tu aplicación.

## Patrones de implementación

### Patrón 1: implementación en una sola región

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

Ideal para:
- Desarrollo y pruebas
- Aplicaciones para un solo mercado
- Optimización de costos

### Patrón 2: implementación en varias regiones

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

Las propiedades de cuenta omitidas/deben incluir el SKU; este fragmento no se puede implementar tal como está. Implementa modelos en cada cuenta e implementa por separado el enrutamiento,/la conmutación por error y los controles de residencia de datos.

Ideal para:
- Aplicaciones globales
- Requisitos de alta disponibilidad
- Distribución de carga

### Patrón 3: implementación híbrida

Combina modelos de Microsoft Foundry con otros servicios de IA:

Los siguientes fragmentos presuponen que los nombres y `location` se proporcionan en la plantilla contenedora.

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## Administración de modelos

### Control de versiones

Registra las versiones de los modelos en la configuración de la aplicación o en IaC. Este JSON es un **ejemplo definido por la aplicación**, no un esquema de modelos integrado en AZD; la alternativa debe implementarse y desplegarse explícitamente:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### Actualizaciones de modelos

Usa un hook de AZD para comprobar la disponibilidad en modo de solo lectura y, a continuación, actualiza IaC y aprovisiónalo:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Ejecuta `azd up` **fuera** del hook para aplicar los cambios a la infraestructura de modelos y desplegar el código. No llames nunca a `azd deploy` desde un `predeploy` hook: activa el mismo hook de forma recursiva. `azd deploy --timeout 1800` amplía el tiempo de espera de una implementación de la aplicación; no actualiza los recursos de Bicep.

### Prueba/A/B

El recurso ilustrativo siguiente selecciona un nombre de implementación y una capacidad; crea **una** implementación, no una prueba A//B. Para un experimento real, aprovisiona dos recursos de implementación distintos, dirige a cada uno una fracción controlada de las solicitudes y compara la calidad, la latencia y el costo. Presupone que se usa `openAi` del ejemplo de cuenta:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## Consideraciones para producción

### Planificación de la capacidad

Calcula la capacidad necesaria según los patrones de uso:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

Salida prevista: `Required capacity: 9100 TPM`. Divide entre los TPM por unidad documentados del/SKU del modelo
seleccionado, redondea hacia arriba y verifica los RPM y la estimación de límites de frecuencia del servicio,
incluido el presupuesto de salida solicitado. Esta estimación no garantiza que no haya limitación de velocidad.

### Configuración del escalado automático

Configura el escalado automático para Container Apps:

**Recurso parcial;:** combina las `template.scale` configuraciones con una Container App completa que incluya la ubicación, el entorno administrado, la imagen del contenedor, los recursos y la entrada. Escalar las réplicas no aumenta la cuota del modelo.

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### Optimización de costos

Implementa controles de costos:

**Recurso de presupuesto ilustrativo:** define `budgetStartDate` como el primer día del mes actual en UTC (por ejemplo, `2026-11-01T00:00:00Z` para esta revisión), y sustituye la dirección de contacto. La fecha de inicio debe cumplir las restricciones de fecha vigentes del servicio. Los presupuestos generan alertas según datos de facturación retrasados; no detienen los gastos.

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## Supervisión y observabilidad

### Integración con Application Insights

Configura la supervisión de las cargas de trabajo de IA:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

El fragmento de recurso presupone `applicationInsightsName`, `location`y un `logAnalyticsWorkspace`existente. Aprovisiona la supervisión, pero no instrumenta la aplicación ni crea métricas personalizadas.

### Métricas personalizadas

Registra métricas específicas de IA:

Usa la distribución compatible de OpenTelemetry para [Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), no el `applicationinsights` SDK de Python heredado. Instala `azure-monitor-opentelemetry`, configura `APPLICATIONINSIGHTS_CONNECTION_STRING`e inicializa una vez al arrancar:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

Esto ilustra la emisión de atributos, no la instrumentación real de llamadas al modelo. Envuelve la solicitud real en un span para medir su duración; consulta `dependencies`/`traces` en Application Insights. No envíes instrucciones, respuestas, claves ni mensajes de excepción sin procesar que contengan datos confidenciales.

### Comprobaciones de estado

Implementa la supervisión del estado del servicio de IA:

Instala `fastapi`, `uvicorn`, `httpx`y `azure-identity`. Configura el punto de conexión/con las variables de implementación anteriores y concede al llamador `Cognitive Services OpenAI User`. Esta **sonda de disponibilidad** usa el plano de datos v1 de Azure OpenAI con Microsoft Entra ID; realiza una llamada facturable al modelo. Ejecútala con `uvicorn health:app` después de guardarla como `health.py`. Usa una comprobación de actividad independiente y ligera, limita la frecuencia,/almacena en caché los resultados de disponibilidad y no expongas esta ruta públicamente sin controles de acceso.

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

Resultado esperado: `GET /health/ai-models` devuelve `200 {"status":"healthy"}` cuando la implementación de chat configurada esté disponible, o `503` sin revelar detalles del servicio ascendente. Enumerar implementaciones es una operación del plano de administración y no es una comprobación de estado válida del plano de datos.

## Pasos siguientes

1. **Consulta la [guía de integración de Microsoft Foundry](microsoft-foundry-integration.md)** para conocer los patrones de integración de servicios
2. **Completa el [laboratorio práctico de IA](ai-workshop-lab.md)** para adquirir experiencia práctica
3. **Implementa [prácticas de IA para producción](../chapter-08-production/production-ai-practices.md)** para implementaciones empresariales
4. **Consulta la [guía de solución de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)** para ver problemas comunes

## Recursos

- [Disponibilidad de modelos de Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Documentación de Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Escalado de Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimización de costos de modelos de IA](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navegación por capítulos:**
- **📚 Página principal del curso**: [AZD para principiantes](../../README.md)
- **📖 Capítulo actual**: Capítulo 2: Desarrollo centrado en la IA
- **⬅️ Anterior**: [Agentes de IA](agents.md)
- **➡️ Siguiente**: [Laboratorio práctico de IA](ai-workshop-lab.md)
- **🚀 Capítulo siguiente**: [Capítulo 3: Configuración](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->