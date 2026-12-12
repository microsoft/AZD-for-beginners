# Déploiement de modèles d’IA avec Azure Developer CLI

**Navigation dans le cours:**
- **📚 Accueil du cours**: [AZD pour les débutants](../../README.md)
- **📖 Chapitre actuel**: Chapitre 2 - Développement axé sur l’IA
- **⬅️ Précédent**: [Agents d’IA](agents.md)
- **➡️ Suivant**: [Atelier pratique sur l’IA](ai-workshop-lab.md)
- **🚀 Chapitre suivant**: [Chapitre 3 : Configuration](../chapter-03-configuration/configuration.md)

Ce guide fournit des instructions détaillées pour déployer des modèles d’IA à l’aide de modèles AZD, du choix du modèle aux modèles de déploiement en production.

> **Révision de la version (2026-11-04):** Les modifications associées de la CLI ont été vérifiées par rapport aux `azd` `1.37.2`; la disponibilité des modèles, les versions et les quotas dépendent toujours de la région et de l’abonnement. `azd deploy --timeout <seconds>` contrôle la fenêtre de déploiement du service, et ne garantit pas l’activation de l’agent. Consultez les [notes de version actuelles et les conseils de migration de l’IA](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Actualisation des modèles (2026-12-10):** Les exemples ci-dessous utilisent des modèles GA vérifiés dans le catalogue,
> et non des versions GPT-4.1 désormais étiquetées `Legacy`. Vérifiez le cycle de vie **et le** SKU/quota avant
> chaque déploiement ; excluez les versions héritées, obsolètes et retirées. Pour un projet sans mot de passe et un client v1 actuel, utilisez l’
> exemple de conversation locale
> [Exemple de conversation locale](../../examples/azure-openai-chat/README.md).

## Table des matières

- [Stratégie de sélection des modèles](#model-selection-strategy)
- [Configuration AZD pour les modèles d’IA](#azd-configuration-for-ai-models)
- [Modèles de déploiement](#deployment-patterns)
- [Gestion des modèles](#model-management)
- [Considérations relatives à la production](#production-considerations)
- [Surveillance et observabilité](#monitoring-and-observability)

## Stratégie de sélection des modèles

### Modèles Azure OpenAI dans Microsoft Foundry

Choisissez le modèle adapté à votre cas d’utilisation :

Déclarez les déploiements de modèles dans Bicep (ci-dessous), et non dans des `services.*.config.AZURE_OPENAI_MODELS` paramètres arbitraires. AZD n’interprète pas un tel paramètre comme une liste de ressources de modèle. Le `project` pointe vers le code source de l’application, et non vers son `infra/` répertoire.

Les exemples utilisent la `gpt-5.4-mini` version **`2026-03-17`**, `gpt-6.1-sol` version
**`2026-09-29`**, et la version d’incorporation **`1`**. Ils étaient répertoriés comme
`GenerallyAvailable` dans East US 2 au moment de la révision. Vérifiez chaque version exacte du modèle
et le SKU de déploiement dans votre région/et votre compte avant le provisionnement.

### Planification de la capacité des modèles

| Type de modèle | Cas d’utilisation | Demande indicative de jetons | Considérations relatives aux coûts |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Conversation, questions-réponses | 10 000-50 000 TPM | Évaluez le coût et la qualité en fonction de votre charge de travail |
| gpt-6.1-sol | Tâches complexes | 20 000-100 000 TPM | Évaluez les gains de qualité par rapport au coût des jetons |
| text-embedding-3-large | Recherche, RAG | 30 000-120 000 TPM | Tenez compte du trafic d’ingestion ainsi que des requêtes |
| Whisper | Reconnaissance vocale | Planifiez en fonction de la durée audio et des limites de requêtes | N’appliquez pas de formule de capacité TPM pour les modèles de texte |

TPM signifie jetons par minute. ARM `sku.capacity` utilise **des unités propres au/modèle/SKU**,
et non des TPM bruts. Ne supposez pas qu’une unité équivaut toujours à 1 000 TPM pour un modèle de raisonnement
moderne. Vérifiez les TPM par unité et les RPM par unité dans la
[documentation des quotas](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Ces plages illustrent la demande ; elles ne constituent pas des recommandations de dimensionnement.

## Configuration AZD pour les modèles d’IA

### Configuration du modèle Bicep

Créez des déploiements de modèles à l’aide de modèles Bicep :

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

Il s’agit d’un exemple d’infrastructure limité au groupe de ressources, pour **l’environnement de développement**, et non d’un modèle d’application AZD complet. Le compte autorise l’accès au réseau public et nécessite l’authentification RBAC/avec Microsoft Entra ID (`Cognitive Services OpenAI User` pour les appelants). La production nécessite le point de terminaison privé, le DNS et la connectivité de l’application décrits au chapitre 8. AZD nécessite également un modèle principal/avec le mappage de paramètres et les ressources de l’hôte de l’application ; utilisez un exemple fonctionnel pour un déploiement complet.

### Variables d’environnement

Configurez l’environnement de votre application :

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Il s’agit de noms définis par l’application ; reliez-les à la configuration de votre hôte. Le point de terminaison Azure OpenAI v1 utilisé par la vérification d’intégrité ci-dessous ne nécessite pas le paramètre de requête daté `api-version` ; les anciens `AzureOpenAI` clients en ont besoin : suivez donc la génération d’API utilisée par votre application.

## Modèles de déploiement

### Modèle 1 : déploiement dans une seule région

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

Idéal pour :
- Le développement et les tests
- Les applications destinées à un seul marché
- L’optimisation des coûts

### Modèle 2 : déploiement multirégional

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

Les propriétés du compte omises/Le SKU doit être fourni ; tel quel, ce fragment n’est pas déployable. Déployez les modèles dans chaque compte et implémentez séparément le routage/le basculement et les contrôles de résidence des données.

Idéal pour :
- Les applications mondiales
- Les exigences de haute disponibilité
- La répartition de la charge

### Modèle 3 : déploiement hybride

Combinez les modèles Microsoft Foundry avec d’autres services d’IA :

Les fragments suivants supposent que les noms et les `location` sont fournis par le modèle qui les contient.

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

## Gestion des modèles

### Contrôle de version

Suivez les versions des modèles dans la configuration ou l’IaC de votre application. Ce JSON est un exemple **défini par l’application**, et non un schéma de modèle AZD intégré ; une solution de repli doit être implémentée et déployée explicitement :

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

### Mises à jour des modèles

Utilisez un hook AZD pour vérifier la disponibilité en lecture seule, puis mettez à jour l’IaC et procédez au provisionnement :

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Exécutez `azd up` **en dehors** du hook pour appliquer les modifications à l’infrastructure du modèle et déployer le code. N’appelez jamais `azd deploy` depuis un `predeploy` hook : cela déclenche récursivement le même hook. `azd deploy --timeout 1800` prolonge le délai d’expiration du déploiement de l’application ; cela ne met pas à jour les ressources Bicep.

### Test/A/B

La ressource illustrative ci-dessous sélectionne un nom de déploiement et une capacité ; elle crée **un seul** déploiement, et non un test A/B. Pour une véritable expérimentation, provisionnez deux ressources de déploiement distinctes, acheminez une fraction contrôlée des requêtes vers chacune d’elles, puis comparez la qualité, la latence et le coût. Cette configuration suppose/l’exemple de compte : `openAi` l’exemple de compte :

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

## Considérations relatives à la production

### Planification de la capacité

Calculez la capacité requise en fonction des modèles d’utilisation :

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

Résultat attendu : `Required capacity: 9100 TPM`. Divisez par la valeur documentée du modèle sélectionné/en TPM par unité pour le SKU
, arrondissez au supérieur, puis vérifiez les RPM et l’estimation du débit limité par le service,
en tenant compte du budget de sortie demandé. Cette estimation ne garantit pas l’absence de limitation de débit.

### Configuration de la mise à l’échelle automatique

Configurez la mise à l’échelle automatique pour Container Apps :

**Ressource partielle:** fusionnez les `template.scale` paramètres dans une application Container App complète avec un emplacement, un environnement managé, une image de conteneur, des ressources et une entrée. La mise à l’échelle des réplicas n’augmente pas le quota du modèle.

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

### Optimisation des coûts

Mettez en œuvre des contrôles des coûts :

**Ressource de budget illustrative:** définissez `budgetStartDate` comme le premier jour du mois en cours, en UTC (par exemple `2026-11-01T00:00:00Z` pour cette révision), et remplacez l’adresse de contact. La date de début doit respecter les contraintes de date actuelles du service. Les budgets déclenchent des alertes en fonction de données de facturation différées ; ils n’interrompent pas les dépenses.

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

## Surveillance et observabilité

### Intégration d’Application Insights

Configurez la surveillance des charges de travail d’IA :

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

Le fragment de ressource suppose `applicationInsightsName`, `location`et un `logAnalyticsWorkspace`existant. Il configure la surveillance, mais n’instrumente pas l’application et ne crée pas de métriques personnalisées.

### Métriques personnalisées

Suivez les métriques propres à l’IA :

Utilisez la distribution prise en charge de [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), et non le SDK `applicationinsights` Python hérité. Installez `azure-monitor-opentelemetry`, configurez `APPLICATIONINSIGHTS_CONNECTION_STRING`et initialisez une seule fois au démarrage :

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

Ceci illustre l’émission d’attributs, et non l’instrumentation réelle des appels de modèle. Enveloppez la requête réelle dans une étendue pour mesurer sa durée ; examinez `dependencies`/`traces` dans Application Insights. N’envoyez pas d’invites, de réponses, de clés ni de messages d’exception bruts contenant des données sensibles.

### Vérifications d’intégrité

Mettez en œuvre la surveillance de l’intégrité des services d’IA :

Installez `fastapi`, `uvicorn`, `httpx`et `azure-identity`. Définissez le point de terminaison/et les variables de déploiement ci-dessus, puis accordez à l’appelant `Cognitive Services OpenAI User`. Cette **sonde de disponibilité** utilise le plan de données Azure OpenAI v1 avec Microsoft Entra ID ; elle effectue un appel de modèle facturable. Exécutez avec `uvicorn health:app` après avoir enregistré sous `health.py`. Utilisez une vérification de disponibilité distincte et légère, limitez le débit,/mettez en cache les résultats de disponibilité et n’exposez pas cette route publiquement sans contrôle d’accès.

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

Résultat attendu : `GET /health/ai-models` renvoie `200 {"status":"healthy"}` lorsque le déploiement de conversation configuré est utilisable, ou `503` sans divulguer les détails en amont. La liste des déploiements est une opération du plan de gestion et ne constitue pas une sonde d’intégrité valide du plan de données.

## Étapes suivantes

1. **Consultez le [Guide d’intégration de Microsoft Foundry](microsoft-foundry-integration.md)** pour découvrir les modèles d’intégration des services
2. **Terminez l’ [Atelier pratique sur l’IA](ai-workshop-lab.md)** pour acquérir une expérience pratique
3. **Mettez en œuvre les [bonnes pratiques de l’IA en production](../chapter-08-production/production-ai-practices.md)** pour les déploiements d’entreprise
4. **Consultez le [Guide de dépannage de l’IA](../chapter-07-troubleshooting/ai-troubleshooting.md)** pour connaître les problèmes courants

## Ressources

- [Disponibilité des modèles Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Documentation d’Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Mise à l’échelle de Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimisation des coûts des modèles d’IA](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigation dans le cours:**
- **📚 Accueil du cours**: [AZD pour les débutants](../../README.md)
- **📖 Chapitre actuel**: Chapitre 2 - Développement axé sur l’IA
- **⬅️ Précédent**: [Agents d’IA](agents.md)
- **➡️ Suivant**: [Atelier pratique sur l’IA](ai-workshop-lab.md)
- **🚀 Chapitre suivant**: [Chapitre 3 : Configuration](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->