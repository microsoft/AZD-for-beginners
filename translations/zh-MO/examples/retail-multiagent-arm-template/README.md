# 零售多代理基礎架構 Scaffold

**進階架構範例 — 並非可運作的多代理應用程式.**

[課程首頁](../../README.md) ·
[第 5 章](../../docs/chapter-05-multi-agent/README.md) ·
[架構藍圖](../retail-scenario.md)

## 此部署會建立甚麼

此目錄包含 ARM 範本、參數及 Bash 部署指令碼。
並 **沒有 `azure.yaml` 或零售應用程式原始碼**.

| 資源 | 佈建後的實際狀態 |
|---|---|
| 主要 Azure OpenAI 帳戶 | `chat` 部署，使用 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard` |
| 次要 OpenAI 帳戶 (可選) | `inventory` 部署、模型 `gpt-5.4-mini` 版本 `2026-03-17`, `GlobalStandard` |
| 嵌入帳戶 (可選) | `embedding` 部署， `text-embedding-3-small` 版本 `1`, `GlobalStandard`；沒有索引管道 |
| 評分器 OpenAI 帳戶 | `grader` 部署、模型 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard`；沒有評估器 |
| AI Search | 空白服務；沒有索引或文件 |
| 儲存體 | 空白 `documents` 及 `uploads` Blob 容器 |
| Cosmos DB | 無伺服器帳戶， `chathistory` 資料庫， `conversations` 容器分割依據 `/userId`，項目 TTL 為 30 天 |
| Container Apps | 路由器和前端均在 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 連接埠 80 上執行 |
| Key Vault (可選) | 空白、已啟用 RBAC 的保存庫； <strong>沒有秘密或角色指派</strong> |
| Application Insights / Log Analytics (可選) | 資源及環境記錄收集；沒有自訂應用程式檢測、警示或儀表板 |
| Document Intelligence | S0 帳戶；沒有文件處理工作流程 |

舊版 Bing Search v7 已於 2025 年 8 月 11 日退役，且 <strong>不會佈建</strong>.
未實作替代的網頁資訊 grounding 整合。

**不包括:** 客戶/庫存代理、路由器 `/chat` API、前端聊天 UI、
搜尋結構描述或擷取指令碼、Azure Container Registry、私人端點、
受控身分、RBAC 指派、自動容錯移轉、Front Door、紅隊
掃描器、評估 CLI、驗證或 CI/CD。

ARM 成功訊息只確認資源已佈建，並不代表
應用程式功能、安全性、可用性或已準備好投入正式環境。

## 先決條件及費用

- Bash (Git Bash/Windows 上的 WSL) 及
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, 可用作 `python3`，用於唯讀模型生命週期/SKU/配額
  預先檢查。它只使用 Python 標準程式庫。
