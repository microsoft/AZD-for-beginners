# 使用 Azure Developer CLI 部署 AI 模型

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章 - AI 優先開發
- **⬅️ 上一章**: [AI 代理程式](agents.md)
- **➡️ 下一章**: [AI 工作坊實驗室](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：組態](../chapter-03-configuration/configuration.md)

本指南提供使用 AZD 範本部署 AI 模型的完整指示，涵蓋從模型選擇到正式環境部署模式的所有內容。

> **版本審查 (2026-11-04):** 已根據 `azd` `1.37.2`進行相關 CLI 變更審查；模型可用性、版本和配額仍取決於區域和訂用帳戶。 `azd deploy --timeout <seconds>` 控制服務部署時段，而非保證代理程式啟用。請參閱 [目前的版本資訊和 AI 移轉指南](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **模型更新 (2026-12-10):** 以下範例使用經目錄確認為 GA 的模型，
> 而非目前標示為 `Legacy`的 GPT-4.1 版本。請在 <strong>部署</strong> SKU/之前確認
> 每次部署的配額；排除舊版、已棄用及已淘汰的版本。若要取得完整的
> 無密碼專案和目前的 v1 用戶端，請使用
> [本機聊天範例](../../examples/azure-openai-chat/README.md).

## 目錄

- [模型選擇策略](#model-selection-strategy)
- [AI 模型的 AZD 組態](#azd-configuration-for-ai-models)
- [部署模式](#deployment-patterns)
- [模型管理](#model-management)
- [正式環境考量事項](#production-considerations)
- [監控與可觀測性](#monitoring-and-observability)

## 模型選擇策略

### Microsoft Foundry 中的 Azure OpenAI 模型

請根據使用情境選擇合適的模型：

在 Bicep 中宣告模型部署 (如下所示)，而非放在任意的 `services.*.config.AZURE_OPENAI_MODELS` 設定中。AZD 不會將這類設定解讀為模型資源清單。服務的 `project` 會指向應用程式原始碼，而非其 `infra/` 目錄。

範例使用 `gpt-5.4-mini` 版本 **`2026-03-17`**, `gpt-6.1-sol` 版本
**`2026-09-29`**, 和嵌入模型版本 **`1`**. 在審查時，它們列為
`GenerallyAvailable` 。佈建前，請確認您所在區域
和帳戶中的部署 SKU/。

### 模型容量規劃

| 模型類型 | 使用情境 | 示意性 Token 需求 | 成本考量事項 |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | 聊天、問答 | 10,000-50,000 TPM | 針對您的工作負載評估成本和品質 |
| gpt-6.1-sol | 複雜工作 | 20,000-100,000 TPM | 評估品質提升是否值得其 Token 成本 |
| text-embedding-3-large | 搜尋、RAG | 30,000-120,000 TPM | 將資料擷取和查詢流量都納入考量 |
| Whisper | 語音轉文字 | 依據音訊長度和要求限制進行規劃 | 請勿套用文字模型的 TPM 容量公式 |

TPM 代表每分鐘 Token 數。ARM `sku.capacity` 使用 **模型/SKU 專屬單位**,
而非原始 TPM。請勿假設一個單位對現代推理
模型一律代表 1,000 TPM。請參閱
[配額文件](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
這些範圍僅為示意需求，並非容量規劃建議。

## AI 模型的 AZD 組態

### Bicep 範本組態

透過 Bicep 範本建立模型部署：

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

這是範圍限定於資源群組的 <strong>開發基礎結構範例</strong>, 並非完整的 AZD 應用程式範本。此帳戶允許公用網路存取，並要求使用 Entra ID/RBAC 驗證 (`Cognitive Services OpenAI User` 供呼叫端使用)。正式環境需要第 8 章所述的私人端點、DNS 和應用程式連線能力。AZD 也需要主要範本/參數對應和應用程式主機資源；若要進行完整部署，請使用可運作的範例。

### 環境變數

設定應用程式環境：

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

這些名稱由應用程式自行定義；請將它們連接至主機組態。下方健康狀態檢查使用的 Azure OpenAI v1 端點不需要附帶日期的 `api-version` 查詢參數；較舊的 `AzureOpenAI` 用戶端則需要，因此請依照應用程式使用的 API 世代操作。

## 部署模式

### 模式 1：單一區域部署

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

適用於：
- 開發和測試
- 單一市場應用程式
- 成本最佳化

### 模式 2：多區域部署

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

省略的帳戶屬性/必須提供 SKU；此片段照原樣無法部署。請在每個帳戶中部署模型，並另外實作路由/容錯移轉和資料落地控制。

適用於：
- 全球應用程式
- 高可用性需求
- 負載分配

### 模式 3：混合式部署

結合 Microsoft Foundry 模型與其他 AI 服務：

以下片段假設名稱和 `location` 由所屬範本提供。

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

## 模型管理

### 版本控制

在應用程式的組態或 IaC 中追蹤模型版本。此 JSON 是 <strong>由應用程式自行定義的範例</strong>, 而非內建的 AZD 模型結構描述；必須明確實作並部署後援機制：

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

### 模型更新

使用 AZD Hook 進行唯讀可用性檢查，然後更新 IaC 並進行佈建：

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

執行 `azd up` **在 Hook 之外** 以套用已變更的模型基礎結構並部署程式碼。絕不可在 `azd deploy` 中呼叫 `predeploy` ：這會遞迴觸發相同的 Hook。 `azd deploy --timeout 1800` 會延長應用程式部署逾時時間；不會更新 Bicep 資源。

### A/B 測試

下方的示意資源會選取部署名稱和容量；它只會建立 <strong>一個</strong> 部署，而非 A/B 測試。若要進行實際實驗，請佈建兩個不同的部署資源，將受控比例的要求路由至各資源，並比較品質、延遲和成本。這假設您已具備 `openAi` 帳戶範例中的內容：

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

## 正式環境考量事項

### 容量規劃

根據使用模式計算所需容量：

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

預期輸出： `Required capacity: 9100 TPM`。以所選模型的/SKU 所列的
每單位 TPM 數除，並向上取整；同時確認 RPM 和服務速率限制估算，
其中也須包含要求的輸出預算。此估算無法保證不會遭到節流。

### 自動調整規模組態

為 Container Apps 設定自動調整規模：

**部分資源:** 將這些 `template.scale` 設定合併至完整的 Container App，其中包含位置、受控環境、容器映像、資源和輸入流量。調整複本數量不會增加模型配額。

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

### 成本最佳化

實作成本控制：

**示意預算資源:** 請將 `budgetStartDate` 定義為目前月份第一天的 UTC 日期 (例如 `2026-11-01T00:00:00Z` 在本次審查中)，並替換聯絡地址。開始日期必須符合服務目前的日期限制。預算會根據延遲的計費資料發出警示；不會停止支出。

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

## 監控與可觀測性

### Application Insights 整合

為 AI 工作負載設定監控：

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

此資源片段假設已有 `applicationInsightsName`, `location`以及現有的 `logAnalyticsWorkspace`。它會佈建監控功能，但不會為應用程式進行檢測，也不會建立自訂計量。

### 自訂計量

追蹤 AI 專屬計量：

使用受支援的 [Azure Monitor OpenTelemetry 發行套件](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)而非舊版 `applicationinsights` Python SDK。請安裝 `azure-monitor-opentelemetry`、設定 `APPLICATIONINSIGHTS_CONNECTION_STRING`，並於啟動時初始化一次：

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

此範例僅說明如何送出屬性，並未實際為模型呼叫進行檢測。請將實際要求包裝在 Span 中以測量其持續時間；在 Application Insights 中檢查 `dependencies`/`traces` 。請勿傳送提示、回應、金鑰或包含機敏資料的原始例外訊息。

### 健康狀態檢查

實作 AI 服務健康狀態監控：

請安裝 `fastapi`, `uvicorn`, `httpx`，以及 `azure-identity`。設定上述端點/部署變數，並授予呼叫端 `Cognitive Services OpenAI User`。此 <strong>就緒探查</strong> 使用搭配 Entra ID 的 Azure OpenAI v1 資料平面；它會發出需計費的模型呼叫。將檔案儲存為 `uvicorn health:app` 後再執行 `health.py`。請使用獨立且輕量的存活狀態檢查、限制速率/並快取就緒狀態結果；若未設定存取控制，請勿公開此路由。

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

預期結果： `GET /health/ai-models` 會在已設定的聊天部署可供使用時傳回 `200 {"status":"healthy"}` ，否則傳回 `503` 且不會洩漏上游詳細資訊。列出部署屬於管理平面作業，並非有效的資料平面健康狀態探查。

## 後續步驟

1. **請參閱 [Microsoft Foundry 整合指南](microsoft-foundry-integration.md)** 了解服務整合模式
2. **完成 [AI 工作坊實驗室](ai-workshop-lab.md)** 以取得實作經驗
3. **實作 [正式環境 AI 作業方式](../chapter-08-production/production-ai-practices.md)** 以進行企業部署
4. **探索 [AI 疑難排解指南](../chapter-07-troubleshooting/ai-troubleshooting.md)** 了解常見問題

## 資源

- [Microsoft Foundry 模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps 調整規模](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI 模型成本最佳化](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章 - AI 優先開發
- **⬅️ 上一章**: [AI 代理程式](agents.md)
- **➡️ 下一章**: [AI 工作坊實驗室](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：組態](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->