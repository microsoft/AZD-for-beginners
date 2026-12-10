# AI 工作坊實驗室：讓你的 AI 解決方案可透過 AZD 部署

**章節導覽：**
- **📚 課程首頁**：[AZD 初學者指南](../../README.md)
- **📖 目前章節**：第 2 章 - AI 優先開發
- **⬅️ 上一章**：[AI 模型部署](ai-model-deployment.md)
- **➡️ 下一章**：[生產環境 AI 最佳做法](../chapter-08-production/production-ai-practices.md)
- **🚀 下一章**：[第 3 章：設定](../chapter-03-configuration/configuration.md)

## 工作坊概覽

這個實作實驗室會引導開發人員了解如何將現有 AI 範本透過 Azure Developer CLI (AZD) 部署。你將學習使用 Microsoft Foundry 服務進行生產環境 AI 部署的重要模式。

> <strong>版本檢視 (2026-11-04)：</strong>已根據 `azd` `1.37.2` 版本和連結範例目前的設定，檢查 AZD 命令指引和範例設定名稱。這是文件檢視，並非即時部署驗證。RAG 實驗室不需要代理程式擴充功能；如要評估代理程式，請使用獨立的 `azure.ai.evaluations` 擴充功能和[目前的評估工作流程](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)，而非舊版代理程式評估命令。

**所需時間：**2-3 小時  
<strong>程度：</strong>中級  
<strong>先決條件：</strong>具備基本 Azure 知識，熟悉 AI/ML 概念

## 🎓 學習目標

完成本工作坊後，你將能夠：
- ✅ 探索現有的 AI AZD 範本，並規劃轉換自己的應用程式
- ✅ 使用 AZD 設定 Microsoft Foundry 服務
- ✅ 為 AI 服務實作安全的認證管理
- ✅ 部署具備監控功能的 AI 參考應用程式
- ✅ 排解常見的 AI 部署問題

## 先決條件

