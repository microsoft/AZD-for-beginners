# Microsoft Foundry 與 AZD 整合

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 2 章：AI 優先開發
- **⬅️上一章**: [第 1 章：你的第一個專案](../chapter-01-foundation/first-project.md)
- **➡️下一章**: [AI 代理程式](agents.md)
- **🚀 下一章**: [第 3 章：設定](../chapter-03-configuration/configuration.md)

## 概觀

本指南示範如何將 Microsoft Foundry 服務與 Azure Developer CLI (AZD) 整合，以簡化 AI 應用程式的部署流程。Microsoft Foundry 提供建置、部署及管理 AI 應用程式的完整平台，而 AZD 則簡化基礎結構與部署流程。

## 什麼是 Microsoft Foundry？

Microsoft Foundry 是 Microsoft 統一的 AI 開發平台，包含：

- <strong>模型目錄</strong>: 存取最先進的 AI 模型
- **Prompt Flow**: AI 工作流程的視覺化設計工具
- **Microsoft Foundry 入口網站**: AI 應用程式的整合式開發環境
- <strong>部署選項</strong>: 多種託管與擴展選項
- <strong>安全與防護</strong>: 內建負責任 AI 功能

## AZD + Microsoft Foundry：攜手合作，效果更佳

| 功能 | Microsoft Foundry | AZD 整合優勢 |
|---------|-----------------|------------------------|
| <strong>模型部署</strong> | 透過入口網站手動部署 | 自動化且可重複的部署 |
| <strong>基礎結構</strong> | 專案與資源設定 | 從 `azure.yaml`開始；需要時可匯出 Bicep 或 Terraform |
| <strong>環境管理</strong> | 著重於單一環境 | 多環境 (開發/預備/正式) |
| **CI/CD 整合** | 部署與評估服務 | 在 GitHub Actions 或 Azure DevOps 中重複使用設定 |
| <strong>成本管理</strong> | 基本監控 | 依環境最佳化成本 |

## 必要條件

- 具備適當權限的 Azure 訂用帳戶
- 若要使用正式推出的 Foundry 工作流程，需安裝 Azure Developer CLI 1.37.0 或更新版本
- 可存取 Microsoft Foundry Models 服務
- 具備 Microsoft Foundry 的基本使用經驗

> **Foundry 正式推出更新 (2026-11-09):** 此 `microsoft.foundry` 擴充功能套件已於 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)達到 1.0 版並正式推出。以下操作流程依據該公告及連結的 Microsoft Learn 快速入門指南。本內容是文件檢視，並非即時部署驗證。選用的預覽功能與獨立推出的擴充功能仍各自維持原有的發行狀態。