- 具備建立所有列出資源權限的訂閱。
- 檢查 **每個模型/版本/SKU 在各選定區域的可用性** 及
  訂閱的配額。預設值僅為範例，並非保證。
  請參閱 [模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 選擇一個專用資源群組，測試後可將其刪除。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

預設位置：主要 `eastus2`，次要 `westus3`，嵌入 `francecentral`;
評分器預設使用主要區域，除非提供 `graderLocation` 。
`--no-multi-region` 會略過次要和嵌入帳戶；但不會略過
評分器帳戶。

即使 Search 為空白，佈建期間仍會收費。Container 的最小複本數、
儲存體冗餘、Cosmos DB 要求/儲存體、模型 Token、Document Intelligence
呼叫及記錄擷取/儲存體均可能增加費用。 **沒有固定或經驗證的
每月總額**. 請在
[Azure 價格計算機](https://azure.microsoft.com/pricing/calculator/) 中估算確切 SKU 的費用，並
在部署前設定預算。

### 部署模式

這些設定代表資源大小， **並非正式環境或 SLA 認證**:

| 模式 | 聊天 / mini / 嵌入 / 評分器容量單位 | 路由器複本 | 前端複本 | Search 層級 | 儲存體 |
|---|---|---|---|---|---|
| 最低 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | 基本，1 個複本 | Standard_LRS |
| 標準 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | 標準，1 個複本 | Standard_ZRS |
| 進階 | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2，2 個複本 | Standard_GRS |

模型容量單位視乎模型/SKU 而定；不可將其相加並視為通用 TPM
保證。進階層不會啟用具有區域冗餘的 Container Apps：這需要
額外的網絡設計。Basic Search 支援向量搜尋，但受
服務限制約束；它本身並非與向量不相容。

`GlobalStandard` 處理作業並非限定於帳戶所在區域。若你有
資料駐留要求，請選擇受支援的區域/資料區域 SKU，並在使用前更新
部署及其相應的預先檢查。

## 🚀 快速部署

請先檢閱 `azuredeploy.json` 及 `azuredeploy.parameters.json` 。以下指令
會 **建立會產生費用的 Azure 資源**; 並非離線檢查。

在儲存庫根目錄執行：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

指令碼會使用相對於自身目錄的路徑、檢查登入/工具/參數，
拒絕部署不在其所屬區域一般供應清單內的模型/SKU，檢查
模型總容量是否符合可用配額，若資源群組
不存在則建立，驗證部署、佈建資源，並
顯示非秘密輸出。不需要亦不會執行 `jq`、資料填入、秘密擷取或
部署後的應用程式設定。

使用 `--subscription "$SUBSCRIPTION_ID"` 將目標設為某個訂閱，而不變更
共用的 Azure CLI 預設值。若要唯讀檢查模型，請執行
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
使用
`python3 -m unittest discover -s . -p "test_*.py"`.

指令碼的預設命令列值會覆寫參數
檔案中的對應值。請編輯參數檔案以設定次要/及第三
區域等設定；若需要任意參數覆寫，請使用直接 CLI 部署：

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

佈建可能需時 15–45 分鐘或更久，亦可能因區域配額或
模型生命週期限制而失敗。請勿盲目重試：先查看失敗的作業。

## 設定選項

| 參數 | 範本中的預設值 | 含義 |
|---|---|---|
| `projectName` | 必需 (`retail` 在參數檔案中) | 3–10 個小寫字母/數字 |
| `location` | 資源群組位置 | 主要區域 (`eastus2` 在參數檔案中) |
| `secondaryLocation` | `westus3` | Mini 模型帳戶區域 |
| `tertiaryLocation` | `francecentral` | 嵌入帳戶區域 |
| `graderLocation` | 主要區域 | 獨立評分器帳戶區域 |
| `environmentName` | `dev` | `dev`, `staging`，或 `prod`；僅限名稱，並非強化安全性的切換設定 |
| `deploymentMode` | `standard` | SKU/容量選擇 |
| `enableMultiRegion` | `true` | 新增次要及嵌入帳戶 |
| `enableMonitoring` | `true` | 新增 Insights/工作區及環境記錄收集 |
| `enableSecurity` | `true` | 只建立空白且已啟用 RBAC 的保存庫 |

容易引起誤解的 `openAiApiVersion` 參數已移除：資料平面 API 版本
不會控制 ARM 資源版本或模型版本。模型名稱/與版本配對
位於 `variables.modelDeployments`；請一併檢查部署 SKU。

## 驗證佈建

使用指令碼輸出中的部署名稱，或 `az deployment group list`.
若使用上述直接部署：

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

預期：部署狀態為 `Succeeded`。若失敗，請檢查作業錯誤
詳細資料。僅靠資源清單輸出並不能可靠地檢查佈建狀態。

測試佔位 <strong>根</strong>, 而非不存在的代理端點：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

預期：HTTP 200 hello-world 頁面， <strong>而非聊天回應</strong>. HTTP 錯誤並
不算成功驗證。

若要以 <strong>純合成輸入</strong> (可收費),
測試全部四個模型部署，請使用無密碼 smoke checker。已登入身分需要具備推論
角色，例如 **Cognitive Services OpenAI User**, 並限定於新帳戶或
其專用群組。僅有管理平面權限並不會授予模型
推論權限。範本不會為你指派此角色。

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

在 <strong>多區域</strong> 部署後，從此範例目錄執行。
單區域快速入門會刻意略過庫存和嵌入，因此
無法通過這項四部署檢查。設定 `SUBSCRIPTION_ID` 及 `RG` 並妥善保密；
請勿提交其值或部署輸出。

預期：聊天、/庫存、/評分器檢查均完成，Token 使用量為正數，且
有兩個有限且非零、維度為 1,536 的嵌入向量。庫存檢查會使用
虛構產品並驗證其 SKU。檢查器使用短效 Entra
Token 並將其保留在記憶體中，絕不擷取 API 金鑰、拒絕重新導向，且不會
輸出端點、資源識別碼、模型文字或嵌入值。

回應要求會設定 `store: false`；這不會停用 Azure 適用的
服務記錄或濫用監控政策。Azure 會收到合成測試
要求，而且 `GlobalStandard` 處理作業可能在帳戶所在區域以外進行。
推理 Token 會計入輸出上限；回應不完整即屬
檢查失敗，並非僅 HTTP 測試成功。這些是部署 smoke test，
並非已實作代理、庫存整合、擷取管道
或跨區域容錯移轉的證明。

## 🔧 部署後：後續步驟

這是 <strong>開發待辦事項</strong>, 而非已完成的練習：

1. 實作經驗證的客戶/庫存代理及路由器合約。
2. 實作前端並驗證其設定。
3. 建立並填入搜尋索引，並建立維度/設定檔，以符合你的
   嵌入模型，並處理文件失敗及更新。
4. 建立登錄並設定映像檔提取身分/權限。
5. 建置並推送實際映像檔。測試前請變更 Container App 輸入連接埠及探測設定，
   使其符合映像檔；此處的連接埠 80 屬於佔位項目。
6. 設定秘密或受控身分，以及範圍受限的資料平面角色。請勿
   參照虛構的秘密名稱：此範本不會建立任何應用程式秘密。
7. 為應用程式設定檢測、配置警示、測試故障/復原，並使用具代表性的真實資料及人工審核
   評估結果。

請參閱 [架構藍圖](../retail-scenario.md) 了解設計範圍。

## 疑難排解及安全性界線

- **模型無法使用:** 一併更新模型/版本/SKU 及區域。指令碼會
  在無法確認生命週期、SKU 或配額時，於建立資源前停止。
  直接 `az deployment` 命令會略過指令碼的模型預先檢查。
- **Search 區域容量:** `InsufficientResourcesAvailable` 即使在
  ARM 驗證成功後仍可能不足。請檢查失敗的部署作業；模型
  配額檢查不會預留 Search 容量。請使用已核准的受支援區域，
  或只在容量變更後重試，並移除部分建立的測試資源。
- **監控已停用:** 環境記錄目的地是 `none`，並非
  無效的空白 Log Analytics 設定。
- **只有佔位項目:** `/chat`，代理評估及檔案擷取均不存在。
- **網絡/身分:** 已啟用公用端點及本機驗證。
  單是啟用 Key Vault RBAC 並不會建立角色指派或身分。
- **正式環境:** 請新增驗證、範圍受限的身分、秘密管理、
  適當的私人網絡、可用性設計及營運測試。
  多區域模型帳戶本身並不提供容錯移轉。

## 清理

此處沒有 AZD 專案； `azd down` 並非清理命令。
確認群組只包含你的學習資源後：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

預期刪除完成後： `false`。Key Vault 及 Cognitive Services
已軟刪除的資源可能會保留名稱；清除資源需要適當權限。
請在 Cost Management 檢查延遲顯示的使用費用。

[回報問題](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->