### 所需工具
- 已安裝 [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- 已安裝 [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli)
- 已安裝 [Git](https://git-scm.com/)
- 程式碼編輯器（建議使用 VS Code）

這些命令區塊使用 Bash 語法（包括續行符號和 `grep`）。在 Windows 上，請使用 Git Bash/WSL，或將命令轉換為 PowerShell 語法。此外，請安裝[範例的本機環境設定](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment)中列出的語言、套件管理員和容器工具。

### Azure 資源
- Azure 訂用帳戶，並具備佈建資源和指派角色的權限（單靠「參與者」角色無法建立 RBAC 指派；請使用獲授權的角色管理員，或範例文件所述的同等角色）
- Microsoft Foundry Models 服務的存取權（或能夠申請存取權）
- 建立資源群組的權限

### 知識先決條件
- 對 Azure 服務有基本認識
- 熟悉命令列介面
- 具備 AI/ML 概念的基本知識（API、模型、提示）

## 實驗室設定

### 步驟 1：準備環境

1. **確認工具已安裝：**
```bash
# Check AZD installation
azd version

# Check Azure CLI
az --version

# Login to Azure for AZD workflows
azd auth login

# Login to Azure CLI only if you plan to run az commands during diagnostics
az login
```

如果你需要在多個租用戶之間切換，或系統未自動偵測到你的訂用帳戶，請使用 `azd auth login --tenant-id <tenant-id>` 重試。

2. **複製工作坊存放庫：**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## 模組 1：了解 AI 應用程式的 AZD 結構

### AI 就緒 AZD 範本剖析

探索 AI 就緒 AZD 範本中的重要檔案：

```
azure-search-openai-demo/
├── azure.yaml              # AZD configuration
├── infra/                   # Infrastructure as Code
│   ├── main.bicep          # Main infrastructure template
│   ├── main.parameters.json # Environment parameters
│   ├── core/               # Shared infrastructure modules
│   └── app/                # Application-specific infrastructure
├── app/                    # Backend, frontend, and optional ingestion functions
├── scripts/               # Deployment scripts
└── .azure/               # AZD environment files
```

已簽出的範例可能會有所變動；`.azure/` 會在環境初始化後出現，不一定存在於新複製的存放庫中。請檢查實際簽出的內容，而不要為了符合這個示意圖而建立不存在的目錄。

### **實驗練習 1.1：探索設定**

1. **檢查 azure.yaml 檔案：**
```bash
cat azure.yaml
```

**要留意的內容：**
- AI 元件的服務定義
- 環境變數對應
- 主機設定

2. **檢視主要的 main.bicep 基礎結構：**
```bash
cat infra/main.bicep
```

**要識別的重要 AI 模式：**
- Microsoft Foundry Models 服務佈建
- Azure AI Search 整合
- 安全金鑰管理
- 網絡安全設定

### **討論重點：為甚麼這些模式對 AI 很重要**

- <strong>服務相依性</strong>：AI 應用程式通常需要多個互相協調的服務
- <strong>安全性</strong>：API 金鑰和端點需要安全管理
- <strong>可擴縮性</strong>：AI 工作負載有獨特的擴縮要求
- <strong>成本管理</strong>：如果設定不當，AI 服務可能會很昂貴

## 模組 2：部署你的第一個 AI 應用程式

### 步驟 2.1：初始化環境

1. **建立新的 AZD 環境：**
```bash
azd env new myai-workshop
```

2. **設定必要參數：**
```bash
# Set your preferred Azure region
azd env set AZURE_LOCATION eastus

# Optional: select a chat model supported by your region and quota
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
```

### 步驟 2.2：部署基礎結構和應用程式

1. **使用 AZD 部署：**
```bash
azd up
```

**執行 `azd up` 時會發生甚麼事：**
- ✅ 佈建 Microsoft Foundry Models 服務
- ✅ 建立 Azure AI Search 服務
- ✅ 為後端和隨附的前端設定 Azure Container Apps（目前範例的預設值）
- ✅ 設定網絡和安全性
- ✅ 部署應用程式程式碼
- ✅ 設定監控和記錄

2. <strong>監察部署進度</strong>，並記下正在建立的資源。

### 步驟 2.3：驗證部署

1. **檢查已部署的資源：**
```bash
azd show
```

2. **開啟已部署的應用程式：**
```bash
azd show
```

開啟 `azd show` 輸出中顯示的 Web 端點。

3. **測試 AI 功能：**
   - 前往 Web 應用程式
   - 試用範例查詢
   - 確認 AI 回應正常運作

### **實驗練習 2.1：疑難排解練習**

<strong>情境</strong>：部署成功，但 AI 沒有回應。

**要檢查的常見問題：**
1. <strong>驗證</strong>：確認受控識別和角色指派；只有在你刻意啟用以金鑰為基礎的驗證時，才檢查 API 金鑰
2. <strong>模型可用性</strong>：檢查你的區域是否支援該模型
3. <strong>網絡連線</strong>：確保服務之間可以通訊
4. **RBAC 權限**：確認應用程式可以存取 OpenAI

**偵錯命令：**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## 模組 3：按需要自訂 AI 應用程式

### 步驟 3.1：修改 AI 設定

1. **更新 OpenAI 模型：**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

2. **新增 AI 服務：**

編輯 `infra/main.bicep` 以新增 Document Intelligence：

以下是示意片段，並非完整範本。範例可能已佈建文件處理服務：新增重複資源前，請先檢查目前的基礎結構。自訂新增項目需要連接輸出、識別和應用程式設定。

```bicep
// Add to main.bicep
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: 'doc-intel-${uniqueString(resourceGroup().id)}'
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'F0'  // Free tier for workshop
  }
  properties: {
    customSubDomainName: 'doc-intel-${uniqueString(resourceGroup().id)}'
  }
}
```

### 步驟 3.2：環境專屬設定

<strong>最佳做法</strong>：為開發和生產環境採用不同設定。

1. **建立生產環境：**
```bash
azd env new myai-production
```

2. **設定生產環境專用參數：**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

這些名稱來自範例的 [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json)。`azd env set` 會儲存值，但不會令任意變數生效：範本必須使用該變數。停用公用存取之前，請先檢閱範例的[網絡隔離指南](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md)，並使用 `azd up` 套用基礎結構變更。OpenAI SKU `S0` 本身無法決定模型輸送量；模型部署類型和容量亦會影響輸送量。

### **實驗練習 3.1：成本最佳化**

<strong>挑戰</strong>：設定範本，以便在開發期間有效控制成本。

**工作：**
1. 選擇可棄用的工作坊環境：`azd env select myai-workshop`。
2. 從 `infra/main.parameters.json` 和所選環境記錄目前的 Search SKU 和模型容量。
3. 確認模型/區域配額後，使用以下支援的輸入：
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
4. 在入口網站中驗證 Search SKU 和部署容量，並使用定價計算機估算差異。請勿預期計費資料會即時更新。

**成功準則：**Search 使用 Basic、聊天部署具有所要求且受支援的容量，而應用程式仍可回答範例問題。容量 `10` 是速率限制配額，並非 Token 價格折扣。Search 層級變更可能會受限制或需要重新建立；請勿在生產環境資源上進行實驗。F0 是服務專屬項目，並非 Azure OpenAI 模型 SKU。

## 模組 4：安全性和生產環境最佳做法

### 步驟 4.1：安全的認證管理

<strong>目前的挑戰</strong>：許多 AI 應用程式會將 API 金鑰寫死在程式碼中，或使用不安全的儲存方式。

**AZD 解決方案**：受控識別 + Key Vault 整合。

1. **檢視範本中的安全性設定：**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **確認受控識別正常運作：**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### 步驟 4.2：網絡安全

1. <strong>啟用私人端點</strong>，並使用範例支援的網絡設定（如果尚未設定）。

如要用於你自己的範本，以下示意片段展示 OpenAI 端點連線設定。你亦需要 VNet、私人 DNS 設定和應用程式連線能力；請勿原封不動地貼到範例中，因為範例已包含私人端點模組：
```bicep
// Private endpoint for OpenAI
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: 'pe-openai-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    subnet: {
      id: vnet.properties.subnets[0].id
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

### 步驟 4.3：監控和可觀測性

1. **設定 Application Insights：**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **啟用範例的 Application Insights 整合：**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

範例的檢測功能會發出遙測資料；隨意設定 `OPENAI_MONITOR_ENABLED` 並不會啟用 AI 指標。請檢視模型呼叫、延遲、失敗和 Token 使用量的追蹤記錄，並避免記錄敏感提示或回應。

### **實驗練習 4.1：安全性稽核**

<strong>工作</strong>：檢查部署是否符合安全性最佳做法。

**檢查清單：**
- [ ] 程式碼或設定中沒有硬編碼的密碼
- [ ] 使用受控識別進行服務對服務驗證
- [ ] Key Vault 儲存敏感設定
- [ ] 網絡存取受到適當限制
- [ ] 已啟用監控和記錄

## 模組 5：轉換你自己的 AI 應用程式

### 步驟 5.1：評估工作表

<strong>轉換應用程式之前</strong>，請回答以下問題：

1. **應用程式架構：**
   - 你的應用程式使用哪些 AI 服務？
   - 需要哪些運算資源？
   - 是否需要資料庫？
   - 各服務之間有甚麼相依性？

2. **安全性要求：**
   - 你的應用程式會處理哪些敏感資料？
   - 你有甚麼合規要求？
   - 你是否需要私人網絡？

3. **擴縮要求：**
   - 預期負載是多少？
   - 是否需要自動調整規模？
   - 是否有區域要求？

### 步驟 5.2：建立 AZD 範本

**按照以下模式轉換你的應用程式：**

<strong>僅建立架構：</strong>本節不會提供 API/Web 應用程式原始碼、主機基礎結構、模型部署、識別/RBAC 或已完成的 `main.parameters.json`。以資源群組為範圍的 Bicep 只示範模組組合；典型的 AZD 訂用帳戶範圍進入點必須建立資源群組，並在該範圍呼叫它。複製這些片段後，請勿預期 `azd up` 會部署完整應用程式。如要使用可執行的基礎版本，請繼續使用模組 1 的 RAG 範本。

1. **建立基本結構：**
```bash
mkdir my-ai-app-azd
cd my-ai-app-azd

# Initialize AZD template
azd init --template minimal .
```

2. **建立 azure.yaml：**
```yaml
# Metadata
name: my-ai-app
metadata:
  template: my-ai-app-template@0.0.1-beta

# Services definition
services:
  api:
    project: ./api
    host: containerapp
  web:
    project: ./web
    host: staticwebapp
    
# Hooks for custom deployment logic  
hooks:
  predeploy:
    shell: sh
    run: echo "Preparing AI models..."
```

3. **建立基礎結構範本：**

**infra/main.bicep** - 主要範本：
```bicep
@description('Primary location for all resources')
param location string = resourceGroup().location

@description('Name of the OpenAI service')
param openAIServiceName string = 'openai-${uniqueString(resourceGroup().id)}'

// Your AI services here
module openAI 'modules/openai.bicep' = {
  name: 'openai'
  params: {
    name: openAIServiceName
    location: location
  }
}
```

**infra/modules/openai.bicep** - OpenAI 模組：
```bicep
@description('Name of the OpenAI service')
param name string

@description('Location for the OpenAI service')
param location string

resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: name
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: name
    disableLocalAuth: true
  }
}

