# 樣本驗證紀錄

審核日期： **2026年12月10日**. 本紀錄區分可執行的本機
應用程式與基礎架構樣板、示例課程片段，以及
外部專案。成功建置或模擬測試並不能證明已部署。

## 計劃及發布基準

1. 檢查公開發布中繼資料及支援的執行階段/模型生命週期。
2. 按需要更新四個本機應用程式及零售基礎架構。
3. 執行重點應用程式測試、容器建置、基礎架構驗證、
   英文連結檢查，以及嚴格工作坊建置。
4. 在驗證、區域配額及網絡
   存取允許的情況下，執行隔離的 Azure 測試；明確記錄阻礙因素。
5. 提交 pull request 前，檢查差異中是否包含憑證。

目前穩定版 azd 發布版本為
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
dev container 固定使用此核心 CLI 版本； `azd:0` 功能標籤則為
另一個版本。Foundry 套件要求的最低核心版本 **1.37.0**, 為
最低要求，而非聲稱這是最新發布版本。

1.40.2 版本會在 Bicep 中保留引號、反斜線及換行符號，並在/Terraform
環境替換期間保持不變。請重新執行 `azd pipeline config` 以檢查現有管線
並檢視重新產生的變數處理方式。擴充功能供應者支援在
`azd infra generate` 中屬於 <strong>預覽功能</strong>, 並非這些範例的必要條件。

