# 範例驗證記錄

審查日期： **2026 年 12 月 10 日**. 本記錄會區分可執行的本機
應用程式與基建架構、示範課堂片段，以及
外部專案。成功建置或模擬測試並不能證明已部署。

## 計劃與發佈基準

1. 檢查公開發佈資料及支援的執行環境/模型生命週期。
2. 按需要更新四個本機應用程式及零售基建。
3. 執行重點應用程式測試、容器建置、基建驗證、
   英文連結檢查，以及嚴格工作坊建置。
4. 在驗證條件容許的情況下進行隔離的 Azure 測試，包括驗證、區域配額及網絡
   存取；明確記錄阻礙。
5. 提交提取要求前，檢查差異中是否包含憑證。

目前的 azd 穩定版本是
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
開發容器固定使用此核心 CLI 版本； `azd:0` 功能標籤則是
另一個版本。Foundry 套件的最低核心版本 **1.37.0**, 是
最低要求，並不表示這是最新版本。

1.40.2 版本會在 Bicep/Terraform
環境替換期間保留引號、反斜線及換行符。請為現有管道重新執行 `azd pipeline config` ，並
檢查重新產生的變數處理方式。擴充功能供應者支援
`azd infra generate` 屬於 <strong>預覽功能</strong>, ，並非這些範例的必要條件。

