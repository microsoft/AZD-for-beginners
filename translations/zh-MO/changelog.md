# 變更日誌 - AZD 初學者指南

## 簡介

本變更日誌記錄 AZD 初學者指南儲存庫中所有值得注意的變更、更新和改進。我們遵循語義化版本原則，並維護此記錄，協助使用者了解各版本之間的變更。

## 學習目標

閱讀本變更日誌後，你將能夠：
- 了解新增的功能和內容
- 了解現有文件的改進之處
- 追蹤錯誤修正和更正，以確保內容準確
- 了解學習教材隨時間的演進

## 學習成果

閱讀變更日誌項目後，你將能夠：
- 識別可供學習的新內容和資源
- 了解哪些章節已更新或改進
- 根據最新教材規劃學習路徑
- 為未來的改進提供意見和建議

## 版本歷程

### [Unreleased] - 2026-12-10

#### 範例現代化與驗證
- 記錄了 azd **1.40.2**, 目前本機應用程式依賴項，以及目前核心版本與 Foundry 套件最低版本之間的差異。
- 將四個本機應用程式現代化，並驗證其文件所述的 Azure 支援行為：Flask CRUD、閘道/產品請求及關聯遙測、使用正確受控識別的 SQL 持續性，以及具備對話歷程記錄的無密碼聊天。
- 更正了零售模型/版本/SKU 預設值，並新增以合成 Entra 資料為基礎的推論檢查器，具備已完成回應、精確答案、嵌入形狀、重新導向及私人錯誤防護。在文件 CI 中執行了 11 項零售回歸測試，無須 Azure 認證。
- 建置了完整的 Bookworm 開發容器功能映像，並修正 Docker 功能、Node 套件選擇性安裝及 Azure CLI 封裝問題。
- 固定了十個外部儲存庫的版本，並記錄全部 20 項元件結果：四個映像、兩項 C# API 編譯及五項 Java 模組建置/測試檢查已完成；九個單元仍受阻。

#### 文件與學習路徑
- 連結了 [範例驗證記錄](examples/VALIDATION.md) 於課程及章節入口處提供連結，並將歷史章節審閱與新執行的範例檢查分開。
- 更新了 [學習指南](resources/study-guide.md) 及初學者快速入門指南，改用持續維護的 Flask 範例，而非已封存的待辦事項範本。
- 明確區分可執行的本機應用程式、零售佔位範例、外部原始碼建置、模型推論及正式環境就緒工作。
- 記錄了五個獨立的外部部署計劃、僅使用合成輸入、無密碼驗證，以及明確的清理責任。

#### 限制與私隱
- 由於服務容量及服務端佈建限制，完整的多區域零售佈建仍受阻。成功的庫存/嵌入推論並不代表完整零售應用程式已獲認證。
- 開發容器預設的建立後步驟遇到公用 PyPI TLS 失敗；明確指定並驗證憑證的鏡像路徑則通過。尚未測試具特權的 Docker-in-Docker 執行環境及互動式 Codespaces 啟動。
- 外部建置檢查使用乾淨的公用來源，並明確標示替代公用套件傳輸方式；沒有使用外部雲端部署、私人資料、儲存的 API 金鑰或密碼。
- 公開記錄不包括私人帳戶/資源識別碼、端點值、環境傾印、權杖、模型輸出及向量。已封存的參考資料和較舊的變更日誌項目仍屬歷史記錄，並非目前的部署建議。
- 另行核准的零售資源清理已完成，並明確驗證資源群組已不存在。專用聊天 Foundry 群組仍然存在並予以保留；原有臨時群組及未使用的後備群組均已不存在。未有重新提交任何刪除操作，也未刪除任何無關資源或清除軟刪除資料。

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 擴充功能 1.0 現已正式推出

該 `microsoft.foundry` 1.0 套件已 <strong>正式推出並正式上市</strong>, 如 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)所公布。課程現時教授已正式推出的 GA 工作流程，而非即將推出的版本。使用 AZD 開始 **1.37.0 或更新版本** 以及 `azd ext install microsoft.foundry`.

