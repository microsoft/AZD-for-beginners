# Implantação de modelos de IA com o Azure Developer CLI

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para iniciantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 2 - Desenvolvimento com foco em IA
- **⬅️ Anterior**: [Agentes de IA](agents.md)
- **➡️ Próximo**: [Laboratório prático de IA](ai-workshop-lab.md)
- **🚀 Próximo capítulo**: [Capítulo 3: Configuração](../chapter-03-configuration/configuration.md)

Este guia fornece instruções abrangentes para implantar modelos de IA usando modelos do AZD, cobrindo desde a seleção do modelo até padrões de implantação em produção.

> **Revisão da versão (2026-11-04):** As alterações relacionadas à CLI foram revisadas em relação às `azd` `1.37.2`; a disponibilidade de modelos, as versões e a cota continuam dependendo da região e da assinatura. `azd deploy --timeout <seconds>` controla a janela de implantação do serviço, não garante a ativação do agente. Consulte as [notas da versão atual e as orientações para migração de IA](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Atualização de modelos (2026-12-10):** Os exemplos abaixo usam modelos GA verificados no catálogo,
> não versões do GPT-4.1 atualmente rotuladas como `Legacy`. Verifique o ciclo de vida **e a cota de** SKU/antes de
> cada implantação; exclua versões legadas, obsoletas e desativadas. Para um projeto sem senha completo e um cliente v1 atual, use o
> exemplo de chat local
> [.](../../examples/azure-openai-chat/README.md).

## Sumário

- [Estratégia de seleção de modelos](#model-selection-strategy)
- [Configuração do AZD para modelos de IA](#azd-configuration-for-ai-models)
- [Padrões de implantação](#deployment-patterns)
- [Gerenciamento de modelos](#model-management)
- [Considerações para produção](#production-considerations)
- [Monitoramento e observabilidade](#monitoring-and-observability)

## Estratégia de seleção de modelos

### Modelos do Azure OpenAI no Microsoft Foundry

Escolha o modelo certo para seu caso de uso:

Declare implantações de modelos no Bicep (abaixo), não em `services.*.config.AZURE_OPENAI_MODELS` configurações arbitrárias. O AZD não interpreta essa configuração como uma lista de recursos de modelo. O `project` de um serviço aponta para o código-fonte do aplicativo, não para o diretório de `infra/` .

Os exemplos usam `gpt-5.4-mini` a versão **`2026-03-17`**, `gpt-6.1-sol` a versão
**`2026-09-29`**, e a versão do modelo de embeddings **`1`**. Eles foram listados como
`GenerallyAvailable` na região East US 2 no momento da revisão. Confirme a versão exata de cada modelo
e o SKU de implantação na sua região/e conta antes do provisionamento.

### Planejamento da capacidade dos modelos

| Tipo de modelo | Caso de uso | Demanda ilustrativa de tokens | Considerações de custo |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, perguntas e respostas | 10.000 a 50.000 TPM | Avalie o custo e a qualidade para sua carga de trabalho |
| gpt-6.1-sol | Tarefas complexas | 20.000 a 100.000 TPM | Avalie os ganhos de qualidade em relação ao custo dos tokens |
| text-embedding-3-large | Pesquisa, RAG | 30.000 a 120.000 TPM | Considere tanto o tráfego de ingestão quanto o de consultas |
| Whisper | Conversão de fala em texto | Planeje com base na duração do áudio e nos limites de solicitação | Não aplique uma fórmula de capacidade TPM de modelo de texto |

TPM significa tokens por minuto. O ARM `sku.capacity` usa **unidades específicas do modelo/do SKU**,
e não TPM bruto. Não presuma que uma unidade sempre equivale a 1.000 TPM para um modelo moderno de raciocínio. Verifique o TPM por unidade e o RPM por unidade na
documentação de cotas
[.](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Esses intervalos ilustram a demanda, não são recomendações de dimensionamento.

## Configuração do AZD para modelos de IA

### Configuração do modelo Bicep

Crie implantações de modelos usando modelos Bicep:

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

Este é um exemplo de infraestrutura **de desenvolvimento no escopo do grupo de recursos**, , não um modelo completo de aplicativo AZD. A conta permite acesso à rede pública e exige autenticação RBAC do Microsoft Entra ID/para autenticação RBAC (`Cognitive Services OpenAI User` dos chamadores). Em produção, são necessários o ponto de extremidade privado, o DNS e a conectividade do aplicativo descritos no Capítulo 8. O AZD também precisa de um mapeamento de parâmetros para o modelo principal/e de recursos para o host do aplicativo; use um exemplo funcional para uma implantação completa.

### Variáveis de ambiente

Configure o ambiente do aplicativo:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Estes são nomes definidos pelo aplicativo; conecte-os à configuração do host. O ponto de extremidade v1 do Azure OpenAI usado na verificação de integridade abaixo não exige o `api-version` parâmetro de consulta; clientes mais antigos `AzureOpenAI` exigem, então siga a geração da API usada pelo seu aplicativo.

## Padrões de implantação

### Padrão 1: implantação em uma única região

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
- Desenvolvimento e teste
- Aplicativos para um único mercado
- Otimização de custos

### Padrão 2: implantação em várias regiões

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

As propriedades da conta omitidas/SKU precisam ser fornecidas; este fragmento não pode ser implantado como está. Implante modelos em cada conta e implemente o roteamento/o failover e os controles de residência de dados separadamente.

Ideal para:
- Aplicativos globais
- Requisitos de alta disponibilidade
- Distribuição de carga

### Padrão 3: implantação híbrida

Combine modelos do Microsoft Foundry com outros serviços de IA:

Os fragmentos a seguir pressupõem que os nomes e `location` sejam fornecidos pelo modelo que os contém.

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

## Gerenciamento de modelos

### Controle de versões

Acompanhe as versões dos modelos na configuração do aplicativo ou na IaC. Este JSON é um **exemplo definido pelo aplicativo**, , não um esquema de modelos integrado ao AZD; um fallback precisa ser implementado e implantado explicitamente:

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

Use um hook do AZD para uma verificação de disponibilidade somente leitura e, em seguida, atualize a IaC e faça o provisionamento:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Execute `azd up` **fora** do hook para aplicar as alterações à infraestrutura de modelos e implantar o código. Nunca chame `azd deploy` a partir de um `predeploy` hook: isso aciona recursivamente o mesmo hook. `azd deploy --timeout 1800` estende o tempo limite de uma implantação do aplicativo; não atualiza os recursos Bicep.

### Teste/A/B

O recurso ilustrativo abaixo seleciona um nome de implantação e uma capacidade; ele cria **uma** implantação, não um teste A/B. Para um experimento real, provisione dois recursos de implantação distintos, direcione uma fração controlada das solicitações para cada um e compare qualidade, latência e custo. Ele pressupõe/do exemplo de conta: `openAi` da conta:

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

## Considerações para produção

### Planejamento da capacidade

Calcule a capacidade necessária com base nos padrões de uso:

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

Saída esperada: `Required capacity: 9100 TPM`. Divida pelo TPM por unidade documentado do/SKU do modelo selecionado
, arredonde para cima e verifique o RPM e a estimativa de limitação de taxa do serviço,
incluindo o orçamento de saída solicitado. Essa estimativa não garante que não haverá limitação de taxa.

### Configuração do dimensionamento automático

Configure o dimensionamento automático para o Container Apps:

**Recurso parcial:** mescle as `template.scale` configurações em um Container App completo, com local, ambiente gerenciado, imagem de contêiner, recursos e entrada. O dimensionamento de réplicas não aumenta a cota do modelo.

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

Implemente controles de custo:

**Recurso de orçamento ilustrativo:** defina `budgetStartDate` como o primeiro dia do mês atual em UTC (por exemplo `2026-11-01T00:00:00Z` para esta revisão), e substitua o endereço de contato. A data de início deve atender às restrições de data atuais do serviço. Os orçamentos geram alertas com base em dados de cobrança atrasados; eles não interrompem os gastos.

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

## Monitoramento e observabilidade

### Integração com o Application Insights

Configure o monitoramento para cargas de trabalho de IA:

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

O fragmento do recurso pressupõe `applicationInsightsName`, `location`e um `logAnalyticsWorkspace`existente. Ele provisiona o monitoramento, mas não instrumenta o aplicativo nem cria métricas personalizadas.

### Métricas personalizadas

Acompanhe métricas específicas de IA:

Use a distribuição compatível do [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), não o SDK legado do `applicationinsights` Python. Instale `azure-monitor-opentelemetry`, configure `APPLICATIONINSIGHTS_CONNECTION_STRING`e inicialize uma vez na inicialização:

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

Isso ilustra a emissão de atributos, não a instrumentação real de chamadas de modelo. Envolva a solicitação real em um span para medir sua duração; examine `dependencies`/`traces` no Application Insights. Não envie prompts, respostas, chaves ou mensagens brutas de exceção que contenham dados confidenciais.

### Verificações de integridade

Implemente o monitoramento da integridade do serviço de IA:

Instale `fastapi`, `uvicorn`, `httpx`e `azure-identity`. Defina o ponto de extremidade/as variáveis de implantação acima e conceda ao chamador `Cognitive Services OpenAI User`. Esta **sonda de prontidão** usa o plano de dados v1 do Azure OpenAI com o Microsoft Entra ID; ela faz uma chamada faturável ao modelo. Execute com `uvicorn health:app` depois de salvar como `health.py`. Use uma verificação de atividade separada e leve, limite a taxa,/armazene em cache os resultados de prontidão e não exponha essa rota publicamente sem controles de acesso.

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

Esperado: `GET /health/ai-models` retorna `200 {"status":"healthy"}` quando a implantação de chat configurada estiver utilizável, ou `503` sem divulgar detalhes do serviço upstream. Listar implantações é uma operação do plano de gerenciamento e não é uma sonda válida de integridade do plano de dados.

## Próximas etapas

1. **Consulte o [Guia de integração do Microsoft Foundry](microsoft-foundry-integration.md)** para ver padrões de integração de serviços
2. **Conclua o [Laboratório prático de IA](ai-workshop-lab.md)** para adquirir experiência prática
3. **Implemente [Práticas de IA para produção](../chapter-08-production/production-ai-practices.md)** para implantações corporativas
4. **Explore o [Guia de solução de problemas de IA](../chapter-07-troubleshooting/ai-troubleshooting.md)** para conhecer problemas comuns

## Recursos

- [Disponibilidade de modelos do Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Documentação do Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Dimensionamento do Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Otimização de custos de modelos de IA](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navegação do capítulo:**
- **📚 Página inicial do curso**: [AZD para iniciantes](../../README.md)
- **📖 Capítulo atual**: Capítulo 2 - Desenvolvimento com foco em IA
- **⬅️ Anterior**: [Agentes de IA](agents.md)
- **➡️ Próximo**: [Laboratório prático de IA](ai-workshop-lab.md)
- **🚀 Próximo capítulo**: [Capítulo 3: Configuração](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->