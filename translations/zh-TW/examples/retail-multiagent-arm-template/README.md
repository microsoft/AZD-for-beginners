# 零售多代理基礎架構範本

**進階架構範例 — 不是可運作的多代理應用程式.**

[課程首頁](../../README.md) ·
[第 5 章](../../docs/chapter-05-multi-agent/README.md) ·
[架構藍圖](../retail-scenario.md)

## 此範本會部署的資源

此目錄包含 ARM 範本、參數和 Bash 部署指令碼。
此範例中 **沒有 `azure.yaml` ，也沒有零售應用程式原始碼**.

| 資源 | 佈建後的實際狀態 |
|---|---|
| 主要 Azure OpenAI 帳戶 | `gpt-4.1-chat` 部署，使用 `gpt-4.1` 版本 `2025-04-14`, `GlobalStandard` |
| 次要 OpenAI 帳戶 (選用) | `gpt-4.1-mini-inventory`，模型 `gpt-4.1-mini` 版本 `2025-04-14`, `GlobalStandard` |
| 嵌入模型帳戶 (選用) | `text-embedding-ada-002` 版本 `2`, `Standard`；沒有索引管線 |
| 評分器 OpenAI 帳戶 | `gpt-4.1-grader`，模型 `gpt-4.1` 版本 `2025-04-14`, `GlobalStandard`；沒有評估器 |
| AI Search | 空白服務；沒有索引或文件 |
| 儲存體 | 空白 `documents` 和 `uploads` Blob 容器 |
| Cosmos DB | 無伺服器帳戶、 `chathistory` 資料庫、 `conversations` 容器，分割區索引鍵為 `/userId`，項目 TTL 為 30 天 |
| Container Apps | 路由器和前端都會執行 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 於連接埠 80 |
| Key Vault (選用) | 空白且已啟用 RBAC 的保存庫； <strong>沒有秘密或角色指派</strong> |
| Application Insights / Log Analytics (選用) | 資源和環境記錄收集；沒有自訂應用程式檢測、警示或儀表板 |
| Document Intelligence | S0 帳戶；沒有文件處理工作流程 |

舊版 Bing Search v7 已於 2025 年 8 月 11 日停止服務，且 <strong>不會佈建</strong>.
未實作替代的網頁資訊整合。

**未包含:** 客戶/庫存代理程式、路由器 `/chat` API、前端聊天 UI、
搜尋結構描述或擷取指令碼、Azure Container Registry、私人端點、
受控識別、RBAC 指派、自動容錯移轉、Front Door、紅隊
掃描器、評估 CLI、驗證或 CI/CD。

ARM 成功訊息只代表資源已佈建，並不代表已確認
應用程式功能、安全性、可用性或正式環境就緒狀態。

## 先決條件與費用

