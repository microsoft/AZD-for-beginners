# 零售多代理基礎設施架構

**進階架構範例 — 並非可運作的多代理應用程式。**

[課程主頁](../../README.md) ·
[第五章](../../docs/chapter-05-multi-agent/README.md) ·
[架構藍圖](../retail-scenario.md)

## 本部署內容

此目錄包含一個 ARM 模板、參數，以及一個 Bash 部署腳本。
並<strong>無 `azure.yaml` 或零售應用程式原始碼</strong>。

| 資源 | 佈署完成後的實際狀態 |
|---|---|
| 主要 Azure OpenAI 帳戶 | `gpt-4.1-chat` 部署使用 `gpt-4.1` 版本 `2025-04-14`，`GlobalStandard` |
| 次要 OpenAI 帳戶 (可選) | `gpt-4.1-mini-inventory`, 模型 `gpt-4.1-mini` 版本 `2025-04-14`, `GlobalStandard` |
| 嵌入式帳戶 (可選) | `text-embedding-ada-002` 版本 `2`, `Standard`；無索引流程 |
| 評分員 OpenAI 帳戶 | `gpt-4.1-grader`, 模型 `gpt-4.1` 版本 `2025-04-14`, `GlobalStandard`；無評估器 |
| AI 搜尋 | 空服務；無索引或文件 |
| 儲存空間 | 空 `documents` 和 `uploads` blob 容器 |
| Cosmos DB | 無伺服器帳戶，`chathistory` 資料庫，由 `conversations` 容器分割分區於 `/userId`，30 天項目 TTL |
| 容器應用 | 路由器和前端均在 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 上於埠 80 執行 |
| Key Vault (可選) | 空 RBAC 啟用保管庫；<strong>無秘密或角色分配</strong> |
| Application Insights / Log Analytics (可選) | 資源和環境日誌收集；無自定義應用程序儀表、警報或儀表板 |
| 文件智能 | S0 帳戶；無文件處理工作流程 |

Legacy Bing Search v7 已於 2025 年 8 月 11 日退役，且<strong>未配置</strong>。
未實作替代的網頁基礎整合。

**不包括：** 客戶/庫存代理、路由器 `/chat` API、前端聊天介面、
搜索結構或擷取腳本、Azure 容器註冊表、私有端點、
管理身分、RBAC 指派、自動故障轉移、Front Door、紅隊
掃描器、評估 CLI、認證或 CI/CD。

ARM 成功訊息僅確認資源建立。它不保證
應用功能、安全性、可用性或生產準備度。

## 前置條件與成本

- Bash (Windows 上的 Git Bash/WSL) 及
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)。
- 具有建立所有列出資源許可權的訂閱。
- 檢查 **每個所選區域內的模型/版本/SKU 可用性** 及
  您訂閱的配額。預設值僅為範例，非保證。
  請參閱 [模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)。
- 選擇一個測試後可刪除的專用資源群組。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

預設地點：主要 `eastus2`，次要 `westus2`，嵌入 `francecentral`；
分級器預設使用主要區域，除非提供 `graderLocation`。
`--no-multi-region` 會跳過次要和嵌入帳戶，但不會跳過
分級器帳戶。

