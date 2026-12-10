# 使用 Azure Developer CLI 部署 AI 模型

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章－AI 優先開發
- **⬅️ 上一頁**: [AI 代理程式](agents.md)
- **➡️ 下一頁**: [AI 工作坊實驗室](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：組態](../chapter-03-configuration/configuration.md)

本指南提供使用 AZD 範本部署 AI 模型的完整說明，涵蓋從模型選擇到正式環境部署模式的所有內容。

> **版本審查 (2026-11-04):** 已針對以下內容審查相關 CLI 變更 `azd` `1.37.2`；模型可用性、版本和配額仍視區域與訂用帳戶而定。 `azd deploy --timeout <seconds>` 控制的是服務部署時段，並不保證代理程式會啟用。請參閱 [最新版本資訊和 AI 遷移指引](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## 目錄

- [模型選擇策略](#model-selection-strategy)
- [AI 模型的 AZD 組態](#azd-configuration-for-ai-models)
- [部署模式](#deployment-patterns)
- [模型管理](#model-management)
- [正式環境注意事項](#production-considerations)
- [監視與可觀測性](#monitoring-and-observability)

## 模型選擇策略

### Microsoft Foundry 中的 Azure OpenAI 模型

請根據使用案例選擇合適的模型：

在 Bicep 中宣告模型部署 (如下方)，而不是在任意 `services.*.config.AZURE_OPENAI_MODELS` 設定中。AZD 不會將這類設定解讀為模型資源清單。服務的 `project` 指向應用程式原始程式碼，而非其 `infra/` 目錄。

範例使用已發布的 `gpt-4.1-mini` 版本 **`2025-04-14`** 和嵌入模型版本 **`1`**. 佈建前，請確認目標區域/中的帳戶支援該模型版本和部署 SKU。

### 模型容量規劃

| 模型類型 | 使用案例 | 示意性 Token 需求 | 成本考量 |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | 聊天、問答 | 10,000-50,000 TPM | 依據您的工作負載評估成本與品質 |
| gpt-4.1 | 複雜工作 | 20,000-100,000 TPM | 評估品質提升是否值得額外的 Token 成本 |
| text-embedding-3-large | 搜尋、RAG | 30,000-120,000 TPM | 除了查詢流量，也要將資料擷取納入考量 |
| Whisper | 語音轉文字 | 依據音訊長度和要求限制進行規劃 | 不可套用文字模型的 TPM 容量公式 |

TPM 是每分鐘 Token 數。對於這些 Standard 文字部署，ARM `sku.capacity` 的單位為 **1,000 TPM**, 而非個別 TPM (容量 `10` 代表 10,000 TPM)。RPM 與 TPM 的比率會因模型和/部署類型而異；請依據 [配額文件](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)同時確認兩項限制。這些範圍僅為範例，並非容量規劃建議。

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
    name: 'gpt-4.1-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
    sku: {
      name: 'Standard'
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

這是資源群組範圍的 <strong>開發基礎結構範例</strong>, ，並非完整的 AZD 應用程式範本。此帳戶允許公用網路存取，並要求呼叫端使用 Entra ID/RBAC 驗證 (`Cognitive Services OpenAI User` 進行驗證)。正式環境需要第 8 章所述的私人端點、DNS 和應用程式連線能力。AZD 也需要主要範本/參數對應和應用程式主機資源；若要進行完整部署，請使用可運作的範例。

### 環境變數

設定應用程式環境：

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

這些是應用程式自行定義的名稱；請將它們連結至主機組態。下方健全狀況檢查使用的 Azure OpenAI v1 端點不需要日期格式的 `api-version` 查詢參數；較舊的 `AzureOpenAI` 用戶端則需要，請依照應用程式使用的 API 世代操作。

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
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-4.1-mini
```

適用於：
- 開發與測試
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

省略的帳戶屬性/必須提供 SKU；依照目前寫法，這段片段無法部署。請在每個帳戶中部署模型，並另外實作路由、/容錯移轉和資料落地控制。

適用於：
- 全球性應用程式
- 高可用性需求
- 負載分配

### 模式 3：混合式部署

將 Microsoft Foundry 模型與其他 AI 服務搭配使用：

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

在應用程式組態或 IaC 中追蹤模型版本。此 JSON 是 <strong>應用程式自行定義的範例</strong>, ，並非 AZD 內建的模型結構描述；必須明確實作並部署備援方案：

```json
{
  "models": {
    "chat": {
      "name": "gpt-4.1-mini",
      "version": "2025-04-14",
      "fallback": "gpt-4.1"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### 模型更新

使用 AZD 掛鉤執行唯讀的可用性檢查，然後更新 IaC 並進行佈建：

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

執行 `azd up` <strong>掛鉤之外</strong> 以套用變更後的模型基礎結構並部署程式碼。切勿在 `azd deploy` 掛鉤中呼叫 `predeploy` ：這會遞迴觸發相同的掛鉤。 `azd deploy --timeout 1800` 會延長應用程式部署逾時時間；不會更新 Bicep 資源。

### A/／B 測試

以下示意資源會選取部署名稱和容量；它只會建立 <strong>一個</strong> 部署，而非 A/／B 測試。若要進行實際實驗，請佈建兩個不同的部署資源，將受控比例的要求導向各部署，並比較品質、延遲和成本。此範例假設使用 `openAi` 帳戶範例中的

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## 正式環境注意事項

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

預期輸出： `Required capacity: 9100 TPM`。容量單位為 1,000 TPM 時，請向上取整至至少 `10`，再確認模型專屬的 RPM 和服務速率限制估算 (（包括要求的輸出預算）)。此 Token 需求估算不保證能避免節流。

### 自動調整規模組態

為 Container Apps 設定自動調整規模：

**不完整的資源定義:** 將 `template.scale` 設定合併至完整的 Container App，並提供位置、受控環境、容器映像、資源和輸入。調整複本數不會增加模型配額。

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

**示意性預算資源:** 將 `budgetStartDate` 定義為目前月份在 UTC 時區的第一天 (例如 `2026-11-01T00:00:00Z` 本次審查期間的)，並替換聯絡地址。開始日期必須符合服務目前的日期限制。預算會根據延遲的計費資料發出警示；不會停止支出。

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

## 監視與可觀測性

### Application Insights 整合

為 AI 工作負載設定監視：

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

資源片段假設已存在 `applicationInsightsName`, `location`和現有的 `logAnalyticsWorkspace`。它會佈建監視功能，但不會檢測應用程式或建立自訂計量。

### 自訂計量

追蹤 AI 專屬計量：

請使用支援的 [Azure Monitor OpenTelemetry 發行套件](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)，而非舊版 `applicationinsights` Python SDK。請安裝 `azure-monitor-opentelemetry`、設定 `APPLICATIONINSIGHTS_CONNECTION_STRING`，並在啟動時初始化一次：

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

這僅示範屬性輸出，並非實際的模型呼叫檢測。請將實際要求包裝在 Span 中以測量其持續時間；在 Application Insights 中檢查 `dependencies`/`traces` 。請勿傳送提示、回應、金鑰，或包含敏感資料的原始例外訊息。

### 健全狀況檢查

實作 AI 服務健全狀況監視：

請安裝 `fastapi`, `uvicorn`, `httpx`和 `azure-identity`。設定端點/上述部署變數，並授與呼叫端 `Cognitive Services OpenAI User`。此 <strong>就緒探查</strong> 使用 Azure OpenAI v1 資料平面搭配 Entra ID；它會執行計費的模型呼叫。將檔案儲存為 `uvicorn health:app` 後，使用 `health.py`執行。請使用獨立且輕量的存活性檢查、限制頻率/、快取就緒狀態檢查結果，並且在沒有存取控制的情況下，不要公開此路由。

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
                    "max_completion_tokens": 8,
                },
            )
        response.raise_for_status()
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

預期結果： `GET /health/ai-models` 在設定的聊天部署可用時傳回 `200 {"status":"healthy"}` ，否則傳回 `503` 且不揭露上游詳細資訊。列出部署是管理平面作業，不是有效的資料平面健全狀況探查。

## 後續步驟

1. **請參閱 [Microsoft Foundry 整合指南](microsoft-foundry-integration.md)** 了解服務整合模式
2. **完成 [AI 工作坊實驗室](ai-workshop-lab.md)** 以實際操作累積經驗
3. **實作 [正式環境 AI 作業實務](../chapter-08-production/production-ai-practices.md)** 以進行企業部署
4. **探索 [AI 疑難排解指南](../chapter-07-troubleshooting/ai-troubleshooting.md)** 了解常見問題

## 資源

- [Microsoft Foundry 模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps 調整規模](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI 模型成本最佳化](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章－AI 優先開發
- **⬅️ 上一頁**: [AI 代理程式](agents.md)
- **➡️ 下一頁**: [AI 工作坊實驗室](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：組態](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->