| 相依項目 | 已核對的目前版本 | 上游來源 |
|---|---|---|
| Python | 已測試應用程式映像中的 3.15.3 | [Python 下載](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js 發佈版本](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry 發佈套件 | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

登記處的中繼資料並不能證明已安裝相依項目。首次安裝相依項目時使用的索引
缺少近期的 OpenAI 版本。公開 PyPI 列出 3.66.0，但其 wheel
中繼資料/下載端點在驗證主機上 TLS 握手失敗。
同一個 **3.66.0 官方 GitHub 發佈標籤** 已成功安裝並通過
`pip check`、六項模擬回歸測試及即時推論。沒有停用任何憑證檢查。
標準 PyPI 安裝路徑仍取決於你的網絡能否
存取套件 CDN。

## 應用程式與基建測試矩陣

| 範例 | 範圍 | 驗證狀態 |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | 記憶體內 CRUD 應用程式 | Python 3.15 AMD64 映像、重點 CRUD 回歸測試、本機及已部署環境的實際 CRUD HTTP 測試、相依項目一致性、Bicep、azd 預覽及完整 Azure 部署均通過 |
| [微服務](../../../examples/container-app/microservices) | 閘道及唯讀產品 API | Node 26/Python 3.15 映像、重點回歸測試、實際 HTTP/故障復原、Bicep、Azure 預覽/部署、實際伺服器要求攝取，以及三項跨服務關聯操作均通過 |
| [資料庫](../../../examples/database-app) | Flask、ODBC、Azure SQL、App Service | 26 項容器回歸測試、原生 ODBC 18、非 root Gunicorn、Bicep/結構描述、Azure 預覽及 West US 3 部署均通過。兩次啟動程序、透過新連線驗證五項已保存產品及正確的 SQL 身分，以及實際的受管理身分 HTTP 讀取均通過 |
| [聊天](../../../examples/azure-openai-chat) | 本機 CLI、無密碼 Foundry 專案/模型 | 六項回歸測試、相依項目一致性、Bicep、Azure 範本驗證、azd 1.40.2 預覽/套件/佈建、即時推論及對話記錄均通過 |
| [零售](../../../examples/retail-multiagent-arm-template) | 基建及 hello-world 佔位項目 | 標準/單一區域 West US 3 部署及兩項佔位 HTTP 檢查均通過。後續測試：11 項模型/回應/私隱回歸測試及實際庫存/嵌入推論通過；下文詳述的完整多區域佈建仍受阻 |

聊天預設模型 `gpt-6.1-sol` (`2026-09-29`) 及零售庫存預設模型
`gpt-5.4-mini` (`2026-03-17`) 列於 `GenerallyAvailable` East US 2 的
目錄。零售嵌入使用 `text-embedding-3-small` 版本 `1`，而非舊版
Ada 嵌入模型。這是有日期的觀察結果，並非保證在
每個區域或訂閱中均可用。請分別檢查每個區域，並在佈建前排除
已棄用及/已停用的版本。

新的專用 Foundry 帳戶/專案/模型已成功佈建。實際的
無密碼 v1 推論傳回了所要求的字詞，並回報使用 31 個 token；
第二次要求亦正確使用先前的對話內容。帳戶回報
`disableLocalAuth: true`。沒有擷取或儲存 API 金鑰。

零售測試說明了為何 ARM 驗證成功及模型配額並非
容量預留：East US 2 Search 回報 `InsufficientResourcesAvailable`.
已檢查失敗的操作。取得明確的使用者批准後，另一項
West US 3 標準/單一區域測試隨即成功佈建。兩項測試的
佔位端點均已檢查，而完整重試中的 Search 資源
回報標準層佈建成功。這些初始測試並未
驗證多區域佈建、庫存/嵌入推論，亦未驗證可運作的
代理程式應用程式。下方的後續測試加入了實際庫存及嵌入呼叫，
但並未聲稱代理程式應用程式可運作。

完整的預設模型檢查亦發現實際設定缺陷：目前的
庫存模型在 West US 2 不存在，而所選區域的嵌入 SKU
在 France Central 不存在。現在預設使用 West US 3 作為庫存區域，並使用
`GlobalStandard` 作為嵌入區域。四個預設模型的/版本、/SKU 及總體
配額檢查在三個已設定區域均通過。全球處理並
不代表資料會保留在帳戶所在區域。

遙測更新不只是升級相依項目：SDK 必須在匯入 Web 架構之前啟動。Node 的 OpenTelemetry 遞移相依項目
亦需要採用文件所述且相容的 API
匯出器覆寫；隨意混用/不同世代的供應者會導致追蹤功能沒有作用。現在的實際 SDK span 回歸測試涵蓋了
這一點，而重新建置的 Azure 映像亦輸出了兩項服務的伺服器 span，並使用共用
操作 ID。簡單的 Flask 範例仍只輸出至 stdout；Insights 資源
不會自動為該應用程式進行檢測。
SQL 雲端測試發現兩項模擬讀取未能揭示的缺陷。

資料庫使用者必須對應至受管理身分的
用戶端 ID **，而 ODBC**, 連線必須擁有單一交易並明確提交。巢狀交易
先前會記錄成功，但不會保存結構描述、
`BEGIN TRANSACTION` 種子資料列或使用者。狀態回歸測試現已涵蓋提交及回滾。
重新建置的映像完成了兩次啟動程序；接着以新的管理員連線
確認恰有五筆已保存資料列，以及用戶端 ID SQL 使用者。已部署應用程式的
受管理身分傳回預期的健康狀態回應、五項具有準確 JSON 欄位及價格的
產品、相符的產品詳情，以及正確的
找不到產品 404 回應。SQL 僅限 Entra 驗證已啟用，
並已停用登記處管理員驗證。
第一個 SQL 區域回報

；取得明確批准後， `ProvisioningDisabled`West US 3 重試成功。驗證主機的 HTTPS Proxy 位址亦
與其 SQL 連線位址不同。啟動程序只允許 SQL 實際觀察到的確切用戶端
位址；沒有公開任何 token、位址或原始連線錯誤。
專用 Foundry 資源依照使用者要求保留，並可能繼續產生費用。其餘六個測試資源群組的清理
已獲授權並提交。現已確認原有六個暫存群組全部不存在，

包括先前仍待處理的微服務群組。後續零售
資源最初保留作審查；其後獲得另外批准的
清理現已完成，並已確認該群組不存在。未使用的
後備群組亦已確認不存在。專用聊天 Foundry 資源
仍予保留。沒有針對任何無關資源群組進行操作。
後續測試範圍及安全部署計劃
後續測試使用產生的測試文字及乾淨的公開來源，而非私人
應用程式資料。公開證據包括套件版本、公開提交 ID、

## 檢查及結果；不包括憑證、私人端點、帳戶及

資源識別碼、原始環境傾印、模型文字及向量值。
建置及本機測試與雲端部署分開處理。以下五項外部
部署計劃均
未有執行或獲批准佈建；

每項都需要重新檢查服務可用性、配額、權限及私隱。
實際零售庫存及嵌入呼叫 **隔離的多區域嘗試在 West US 3 建立了庫存部署，**; 並在 France Central 建立了嵌入部署。庫存模型正確
回答了一個虛構產品

### SKU 問題，並完成回應及回報正數

token 用量。嵌入模型傳回兩個索引唯一、有限且非零的
向量，每個有
1,536 個維度/，並回報正數用量。兩項呼叫均在程序記憶體中使用短效
Entra token；沒有擷取 API 金鑰。
標準 East US 2 架構在 ARM 驗證及僅建立預覽成功後，仍遇到 Search 容量故障。 <strong>其後明確批准的</strong>, West US 3 後備方案受到服務端佈建限制阻止；
沒有建立後備群組。之後停止所有佈建嘗試。Azure

支援團隊必須解決該限制；更換身分、區域或 API
並非解決方法。
應使用者要求，兩項原始 ARM 協調作業均已取消，並確認
取消完成。已完成的後續資源最初保留作
審查。其後使用者批准只刪除剩餘的
零售驗證群組，並明確要求保留專用聊天 Foundry 群組。

零售群組已完成刪除，其後明確檢查確認
該群組已不存在。保留的 Foundry 群組仍然存在；原有六個 `Canceled`暫存群組及未使用的後備群組亦已檢查並確認不存在。
最後檢查為唯讀：沒有重新提交刪除、沒有清除軟刪除項目，
亦沒有嘗試額外佈建。保留的 Foundry
資源仍可能產生費用；已刪除資源的帳單記錄可能會延遲更新。
新建主要
評分器帳戶及完整多區域架構仍
未獲認證。
保留的聊天 Foundry 部署並非本次操作目標。
可重複使用的

合成冒煙測試工具/要求四個部署全部存在，任何一項缺少即會失敗。其回應、
**嵌入形狀、HTTPS 目的地、拒絕重新導向及錯誤資料遮蔽檢查**. 均由零售測試套件涵蓋。若 HTTP 成功，但未傳回已完成的預期

文字、正數用量或所需向量形狀，便不算通過。 [完整開發容器映像建置](../../../examples/retail-multiagent-arm-template/verify_inference.py)
完整功能映像在
Python 3.15 Bookworm
上成功建置。
Trixie 測試揭示了兩項設定缺陷：Docker 功能需要

### 選擇 Docker CE

，而發行版的 Azure CLI 套件則 <strong>有</strong>. 匯入問題。Bookworm 會使用 Microsoft 的 Azure CLI
套件及其獨立 Python 環境；CLI 與應用程式不需要
使用相同的直譯器版本。亦已調整可選的 Node 套件安裝方式， (`moby: false`)以避免走上不必要且會失敗的 npm 登記處路徑。
完成的映像 `monitor` 回報應用程式 Python 版本 `rdbms` Azure CLI 版本
以及 CLI 的
套件所附 Python 版本。
開發容器映像的 Python 修補版本與

另行測試的 3.15.3 應用程式映像不同；相同的次版本標籤
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
並不代表修補版本完全相同。 **3.15.2**, 在此驗證網絡上， **2.94.1**, 預設的建立後指令仍因公開 PyPI 檔案主機 TLS 握手而失敗。
使用明確選取且經憑證驗證的 **3.14.10**. 公開鏡像後，建立後步驟及嚴格工作坊編譯均通過。該次執行中，
MySQL 說明及實際 Bicep 編譯
亦通過。鏡像為選擇性設定，並未寫入預設設定；請參閱

開發容器指南 **。沒有停用任何憑證驗證。
建置使用匯出的公開程式碼檢出副本，不含 Git**. 雲端狀態、使用者設定檔、
SSH 代理程式、登記處驗證、私人環境檔案或掛載的
主機 Docker socket。沒有執行具特權的容器。Docker 功能安裝 `az monitor --help`及用戶端工具均有涵蓋；具特權的 Docker-in-Docker daemon 行為，以及
VS Code
Codespaces 互動式啟動 [均未經這些檢查](../docs/chapter-01-foundation/dev-containers.md).
認證。

外部來源固定版本及驗證範圍/外部後續測試使用以下確切的公開提交版本，而非浮動分支。
‏
‏
‏
‏/‏ **‏** ‏

### ‏

‏
分母為 **20 個可部署應用程式單位**: 個別宣告的
服務會分開計算，而合併的 API/前端映像只計算一次。
原始碼編譯、容器映像建立、本機 HTTP smoke 測試及 Azure
部署屬於不同的證據級別；每一項都不能取代下一項。

| 外部存放庫 | 已封存 | 單位 | 固定的公開提交版本 |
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

無論建置是否成功，已封存的原始碼都只作為歷史參考。以下五項計劃只適用於仍受維護的參考項目，並不
授權執行雲端作業或修改其上游程式碼。
（保留）

**20 項單位級檢查中有 11 項已完成:** 4 個容器映像、2 個 C# API
個版本編譯，以及 5 個 Java 模組建置/測試 (7 項測試通過).
只有 Go 映像使用預設套件路徑；其餘 3 個成功建立的
映像使用明確指定的公開 Python 鏡像。兩個 C# API 都需要使用
另一個官方 NuGet v2 端點。這 11 項並非端到端應用程式
或 Azure 部署測試通過。Search 的結果只涵蓋其後端映像，並不包括
前端封裝或部署掛鈎。

其餘 **9 個單位未能完成**. 預設 Python 下載遇到
公開檔案主機的 TLS 問題；npm 仍出現內部安裝錯誤，或在啟用憑證驗證並選用 TLS 1.2 時發生 TLS 失敗。npm 的結束代碼為
零時，如果缺少必要的建置工具，我們不會視為成功。
（保留）
已封存的 Python todo API 另有獨立的測試相依性缺陷：
其 requirements 宣告中漏了 `httpx`，因此測試收集在任何
測試或資料庫操作開始前便已失敗。

### 外部單位級建置證據

以下來源路徑皆相對於固定版本的公開存放庫。語言
命令在臨時 Linux 容器內、於所列目錄中執行；
Java 命令則在存放庫根目錄執行。映像項目指的是從
`docker build -f Dockerfile .` 所列的公開內容位置建置，使用
未把 Docker socket 掛載至容器的空白驗證 Docker 用戶端設定。沒有修改任何上游應用程式程式碼。Python Dockerfile 的複製建置只
調整了套件傳輸方式。
（保留）
外部來源宣告的 SDK/基底/執行階段版本均經過測試，並未
現代化，也未獲認證符合本課程目前的本機發布基準。

| 單位 | 原始碼路徑 | 命令及結果 |
|---|---|---|
| Node 待辦事項網頁 | `src/web` | `npm ci --include=dev`：結束代碼 0，但出現 npm 內部 exit-handler 錯誤； `npm run build`：結束代碼 127，缺少 `tsc` |
| Node 待辦事項 API | `src/api` | 安裝結果相同； `npm run build`：結束代碼 127，缺少 prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` 及 `dotnet build Todo.Api.csproj -c Release --no-restore`：兩者結束代碼皆為 0，並有兩個 nullable 警告 |
| C# SQL 網頁 | `src/web` | `npm ci --include=dev`：結束代碼 0，但出現內部錯誤； `npm run build`：結束代碼 127，缺少 `tsc` |
| C# Function API | `src/api` | 使用相同的明確設定還原套件：結束代碼 0； `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`：結束代碼 0，包括還原產生的 WorkerExtensions |
| C# Function 網頁 | `src/web` | `npm ci --include=dev`：結束代碼 0，但出現內部錯誤； `npm run build`：結束代碼 127，缺少 `tsc` |
| Python 待辦事項 API | `src/api` | 預設 Docker 建置：PyPI TLS 失敗。透過鏡像執行的 `pip install -r requirements.txt -r requirements-test.txt`：結束代碼 0； `pytest -s -q tests`：匯入期間結束代碼 4，缺少 `httpx`。沒有成功建立透過鏡像的映像 |
| Python 待辦事項網頁 | `src/web` | `npm ci --include=dev`：結束代碼 0，但出現內部錯誤； `npm run build`：結束代碼 127，缺少 `tsc` |
| Store Node | `node-service` | Dockerfile 建置：在 `npm install`時結束代碼 1；沒有映像 |
| Store Python | `python-service` | 透過鏡像複製的 Dockerfile 建置：結束代碼 0 |
| Store Go | `go-service` | 預設 Dockerfile 建置：結束代碼 0；網絡隔離的本機 `GET /inventory?id=smoke` 傳回預期的標準回應 |
| AI Chat 合併映像 | `src` | 透過鏡像複製的 Dockerfile：在 NodeSource/APT 設定階段（Python 相依套件安裝後）結束代碼 1。獨立的 pnpm 引導程序因嚴格 TLS 而失敗；未進入前端建置 |
| AI Agents 合併映像 | `src` | 相同的映像建置階段及 pnpm 引導程序失敗；未進入前端建置 |
| Search 後端映像 | `app/backend` | 透過鏡像複製的 Dockerfile 建置：結束代碼 0；未執行前端、測試、掛鈎及雲端 smoke 測試 |
| Contoso Chat API 映像 | `src/api` | 透過鏡像複製的 Dockerfile 建置：結束代碼 0；未進行推論/評估 |
| Java API 閘道 | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`：結束代碼 0，4 項測試 |
| Java customers | `src/spring-petclinic-customers-service` | 使用 `-pl spring-petclinic-customers-service`的相同 Maven 命令：結束代碼 0，1 項測試 |
| Java vets | `src/spring-petclinic-vets-service` | 使用 `-pl spring-petclinic-vets-service`的相同 Maven 命令：結束代碼 0，1 項測試 |
| Java visits | `src/spring-petclinic-visits-service` | 使用 `-pl spring-petclinic-visits-service`的相同 Maven 命令：結束代碼 0，1 項測試 |
| Java chat-agent | `src/spring-petclinic-chat-agent` | 使用 `-pl spring-petclinic-chat-agent`的相同 Maven 命令：結束代碼 0；沒有回報測試，也沒有呼叫模型 |

5 個待辦事項前端/npm 編譯失敗的 API 使用了
`npm ci --include=dev` ，並且 `NODE_OPTIONS=--tls-max-v1.2` 仍啟用了嚴格 SSL。兩個 AI
快速入門共用的 `npm install -g pnpm@10.6.0` 嘗試因 TLS 握手警示而以結束代碼 1 退出。語法檢查及已完成的
相依套件安裝不計作成功的應用程式建置。
（保留）

採用的替代 Python 來源是
`https://pypi.tuna.tsinghua.edu.cn/simple`，並在乾淨的建置工作區中明確選用
`--index-url` ，而非設為永久的主機設定。
憑證驗證一直保持啟用。選用公開鏡像屬於獨立的
套件供應信任決策，並非傳送私人相依套件或
應用程式資料的方法；請在自己的工作中使用組織核准的來源。

兩個 C# 建置使用 .NET 8 SDK 容器及臨時的 `/workspace/NuGet.Config`
其套件來源清單只包含 `https://www.nuget.org/api/v2/`.
Function 建置亦將該來源明確傳入，供其產生的
WorkerExtensions 還原使用。這些臨時設定沒有提交至上游。
成功編譯已封存的原始碼，並不代表認可其執行階段支援。

沒有執行外部 AZD 掛鈎、雲端部署、模型呼叫、共用資料庫修改
或具特權的執行階段測試。Java 編譯/測試不能認證其
容器映像或服務。這裏唯一的外部服務執行階段 smoke 測試是 Go HTTP smoke 測試；其餘成功的檢查
只涉及建置/測試。

### 外部部署計劃：Container Apps Store API

在另行核准的區域中使用全新專用資源群組。基準配置需要
私人登錄、1 個 Container Apps 環境、3 個服務、Log Analytics、
Application Insights、Cosmos DB、訂單資料庫/容器及 Dapr 狀態。
Cosmos 容器的自動調整上限為 4,000 RU/。首次測試時，請停用選用的 API
Management，不要直接採用其 Bicep 預設值。

佈建前，先處理上游登錄的使用者名稱/及密碼參數
和以 Cosmos 金鑰為基礎的狀態元件。優先使用範圍受限的受控識別登錄
提取功能，以及受支援的 Entra 型 Dapr 狀態存取。不要將憑證寫入
參數檔，也不要暗中修改外部範本後宣稱已通過驗證。
批准此計劃前，須另行審查無密碼設定。
接着建置/並推送 3 個映像、驗證已審查的範本及預覽，
進行部署和測試 `/`, `/inventory?id=smoke`，以及明確核准的合成
訂單寫入/與讀取。所有資源都保留至使用者審查；只有在另行核准清理後，才刪除指定的
專用資源群組。

### 外部部署計劃：AI Chat 快速入門

使用新的資源群組及 AI 專案，而非保留的課程專案。上游
基準配置包括 AI 帳戶、/專案及聊天部署、Storage、登錄、
監控、Container Apps 環境、/應用程式、工作負載識別及角色授權。
Search 為選用功能，預設關閉。請核對上游模型/版本/容量
是否符合目前的區域目錄，不要假設預設值仍然合適。
（保留）

執行前請審查 `preup` 環境驗證及 `postdeploy` 指令碼
`azd up`。確認區域、模型配額、角色指派權限及
無金鑰工作負載存取；保持停用 GenAI 內容記錄。範本
驗證/和預覽完成並明確批准部署後，測試 UI 根路徑及一項
合成 `/chat` 請求，並確認已取得完整輸出。新資源須保留至
審查；清理須核准指定資源群組，並考慮軟刪除行為。

### 外部部署計劃：AI Agents 快速入門

使用另一個新的資源群組及/專案，並選擇固定版本 Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`所允許的區域，或 `westus3`)，並須符合目前的
代理程式/模型供應情況。基準配置包括 AI 帳戶、/專案、模型、
Storage、登錄、監控、1 個 Container Apps 環境、/應用程式、工作負載
識別及角色授權。選用的 Search 和 embeddings 預設關閉。
參數檔與 Bicep 的後備模型設定並不相同；須明確處理。

審查所有 AZD 掛鈎、停用訊息內容追蹤，並驗證所選的
模型/版本/SKU/容量，並在批准前準備只建立資源的預覽。
然後佈建/並使用已審查的 `azd up` 流程進行部署及測試 `/`，再執行
範例的 `/agent` 端點並輸入合成資料。代理程式評估或
紅隊工作流程屬於獨立且需要付費的操作，並非自動執行的 smoke
檢查。資源及任何合成測試狀態都須保留至審查；清理
需要另行授權指定資源群組。

### 外部部署計劃：Search + OpenAI 示範

首先選擇託管目標：固定版本的 Bicep 預設使用 App Service 和
B1 方案，儘管 README 提及 Container Apps。初始計劃包括 1 個新的
B1 方案、/Web App、Basic Search、OpenAI 聊天及/embedding 部署、Storage 及
監控。保持選用的 Speech、Cosmos 歷史記錄、評估及雲端擷取功能關閉。
明確選擇目前的模型名稱、版本、部署名稱、SKU 及
容量；其環境替換值並非經驗證的部署預設值。

審查 AZD 掛鈎及索引行為，只使用產生的文件，並確認應用程式存取 Search、
OpenAI 及/Storage 所需的 Entra 角色。/完成區域檢查後，
驗證/預覽並批准部署，再執行已審查的 `azd up`，驗證
`/`，並檢查合成的 `/chat` 回應是否包含預期的引文。切勿把
私人文件放入種子資料目錄。即使部署中斷，Search 仍可能產生費用。
保留專用資源群組以供審查，並在稍後
申請核准清理指定範圍。

### 外部部署計劃：Java on Container Apps

在上游允許的區域中使用全新專用資源群組。基準配置包括
登錄、識別、VNet/子網路、Container Apps 環境、3 個受管理的 Java
元件、5 個應用程式服務、MySQL Flexible Server/資料庫、監控及
OpenAI。資料庫預設值為 Burstable B1ms、20 GB、備份保留 7 日，並且不設高可用性。
選擇部署設定前，先根據目前的生命週期
及映像支援情況，審查舊有的 embedding 預設值及過時映像。

先處理另一個不一致之處：參數選用過時的預建 MCR
映像，但 `azure.yaml` 描述的是原始碼建置，而其自訂 `up` 工作流程
只會佈建。請明確選擇預建或由原始碼建置的映像；Maven 建置都不能認證這兩種
方式。批准前，亦須處理管理員密碼
引導程序及範圍過廣的 Azure 服務資料庫防火牆規則。
優先採用無密碼資料庫/引導存取（如有支援）；此計劃不授權使用任何密碼
檔案或包含密鑰的命令列。作出這些
決定後，審查 hooks、驗證/預覽、部署所選的映像路徑，並
測試閘道及唯讀 Petclinic 路由。模擬聊天代理呼叫
屬於獨立的模型檢查。保留所有資料以供審查；日後的清理工作必須
僅限於獲明確授權的群組，不得清理重用的外部資源。

## 文件及涵蓋範圍界限

現有的連結檢查器單元測試套件已通過，嚴格模式的 MkDocs 工作坊建置
亦在隔離環境中還原 `requirements-dev.txt` 後通過。
最後的英文離線檢查報告顯示 **67 個檔案、725 個本機連結，零失敗**;
其 272 個外部 URL 已列入清單，但未有擷取。

英文章節包含部分 Bicep/YAML/Python 整合片段、手動
命令及獨立維護的外部範本。它們 **並非全部
都是可獨立執行的應用程式**. 不要將每個圍欄程式碼區塊作為指令碼執行，
亦不要聲稱外部專案已由這些本機測試驗證。現有註明日期的
11 月審查仍屬歷史證據，並非新執行的 12 月測試。

初次審核對根目錄 README、英文章節、
資源及工作坊的圍欄程式碼區塊清查發現 **42 個 Python 區塊**, 全部都可由 Python 3.13 的
`ast.parse`解析。這只檢查
語法，不檢查匯入項目、服務相容性、缺少的周邊應用程式
程式碼、憑證或執行時行為。同一份清查亦包括 105 個 Bicep
片段、59 個 YAML 區塊及 474 個純 Bash 區塊；它們並未被大量執行。
Bash 設定/零售指令碼及 PowerShell 設定指令碼均通過語法檢查。
初次審核並未端到端建置開發容器映像/功能；
後續結果會區分映像建置、工具能否運作，以及建立後
的執行情況。

產生的 `translations/` 及 `translated_images/` 不會被編輯。
此驗證記錄不應包含任何實際憑證、環境傾印、帳戶識別碼或連線
字串。

範例索引連結的十個外部儲存庫均可解析。當中五個已
封存：四個 `todo-*` 連結及 `contoso-chat`。它們現已明確列為
歷史參考資料；根目錄快速入門使用的是持續維護的本機 Flask API。
上述固定版本的建置證據並不能證明這五個持續維護的
外部應用程式能夠端到端部署或執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->