搜索即使為空，也會在配置期間收費。容器最少副本數、
儲存冗餘、Cosmos DB 請求/儲存、模型代幣、文件智能
調用，以及日誌攝取/存儲可增加費用。沒有 **固定或驗證的
每月總費用**。請在
[Azure 價格計算器](https://azure.microsoft.com/pricing/calculator/) 預估精確 SKU，
並在部署前設定預算。

### 部署模式

這些設定是資源大小，**非生產或 SLA 認證**：

| 模式 | 聊天 / 迷你 / 嵌入 / 評分容量單位 | 路由器複本數 | 前端複本數 | 搜索層 | 儲存 |
|---|---|---|---|---|---|
| 最小化 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | 基本，1 複本 | Standard_LRS |
| 標準 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | 標準，1 複本 | Standard_ZRS |
| 高級 | 40 / 30 / 60 / 30 | 1–10 | 1–5 | 標準2，2 複本 | Standard_GRS |

模型容量單位是基於模型/SKU 專屬；請勿將它們相加作為通用的 TPM 保證。
高級不啟用區域冗餘的 Container Apps：這需要額外的網絡設計。基本搜索支持向量搜索，但受限於
服務限制；它本身並不與向量不兼容。


## 🚀 快速部署

請先查看 `azuredeploy.json` 和 `azuredeploy.parameters.json`。以下命令
**會建立可計費的 Azure 資源**；它們不是離線檢查。

從存儲庫根目錄開始：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

此腳本使用相對於自身目錄的路徑，檢查登入/工具/參數，
如果資源組不存在則建立，驗證部署，進行配置，並
顯示非機密輸出。不需要也不會執行 `jq`、資料填充、密鑰檢索或
部署後的應用設定。

腳本的預設命令列值會覆寫參數檔中的相應值。調整參數檔以設定如次要/第三區域；
若需任意參數覆寫，請直接使用 CLI 部署：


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

配置可能需要15到45分鐘或更久，且可能因區域配額或模型生命週期限制而失敗。請勿盲目重試：請先閱讀失敗的操作資訊。


## 配置選項

| 參數 | 範本中的預設值 | 意義 |
|---|---|---|
| `projectName` | 必須 (`retail` 在參數檔案中) | 3–10 個小寫字母/數字 |
| `location` | 資源群組位置 | 主要區域 (`eastus2` 在參數檔案中) |
| `secondaryLocation` | `westus2` | Mini 模型帳戶區域 |
| `tertiaryLocation` | `francecentral` | Embeddings 帳戶區域 |
| `graderLocation` | 主要區域 | 獨立分級者帳戶區域 |
| `environmentName` | `dev` | `dev`、`staging` 或 `prod`；僅名稱，不是加固切換 |
| `deploymentMode` | `standard` | SKU/容量選擇 |
| `enableMultiRegion` | `true` | 加入次要與 embeddings 帳戶 |
| `enableMonitoring` | `true` | 加入 Insights/工作區與環境日誌收集 |
| `enableSecurity` | `true` | 僅建立啟用 RBAC 的空保險庫 |

模糊不清的 `openAiApiVersion` 參數已移除：資料平面 API 版本
不會控制 ARM 資源版本或模型版本。模型名稱/版本組合
位於 `variables.modelDeployments`；與部署 SKU 一起檢查。

## 驗證佈署

使用腳本輸出或 `az deployment group list` 中的部署名稱。
對於上述直接部署：

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

預期：部署狀態為 `Succeeded`。若失敗，檢查操作錯誤詳情。
單靠資源清單輸出無法可靠檢查佈署狀態。

測試佔位符 **root**，而非不存在的代理端點：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

預期：HTTP 200 hello-world 頁面，<strong>而非聊天回應</strong>。HTTP 錯誤不算成功驗證。


若要測試實際的主要模型推論（計費項目）：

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

預期：帶有 `choices` 和 `usage` 的 JSON。部署名稱是
`gpt-4.1-chat`，而不是底層模型名稱 `gpt-4.1`。

## 🔧 部署後：下一步

這是<strong>開發待辦清單</strong>，而非完成的示範：

1. 實作已驗證的客戶／庫存代理和路由合約。
2. 實作前端並驗證其配置。
3. 建立並填充與您的
   嵌入模型相符的維度／檔案配置的搜尋索引，處理文件故障和更新。
4. 建立註冊表並配置映像拉取的身份/權限。
5. 建立並推送真實映像。在測試前更改容器應用入口端口和探針以
   匹配這些映像；此處端口 80 屬於預留位。
6. 配置祕密或管理身份及範圍限定的數據平面角色。不要
   參考虛構的秘密名稱：此範本不會建立任何應用程式秘密。
7. 對應用程式裝置儀器，配置警示，測試失敗/復原，並以代表性的實地真實資料和人工審核評估
   結果。

請參閱設計邊界的[架構藍圖](../retail-scenario.md)。

## 疑難排解及安全邊界

- <strong>模型不可用：</strong>請驗證模型/版本/SKU、區域及訂閱額度；
  腳本不會預先檢查模型型錄。
- **監控已停用：** 環境日誌目的地為 `none`，而非
  無效的空白 Log Analytics 配置。
- **僅為佔位符：** `/chat`、代理評估及文件攝取不存在。
- **網路/身份識別：** 已啟用公共端點及本地身份驗證。
  僅啟用 Key Vault RBAC 不會產生角色分配或身份。
- **生產環境：** 需視情況新增身份驗證、範圍限定身份、祕密管理、
  私有網絡、可用性設計及操作測試。
  單純多區域模型帳戶並不提供故障轉移。

## 清除

這裡沒有 AZD 專案；`azd down` 並非清除指令。
確認群組僅包含您的學習資源後：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

刪除完成後預期看到：`false`。Key Vault 與 Cognitive Services
軟刪除的資源可能保留名稱；清除需相應權限。
請檢查成本管理是否有延遲使用費用。

[回報問題](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->