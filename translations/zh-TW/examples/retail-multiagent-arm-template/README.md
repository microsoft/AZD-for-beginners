# 零售多代理基礎架構樣板

**進階架構範例 — 並非可運作的多代理應用程式.**

[課程首頁](../../README.md) ·
[第 5 章](../../docs/chapter-05-multi-agent/README.md) ·
[架構藍圖](../retail-scenario.md)

## 此部署會佈建的項目

此目錄包含 ARM 範本、參數和 Bash 部署指令碼。
並沒有 **任何 `azure.yaml` 或零售應用程式原始碼**.

| 資源 | 佈建後的實際狀態 |
|---|---|
| 主要 Azure OpenAI 帳戶 | `chat` 使用 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard` |
| 次要 OpenAI 帳戶 (選用) | `inventory` 部署、模型 `gpt-5.4-mini` 版本 `2026-03-17`, `GlobalStandard` |
| 嵌入模型帳戶 (選用) | `embedding` 部署、 `text-embedding-3-small` 版本 `1`, `GlobalStandard`；沒有索引管線 |
| 評分器 OpenAI 帳戶 | `grader` 部署、模型 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard`；沒有評估器 |
| AI Search | 空白服務；沒有索引或文件 |
| 儲存體 | 空白 `documents` 和 `uploads` Blob 容器 |
| Cosmos DB | 無伺服器帳戶、 `chathistory` 資料庫、 `conversations` 依據 `/userId`分割的容器，項目存留時間為 30 天 |
| Container Apps | 路由器和前端都在 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 連接埠 80 上執行 |
| Key Vault (選用) | 空白且已啟用 RBAC 的保存庫； <strong>沒有祕密或角色指派</strong> |
| Application Insights / Log Analytics (選用) | 資源與環境記錄收集；沒有自訂應用程式檢測、警示或儀表板 |
| Document Intelligence | S0 帳戶；沒有文件處理工作流程 |

舊版 Bing Search v7 已於 2025 年 8 月 11 日退役，且 <strong>不會佈建</strong>.
未實作替代的網頁資訊 grounding 整合。

**未包含:** 客戶/庫存代理程式、路由器 `/chat` API、前端聊天介面、
搜尋結構描述或擷取指令碼、Azure Container Registry、私人端點、
受控識別、RBAC 指派、自動容錯移轉、Front Door、紅隊
掃描器、評估 CLI、驗證或 CI/CD。

ARM 成功訊息只表示資源已佈建。它不代表已認證
應用程式功能、安全性、可用性或正式環境就緒程度。

## 先決條件與成本

- Bash (Windows 上的 Git Bash/WSL) 以及
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, 可做為 `python3`，用於唯讀模型生命週期/SKU/配額
  預檢。它僅使用 Python 標準程式庫。