output endpoint string = openAIAccount.properties.endpoint
output name string = openAIAccount.name
```

### **實驗練習 5.1：建立範本挑戰**

<strong>挑戰</strong>：為文件處理 AI 應用程式建立 AZD 範本。

**要求：**
- 使用 Microsoft Foundry Models 進行內容分析
- 使用 Document Intelligence 進行 OCR
- 使用 Storage Account 上載文件
- 使用 Function App 執行處理邏輯
- 使用 Web 應用程式提供使用者介面

**額外加分：**
- 加入適當的錯誤處理
- 包含成本估算
- 設定監控儀表板

## 模組 6：排解常見問題

### 常見部署問題

#### 問題 1：OpenAI 服務配額超出上限
<strong>徵狀：</strong>部署因配額錯誤而失敗
**解決方案：**
```bash
# Check current quotas
az cognitiveservices usage list --location eastus

# Request quota increase, OR try a new disposable environment in another region.
# Azure resources cannot be relocated merely by changing AZURE_LOCATION.
azd env new myai-quota-test
azd env set AZURE_LOCATION westus2
azd up
```

#### 問題 2：模型在區域中無法使用
**徵狀：**AI 回應失敗，或模型部署發生錯誤
**解決方案：**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### 問題 3：權限問題
<strong>徵狀：</strong>呼叫 AI 服務時出現 403 Forbidden 錯誤
**解決方案：**
```bash
# Check role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Add missing roles
az role assignment create \
  --assignee YOUR_PRINCIPAL_ID \
  --role "Cognitive Services OpenAI User" \
  --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG
