# 範例驗證紀錄

檢閱日期： **2026 年 12 月 10 日**. 本紀錄區分可執行的本機
應用程式與基礎架構樣板、示意課程片段，以及
外部專案。成功建置或模擬測試並不能證明已完成部署。

## 計畫與版本基準

1. 檢查公開版本中繼資料及支援的執行階段/模型生命週期。
2. 視需要更新四個本機應用程式與零售基礎架構。
3. 執行針對應用程式的測試、容器建置、基礎架構驗證、
   英文連結檢查，以及嚴格的工作坊建置。
4. 在驗證身分、區域配額與網路
   存取條件允許時，執行隔離的 Azure 測試；明確記錄阻礙。
5. 提交提取要求前，檢查差異中是否含有憑證。

目前穩定版 azd 版本為
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
開發容器固定使用此核心 CLI 版本； `azd:0` 功能標籤則是
個別版本。Foundry 套件的最低核心版本 **1.37.0**, 仍為
最低需求，並非宣稱它是最新版本。

1.40.2 版在 Bicep 中保留引號、反斜線與換行字元/Terraform
環境替代期間的內容。請重新執行 `azd pipeline config` 以處理現有管線
並檢查重新產生的變數處理方式。擴充功能提供者支援在
`azd infra generate` 中屬於 <strong>預覽功能</strong>, 並非這些範例的必要條件。