| 相依項目 | 已檢查的目前發布版本 | 上游來源 |
|---|---|---|
| Python | 經測試應用程式映像中的版本為 3.15.3 | [Python 下載](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js 發布版本](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry 發行套件 | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

登錄資料並不能證明已安裝相依項目。首次安裝相依項目時使用的
套件索引缺少較新的 OpenAI 版本。公開 PyPI 列出 3.66.0，但其 wheel
中繼資料/下載端點在驗證主機上進行 TLS 握手時失敗。
同一個 **3.66.0 官方 GitHub 發布標籤** 成功安裝並通過
`pip check`、六項模擬回歸測試及即時推論。沒有停用任何憑證檢查。
標準 PyPI 安裝方式仍取決於你的網絡能否
存取套件 CDN。

## 應用程式及基礎架構驗證矩陣

| 範例 | 範圍 | 驗證狀態 |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | 記憶體內 CRUD 應用程式 | Python 3.15 AMD64 映像、重點 CRUD 回歸測試、本機及已部署環境中的實際 CRUD HTTP、相依項目一致性、Bicep、azd 預覽及完整 Azure 部署均通過 |
| [微服務](../../../examples/container-app/microservices) | 閘道及唯讀產品 API | Node 26/Python 3.15 映像、重點回歸測試、實際 HTTP/故障復原、Bicep、Azure 預覽/部署、實際伺服器請求擷取，以及三項跨服務關聯操作均通過 |
| [資料庫](../../../examples/database-app) | Flask、ODBC、Azure SQL、App Service | 26 項容器回歸測試、原生 ODBC 18、非 root Gunicorn、Bicep/結構描述、Azure 預覽及 West US 3 部署均通過。兩次啟動、透過新連線確認五項已儲存產品及正確 SQL 身分識別，以及實際的受管理身分 HTTP 讀取均通過 |
| [聊天](../../../examples/azure-openai-chat) | 本機 CLI、無密碼 Foundry 專案/模型 | 六項回歸測試、相依項目一致性、Bicep、Azure 範本驗證、azd 1.40.2 預覽/套件/佈建、即時推論及對話記錄均通過 |
| [零售](../../../examples/retail-multiagent-arm-template) | 基礎架構及 hello-world 佔位項目 | 標準/單一區域 West US 3 部署及兩項佔位 HTTP 檢查均通過。後續測試：11 項模型/回應/私隱回歸測試及實際庫存/嵌入推論均通過；完整多區域佈建仍受阻，詳情如下 |

聊天預設模型 `gpt-6.1-sol` (`2026-09-29`) 及零售庫存預設模型
`gpt-5.4-mini` (`2026-03-17`) 在 East US 2 的 `GenerallyAvailable` 目錄中列出。零售嵌入使用
版本 `text-embedding-3-small` ，而非舊版 `1`Ada 嵌入模型。這是有日期的觀察結果，並非保證
所有區域或訂閱均可用。請逐一檢查各區域，並在佈建前排除
已棄用的
退役版本。/新建的專用 Foundry 帳戶

專案/模型已成功佈建。實際的/無密碼 v1 推論傳回所要求的字詞，並回報使用了 31 個 token；
第二次請求亦正確使用先前的對話內容。帳戶回報
。沒有擷取或儲存 API 金鑰。
`disableLocalAuth: true`零售測試說明了為何 ARM 驗證成功及模型配額並不代表

容量已預留：East US 2 Search 回報
零售測試說明了為何 ARM 驗證成功及模型配額並不代表容量已預留：East US 2 Search 回報 `InsufficientResourcesAvailable`.
檢查了失敗的操作。經明確批准後，另一項
West US 3 標準/單一區域測試隨後成功佈建。兩項測試的佔位端點均已檢查，完整重試中的 Search 資源
回報標準層佈建成功。這些初始測試並未
驗證多區域佈建、庫存
嵌入推論，或可運作的/代理程式應用程式。以下的後續測試加入了實際庫存及嵌入呼叫，
但不會聲稱代理程式應用程式已可運作。
完整的預設模型檢查亦發現實際設定缺陷：West US 2 沒有目前的

庫存模型，而所選區域的嵌入 SKU 在 France Central 中不存在。預設值現已改為在 West US 3 使用庫存模型，並使用
作為嵌入模型。四個預設模型的
版本、SKU 及總計
`GlobalStandard` 配額檢查均在已設定的三個區域通過。全球處理並不/代表資料會存放於帳戶所在區域。/遙測更新涉及行為變更，並非只更新相依項目：SDK 必須在匯入網頁架構
之前啟動。Node 的 OpenTelemetry 傳遞相依項目
亦需要採用文件所述的相容 API 匯出器覆寫；混用

不同世代的供應者會導致追蹤功能沒有實際作用。現在已有實際 SDK span 回歸測試涵蓋此情況，而重建後的 Azure 映像亦輸出兩項服務的伺服器 span，並使用共用
操作 ID。簡單的 Flask 範例仍只輸出至 stdout；Insights 資源不會自動為該應用程式加入檢測功能。
SQL 雲端測試發現兩項模擬讀取未能揭露的缺陷：/資料庫使用者必須對應至受管理身分的
用戶端 ID
，而 ODBC
連線必須使用單一交易，並明確提交。巢狀
操作先前雖記錄為成功，卻沒有儲存結構描述、種子資料列或使用者。現時的狀態回歸測試涵蓋提交及回復。

重建的映像完成兩次啟動；其後透過新的管理員連線確認恰好有五筆已儲存資料列，以及用戶端 ID SQL 使用者。已部署應用程式的受管理身分傳回預期的健康狀態回應、五項具有正確 JSON 欄位及價格的產品、相符的產品詳情，以及正確的產品不存在 404。已啟用僅限 SQL Entra 的驗證，並停用登錄管理員驗證。
第一個 SQL 區域回報 **；經明確批准後，**, 改用 West US 3 重試並成功。驗證主機的 HTTPS Proxy 位址亦與其 SQL 連線位址不同。啟動期間只允許 SQL 實際觀察到的確切用戶端位址；沒有公開任何 token、位址或原始連線錯誤。
專用 Foundry 資源應使用者要求而保留，並可能繼續產生費用。已獲授權並提交清理其餘六個測試資源群組的要求。現已確認原有六個暫存群組均不存在，包括先前仍待處理的微服務群組。後續零售資源最初保留作審查；其獨立獲批的清理現已完成，並已確認該群組不存在。未使用的後備群組亦已確認不存在。專用聊天 Foundry 資源仍予保留。沒有針對任何無關的資源群組。
`BEGIN TRANSACTION` 後續測試範圍及安全部署計劃
後續測試使用產生的測試文字及乾淨的公開來源，並不使用私人應用程式資料。公開證據包括套件版本、公開提交 ID、檢查項目及結果；不包含憑證、私人端點、帳戶及資源識別碼、原始環境傾印、模型文字或向量值。
建置與本機測試，均獨立於雲端部署。以下五項外部部署計劃
尚未執行或獲批佈建
每項均
需要重新檢查服務可用性、配額、權限及私隱。
實際零售庫存及嵌入呼叫
一次隔離的多區域嘗試在 West US 3 建立庫存部署，並在 France Central 建立嵌入部署。庫存模型正確回答了一條虛構產品

SKU 問題，並完成回應且有正數 `ProvisioningDisabled`token 用量。嵌入模型傳回兩個索引唯一、有限且非零的
向量，每個具有
1,536 個維度
，並有正數用量。兩次呼叫均在程序記憶體中使用短效 Entra token；沒有擷取 API 金鑰。
East US 2 的標準樣板在 ARM 驗證及僅建立預覽成功後，仍遇上 Search 容量故障。其後明確批准的 West US 3 後備方案遭遇服務端佈建限制；沒有建立後備群組。已停止進一步佈建嘗試。Azure 支援團隊必須解決該限制；更換身分識別、區域或 API 並不能繞過限制。

應使用者要求，兩項原有 ARM 編排均已取消並確認
。已完成的後續資源最初保留作審查。
其後，使用者只批准刪除剩餘的零售驗證群組，並明確要求保留專用聊天 Foundry 群組。
零售群組已完成刪除，其後透過明確的存在狀態檢查確認該群組已不存在。保留的 Foundry 群組仍然存在；原有六個暫存群組及未使用的後備群組亦已檢查並確認不存在。
最後檢查為唯讀操作：沒有重新提交刪除要求、沒有清除軟刪除項目，亦沒有嘗試額外佈建。保留的 Foundry 資源仍可能產生費用；已刪除資源的帳單記錄亦可能延遲更新。
新建主要
評分帳戶及完整多區域樣板尚未
獲認證

## 沒有針對保留的聊天 Foundry 部署。

可重用的
合成煙霧測試檢查器
要求四個部署全部存在，並會在任何一個缺失時失敗。其回應、
嵌入形狀、HTTPS 目的地、拒絕重新導向及錯誤資訊遮蔽檢查

均由零售測試套件涵蓋。若 HTTP 成功回應沒有預期的完整文字、正數用量或所需向量形狀，便不算通過。
完整 dev-container 映像建置 **完整 features 映像可在**; Python 3.15 Bookworm
上成功建置。

### Trixie 嘗試揭露兩項設定缺陷：Docker feature 要求選用

Docker CE
；而該發行版的 Azure CLI 套件
存在問題，並導致匯入失敗。Bookworm 會使用 Microsoft Azure CLI 套件所附的 Python 環境；CLI 與應用程式不需要使用相同版本的直譯器。亦已調整選擇性 Node 套件的安裝方式，以免使用不必要且會失敗的 npm 登錄路徑。/已完成建置的映像
回報應用程式 Python 版本為
，Azure CLI 版本為 **，而 CLI 所用的**, 套件 Python 版本為
。dev-container 映像的 Python 修補版本與另外測試的 3.15.3 應用程式映像不同；次要版本相同並不代表修補版本完全相同。

此驗證網絡上的公開 PyPI 檔案主機 TLS 握手仍會導致
預設的 post-create 命令失敗。
使用明確選擇且已驗證憑證的公開鏡像後，post-create 及嚴格工作坊編譯均通過。
在該次執行中，
MySQL 說明及實際 Bicep 編譯
亦通過。鏡像需自行選用，並非預設設定的一部分；請參閱

dev-container
指南 `Canceled`。沒有停用任何憑證驗證。
建置使用匯出的公開程式碼庫，沒有 Git
雲端狀態、使用者設定檔、
SSH agent、登錄驗證、私人環境檔案，或掛載的
主機 Docker socket。沒有執行具特殊權限的容器。Docker feature 安裝
及用戶端工具均已涵蓋；具特殊權限的 Docker-in-Docker daemon 行為，以及
VS Code
Codespaces 互動式啟動
均未

獲這些檢查認證。/外部來源固定版本及驗證範圍
**外部後續測試使用以下確切的公開提交版本，而非浮動分支。**. 樣板

及 [完整多區域樣板建立仍未](../../../examples/retail-multiagent-arm-template/verify_inference.py)
獲認證
保留的聊天 Foundry 部署並未列入目標。
可重用的合成煙霧測試檢查器要求四個部署全部存在，並會在任何一個缺失時失敗。其回應、嵌入形狀、HTTPS 目的地、拒絕重新導向及錯誤資訊遮蔽檢查均由零售測試套件涵蓋。若 HTTP 成功回應沒有預期的完整文字、正數用量或所需向量形狀，便不算通過。
完整 dev-container 映像建置

### 完整 features 映像可在 Python 3.15 Bookworm 上成功建置。

Trixie 嘗試揭露兩項設定缺陷：Docker feature 要求選用 Docker CE， **而該發行版的 Azure CLI 套件**. 存在問題，並導致匯入失敗。
Docker CE 選項
，而該發行版的 Azure CLI 套件出現 (`moby: false`)損壞的
及 `monitor` 匯入。 `rdbms` Bookworm 會使用 Microsoft Azure CLI 套件所附的 Python 環境；
CLI 與應用程式不需要使用相同版本的直譯器。
亦已調整選擇性 Node 套件的安裝方式，以免使用不必要且會失敗的 npm 登錄路徑。
已完成建置的映像

成功建置。它回報應用程式 Python 版本為
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
3.15.2，Azure CLI 版本為 **3.15.2**, 2.94.1， **2.94.1**, 而 CLI 所用的
3.14.10。dev-container 映像的 Python 修補版本與另外測試的 3.15.3 應用程式映像不同；次要版本相同並不代表修補版本完全相同。 **3.14.10**. 此驗證網絡上的公開 PyPI 檔案主機 TLS 握手仍會導致預設的
post-create 命令失敗。使用明確選擇且已驗證憑證的公開鏡像後，post-create 及嚴格工作坊編譯均通過。
在該次執行中，

MySQL 說明及實際 Bicep 編譯 **亦通過。鏡像需自行選用，並非預設設定的一部分；請參閱
dev-container**. 指南
。沒有停用任何憑證驗證。
建置使用匯出的公開程式碼庫，沒有 Git `az monitor --help`雲端狀態、使用者設定檔、SSH agent、登錄驗證、私人環境檔案，或掛載的主機 Docker socket。沒有執行具特殊權限的容器。Docker feature 安裝及用戶端工具均已涵蓋；具特殊權限的 Docker-in-Docker daemon 行為，以及 VS Code Codespaces 互動式啟動均未獲這些檢查認證。
dev-container
指南 [。沒有停用任何憑證驗證。](../docs/chapter-01-foundation/dev-containers.md).
建置使用匯出的公開程式碼庫，沒有 Git

雲端狀態、使用者設定檔、/SSH agent、登錄驗證、私人環境檔案，或掛載的
主機 Docker socket。沒有執行具特殊權限的容器。Docker feature 安裝
及用戶端工具均已涵蓋；具特殊權限的 Docker-in-Docker daemon 行為，以及
VS Code
Codespaces 互動式啟動/均未 <strong>獲</strong> 這些檢查認證。

### 外部來源固定版本及驗證範圍

外部後續測試使用以下確切的公開提交版本，而非浮動分支。
分母是 **20 個可部署應用單元**: 個別列明的
服務會分開計算，而合併的 API/前端映像只計算一次。
原始碼編譯、容器映像建立、本機 HTTP 冒煙測試及 Azure
部署屬於不同的證據級別；前者均不能取代後者。

| 外部儲存庫 | 已封存 | 單元 | 固定版本的公開提交 |
|---|---|---:|---|
| todo-nodejs-mongo | 是 | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | 是 | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | 是 | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | 是 | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | 否 | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | 否 | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | 否 | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | 否 | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | 是 | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | 否 | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

無論建置是否成功，已封存的原始碼仍只是歷史參考。以下五項計劃只適用於仍受維護的參考項目，並不
授權執行雲端操作或修改其上游程式碼。
並不授權執行雲端操作或修改其上游程式碼。

**20 項單元級檢查中有 11 項已完成:** 4 個容器映像、2 個 C# API
次正式版本編譯，以及 5 個 Java 模組建置/測試 (7 項測試通過).
只有 Go 映像使用預設套件路徑；另外 3 個成功的映像
使用明確指定的公開 Python 鏡像。兩個 C# API 均需要使用
替代的官方 NuGet v2 端點。這 11 項並非端到端應用程式
或 Azure 部署測試。Search 結果只涵蓋其後端映像，不包括
前端套件或部署掛鈎。

其餘 **9 個單元未能完成**. 預設 Python 下載因公開檔案主機的 TLS 問題而失敗；npm 仍出現內部安裝錯誤，或在啟用憑證驗證並選用 TLS 1.2 時因 TLS 問題
而失敗。若必要建置工具缺失，即使 npm 結束代碼為
零，也不會視為成功。
已封存的 Python todo API 另有獨立的測試相依性缺陷：
其 requirements 宣告中缺少
，因此測試收集在任何 `httpx`測試或資料庫操作之前便告失敗。
測試或資料庫操作之前便告失敗。

### 外部單元級建置證據

以下原始碼路徑均相對於固定版本的公開儲存庫。語言
命令在一次性 Linux 容器中、於所列目錄內執行；
Java 命令則從儲存庫根目錄執行。映像列是指從所列公開內容
`docker build -f Dockerfile .` 建置映像，並使用
未掛載其通訊端至容器的空白驗證 Docker 用戶端設定。未修改任何上游應用程式程式碼。Python Dockerfile 複製操作
只調整了套件傳輸方式。
只調整了套件傳輸方式。
外部來源宣告的 SDK/基礎/執行階段版本均已進行測試，並未
升級或認證為符合本課程目前的本機正式版本基準。

| 單元 | 原始碼路徑 | 命令及結果 |
|---|---|---|
| Node todo 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但出現 npm 內部 exit-handler 錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| Node todo API | `src/api` | 安裝結果相同； `npm run build`: 結束代碼 127，缺少 prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` 及 `dotnet build Todo.Api.csproj -c Release --no-restore`: 兩者均以結束代碼 0 完成，並有兩項 nullable 警告 |
| C# SQL 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但出現內部錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| C# Function API | `src/api` | 使用相同的明確設定還原：結束代碼 0； `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: 結束代碼 0，包括生成的 WorkerExtensions 還原 |
| C# Function 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但出現內部錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| Python todo API | `src/api` | 預設 Docker 建置：PyPI TLS 失敗。使用鏡像的 `pip install -r requirements.txt -r requirements-test.txt`: 結束代碼 0； `pytest -s -q tests`: 匯入時結束代碼 4，缺少 `httpx`。未能成功建置使用鏡像的映像 |
| Python todo 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但出現內部錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| Store Node | `node-service` | Dockerfile 建置：於 `npm install`處以結束代碼 1 失敗；沒有映像 |
| Store Python | `python-service` | 使用鏡像的 Dockerfile 複製建置：結束代碼 0 |
| Store Go | `go-service` | 預設 Dockerfile 建置：結束代碼 0；隔離網絡的本機 `GET /inventory?id=smoke` 回傳了預期的標準回應 |
| AI Chat 合併映像 | `src` | 使用鏡像的 Dockerfile 複製：在 NodeSource/APT 設定階段以結束代碼 1 失敗，該階段位於 Python 相依項目之後。獨立的 pnpm 啟動程序因嚴格 TLS 檢查而失敗；未能進入前端建置 |
| AI Agents 合併映像 | `src` | 相同的映像建置階段及 pnpm 啟動程序均失敗；未能進入前端建置 |
| Search 後端映像 | `app/backend` | 使用鏡像的 Dockerfile 複製建置：結束代碼 0；未執行前端、測試、掛鈎及雲端冒煙測試 |
| Contoso Chat API 映像 | `src/api` | 使用鏡像的 Dockerfile 複製建置：結束代碼 0；未進行推理/評估 |
| Java API 閘道 | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: 結束代碼 0，4 項測試 |
| Java customers | `src/spring-petclinic-customers-service` | 使用相同的 Maven 命令，並帶有 `-pl spring-petclinic-customers-service`: 結束代碼 0，1 項測試 |
| Java vets | `src/spring-petclinic-vets-service` | 使用相同的 Maven 命令，並帶有 `-pl spring-petclinic-vets-service`: 結束代碼 0，1 項測試 |
| Java visits | `src/spring-petclinic-visits-service` | 使用相同的 Maven 命令，並帶有 `-pl spring-petclinic-visits-service`: 結束代碼 0，1 項測試 |
| Java chat-agent | `src/spring-petclinic-chat-agent` | 使用相同的 Maven 命令，並帶有 `-pl spring-petclinic-chat-agent`: 結束代碼 0；未回報測試或呼叫模型 |

5 個 todo 前端/npm 編譯失敗的 API 使用了
`npm ci --include=dev` 並啟用 `NODE_OPTIONS=--tls-max-v1.2` 嚴格 SSL。兩個 AI
快速入門共用的 `npm install -g pnpm@10.6.0` 嘗試在 TLS 握手警示下以結束代碼 1 退出。語法檢查及已完成的
相依項目安裝均不計作成功的應用程式建置。
相依項目安裝均不計作成功的應用程式建置。

替代的 Python 來源是
`https://pypi.tuna.tsinghua.edu.cn/simple`，並在乾淨的建置工作區中明確使用
`--index-url` ，而非永久更改主機設定。
憑證驗證一直保持啟用。公開鏡像屬於另一項
套件供應信任決定，並非用來傳送私人相依項目或
應用程式資料的方式；請在自己的工作中使用組織核准的來源。

兩個 C# 建置均使用 .NET 8 SDK 容器及臨時的 `/workspace/NuGet.Config`
其套件來源清單只包含 `https://www.nuget.org/api/v2/`.
Function 建置亦將該來源明確傳入，用於還原生成的
WorkerExtensions。這些臨時設定並未提交至上游。
成功編譯已封存的來源，並不代表認可其執行階段支援。

沒有執行外部 AZD 掛鈎、雲端部署、模型呼叫、共用資料庫修改
或特權執行階段測試。Java 編譯及/測試並不能認證其
容器映像或服務。Go HTTP 冒煙測試是此處唯一的外部服務
執行階段冒煙測試；其餘成功的檢查僅為建置及/測試。

### 外部部署計劃：Container Apps Store API

在另行核准的區域中使用新的專用資源群組。基準需要
私人登錄、1 個 Container Apps 環境、3 個服務、Log Analytics、
Application Insights、Cosmos DB、orders 資料庫/容器及 Dapr 狀態。
Cosmos 容器的自動調整上限為 4,000 RU/。首次測試時，請停用可選的 API
Management，而不要直接採用其 Bicep 預設值。

佈建前，請處理上游登錄的使用者名稱/及密碼參數
和基於 Cosmos 金鑰的狀態元件。優先使用具範圍限制的受管理身分登錄
提取，以及受支援的 Entra Dapr 狀態存取。切勿將憑證寫入
參數檔案，或暗中修改外部範本後聲稱已完成驗證。
此計劃須先備妥經獨立審核的無密碼設定，方可獲批。
然後建置/並推送 3 個映像，驗證經審核的範本及預覽，
再部署及測試 `/`, `/inventory?id=smoke`，並明確核准合成的
訂單寫入/與讀取。所有資源均保留至用戶審核；只有另行核准清理後，才刪除完全指定的
專用資源群組。

### 外部部署計劃：AI Chat 快速入門

請使用新的資源群組及 AI 專案，而非保留的課程專案。上游
基準包括 AI 帳戶、/專案及聊天部署、Storage、登錄、
監控、Container Apps 環境、/應用程式、工作負載身分及角色授予。
Search 為可選項，預設為關閉。請核對上游模型的/版本/容量
與目前區域目錄是否相符，不要假定其預設值仍然
合適。

執行前請審核 `preup` 環境驗證及 `postdeploy` 指令碼。
`azd up`請確認區域、模型配額、角色指派權限及
無金鑰工作負載存取；並保持停用 GenAI 內容記錄。範本
驗證/及預覽通過並獲明確部署批准後，測試 UI 根路徑及一個
合成 `/chat` 請求，並確認輸出已完成。保留新資源直至
審核；清理時須核准確切資源群組，包括軟刪除行為。

### 外部部署計劃：AI Agents 快速入門

使用另一個新的資源群組及/專案，並選擇固定版本 Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`所允許的區域 `westus3`)，同時考慮目前的
代理/模型可用性。基準包括 AI 帳戶、/專案、模型、
Storage、登錄、監控、1 個 Container Apps 環境、/應用程式、工作負載
身分及角色授予。可選的 Search 及 embeddings 預設為關閉。
參數檔案與 Bicep 的後備模型設定並不相同；請明確處理。

審核所有 AZD 掛鈎、停用訊息內容追蹤，並驗證所選
模型/版本/SKU/容量，並在批准前準備只建立資源的預覽。
然後佈建/並透過經審核的 `azd up` 流程進行部署及測試 `/`，再執行
範例的 `/agent` 端點，並使用合成輸入。代理評估或
紅隊工作流程屬於獨立的計費操作，並非自動執行的冒煙
測試。審核前請保留資源及任何合成測試狀態；清理
須另行取得對確切資源群組的授權。

### 外部部署計劃：Search + OpenAI 示範

首先選擇託管目標：固定版本的 Bicep 預設使用 App Service 及
B1 方案，儘管其 README 提及 Container Apps。初始計劃包括 1 個新的
B1 方案、/Web App、Basic Search、OpenAI 聊天及/embedding 部署、Storage 及
監控。保持可選的 Speech、Cosmos 歷史記錄、評估及雲端擷取功能關閉。
明確選擇目前的模型名稱、版本、部署名稱、SKU 及
容量；其環境替代設定並非經驗證的部署預設值。

審核 AZD 掛鈎及索引行為，只使用生成的文件，並確認
應用程式存取 Search、/OpenAI 及/Storage 所需的 Entra 角色。完成區域檢查、
驗證/預覽及部署批准後，執行經審核的 `azd up`操作，驗證
`/`，並檢查包含預期引文的合成 `/chat` 回應。切勿將
私人文件放入種子資料目錄。即使部署中斷，Search 仍可能產生費用。
保留專用資源群組供審核，並於稍後
申請核准清理確切範圍。

### 外部部署計劃：Java on Container Apps

在上游允許的區域中使用新的專用資源群組。基準包括
登錄、身分識別、VNet/子網路、Container Apps 環境、3 個受管理的 Java
元件、5 個應用程式服務、MySQL Flexible Server/資料庫、監控及
OpenAI。資料庫預設值為 Burstable B1ms、20 GB、7 日備份且不設高可用性。
選擇部署設定前，請核對舊版 embedding 預設值及過時映像是否符合目前的生命週期
和映像支援狀況。

首先處理另一項不一致：參數選用過時的預建 MCR
映像，但 `azure.yaml` 描述原始碼建置，而其自訂 `up` 工作流程
只會進行佈建。請明確選擇預建映像或從原始碼建置的映像；Maven 建置均未能認證任何一種
方式。批准前亦須處理管理員密碼
啟動程序及範圍過大的 Azure 服務資料庫防火牆規則。
優先使用無密碼資料庫/引導存取（在支援的情況下）；本計劃不授權使用密碼
檔案或包含秘密的命令列。作出上述
決定後，檢視 hooks、驗證/預覽、部署所選映像路徑，並
測試閘道及唯讀 Petclinic 路由。合成聊天代理呼叫屬於
另一項模型檢查。保留所有內容以供審查；其後清理必須
僅限於明確獲授權的群組，不得重用外部資源。

## 文檔及測試覆蓋範圍界線

現有的連結檢查器單元測試套件已通過，嚴格的 MkDocs workshop 建置
在還原 `requirements-dev.txt` 後於隔離環境中通過。
最後的離線英文檢查報告指出 **67 個檔案、725 個本地連結、零個失敗**;
其 272 個外部 URL 已列入清單，但沒有被擷取。

英文章節包含部分 Bicep/YAML/Python 整合片段、手動
指令，以及由不同人維護的外部範本。它們 **並非全部都是
可獨立執行的應用程式**. 不要將每個圍欄程式碼區塊都當作指令碼執行
，亦不要聲稱外部專案已由這些本地測試驗證。現有日期為
11 月的審查仍屬歷史證據，並非 12 月新執行的測試。

初步審核對根目錄 README、英文章節、
資源及 workshop 的圍欄區塊清點發現 **42 個 Python 區塊**, 全部均可由 Python 3.13 的
`ast.parse`解析。這只檢查
語法，不涵蓋匯入、服務相容性、缺少的周邊應用程式
程式碼、憑證或執行時行為。同一清點亦包括 105 個 Bicep
片段、59 個 YAML 區塊及 474 個純 Bash 區塊；並沒有對它們進行批次執行。
Bash 設定/retail 指令碼及 PowerShell 設定指令碼均通過語法檢查。
初步審核未有端對端建置 dev-container 映像/features；
後續結果會區分映像建置、工具是否正常運作，以及 post-create
執行。

生成的 `translations/` 及 `translated_images/` 均未作編輯。
實際憑證、環境轉存內容、帳戶識別碼或連線
字串均不應出現在此驗證紀錄中。

範例索引連結的十個外部儲存庫全部均可存取。其中五個已
封存：四個 `todo-*` 連結及 `contoso-chat`。它們現已明確標示為
歷史參考資料；根目錄的快速入門使用仍在維護的本地 Flask API。
上述固定版本的建置證據，並不能證明五個仍受維護的
外部應用程式可部署或端對端運作。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->