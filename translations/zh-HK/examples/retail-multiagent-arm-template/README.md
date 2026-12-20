# 零售多代理基建腳手架

**進階架構範例 — 並非一個運作中的多代理應用程式。**

[課程首頁](../../README.md) ·
[第五章](../../docs/chapter-05-multi-agent/README.md) ·
[架構藍圖](../retail-scenario.md)

## 部署內容

此目錄包含 ARM 範本、參數與 Bash 部署腳本。
不包含 **`azure.yaml` 或零售應用程式原始碼**。

| 資源 | 佈建後的實際狀態 |
|---|---|
| 主要 Azure OpenAI 帳戶 | `chat` 部署使用 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard` |
| 次要 OpenAI 帳戶 (選用) | `inventory` 部署、模型 `gpt-5.4-mini` 版本 `2026-03-17`, `GlobalStandard` |
| 嵌入帳戶 (選用) | `embedding` 部署、 `text-embedding-3-small` 版本 `1`, `GlobalStandard`；沒有索引管道 |
| 評分器 OpenAI 帳戶 | `grader` 部署、模型 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard`；沒有評估器 |
| AI Search | 空白服務；沒有索引或文件 |
| 儲存體 | 空白 `documents` 和 `uploads` Blob 容器 |
| Cosmos DB | 無伺服器帳戶、 `chathistory` 資料庫、 `conversations` 按以下項目分割的容器 `/userId`，項目 TTL 為 30 天 |
| Container Apps | 路由器和前端均執行 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 於連接埠 80 |
| Key Vault (選用) | 空白且已啟用 RBAC 的保管庫； <strong>沒有秘密或角色指派</strong> |
| Application Insights / Log Analytics (選用) | 資源及環境記錄收集；沒有自訂應用程式檢測、警示或儀表板 |
| Document Intelligence | S0 帳戶；沒有文件處理工作流程 |

傳統 Bing 搜尋 v7 已於 2025 年 8 月 11 日退役，且 <strong>未啟用</strong>。
未實施替代的網絡依據整合。

**不包括：** 客戶/庫存代理、路由器 `/chat` API、前端聊天介面、
搜尋架構或擷取腳本、Azure Container Registry、私有端點、
託管身份、RBAC 指派、自動故障轉移、Front Door、紅隊
掃描器、評估 CLI、身份驗證，或 CI/CD。

ARM 成功訊息僅確認資源佈建成功。它不保證
應用程式功能、安全性、可用性，或生產準備狀態。

## 先決條件與費用

- Bash (Git Bash/Windows 上的 WSL) 及
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, 可用作 `python3`，用於唯讀模型生命週期/SKU/配額
  預檢。只使用 Python 標準程式庫。