| 相依套件 | 已查核的目前版本 | 上游來源 |
|---|---|---|
| Python | 受測應用程式映像中的 3.15.3 | [Python 下載](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js 版本](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

登錄檔中繼資料並不能證明套件已安裝。首次安裝相依套件時使用的索引
缺少較新的 OpenAI 版本。公開 PyPI 列出 3.66.0，但其 wheel
中繼資料/下載端點在驗證主機上 TLS 交握失敗。
相同的 **3.66.0 官方 GitHub 版本標籤** 已成功安裝並通過
`pip check`、六項模擬迴歸測試及即時推論。未停用任何憑證
檢查。標準 PyPI 安裝路徑仍取決於您的
網路能否存取套件 CDN。

## 應用程式與基礎架構矩陣

| 範例 | 範圍 | 驗證狀態 |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | 記憶體內 CRUD 應用程式 | Python 3.15 AMD64 映像、針對 CRUD 的迴歸測試、本機與已部署環境中的實際 CRUD HTTP 測試、相依性一致性、Bicep、azd 預覽及完整 Azure 部署皆通過 |
| [微服務](../../../examples/container-app/microservices) | 閘道與唯讀產品 API | Node 26/Python 3.15 映像、針對性的迴歸測試、實際 HTTP/故障復原、Bicep、Azure 預覽/部署、實際伺服器要求資料擷取，以及三項跨服務關聯作業皆通過 |
| [資料庫](../../../examples/database-app) | Flask、ODBC、Azure SQL、App Service | 26 項容器迴歸測試、原生 ODBC 18、非根使用者 Gunicorn、Bicep/結構描述、Azure 預覽與 West US 3 部署皆通過。兩次啟動程序、透過新連線驗證五筆已持續保存的產品與正確的 SQL 身分，以及實際的受控識別 HTTP 讀取皆通過 |
| [聊天](../../../examples/azure-openai-chat) | 本機 CLI、無密碼 Foundry 專案/模型 | 六項迴歸測試、相依性一致性、Bicep、Azure 範本驗證、azd 1.40.2 預覽/套件/佈建、即時推論及對話記錄皆通過 |
| [零售](../../../examples/retail-multiagent-arm-template) | 基礎架構與 hello-world 預留範例 | 標準/單一區域 West US 3 部署及兩項預留端點 HTTP 檢查皆通過。後續驗證：11 項模型/回應/隱私迴歸測試及實際的庫存/嵌入推論皆通過；完整多區域佈建仍受阻，詳情如下 |

聊天的預設模型 `gpt-6.1-sol` (`2026-09-29`) 與零售庫存的預設模型
`gpt-5.4-mini` (`2026-03-17`) 列於 `GenerallyAvailable` East US 2
目錄中。零售嵌入使用 `text-embedding-3-small` 版本 `1`而非舊版
Ada 嵌入模型。這是有日期的觀察結果，不保證每個區域或訂用帳戶都能使用
請分別檢查各區域，並在佈建前排除
已棄用的/退役版本。

新的專用 Foundry 帳戶/專案/模型已成功佈建。實際的
無密碼 v1 推論傳回要求的詞彙，並回報使用 31 個權杖；
第二個要求正確使用先前的對話內容。帳戶回報
`disableLocalAuth: true`。未擷取或儲存任何 API 金鑰。

零售測試說明了為何 ARM 驗證成功與模型配額並不代表
容量已保留：East US 2 Search 回報 `InsufficientResourcesAvailable`.
已檢查失敗的作業。經明確使用者核准後，另一項
West US 3 標準/單一區域測試接著成功佈建。兩項測試的
預留端點皆已檢查，完整重試中的 Search 資源
回報標準層佈建成功。這些初始測試並未
驗證多區域佈建、庫存/嵌入推論或可運作的
代理程式應用程式。以下的後續測試加入實際庫存與嵌入呼叫，
但不宣稱代理程式應用程式可正常運作。

完整的預設模型檢查也發現實際的設定缺陷：目前的
庫存模型不存在於 West US 2，而所選的區域嵌入 SKU
不存在於 France Central。現在預設會使用 West US 3 作為庫存區域，並使用
`GlobalStandard` 作為嵌入區域。四個預設模型的/版本/SKU 與總計
配額檢查在三個設定區域中皆通過。全球處理
不代表資料會留存在帳戶所在區域。

遙測更新影響的是行為，不只是升級相依套件：SDK 必須在
匯入 Web 架構之前啟動。Node 的 OpenTelemetry 遞移相依圖
也需要文件所述的相容 API/匯出器覆寫；若盲目混用
不同世代的提供者，就會產生無作用的追蹤。實際 SDK span 迴歸測試現在涵蓋
此情況；重新建置的 Azure 映像也輸出了兩個服務的伺服器 span，且共用
作業 ID。簡易 Flask 範例仍只輸出至 stdout；Insights 資源
不會自動為該應用程式進行檢測。

SQL 雲端測試發現了兩項模擬讀取未能揭露的缺陷。
資料庫使用者必須對應至受控識別的 **用戶端 ID**, 而 ODBC
連線必須只使用一個交易，並明確執行認可。巢狀交易先前會
`BEGIN TRANSACTION` 記錄成功，卻未持續保存結構描述、
種子資料列或使用者。狀態迴歸測試現在涵蓋認可與復原。
重新建置的映像完成兩次啟動程序；接著使用新的管理員連線
確認恰有五筆已持續保存的資料列，以及以用戶端 ID 為名的 SQL 使用者。
已部署應用程式的受控識別傳回預期的健康狀態回應、五項
欄位與價格皆完全符合預期的產品、相符的產品詳細資料，以及
正確的產品不存在 404 回應。已啟用 SQL Entra 專用
驗證，並停用登錄檔管理員驗證。

第一個 SQL 區域回傳 `ProvisioningDisabled`；經明確核准後，
West US 3 重試成功。驗證主機的 HTTPS Proxy 位址也
不同於其 SQL 連線位址。僅允許 SQL 實際觀察到的確切用戶端
位址用於啟動程序；未公開任何權杖、位址或原始連線錯誤。
未公開。

專用 Foundry 資源依使用者要求保留，且可能繼續產生費用。
已獲准並提交清除其餘六個測試資源群組的作業。
現在已確認原有六個暫存群組全部不存在，
包括先前尚待處理的微服務群組。後續的
零售資源最初保留供審查；其另行核准的
清除作業現已完成，並已確認該群組不存在。未使用的
備援群組也已確認不存在。專用聊天 Foundry 資源
仍予保留。未對任何無關的資源群組採取操作。

## 後續涵蓋範圍與安全部署計畫

後續測試使用產生的測試文字與乾淨的公開來源，而非私人
應用程式資料。公開證據包含套件版本、公開提交 ID、
檢查項目與結果；不包含憑證、私人端點、帳戶與
資源識別碼、原始環境傾印、模型文字及向量值。

建置與本機測試和雲端部署分開進行。以下五項外部
部署計畫 **未執行，也未核准佈建**; 每項計畫
都需要重新檢查服務可用性、配額、權限與隱私。

### 實際的零售庫存與嵌入呼叫

隔離的多區域嘗試在 West US 3 建立庫存部署，
並在 France Central 建立嵌入部署。庫存模型正確
回答了一個虛構產品/SKU 問題，並完成回應且回報正數的
權杖用量。嵌入模型傳回兩個索引唯一、有限且非零的
向量，各有 **1,536 個維度**, 且回報正數的用量。兩次呼叫都在程序記憶體中使用
短效 Entra 權杖；未擷取任何 API 金鑰。

標準 East US 2 樣板在 ARM 驗證成功且僅建立資源的預覽通過後，仍遭遇
Search 容量不足。接著，經明確核准的
West US 3 備援方案遭服務端佈建限制阻擋；
未建立任何備援群組。已停止進一步的佈建嘗試。Azure
支援團隊必須解決該限制；變更身分、區域或 API 並非
可行的替代方案。

依使用者要求，兩項原始 ARM 協調作業已取消並
確認完成 `Canceled`。已完成的後續資源最初保留供審查。
使用者之後核准僅刪除剩餘的
零售驗證群組，並明確保留專用聊天 Foundry 群組。
零售群組已刪除，後續明確檢查也確認
該群組已不存在。保留的 Foundry 群組仍存在；原有六個
暫存群組與未使用的備援群組也都已檢查並確認不存在。
最後檢查僅為讀取操作：未重新提交刪除作業、未
清除軟刪除項目，也未嘗試其他佈建。保留的 Foundry
資源仍可能產生費用；已刪除資源的計費記錄可能會延遲更新。

新建主要/評分器帳戶，以及完整的多區域樣板仍
<strong>未通過認證</strong>. 未對保留的聊天 Foundry 部署採取操作。

可重複使用的 [合成資料冒煙測試檢查器](../../../examples/retail-multiagent-arm-template/verify_inference.py)
要求四項部署全部存在；任何一項缺失都會判定失敗。其回應、
嵌入形狀、HTTPS 目的地、拒絕重新導向及錯誤資訊隱匿檢查
皆由零售測試套件涵蓋。若 HTTP 成功，但未取得預期的完整
文字、正數用量或必要的向量形狀，就不算通過。

### 完整建置開發容器映像

完整的 features 映像可在 **Python 3.15 Bookworm**. 上成功建置。
Trixie 嘗試揭露兩項設定缺陷：Docker 功能需要
選取 Docker CE (`moby: false`)，而該發行版的 Azure CLI 套件
發生損壞 `monitor` 以及 `rdbms` 匯入錯誤。Bookworm 會將 Microsoft 的 Azure CLI
套件安裝在其專屬 Python 環境中；CLI 與應用程式不需要
使用相同的直譯器版本。也調整了選擇性的 Node 套件安裝方式，
以避免不必要且會失敗的 npm 登錄路徑。

完成的映像
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
顯示應用程式 Python 版本為 **3.15.2**, Azure CLI 版本為 **2.94.1**, 而 CLI 的
封裝 Python 版本為 **3.14.10**. 開發容器映像的 Python 修補版本與
分別測試的 3.15.3 應用程式映像不同；相同的次要版本標籤
不代表修補版本完全一致。

此 **驗證網路上的預設建立後命令仍因
公開 PyPI 檔案主機的 TLS 交握失敗而無法執行**. 使用明確選取且
憑證驗證通過的公開鏡像時，建立後步驟與嚴格的工作坊編譯
皆可通過。在該次執行中， `az monitor --help`、MySQL 說明文件與實際 Bicep 編譯
也都通過。鏡像需選擇性啟用，並未內建於預設設定；請參閱
這份 [開發容器指南](../docs/chapter-01-foundation/dev-containers.md).
未停用任何憑證驗證。

建置使用匯出的公開檢出內容，不含 Git/雲端狀態、使用者設定檔，
SSH 代理程式、登錄檔驗證、私人環境檔案或掛載的
主機 Docker socket。未執行任何特權容器。Docker 功能安裝
與用戶端工具皆有涵蓋；特權 Docker-in-Docker 精靈行為以及
VS Code/Codespaces 互動式啟動 <strong>未</strong> 納入這些檢查的認證範圍。

### 外部來源固定版本與驗證範圍

外部後續測試使用以下確切的公開提交，而非持續變動的分支。
分母為 **20 個可部署應用程式單位**: ；個別宣告的
服務分別計數，而合併的 API/前端映像只計一次。
原始碼編譯、容器映像建立、本機 HTTP 冒煙測試及 Azure
部署屬於不同的佐證層級；前一項不能取代下一項。

| 外部存放庫 | 已封存 | 單位 | 固定的公開提交 |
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

無論建置是否
成功，已封存的原始碼仍只是歷史參考。以下五項計畫僅適用於仍維護的參考項目，且不
授權執行雲端作業或變更其上游程式碼。

**20 項單位層級檢查中有 11 項完成:** 四個容器映像、兩個 C# API
個 Release 編譯，以及五個 Java 模組建置/測試 (七項測試通過).
只有 Go 映像使用預設套件路徑；其他三個成功的
映像使用明確指定的公開 Python 鏡像。兩個 C# API 都需要使用
替代的官方 NuGet v2 端點。這 11 項並非端對端應用程式
或 Azure 部署通過的檢查。Search 的結果涵蓋其後端映像，不包括
前端封裝或部署掛鉤。

另外 <strong>九個單位未能完成</strong>. 預設 Python 下載遭遇
公開檔案主機的 TLS 問題；npm 仍發生內部安裝錯誤，或在啟用憑證驗證並選取 TLS 1.2 時發生 TLS 失敗。npm 結束代碼為
零，若缺少必要的建置工具，仍不視為成功。
即使結束代碼為零，若缺少必要的建置工具，仍不視為成功。
已封存的 Python todo API 另有獨立的測試相依性缺陷：
其 requirements 宣告中未包含 `httpx`，因此測試收集在任何
測試或資料庫操作前就失敗。

### 外部單位層級建置佐證

以下原始碼路徑皆相對於固定的公開存放庫。語言
命令是在一次性 Linux 容器內、於列出的目錄中執行；
Java 命令則從存放庫根目錄執行。映像列使用
`docker build -f Dockerfile .` 以列出的公開內容脈絡建置，Docker 用戶端設定不含驗證資訊，且未將其通訊端掛載至
容器中。上游應用程式程式碼未作任何變更。Python Dockerfile 的複製操作
只調整了套件傳輸方式。
僅調整套件傳輸方式。
外部來源宣告的 SDK/基底/執行階段版本均已測試，並未
升級或認證符合本課程目前的本機版本基準。

| 單位 | 原始碼路徑 | 命令與結果 |
|---|---|---|
| Node todo 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但發生 npm 內部 exit-handler 錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| Node todo API | `src/api` | 安裝結果相同； `npm run build`: 結束代碼 127，缺少 prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` 及 `dotnet build Todo.Api.csproj -c Release --no-restore`: 兩者結束代碼皆為 0，出現兩則 nullable 警告 |
| C# SQL 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但發生內部錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| C# Function API | `src/api` | 使用相同的明確設定還原：結束代碼 0； `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: 結束代碼 0，包含產生的 WorkerExtensions 還原 |
| C# Function 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但發生內部錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| Python todo API | `src/api` | 預設 Docker 建置：PyPI TLS 失敗。使用鏡像的 `pip install -r requirements.txt -r requirements-test.txt`: 結束代碼 0； `pytest -s -q tests`: 匯入期間結束代碼 4，缺少 `httpx`。未成功建置使用鏡像的映像 |
| Python todo 網頁 | `src/web` | `npm ci --include=dev`: 結束代碼 0，但發生內部錯誤； `npm run build`: 結束代碼 127，缺少 `tsc` |
| Store Node | `node-service` | Dockerfile 建置：在 `npm install`處結束代碼 1；未產生映像 |
| Store Python | `python-service` | 使用鏡像的 Dockerfile 複製建置：結束代碼 0 |
| Store Go | `go-service` | 預設 Dockerfile 建置：結束代碼 0；網路隔離的本機 `GET /inventory?id=smoke` 回傳預期的預設回應 |
| AI Chat 合併映像 | `src` | 使用鏡像的 Dockerfile 複製：在 NodeSource/APT 設定階段結束代碼 1，當時已安裝 Python 相依性。獨立的 pnpm 引導程序因嚴格 TLS 而失敗；未進入前端建置 |
| AI Agents 合併映像 | `src` | 相同的映像建置階段與 pnpm 引導程序失敗；未進入前端建置 |
| Search 後端映像 | `app/backend` | 使用鏡像的 Dockerfile 複製建置：結束代碼 0；未執行前端、測試、掛鉤或雲端冒煙測試 |
| Contoso Chat API 映像 | `src/api` | 使用鏡像的 Dockerfile 複製建置：結束代碼 0；未進行推論/評估 |
| Java API 閘道 | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: 結束代碼 0，四項測試 |
| Java customers | `src/spring-petclinic-customers-service` | 使用相同的 Maven 命令，並搭配 `-pl spring-petclinic-customers-service`: 結束代碼 0，一項測試 |
| Java vets | `src/spring-petclinic-vets-service` | 使用相同的 Maven 命令，並搭配 `-pl spring-petclinic-vets-service`: 結束代碼 0，一項測試 |
| Java visits | `src/spring-petclinic-visits-service` | 使用相同的 Maven 命令，並搭配 `-pl spring-petclinic-visits-service`: 結束代碼 0，一項測試 |
| Java chat-agent | `src/spring-petclinic-chat-agent` | 使用相同的 Maven 命令，並搭配 `-pl spring-petclinic-chat-agent`: 結束代碼 0；未回報測試，也未呼叫模型 |

五個 todo 前端/npm 編譯失敗的 API 使用
`npm ci --include=dev` 並 `NODE_OPTIONS=--tls-max-v1.2` 仍啟用嚴格 SSL。兩個 AI
快速入門共用的 `npm install -g pnpm@10.6.0` 嘗試在 TLS 交握警示時以結束代碼 1 退出。語法檢查及已完成的
相依性安裝不計為成功的應用程式建置。
相依性安裝不計為成功的應用程式建置。

替代的 Python 來源為
`https://pypi.tuna.tsinghua.edu.cn/simple`，並在乾淨的建置工作區中明確選用
`--index-url` ；絕不設為永久的主機設定。
憑證驗證仍保持啟用。公開鏡像代表另一項
套件供應信任決策，並非用來傳送私人相依性或
應用程式資料的方式；請在自己的工作中使用組織核准的來源。

兩個 C# 建置都使用 .NET 8 SDK 容器及暫時性 `/workspace/NuGet.Config`
，其中套件來源清單僅包含 `https://www.nuget.org/api/v2/`.
Function 建置也將該來源明確傳入，以還原產生的
WorkerExtensions。這些暫時性設定未提交至上游。
成功編譯已封存的原始碼，不代表認可其執行階段支援。

未執行外部 AZD 掛鉤、雲端部署、模型呼叫、共用資料庫修改，
或具特權的執行階段測試。Java 編譯/測試無法認證其
容器映像或服務。Go HTTP 冒煙測試是此處唯一的外部服務
執行階段冒煙測試；其餘成功的檢查僅為建置/與測試。

### 外部部署計畫：Container Apps Store API

請在另行核准的區域中使用新的專用資源群組。基準配置需要
私人登錄、一个 Container Apps 環境、三個服務、Log Analytics、
Application Insights、Cosmos DB、orders 資料庫/容器及 Dapr 狀態。
Cosmos 容器的自動調整上限為 4,000 RU/。第一輪測試請停用選用的 API
Management，不要直接採用其 Bicep 預設值。

佈建前，先處理上游的登錄使用者名稱/與密碼參數
以及以 Cosmos 金鑰為基礎的狀態元件。建議使用範圍受限的受控識別登錄
提取功能，以及受支援的 Entra 型 Dapr 狀態存取。請勿將認證寫入
參數檔，也不要暗中修改外部範本後宣稱已驗證。
此計畫需要另行審查無密碼設定後，才能核准。
接著建置/並推送三個映像、驗證已審查的範本與預覽，
部署並測試 `/`, `/inventory?id=smoke`，以及明確核准的合成
訂單寫入/與讀取。所有資源均保留至使用者審查；只有在另行核准清理後，才刪除指定的
專用資源群組。

### 外部部署計畫：AI Chat 快速入門

請使用新的資源群組與 AI 專案，而非保留的課程專案。上游
基準配置包含 AI 帳戶/專案與聊天部署、Storage、登錄、
監控、Container Apps 環境/與應用程式、工作負載識別及角色授權。
Search 為選用項目，預設關閉。請確認上游模型/版本/容量
是否符合目前的區域型錄，不要假設其預設值仍適用。
是否仍合適。

執行前請審查 `preup` 環境驗證與 `postdeploy` 指令碼。確認區域、模型配額、角色指派權限及
`azd up`無金鑰工作負載存取；並保持停用 GenAI 內容記錄。完成範本
驗證後
預覽及明確核准部署後，測試 UI 根路徑與一項/合成
要求，並確認輸出完整。資源保留至 `/chat` 審查為止；清理須核准指定的資源群組，並確認包括軟刪除行為在內的處理方式。
審查為止；清理須核准指定的資源群組，並確認包括軟刪除行為在內的處理方式。

### 外部部署計畫：AI Agents 快速入門

請使用另一個新的資源群組/與位於固定 Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`允許區域內的專案，或 `westus3`)，並以目前的
代理程式/模型可用性為準。基準配置包含 AI 帳戶/專案、模型、
Storage、登錄、監控、一個 Container Apps 環境/與應用程式、工作負載
識別及角色授權。選用的 Search 與嵌入功能預設為關閉。
參數檔與 Bicep 的後備模型設定並不相同；請明確處理。

審查所有 AZD 掛鉤、停用訊息內容追蹤、驗證所選
模型/版本/SKU/容量，並在核准前準備僅建立資源的預覽。
接著佈建/使用已審查的 `azd up` 流程進行部署、測試 `/`，並操作
範例的 `/agent` 端點以合成輸入進行測試。代理程式評估或
紅隊工作流程屬於需另行付費的作業，並非自動執行的冒煙
檢查。資源與任何合成測試狀態都保留至審查為止；清理
需要另行授權指定的資源群組。

### 外部部署計畫：Search + OpenAI 示範

首先選擇託管目標：固定的 Bicep 預設值為 App Service，並使用
B1 方案，儘管 README 提到 Container Apps。初始計畫包含一個
新的 B1 方案、/Web App、Basic Search、OpenAI 聊天與/嵌入部署、Storage 及
監控。選用的 Speech、Cosmos 歷程記錄、評估與雲端擷取功能均保持關閉。
明確選取目前的模型名稱、版本、部署名稱、SKU 與
容量；其環境替代設定並非已驗證的部署預設值。

審查 AZD 掛鉤與索引行為，只使用產生的文件，並確認應用程式的 Search
、OpenAI/與 Storage 存取的 Entra 角色。/存取的 Entra 角色。完成區域檢查後，
驗證、/預覽及部署核准後，執行已審查的 `azd up`，驗證
`/`，並檢查含有預期引用的合成 `/chat` 回應。絕不可將
私人文件放入種子資料目錄。即使部署中斷，Search 仍可能產生費用。
專用資源群組保留供審查，並於稍後申請
核准指定範圍的清理。

### 外部部署計畫：Java on Container Apps

請在上游允許的區域中使用新的專用資源群組。基準配置包含
登錄、識別、VNet/子網路、Container Apps 環境、三個受控 Java
元件、五個應用程式服務、MySQL Flexible Server/資料庫、監控及
OpenAI。資料庫預設值為 Burstable B1ms、20 GB、七天備份且不啟用 HA。
選擇部署設定前，請先審查舊版嵌入預設值與過時映像是否符合目前的生命週期
及映像支援狀況。

首先處理另一項不一致：參數選用過時的預先建置 MCR
映像，而 `azure.yaml` 描述原始碼建置，且其自訂 `up` 工作流程
僅負責佈建。請明確選擇預先建置或從原始碼建置的映像；Maven 建置無法認證任一
路徑。核准前也須處理管理員密碼
引導設定及範圍過廣的 Azure 服務資料庫防火牆規則。
支援時優先採用無密碼的資料庫/啟動存取方式；本計畫未授權使用密碼
檔案或含有機密的命令列。完成這些
決定後，檢視 hooks、驗證/預覽環境、部署所選映像路徑，並
測試閘道及唯讀 Petclinic 路由。合成的聊天代理呼叫屬於
另一項模型檢查。保留所有內容供審查；後續清理必須
僅限於明確獲授權的群組，不得重複使用外部資源。

## 文件與涵蓋範圍界線

現有的連結檢查器單元測試套件已通過，嚴格的 MkDocs 工作坊建置也已
在隔離環境中還原 `requirements-dev.txt` 後通過。
最終的離線英文檢查顯示 **67 個檔案、725 個本機連結、零個失敗**;
其 272 個外部 URL 已列入清單，但未擷取。

英文篇章包含零散的 Bicep/YAML/Python 整合片段、手動
命令，以及獨立維護的外部範本。這些 **並非全都是
可獨立執行的應用程式**. 不要將每個圍欄程式碼區塊都當成指令碼執行
，也不要聲稱外部專案已通過這些本機測試驗證。既有的、日期為
11 月的審查仍屬歷史佐證，並非 12 月新執行的測試。

初次稽核盤點了根目錄 README、英文篇章、資源及工作坊中的程式碼區塊，發現
其中有 **42 個 Python 區塊**, 皆可由 Python 3.13 的
`ast.parse`。這只能檢查
語法，無法檢查匯入項目、服務相容性、缺少的周邊應用程式程式碼、憑證或執行階段行為。同一份盤點還包括 105 個 Bicep
片段、59 個 YAML 區塊及 474 個純 Bash 區塊；這些區塊並未批次執行。
Bash 設定
零售指令碼與 PowerShell 設定指令碼皆通過語法檢查。/初次稽核並未端對端建置 dev-container 映像的
功能；/後續結果會區分映像建置、工具可正常運作與 post-create
執行。
產生的

和 `translations/` 不會編輯。 `translated_images/` 此驗證紀錄不應包含有效憑證、環境傾印、帳戶識別碼或連線字串。
範例索引連結的十個外部儲存庫都可正常存取。其中五個
已封存：四個

連結以及
。現在已明確標示為 `todo-*` 歷史參考資料；根目錄的快速入門指南則使用持續維護的本機 Flask API。 `contoso-chat`上述固定版本的建置證據，並不能證明五個持續維護的
外部應用程式能夠端對端部署或執行。
外部應用程式能夠端對端部署或執行。
外部應用程式能夠端對端部署或執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->