- Bash (Windows 上的 Git Bash/WSL) 以及
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- 具備建立所有列出資源權限的訂用帳戶。
- 請檢查所選區域中 **每個模型/版本/SKU 的可用性，以及** 訂用帳戶的
  配額。預設值僅供參考，不保證一定可用。
  請參閱 [模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 請選擇專用的資源群組，並在測試後將其刪除。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

預設區域：主要區域 `eastus2`、次要區域 `westus2`、嵌入模型區域 `francecentral`;
評分器預設使用主要區域，除非有提供 `graderLocation` 。
`--no-multi-region` 會略過次要和嵌入模型帳戶；不會略過
評分器帳戶。

即使搜尋服務是空的，佈建期間仍會產生費用。Container Apps 最低複本數、
儲存體備援、Cosmos DB 要求/儲存體、模型權杖、Document Intelligence
呼叫，以及記錄擷取/儲存體都可能增加費用。沒有 **固定或經驗證的
每月總費用**. 請使用
[Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/) 估算確切 SKU 費用，並
在部署前設定預算。

### 部署模式

這些設定是資源大小， **不是正式環境或 SLA 認證**:

| 模式 | 聊天 / mini / 嵌入模型 / 評分器容量單位 | 路由器複本數 | 前端複本數 | Search 層級 | 儲存體 |
|---|---|---|---|---|---|
| 最小 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic，1 個複本 | Standard_LRS |
| 標準 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard，1 個複本 | Standard_ZRS |
| 進階 | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2，2 個複本 | Standard_GRS |

模型容量單位依模型/SKU 而異；不可將其加總視為通用的 TPM
保證。進階層級不會啟用具區域備援的 Container Apps；這需要
額外的網路設計。Basic Search 支援向量搜尋，但須遵守
服務限制；並非先天就不相容於向量搜尋。

## 🚀 快速部署

請先檢閱 `azuredeploy.json` 和 `azuredeploy.parameters.json` 。以下指令
會 **建立會產生費用的 Azure 資源；**; 並非離線檢查。

請在存放庫根目錄執行：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

指令碼會使用相對於自身目錄的路徑，並檢查登入狀態、/工具、/引數，
在資源群組不存在時建立它、驗證部署、佈建資源，並
顯示非機密的輸出。無須也不會執行 `jq`、資料填入、秘密擷取，或
部署後的應用程式設定。

指令碼的預設命令列值會覆寫參數檔中的對應值。次要
區域等設定，請編輯參數檔；若要設定其他/區域
參數，請直接使用 CLI 部署：

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

佈建可能需要 15–45 分鐘或更久，也可能因區域配額或
模型生命週期限制而失敗。請勿盲目重試：先查看失敗的作業。

## 設定選項

| 參數 | 範本預設值 | 說明 |
|---|---|---|
| `projectName` | 必要 (`retail` 於參數檔中) | 3–10 個小寫字母/數字 |
| `location` | 資源群組位置 | 主要區域 (`eastus2` 於參數檔中) |
| `secondaryLocation` | `westus2` | Mini 模型帳戶區域 |
| `tertiaryLocation` | `francecentral` | 嵌入模型帳戶區域 |
| `graderLocation` | 主要區域 | 獨立評分器帳戶區域 |
| `environmentName` | `dev` | `dev`, `staging`，或 `prod`；僅限名稱，並非安全性強化開關 |
| `deploymentMode` | `standard` | SKU/容量選擇 |
| `enableMultiRegion` | `true` | 新增次要和嵌入模型帳戶 |
| `enableMonitoring` | `true` | 新增 Insights/工作區和環境記錄收集 |
| `enableSecurity` | `true` | 僅建立空白且已啟用 RBAC 的保存庫 |

容易造成誤解的 `openAiApiVersion` 參數已移除：資料平面 API 版本
不會控制 ARM 資源版本或模型版本。模型名稱/與版本的配對
位於 `variables.modelDeployments`；請一併檢查它們與部署 SKU 是否相符。

## 驗證佈建狀態

請使用指令碼輸出中的部署名稱，或 `az deployment group list`.
若使用上方的直接部署方式：

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

預期狀態：部署狀態為 `Succeeded`。若發生失敗，請檢查作業錯誤
詳細資料。僅查看資源清單輸出，無法可靠地確認佈建狀態。

測試佔位 **根路徑，**, 而不是不存在的代理程式端點：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

預期會顯示 HTTP 200 的 hello-world 頁面， <strong>而不是聊天回應</strong>. HTTP 錯誤
不算驗證成功。

若要測試實際的主要模型推論 (（會產生費用）：):

```bash
OPENAI_ENDPOINT=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.openAiEndpointPrimary.value -o tsv)
OPENAI_NAME=$(az cognitiveservices account list -g "$RG" \
  --query "[?kind=='OpenAI' && contains(name, '-openai-primary-')].name | [0]" -o tsv)
OPENAI_KEY=$(az cognitiveservices account keys list -g "$RG" -n "$OPENAI_NAME" \
  --query key1 -o tsv)
curl --fail-with-body \
  "${OPENAI_ENDPOINT%/}/openai/deployments/gpt-4.1-chat/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" -H "api-key: $OPENAI_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello"}],"max_tokens":20}'
unset OPENAI_KEY
```

預期會收到包含 `choices` 和 `usage`的 JSON。部署名稱是
`gpt-4.1-chat`，不是底層模型名稱 `gpt-4.1`.

## 🔧 部署後：後續步驟

這是一份 **開發待辦事項清單，**, 不是已完成的練習：

1. 實作經過驗證的客戶/庫存代理程式和路由器合約。
2. 實作前端並驗證其設定。
3. 建立並填入搜尋索引，並設定維度/設定檔以符合您的
   嵌入模型，並處理文件失敗和更新。
4. 建立登錄，並設定映像檔提取識別/權限。
5. 建置並推送實際映像檔。測試前，請調整 Container App 的輸入連接埠和探查設定，
   使其符合映像檔；此處的連接埠 80 屬於佔位資源。
6. 設定秘密或受控識別，以及範圍限定的資料平面角色。請勿
   參照不存在的秘密名稱：此範本不會建立任何應用程式秘密。
7. 為應用程式設定檢測、設定警示、測試失敗/復原，並使用具代表性的真值資料和人工審查來評估
   結果。

設計界線請參閱 [架構藍圖](../retail-scenario.md) 。

## 疑難排解與安全性界線

- **模型無法使用:** 請確認模型/版本、/SKU、區域和訂用帳戶配額；
  指令碼不會預先檢查模型目錄。
- **已停用監視:** 環境記錄目的地為 `none`，並非
  無效的空白 Log Analytics 設定。
- **僅有佔位資源:** `/chat`；代理程式評估和檔案擷取功能尚未實作。
- **網路/與識別:** 已啟用公用端點和本機驗證。
  僅啟用 Key Vault RBAC，不會建立角色指派或識別。
- **正式環境:** 請新增驗證、範圍限定的識別、秘密管理、
  視情況使用私人網路、可用性設計和操作測試。
  僅有多區域模型帳戶並不代表具備容錯移轉能力。

## 清除

此處沒有 AZD 專案； `azd down` 不是清除指令。
確認資源群組中只有您用於學習的資源後：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

刪除完成後的預期狀態： `false`。Key Vault 和 Cognitive Services
已軟刪除的資源可能會保留名稱；清除資源需要適當權限。
請在 Cost Management 中檢查延遲入帳的使用費用。

[回報問題](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->