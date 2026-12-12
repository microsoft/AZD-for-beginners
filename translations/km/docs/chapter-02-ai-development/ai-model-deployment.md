# ការដាក់ពង្រាយម៉ូដែល AI ដោយប្រើ Azure Developer CLI

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 2 - ការអភិវឌ្ឍន៍ផ្តោតលើ AI
- **⬅មុន**: [AI Agents](agents.md)
- **➡បន្ទាប់**: [មន្ទីរពិសោធន៍សិក្ខាសាលា AI](ai-workshop-lab.md)
- **🚀 ជំពូកបន្ទាប់**: [ជំពូកទី 3៖ ការកំណត់រចនាសម្ព័ន្ធ](../chapter-03-configuration/configuration.md)

មគ្គុទ្ទេសក៍នេះផ្តល់ការណែនាំយ៉ាងទូលំទូលាយសម្រាប់ការដាក់ពង្រាយម៉ូដែល AI ដោយប្រើគំរូ AZD ដោយគ្របដណ្តប់អ្វីៗទាំងអស់ចាប់ពីការជ្រើសរើសម៉ូដែល រហូតដល់លំនាំដាក់ពង្រាយក្នុងបរិស្ថានផលិតកម្ម។

> **ការពិនិត្យកំណែចេញផ្សាយ (2026-11-04):** ការផ្លាស់ប្តូរ CLI ពាក់ព័ន្ធត្រូវបានពិនិត្យផ្ទៀងផ្ទាត់ធៀបនឹង `azd` `1.37.2`; ភាពអាចរកបានរបស់ម៉ូដែល កំណែ និងកូតា អាស្រ័យលើតំបន់ និងការជាវ។ `azd deploy --timeout <seconds>` កំណត់រយៈពេលដាក់ពង្រាយសេវាកម្ម មិនមែនជាការធានាថា agent នឹងដំណើរការទេ។ សូមមើល [កំណត់ចំណាំកំណែចេញផ្សាយបច្ចុប្បន្ន និងការណែនាំអំពីការផ្លាស់ប្តូរ AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **ការធ្វើបច្ចុប្បន្នភាពម៉ូដែល (2026-12-10):** ឧទាហរណ៍ខាងក្រោមប្រើម៉ូដែល GA ដែលបានផ្ទៀងផ្ទាត់ក្នុងកាតាឡុក
> មិនមែនកំណែ GPT-4.1 ដែលឥឡូវនេះត្រូវបានដាក់ស្លាកថា `Legacy`ទេ។ ពិនិត្យវដ្តជីវិត **និង** SKU/កូតា មុនពេល
> ដាក់ពង្រាយនីមួយៗ; កុំប្រើកំណែចាស់ កំណែដែលត្រូវបានបញ្ឈប់ ឬកំណែដែលចូលនិវត្តន៍។ ដើម្បីទទួលបានគម្រោងដែលមិនត្រូវការពាក្យសម្ងាត់ និង client v1 បច្ចុប្បន្ន សូមប្រើ
> គំរូជជែកក្នុងមូលដ្ឋាន
> [គំរូជជែកក្នុងមូលដ្ឋាន](../../examples/azure-openai-chat/README.md).

## តារាងមាតិកា

- [យុទ្ធសាស្ត្រជ្រើសរើសម៉ូដែល](#model-selection-strategy)
- [ការកំណត់រចនាសម្ព័ន្ធ AZD សម្រាប់ម៉ូដែល AI](#azd-configuration-for-ai-models)
- [លំនាំដាក់ពង្រាយ](#deployment-patterns)
- [ការគ្រប់គ្រងម៉ូដែល](#model-management)
- [ការពិចារណាសម្រាប់បរិស្ថានផលិតកម្ម](#production-considerations)
- [ការត្រួតពិនិត្យ និងការសង្កេតមើល](#monitoring-and-observability)

## យុទ្ធសាស្ត្រជ្រើសរើសម៉ូដែល

### ម៉ូដែល Azure OpenAI ក្នុង Microsoft Foundry

ជ្រើសរើសម៉ូដែលដែលសមស្របនឹងករណីប្រើប្រាស់របស់អ្នក៖

ប្រកាសការដាក់ពង្រាយម៉ូដែលក្នុង Bicep (ខាងក្រោម)មិនមែនក្នុង `services.*.config.AZURE_OPENAI_MODELS` settings តាមអំពើចិត្តទេ។ AZD មិនបកស្រាយ setting បែបនេះថាជាបញ្ជីធនធានម៉ូដែលឡើយ។ `project` របស់សេវាកម្មមួយ សំដៅទៅកាន់កូដប្រភពកម្មវិធី មិនមែនទៅកាន់ថត `infra/` ទេ។

ឧទាហរណ៍ទាំងនេះប្រើ `gpt-5.4-mini` កំណែ **`2026-03-17`**, `gpt-6.1-sol` កំណែ
**`2026-09-29`**, និងកំណែ embedding **`1`**. វាត្រូវបានរាយបញ្ជីជា
`GenerallyAvailable` នៅ East US 2 នៅពេលពិនិត្យ។ សូមបញ្ជាក់កំណែម៉ូដែលជាក់លាក់នីមួយៗ
និង SKU ដាក់ពង្រាយក្នុងតំបន់របស់អ្នក/និងគណនីរបស់អ្នក មុនពេលផ្តល់ធនធាន។

### ការរៀបចំផែនការសមត្ថភាពម៉ូដែល

| ប្រភេទម៉ូដែល | ករណីប្រើប្រាស់ | តម្រូវការថូខិនជាឧទាហរណ៍ | ការពិចារណាអំពីថ្លៃដើម |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | ការជជែក សំណួរ-ចម្លើយ | 10,000-50,000 TPM | វាយតម្លៃថ្លៃដើម និងគុណភាពសម្រាប់បន្ទុកការងាររបស់អ្នក |
| gpt-6.1-sol | កិច្ចការស្មុគស្មាញ | 20,000-100,000 TPM | វាយតម្លៃការកើនឡើងគុណភាពធៀបនឹងថ្លៃដើមថូខិន |
| text-embedding-3-large | ការស្វែងរក, RAG | 30,000-120,000 TPM | គិតគូរទាំងចរាចរណ៍បញ្ចូលទិន្នន័យ និងចរាចរណ៍សំណួរ |
| Whisper | សំឡេងទៅជាអត្ថបទ | រៀបចំផែនការដោយផ្អែកលើរយៈពេលសំឡេង និងដែនកំណត់សំណើ | កុំប្រើរូបមន្តគណនាសមត្ថភាព TPM របស់ម៉ូដែលអត្ថបទ |

TPM មានន័យថាចំនួនថូខិនក្នុងមួយនាទី។ ARM `sku.capacity` ប្រើ **ម៉ូដែល/ឯកតាជាក់លាក់តាម SKU**,
មិនមែន TPM ឆៅទេ។ កុំសន្មតថាឯកតាមួយតែងតែមានន័យថា 1,000 TPM សម្រាប់ម៉ូដែល reasoning ទំនើប
។ ផ្ទៀងផ្ទាត់ទាំង TPM ក្នុងមួយឯកតា និង RPM ក្នុងមួយឯកតា ធៀបនឹងឯកសារ
[អំពីកូតា](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
ជួរទាំងនេះគ្រាន់តែបង្ហាញតម្រូវការជាឧទាហរណ៍ មិនមែនជាអនុសាសន៍កំណត់ទំហំទេ។

## ការកំណត់រចនាសម្ព័ន្ធ AZD សម្រាប់ម៉ូដែល AI

### ការកំណត់រចនាសម្ព័ន្ធគំរូ Bicep

បង្កើតការដាក់ពង្រាយម៉ូដែលតាមរយៈគំរូ Bicep៖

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

នេះជាឧទាហរណ៍ហេដ្ឋារចនាសម្ព័ន្ធដែលកំណត់វិសាលភាពត្រឹម resource group សម្រាប់ **ការអភិវឌ្ឍន៍**, មិនមែនជាគំរូកម្មវិធី AZD ពេញលេញទេ។ គណនីនេះអនុញ្ញាតឱ្យចូលប្រើបណ្តាញសាធារណៈ ហើយតម្រូវឱ្យប្រើ Entra ID/សម្រាប់ការផ្ទៀងផ្ទាត់ RBAC (`Cognitive Services OpenAI User` សម្រាប់អ្នកហៅ)។ បរិស្ថានផលិតកម្មត្រូវការឯកជន endpoint, DNS និងការតភ្ជាប់កម្មវិធីដែលបានពិពណ៌នាក្នុងជំពូកទី 8។ AZD ក៏ត្រូវការការផ្គូផ្គងប៉ារ៉ាម៉ែត្រគំរូមេ/និងធនធានម៉ាស៊ីនផ្ទុកកម្មវិធីផងដែរ; ប្រើគំរូដែលដំណើរការបានសម្រាប់ការដាក់ពង្រាយពេញលេញ។

### អថេរបរិស្ថាន

កំណត់រចនាសម្ព័ន្ធបរិស្ថានកម្មវិធីរបស់អ្នក៖

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ទាំងនេះជាឈ្មោះដែលកម្មវិធីកំណត់; ភ្ជាប់វាទៅក្នុងការកំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនផ្ទុករបស់អ្នក។ Azure OpenAI v1 endpoint ដែលប្រើដោយការត្រួតពិនិត្យសុខភាពខាងក្រោម មិនត្រូវការ `api-version` ប៉ារ៉ាម៉ែត្រសំណួរដែលមានកាលបរិច្ឆេទទេ; client ចាស់ៗ `AzureOpenAI` ត្រូវការ ដូច្នេះសូមអនុវត្តតាមជំនាន់ API ដែលកម្មវិធីរបស់អ្នកប្រើ។

## លំនាំដាក់ពង្រាយ

### លំនាំទី 1៖ ការដាក់ពង្រាយក្នុងតំបន់តែមួយ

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

សាកសមបំផុតសម្រាប់៖
- ការអភិវឌ្ឍន៍ និងការធ្វើតេស្ត
- កម្មវិធីសម្រាប់ទីផ្សារតែមួយ
- ការបង្កើនប្រសិទ្ធភាពថ្លៃដើម

### លំនាំទី 2៖ ការដាក់ពង្រាយច្រើនតំបន់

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

លក្ខណៈសម្បត្តិគណនីដែលបានលុបចេញ/តម្រូវឱ្យផ្គត់ផ្គង់ SKU; ឃ្លាបំណែកនេះមិនអាចដាក់ពង្រាយតាមទម្រង់ដែលបានសរសេរនេះបានទេ។ ដាក់ពង្រាយម៉ូដែលក្នុងគណនីនីមួយៗ ហើយអនុវត្តការបញ្ជូនសំណើ/ការបរាជ័យបម្រុង និងការគ្រប់គ្រងទីតាំងទិន្នន័យដោយឡែកពីគ្នា។

សាកសមបំផុតសម្រាប់៖
- កម្មវិធីសកល
- តម្រូវការភាពអាចប្រើបានខ្ពស់
- ការចែកចាយបន្ទុក

### លំនាំទី 3៖ ការដាក់ពង្រាយបែប Hybrid

ផ្សំម៉ូដែល Microsoft Foundry ជាមួយសេវាកម្ម AI ផ្សេងៗ៖

ឃ្លាបំណែកខាងក្រោមសន្មតថាឈ្មោះ និង `location` ត្រូវបានផ្គត់ផ្គង់ដោយគំរូដែលរួមបញ្ចូលវា។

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

## ការគ្រប់គ្រងម៉ូដែល

### ការគ្រប់គ្រងកំណែ

តាមដានកំណែម៉ូដែលក្នុងការកំណត់រចនាសម្ព័ន្ធកម្មវិធី ឬ IaC របស់អ្នក។ JSON នេះជាឧទាហរណ៍ដែលកំណត់ដោយ **កម្មវិធី**, មិនមែនជាគ្រោងការណ៍ម៉ូដែល AZD ដែលមានស្រាប់ទេ; ត្រូវអនុវត្ត និងដាក់ពង្រាយ fallback ដោយច្បាស់លាស់៖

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

### ការធ្វើបច្ចុប្បន្នភាពម៉ូដែល

ប្រើ AZD hook ដើម្បីពិនិត្យភាពអាចប្រើបានដោយមិនកែប្រែអ្វី បន្ទាប់មកធ្វើបច្ចុប្បន្នភាព IaC ហើយផ្តល់ធនធាន៖

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

ដំណើរការ `azd up` **នៅខាងក្រៅ** hook ដើម្បីអនុវត្តហេដ្ឋារចនាសម្ព័ន្ធម៉ូដែលដែលបានផ្លាស់ប្តូរ និងដាក់ពង្រាយកូដ។ កុំហៅ `azd deploy` ពី `predeploy` hook៖ វានឹងបង្កឱ្យ hook ដដែលដំណើរការឡើងវិញដោយវដ្ត។ `azd deploy --timeout 1800` ពង្រីករយៈពេលអស់ពេលនៃការដាក់ពង្រាយកម្មវិធី; វាមិនធ្វើបច្ចុប្បន្នភាពធនធាន Bicep ទេ។

### ការសាកល្បង/B

ធនធានជាឧទាហរណ៍ខាងក្រោមជ្រើសរើសឈ្មោះការដាក់ពង្រាយ និងសមត្ថភាព; វាបង្កើត **ការដាក់ពង្រាយមួយ** មិនមែនការសាកល្បង A/B ទេ។ សម្រាប់ការសាកល្បងពិត សូមផ្តល់ធនធានដាក់ពង្រាយពីរដាច់ដោយឡែក បញ្ជូនសំណើមួយចំណែកដែលបានគ្រប់គ្រងទៅកាន់ធនធាននីមួយៗ ហើយប្រៀបធៀបគុណភាព ភាពយឺតយ៉ាវ និងថ្លៃដើម។ វាសន្មតថាមាន `openAi` ពីឧទាហរណ៍គណនី៖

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

## ការពិចារណាសម្រាប់បរិស្ថានផលិតកម្ម

### ការរៀបចំផែនការសមត្ថភាព

គណនាសមត្ថភាពដែលត្រូវការដោយផ្អែកលើលំនាំប្រើប្រាស់៖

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

លទ្ធផលរំពឹងទុក៖ `Required capacity: 9100 TPM`. ចែកនឹង/SKU របស់ម៉ូដែលដែលបានជ្រើសរើស
TPM ក្នុងមួយឯកតាដែលបានចងក្រងជាឯកសារ បង្គត់ឡើង ហើយផ្ទៀងផ្ទាត់ RPM និងការប៉ាន់ប្រមាណអត្រាកំណត់របស់សេវាកម្ម
រួមទាំងថវិកាលទ្ធផលដែលបានស្នើសុំផងដែរ។ ការប៉ាន់ប្រមាណនេះមិនធានាថានឹងមិនមានការកាត់បន្ថយល្បឿនទេ។

### ការកំណត់រចនាសម្ព័ន្ធធ្វើមាត្រដ្ឋានស្វ័យប្រវត្តិ

កំណត់រចនាសម្ព័ន្ធការធ្វើមាត្រដ្ឋានស្វ័យប្រវត្តិសម្រាប់ Container Apps៖

**ធនធានមួយផ្នែក:** បញ្ចូល `template.scale` ការកំណត់ទាំងនេះទៅក្នុង Container App ពេញលេញដែលមានទីតាំង បរិស្ថានដែលគ្រប់គ្រង រូបភាព container ធនធាន និង ingress។ ការធ្វើមាត្រដ្ឋានចំនួន replica មិនបង្កើនកូតាម៉ូដែលទេ។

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

### ការបង្កើនប្រសិទ្ធភាពថ្លៃដើម

អនុវត្តការគ្រប់គ្រងថ្លៃដើម៖

**ធនធានថវិកាជាឧទាហរណ៍:** កំណត់ `budgetStartDate` ជាថ្ងៃដំបូងនៃខែបច្ចុប្បន្នតាម UTC (ឧទាហរណ៍ `2026-11-01T00:00:00Z` សម្រាប់ការពិនិត្យនេះ)ហើយជំនួសអាសយដ្ឋានទំនាក់ទំនង។ ថ្ងៃចាប់ផ្តើមត្រូវតែបំពេញតាមលក្ខខណ្ឌកាលបរិច្ឆេទបច្ចុប្បន្នរបស់សេវាកម្ម។ ថវិកាផ្ញើការជូនដំណឹងដោយផ្អែកលើទិន្នន័យវិក្កយបត្រដែលមកយឺត; វាមិនបញ្ឈប់ការចំណាយទេ។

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

## ការត្រួតពិនិត្យ និងការសង្កេតមើល

### ការរួមបញ្ចូល Application Insights

កំណត់ការត្រួតពិនិត្យសម្រាប់បន្ទុកការងារ AI៖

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

ឃ្លាបំណែកធនធាននេះសន្មតថាមាន `applicationInsightsName`, `location`និង `logAnalyticsWorkspace`ដែលមានស្រាប់។ វាផ្តល់ធនធានសម្រាប់ការត្រួតពិនិត្យ ប៉ុន្តែមិនដាក់ instrumentation ក្នុងកម្មវិធី ឬបង្កើត metric ផ្ទាល់ខ្លួនទេ។

### ម៉ែត្រផ្ទាល់ខ្លួន

តាមដានម៉ែត្រជាក់លាក់របស់ AI៖

ប្រើ [Azure Monitor OpenTelemetry distribution ដែលគាំទ្រ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)មិនមែន `applicationinsights` Python SDK ចាស់ទេ។ ដំឡើង `azure-monitor-opentelemetry`កំណត់រចនាសម្ព័ន្ធ `APPLICATIONINSIGHTS_CONNECTION_STRING`ហើយចាប់ផ្ដើមប្រើតែម្តងនៅពេលចាប់ផ្ដើមកម្មវិធី៖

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

នេះបង្ហាញពីការបញ្ចេញ attribute មិនមែនការដាក់ instrumentation លើការហៅម៉ូដែលពិតប្រាកដទេ។ រុំព័ទ្ធសំណើពិតក្នុង span ដើម្បីវាស់រយៈពេលរបស់វា; ពិនិត្យ `dependencies`/`traces` ក្នុង Application Insights។ កុំផ្ញើ prompt ចម្លើយ key ឬសារកំហុសដើមដែលមានទិន្នន័យរសើប។

### ការត្រួតពិនិត្យសុខភាព

អនុវត្តការត្រួតពិនិត្យសុខភាពសេវាកម្ម AI៖

ដំឡើង `fastapi`, `uvicorn`, `httpx`និង `azure-identity`. កំណត់ endpoint/ទៅកាន់អថេរដាក់ពង្រាយខាងលើ ហើយផ្តល់សិទ្ធិឱ្យអ្នកហៅ `Cognitive Services OpenAI User`. ការត្រួតពិនិត្យ **ភាពរួចរាល់** នេះប្រើ data plane របស់ Azure OpenAI v1 ជាមួយ Entra ID; វាហៅម៉ូដែលដែលមានការគិតថ្លៃ។ ដំណើរការជាមួយ `uvicorn health:app` បន្ទាប់ពីរក្សាទុកជា `health.py`។ ប្រើការត្រួតពិនិត្យ liveness ស្រាលដាច់ដោយឡែក កំណត់អត្រា/ទុកលទ្ធផលភាពរួចរាល់ក្នុងឃ្លាំងសម្ងាត់ ហើយកុំបង្ហាញ route នេះជាសាធារណៈ ដោយគ្មានការគ្រប់គ្រងការចូលប្រើ។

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

លទ្ធផលរំពឹងទុក៖ `GET /health/ai-models` ត្រឡប់ `200 {"status":"healthy"}` នៅពេលការដាក់ពង្រាយ chat ដែលបានកំណត់រចនាសម្ព័ន្ធអាចប្រើបាន ឬ `503` ដោយមិនបង្ហាញព័ត៌មានលម្អិតពីប្រព័ន្ធខាងលើ។ ការរាយបញ្ជីការដាក់ពង្រាយគឺជាប្រតិបត្តិការលើ management plane ហើយមិនមែនជាការត្រួតពិនិត្យសុខភាព data plane ដែលត្រឹមត្រូវទេ។

## ជំហានបន្ទាប់

1. **ពិនិត្យ [មគ្គុទ្ទេសក៍ការរួមបញ្ចូល Microsoft Foundry](microsoft-foundry-integration.md)** សម្រាប់លំនាំរួមបញ្ចូលសេវាកម្ម
2. **បញ្ចប់ [មន្ទីរពិសោធន៍សិក្ខាសាលា AI](ai-workshop-lab.md)** ដើម្បីទទួលបានបទពិសោធន៍អនុវត្តផ្ទាល់
3. **អនុវត្ត [ការអនុវត្ត AI សម្រាប់បរិស្ថានផលិតកម្ម](../chapter-08-production/production-ai-practices.md)** សម្រាប់ការដាក់ពង្រាយក្នុងសហគ្រាស
4. **ស្វែងយល់ពី [មគ្គុទ្ទេសក៍ដោះស្រាយបញ្ហា AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** សម្រាប់បញ្ហាដែលជួបញឹកញាប់

## ធនធាន

- [ភាពអាចរកបានរបស់ម៉ូដែល Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [ឯកសារ Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [ការធ្វើមាត្រដ្ឋាន Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [ការបង្កើនប្រសិទ្ធភាពថ្លៃដើមម៉ូដែល AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 2 - ការអភិវឌ្ឍន៍ផ្តោតលើ AI
- **⬅មុន**: [AI Agents](agents.md)
- **➡បន្ទាប់**: [មន្ទីរពិសោធន៍សិក្ខាសាលា AI](ai-workshop-lab.md)
- **🚀 ជំពូកបន្ទាប់**: [ជំពូកទី 3៖ ការកំណត់រចនាសម្ព័ន្ធ](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->