# 使用 Azure Developer CLI 部署 AI 模型

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章 - AI 優先開發
- **⬅️ 上一頁**: [AI 代理程式](agents.md)
- **➡️ 下一頁**: [AI 工作坊實驗室](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：組態](../chapter-03-configuration/configuration.md)

本指南提供使用 AZD 範本部署 AI 模型的完整指引，涵蓋從模型選擇到正式環境部署模式的所有內容。

> **版本審查 (2026-11-04):** 已根據以下內容審查相關 CLI 變更： `azd` `1.37.2`；模型可用性、版本及配額仍視乎區域和訂閱而定。 `azd deploy --timeout <seconds>` 控制服務部署時段，並不保證代理程式會啟動。請參閱 [目前的版本資訊和 AI 遷移指引](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## 目錄

- [模型選擇策略](#model-selection-strategy)
- [AI 模型的 AZD 組態](#azd-configuration-for-ai-models)
- [部署模式](#deployment-patterns)
- [模型管理](#model-management)
- [正式環境考慮事項](#production-considerations)
- [監控與可觀測性](#monitoring-and-observability)

## 模型選擇策略

### Microsoft Foundry 中的 Azure OpenAI 模型

為你的使用案例選擇合適的模型：

在 Bicep 中宣告模型部署 (下方)，而非放在任意 `services.*.config.AZURE_OPENAI_MODELS` 設定中。AZD 不會將這類設定解讀為模型資源清單。服務的 `project` 會指向應用程式原始碼，而非其 `infra/` 目錄。

範例使用已發佈的 `gpt-4.1-mini` 版本 **`2025-04-14`** 及嵌入模型版本 **`1`**. 佈建前，請確認目標區域/中的帳戶支援該模型版本及部署 SKU。

### 模型容量規劃

| 模型類型 | 用途 | 示例 Token 需求 | 成本考量 |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | 聊天、問答 | 10,000-50,000 TPM | 針對你的工作負載評估成本和質素 |
| gpt-4.1 | 複雜任務 | 20,000-100,000 TPM | 評估質素提升是否值得額外 Token 成本 |
| text-embedding-3-large | 搜尋、RAG | 30,000-120,000 TPM | 將資料匯入和查詢流量一併納入考量 |
| Whisper | 語音轉文字 | 根據音訊時長和要求限制進行規劃 | 請勿套用文字模型的 TPM 容量計算公式 |

TPM 指每分鐘 Token 數。對於這些 Standard 文字部署，ARM `sku.capacity` 以 **每 1,000 TPM 為單位**, 而非按個別 TPM 計算的 (容量 `10` 即 10,000 TPM)。RPM 與 TPM 的比例因模型而異/及部署類型而不同；請根據 [配額文件](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)核實兩項限制。這些範圍僅供參考，並非容量規劃建議。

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

這是一個以資源群組為範圍的 <strong>開發基礎結構範例</strong>, 而非完整的 AZD 應用程式範本。該帳戶允許公用網絡存取，並要求呼叫端使用 Entra ID/RBAC 驗證 (`Cognitive Services OpenAI User` 進行驗證)。正式環境需要第 8 章所述的私人端點、DNS 及應用程式連線能力。AZD 亦需要主要範本/參數對應及應用程式主機資源；如需完整部署，請使用可正常運作的範例。

### 環境變數

設定應用程式環境：

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

這些名稱由應用程式自行定義；請將它們接駁至主機組態。以下健康檢查使用的 Azure OpenAI v1 端點不需要帶日期的 `api-version` 查詢參數；較舊的 `AzureOpenAI` 用戶端則需要，請依照應用程式使用的 API 世代操作。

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

省略的帳戶屬性/必須提供 SKU；此片段如目前所示並不能部署。請在每個帳戶中部署模型，並另行實作路由、/容錯移轉及資料駐留控制。

適用於：
- 全球應用程式
- 高可用性要求
- 負載分配

### 模式 3：混合式部署

將 Microsoft Foundry 模型與其他 AI 服務結合：

以下片段假設名稱及 `location` 由所屬範本提供。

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

在應用程式的組態或 IaC 中追蹤模型版本。此 JSON 是 <strong>由應用程式自行定義的範例</strong>, 而非 AZD 內建的模型結構描述；必須明確實作並部署後備方案：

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

使用 AZD hook 執行唯讀可用性檢查，然後更新 IaC 並佈建：

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

執行 `azd up` **在 hook 以外** 以套用已變更的模型基礎結構並部署程式碼。切勿在 `azd deploy` hook 中呼叫 `predeploy` ：這會再次觸發同一個 hook，造成遞迴。 `azd deploy --timeout 1800` 會延長應用程式部署逾時時間；它不會更新 Bicep 資源。

### A/B 測試

以下示例資源會選擇部署名稱及容量；它只會建立 <strong>一個</strong> 部署，並非 A/B 測試。如要進行實際實驗，請佈建兩個不同的部署資源，將指定比例的要求路由至各部署，並比較質素、延遲及成本。此範例假設使用 `openAi` 帳戶範例中的設定：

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

## 正式環境考慮事項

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

預期輸出： `Required capacity: 9100 TPM`。容量以每 1,000 TPM 為單位，請向上取整至至少 `10`，然後核實模型專屬的 RPM 及服務速率限制估算 (包括要求的輸出預算)。此 Token 需求估算並不保證不會遭到節流。

### 自動調整設定

為 Container Apps 設定自動調整：

**部分資源:** 將這些 `template.scale` 設定合併至完整的 Container App，並加入位置、受控環境、容器映像、資源及輸入。調整副本數目不會增加模型配額。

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

實施成本控制：

**示例預算資源:** 請將 `budgetStartDate` 定義為本月在 UTC 時區的第一天 (例如 `2026-11-01T00:00:00Z` 以作本次審查之用)，並替換聯絡電郵地址。開始日期必須符合服務目前的日期限制。預算會就延遲的計費資料發出警示，但不會停止支出。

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

此資源片段假設 `applicationInsightsName`, `location`已設定，且已有現成的 `logAnalyticsWorkspace`。它會佈建監控功能，但不會為應用程式加入檢測，也不會建立自訂指標。

### 自訂指標

追蹤 AI 專屬指標：

請使用受支援的 [Azure Monitor OpenTelemetry 發行套件](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)，而非舊版 `applicationinsights` Python SDK。請安裝 `azure-monitor-opentelemetry`、設定 `APPLICATIONINSIGHTS_CONNECTION_STRING`，並在啟動時初始化一次：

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

此範例示範如何發出屬性，並非實際的模型呼叫檢測。請將實際要求包裝在 span 中以量度其時長；在 Application Insights 中檢視 `dependencies`/`traces` 。請勿傳送提示、回應、金鑰或包含敏感資料的原始例外訊息。

### 健康檢查

實作 AI 服務健康狀況監控：

請安裝 `fastapi`, `uvicorn`, `httpx`及 `azure-identity`。將端點/設為上述部署變數，並授予呼叫端 `Cognitive Services OpenAI User`。此 <strong>就緒探測</strong> 會透過 Entra ID 使用 Azure OpenAI v1 資料平面；它會觸發收費的模型呼叫。將檔案儲存為 `uvicorn health:app` 後再執行 `health.py`。請使用獨立且輕量的存活檢查，對就緒結果進行速率限制/及快取；如未有存取控制，請勿公開此路由。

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

預期結果： `GET /health/ai-models` 會在已設定的聊天部署可用時傳回 `200 {"status":"healthy"}` ，否則傳回 `503` 而不透露上游詳細資料。列出部署屬於管理平面操作，並非有效的資料平面健康探測。

## 下一步

1. **請參閱 [Microsoft Foundry 整合指南](microsoft-foundry-integration.md)** ，了解服務整合模式
2. **完成 [AI 工作坊實驗室](ai-workshop-lab.md)** 以親身實踐
3. **實作 [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md)** ，用於企業部署
4. **參閱 [AI 疑難排解指南](../chapter-07-troubleshooting/ai-troubleshooting.md)** ，了解常見問題

## 資源

- [Microsoft Foundry 模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps 調整](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI 模型成本最佳化](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章 - AI 優先開發
- **⬅️ 上一頁**: [AI 代理程式](agents.md)
- **➡️ 下一頁**: [AI 工作坊實驗室](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：組態](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->