**學習成果:** 安裝正式推出的套件、檢視代理程式的 `azure.yaml`、比較本機與已部署的回應，並說明評估、CI/CD 與清理作業的界線。如需逐步部署代理程式，請參閱 [託管代理程式操作指南](#hosted-agent-walkthrough-ga)。以下資源片段涵蓋其他整合模式。

## 核心整合模式

**範例範圍:** 以下 Bicep 程式碼包含說明用途的資源片段，並非可完整部署的範本。外層範本必須定義名稱、 `location`、參照的資源、身分識別、輸出及應用程式託管。請使用連結的範例作為可執行的起點。Bash 範例需要另外透過 Azure CLI 進行驗證，與 `azd auth login`.

### 模式 1：Microsoft Foundry Models 整合

<strong>使用情境</strong>: 使用 Microsoft Foundry 中的 Azure OpenAI 模型部署聊天應用程式

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**基礎結構 (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

呼叫端需要附加受控識別，並在帳戶範圍內具備 `Cognitive Services OpenAI User` ；停用金鑰並不會授予存取權。部署前請確認區域/模型/SKU 的可用性及配額。

### 模式 2：AI Search + RAG 整合

<strong>使用情境</strong>: 部署檢索增強生成 (RAG) 應用程式

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

此整合沒有 `Microsoft.Search/searchServices/dataConnections` ARM 資源。請透過受支援的 Search 資料平面 API 設定 Search 索引、資料來源、索引子/技能集或向量化工具。如果 Search 會呼叫嵌入模型，請啟用其受控識別、授予相關模型角色，並設定其嵌入技能/向量化工具。請參閱 [整合式向量化](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### 模式 3：Document Intelligence 整合

<strong>使用情境</strong>: 文件處理與分析工作流程

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 設定模式

### 環境變數設定

除已記錄的 AZD 設定（例如 `AZURE_LOCATION`）之外，這些都是 <strong>自訂範本的輸入名稱</strong>. 除非範本/透過參數與主機環境對應供應用程式使用，否則這些設定不會生效。至於 `azure-search-openai-demo`，請改用其實際名稱，例如 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` 和 `AZURE_SEARCH_SERVICE_SKU` 。模型容量並非帳戶 SKU。

**正式環境設定:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**開發環境設定:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### 使用 Key Vault 進行安全設定

優先使用 Entra ID，並停用本機金鑰驗證。以下僅為 <strong>舊式金鑰驗證替代方案</strong> ，適用於需要使用金鑰的應用程式：此方案要求帳戶已啟用金鑰驗證、將應用程式識別附加至其主機，且能正常存取 Key Vault/網路設定。請勿將金鑰擷取與 `disableLocalAuth: true` 搭配使用，並預期金鑰式呼叫會正常運作。

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## 部署工作流程

### 適用於 Foundry 的 AZD 擴充功能

若要使用正式推出的工作流程，請安裝 `microsoft.foundry` 套件，而不要逐一組裝核心擴充功能：

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

此套件會安裝 agents、connections、inspector、projects、routines、skills 和 toolboxes。它不會新增 `microsoft.foundry` 命令群組。需要時，請另外安裝 evaluations、datasets、fine-tuning 和 custom models。請參閱 [擴充功能封裝參考](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### 託管代理程式操作指南 (正式推出)

一個 <strong>託管代理程式</strong> 會在 Foundry 管理的運算資源上執行你的代理程式程式碼。本練習使用上游的基本 Python Agent Framework Responses API 範例，而非其他課程中經典 Agent Service SDK 的程式碼片段。

#### 1. 準備並初始化

請使用本課程檢出目錄以外的空目錄。安裝 Python 3.13 或更新版本，以及目前版本的 [uv 版本](https://docs.astral.sh/uv/getting-started/installation/)。獨立安裝的 uv 可使用 `uv self update`。佈建前，請確認你的訂用帳戶與區域具備 [託管代理程式權限](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)、模型可用性及配額。Azure 資源與本機模型呼叫會產生費用。

完成上述 `azd auth login` 與套件安裝。本機範例程式碼使用 `DefaultAzureCredential`；如果使用 Azure CLI 認證，請使用 `az login` 登入，且使用的帳戶與租用戶須和 AZD 相同。僅登入 AZD 並不代表已登入 Azure CLI。

在 Bash 或 PowerShell 中執行以下單行命令：

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

選擇新的或現有的 Foundry 專案，以及預定使用的訂用帳戶與區域。若要重複使用模型部署，請在初始化命令中加入 `--model-deployment <existing-deployment-name>` ， <strong>再執行命令</strong>, 並選取現有專案。接下來的命令請在包含產生之 `azure.yaml` 的目錄中執行。

#### 2. 檢視部署定義

開啟 `azure.yaml` 並在 [上游範例](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| 中找到這些設定 | 設定 |
|---------|---------------|
| `host: azure.ai.project` 檢查項目 `deployments` | 預定使用的 Foundry 專案與模型名稱、版本、部署 SKU 及容量 |
| `host: azure.ai.agent` 和 `project` | 託管代理程式及其原始碼所在目錄 |
| `codeConfiguration` | Python 執行階段與進入點；檢視的範例使用 `python_3_13` 和 `main.py` |
| `uses` | 對 Foundry 專案服務的相依性 |
| `container.resources` | CPU 與記憶體配置，即使程式碼是在遠端建置 |
| `env` | 模型部署對應，以及 `PYTHONNOUSERSITE: "1"` 以停用使用者網站套件載入 |
| `infra.provider` | `microsoft.foundry`；這會產生所需的基礎結構 |

將檢視過的 `azure.yaml` 與代理程式程式碼一併提交。不必手寫基礎結構即可開始；若需要可編輯的佈建檔案，請依照 [匯出基礎結構](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) 的步驟取得 Bicep 或 Terraform，並繼續使用 `azd provision`。請勿提交認證或 `.azure/` 環境狀態。

#### 3. 佈建並在本機測試

```bash
azd provision
azd ai agent run
```

即使重複使用現有專案，佈建程序仍可能建立缺少的模型部署 **。**. 檢視模型提示，並選擇可用的線上部署類型，例如 Global Standard 或 Data Zone Standard；配額與區域支援情況各有不同。

本機執行會準備相依項目並開啟 **Agent Inspector**, ，你可以在其中檢查要求、回應以及工具/／模型活動。保持執行，並在同一專案目錄中開啟第二個終端機：

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**檢查點:** 確認收到相關回應，並能檢查相關的本機活動。本機執行仍會呼叫你的 Azure 模型部署；這不是離線或免費測試。請使用合成提示，並避免在 inspector 輸出中暴露機密或敏感資料。

#### 4. 部署並比較

完成後，按 Ctrl+C 停止本機執行。進行遠端呼叫前，請設定或確認專案的 [Application Insights 連線及追蹤讀取權限](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

在程式碼部署模式中，AZD 會上傳原始碼，以便在遠端 Foundry 建置；此路徑不需要在本機建置容器。部署輸出會提供 Playground 與端點連結。請確認已部署的代理程式能產生回應，並檢查其雲端追蹤；只有本機 inspector 事件並不能證明雲端追蹤正常運作。

後續變更時，請使用 `azd deploy --preview`檢視受支援的託管代理程式設定。使用 `azd ai agent monitor --follow`串流記錄，或使用 `azd ai agent doctor`診斷設定與存取問題。部署預覽並非完整的基礎結構或安全性檢視。

#### 5. 新增可重複執行的品質檢查

安裝獨立推出的 evaluations 擴充功能，然後產生測試資產草稿：

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

說明代理程式的預期行為，並選取 <strong>資料集與評估器</strong>, ，然後選取 <strong>切換</strong>. ，再設定評估之前，請先檢視並編輯產生的案例與評分準則，其中應包含一個無法回答問題的案例：

```bash
azd ai eval init --name quality
```

選取已檢視的資料集與評分準則，並確認評審模型部署。請檢查 `evals/azure.eval.yaml` 以及其在 `azure.yaml`中的評估服務參照，然後註冊資產並執行：

```bash
azd up
azd ai eval run start --eval quality
```

檢查分數，以及失敗或出錯的案例；評估完成並不代表品質必然合格。產生與評分也會產生模型費用。請提交非機密設定、資料集與評分準則，讓團隊成員能比較變更。 `azd ai agent optimize` 可重複使用相容的評估作為基準，但明確部署候選項目前請先檢視。請參閱 [品質閘道與遷移](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ，了解舊專案與 CI 的相關資訊。

#### 6. 在 CI/CD 中重複使用工作流程

成功執行 `azd up`後，請執行 `azd pipeline config` 並檢視產生的 GitHub Actions 或 Azure DevOps 工作流程。如果要執行評估，也請在執行器上安裝 `microsoft.foundry` ，以及 `azure.ai.evaluations` 。保留產生的簽出、登入與環境設定；僅安裝擴充功能並不會驗證管線身分。

每個階段使用不同的 AZD 環境，授予管線身分必要的資源與 Foundry 權限，並將認證保存在管線祕密中，或使用同盟身分識別。提交評估資產，並確認該身分能存取參照的資料集/與評估器。請參閱 [課程管線範例](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) 和 [Foundry CI/CD 指南](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. 謹慎清理

如果是 <strong>由此環境建立的新專案</strong>, 請先檢視 `azd down` 列出的資源，再確認操作：這會刪除資源群組及其中的所有內容。

如果是 <strong>重複使用的專案</strong>, `azd down` 則會保留專案、託管代理程式及其他資源。請使用 [快速入門清理指南](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)，只移除你擁有且不需要的資源；請勿為了清理單一練習而刪除共用資源群組。

**完成檢查:** 說明哪些設定會控制本機與雲端行為、展示本機與已部署的回應、檢視評估結果，並指出清理後仍會保留哪些資源。

### 選用：使用 Microsoft Foundry Skill 建立基礎架構

安裝 [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) 至你的程式碼代理程式主機，然後開啟另一個空資料夾。請它以程式碼部署模式建立基本 Python Agent Framework Responses API 範例的基礎架構、說明產生的 `azure.yaml`，並提出訂用帳戶、區域、專案及模型部署的建議。要求先取得核准 **再建立 Azure 資源**, 、要求進行本機測試，並在部署前停止。檢視其輸出，準備就緒後再繼續上述部署步驟。

對於現有專案，`--template`/`-t` 會取代已棄用的 `--manifest`/`-m` 拼寫；變更旗標不會遷移舊版資訊清單或巢狀代理程式設定。請參閱 [AI CLI 參考資料](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init)。

### 單一命令部署

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### 環境專屬部署

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## 監控與可觀測性

### Application Insights 整合

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

這會佈建 Insights 資源，而非遙測檢測功能。應用程式開始發出對外模型呼叫的 span 後，請在 Application Insights Logs 中執行此示範查詢（依照實際的 span 名稱調整篩選條件）：

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### 成本監控

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

請使用有效的收件者，並確認計費範圍權限。預算會傳送警示；它不是支出上限。

## 🔐 安全性最佳做法

### 託管識別設定

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 網路安全性

此端點片段也需要私人 DNS 區域/群組、VNet 連結、應用程式 VNet 連線，以及明確的公用存取原則。僅建立私人端點不會停用公用存取。

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## 效能最佳化

### 快取策略

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium 正處於[退役計畫](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)；新的部署請使用 Azure Managed Redis，並遵循其最新的範本/驗證指引。請依據授權、模型/指令和資料版本區隔快取的 AI 回應，並設定到期時間；絕不可只用查詢文字共用私人回應。

### 自動調整規模設定

<strong>部分資源：</strong>請將這些調整規模/輸入設定合併至完整的 Container App，並包含託管環境、容器映像和資源限制。增加複本不會提高模型配額。

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## 常見問題疑難排解

### 問題 1：OpenAI 配額超限

**症狀：**
- 部署因配額錯誤而失敗
- 應用程式記錄中出現 429 錯誤

**解決方案：**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

上述容量變數僅適用於已設定為使用該變數的自訂範本。對於 RAG 範例，請使用 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`。請勿變更 `AZURE_LOCATION` 來就地移動現有資源；請為新區域建立獨立環境，並規劃遷移/清理作業。

### 問題 2：驗證失敗

**症狀：**
- 呼叫 AI 服務時出現 401/403 錯誤
- 出現「拒絕存取」訊息

**解決方案：**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### 問題 3：模型部署問題

**症狀：**
- 部署中找不到模型
- 特定模型版本發生錯誤

**解決方案：**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## 範本範例

這些是替代方案，並非依序執行的命令。請在各自獨立的空目錄中啟動每個範本。明確指定 `.` 目的地，可讓初始化作業在目前目錄中進行；否則，目前版本的 AZD 可能會建立一個以範本命名的子目錄，但不會變更 shell 的工作目錄。

### RAG 聊天應用程式（Python）

<strong>存放庫</strong>：[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

<strong>服務</strong>：Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

<strong>說明</strong>：以文件內容回答問題的 RAG 聊天參考應用程式，並使用 Azure AI Search 擷取資料。使用前請檢視目前範例支援的模型、選用功能、成本指引和正式環境強化措施；部署範例不代表應用程式已可供正式環境使用。

<strong>快速入門</strong>：
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG 聊天應用程式（.NET）

<strong>存放庫</strong>：[azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

<strong>服務</strong>：Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

<strong>說明</strong>：Python RAG 聊天範例的 .NET/C# 對應版本。使用 ASP.NET Core Minimal API 和 Blazor WebAssembly 前端建置。包含語音聊天、GPT-4o-mini 視覺支援，以及搭配使用的 .NET MAUI Blazor Hybrid 桌面/行動用戶端。

<strong>快速入門</strong>：
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG 聊天應用程式（Java）

<strong>存放庫</strong>：[azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

<strong>服務</strong>：Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

<strong>說明</strong>：使用 Langchain4J 進行 AI 協調的 RAG 聊天範例 Java 版本。支援微服務事件驅動架構、多種搜尋策略（文字、向量、混合）、使用 Azure Document Intelligence 上傳文件，以及部署至 Azure Container Apps 或 Azure Kubernetes Service。

<strong>快速入門</strong>：
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### 使用 Microsoft Foundry 的企業零售 Copilot

<strong>存放庫</strong>：[contoso-chat](https://github.com/Azure-Samples/contoso-chat)

<strong>服務</strong>：Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

<strong>說明</strong>：使用 Microsoft Foundry 和 Prompty 建置的端對端零售 RAG copilot。這是 Contoso Outdoor 零售商的聊天機器人，會根據產品目錄和客戶訂單資料產生回答。展示完整的 GenAIOps 工作流程 — 使用 Prompty 製作原型、使用 AI 輔助評估器進行評估，並透過 AZD 部署至 Container Apps。

<strong>快速入門</strong>：
```bash
azd init --template contoso-chat .
azd up
```

### 創意寫作多代理程式應用程式

<strong>存放庫</strong>：[contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

<strong>服務</strong>：Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

<strong>說明</strong>：使用 Prompty 展示 AI 代理程式協調的多代理程式範例。此範例使用研究代理程式（Azure AI Agent Service 中的 Bing Grounding）、產品代理程式（Azure AI Search）、撰寫代理程式和編輯代理程式，協力產出研究詳實的文章。包含 GitHub Actions 中的評估 CI/CD。

<strong>快速入門</strong>：
```bash
azd init --template contoso-creative-writer .
azd up
```

### 無伺服器 RAG 聊天（JavaScript/TypeScript）

<strong>存放庫</strong>：[serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

<strong>服務</strong>：Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

<strong>說明</strong>：使用 LangChain.js 建置的全無伺服器 RAG 聊天機器人，使用 Azure Functions 提供 API，並使用 Azure Static Web Apps 進行託管。Azure Cosmos DB 同時作為向量存放區和聊天記錄資料庫。支援使用 Ollama 進行本機開發，以零成本測試。

<strong>快速入門</strong>：
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### 與資料聊天解決方案加速器

<strong>存放庫</strong>：[chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

<strong>服務</strong>：Microsoft Foundry + Azure Container Apps（web/API/擷取）+ Azure AI Search 搭配 Cosmos DB，或 PostgreSQL 搭配 pgvector

<strong>說明</strong>：具備引用來源的文件導向聊天加速器。目前的範例會在 Container Apps 上託管 React 前端、FastAPI 後端和 Functions 擷取工作者；協調器選項包括 Agent Framework 和 LangGraph。資料庫/擷取選項會在部署時選取。這是起點，而非可立即投入正式環境使用的完整系統；請勿假設舊版 App Service、Semantic Kernel 或 Prompt Flow 變體代表目前的預設設定。

<strong>快速入門</strong>：
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI 旅遊代理程式 — 多代理程式 MCP 協調

<strong>存放庫</strong>：[azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

<strong>服務</strong>：Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP 伺服器（.NET、Python、Java、TypeScript）

<strong>說明</strong>：使用三種架構（LangChain.js、LlamaIndex.TS 和 Microsoft Agent Framework）進行多代理程式 AI 協調的參考應用程式。包含以四種語言編寫的 MCP（模型內容通訊協定）伺服器，部署為無伺服器 Azure Container Apps，並以 OpenTelemetry 監控。

<strong>快速入門</strong>：
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> <strong>瀏覽更多範本</strong>：前往 [Awesome AZD AI 範本庫](https://azure.github.io/awesome-azd/?tags=ai)，查看目前提供的各種語言和情境範本。每個連結範例都是外部存放庫，並非本課程提供的本機範例；部署前請檢視其最新的先決條件和正式環境指引。

## 後續步驟

1. <strong>試用範例</strong>：從符合您使用情境的預先建置範本開始
2. <strong>依需求自訂</strong>：修改基礎結構和應用程式程式碼
3. <strong>新增監控</strong>：實作完整的可觀測性
4. <strong>最佳化成本</strong>：微調設定以符合您的預算
5. <strong>保護部署安全</strong>：實作企業安全性模式
6. <strong>擴展至正式環境</strong>：新增多區域和高可用性功能

## 🎯 實作練習

### 練習 1：部署 Microsoft Foundry Models 聊天應用程式（30 分鐘）
<strong>目標</strong>：部署並測試 AI 聊天參考應用程式

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**成功條件：**
- [ ] 部署完成且沒有配額錯誤
- [ ] 可在瀏覽器中存取聊天介面
- [ ] 可以提問並取得 AI 產生的回答
- [ ] Application Insights 顯示遙測資料
- [ ] 成功清除資源

<strong>成本：</strong>部署前請檢視範例最新的成本指南和所選 SKU。刪除資源前會持續計費；並非每種設定都適用固定的 30 分鐘成本估算。

### 練習 2：設定多模型部署（45 分鐘）
<strong>目標</strong>：以不同設定部署多個 AI 模型

<strong>起始條件：</strong>現有的 Azure OpenAI 帳戶，以及能呼叫此檔案的 AZD 資源群組模組。使用編輯器建立 `infra/ai-models.bicep`，並填入以下內容。僅因為檔案位於 `infra/` 之下，並不代表系統會自動部署它。

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

從擁有該帳戶的資源群組範圍模組新增模組呼叫（請依實際帳戶調整符號名稱）：

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

請勿在兩個模組中宣告相同的部署。如果 AZD 進入點的範圍是訂用帳戶，請從其資源群組範圍的子模組呼叫此項，並調整相對路徑。使用 `az bicep build --file <path-to-containing-module>` 建置包含此項目的模組，然後：

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**成功條件：**
- [ ] 成功部署多個模型
- [ ] 套用不同的容量設定
- [ ] 可透過 API 存取模型
- [ ] 可從應用程式呼叫兩個模型

### 練習 3：實作成本監控（20 分鐘）
<strong>目標</strong>：設定預算警示和成本追蹤

<strong>起始條件：</strong>上述預算模式和資源群組範圍的基礎結構模組。使用編輯器新增此資源；從參數對應傳入 `budgetStartDate`（若已宣告該參數，請勿重複宣告）。替換收件者，並確認您具有預算寫入權限。

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

預期結果：回應包含 `amount: 200`、兩個閾值和您的收件者。請在入口網站的 Cost Management 中檢視實際費用；成本資料會延遲產生，而且短時間的練習期間不一定會觸發警示。

**成功條件：**
- [ ] 已在 Azure 中建立預算警示
- [ ] 已設定電子郵件通知
- [ ] 可在 Azure 入口網站中檢視成本資料
- [ ] 已適當設定預算閾值

## 💡 常見問題

<details>
<summary><strong>如何在開發期間降低 Microsoft Foundry Models 成本？</strong></summary>

1. <strong>查看定價</strong>：Azure OpenAI 模型並沒有通用的每月 50,000 個免費權杖額度
2. <strong>調整容量至合適大小</strong>：對於這些 Standard 文字模型，容量 `10` 通常代表 10,000 TPM，而非 10 TPM。降低此速率限制不會降低每個權杖的價格
3. **使用 azd down**：不在積極開發時，刪除暫時性資源（這並非解除配置）
4. <strong>快取回應</strong>：為重複查詢實作 Redis 快取
5. <strong>使用提示工程</strong>：透過有效率的提示減少權杖用量

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models 和 OpenAI API 有何不同？</strong></summary>

**Microsoft Foundry Models**：
- 企業安全性與合規性
- 私人網路整合
- SLA 保證
- 託管識別驗證
- 可提供較高配額

**OpenAI API**：獨立的提供者/API 服務，具有自身的模型供應情況、定價、驗證和企業連線選項。請比較目前的服務，而非假設它只能透過公用網際網路使用或總是最先推出模型。

請根據組織需求選擇；本課程中 Azure 專屬的託管識別和私人連結範例適用於裝載於 Azure 的服務，並非適用於 Foundry 目錄中的所有模型/提供者。
</details>

<details>
<summary><strong>如何處理 Microsoft Foundry Models 配額超限錯誤？</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>我可以將自己的資料用於 Microsoft Foundry Models 嗎？</strong></summary>

可以！使用 **Azure AI Search** 進行 RAG（檢索增強生成）：

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

請參閱 [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) 範本。
</details>

<details>
<summary><strong>如何保護 AI 模型端點？</strong></summary>

<strong>最佳做法</strong>：
1. 使用受控識別（不使用 API 金鑰）
2. 啟用私人端點
3. 設定網路安全性群組
4. 實作速率限制
5. 使用 Azure Key Vault 儲存秘密

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## 社群與支援

- **Microsoft Foundry Discord**：[#Azure 頻道](https://discord.gg/microsoft-azure)
- **AZD GitHub**：[問題與討論](https://github.com/Azure/azure-dev)
- **Microsoft Learn**：[官方文件](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**：[skills.sh 上的 Microsoft Foundry 技能](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - 在您的編輯器中安裝 Azure + Foundry 代理程式技能，使用 `npx skills add microsoft/github-copilot-for-azure`

---

**章節導覽：**
- **📚 課程首頁**：[AZD 初學者指南](../../README.md)
- **📖 目前章節**：第 2 章 - AI 優先開發
- **⬅️ 上一章**：[第 1 章：您的第一個專案](../chapter-01-foundation/first-project.md)
- **➡️ 下一篇**：[AI 代理程式](agents.md)
- **🚀 下一章**：[第 3 章：組態](../chapter-03-configuration/configuration.md)

**需要協助嗎？** 歡迎加入社群討論，或在存放庫中提出問題。Azure AI + AZD 社群隨時樂意協助您成功！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->