```

### 效能問題

#### 問題 4：AI 回應緩慢
**調查步驟：**
1. 在 Application Insights 中檢查效能指標
2. 在 Azure 入口網站中檢視 OpenAI 服務指標
3. 確認網絡連線和延遲

**解決方案：**
- 為常見查詢實作快取
- 按照使用情況選用適當的 OpenAI 模型
- 只有在檢查模型 RPM/TPM 限制後，才調整應用程式複本數目；Azure OpenAI 部署沒有通用的資料庫式「唯讀複本」設定

### **實驗練習 6.1：偵錯挑戰**

<strong>情境</strong>：部署成功，但應用程式傳回 500 錯誤。

**偵錯工作：**
1. 檢查應用程式記錄
2. 確認服務連線能力
3. 測試驗證
4. 檢視設定

**使用工具：**
- `azd show` 以檢視部署概覽
- Azure 入口網站以檢視詳細服務記錄
- Application Insights 以檢視應用程式遙測資料

## 模組 7：監控及最佳化

### 步驟 7.1：設定全面監控

1. **建立自訂儀表板：**

前往 Azure 入口網站並建立包含以下項目的儀表板：
- OpenAI 要求數量及延遲
- 應用程式錯誤率
- 資源使用率
- 成本追蹤

2. **設定警示：**
```bash
# Failed-request count on the Application Insights component (not a percentage)
az monitor metrics alert create \
  --name "AI-App-Failed-Requests" \
  --resource-group YOUR_RG \
  --scopes YOUR_APPLICATION_INSIGHTS_RESOURCE_ID \
  --condition "count requests/failed > 10" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "More than 10 failed requests in five minutes"