#### 本課程更新內容
- 英文指南以 GA 套件作為預設安裝方式，並說明七個各自獨立版本化的核心擴充功能。
- 一個 [代管代理程式操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 介紹上游 Python Agent Framework Responses API 範例、目前版本的 uv、Python 3.13 以上版本、新/和現有專案選擇、模型重用，以及審閱 `azure.yaml`.
- 本機到雲端工作流程涵蓋 Agent Inspector 測試、Azure 支援的模型呼叫成本、遠端程式碼建置、已部署的叫用、雲端追蹤、部署預覽、記錄及診斷。
- 獨立的評估指南涵蓋產生和審閱資料集/評分準則、設定指定的評估、註冊資產，以及檢查結果。較舊的評估/最佳化指示仍屬遷移歷程記錄，並非目前的版本基準。
- Foundry CI/CD 指南涵蓋執行器擴充功能安裝、經驗證的部署、評估資產/存取權限，以及明確的品質閘門。
- 清理指南區分新建立和重用的 Foundry 專案。工作坊連結至獨立的 GA 練習，但不會取代其範例專屬測試。
- 課程導覽、學習目標、設定先決條件、速查表、常見問題及學習指南均已反映 GA 工作流程。產生的翻譯不會經過人工編輯。

#### 審閱範圍
- 內容根據 GA 公告、相關 Microsoft Learn 指南及上游範例設定編寫。未進行即時 Azure 佈建、部署、模型叫用或評估。
- 套件 GA 並不代表所有選用功能、獨立擴充功能或 SDK 均已 GA，也不代表範例已獲認證可用於正式環境。

### [v3.24.0]- 2026-11-04

#### 已修正
- 修復英文課程導覽、移動頁面的路徑、遺失的錨點及過時的外部參考資料，包括第 2 章連往正式環境 AI 指南的連結。
- 根據已發布的 AZD 1.37.2、agents 1.0.0-beta.23 及 evaluations 1.0.0-beta.2，審閱目前指南。記錄了個別的 `azd ai eval` 工作流程及最佳化設定遷移。
- 更正了不受支援的 CLI 旗標、驗證界線、純文字環境/機密指南、基礎結構更新、模型設定及具破壞性的復原範例。
- 根據目前的 AI Agents 範例更新工作坊，包括實際掛鉤、設定輸入、評估測試、紅隊測試入口及可觀測性。
- 更正範例實作說明，並修復相關應用程式/基礎結構/設定問題。零售架構資料已明確標示，與完整可運作的應用程式有所區別。
- 恢復 CodeQL 語言矩陣，為開發容器選用受支援的 Node.js 24，並讓設定驗證器回報版本指令失敗。

#### 新增
- 僅限英文的離線連結/錨點檢查器、回歸測試，以及亦會以嚴格模式建置工作坊的文件工作流程。產生的翻譯和已翻譯圖片均不包括在內。

#### 驗證範圍
- 原始碼、語法、設定、本機行為及網絡連結檢查，並不能證明可即時部署至 Azure、符合配額、具備 RBAC 權限、提供區域模型、符合計費要求、安全合規要求或適用於正式環境。
- 以下較舊的項目是歷史記錄，並非目前的指令或版本指示。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：版本時效性更新
**此版本重新驗證課程所依據的版本，包括 `azd` `1.27.1` (2026 年 7 月的最新穩定版本) 以及目前的預覽版 AI 代理程式擴充功能 `azure.ai.agents` `1.0.0-beta.5`，在 1.26.0、1.27.0 及 1.27.1 版本推出後，更新所有「已根據……驗證」標記.**

#### 變更
- **✅ 已更新驗證基準** 由 `azd 1.25.6` (2026 年 6 月) 至 `azd 1.27.1` (2026 年 7 月) 涵蓋根目錄 README、所有章節 README、第 1 章開發容器課程 (包括固定版本範例)、第 4 章自訂範本課程、第 5 章多代理程式課程，以及工作坊文件
- **🤖 已更新第 2 章基準** 由 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.27.1` 涵蓋 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`，以及 `microsoft-foundry-integration.md`；驗證備註日期已更新為 2026-07-13
- **🧩 AI 代理程式擴充功能已升級** 由 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 至目前的 `1.0.0-beta.5` 版本，更新第 2 章 README 及 `agents.md`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新至 `1.27.1`

#### 相關 azd 版本備註 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** 支援 Azure Functions 使用 Flex Consumption、每租用戶訂閱篩選器，以及獨立的擴充功能套件 `azd config sub-filter` ，以及 (`azd x pack --bundle`)，並支援 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 以模型建立 Azure AI Foundry 專案/直接建立代理程式 `azure.yaml` (不使用 Bicep/不使用 Terraform 初始化)，以及支援將容器部署至 App Service (`host: appservice` + `language: docker`)，直接 `-s/--source` 用於 `azd extension` 指令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 旗標，用於 `azd extension install`從目錄中排除已棄用的模型/預設配額提示，以及多項錯誤修正

#### 已更新的檔案
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### 初學者內容補足 #2：範本撰寫、開發容器、Pulumi、Azure DevOps、服務主體等
**此版本補足 azd-coverage 分析指出的其餘中階內容：如何撰寫及發布自己的範本、可重現的開發容器/Codespaces 環境、Pulumi 基礎結構提供者、Azure DevOps CI/CD 操作指南、服務主體驗證、主機選擇指南 (AKS/Spring Apps), `azd restore`/`azd package` 說明、掛鉤錯誤處理，以及團隊/共用環境實務.**

#### 新增
- **🧱 第 4 章新課程** `docs/chapter-04-infrastructure/custom-templates.md` — 撰寫自己的 azd 範本：必要結構 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 欄位、使用以下項目參數化基礎結構： `uniqueString()` 資源權杖及 `azd-env-name` 標籤、使用以下項目進行本機測試： `azd init --template <local-path>`、發布至 GitHub，並提交至 Awesome AZD 展示庫
- **📦 第 1 章新課程** `docs/chapter-01-foundation/dev-containers.md` — 使用 Dev Containers 和 GitHub Codespaces 建立可重現的 azd 環境：最精簡的 `.devcontainer/devcontainer.json` 使用官方 `ghcr.io/azure/azure-dev/azd` 功能、特定語言的功能、 `docker-in-docker` 供容器主機使用的 `azd auth login --use-device-code` 供遠端登入使用的
- **🧩 使用 Pulumi 搭配 azd** 一節，位於 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`、Pulumi 資料夾配置、對應至 azd 環境的堆疊，以及必要輸出/標籤，以及相同的 `azd up` / `azd down` 工作流程
- **🎯 主機選擇指南** 位於 `docs/chapter-04-infrastructure/provisioning.md` — 為初學者提供易懂的比較，涵蓋 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`，以及 `springapp`，並提供何時選用 AKS 或 Azure Spring Apps 的指引
- **🛠️ Azure DevOps CI/CD 操作指南** 位於 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`、使用工作負載識別聯合的服務連線 (OIDC)、產生的 `azure-dev.yml`，以及變數群組設定
- **🔑 服務主體 (模式 4)** 新增至 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`、非互動式 `azd auth login` 使用用戶端密碼，或使用聯合/OIDC 認證、使用時機及安全的認證儲存方式
- **🪝 掛鉤錯誤處理** 小節，位於 `docs/chapter-04-infrastructure/deployment-guide.md` — 結束代碼及 `set -e`, `continueOnError`，使用以下項目獨立測試掛鉤： `azd hooks run`、作業系統專屬殼層，以及 `--debug`
- **👥 團隊 / 共用環境** 一節，位於 `docs/chapter-03-configuration/configuration.md` — 哪些內容放在 `.azure/`、哪些內容應加入 gitignore、每位開發人員各自的環境、 `azd env list`/`select`，以及在 CI 中提供環境值/CD
- **🧰 `azd restore` 並擴展 `azd package`** 說明見 `resources/cheat-sheet.md` — 還原相依項目並建置可部署的成品，而不進行部署

#### 已變更
- **🧭 第 4 章課程表** 已更新，加入新的「編寫自己的範本」課程 (第 3 課)
- **🧭 第 1 章課程表** 已更新，加入新的「開發容器與 Codespaces」課程 (第 5 課)；導覽頁尾已互相連結 `bring-your-own-app.md` 及 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初學者缺漏補足：多代理程式實作課程、「自備應用程式」、Terraform 及 CI/CD 逐步講解
**此版本加入兩個全新實作課程，補足初學者指南中最重要的缺漏 (可部署的多代理程式逐步講解，以及將 azd 加入現有應用程式)、適合初學者的 hooks 介紹、Terraform 搭配 azd 章節、逐步講解 GitHub Actions 管道、介紹新的預覽擴充功能，以及明確的部署驗證檢查清單.**

#### 新增
- **🤝 第 5 章全新課程** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 完全實作、可部署的雙代理程式逐步講解 (協調器 + 專家代理程式) 使用真實範本 (`contoso-creative-writer`)，涵蓋何時使用多代理程式、 `azd up` 工作流程、了解已部署的資源、跨代理程式追蹤、自訂及清理
- **📦 第 1 章全新課程** `docs/chapter-01-foundation/bring-your-own-app.md` — 如何將 azd 加入現有專案，並使用 `azd init` (「在目前目錄中使用程式碼」)、了解 `azure.yaml` 及 `infra/`, `azd infra generate`、主機偵測，以及使用以下項目進行部署： `azd up`
- **🌐 Terraform 搭配 azd** 章節已加入 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` 資料夾配置、必要的 `AZURE_*` 輸出及 `azd-env-name` 標籤，以及相同的 `azd up` / `azd down` 工作流程 (填補了先前雖聲稱支援 Terraform，卻只展示 Bicep 的缺漏)
- **⚙️ GitHub Actions 逐步講解** 章節 `docs/chapter-08-production/production-ai-practices.md` — 從 GitHub 儲存庫到自動部署： `azd pipeline config`、OIDC 聯合認證 (無需儲存機密)、產生的 `azure-dev.yml`，以及機密與變數的使用指引
- **🪝 適合初學者的「初次接觸 hooks？」介紹** 章節 `docs/chapter-04-infrastructure/deployment-guide.md` — 介紹 hook 的用途、hook 階段表、簡單的第一個 hook，以及如何手動執行 hooks： `azd hooks run`
- **✅ "「驗證部署」檢查清單** 已加入以下項目的步驟 5： `docs/chapter-01-foundation/first-project.md` — 冒煙測試、健康端點檢查，以及明確的成功標準
- **🧩 新預覽擴充功能介紹** `azure.ai.skills` 及 `azure.ai.connections` (其用途，以及何時使用) 章節 `docs/chapter-08-production/production-ai-practices.md`

#### 已變更
- **🧭 第 5 章課程表** 已更正： `multi-agent-basics.md` 現為第 1 課 (唯一完全實作的課程)，並如實標明第 2 課位於第 6 章，而 Retail 情境是架構藍圖，並非一鍵即可使用的範本
- **🧭 第 1 章課程表** 現已加入新的「自備應用程式」課程 (第 4 課)
- **🔗 導覽頁尾** 已更新： `first-project.md` 現已連結至 `bring-your-own-app.md`

#### 已修正
- **🧱 補足 Terraform「聲稱支援但內容缺失」的缺漏** — 課程先前提及支援 Terraform，卻沒有展示相關內容
- **🔀 更正了容易誤導的第 5 章交叉連結** 這些連結曾令人以為已有完整的多代理程式實作，但實際上只有架構藍圖

#### 已更新的檔案
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(新增)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(新增)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 更新、完整代理程式生命週期命令及 Aspire 品牌更新
**此版本根據以下版本重新驗證課程內容： `azd` `1.25.6` (2026 年 6 月) 及 `azure.ai.agents` `0.1.40-preview` 擴展 AI 指引，從「建立代理程式雛型」涵蓋完整代理程式生命週期 (測試 → 評估 → 最佳化 → 檢查 → 刪除)，介紹新的 `azure.ai.skills` 及 `azure.ai.connections` 預覽擴充功能，並說明產品品牌已從「.NET Aspire」更名為「Aspire」.**

#### 新增
- **🔁 完整代理程式生命週期內容** 供初學者及 AI 工程師參考，遍及各份文件：
  - `docs/chapter-01-foundation/azd-basics.md` — 生命週期表 (建立雛型 → 測試 → 測量 → 改進 → 檢查 → 清理) 已加入擴充功能及 AI 命令一節
  - `docs/chapter-08-production/production-ai-practices.md` — 新增「管理代理程式生命週期」一節，涵蓋 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`及 `delete --force`
  - `resources/cheat-sheet.md` — 擴充 AI 代理程式命令，加入 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`及 `delete --force`
- **🧩 新的預覽擴充功能** 已記錄： `azure.ai.skills` (可重用的代理程式技能) 及 `azure.ai.connections` (Foundry 連線) 已加入擴充功能表及速查表
- **⏱️ 回應時間指引** — `azd ai agent invoke` 範例現已註明會輸出總延遲時間及首位元組時間
- **📌 版本橫幅** 已加入根目錄的 README，指引學員參閱 `azd version` 及 `azd upgrade`

#### 已變更
- **✅ 驗證基準已更新** 由 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.25.6` (2026 年 6 月) 涵蓋所有章節的 README 及工作坊文件
- **🤖 第 2 章擴充功能說明** 已由 `azure.ai.agents` `0.1.18-preview` 更新為 `0.1.40-preview`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新為 `1.25.6`
- **🧭 README「azd 最新消息」"** 已更新，重點介紹端對端代理程式生命週期、新的 AI 擴充功能，以及近期提升易用性的修正 (`azd init` 冪等性、 `azd auth login` 清除過期權杖、 `azd tool` 首次執行提示)
- **📖 第 2 章 agents.md (選項 4)** 現改為指引學員使用部署後的生命週期命令，而非只停留在 `azd up`

#### 已修正
- **🏷️ 產品名稱** — 已加入 Aspire 品牌更新說明 (「.NET Aspire」現簡稱為「Aspire」)；azd 對 Aspire 的支援維持不變
- **🔎 即時版本驗證** 已根據 Azure Developer CLI 發佈資訊確認：穩定版 CLI `1.25.6` (2026-06-12) 及 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 已更新的檔案
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### 初學者入門說明釐清、設定驗證及 AZD 命令最後整理
**此版本在 AZD 1.23 驗證檢查後，進一步整理面向初學者的文件：釐清以 AZD 為先的驗證指引、加入本機設定驗證指令碼、根據 AZD CLI 即時版本驗證重要命令，並移除變更記錄以外所有過時的英文原始來源命令參照.**

#### 新增
- **🧪 初學者設定驗證指令碼** 包含 `validate-setup.ps1` 及 `validate-setup.sh` 讓學員可在開始第 1 章前確認所需工具
- **✅ 預先設定驗證步驟** 已加入根目錄的 README 及第 1 章 README，讓學員可在以下步驟前發現缺少的先決條件： `azd up`

#### 已變更
- **🔐 初學者驗證指引** 現一致地將 `azd auth login` 視為 AZD 工作流程的主要途徑，並將 `az login` 列為選用方式，除非直接使用 Azure CLI 命令
- **📚 第 1 章入門流程** 現會先指引學員驗證本機設定，再進行安裝、驗證及首次部署
- **🛠️ 驗證器訊息** 現會清楚區分 AZD 初學者專用流程中的阻擋性要求與選用的 Azure CLI 警告
- **📖 設定、疑難排解及範例文件** 現會區分必要的 AZD 驗證與選用的 Azure CLI 登入；以往兩者一併呈現時並未提供背景說明

#### 已修正
- **📋 剩餘的英文原始來源命令參照** 已更新為目前的 AZD 格式，包括 `azd config show` 速查表中的命令，以及 `azd monitor --overview` 原意為提供 Azure 入口網站概覽指引的內容
- **🧭 第 1 章中面向初學者的說法** 已調整，避免對所有範本及 Azure 資源都保證不會出錯或可復原作出過度承諾
- **🔎 即時 CLI 驗證** 已確認目前支援 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`及 `azd down --force --purge`

#### 已更新的檔案
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 驗證、擴展工作坊環境及更新 AI 模型
**此版本根據以下版本進行文件驗證檢查： `azd` `1.23.12`，更新過時的 AZD 命令範例，將 AI 模型指引更新至目前的預設設定，並擴充工作坊指引，不再只支援 GitHub Codespaces，亦支援開發容器及本機複本.**

#### 新增
- **✅ 核心章節及工作坊文件的驗證備註** 明確列出已測試的 AZD 基準，供使用較新或較舊 CLI 組建版本的學員參考
- **⏱️ 部署逾時指引** 適用於使用以下項目的長時間 AI 應用程式部署： `azd deploy --timeout 1800`
- **🔎 擴充功能檢查步驟** 使用 `azd extension show azure.ai.agents` AI 工作流程文件中的相關內容
- **🌐 擴展工作坊環境指引** 涵蓋 GitHub Codespaces、開發容器及使用 MkDocs 的本機複本

#### 已變更
- **📚 章節簡介 README** 現一致註明已根據以下版本進行驗證： `azd 1.23.12` 涵蓋基礎、設定、基礎結構、多代理程式、部署前、疑難排解及正式環境各章節
- **🛠️ AZD 命令參照** 已在各份文件中更新為目前格式：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 或 `azd env get-value(s)` 視乎情境而定
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 原意為提供 Application Insights 概覽的位置
- **🧪 預覽資源範例** 已簡化為目前支援的用法，例如 `azd provision --preview` 及 `azd provision --preview -e production`
- **🧭 工作坊流程** 已更新，讓學員可在 Codespaces、開發容器或本機複本中完成實驗室，而不再假設只能在 Codespaces 中執行
- **🔐 驗證指引** 現優先使用 `azd auth login` 進行 AZD 工作流程驗證，並將 `az login` 列為直接使用 Azure CLI 命令時的選用方式

#### 已修正
- **🪟 Windows 安裝命令** 已統一使用目前的 `winget` 套件大小寫格式，適用於安裝指南
- **🐧 Linux 安裝指引** 已更正，避免提供不受支援、因發行版而異的 `azd` 套件管理員指示，並在適當情況下改為指向發佈資產
- **📦 AI 模型範例** 由較舊的預設值（例如 `gpt-35-turbo` 及 `text-embedding-ada-002` ）更新為目前的範例，例如 `gpt-4.1-mini`, `gpt-4.1`，以及 `text-embedding-3-large`
- **📋 部署與診斷程式碼片段** 已修正，確保日誌、指令碼及疑難排解步驟使用目前的環境和狀態指令
- **⚙️ GitHub Actions 指引** 已由 `Azure/setup-azd@v1.0.0` 更新為 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 同意指引** 已由 `azd mcp consent` 更新為 `azd copilot consent list`

#### 已改善
- **🧠 AI 章節指引** 現更清楚地說明對預覽功能敏感的 `azd ai` 行為、特定租戶的登入方式、目前的擴充功能用法，以及更新後的模型部署建議
- **🧪 工作坊指示** 現使用更貼近實際的版本範例，並以更清晰的環境設定用語，指導實作實驗
- **📈 生產環境與疑難排解文件** 現更符合目前的監視、備援模型及成本級別範例

#### 已更新的檔案
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI 指令、內容驗證及範本擴充
**此版本新增 `azd ai`, `azd extension`，以及 `azd mcp` 涵蓋所有 AI 相關章節的指令，修正 agents.md 中失效的連結和已棄用的程式碼，更新速查表，並全面改寫「範例範本」一節，加入經驗證的描述及新的 Azure AI AZD 範本.**

#### 已新增
- **🤖 AZD AI CLI 涵蓋範圍** 涵蓋 7 個檔案 (之前僅在第 8 章中提及):
  - `docs/chapter-01-foundation/azd-basics.md` — 新增「擴充功能與 AI 指令」一節，介紹 `azd extension`, `azd ai agent init`，以及 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 選項 4： `azd ai agent init` 並附比較表 (範本與資訊清單的方法)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` —「Foundry 的 AZD 擴充功能」及「以代理程式為先的部署」小節
  - `docs/chapter-05-multi-agent/README.md` — 快速入門現展示範本及以資訊清單為基礎的兩種部署方式
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 部署一節現包含 `azd ai agent init` 選項
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` —「用於診斷的 AZD AI 擴充功能指令」小節
  - `resources/cheat-sheet.md` — 新增「AI 與擴充功能指令」一節，包含 `azd extension`, `azd ai agent init`, `azd mcp`，以及 `azd infra generate`
- **📦 新的 AZD AI 範例範本** 位於 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG 聊天應用程式，採用 Blazor WebAssembly、Semantic Kernel，並支援語音聊天
  - **azure-search-openai-demo-java** — Java RAG 聊天應用程式，使用 Langchain4J 和 ACA/AKS 部署選項
  - **contoso-creative-writer** — 多代理程式創意寫作應用程式，使用 Azure AI Agent Service、Bing Grounding 及 Prompty
  - **serverless-chat-langchainjs** — 無伺服器 RAG，使用 Azure Functions + LangChain.js + Cosmos DB，並支援 Ollama 本機開發
  - **chat-with-your-data-solution-accelerator** — 企業級 RAG 加速器，附有管理員入口網站、Teams 整合及 PostgreSQL/Cosmos DB 選項
  - **azure-ai-travel-agents** — 多代理程式 MCP 協調參考應用程式，伺服器採用 .NET、Python、Java 及 TypeScript
  - **azd-ai-starter** — 精簡的 Azure AI 基礎結構 Bicep 入門範本
  - **🔗 Awesome AZD AI Gallery 連結** — 參考 [awesome-azd AI Gallery](https://azure.github.io/awesome-azd/?tags=ai) (80 多個範本)

#### 已修正
- **🔗 agents.md 導覽**: 上一頁/和下一頁連結現與第 2 章 README 的課程順序一致 (Microsoft Foundry 整合 → 代理程式 → AI 模型部署)
- **🔗 agents.md 失效連結**: `production-ai-practices.md` 已修正為 `../chapter-08-production/production-ai-practices.md` (共 3 處)
- **📦 agents.md 已棄用程式碼**: 已替換 `opencensus` 為 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 無效 API**: 已將 `max_tokens` 由 `create_agent()` 移至 `create_run()` 作為 `max_completion_tokens`
- **🔢 agents.md 權杖計數**: 已將粗略的 `len//4` 估算替換為 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 已將服務修正為「Azure AI Search + Azure Container Apps」，取代「Cognitive Search + App Service」 (預設主機於 2024 年 10 月變更)
- **contoso-chat**: 已更新描述，提及 Azure AI Foundry + Prompty，與儲存庫的實際標題和技術堆疊一致

#### 已移除
- **ai-document-processing**: 已移除無法運作的範本參考 (儲存庫無法以 AZD 範本形式公開存取)

#### 已改善
- **📝 agents.md 練習**: 練習 1 現顯示預期輸出和 `azd monitor` 步驟；練習 2 包含完整的 `FunctionTool` 註冊程式碼；練習 3 以具體的 `prepdocs.py` 指令取代含糊的指引
- **📚 agents.md 資源**: 已更新文件連結，指向目前的 Azure AI Agent Service 文件及快速入門
- **📋 agents.md 後續步驟表格**: 已新增 AI Workshop Lab 連結，涵蓋完整章節內容

#### 已更新的檔案
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### 課程導覽改進
**此版本以改良的表格格式改善 README.md 章節導覽.**

#### 已變更
- <strong>課程概覽表</strong>: 已加入直接課程連結、時長估算及複雜程度評級
- <strong>資料夾清理</strong>: 已移除多餘的舊資料夾 (部署/、入門/、部署前/、疑難排解/)
- <strong>連結驗證</strong>: 已驗證課程概覽表中的 21 個以上內部連結

### [v3.16.0] - 2026-02-05

#### 產品名稱更新
**此版本將產品名稱更新為 Microsoft 目前採用的品牌名稱.**

#### 已變更
- **Microsoft Foundry → Microsoft Foundry**: 已更新所有非翻譯檔案中的相關提及
- **Azure AI Agent Service → Foundry Agents**: 服務名稱已更新，以反映目前的品牌名稱

#### 已更新的檔案
- `README.md` - 課程主頁
- `changelog.md` - 版本記錄
- `course-outline.md` - 課程結構
- `docs/chapter-02-ai-development/agents.md` - AI 代理程式指南
- `examples/README.md` - 範例文件
- `workshop/README.md` - 工作坊主頁
- `workshop/docs/index.md` - 工作坊索引
- `workshop/docs/instructions/*.md` - 所有工作坊指示檔案

---

### [v3.15.0] - 2026-02-05

#### 主要儲存庫重組：以章節命名資料夾
**此版本將文件重新整理至專屬章節資料夾，讓導覽更清晰.**

#### 資料夾重新命名
舊資料夾已由以章節編號命名的資料夾取代：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新增： `docs/chapter-05-multi-agent/`

#### 檔案遷移
| 檔案 | 原位置 | 新位置 |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| 所有部署前檔案 | pre-deployment/ | chapter-06-pre-deployment/ |
| 所有疑難排解檔案 | troubleshooting/ | chapter-07-troubleshooting/ |

#### 已新增
- **📚 章節 README 檔案**: 在每個章節資料夾中建立 README.md，內容包括：
  - 學習目標及所需時間
  - 附有描述的課程表
  - 快速入門指令
  - 前往其他章節的導覽連結

#### 已變更
- **🔗 已更新所有內部連結**: 在所有文件檔案中更新了 78 個以上的路徑
- **🗺️ 主 README.md**: 已更新課程概覽，採用新的章節結構
- **📝 範例/README.md**: 已更新指向章節資料夾的交叉參照

#### 已移除
- 舊資料夾結構 (getting-started/、microsoft-foundry/、deployment/、pre-deployment/、troubleshooting/、ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 儲存庫重組：章節導覽
**此版本新增章節導覽 README 檔案 (已由 v3.15.0 取代).**

---

### [v3.13.0] - 2026-02-05

#### 全新 AI 代理程式指南
**此版本新增全面指南，說明如何使用 Azure Developer CLI 部署 AI 代理程式.**

#### 已新增
- **🤖 文件/microsoft-foundry/agents.md**: 完整指南涵蓋：
  - AI 代理程式是甚麼，以及它們與聊天機械人的分別
  - 三個快速入門代理程式範本 (Foundry Agents、Prompty、RAG)
  - 代理程式架構模式 (單一代理程式、RAG、多代理程式)
  - 工具設定及自訂
  - 監視及指標追蹤
  - 成本考量及最佳化
  - 常見疑難排解情況
  - 附有成功準則的三個實作練習

#### 內容結構
- <strong>簡介</strong>: 適合初學者的代理程式概念
- <strong>快速入門</strong>: 使用以下方式部署代理程式： `azd init --template get-started-with-ai-agents`
- <strong>架構模式</strong>: 代理程式模式的視覺圖解
- <strong>設定</strong>: 工具設定及環境變數
- <strong>監視</strong>: Application Insights 整合
- <strong>練習</strong>: 循序漸進的實作學習 (每個需時 20 至 45 分鐘)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 環境更新
**此版本更新開發容器設定，加入現代化工具及更理想的預設值，改善 AZD 學習體驗.**

#### 已變更
- **🐳 基礎映像**: 已由 `python:3.12-bullseye` 更新為 `python:3.12-bookworm` (最新的 Debian 穩定版本)
- **📛 容器名稱**: 已由「Python 3」重新命名為「AZD 初學者版」，讓名稱更清晰

#### 已新增
- **🔧 全新 Dev Container 功能**:
  - `azure-cli` 已啟用 Bicep 支援
  - `node:20` (供 AZD 範本使用的 LTS 版本)
  - `github-cli` 用於範本管理
  - `docker-in-docker` 用於容器應用程式部署

- **🔌 連接埠轉送**: 已預先設定常用開發連接埠：
  - 8000 (MkDocs 預覽)
  - 3000 (Web 應用程式)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 全新 VS Code 擴充功能**:
  - `ms-python.vscode-pylance` - 強化 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - 支援 Azure Functions
  - `ms-azuretools.vscode-docker` - 支援 Docker
  - `ms-azuretools.vscode-bicep` - 支援 Bicep 語言
  - `ms-azure-devtools.azure-resource-groups` - Azure 資源管理
  - `yzhang.markdown-all-in-one` - Markdown 編輯
  - `DavidAnson.vscode-markdownlint` - Markdown lint
  - `bierner.markdown-mermaid` - Mermaid 圖表支援
  - `redhat.vscode-yaml` - 支援 YAML (適用於 azure.yaml)
  - `eamodio.gitlens` - Git 視覺化
  - `mhutchie.git-graph` - Git 歷史記錄

- **⚙️ VS Code 設定**: 新增 Python 解譯器、儲存時格式化及移除空白字元的預設設定

- **📦 已更新 requirements-dev.txt**:
  - 新增 MkDocs minify 外掛程式
  - 新增 pre-commit 以確保程式碼品質
  - 新增 Azure SDK 套件 (azure-identity、azure-mgmt-resource)

#### 修正
- <strong>建立後指令</strong>: 現在會在容器啟動時驗證 AZD 和 Azure CLI 是否已安裝

---

### [v3.11.0] - 2026-02-05

#### 適合初學者的 README 全面改版
**此版本大幅改善 README.md，讓初學者更容易理解，並為 AI 開發人員新增重要資源.**

#### 新增
- **🆚 Azure CLI 與 AZD 比較**: 清楚說明何時使用各項工具，並附上實用範例
- **🌟 Awesome AZD 連結**: 社群範本庫和貢獻資源的直接連結：
  - [Awesome AZD 範本庫](https://azure.github.io/awesome-azd/) - 200 多個可立即部署的範本
  - [提交範本](https://github.com/Azure/awesome-azd/issues) - 社群貢獻
- **🎯 快速入門指南**: 精簡為 3 個步驟的入門章節 (安裝 → 登入 → 部署)
- **📊 依經驗程度導覽表**: 清楚指引不同經驗程度的開發人員從何處開始

#### 變更
- **README 結構**: 重新編排內容，以循序漸進地呈現資訊，並將重要資訊置於前面
- <strong>簡介章節</strong>: 改寫內容，向完全的初學者說明「 `azd up`」的神奇之處
- <strong>移除重複內容</strong>: 移除重複的疑難排解章節
- <strong>疑難排解指令</strong>: 修正 `azd logs` 參考資料，改為使用有效的 `azd monitor --logs`

#### 修正
- **🔐 認證指令**: 新增 `azd auth login` 及 `azd auth logout` 至 cheat-sheet.md
- <strong>無效的指令參考</strong>: 從 README 疑難排解章節中移除其餘的 `azd logs` 項目

#### 備註
- <strong>範圍</strong>: 變更已套用至主要 README.md 和資源/cheat-sheet.md
- <strong>目標讀者</strong>: 改進內容特別針對剛接觸 AZD 的開發人員

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 指令準確性更新
**此版本修正文件中不存在的 AZD 指令，確保所有程式碼範例均使用有效的 Azure Developer CLI 語法.**

#### 修正
- **🔧 移除不存在的 AZD 指令**: 全面審核並修正無效指令：
  - `azd logs` (不存在) → 改為 `azd monitor --logs` 或 Azure CLI 替代方案
  - `azd service` 子指令 (不存在) → 改為 `azd show` 及 Azure CLI
  - `azd infra import/export/validate` (不存在) → 移除或改為有效的替代方案
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 旗標 (不存在) → 移除
  - `azd provision --what-if/--rollback` 旗標 (不存在) → 更新為使用 `--preview`
  - `azd config validate` (不存在) → 改為 `azd config list`
  - `azd info`, `azd history`, `azd metrics` (不存在) → 移除

- **📚 已更新並修正指令的檔案**:
  - `resources/cheat-sheet.md`: 全面修訂指令參考
  - `docs/deployment/deployment-guide.md`: 修正復原和部署策略
  - `docs/troubleshooting/debugging.md`: 修正記錄分析章節
  - `docs/troubleshooting/common-issues.md`: 更新疑難排解指令
  - `docs/troubleshooting/ai-troubleshooting.md`: 修正 AZD 偵錯章節
  - `docs/getting-started/azd-basics.md`: 修正監視指令
  - `docs/getting-started/first-project.md`: 更新監視和偵錯範例
  - `docs/getting-started/installation.md`: 修正說明和版本範例
  - `docs/pre-deployment/application-insights.md`: 修正記錄檢視指令
  - `docs/pre-deployment/coordination-patterns.md`: 修正代理程式偵錯指令

- **📝 已更新版本參考**: 
  - `docs/getting-started/installation.md`: 將硬編碼的 `1.5.0` 版本改為通用的 `1.x.x` 並連結至版本發行頁面

#### 已變更
- <strong>復原策略</strong>: 更新文件，改為使用以 Git 為基礎的復原方式 (AZD 沒有內建復原功能)
- <strong>檢視記錄</strong>: 已將 `azd logs` 參考改為使用 `azd monitor --logs`, `azd monitor --live`以及 Azure CLI 指令
- <strong>效能章節</strong>: 已移除不存在的平行/和增量部署旗標，並提供有效的替代方案

#### 技術詳情
- **有效的 AZD 指令**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **有效的 azd monitor 旗標**: `--live`, `--logs`, `--overview`
- <strong>已移除的功能</strong>: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 備註
- <strong>驗證</strong>: 已根據 Azure Developer CLI v1.23.x 驗證指令

---

### [v3.9.0] - 2026-02-05

#### 工作坊完成及文件品質更新
**此版本完成互動式工作坊模組、修正所有失效的文件連結，並提升 Microsoft AZD AI 開發人員文件的整體品質.**

#### 新增
- **📝 CONTRIBUTING.md**: 新增的貢獻指南文件，內容包括：
  - 清楚說明如何回報問題及提出變更
  - 新增內容的文件撰寫標準
  - 程式碼範例指南及提交訊息慣例
  - 社群參與資訊

#### 已完成
- **🎯 工作坊模組 7 (總結)**: 已完整完成總結模組，內容包括：
  - 工作坊成果的全面摘要
  - 涵蓋 AZD、範本及 Microsoft Foundry 的核心概念掌握情況
  - 延續學習旅程的建議
  - 附有難度評級的工作坊挑戰練習
  - 社群意見回饋及支援連結

- **📚 工作坊模組 3 (剖析)**: 已更新學習目標，內容包括：
  - 啟用 GitHub Copilot 和 MCP 伺服器的指引
  - 了解 AZD 範本資料夾結構
  - 基礎架構即程式碼 (Bicep) 組織模式
  - 實作實驗室指示

- **🔧 工作坊模組 6 (拆除)**: 已完成，內容包括：
  - 資源清理及成本管理目標
  - `azd down` 使用方式，以安全地解除佈建基礎架構
  - 復原已軟刪除認知服務的指引
  - GitHub Copilot 和 Azure Portal 的額外探索提示

#### 修正
- **🔗 失效連結修正**: 已修正 15 個以上失效的內部文件連結：
  - `docs/ai-foundry/ai-model-deployment.md`: 修正 microsoft-foundry-integration.md 的路徑
  - `docs/troubleshooting/ai-troubleshooting.md`: 修正 ai-model-deployment.md 和 production-ai-practices.md 的路徑
  - `docs/getting-started/first-project.md`: 以 deployment-guide.md 取代不存在的 cicd-integration.md
  - `examples/retail-scenario.md`: 修正 FAQ 和疑難排解指南的路徑
  - `examples/container-app/microservices/README.md`: 修正課程首頁和部署指南的路徑
  - `resources/faq.md` 及 `resources/glossary.md`: 更新 AI 章節參考資料
  - `course-outline.md`: 修正講師指南和 AI 工作坊實驗室的參考資料

- **📅 工作坊狀態橫幅**: 已由「建構中」更新為工作坊進行中狀態，日期為 2026 年 2 月

- **🔗 工作坊導覽**: 修正工作坊 README.md 中指向不存在的 lab-1-azd-basics 資料夾的失效導覽連結

#### 已變更
- <strong>工作坊簡介</strong>: 移除「建構中」警告，工作坊現已完成並可供使用
- <strong>導覽一致性</strong>: 確保所有工作坊模組均有適當的模組間導覽
- <strong>學習路徑參考資料</strong>: 更新章節交叉參考，改用正確的 microsoft-foundry 路徑

#### 已驗證
- ✅ 所有英文 Markdown 檔案均有有效的內部連結
- ✅ 工作坊模組 0 至 7 均已完成並包含學習目標
- ✅ 章節與模組之間的導覽運作正常
- ✅ 內容適合使用 Microsoft AZD 的 AI 開發人員
- ✅ 全文維持適合初學者的語言和結構
- ✅ CONTRIBUTING.md 為社群貢獻者提供清晰指引

#### 技術實作
- <strong>連結驗證</strong>: 自動化 PowerShell 指令碼已驗證所有 .md 內部連結
- <strong>內容審核</strong>: 人工審查工作坊完整性及內容是否適合初學者
- <strong>導覽系統</strong>: 已採用一致的章節和模組導覽模式

#### 備註
- <strong>範圍</strong>: 變更僅套用至英文文件
- <strong>翻譯</strong>: 此版本未更新翻譯資料夾 (稍後會同步自動翻譯)
- <strong>工作坊時長</strong>: 完整工作坊現提供 3 至 4 小時的實作學習

---

### [v3.8.0] - 2025-11-19

#### 進階文件：監視、安全性及多代理程式模式
**此版本新增全面的 A 級課程，涵蓋 Application Insights 整合、認證模式，以及適用於正式環境部署的多代理程式協調.**

#### 新增
- **📊 Application Insights 整合課程**: 位於 `docs/pre-deployment/application-insights.md`:
  - 以 AZD 為核心的部署，並自動佈建
  - Application Insights + Log Analytics 的完整 Bicep 範本
  - 具備自訂遙測功能的可運作 Python 應用程式 (超過 1,200 行)
  - AI/LLM 監視模式 (Microsoft Foundry Models 權杖/成本追蹤)
  - 6 個 Mermaid 圖表 (架構、分散式追蹤、遙測流程)
  - 3 個實作練習 (警示、儀表板、AI 監視)
  - Kusto 查詢範例及成本最佳化策略
  - 即時指標串流及即時偵錯
  - 40 至 50 分鐘學習時間，並涵蓋適用於正式環境的模式

- **🔐 認證與安全性模式課程**: 位於 `docs/getting-started/authsecurity.md`:
  - 3 種認證模式 (連接字串、Key Vault、受控識別)
  - 適用於安全部署的完整 Bicep 基礎架構範本
  - 整合 Azure SDK 的 Node.js 應用程式程式碼
  - 3 個完整練習 (啟用受控識別、使用者指派的識別、Key Vault 輪替)
  - 安全性最佳做法及 RBAC 組態
  - 疑難排解指南及成本分析
  - 適用於正式環境的無密碼認證模式

- **🤖 多代理程式協調模式課程**: 位於 `docs/pre-deployment/coordination-patterns.md`:
  - 5 種協調模式 (循序、平行、階層式、事件驅動、共識)
  - 完整的協調器服務實作 (Python/Flask，超過 1,500 行)
  - 3 個專用代理程式實作 (研究、撰寫、編輯)
  - 用於訊息佇列的 Service Bus 整合
  - 適用於分散式系統的 Cosmos DB 狀態管理
  - 6 個展示代理程式互動的 Mermaid 圖表
  - 3 個進階練習 (逾時處理、重試邏輯、斷路器)
  - 成本明細 ($240-565/月) 並提供最佳化策略
  - 整合 Application Insights 以進行監視

#### 已強化
- <strong>部署前章節</strong>: 現已包含全面的監視和協調模式
- <strong>入門章節</strong>: 已加入專業認證模式以作強化
- <strong>正式環境就緒程度</strong>: 全面涵蓋安全性至可觀測性
- <strong>課程大綱</strong>: 已更新，參照第 3 章和第 6 章的新課程

#### 已變更
- <strong>學習進程</strong>: 更妥善地將安全性和監視融入整個課程
- <strong>文件品質</strong>: 一致的 A 級標準 (95-97%) 適用於新課程
- <strong>正式環境模式</strong>: 全面涵蓋企業部署的端對端流程

#### 已改善
- <strong>開發人員體驗</strong>: 從開發到正式環境監視的清晰路徑
- <strong>安全性標準</strong>: 專業的認證和密碼管理模式
- <strong>可觀測性</strong>: 與 AZD 完整整合 Application Insights
- **AI 工作負載**: 針對 Microsoft Foundry Models 和多代理程式系統的專用監視

#### 已驗證
- ✅ 所有課程均包含完整可運作的程式碼 (並非片段)
- ✅ 提供 Mermaid 圖表以輔助視覺化學習 (3 個課程合共 19 個)
- ✅ 實作練習包含驗證步驟 (合共 9 個)
- ✅ 可透過以下方式部署至正式環境的 Bicep 範本 `azd up`
- ✅ 成本分析及最佳化策略
- ✅ 疑難排解指南及最佳做法
- ✅ 附有驗證指令的知識檢查點

#### 文件評分結果
- **docs/pre-deployment/application-insights.md**: - 全面的監視指南
- **docs/getting-started/authsecurity.md**: - 專業安全性模式
- **docs/pre-deployment/coordination-patterns.md**: - 進階多代理程式架構
- <strong>整體新增內容</strong>: - 維持一致的高質素標準

#### 技術實作
- **Application Insights**: Log Analytics + 自訂遙測 + 分散式追蹤
- <strong>身份驗證</strong>: 受控識別 + Key Vault + RBAC 模式
- <strong>多代理程式</strong>: Service Bus + Cosmos DB + Container Apps + 編排
- <strong>監控</strong>: 即時指標 + Kusto 查詢 + 警示 + 儀表板
- <strong>成本管理</strong>: 抽樣策略、保留原則、預算控制

### [v3.7.0] - 2025-11-19

#### 文件品質改進及全新的 Microsoft Foundry Models 範例
**此版本提升了整個儲存庫的文件品質，並新增完整的 Microsoft Foundry Models 部署範例，提供 gpt-4.1 聊天介面.**

#### 新增
- **🤖 Microsoft Foundry Models 聊天範例**: 完整的 gpt-4.1 部署，並在其中提供可運作的實作 `examples/azure-openai-chat/`:
  - 完整的 Microsoft Foundry Models 基礎架構 (gpt-4.1 模型部署)
  - 具備對話記錄的 Python 命令列聊天介面
  - 整合 Key Vault，以安全地儲存 API 金鑰
  - Token 用量追蹤及成本估算
  - 速率限制及錯誤處理
  - 全面的 README，附有 35-45 分鐘部署指南
  - 11 個可供正式環境使用的檔案 (Bicep 範本、Python 應用程式、設定)
- **📚 文件練習**: 在設定指南中新增實作練習：
  - 練習 1：多環境設定 (15 分鐘)
  - 練習 2：秘密管理實作 (10 分鐘)
  - 清晰的成功標準及驗證步驟
- **✅ 部署驗證**: 在部署指南中新增驗證部分：
  - 健康狀態檢查程序
  - 成功標準檢查清單
  - 所有部署指令的預期輸出
  - 疑難排解快速參考

#### 已改進
- **範例/README.md**: 更新至 A 級品質 (93%):
  - 在所有相關部分新增 azure-openai-chat
  - 本機範例數量由 3 個更新為 4 個
  - 新增至 AI 應用程式範例表格
  - 整合至中級使用者快速入門
  - 新增至 Microsoft Foundry 範本部分
  - 更新比較矩陣及技術探索部分
- <strong>文件品質</strong>: 由 B+ 提升 (87%) → A- (92%) 涵蓋 docs 資料夾：
  - 在關鍵指令範例中新增預期輸出
  - 為設定變更加入驗證步驟
  - 透過實作練習加強動手學習

#### 改進
- <strong>學習進度</strong>: 為中級學習者更妥善地整合 AI 範例
- <strong>文件結構</strong>: 提供結果清晰、可實際操作的練習
- <strong>驗證程序</strong>: 在重要工作流程中加入明確的成功標準

#### 已提升
- <strong>開發人員體驗</strong>: Microsoft Foundry Models 部署現需 35-45 分鐘 (相較複雜替代方案所需的 60-90 分鐘)
- <strong>成本透明度</strong>: 清晰的成本估算 ($50-200/月) 適用於 Microsoft Foundry Models 範例
- <strong>學習路徑</strong>: AI 開發人員可透過 azure-openai-chat 清晰入門
- <strong>文件標準</strong>: 一致的預期輸出及驗證步驟

#### 已驗證
- ✅ Microsoft Foundry Models 範例完全可運作，並使用 `azd up`
- ✅ 全部 11 個實作檔案的語法均正確
- ✅ README 指示與實際部署體驗一致
- ✅ 已更新 8 個或以上位置的文件連結
- ✅ 範例索引準確列出 4 個本機範例
- ✅ 表格中沒有重複的外部連結
- ✅ 所有導覽參照均正確

#### 技術實作
- **Microsoft Foundry Models 架構**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 已就緒的受控識別，秘密儲存於 Key Vault
- <strong>監控</strong>: Application Insights 整合
- <strong>成本管理</strong>: Token 追蹤及用量最佳化
- <strong>部署</strong>: 單一 `azd up` 指令即可完成整個設定

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署範例
**此版本透過 Azure Developer CLI（AZD）新增全面且可供正式環境使用的容器應用程式部署範例 (AZD)，並提供完整文件及學習路徑整合.**

#### 新增
- **🚀 Container App 範例**: 新增本機範例至 `examples/container-app/`:
  - [主指南](examples/container-app/README.md)：完整概覽容器化部署、快速入門、正式環境及進階模式
  - [簡易 Flask API](../../examples/container-app/simple-flask-api)適合初學者的 REST API，具備自動縮減至零、健康探測、監控及疑難排解功能
  - [微服務架構](../../examples/container-app/microservices)可供正式環境使用的多服務部署 (API Gateway、Product、Order、User、Notification)、非同步訊息、Service Bus、Cosmos DB、Azure SQL、分散式追蹤、藍綠部署/金絲雀部署
- <strong>最佳實務</strong>: 安全性、監控、成本最佳化及 CI/容器化工作負載的 CD 指引
- <strong>程式碼範例</strong>: 完整的 `azure.yaml`、Bicep 範本及多語言服務實作 (Python、Node.js、C#、Go)
- <strong>測試及疑難排解</strong>: 端對端測試情境、監控指令、疑難排解指引

#### 已變更
- **README.md**: 已更新，在「本機範例 - 容器應用程式」下展示並連結新的容器應用程式範例
- **範例/README.md**: 已更新，以突顯容器應用程式範例、加入比較矩陣項目，並更新技術/架構參照
- <strong>課程大綱及學習指南</strong>: 已更新，在相關章節中參照新的容器應用程式範例及部署模式

#### 已驗證
- ✅ 所有新範例均可使用 `azd up` 部署，並遵循最佳實務
- ✅ 已更新文件交叉連結及導覽
- ✅ 範例涵蓋由初階至進階的情境，包括正式環境微服務

#### 備註
- <strong>範圍</strong>: 僅限英文文件及範例
- <strong>後續步驟</strong>: 在未來版本中加入更多進階容器模式及 CI/CD 自動化

### [v3.5.0] - 2025-11-19

#### 產品重新命名：Microsoft Foundry
**此版本將所有英文文件中的產品名稱由「Microsoft Foundry」全面改為「Microsoft Foundry」，以反映 Microsoft 的官方重新命名.**

#### 已變更
- **🔄 產品名稱更新**: 由「Microsoft Foundry」全面重新命名為「Microsoft Foundry」
  - 已更新英文文件中所有相關參照，涵蓋 `docs/` 資料夾
  - 已重新命名資料夾： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 已重新命名檔案： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已在 7 個文件檔案中更新共 23 處內容參照

- **📁 資料夾結構變更**:
  - `docs/ai-foundry/` 已重新命名為 `docs/microsoft-foundry/`
  - 已更新所有交叉參照，以反映新的資料夾結構
  - 已驗證所有文件中的導覽連結

- **📄 檔案重新命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已更新所有內部連結，使其指向新的檔案名稱

#### 已更新的檔案
- <strong>章節文件</strong> (7 個檔案):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新 3 個導覽連結
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 更新 4 處產品名稱參照
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 之前已使用 Microsoft Foundry (於先前的更新中)
  - `docs/microsoft-foundry/production-ai-practices.md` - 更新 3 處參照 (概覽、社群意見、文件)
  - `docs/getting-started/azd-basics.md` - 更新 4 個交叉參照連結
  - `docs/getting-started/first-project.md` - 更新 2 個章節導覽連結
  - `docs/getting-started/installation.md` - 更新 2 個下一章連結
  - `docs/troubleshooting/ai-troubleshooting.md` - 更新 3 處參照 (導覽、Discord 社群)
  - `docs/troubleshooting/common-issues.md` - 更新 1 個導覽連結
  - `docs/troubleshooting/debugging.md` - 更新 1 個導覽連結

- <strong>課程結構檔案</strong> (2 個檔案):
  - `README.md` - 更新 17 處參照 (課程概覽、章節標題、範本部分、社群見解)
  - `course-outline.md` - 更新 14 處參照 (概覽、學習目標、章節資源)

#### 已驗證
- ✅ 英文文件中不再有「ai-foundry」資料夾路徑參照
- ✅ 英文文件中不再有「Microsoft Foundry」產品名稱參照
- ✅ 使用新的資料夾結構後，所有導覽連結均可正常運作
- ✅ 已成功完成檔案及資料夾重新命名
- ✅ 已驗證章節之間的交叉參照

#### 備註
- <strong>範圍</strong>: 變更僅套用至英文文件中的 `docs/` 資料夾
- <strong>翻譯</strong>: 翻譯資料夾 (`translations/`) 此版本未作更新
- <strong>工作坊</strong>: 工作坊材料 (`workshop/`) 此版本未作更新
- <strong>範例</strong>: 範例檔案可能仍使用舊名稱 (將於未來更新中處理)
- <strong>外部連結</strong>: 外部 URL 及 GitHub 儲存庫參照維持不變

#### 貢獻者遷移指南
如果本機分支或文件仍參照舊有結構：
1. 更新資料夾參照： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新檔案參照： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替換產品名稱：「Microsoft Foundry」→「Microsoft Foundry」
4. 驗證所有內部文件連結仍可正常運作

---

### [v3.4.0] - 2025-10-24

#### 基礎架構預覽及驗證改進
**此版本全面支援 Azure Developer CLI 的全新預覽功能，並提升工作坊使用者體驗.**

#### 新增
- **🧪 azd provision --preview 功能文件**: 全面介紹全新的基礎架構預覽功能
  - 速查表中的指令參考及使用範例
  - 在佈建指南中詳細介紹整合方式、應用情境及優點
  - 整合部署前檢查，以便更安全地驗證部署
  - 更新入門指南，加入安全優先的部署實務
- **🚧 工作坊狀態橫幅**: 以專業 HTML 橫幅顯示工作坊的開發狀態
  - 以漸層設計及施工標示，向使用者清晰傳達資訊
  - 顯示最後更新時間，提升透明度
  - 適用於各類裝置的回應式流動裝置設計

#### 已改進
- <strong>基礎架構安全性</strong>: 預覽功能已整合至整套部署文件
- <strong>部署前驗證</strong>: 自動化指令碼現已包括基礎架構預覽測試
- <strong>開發人員工作流程</strong>: 已更新指令序列，將預覽納入最佳實務
- <strong>工作坊體驗</strong>: 清晰地讓使用者了解內容的開發狀態及預期

#### 已變更
- <strong>部署最佳實務</strong>: 現時建議採用預覽優先的工作流程
- <strong>文件流程</strong>: 已將基礎架構驗證提前至學習流程中進行
- <strong>工作坊展示</strong>: 透過清晰的開發時間表，專業地傳達狀態

#### 已提升
- <strong>安全優先的方針</strong>: 現可在部署前驗證基礎架構變更
- <strong>團隊協作</strong>: 可分享預覽結果以供審核及核准
- <strong>成本意識</strong>: 在佈建前更清楚了解資源成本
- <strong>風險緩解</strong>: 透過預先驗證減少部署失敗

#### 技術實作
- <strong>多文件整合</strong>: 已在 4 個重要檔案中記錄預覽功能
- <strong>指令模式</strong>: 整套文件採用一致的語法及範例
- <strong>最佳實務整合</strong>: 在驗證工作流程及指令碼中加入預覽
- <strong>視覺標示</strong>: 清晰標示「新增」功能，方便使用者發現

#### 工作坊基礎架構
- <strong>狀態傳達</strong>: 採用漸層樣式的專業 HTML 橫幅
- <strong>使用者體驗</strong>: 清晰的開發狀態可避免混淆
- <strong>專業展示</strong>: 維持儲存庫的可信度，同時清晰說明預期
- <strong>時間表透明度</strong>: 顯示 2025 年 10 月的最後更新時間，確保問責

### [v3.3.0] - 2025-09-24

#### 改進工作坊材料及互動式學習體驗
**此版本新增全面的工作坊材料，包括瀏覽器互動指南及結構化學習路徑.**

#### 新增
- **🎥 互動式工作坊指南**: 以瀏覽器為基礎的工作坊體驗，支援 MkDocs 預覽
- **📝 結構化工作坊指引**: 由探索至自訂的 7 步引導式學習路徑
  - 0-簡介：工作坊概覽及設定
  - 1-選擇-AI-範本：範本探索及選擇流程
  - 2-驗證-AI-範本：部署及驗證程序
  - 3-剖析-AI-範本：了解範本架構
  - 4-設定-AI-範本：設定及自訂
  - 5-自訂-AI-範本：進階修改及反覆調整
  - 6-拆除-基礎架構：清理及資源管理
  - 7-總結：摘要及後續步驟
- **🛠️ 工作坊工具**: 採用 Material 主題的 MkDocs 設定，帶來更佳學習體驗
- **🎯 實作學習路徑**: 三步方法 (探索 → 部署 → 自訂)
- **📱 GitHub Codespaces 整合**: 輕鬆設定開發環境

#### 已改進
- **AI 工作坊實驗室**: 擴展為全面、為期 2-3 小時的結構化學習體驗
- <strong>工作坊文件</strong>: 採用專業的展示方式，並附有導覽及視覺輔助
- <strong>學習進度</strong>: 提供由範本選擇至正式環境部署的清晰逐步指引
- <strong>開發人員體驗</strong>: 整合工具，簡化開發工作流程

#### 已提升
- <strong>無障礙性</strong>: 以瀏覽器為基礎的介面，提供搜尋、複製功能及主題切換
- <strong>自訂步調學習</strong>: 靈活的工作坊結構，配合不同的學習速度
- <strong>實際應用</strong>: 真實情境中的 AI 範本部署案例
- <strong>社群整合</strong>: 整合 Discord，支援工作坊交流及協作

#### 工作坊功能
- <strong>內置搜尋</strong>: 快速搜尋關鍵字及課程
- <strong>複製程式碼區塊</strong>: 所有程式碼範例均可透過懸停複製
- <strong>主題切換</strong>: 深色/淺色模式支援不同偏好
- <strong>視覺素材</strong>: 截圖及圖表，助您更深入理解
- <strong>求助整合</strong>: 直接前往 Discord 尋求社群支援

### [v3.2.0] - 2025-09-17

#### 重大導覽重組及以章節為本的學習系統
**此版本在整個儲存庫中引入全面的章節式學習架構，並改善導覽功能.**

#### 新增
- **📚 章節式學習系統**: 將整個課程重組為 8 個循序漸進的學習章節
  - 第 1 章：基礎及快速入門 (⭐ - 30-45 分鐘)
  - 第 2 章：AI 優先開發 (⭐⭐ - 1-2 小時)
  - 第 3 章：設定及驗證 (⭐⭐ - 45-60 分鐘)
  - 第 4 章：基礎架構即程式碼及部署 (⭐⭐⭐ - 1-1.5 小時)
  - 第 5 章：多代理 AI 解決方案 (⭐⭐⭐⭐ - 2-3 小時)
  - 第 6 章：部署前驗證及規劃 (⭐⭐ - 1 小時)
  - 第 7 章：疑難排解及除錯 (⭐⭐ - 1-1.5 小時)
  - 第 8 章：生產環境及企業模式 (⭐⭐⭐⭐ - 2-3 小時)
- **📚 全面導覽系統**: 所有文件均設有一致的導覽頁首及頁尾
- **🎯 進度追蹤**: 課程完成檢查清單及學習驗證系統
- **🗺️ 學習路徑指引**: 為不同經驗程度及目標提供清晰的入門指引
- **🔗 交叉參照導覽**: 清楚連結相關章節及先修內容

#### 強化
- **README 結構**: 轉型為具備章節式編排的結構化學習平台
- <strong>文件導覽</strong>: 每個頁面現均包含章節背景及進度指引
- <strong>範本編排</strong>: 將範例及範本對應至合適的學習章節
- <strong>資源整合</strong>: 將速查表、常見問題及學習指南連結至相關章節
- <strong>工作坊整合</strong>: 實作實驗室對應至多個章節的學習目標

#### 變更
- <strong>學習進程</strong>: 由線性文件改為靈活的章節式學習
- <strong>設定指南位置</strong>: 將設定指南重新定位為第 3 章，令學習流程更順暢
- **AI 內容整合**: 在整個學習過程中更完善地整合 AI 專屬內容
- <strong>生產環境內容</strong>: 將進階模式整合至第 8 章，供企業學習者學習

#### 改善
- <strong>使用者體驗</strong>: 清晰的導覽路徑及章節進度指示
- <strong>無障礙功能</strong>: 一致的導覽模式，方便瀏覽整個課程
- <strong>專業呈現</strong>: 適用於學術及企業培訓的大學式課程架構
- <strong>學習效率</strong>: 透過改善編排，縮短尋找相關內容所需的時間

#### 技術實作
- <strong>導覽頁首</strong>: 在 40 多份文件中統一章節導覽
- <strong>頁尾導覽</strong>: 一致的進度指引及章節完成指示
- <strong>交叉連結</strong>: 全面的內部連結系統，串連相關概念
- <strong>章節對應</strong>: 範本及範例均清楚對應至學習目標

#### 強化學習指南
- **📚 全面的學習目標**: 重整學習指南，使其配合 8 章系統
- **🎯 章節式評核**: 每章均包含特定學習目標及實踐練習
- **📋 進度追蹤**: 每週學習時間表，附有可衡量的成果及完成檢查清單
- **❓ 評核問題**: 各章節的知識驗證問題，並設有專業成果目標
- **🛠️ 實踐練習**: 透過真實部署情境及疑難排解進行實作活動
- **📊 技能進階**: 清晰地由基本概念逐步進階至企業模式，並着重職涯發展
- **🎓 認證架構**: 專業發展成果及社群認可系統
- **⏱️ 時間規劃**: 具備里程碑驗證的 10 週結構化學習計劃

### [v3.1.0] - 2025-09-17

#### 強化多代理 AI 解決方案
**此版本改善了多代理零售解決方案，提供更完善的代理命名及文件說明.**

#### 變更
- <strong>多代理術語</strong>: 在整個零售多代理解決方案中將「Cora agent」改為「Customer agent」，令其更易理解
- <strong>代理架構</strong>: 更新所有文件、ARM 範本及程式碼範例，統一採用「Customer agent」命名
- <strong>設定範例</strong>: 採用更新的命名慣例，令代理設定模式更符合現代做法
- <strong>文件一致性</strong>: 確保所有參照均使用專業且具描述性的代理名稱

#### 強化
- **ARM 範本套件**: 更新 retail-multiagent-arm-template，加入 Customer agent 參照
- <strong>架構圖</strong>: 更新 Mermaid 圖表中的代理命名
- <strong>程式碼範例</strong>: Python 類別及實作範例現均採用 CustomerAgent 命名
- <strong>環境變數</strong>: 更新所有部署指令碼以採用 CUSTOMER_AGENT_NAME 慣例

#### 改善
- <strong>開發人員體驗</strong>: 文件中更清晰地說明代理的角色及職責
- <strong>生產環境就緒度</strong>: 更符合企業命名慣例
- <strong>學習教材</strong>: 更直觀的代理命名，方便教學用途
- <strong>範本易用性</strong>: 簡化代理功能及部署模式的理解

#### 技術詳情
- 更新 Mermaid 架構圖，加入 CustomerAgent 參照
- 在 Python 範例中將 CoraAgent 類別名稱改為 CustomerAgent
- 修改 ARM 範本 JSON 設定，使用「customer」代理類型
- 更新環境變數，將 CORA_AGENT_* 改為 CUSTOMER_AGENT_* 模式
- 更新所有部署指令及容器設定

### [v3.0.0] - 2025-09-12

#### 重大變更 - 聚焦 AI 開發人員及整合 Microsoft Foundry
**此版本將儲存庫轉型為全面的 AI 學習資源，並整合 Microsoft Foundry.**

#### 新增
- **🤖 AI 優先學習路徑**: 全面重整，優先面向 AI 開發人員及工程師
- **Microsoft Foundry 整合指南**: 提供全面文件，說明如何將 AZD 連接至 Microsoft Foundry 服務
- **AI 模型部署模式**: 詳細指南，涵蓋模型選擇、設定及生產環境部署策略
- **AI 工作坊實驗室**: 為期 2-3 小時的實作工作坊，示範如何將 AI 應用程式轉換為可透過 AZD 部署的解決方案
- **AI 生產環境最佳實務**: 適用於企業的模式，用以擴展、監控及保護 AI 工作負載
- **AI 專屬疑難排解指南**: 全面排解 Microsoft Foundry Models、Cognitive Services 及 AI 部署問題
- **AI 範本集**: 精選 Microsoft Foundry 範本，並附有複雜程度評級
- <strong>工作坊教材</strong>: 完整的工作坊架構，包含實作實驗室及參考資料

#### 強化
- **README 結構**: 以 AI 開發人員為重點，並納入 Microsoft Foundry Discord 社群 45% 的興趣數據
- <strong>學習路徑</strong>: 在學生及 DevOps 工程師的傳統學習路徑以外，另設 AI 開發人員專屬學習歷程
- <strong>範本建議</strong>: 精選 AI 範本，包括 azure-search-openai-demo、contoso-chat 及 openai-chat-app-quickstart
- <strong>社群整合</strong>: 透過 AI 專屬頻道及討論，強化 Discord 社群支援

#### 安全性及生產環境重點
- <strong>受控識別模式</strong>: AI 專屬驗證及安全設定
- <strong>成本最佳化</strong>: 追蹤 Token 用量，並為 AI 工作負載設定預算控制
- <strong>多區域部署</strong>: 全球部署 AI 應用程式的策略
- <strong>效能監控</strong>: AI 專屬指標及 Application Insights 整合

#### 文件品質
- <strong>線性課程架構</strong>: 按邏輯循序漸進，從初學者內容深入至進階 AI 部署模式
- **已驗證的 URL**: 已驗證所有外部儲存庫連結，確保可正常存取
- <strong>完整參考資料</strong>: 已驗證所有內部文件連結，確保有效可用
- <strong>可供投入生產環境</strong>: 具備真實案例的企業部署模式

### [v2.0.0] - 2025-09-09

#### 重大變更 - 儲存庫重組及專業化改進
**此版本大幅改良了儲存庫結構及內容呈現方式.**

#### 新增
- <strong>結構化學習架構</strong>: 所有文件頁面現均包含簡介、學習目標及學習成果章節
- <strong>導覽系統</strong>: 新增上一課/在所有文件中加入下一課連結，循序引導學習進程
- <strong>學習指南</strong>: 全面的 study-guide.md，包含學習目標、練習及評核教材
- <strong>專業呈現</strong>: 移除所有表情符號圖示，提升無障礙程度及專業形象
- <strong>強化內容結構</strong>: 改善學習教材的編排及流程

#### 變更
- <strong>文件格式</strong>: 統一所有文件，採用一致且以學習為本的結構
- <strong>導覽流程</strong>: 為所有學習教材建立合乎邏輯的循序安排
- <strong>內容呈現</strong>: 移除裝飾元素，改用清晰、專業的格式
- <strong>連結結構</strong>: 更新所有內部連結，以配合新的導覽系統

#### 改善
- <strong>無障礙功能</strong>: 移除對表情符號的依賴，提升螢幕閱讀器的相容性
- <strong>專業外觀</strong>: 簡潔的學術風格呈現方式，適合企業學習
- <strong>學習體驗</strong>: 以結構化方式進行教學，清楚列出每課的目標及成果
- <strong>內容編排</strong>: 更合乎邏輯的流程，並更有效連結相關主題

### [v1.0.0] - 2025-09-09

#### 首次發佈 - 全面的 AZD 學習儲存庫

#### 新增
- <strong>核心文件架構</strong>
  - 完整的入門指南系列
  - 全面的部署及佈建文件
  - 詳細的疑難排解資源及除錯指南
  - 部署前驗證工具及程序

- <strong>入門模組</strong>
  - AZD 基礎知識：核心概念及術語
  - 安裝指南：各平台專屬的設定指示
  - 設定指南：環境設定及驗證
  - 第一個專案教學：循序漸進的實作學習

- <strong>部署及佈建模組</strong>
  - 部署指南：完整工作流程文件
  - 佈建指南：使用 Bicep 的基礎架構即程式碼
  - 生產環境部署最佳實務
  - 多服務架構模式

- <strong>部署前驗證模組</strong>
  - 容量規劃：驗證 Azure 資源是否可用
  - SKU 選擇：全面的服務層級指引
  - 部署前檢查：自動化驗證指令碼 (PowerShell 及 Bash)
  - 成本估算及預算規劃工具

- <strong>疑難排解模組</strong>
  - 常見問題：經常遇到的問題及解決方案
  - 除錯指南：有系統的疑難排解方法
  - 進階診斷技巧及工具
  - 效能監控及最佳化

- <strong>資源及參考資料</strong>
  - 指令速查表：常用指令的快速參考
  - 詞彙表：全面的術語及縮寫定義
  - 常見問題：常見問題的詳細解答
  - 外部資源連結及社群聯繫方式

- <strong>範例及範本</strong>
  - 簡易網絡應用程式範例
  - 靜態網站部署範本
  - 容器應用程式設定
  - 資料庫整合模式
  - 微服務架構範例
  - 無伺服器函式實作

#### 功能
- <strong>多平台支援</strong>: 適用於 Windows、macOS 及 Linux 的安裝及設定指南
- <strong>多種技能程度</strong>: 為學生至專業開發人員而設的內容
- <strong>注重實踐</strong>: 實作範例及真實情境
- <strong>全面涵蓋</strong>: 從基本概念至進階企業模式
- <strong>以安全為先</strong>: 在整個內容中融入安全最佳實務
- <strong>成本最佳化</strong>: 提供具成本效益的部署及資源管理指引

#### 文件品質
- <strong>詳細程式碼範例</strong>: 實用且經測試的程式碼範例
- <strong>循序漸進的指示</strong>: 清晰且可實行的指引
- <strong>全面的錯誤處理</strong>: 常見問題的疑難排解方法
- <strong>融入最佳實務</strong>: 業界標準及建議
- <strong>版本相容性</strong>: 與最新 Azure 服務及 azd 功能保持同步

## 未來計劃中的改進

### 版本 3.1.0 (計劃中)
#### 擴展 AI 平台
- <strong>多模型支援</strong>: Hugging Face、Azure Machine Learning 及自訂模型的整合模式
- **AI 代理架構**: LangChain、Semantic Kernel 及 AutoGen 部署範本
- **進階 RAG 模式**: Azure AI Search 以外的向量資料庫選項 (Pinecone、Weaviate 等)
- **AI 可觀測性**: 加強監控模型效能、Token 用量及回應品質

#### 開發人員體驗
- **VS Code 擴充功能**: 整合式 AZD + Microsoft Foundry 開發體驗
- **GitHub Copilot 整合**: 由 AI 輔助產生 AZD 範本
- <strong>互動式教學</strong>: AI 情境的實作編碼練習，並附有自動驗證
- <strong>影片內容</strong>: 為偏好視覺學習的人士提供 AI 部署補充教學影片

### 版本 4.0.0 (計劃中)
#### 企業 AI 模式
- <strong>治理架構</strong>: AI 模型治理、合規及稽核追蹤
- **多租戶 AI**: 為多名客戶提供服務，並隔離 AI 服務的模式
- **邊緣 AI 部署**: 與 Azure IoT Edge 及容器執行個體整合
- **混合雲 AI**: AI 工作負載的多雲及混合部署模式

#### 進階功能
- **AI 管道自動化**: 與 Azure Machine Learning 管道整合 MLOps
- <strong>進階安全性</strong>: 零信任模式、私人端點及進階威脅防護
- <strong>效能最佳化</strong>: 高流量 AI 應用程式的進階調校及擴展策略
- <strong>全球分發</strong>: AI 應用程式的內容傳遞及邊緣快取模式

### 版本 3.0.0 (計劃中) - 已由目前版本取代
#### 建議新增項目 - 現已於 v3.0.0 實作
- ✅ **AI 專屬內容**: 全面整合 Microsoft Foundry (已完成)
- ✅ <strong>互動式教學</strong>: AI 實作工作坊實驗室 (已完成)
- ✅ <strong>進階安全性模組</strong>: AI 專屬安全模式 (已完成)
- ✅ <strong>效能最佳化</strong>: AI 工作負載調校策略 (已完成)

### 版本 2.1.0 (計劃中) - 在 v3.0.0 中部分實作
#### 次要改進 - 部分已於目前版本完成
- ✅ <strong>更多範例</strong>: 以 AI 為重點的部署情境 (已完成)
- ✅ <strong>擴充常見問題</strong>: AI 專屬問題及疑難排解 (已完成)
- <strong>工具整合</strong>: 加強 IDE 及編輯器整合指南
- ✅ <strong>擴展監察</strong>: AI 專屬監察及警示模式 (已完成)

#### 仍計劃於未來版本推出
- <strong>適合流動裝置的文件</strong>: 適用於流動裝置學習的回應式設計
- <strong>離線存取</strong>: 可下載的文件套件
- **加強 IDE 整合**: 適用於 AZD + AI 工作流程的 VS Code 擴充功能
- <strong>社群儀表板</strong>: 即時社群指標及貢獻追蹤

## 為變更記錄作出貢獻

### 回報變更
為此儲存庫作出貢獻時，請確保變更記錄項目包括：

1. <strong>版本號碼</strong>: 遵循語義化版本控制 (major.minor.patch)
2. <strong>日期</strong>: 以 YYYY-MM-DD 格式填寫發行或更新日期
3. <strong>類別</strong>: 新增、變更、棄用、移除、修正、安全性
4. <strong>清晰說明</strong>: 簡潔說明變更內容
5. <strong>影響評估</strong>: 變更對現有使用者的影響

### 變更類別

#### 新增
- 新功能、文件章節或能力
- 新範例、範本或學習資源
- 其他工具、指令碼或公用程式

#### 變更
- 對現有功能或文件作出的修改
- 提升清晰度或準確性的更新
- 內容或編排方式的重組

#### 棄用
- 正逐步淘汰的功能或做法
- 預定移除的文件章節
- 已有更佳替代方案的方法

#### 移除
- 已不再適用的功能、文件或範例
- 過時資料或已棄用的做法
- 重複或已整合的內容

#### 修正
- 修正文件或程式碼中的錯誤
- 解決已回報的問題或故障
- 提升準確性或功能

#### 安全性
- 與安全性相關的改進或修正
- 安全最佳做法更新
- 解決安全漏洞

### 語義化版本控制指引

#### 主要版本 (X.0.0)
- 需要使用者採取行動的重大變更
- 大幅重組內容或編排方式
- 改變基本做法或方法論的變更

#### 次要版本 (X.Y.0)
- 新增功能或內容
- 維持向後相容性的改進
- 更多範例、工具或資源

#### 修補版本 (X.Y.Z)
- 錯誤修正
- 對現有內容作出的細微改進
- 澄清及小幅改進

## 社群意見及建議

我們積極鼓勵社群提供意見，以改進此學習資源：

### 如何提供意見
- **GitHub Issues**: 回報問題或提出改進建議 (歡迎回報 AI 專屬問題)
- **Discord 討論**: 分享想法並參與 Microsoft Foundry 社群交流
- **Pull Request**: 直接為內容作出改進，尤其是 AI 範本及指南
- **Microsoft Foundry Discord**: 參與 #Azure 頻道中的 AZD + AI 討論
- <strong>社群論壇</strong>: 參與更廣泛的 Azure 開發人員討論

### 意見類別
- **AI 內容準確性**: 修正 AI 服務整合及部署資料
- <strong>學習體驗</strong>: 改進 AI 開發人員學習流程的建議
- **缺少的 AI 內容**: 要求提供更多 AI 範本、模式或範例
- <strong>無障礙設計</strong>: 滿足不同學習需要的改進
- **AI 工具整合**: 改進 AI 開發工作流程整合的建議
- **正式環境 AI 模式**: 企業 AI 部署模式需求

### 回應承諾
- <strong>問題回應</strong>: 已回報問題將於 48 小時內回應
- <strong>功能要求</strong>: 一週內評估
- <strong>社群貢獻</strong>: 一週內審核
- <strong>安全問題</strong>: 優先即時處理並加快回應

## 維護時間表

### 定期更新
- <strong>每月檢視</strong>: 內容準確性及連結驗證
- <strong>每季更新</strong>: 新增及改進主要內容
- <strong>每半年檢視</strong>: 全面重組及改進
- <strong>年度發行</strong>: 推出包含重大改進的主要版本更新

### 監察及品質保證
- <strong>自動化測試</strong>: 定期驗證程式碼範例及連結
- <strong>整合社群意見</strong>: 定期採納使用者建議
- <strong>技術更新</strong>: 與最新 Azure 服務及 azd 版本保持一致
- <strong>無障礙設計審核</strong>: 定期檢視包容性設計原則

## 版本支援政策

### 目前版本支援
- <strong>最新主要版本</strong>: 提供全面支援及定期更新
- <strong>上一個主要版本</strong>: 提供安全性更新及重大修正，為期 12 個月
- <strong>舊版</strong>: 僅提供社群支援，不提供官方更新

### 遷移指引
發行主要版本時，我們會提供：
- <strong>遷移指南</strong>: 逐步轉換指示
- <strong>相容性說明</strong>: 重大變更的詳細資料
- <strong>工具支援</strong>: 協助遷移的指令碼或公用程式
- <strong>社群支援</strong>: 專門解答遷移問題的論壇

---

<strong>導覽</strong>
- <strong>上一課</strong>: [學習指南](resources/study-guide.md)
- <strong>下一課</strong>: 返回 [主要 README](README.md)

<strong>保持最新資訊</strong>: 監察此儲存庫，以接收有關新版本及學習材料重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->