- 具備建立所有列出資源權限的訂用帳戶。
- 檢查以下項目的可用性： **每個模型/版本/SKU（於每個所選區域）** 以及
  你訂用帳戶的配額。預設值僅供參考，並非保證。
  請參閱 [模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 選擇一個專用資源群組，並確保測試後可將其刪除。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

預設位置：主要區域 `eastus2`、次要區域 `westus3`、嵌入向量 `francecentral`;
評分器預設使用主要區域，除非 `graderLocation` 有提供。
`--no-multi-region` 會略過次要和嵌入向量帳戶；但不會略過
評分器帳戶。

搜尋在佈建時即開始收費，即使空置。容器最小副本數、
儲存冗餘、Cosmos DB 請求／儲存、模型代幣、文件智慧
呼叫和日誌接收／儲存都可能產生費用。**無固定或驗證的
每月總額**。請在
[Azure 定價計算器](https://azure.microsoft.com/pricing/calculator/) 精確估算 SKU，
並在部署前設定預算。

### 部署模式

這些設定為資源大小，**非生產或 SLA 認證**：

| 模式 | 聊天 / 迷你 / 嵌入 / 分級器 容量單位 | 路由器副本數 | 前端副本數 | 搜尋層級 | 儲存 |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 副本 | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 副本 | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 副本 | Standard_GRS |

模型容量單位是模型/SKU 專用；不要將它們加總作為通用的 TPM
保證。Premium 不支援區域冗餘 Container Apps：這需要
額外的網絡設計。Basic 搜索支援向量搜索，但受
服務限制；它本身並不與向量不相容。

`GlobalStandard` 處理程序並不限於帳戶所在的區域。如果你有
資料駐留要求，請選取受支援的區域/資料區域 SKU，並更新
部署及其相應的預檢查，然後才使用。

## 🚀 快速部署

請先閱讀 `azuredeploy.json` 和 `azuredeploy.parameters.json`。以下命令
**會建立可計費的 Azure 資源**；它們不是離線檢查。

從存儲庫根目錄：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

腳本使用相對於自身目錄的路徑，並檢查登入/工具/參數，
拒絕未列為其區域/SKU 一般供應項目的模型，並檢查
模型總容量是否符合可用配額，若
不存在，便驗證部署、進行佈建，並
顯示非機密輸出。沒有任何 `jq`、資料填入、秘密資料擷取或
部署後的應用程式設定是必須或會執行的。

使用 `--subscription "$SUBSCRIPTION_ID"` 以指定訂用帳戶為目標，而不變更
共用的 Azure CLI 預設值。若要進行唯讀模型檢查，請執行
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
執行其離線回歸測試時，請使用
`python3 -m unittest discover -s . -p "test_*.py"`.

腳本的預設命令列值會覆寫參數檔中相對應的值。修改參數檔以設定次要/第三區域；
如果需要任意參數覆寫，請使用直接 CLI 部署：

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

配置可能需要 15 至 45 分鐘甚至更長時間，並可能因區域配額或
模型生命週期限制而失敗。請勿盲目重試：請先閱讀失敗的操作。

## 配置選項

| 參數 | 範本中的預設值 | 含義 |
|---|---|---|
| `projectName` | 必填 (`retail` 在參數檔案中) | 3–10 個小寫英文字母/位數 |
| `location` | 資源群組位置 | 主要區域 (`eastus2` 在參數檔案中) |
| `secondaryLocation` | `westus3` | 迷你模型帳戶區域 |
| `tertiaryLocation` | `francecentral` | 嵌入向量帳戶區域 |
| `graderLocation` | 主要區域 | 獨立評估器帳戶區域 |
| `environmentName` | `dev` | `dev`, `staging`，或 `prod`；只限名稱，不是強化安全設定開關 |
| `deploymentMode` | `standard` | SKU/容量選項 |
| `enableMultiRegion` | `true` | 新增次要帳戶及嵌入向量帳戶 |
| `enableMonitoring` | `true` | 新增 Insights/工作區及環境記錄收集 |
| `enableSecurity` | `true` | 只建立空白且啟用 RBAC 的保管庫 |

被誤導的 `openAiApiVersion` 參數已移除：資料平面 API 版本
不會控制 ARM 資源版本或模型版本。模型名稱/版本組合
位於 `variables.modelDeployments`；請與部署的 SKU 一併檢查。

## 驗證部署

使用腳本輸出或 `az deployment group list` 中的部署名稱。
針對上述直接部署：

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

預期：部署狀態為 `Succeeded`。若失敗，請檢查操作錯誤
詳細資訊。僅依資源清單輸出並非可靠的部署狀態檢查。

測試佔位符 **root**，而非不存在的代理端點：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

預期：HTTP 200 hello-world 頁面，<strong>非聊天回應</strong>。HTTP 錯誤
不算成功驗證。

要測試全部四個模型部署並使用 <strong>純合成輸入</strong> (會產生費用),
請使用無密碼 smoke checker。已登入的身分需要具備推論
角色，例如 **Cognitive Services OpenAI User**, 並將範圍設定為新帳戶或
其專屬群組。單靠管理平面權限並不會授予模型
推論權限。範本不會代你指派該角色。

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

在此範例目錄中，完成 <strong>多區域</strong> 部署後執行。
單一區域快速入門刻意略過清單和嵌入，因此
無法通過這項四次部署檢查。請私下設定 `SUBSCRIPTION_ID` 及 `RG` ；
請勿提交它們的值或部署輸出。

預期：已完成的聊天/庫存/評分器會檢查 token 用量為正數，以及
兩個有限、非零、維度為 1,536 的嵌入向量。庫存檢查會使用
一個虛構產品，並驗證其 SKU。檢查器會在記憶體中使用短效 Entra
權杖，不會擷取 API 金鑰、會拒絕重新導向，亦不會
輸出端點、資源識別碼、模型文字或嵌入值。

Responses 請求設定 `store: false`；這不會停用 Azure 適用的
服務記錄或濫用監察政策。Azure 會接收合成測試
請求，而 `GlobalStandard` 處理作業可能會在帳戶區域以外進行。
推理 token 會計入輸出上限；未完成的回應屬於
失敗檢查，而非成功的純 HTTP 測試。這些是部署冒煙測試，
並非已實作代理程式、庫存整合、檢索管線的證據，
或跨區域容錯移轉。

## 🔧 部署後：後續步驟

這是 <strong>開發待辦事項</strong>，而非完成的練習：

1. 實作已認證的客戶/庫存代理及路由合約。
2. 實作前端並驗證其配置。
3. 建立並填充與您的
   嵌入模型維度/輪廓相符的搜索索引，並處理文件失敗及更新。
4. 建立註冊中心並配置映像拉取身份/權限。
5. 建構並推送實際映像。在測試前，變更容器應用入口端口及探針以
   配合這些映像；此處的 80 端口屬於佔位符。
6. 配置密鑰或受管身份以及範圍限定的資料平面角色。切勿
   參考虛構的密鑰名稱：此範本未產生應用密鑰。
7. 設置應用監控、配置警報、測試故障/恢復，並以代表性實際資料與人工審核
   評估結果。

請參閱 [架構藍圖](../retail-scenario.md) 了解設計範圍。

## 疑難排解與安全範圍

- **模型不可用:** 更新模型/版本/SKU 和區域一併更新。指令碼
  如果無法確認生命週期、SKU 或配額，指令碼會在建立資源前停止。
  直接 `az deployment` 指令會繞過指令碼的模型預檢。
- **搜尋服務區域容量問題:** `InsufficientResourcesAvailable` 仍可能發生，即使
  ARM 驗證成功後。請檢查失敗的部署作業；模型
  配額檢查不會預留搜尋服務容量。請使用已核准且受支援的區域
  或只在容量有所變動後重試，並移除部分建立的測試資源。
- **已停用監察:** 環境中的記錄目的地是 `none`，而不是
  無效的空白 Log Analytics 設定。
- **只有佔位符:** `/chat`、代理程式評估及檔案擷取功能並不存在。
- **網絡/身份識別:** 已啟用公用端點及本機驗證。
  單是啟用 Key Vault RBAC，並不會建立角色指派或身份識別。
- **生產環境:** 加入驗證、範圍限定的身份識別、秘密管理、
  適當時採用私人網絡、可用性設計及操作測試。
  多區域模型帳戶本身並不能提供容錯移轉。

## 清理

這裡沒有 AZD 專案；`azd down` 不是清理指令。
確認該群組只包含您的學習資源後：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

刪除完成後預期看到：`false`。Key Vault 和認知服務
軟刪除的資源可能保留名稱；清除需要適當權限。
檢查成本管理以因應延遲的使用費用。

[回報問題](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[容器應用程式](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->