```

確認元件會發出要求遙測資料，並在需要通知時新增動作群組。此指標是計數，而非失敗百分比；速率警示需要合適的查詢及分母。

### 步驟 7.2：成本最佳化

1. **分析目前成本：**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

請替換日期預留位置。Consumption API 的支援情況因計費協議而異；如果無法取得使用量詳細資料，請在入口網站使用成本管理。成本資料會延遲，並非即時測試依據。

2. **實施成本控制：**
- 設定預算警示
- 使用自動調整規模原則
- 實施要求快取
- 監控 OpenAI 的 Token 使用量

### **實驗練習 7.1：效能最佳化**

<strong>任務</strong>：最佳化 AI 應用程式的效能及成本。

**改善指標：**
- 將平均回應時間縮短 20%
- 將每月成本降低 15%
- 訂立 99.9% 可用性 SLO 及測量時段（短時間的實驗無法證明每月正常運作時間）

**可嘗試的策略：**
- 實施回應快取
- 最佳化提示詞以有效使用 Token
- 使用合適的計算 SKU
- 設定適當的自動調整規模

## 最終挑戰：端對端實作

### 挑戰情境

這是一項<strong>可選的架構／設計挑戰</strong>，並非提供的可執行練習或正式環境認證。請提出一個 AI 客戶服務聊天機械人方案，並記錄哪些要求仍需進一步實作及提供證據：

**功能要求：**
- 用於客戶互動的網頁介面
- 整合 Microsoft Foundry Models 以產生回應
- 使用 Azure AI Search 搜尋文件
- 整合現有客戶資料庫
- 支援多種語言

**非功能要求：**
- 支援 1000 個並行使用者
- 99.9% 正常運作時間 SLA
- 符合 SOC 2
- 每月成本低於 $500
- 部署至多個環境（dev、staging、prod）

這些是假設的持份者限制，並非可同時保證達成的結果。估算成本前，請先界定要求速率、提示詞／輸出大小及工作階段持續時間；1,000 個並行使用者並不能界定工作負載，也不能證明 $500 預算是否可行。SOC 2 是組織層面的審核結果，並非啟用 AZD 範本即可達成的開關。請指出各項取捨，並以證據說明不可行的限制。

### 實作步驟

1. <strong>設計架構</strong>
2. **建立 AZD 範本**
3. <strong>實施安全措施</strong>
4. <strong>設定監控及警示</strong>
5. <strong>建立部署管道</strong>
6. <strong>記錄方案</strong>

### 評估準則

- ✅ <strong>功能</strong>：是否已示範已實作的功能，並明確列出其餘差距？
- ✅ <strong>安全性</strong>：是否已實施最佳做法？
- ✅ <strong>可擴展性</strong>：能否應付負載？
- ✅ <strong>可維護性</strong>：程式碼及基礎結構是否井然有序？
- ✅ <strong>成本</strong>：是否符合預算？

## 其他資源

### Microsoft 文件
- [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Microsoft Foundry Models 服務文件](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [Microsoft Foundry 文件](https://learn.microsoft.com/azure/ai-studio/)

### 範本範例
- [Microsoft Foundry Models 聊天應用程式](https://github.com/Azure-Samples/azure-search-openai-demo)
- [OpenAI 聊天應用程式快速入門](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso Chat](https://github.com/Azure-Samples/contoso-chat)

### 社群資源
- [Microsoft Foundry Discord](https://discord.gg/microsoft-azure)
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [精彩 AZD 範本](https://azure.github.io/awesome-azd/)

## 🎓 完成檢查點

恭喜！你已完成 AI 工作坊實驗。現在應該能夠：

- ✅ 說明如何將現有 AI 應用程式改編為 AZD 範本
- ✅ 部署及測試 AI 參考應用程式
- ✅ 為 AI 工作負載實施安全最佳做法
- ✅ 監控及最佳化 AI 應用程式效能
- ✅ 疑難排解常見部署問題

<strong>清理：</strong>執行 `azd env list`，選取在本實驗中建立的每個一次性環境（`myai-workshop`，以及如有部署的話 `myai-production`/`myai-quota-test`），然後在每個環境中執行 `azd down`。請檢視刪除計劃；只刪除環境的本機設定並不會刪除 Azure 資源。除非你了解刪除已軟刪除資源的不可逆後果，否則請避免使用 `--purge`。

### 後續步驟
1. 將這些模式應用於自己的 AI 專案
2. 將範本貢獻回社群
3. 加入 Microsoft Foundry Discord 以獲取持續支援
4. 探索多區域部署等進階主題

---

<strong>工作坊意見</strong>：請在 [Microsoft Foundry Discord #Azure 頻道](https://discord.gg/microsoft-azure)分享你的體驗，協助我們改進這個工作坊。

---

**章節導覽：**
- **📚 課程首頁**：[AZD 初學者指南](../../README.md)
- **📖 目前章節**：第 2 章 - AI 優先開發
- **⬅️ 上一章**：[AI 模型部署](ai-model-deployment.md)
- **➡️ 下一章**：[生產環境 AI 最佳做法](../chapter-08-production/production-ai-practices.md)
- **🚀 下一章**：[第 3 章：設定](../chapter-03-configuration/configuration.md)

<strong>需要協助？</strong>加入我們的社群，交流 AZD 及 AI 部署相關支援和討論。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->