- 具備建立所有列出資源權限的訂用帳戶。
- 檢查 **各模型/版本/SKU 在各所選區域中的可用性** 以及
  訂用帳戶的配額。預設值僅供參考，並非保證。
  請參閱 [模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 選擇專用資源群組，測試後即可刪除。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

預設位置：主要 `eastus2`、次要 `westus3`、嵌入模型 `francecentral`;
評分器預設使用主要區域，除非提供 `graderLocation` 。
`--no-multi-region` 會略過次要和嵌入模型帳戶；但不會略過
評分器帳戶。

即使 Search 服務是空的，佈建期間仍會產生費用。Container 最小複本數、
儲存體備援、Cosmos DB 要求/儲存體、模型權杖、Document Intelligence
呼叫和記錄擷取/儲存體都可能增加費用。沒有 **固定或經驗證的
每月總額**. 請使用
[Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/) 估算確切 SKU，並
在部署前設定預算。

### 部署模式

這些設定代表資源大小， **並非正式環境或 SLA 認證**:

| 模式 | 聊天 / mini / 嵌入模型 / 評分器容量單位 | 路由器複本 | 前端複本 | Search 層級 | 儲存體 |
|---|---|---|---|---|---|
| 最低 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic，1 個複本 | Standard_LRS |
| 標準 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard，1 個複本 | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2，2 個複本 | Standard_GRS |

模型容量單位依模型/SKU 而異；不可將它們相加並視為通用 TPM
保證。Premium 不會啟用具區域備援的 Container Apps；這需要
額外的網路設計。Basic Search 支援向量搜尋，但受服務限制；
並非本質上不相容於向量。

`GlobalStandard` 處理不會侷限於帳戶所在區域。如果您有
資料落地要求，請選擇支援的區域/資料區 SKU，並在使用前更新
部署及其對應的預檢。

## 🚀 快速部署

請先檢視 `azuredeploy.json` 和 `azuredeploy.parameters.json` 。以下命令
會 **建立會產生費用的 Azure 資源**; 而非離線檢查。

請從存放庫根目錄執行：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

此指令碼會使用相對於自身目錄的路徑、檢查登入狀態/工具/引數，
拒絕不在其區域中列為正式推出的模型/SKU、檢查
模型總容量是否未超過可用配額、在資源群組不存在時建立資源群組、
驗證部署、佈建，並
顯示非機密輸出。不會 `jq`、填入資料、擷取祕密或
執行部署後的應用程式設定，也不需要這些操作。

使用 `--subscription "$SUBSCRIPTION_ID"` 以指定訂用帳戶，而不變更
共用的 Azure CLI 預設值。若要唯讀檢查模型，請執行
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
使用以下命令執行離線迴歸測試
`python3 -m unittest discover -s . -p "test_*.py"`.

指令碼的預設命令列值會覆寫參數
檔案中的對應值。若要設定次要/和第三個
區域等設定，請編輯參數檔案；若需任意覆寫參數，請直接使用 CLI 部署：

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

## 組態選項

| 參數 | 範本中的預設值 | 意義 |
|---|---|---|
| `projectName` | 必要 (`retail` 於參數檔案中) | 3–10 個小寫字母/位數 |
| `location` | 資源群組位置 | 主要區域 (`eastus2` 於參數檔案中) |
| `secondaryLocation` | `westus3` | Mini 模型帳戶區域 |
| `tertiaryLocation` | `francecentral` | 嵌入模型帳戶區域 |
| `graderLocation` | 主要區域 | 獨立評分器帳戶區域 |
| `environmentName` | `dev` | `dev`, `staging`，或 `prod`；僅為名稱，並非強化安全性的切換選項 |
| `deploymentMode` | `standard` | SKU/容量選擇 |
| `enableMultiRegion` | `true` | 新增次要和嵌入模型帳戶 |
| `enableMonitoring` | `true` | 新增 Insights/工作區與環境記錄收集 |
| `enableSecurity` | `true` | 僅建立空白且已啟用 RBAC 的保存庫 |

容易誤導的 `openAiApiVersion` 參數已移除：資料平面 API 版本
不會控制 ARM 資源版本或模型版本。模型名稱/與版本的配對
列於 `variables.modelDeployments`；請一併確認部署 SKU。

## 驗證佈建

使用指令碼輸出中的部署名稱，或 `az deployment group list`.
若要直接部署，請使用上方的命令：

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

預期狀態：部署 `Succeeded`。若失敗，請檢查作業錯誤
詳細資料。僅列出資源並非可靠的佈建狀態檢查方式。

測試佔位 <strong>根目錄</strong>, 而不是不存在的代理程式端點：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

預期結果：HTTP 200 hello-world 頁面， <strong>而非聊天回應</strong>. HTTP 錯誤
不算成功驗證。

若要測試全部四個模型部署，並使用 <strong>僅合成輸入</strong> (且會產生費用，),
請使用無密碼的冒煙測試檢查工具。已登入的身分識別需要具備推論
角色，例如 **Cognitive Services OpenAI User**, 並將範圍限定為新帳戶或
其專用群組。僅有管理平面權限並不會授予模型
推論權限。範本不會替您指派該角色。

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

在此範例目錄中，於完成 <strong>多區域</strong> 部署後執行此命令。
單一區域快速入門會刻意略過庫存和嵌入模型，因此
無法通過這項四部署檢查。請設定 `SUBSCRIPTION_ID` 和 `RG` 並妥善保管；
請勿提交其值或部署輸出。

預期結果：聊天、/庫存、/評分器檢查皆完成，且權杖使用量大於零，並有
兩個有限且非零、維度為 1,536 的嵌入向量。庫存檢查會使用
虛構產品並驗證其 SKU。檢查工具會在記憶體中使用短效 Entra
權杖，不會擷取 API 金鑰、不接受重新導向，且不會
輸出端點、資源識別碼、模型文字或嵌入值。

回應要求會設定 `store: false`；這不會停用 Azure 適用的
服務記錄或濫用監控原則。Azure 會收到合成測試
要求，而 `GlobalStandard` 處理作業可能在帳戶所在區域之外進行。
推理權杖會計入輸出上限；不完整的回應
代表檢查失敗，而非僅 HTTP 測試成功。這些是部署冒煙測試，
不能證明已實作代理程式、庫存整合、擷取管線，
或跨區域容錯移轉。

## 🔧 部署後：後續步驟

這是一份 <strong>開發待辦事項</strong>, 而非已完成的練習：

1. 實作具驗證功能的客戶/庫存代理程式和路由器合約。
2. 實作前端並驗證其組態。
3. 建立並填入搜尋索引，其維度/設定檔須符合您的
   嵌入模型，並處理文件失敗和更新。
4. 建立登錄，並設定映像檔提取身分識別/權限。
5. 建置並推送實際映像檔。在測試前，請變更 Container App 輸入連接埠和探查設定，
   使其符合這些映像檔；此處的連接埠 80 屬於佔位項目。
6. 設定祕密或受控識別，以及範圍受限的資料平面角色。請勿
   參照不存在的祕密名稱：此範本不會建立任何應用程式祕密。
7. 為應用程式加入檢測、設定警示、測試失敗/復原，並使用具代表性的真實情況和人工審查來評估
   結果。

請參閱 [架構藍圖](../retail-scenario.md) 了解設計界線。

## 疑難排解與安全性界線

- **模型無法使用:** 請一併更新模型/版本/SKU 和區域。若生命週期、SKU 或配額無法確認，指令碼
  會在建立資源前停止。
  直接使用 `az deployment` 命令會略過指令碼的模型預檢。
- **Search 區域容量:** `InsufficientResourcesAvailable` 即使在
  ARM 驗證成功後，仍可能不足。請檢查失敗的部署作業；模型
  配額檢查不會保留 Search 容量。請使用經核准且受支援的區域，
  或等容量變更後再重試，並移除部分建立的測試資源。
- **已停用監控:** 環境記錄目的地為 `none`，而非
  無效的空白 Log Analytics 組態。
- **只有佔位項目:** `/chat`；代理程式評估和檔案擷取功能不存在。
- **網路/身分識別:** 已啟用公用端點和本機驗證。
  僅啟用 Key Vault RBAC 並不會建立角色指派或身分識別。
- **正式環境:** 請新增驗證、範圍受限的身分識別、祕密管理、
  適當的私人網路、可用性設計和作業測試。
  僅有多區域模型帳戶並不會提供容錯移轉。

## 清除

此處沒有 AZD 專案； `azd down` 不是清除命令。
確認群組中只有您的學習資源後：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

刪除完成後的預期結果： `false`。Key Vault 和 Cognitive Services
的虛刪除資源可能會保留名稱；清除資源需要適當權限。
請查看 Cost Management 中延遲入帳的使用費用。

[回報問題](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->