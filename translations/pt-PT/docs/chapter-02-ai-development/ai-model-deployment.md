# Implementação de modelos de IA com Azure Developer CLI

**Navegação dos capítulos:**
- **📚 Página inicial do curso**: [AZD For Beginners](../../README.md)
- **📖 Capítulo atual**: Capítulo 2 - Desenvolvimento centrado na IA
- **⬅️ Anterior**: [Agentes de IA](agents.md)
- **➡️ Seguinte**: [Laboratório prático de IA](ai-workshop-lab.md)
- **🚀 Capítulo seguinte**: [Capítulo 3: Configuração](../chapter-03-configuration/configuration.md)

Este guia fornece instruções abrangentes para implementar modelos de IA através de modelos AZD, abrangendo tudo, desde a seleção de modelos aos padrões de implementação em produção.

> **Revisão da versão (2026-11-04):** As alterações relacionadas com a CLI foram revistas com base nas `azd` `1.37.2`; a disponibilidade de modelos, as versões e as quotas continuam a depender da região e da subscrição. `azd deploy --timeout <seconds>` controla a janela de implementação do serviço, não garante a ativação do agente. Consulte as [notas da versão atual e as orientações de migração de IA](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Atualização dos modelos (2026-12-10):** Os exemplos abaixo utilizam modelos GA verificados no catálogo,
> e não versões do GPT-4.1 agora identificadas como `Legacy`. Verifique o ciclo de vida **e a** SKU/quota antes de
> cada implementação; exclua versões antigas, preteridas e retiradas. Para um projeto sem palavra-passe e um cliente v1 atual, utilize o
> exemplo de chat local
> [Exemplo de chat local](../../examples/azure-openai-chat/README.md).

## Índice

- [Estratégia de seleção de modelos](#model-selection-strategy)
- [Configuração AZD para modelos de IA](#azd-configuration-for-ai-models)
- [Padrões de implementação](#deployment-patterns)
- [Gestão de modelos](#model-management)
- [Considerações de produção](#production-considerations)
- [Monitorização e observabilidade](#monitoring-and-observability)

## Estratégia de seleção de modelos

### Modelos Azure OpenAI no Microsoft Foundry

Escolha o modelo certo para o seu caso de utilização:

Declare as implementações de modelos em Bicep (abaixo), e não em `services.*.config.AZURE_OPENAI_MODELS` definições arbitrárias. O AZD não interpreta uma definição deste tipo como uma lista de recursos de modelos. O `project` de um serviço aponta para o código-fonte da aplicação, não para o respetivo `infra/` diretório.

Os exemplos utilizam `gpt-5.4-mini` versão **`2026-03-17`**, `gpt-6.1-sol` versão
**`2026-09-29`**, e versão de incorporação **`1`**. Estavam listados como
`GenerallyAvailable` na região East US 2 no momento da revisão. Confirme cada versão exata do modelo
e a SKU de implementação na sua região/e conta antes do aprovisionamento.

### Planeamento da capacidade dos modelos

| Tipo de modelo | Caso de utilização | Procura ilustrativa de tokens | Considerações de custo |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, perguntas e respostas | 10 000-50 000 TPM | Avalie o custo e a qualidade para a sua carga de trabalho |
| gpt-6.1-sol | Tarefas complexas | 20 000-100 000 TPM | Avalie os ganhos de qualidade face ao custo dos tokens |
| text-embedding-3-large | Pesquisa, RAG | 30 000-120 000 TPM | Tenha em conta tanto o tráfego de ingestão como o de consultas |
| Whisper | Conversão de voz em texto | Planeie com base na duração do áudio e nos limites de pedidos | Não aplique uma fórmula de capacidade TPM de modelos de texto |

TPM significa tokens por minuto. O ARM `sku.capacity` utiliza **unidades específicas da SKU do modelo/unidades específicas da SKU do modelo**,
e não TPM brutos. Não parta do princípio de que uma unidade equivale sempre a 1000 TPM num modelo moderno de raciocínio.
Verifique o TPM por unidade e o RPM por unidade na
[documentação das quotas](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Estes intervalos ilustram a procura, não são recomendações de dimensionamento.

## Configuração AZD para modelos de IA

### Configuração do modelo Bicep

Crie implementações de modelos através de modelos Bicep:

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

Este é um exemplo de infraestrutura **de desenvolvimento com âmbito de grupo de recursos**, e não um modelo de aplicação AZD completo. A conta permite o acesso à rede pública e requer autenticação RBAC do Microsoft Entra ID/para autenticação RBAC (`Cognitive Services OpenAI User` para os chamadores). Em produção, são necessários o ponto final privado, o DNS e a conectividade da aplicação descritos no Capítulo 8. O AZD também precisa de um mapeamento de parâmetros do modelo principal/e de recursos de alojamento da aplicação; utilize um exemplo funcional para uma implementação completa.

### Variáveis de ambiente

Configure o ambiente da aplicação:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Estes são nomes definidos pela aplicação; associe-os à configuração do anfitrião. O ponto final v1 do Azure OpenAI utilizado abaixo pela verificação de estado não requer o parâmetro de consulta `api-version` ; os clientes mais antigos `AzureOpenAI` requerem-no, por isso siga a geração da API utilizada pela sua aplicação.

## Padrões de implementação

### Padrão 1: Implementação numa única região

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
- Desenvolvimento e testes
- Aplicações destinadas a um único mercado
- Otimização de custos

### Padrão 2: Implementação em várias regiões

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

As propriedades da conta omitidas/A SKU tem de ser fornecida; este fragmento não pode ser implementado tal como está escrito. Implemente modelos em cada conta e implemente separadamente o encaminhamento,/a comutação por falha e os controlos de residência dos dados.

Ideal para:
- Aplicações globais
- Requisitos de elevada disponibilidade
- Distribuição da carga

### Padrão 3: Implementação híbrida

Combine modelos do Microsoft Foundry com outros serviços de IA:

Os fragmentos seguintes pressupõem que os nomes e `location` são fornecidos pelo modelo que os contém.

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

## Gestão de modelos

### Controlo de versões

Registe as versões dos modelos na configuração da aplicação ou na IaC. Este JSON é um exemplo **definido pela aplicação**, e não um esquema de modelos AZD incorporado; uma alternativa tem de ser implementada explicitamente:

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

### Atualizações de modelos

Utilize um hook AZD para verificar a disponibilidade em modo só de leitura e, em seguida, atualize a IaC e aprovisione-a:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Execute `azd up` **fora** do hook para aplicar alterações à infraestrutura dos modelos e implementar o código. Nunca chame `azd deploy` a partir de um `predeploy` hook: isso aciona recursivamente o mesmo hook. `azd deploy --timeout 1800` prolonga o tempo limite de uma implementação da aplicação; não atualiza os recursos Bicep.

### Um/teste A/B

O recurso ilustrativo abaixo seleciona um nome de implementação e uma capacidade; cria **uma** implementação, não um teste A/B. Para uma experiência real, aprovisione dois recursos de implementação distintos, encaminhe uma fração controlada dos pedidos para cada um e compare a qualidade, a latência e o custo. Pressupõe/que provém do exemplo de conta: `openAi` que provém do exemplo de conta:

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

## Considerações de produção

### Planeamento da capacidade

Calcule a capacidade necessária com base nos padrões de utilização:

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

Resultado esperado: `Required capacity: 9100 TPM`. Divida pela capacidade TPM por unidade documentada da/SKU
do modelo selecionado, arredonde para cima e verifique o RPM e a estimativa do limite de taxa do serviço,
incluindo o orçamento de saída pedido. Esta estimativa não garante a ausência de limitação de taxa.

### Configuração de dimensionamento automático

Configure o dimensionamento automático para o Container Apps:

**Recurso parcial:** combine as `template.scale` definições com uma aplicação Container App completa, incluindo localização, ambiente gerido, imagem do contentor, recursos e entrada. O dimensionamento das réplicas não aumenta a quota do modelo.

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

### Otimização de custos

Implemente controlos de custos:

**Recurso de orçamento ilustrativo:** defina `budgetStartDate` como o primeiro dia do mês atual em UTC (por exemplo `2026-11-01T00:00:00Z` para esta revisão), e substitua o endereço de contacto. A data de início tem de cumprir as restrições de data atuais do serviço. Os orçamentos geram alertas com base em dados de faturação atrasados; não interrompem as despesas.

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

## Monitorização e observabilidade

### Integração com o Application Insights

Configure a monitorização das cargas de trabalho de IA:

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

O fragmento do recurso pressupõe `applicationInsightsName`, `location`e um `logAnalyticsWorkspace`existente. Aprovisiona a monitorização, mas não instrumenta a aplicação nem cria métricas personalizadas.

### Métricas personalizadas

Acompanhe métricas específicas de IA:

Utilize a distribuição [Azure Monitor OpenTelemetry suportada](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), e não o `applicationinsights` SDK Python legado. Instale `azure-monitor-opentelemetry`, configure `APPLICATIONINSIGHTS_CONNECTION_STRING`e inicialize uma vez no arranque:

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

Isto ilustra a emissão de atributos, não a instrumentação efetiva de chamadas ao modelo. Envolva o pedido real num span para medir a respetiva duração; examine `dependencies`/`traces` no Application Insights. Não envie prompts, respostas, chaves nem mensagens de exceção não tratadas que contenham dados confidenciais.

### Verificações de estado

Implemente a monitorização do estado dos serviços de IA:

Instale `fastapi`, `uvicorn`, `httpx`e `azure-identity`. Defina o ponto final/com as variáveis de implementação acima e conceda ao chamador `Cognitive Services OpenAI User`. Esta **sonda de prontidão** utiliza o plano de dados v1 do Azure OpenAI com o Microsoft Entra ID; efetua uma chamada ao modelo sujeita a custos. Execute com `uvicorn health:app` depois de guardar como `health.py`. Utilize uma verificação de vivacidade leve separada, limite a taxa,/armazene em cache os resultados de prontidão e não exponha esta rota publicamente sem controlos de acesso.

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

Esperado: `GET /health/ai-models` devolve `200 {"status":"healthy"}` quando a implementação de chat configurada está utilizável, ou `503` sem divulgar detalhes do serviço a montante. A listagem de implementações é uma operação do plano de gestão e não é uma sonda de estado válida para o plano de dados.

## Passos seguintes

1. **Consulte o [Guia de integração do Microsoft Foundry](microsoft-foundry-integration.md)** para conhecer padrões de integração de serviços
2. **Conclua o [Laboratório prático de IA](ai-workshop-lab.md)** para ganhar experiência prática
3. **Implemente as [Práticas de IA em produção](../chapter-08-production/production-ai-practices.md)** para implementações empresariais
4. **Explore o [Guia de resolução de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)** para problemas comuns

## Recursos

- [Disponibilidade dos modelos do Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Dimensionamento do Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Otimização dos custos dos modelos de IA](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navegação dos capítulos:**
- **📚 Página inicial do curso**: [AZD For Beginners](../../README.md)
- **📖 Capítulo atual**: Capítulo 2 - Desenvolvimento centrado na IA
- **⬅️ Anterior**: [Agentes de IA](agents.md)
- **➡️ Seguinte**: [Laboratório prático de IA](ai-workshop-lab.md)
- **🚀 Capítulo seguinte**: [Capítulo 3: Configuração](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->