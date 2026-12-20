# 變更紀錄 - AZD 初學者指南

## 簡介

本變更紀錄記載 AZD 初學者指南儲存庫中所有值得注意的變更、更新和改進。我們遵循語意化版本原則，並維護此紀錄，協助使用者了解不同版本之間的變更。

## 學習目標

檢視此變更紀錄後，您將能夠：
- 掌握新功能和新增內容
- 了解現有文件的改進之處
- 追蹤錯誤修正和更正，以確保內容正確
- 了解學習教材隨時間的演進

## 學習成果

檢視變更紀錄項目後，您將能夠：
- 辨識可供學習的新內容和資源
- 了解哪些章節已更新或改進
- 根據最新教材規劃學習路徑
- 提供意見回饋和未來改進建議

## 版本紀錄

### [Unreleased] - 2026-12-10

#### 範例現代化與驗證
- 記錄 azd **1.40.2**, 目前本機應用程式相依性，以及目前核心版本與 Foundry 套件最低版本之間的差異。
- 將四個本機應用程式現代化，並驗證其文件所述的 Azure 支援行為：Flask CRUD、閘道/產品請求與關聯遙測、使用正確受控識別的 SQL 持續性，以及具備對話記錄的無密碼聊天。
- 更正零售模型/版本/SKU 預設值，並新增以合成 Entra 為基礎的推論檢查器，加入完整回應、精確答案、嵌入形狀、重新導向和私人錯誤防護。在文件 CI 中執行 11 項零售回歸測試，無須 Azure 認證。
- 建置完整的 Bookworm 開發容器功能映像，並修正 Docker 功能、選用 Node 套件安裝和 Azure CLI 套件化問題。
- 固定 10 個外部儲存庫的版本，並記錄全部 20 項元件結果：四個映像、兩項 C# API 編譯和五項 Java 模組建置/測試檢查已完成；九個單元仍受阻。

#### 文件與學習路徑
- 連結 [範例驗證記錄](examples/VALIDATION.md) 自課程和章節入口連結，並將歷史章節審查與新執行的範例檢查分開。
- 更新了 [學習指南](resources/study-guide.md) 以及初學者快速入門指南，改用持續維護的 Flask 範例，而非已封存的待辦事項範本。
- 區分可執行的本機應用程式、零售佔位內容、外部原始碼建置、模型推論和正式環境就緒工作。
- 記錄五個不同的外部部署計畫、僅使用合成輸入、無密碼驗證，以及明確的清理責任歸屬。

#### 限制與隱私
- 完整的多區域零售資源佈建仍受服務容量和服務端佈建限制阻礙。成功的庫存/嵌入推論並不代表完整零售應用程式已通過認證。
- 預設的開發容器 post-create 遇到公用 PyPI TLS 錯誤；明確指定並驗證憑證的鏡像路徑則通過。未測試具特殊權限的 Docker-in-Docker 執行階段和互動式 Codespaces 啟動。
- 外部建置檢查使用乾淨的公用原始碼，並明確標示替代的公用套件傳輸方式；未使用外部雲端部署、私人資料、儲存的 API 金鑰或密碼。
- 公開記錄省略私人帳戶/資源識別碼、端點值、環境傾印、權杖、模型輸出和向量。封存的參考資料和較舊的變更紀錄項目僅供歷史參考，並非目前的部署建議。
- 另行核准的零售資源清理已完成，並明確確認資源群組不存在。專用的聊天 Foundry 群組仍保留；原始暫存群組和未使用的備援群組均已移除。未再次提交刪除作業，也未刪除任何不相關資源或清除軟刪除項目。

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 擴充功能 1.0 現已正式推出

此 `microsoft.foundry` 1.0 套件已 <strong>正式推出並普遍提供</strong>, 公告日期為 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。課程現在教學的是已正式推出的 GA 工作流程，而非即將推出的版本。開始使用 AZD **1.37.0 或更新版本** 和 `azd ext install microsoft.foundry`.

#### 本課程更新包含的內容
- 英文指南以 GA 套件作為預設安裝路徑，並說明七個各自獨立採用版本管理的核心擴充功能。
- 一份 [代管代理程式操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 介紹上游 Python Agent Framework Responses API 範例、目前版本的 uv、Python 3.13 以上版本、新增/或選取現有專案、重複使用模型，以及檢閱 `azure.yaml`.
- 從本機到雲端的工作流程涵蓋 Agent Inspector 測試、Azure 支援的模型呼叫成本、遠端程式碼建置、已部署服務的叫用、雲端追蹤、部署預覽、記錄和診斷。
- 個別的評估指南涵蓋資料集的產生與檢閱/評分規準、具名評估的設定、資產註冊和結果檢查。較舊的評估/最佳化指示屬於遷移歷史，不是目前版本的基準。
- Foundry CI/CD 指南涵蓋執行器擴充功能安裝、已驗證的部署、評估資產/存取權，以及明確的品質閘門。
- 清理指南會區分新建立和重複使用的 Foundry 專案。工作坊連結至獨立的 GA 練習，不會取代其專屬範例測試。
- 課程導覽、學習目標、設定先決條件、速查表、常見問題和學習指南均已反映 GA 工作流程。產生的翻譯不會手動編輯。

#### 審查範圍
- 依據 GA 公告、連結的 Microsoft Learn 指南和上游範例設定。未執行即時 Azure 佈建、部署、模型叫用或評估。
- 套件 GA 不代表所有選用功能、獨立擴充功能或 SDK 均已 GA，也不代表範例已通過正式環境認證。

### [v3.24.0]- 2026-11-04

#### 修正
- 修復英文課程導覽、已移動頁面的路徑、遺失的錨點和過時的外部參照，包括第 2 章連至正式環境 AI 指南的連結。
- 依據已發布的 AZD 1.37.2、agents 1.0.0-beta.23 和 evaluations 1.0.0-beta.2 檢視目前指南。記錄了個別的 `azd ai eval` 工作流程與最佳化設定遷移。
- 更正不受支援的 CLI 旗標、驗證界線、明文環境/機密資訊指南、基礎結構更新、模型設定和具破壞性的復原範例。
- 依據目前的 AI Agents 範例更新工作坊內容，包括實際的 hooks、設定輸入、評估測試、紅隊測試入口和可觀測性。
- 更正範例實作說明，並修復相關應用程式/基礎結構/設定問題。零售架構教材已明確與完整可運作的應用程式區分。
- 恢復 CodeQL 語言矩陣，在開發容器中選用受支援的 Node.js 24，並讓設定驗證器回報版本命令失敗。

#### 新增
- 僅限英文的離線連結/錨點檢查器、回歸測試，以及也會以嚴格模式建置工作坊的文件工作流程。排除產生的翻譯和翻譯圖片。

#### 驗證範圍
- 原始碼、語法、設定、本機行為和網路連結檢查，無法證明 Azure 即時部署能力、配額、RBAC、區域模型可用性、計費、安全性合規或正式環境就緒程度。
- 下方較舊的項目為歷史紀錄，不是目前的命令或版本指示。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：版本資訊更新
**此版本重新依據課程驗證 `azd` `1.27.1` (2026 年 7 月的最新穩定版本) 以及目前的預覽版 AI 代理程式擴充功能 `azure.ai.agents` `1.0.0-beta.5`，在 1.26.0、1.27.0 和 1.27.1 版本推出後，更新所有「已依據……驗證」標示.**

#### 變更
- **✅ 更新驗證基準** 從 `azd 1.25.6` (2026 年 6 月) 至 `azd 1.27.1` (2026 年 7 月) 涵蓋根目錄 README、所有章節 README、第 1 章開發容器課程 (包括固定版本範例)、第 4 章自訂範本課程、第 5 章多代理程式課程，以及工作坊文件
- **🤖 更新第 2 章基準** 從 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.27.1` 涵蓋 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`，並且 `microsoft-foundry-integration.md`；驗證註記日期更新為 2026-07-13
- **🧩 升級 AI 代理程式擴充功能** 從 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 至目前的 `1.0.0-beta.5` 版本，更新第 2 章 README 和 `agents.md`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 更新為 `1.27.1`

#### 相關 azd 版本的注意事項 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** 支援 Azure Functions Flex Consumption 的 Go、 `azd config sub-filter` 依租用戶篩選訂用帳戶、自包含的擴充功能套件 (`azd x pack --bundle`)，以及 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 為 Azure AI Foundry 專案建立模型/直接在 agents 中 `azure.yaml` (不需 Bicep 的/不需 Terraform 的 init)、App Service 的容器部署支援 (`host: appservice` + `language: docker`)、直接使用 `-s/--source` 執行 `azd extension` 命令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 用於 `azd extension install`的旗標，預設排除已棄用的模型/配額提示，以及多項錯誤修正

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
**此版本補上 azd-coverage 分析發現的剩餘中階內容缺口：如何撰寫並發布自己的範本、可重現的開發容器/Codespaces 環境、Pulumi 基礎結構提供者、Azure DevOps CI/CD 操作指南、服務主體驗證、主機選擇指南 (AKS/Spring Apps), `azd restore`/`azd package` 說明、hook 錯誤處理，以及團隊/共用環境實務.**

#### 新增
- **🧱 第 4 章新課程** `docs/chapter-04-infrastructure/custom-templates.md` — 撰寫自己的 azd 範本：必要結構 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 欄位、使用 `uniqueString()` 資源權杖和 `azd-env-name` 標籤參數化基礎結構、使用 `azd init --template <local-path>`在本機測試、發布至 GitHub，以及提交至 Awesome AZD 展示庫
- **📦 第 1 章新課程** `docs/chapter-01-foundation/dev-containers.md` — 使用 Dev Containers 和 GitHub Codespaces 建立可重現的 azd 環境：最小化 `.devcontainer/devcontainer.json` 使用官方 `ghcr.io/azure/azure-dev/azd` 功能、特定語言功能、 `docker-in-docker` 適用於容器主機的設定，以及 `azd auth login --use-device-code` 用於遠端登入的設定
- **🧩 Pulumi 與 azd** 中的區段 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`、Pulumi 資料夾配置、對應至 azd 環境的堆疊、必要輸出/標記，以及相同的 `azd up` / `azd down` 工作流程
- **🎯 主機選擇指南** 位於 `docs/chapter-04-infrastructure/provisioning.md` — 以初學者易懂的方式比較 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`，以及 `springapp`，並提供何時選擇 AKS 或 Azure Spring Apps 的指南
- **🛠️ Azure DevOps CI/CD 操作指南** 位於 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`、使用工作負載身分識別同盟的服務連線 (OIDC)、產生的 `azure-dev.yml`，以及變數群組設定
- **🔑 服務主體 (模式 4)** 新增至 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`、非互動式 `azd auth login` 使用用戶端密碼與同盟/OIDC 認證、適用時機，以及安全的認證儲存方式
- **🪝 Hook 錯誤處理** 中的子章節 `docs/chapter-04-infrastructure/deployment-guide.md` — 結束代碼和 `set -e`, `continueOnError`、使用 `azd hooks run`單獨測試 hooks、依作業系統區分的 shell，以及 `--debug`
- **👥 團隊 / 共用環境** 中的區段 `docs/chapter-03-configuration/configuration.md` — 哪些內容放在 `.azure/`、哪些內容應加入 gitignore、每位開發人員各自的環境、 `azd env list`/`select`，以及在 CI 中提供環境值/CD
- **🧰 `azd restore` 並擴充 `azd package`** 中的說明 `resources/cheat-sheet.md` —還原相依項目並建置可部署的成品，但不進行部署

#### 變更
- **🧭 第 4 章課程表** 已更新，納入新課程「撰寫自己的範本」 (第 3 課)
- **🧭 第 1 章課程表** 已更新，納入新課程「開發容器與 Codespaces」 (第 5 課)；已串接 `bring-your-own-app.md` 與 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初學者補強：多代理程式實作課程、「自備應用程式」、Terraform 與 CI/CD 實作教學
**此版本新增兩堂實作課程，補足初學者完整指南中最重要的缺漏 (一堂可部署的多代理程式實作教學，以及一堂在現有應用程式中新增 azd 的課程)、適合初學者的 hooks 入門介紹、Terraform 搭配 azd 章節、逐步講解 GitHub Actions 管線的實作教學、新預覽擴充功能介紹，以及明確的部署驗證檢查清單.**

#### 新增
- **🤝 第 5 章新課程** `docs/chapter-05-multi-agent/multi-agent-basics.md` —完整的實作課程，可部署的雙代理程式實作教學 (協調器 + 專家代理程式) 使用實際範本 (`contoso-creative-writer`)，內容涵蓋何時使用多代理程式、 `azd up` 工作流程、了解已部署的資源、跨代理程式追蹤、自訂與清除
- **📦 第 1 章新課程** `docs/chapter-01-foundation/bring-your-own-app.md` —如何在現有專案中新增 azd，並使用 `azd init` (「使用目前目錄中的程式碼」)、了解 `azure.yaml` 和 `infra/`, `azd infra generate`、主機偵測，以及使用 `azd up`
- **🌐 Terraform 搭配 azd** 章節已新增至 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` 資料夾配置、必要的 `AZURE_*` 輸出與 `azd-env-name` 標記，以及相同的 `azd up` / `azd down` 工作流程 (補足了先前宣稱支援 Terraform，實際上卻只展示 Bicep 的缺漏)
- **⚙️ GitHub Actions 逐步實作教學** 中的 `docs/chapter-08-production/production-ai-practices.md` —從 GitHub 存放庫到自動化部署： `azd pipeline config`、OIDC 同盟認證 (不需儲存密鑰)、產生的 `azure-dev.yml`，以及密鑰與變數的使用指引
- **🪝 初學者「剛接觸 hooks？」入門介紹** 中的 `docs/chapter-04-infrastructure/deployment-guide.md` —說明 hook 的用途、hook 階段表、第一個最簡單的 hook，以及如何手動執行 hooks： `azd hooks run`
- **✅ "驗證部署」檢查清單** 已新增至 `docs/chapter-01-foundation/first-project.md` —冒煙測試、健康端點檢查，以及明確的成功條件
- **🧩 新預覽擴充功能介紹** `azure.ai.skills` 以及 `azure.ai.connections` (它們的用途，以及何時適合使用) 中 `docs/chapter-08-production/production-ai-practices.md`

#### 變更
- **🧭 第 5 章課程表** 已修正： `multi-agent-basics.md` 現在是第 1 課 (唯一一堂完全以實作為主的課程)，並明確標示第 2 課位於第 6 章，而 Retail 情境是架構藍圖，並非一鍵即可使用的範本
- **🧭 第 1 章課程表** 現在納入新課程「自備應用程式」 (第 4 課)
- **🔗 導覽頁尾** 已更新： `first-project.md` 現在會連結至 `bring-your-own-app.md`

#### 修正
- **🧱 補足了先前宣稱支援 Terraform 卻未提供內容的缺漏** —課程先前提及支援 Terraform，卻未展示相關內容
- **🔀 修正了容易造成誤解的第 5 章交叉連結** 這些連結先前暗示已有完整的多代理程式實作，但實際上只有架構藍圖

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

#### AZD 1.25.6 更新、完整代理程式生命週期命令與 Aspire 品牌更名
**此版本重新依據 `azd` `1.25.6` (2026 年 6 月) 以及 `azure.ai.agents` `0.1.40-preview` 擴充 AI 指引，從「建立代理程式初始架構」涵蓋至完整代理程式生命週期 (測試 → 評估 → 最佳化 → 檢查 → 刪除)，介紹新的 `azure.ai.skills` 與 `azure.ai.connections` 預覽擴充功能，並說明產品品牌已從「.NET Aspire」更名為「Aspire」.**

#### 新增
- **🔁 完整的代理程式生命週期內容** 為文件中的初學者與 AI 工程師提供：
  - `docs/chapter-01-foundation/azd-basics.md` —生命週期表 (建立初始架構 → 測試 → 衡量 → 改進 → 檢查 → 清除) 已新增至擴充功能與 AI 命令一節
  - `docs/chapter-08-production/production-ai-practices.md` —新增「管理代理程式生命週期」一節，涵蓋 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`以及 `delete --force`
  - `resources/cheat-sheet.md` —擴充 AI 代理程式命令，加入 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`以及 `delete --force`
- **🧩 新的預覽擴充功能** 已記錄： `azure.ai.skills` (可重複使用的代理程式技能) 以及 `azure.ai.connections` (Foundry 連線) 已新增至擴充功能表與速查表
- **⏱️ 回應時間指引** — `azd ai agent invoke` 範例現在註明會輸出總延遲時間與第一個位元組所需時間
- **📌 版本橫幅** 已新增至根目錄 README，指引學習者前往 `azd version` 與 `azd upgrade`

#### 變更
- **✅ 已更新驗證基準** 從 `azd 1.23.12` (2026 年 3 月) 改為 `azd 1.25.6` (2026 年 6 月) 適用於所有章節 README 與工作坊文件
- **🤖 第 2 章擴充功能說明** 已從 `azure.ai.agents` `0.1.18-preview` 更新為 `0.1.40-preview`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新為 `1.25.6`
- **🧭 README「azd 最新功能」"** 已更新，著重介紹端對端代理程式生命週期、新的 AI 擴充功能，以及近期提升易用性的修正 (`azd init` 冪等性、 `azd auth login` 清除過期權杖、 `azd tool` 首次執行提示)
- **📖 第 2 章 agents.md (選項 4)** 現在會指引學習者使用部署後的生命週期命令，而非只介紹到 `azd up`

#### 修正
- **🏷️ 產品名稱** —新增 Aspire 品牌更名說明 (「.NET Aspire」現在簡稱為「Aspire」)；azd 對 Aspire 的支援維持不變
- **🔎 即時版本驗證** 已根據 Azure Developer CLI 發佈資訊確認：穩定版 CLI `1.25.6` (2026-06-12) 以及 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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

#### 釐清初學者入門內容、驗證設定，以及最後整理 AZD 命令
**此版本接續 AZD 1.23 驗證作業，進一步檢視適合初學者的文件：釐清以 AZD 為優先的驗證指引、新增本機設定驗證指令碼、依據即時 AZD CLI 驗證重要命令，並移除變更記錄以外過時的英文原始命令參照.**

#### 新增
- **🧪 初學者設定驗證指令碼** 包含 `validate-setup.ps1` 以及 `validate-setup.sh` 讓學習者在開始第 1 章前確認所需工具
- **✅ 初步設定驗證步驟** 已新增至根目錄 README 與第 1 章 README，讓缺少必要條件的情況能在 `azd up`

#### 變更
- **🔐 初學者驗證指引** 現在一致地將 `azd auth login` 視為 AZD 工作流程的主要途徑，並將 `az login` 標示為選用，除非直接使用 Azure CLI 命令
- **📚 第 1 章入門流程** 現在會引導學習者在安裝、驗證及首次部署前，先驗證本機設定
- **🛠️ 驗證器訊息** 現在會明確區分 AZD 初學者流程中的必要條件與選用的 Azure CLI 警告
- **📖 設定、疑難排解與範例文件** 現在會區分必要的 AZD 驗證與選用的 Azure CLI 登入；先前兩者並列時未提供脈絡

#### 修正
- **📋 剩餘的英文原始命令參照** 已更新為目前的 AZD 格式，包括 `azd config show` 速查表中的 `azd monitor --overview` 以及原本預期提供 Azure 入口網站概觀指引的位置
- **🧭 第 1 章對初學者的說明** 已調整措辭，避免過度承諾所有範本與 Azure 資源都能保證零錯誤或回復
- **🔎 即時 CLI 驗證** 已確認目前支援 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`以及 `azd down --force --purge`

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

#### AZD 1.23.12 驗證、擴充工作坊環境與更新 AI 模型
**此版本依據 `azd` `1.23.12`進行文件驗證，更新過時的 AZD 命令範例，將 AI 模型指引更新為目前的預設值，並擴充工作坊說明，除了 GitHub Codespaces，也支援開發容器與本機複製的存放庫.**

#### 新增
- **✅ 核心章節與工作坊文件中的驗證說明** 明確指出經測試的 AZD 基準，供使用較新或較舊 CLI 版本的學習者參考
- **⏱️ 部署逾時指引** 適用於使用以下項目的長時間 AI 應用程式部署： `azd deploy --timeout 1800`
- **🔎 擴充功能檢查步驟** 使用 `azd extension show azure.ai.agents` 於 AI 工作流程文件中
- **🌐 擴充工作坊環境指引** 涵蓋 GitHub Codespaces、開發容器，以及使用 MkDocs 的本機複製存放庫

#### 變更
- **📚 章節簡介 README** 現在一致註明已依據以下版本完成驗證： `azd 1.23.12` 涵蓋基礎、設定、基礎結構、多代理程式、部署前、疑難排解與正式環境等章節
- **🛠️ AZD 命令參照** 已在各文件中更新為目前的格式：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 或 `azd env get-value(s)` 視情境而定
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 適用於原本預期介紹 Application Insights 概觀的位置
- **🧪 佈建預覽範例** 已簡化為目前支援的用法，例如 `azd provision --preview` 以及 `azd provision --preview -e production`
- **🧭 工作坊流程** 已更新，讓學習者可在 Codespaces、開發容器或本機複製的存放庫中完成實驗室，不再預設只能在 Codespaces 執行
- **🔐 驗證指引** 現在優先使用 `azd auth login` 進行 AZD 工作流程，並將 `az login` 列為直接使用 Azure CLI 命令時的選用方式

#### 修正
- **🪟 Windows 安裝命令** 已統一為目前的 `winget` 安裝指南中的套件大小寫
- **🐧 Linux 安裝指引** 已修正，避免提供不受支援的發行版專用 `azd` 套件管理員指令，並在適當情況下改為指向發行版本資產
- **📦 AI 模型範例** 已從舊版預設值（例如 `gpt-35-turbo` 和 `text-embedding-ada-002` ）更新為目前的範例，例如 `gpt-4.1-mini`, `gpt-4.1`，以及 `text-embedding-3-large`
- **📋 部署與診斷程式碼片段** 已修正為在記錄、指令碼和疑難排解步驟中使用目前的環境與狀態指令
- **⚙GitHub Actions 指南** 已從 `Azure/setup-azd@v1.0.0` 更新為 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 同意指南** 已從 `azd mcp consent` 更新為 `azd copilot consent list`

#### 改進項目
- **🧠 AI 章節指南** 現在更清楚說明對預覽版敏感的 `azd ai` 行為、租用戶專屬登入、目前的擴充功能用法，以及更新後的模型部署建議
- **🧪 工作坊指示** 現在使用更貼近實際的版本範例，並以更清楚的環境設定說明支援實作實驗室
- **📈 生產環境與疑難排解文件** 現在更符合目前的監控、備援模型和成本層級範例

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

#### AZD AI CLI 指令、內容驗證與範本擴充
**此版本新增 `azd ai`, `azd extension`，以及 `azd mcp` 涵蓋所有 AI 相關章節的指令，修正 agents.md 中的失效連結與已棄用程式碼、更新速查表，並全面改版 Example Templates 章節，加入經過驗證的說明和新的 Azure AI AZD 範本.**

#### 新增
- **🤖 AZD AI CLI 涵蓋內容** 涵蓋 7 個檔案 (先前僅在第 8 章提供):
  - `docs/chapter-01-foundation/azd-basics.md` — 新增「擴充功能與 AI 指令」章節，介紹 `azd extension`, `azd ai agent init`，以及 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 選項 4： `azd ai agent init` 並附有比較表 (範本與資訊清單方式)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` —「Foundry 的 AZD 擴充功能」與「代理程式優先部署」子章節
  - `docs/chapter-05-multi-agent/README.md` — 快速入門現在同時展示範本和以資訊清單為基礎的部署方式
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 部署章節現在納入 `azd ai agent init` 選項
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` —「用於診斷的 AZD AI 擴充功能指令」子章節
  - `resources/cheat-sheet.md` — 新增「AI 與擴充功能指令」章節，包含 `azd extension`, `azd ai agent init`, `azd mcp`，以及 `azd infra generate`
- **📦 新的 AZD AI 範例範本** 位於 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET RAG 聊天應用程式，採用 Blazor WebAssembly、Semantic Kernel，並支援語音聊天
  - **azure-search-openai-demo-java** — Java RAG 聊天應用程式，使用 Langchain4J 搭配 ACA/AKS 部署選項
  - **contoso-creative-writer** — 多代理程式創意寫作應用程式，使用 Azure AI Agent Service、Bing Grounding 和 Prompty
  - **serverless-chat-langchainjs** — 無伺服器 RAG，使用 Azure Functions + LangChain.js + Cosmos DB，並支援 Ollama 本機開發
  - **chat-with-your-data-solution-accelerator** — 企業級 RAG 加速器，包含管理員入口網站、Teams 整合和 PostgreSQL/Cosmos DB 選項
  - **azure-ai-travel-agents** — 多代理程式 MCP 協調參考應用程式，伺服器使用 .NET、Python、Java 和 TypeScript
  - **azd-ai-starter** — 精簡的 Azure AI 基礎結構 Bicep 入門範本
  - **🔗 Awesome AZD AI Gallery 連結** — 參考 [awesome-azd AI Gallery](https://azure.github.io/awesome-azd/?tags=ai) (80 多個範本)

#### 已修正
- **🔗 agents.md 導覽**: 上一個/下一個連結現在符合第 2 章 README 的課程順序 (Microsoft Foundry 整合 → 代理程式 → AI 模型部署)
- **🔗 agents.md 失效連結**: `production-ai-practices.md` 已修正為 `../chapter-08-production/production-ai-practices.md` (3 處)
- **📦 agents.md 已棄用程式碼**: 已將 `opencensus` 取代為 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 無效 API**: 已將 `max_tokens` 從 `create_agent()` 移至 `create_run()` 做為 `max_completion_tokens`
- **🔢 agents.md 權杖計數**: 已將粗略的 `len//4` 估算值取代為 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 已將服務從「Cognitive Search + App Service」更正為「Azure AI Search + Azure Container Apps」 (預設主機已於 2024 年 10 月變更)
- **contoso-chat**: 已更新說明以提及 Azure AI Foundry + Prompty，與存放庫的實際標題和技術堆疊一致

#### 已移除
- **ai-document-processing**: 已移除無法運作的範本參考 (存放庫無法公開存取，不能做為 AZD 範本)

#### 改進項目
- **📝 agents.md 練習**: 練習 1 現在會顯示預期輸出和 `azd monitor` 步驟；練習 2 加入完整的 `FunctionTool` 註冊程式碼；練習 3 將含糊的指引改為明確的 `prepdocs.py` 指令
- **📚 agents.md 資源**: 已將文件連結更新為目前的 Azure AI Agent Service 文件和快速入門
- **📋 agents.md 後續步驟表格**: 已新增 AI Workshop Lab 連結，完整涵蓋本章內容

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

#### 課程導覽強化
**此版本以強化的表格格式改善 README.md 的章節導覽.**

#### 變更項目
- <strong>課程地圖表格</strong>: 已強化，加入直接的課程連結、時間估計和複雜度評等
- <strong>資料夾清理</strong>: 已移除多餘的舊資料夾 (部署/、入門/、部署前/、疑難排解/)
- <strong>連結驗證</strong>: 已驗證課程地圖表格中的 21 個以上內部連結

### [v3.16.0] - 2026-02-05

#### 產品名稱更新
**此版本將產品參考更新為 Microsoft 目前的品牌名稱.**

#### 變更項目
- **Microsoft Foundry → Microsoft Foundry**: 已更新所有非翻譯檔案中的參考
- **Azure AI Agent Service → Foundry Agents**: 已更新服務名稱以符合目前的品牌名稱

#### 已更新的檔案
- `README.md` - 課程主要首頁
- `changelog.md` - 版本歷程
- `course-outline.md` - 課程結構
- `docs/chapter-02-ai-development/agents.md` - AI 代理程式指南
- `examples/README.md` - 範例文件
- `workshop/README.md` - 工作坊首頁
- `workshop/docs/index.md` - 工作坊索引
- `workshop/docs/instructions/*.md` - 所有工作坊指示檔案

---

### [v3.15.0] - 2026-02-05

#### 重大存放庫重組：以章節為基礎的資料夾名稱
**此版本將文件重組到專屬章節資料夾，讓導覽更清楚.**

#### 資料夾重新命名
舊資料夾已由以章節編號命名的資料夾取代：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新增： `docs/chapter-05-multi-agent/`

#### 檔案移轉
| 檔案 | 來源 | 目的地 |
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

#### 新增
- **📚 章節 README 檔案**: 在每個章節資料夾中建立 README.md，內容包括：
  - 學習目標與所需時間
  - 含說明的課程表格
  - 快速入門指令
  - 前往其他章節的導覽

#### 變更項目
- **🔗 已更新所有內部連結**: 所有文件檔案中更新了 78 個以上的路徑
- **🗺主要 README.md**: 已更新課程地圖，採用新的章節結構
- **📝 範例/README.md**: 已更新指向章節資料夾的交叉參照

#### 已移除
- 舊資料夾結構 (getting-started/、microsoft-foundry/、deployment/、pre-deployment/、troubleshooting/、ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 存放庫重組：章節導覽
**此版本新增了章節導覽 README 檔案 (已由 v3.15.0 取代).**

---

### [v3.13.0] - 2026-02-05

#### 全新 AI 代理程式指南
**此版本新增完整指南，說明如何使用 Azure Developer CLI 部署 AI 代理程式.**

#### 新增
- **🤖 docs/microsoft-foundry/agents.md**: 完整指南涵蓋：
  - AI 代理程式的定義，以及其與聊天機器人的差異
  - 三種快速入門代理程式範本 (Foundry Agents、Prompty、RAG)
  - 代理程式架構模式 (單一代理程式、RAG、多代理程式)
  - 工具設定與自訂
  - 監控與指標追蹤
  - 成本考量與最佳化
  - 常見疑難排解情境
  - 三個包含成功條件的實作練習

#### 內容結構
- <strong>簡介</strong>: 適合初學者的代理程式概念
- <strong>快速入門</strong>: 使用以下方式部署代理程式： `azd init --template get-started-with-ai-agents`
- <strong>架構模式</strong>: 代理程式模式的視覺化圖表
- <strong>設定</strong>: 工具設定與環境變數
- <strong>監控</strong>: Application Insights 整合
- <strong>練習</strong>: 循序漸進的實作學習 (每個練習 20–45 分鐘)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 環境更新
**此版本更新開發容器設定，採用現代化工具和更完善的預設值，改善 AZD 學習體驗.**

#### 變更項目
- **🐳 基礎映像**: 已從 `python:3.12-bullseye` 更新為 `python:3.12-bookworm` (最新的 Debian 穩定版)
- **📛 容器名稱**: 為求清楚，已從「Python 3」重新命名為「AZD for Beginners」

#### 新增
- **🔧 新的 Dev Container 功能**:
  - `azure-cli` 並啟用 Bicep 支援
  - `node:20` (供 AZD 範本使用的 LTS 版本)
  - `github-cli` 用於範本管理
  - `docker-in-docker` 用於容器應用程式部署

- **🔌 連接埠轉送**: 已預先設定常見開發用途的連接埠：
  - 8000 (MkDocs 預覽)
  - 3000 (Web 應用程式)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 新的 VS Code 擴充功能**:
  - `ms-python.vscode-pylance` - 增強 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions 支援
  - `ms-azuretools.vscode-docker` - Docker 支援
  - `ms-azuretools.vscode-bicep` - Bicep 語言支援
  - `ms-azure-devtools.azure-resource-groups` - Azure 資源管理
  - `yzhang.markdown-all-in-one` - Markdown 編輯
  - `DavidAnson.vscode-markdownlint` - Markdown lint
  - `bierner.markdown-mermaid` - Mermaid 圖表支援
  - `redhat.vscode-yaml` - YAML 支援 (適用於 azure.yaml)
  - `eamodio.gitlens` - Git 視覺化
  - `mhutchie.git-graph` - Git 歷程記錄

- **⚙️ VS Code 設定**: 新增 Python 直譯器、儲存時格式化及移除空白字元的預設設定

- **📦 已更新 requirements-dev.txt**:
  - 新增 MkDocs minify 外掛程式
  - 新增用於程式碼品質管理的 pre-commit
  - 新增 Azure SDK 套件 (azure-identity、azure-mgmt-resource)

#### 修正
- <strong>建立後命令</strong>: 現在會在容器啟動時驗證 AZD 和 Azure CLI 是否已安裝

---

### [v3.11.0] - 2026-02-05

#### 重新打造更適合初學者的 README
**此版本大幅改善 README.md，讓初學者更容易上手，並為 AI 開發人員新增重要資源.**

#### 新增
- **🆚 Azure CLI 與 AZD 比較**: 清楚說明何時使用各項工具，並提供實用範例
- **🌟 Awesome AZD 連結**: 直接連結至社群範本庫和貢獻資源：
  - [Awesome AZD 範本庫](https://azure.github.io/awesome-azd/) - 200 多個可立即部署的範本
  - [提交範本](https://github.com/Azure/awesome-azd/issues) - 社群貢獻
- **🎯 快速入門指南**: 簡化為 3 步驟的入門說明 (安裝 → 登入 → 部署)
- **📊 依經驗程度提供導覽的表格**: 根據開發人員的經驗，清楚指引從何處開始

#### 變更
- **README 結構**: 重新整理內容，循序漸進地呈現資訊，並將重要資訊放在前面
- <strong>簡介章節</strong>: 改寫內容，向完全的初學者說明「 `azd up`」的魔法
- <strong>移除重複內容</strong>: 移除重複的疑難排解章節
- <strong>疑難排解命令</strong>: 修正 `azd logs` 參照，改為使用有效的 `azd monitor --logs`

#### 修正
- **🔐 驗證命令**: 新增 `azd auth login` 和 `azd auth logout` 至 cheat-sheet.md
- <strong>無效的命令參照</strong>: 從 README 的疑難排解章節移除剩餘的 `azd logs` 項

#### 注意事項
- <strong>範圍</strong>: 變更已套用至主要 README.md 和資源/cheat-sheet.md
- <strong>目標對象</strong>: 改善內容特別針對剛接觸 AZD 的開發人員

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 命令正確性更新
**此版本修正文件中不存在的 AZD 命令，確保所有程式碼範例皆使用有效的 Azure Developer CLI 語法.**

#### 修正
- **🔧 移除不存在的 AZD 命令**: 全面稽核並修正無效命令：
  - `azd logs` (不存在) → 已替換為 `azd monitor --logs` 或 Azure CLI 替代方案
  - `azd service` 子命令 (不存在) → 已替換為 `azd show` 和 Azure CLI
  - `azd infra import/export/validate` (不存在) → 已移除或替換為有效的替代方案
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 旗標 (不存在) → 已移除
  - `azd provision --what-if/--rollback` 旗標 (不存在) → 已更新為使用 `--preview`
  - `azd config validate` (不存在) → 已替換為 `azd config list`
  - `azd info`, `azd history`, `azd metrics` (不存在) → 已移除

- **📚 已更新命令修正的檔案**:
  - `resources/cheat-sheet.md`: 大幅改寫命令參考
  - `docs/deployment/deployment-guide.md`: 修正復原和部署策略
  - `docs/troubleshooting/debugging.md`: 修正記錄分析章節
  - `docs/troubleshooting/common-issues.md`: 更新疑難排解命令
  - `docs/troubleshooting/ai-troubleshooting.md`: 修正 AZD 偵錯章節
  - `docs/getting-started/azd-basics.md`: 修正監視命令
  - `docs/getting-started/first-project.md`: 更新監視和偵錯範例
  - `docs/getting-started/installation.md`: 修正說明和版本範例
  - `docs/pre-deployment/application-insights.md`: 修正記錄檢視命令
  - `docs/pre-deployment/coordination-patterns.md`: 修正代理程式偵錯命令

- **📝 版本參照已更新**: 
  - `docs/getting-started/installation.md`: 將寫死的 `1.5.0` 版本改為通用 `1.x.x` ，並附上版本發行頁面連結

#### 變更
- <strong>復原策略</strong>: 更新文件，改為使用 Git 復原 (AZD 沒有內建復原功能)
- <strong>記錄檢視</strong>: 已將 `azd logs` 參照替換為 `azd monitor --logs`, `azd monitor --live`以及 Azure CLI 命令
- <strong>效能章節</strong>: 已移除不存在的平行/和增量部署旗標，並提供有效的替代方案

#### 技術詳細資料
- **有效的 AZD 命令**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **有效的 azd monitor 旗標**: `--live`, `--logs`, `--overview`
- <strong>已移除的功能</strong>: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 注意事項
- <strong>驗證</strong>: 已根據 Azure Developer CLI v1.23.x 驗證命令

---

### [v3.9.0] - 2026-02-05

#### 工作坊完成與文件品質更新
**此版本完成互動式工作坊模組、修正所有失效的文件連結，並改善使用 Microsoft AZD 的 AI 開發人員整體內容品質.**

#### 新增
- **📝 CONTRIBUTING.md**: 新的貢獻指南文件，內容包括：
  - 清楚說明如何回報問題及提出變更建議
  - 新增內容的文件撰寫標準
  - 程式碼範例指南和提交訊息慣例
  - 社群參與資訊

#### 已完成
- **🎯 工作坊模組 7 (總結)**: 已完整完成總結模組，內容包括：
  - 工作坊成果的完整摘要
  - 涵蓋 AZD、範本和 Microsoft Foundry 的重要概念精通章節
  - 延續學習旅程的建議
  - 附有難度評級的工作坊挑戰練習
  - 社群意見回饋和支援連結

- **📚 工作坊模組 3 (拆解)**: 已更新學習目標，內容包括：
  - 啟用 GitHub Copilot 與 MCP 伺服器的指南
  - 了解 AZD 範本資料夾結構
  - 基礎結構即程式碼 (Bicep) 組織模式
  - 實作實驗室指示

- **🔧 工作坊模組 6 (拆除)**: 已完成，內容包括：
  - 資源清理和成本管理目標
  - `azd down` 使用方式，確保安全解除佈建基礎結構
  - 已軟刪除認知服務的復原指南
  - 使用 GitHub Copilot 和 Azure 入口網站進行延伸探索的提示

#### 修正
- **🔗 修正失效連結**: 已修正 15 個以上失效的內部文件連結：
  - `docs/ai-foundry/ai-model-deployment.md`: 修正指向 microsoft-foundry-integration.md 的路徑
  - `docs/troubleshooting/ai-troubleshooting.md`: 修正 ai-model-deployment.md 和 production-ai-practices.md 的路徑
  - `docs/getting-started/first-project.md`: 將不存在的 cicd-integration.md 替換為 deployment-guide.md
  - `examples/retail-scenario.md`: 修正 FAQ 和疑難排解指南的路徑
  - `examples/container-app/microservices/README.md`: 修正課程首頁和部署指南的路徑
  - `resources/faq.md` 和 `resources/glossary.md`: 更新 AI 章節參照
  - `course-outline.md`: 修正講師指南和 AI 工作坊實驗室參照

- **📅 工作坊狀態橫幅**: 已從「建置中」更新為工作坊進行中狀態，日期為 2026 年 2 月

- **🔗 工作坊導覽**: 修正工作坊 README.md 中指向不存在的 lab-1-azd-basics 資料夾的失效導覽連結

#### 變更
- <strong>工作坊簡報</strong>: 移除「建置中」警告；工作坊現已完成並可供使用
- <strong>導覽一致性</strong>: 確保所有工作坊模組都有適當的模組間導覽
- <strong>學習路徑參照</strong>: 更新章節交互參照，改用正確的 microsoft-foundry 路徑

#### 已驗證
- ✅ 所有英文 Markdown 檔案的內部連結皆有效
- ✅ 工作坊模組 0 至 7 均已完成並包含學習目標
- ✅ 章節與模組之間的導覽運作正常
- ✅ 內容適合使用 Microsoft AZD 的 AI 開發人員
- ✅ 全程維持適合初學者的語言和結構
- ✅ CONTRIBUTING.md 為社群貢獻者提供清楚的指引

#### 技術實作
- <strong>連結驗證</strong>: 自動化 PowerShell 指令碼已驗證所有 .md 內部連結
- <strong>內容稽核</strong>: 人工檢視工作坊完整性及其對初學者的適用性
- <strong>導覽系統</strong>: 已採用一致的章節和模組導覽模式

#### 注意事項
- <strong>範圍</strong>: 變更僅套用至英文文件
- <strong>翻譯</strong>: 此版本未更新翻譯資料夾 (之後將透過自動翻譯同步)
- <strong>工作坊時長</strong>: 完整工作坊現在提供 3 至 4 小時的實作學習

---

### [v3.8.0] - 2025-11-19

#### 進階文件：監視、安全性與多代理程式模式
**此版本新增 A 級完整課程，涵蓋 Application Insights 整合、驗證模式，以及適用於正式環境部署的多代理程式協調.**

#### 新增
- **📊 Application Insights 整合課程**: 中的 `docs/pre-deployment/application-insights.md`:
  - 以 AZD 為主的部署，並自動佈建
  - Application Insights + Log Analytics 的完整 Bicep 範本
  - 具備自訂遙測功能且可正常運作的 Python 應用程式 (超過 1,200 行)
  - AI/LLM 監視模式 (Microsoft Foundry Models 權杖/成本追蹤)
  - 6 個 Mermaid 圖表 (架構、分散式追蹤、遙測流程)
  - 3 個實作練習 (警示、儀表板、AI 監視)
  - Kusto 查詢範例和成本最佳化策略
  - 即時串流指標和即時偵錯
  - 40 至 50 分鐘的學習時間，涵蓋可用於正式環境的模式

- **🔐 驗證與安全性模式課程**: 中的 `docs/getting-started/authsecurity.md`:
  - 3 種驗證模式 (連接字串、Key Vault、受控識別)
  - 用於安全部署的完整 Bicep 基礎結構範本
  - 整合 Azure SDK 的 Node.js 應用程式程式碼
  - 3 個完整練習 (啟用受控識別、使用者指派識別、Key Vault 輪替)
  - 安全性最佳實務和 RBAC 設定
  - 疑難排解指南和成本分析
  - 可用於正式環境的無密碼驗證模式

- **🤖 多代理程式協調模式課程**: 中的 `docs/pre-deployment/coordination-patterns.md`:
  - 5 種協調模式 (循序、平行、階層式、事件驅動、共識)
  - 完整的協調器服務實作 (Python/Flask，超過 1,500 行)
  - 3 種專用代理程式實作 (研究、撰寫、編輯)
  - 用於訊息佇列的 Service Bus 整合
  - 用於分散式系統的 Cosmos DB 狀態管理
  - 展示代理程式互動的 6 個 Mermaid 圖表
  - 3 個進階練習 (逾時處理、重試邏輯、斷路器)
  - 成本明細 ($240-565/每月) 並提供最佳化策略
  - 用於監視的 Application Insights 整合

#### 強化
- <strong>部署前章節</strong>: 現在包含完整的監視和協調模式
- <strong>快速入門章節</strong>: 已新增專業驗證模式
- <strong>正式環境就緒</strong>: 涵蓋從安全性到可觀測性的完整內容
- <strong>課程大綱</strong>: 已更新，納入第 3 章和第 6 章的新課程

#### 變更
- <strong>學習進程</strong>: 在整個課程中更完善地整合安全性和監視
- <strong>文件品質</strong>: 一致維持 A 級標準 (95-97%) 適用於新課程
- <strong>正式環境模式</strong>: 涵蓋企業部署的完整端對端內容

#### 改善
- <strong>開發人員體驗</strong>: 提供從開發到正式環境監視的明確路徑
- <strong>安全性標準</strong>: 驗證和秘密管理的專業模式
- <strong>可觀測性</strong>: 與 AZD 完整整合 Application Insights
- **AI 工作負載**: 針對 Microsoft Foundry Models 和多代理程式系統的專門監視

#### 已驗證
- ✅ 所有課程都包含完整且可運作的程式碼 (而非程式碼片段)
- ✅ 以 Mermaid 圖表輔助視覺化學習 (3 個課程共 19 個)
- ✅ 附有驗證步驟的實作練習 (共 9 個)
- ✅ 可透過以下方式部署的正式環境就緒 Bicep 範本： `azd up`
- ✅ 成本分析和最佳化策略
- ✅ 疑難排解指南和最佳實務
- ✅ 附有驗證命令的知識檢核點

#### 文件評分結果
- **文件/部署前/application-insights.md**: - 完整的監視指南
- **文件/快速入門/authsecurity.md**: - 專業安全性模式
- **文件/部署前/coordination-patterns.md**: - 進階多代理程式架構
- <strong>整體新增內容</strong>: - 維持一致的高品質標準

#### 技術實作
- **Application Insights**: Log Analytics + 自訂遙測 + 分散式追蹤
- <strong>驗證</strong>: 受控識別 + Key Vault + RBAC 模式
- <strong>多代理程式</strong>: Service Bus + Cosmos DB + Container Apps + 協調
- <strong>監控</strong>: 即時指標 + Kusto 查詢 + 警示 + 儀表板
- <strong>成本管理</strong>: 取樣策略、保留原則、預算控制

### [v3.7.0] - 2025-11-19

#### 文件品質改進與全新的 Microsoft Foundry Models 範例
**此版本提升了整個儲存庫的文件品質，並新增完整的 Microsoft Foundry Models 部署範例，包含 gpt-4.1 聊天介面.**

#### 新增
- **🤖 Microsoft Foundry Models 聊天範例**: 完整的 gpt-4.1 部署，並在以下位置提供可運作的實作 `examples/azure-openai-chat/`:
  - 完整的 Microsoft Foundry Models 基礎架構 (gpt-4.1 模型部署)
  - 具備對話記錄的 Python 命令列聊天介面
  - 整合 Key Vault，以安全地儲存 API 金鑰
  - Token 使用量追蹤與成本估算
  - 速率限制與錯誤處理
  - 完整的 README，附有 35-45 分鐘部署指南
  - 11 個可供正式環境使用的檔案 (Bicep 範本、Python 應用程式、設定)
- **📚 文件練習**: 在設定指南中新增實作練習：
  - 練習 1：多環境設定 (15 分鐘)
  - 練習 2：祕密管理實作 (10 分鐘)
  - 明確的成功標準與驗證步驟
- **✅ 部署驗證**: 在部署指南中新增驗證章節：
  - 健康狀態檢查程序
  - 成功標準檢查清單
  - 所有部署命令的預期輸出
  - 疑難排解快速參考

#### 強化
- **範例/README.md**: 提升至 A 級品質 (93%):
  - 在所有相關章節中新增 azure-openai-chat
  - 將本機範例數量從 3 更新為 4
  - 新增至 AI 應用程式範例表格
  - 整合至中階使用者快速入門
  - 新增至 Microsoft Foundry 範本章節
  - 更新比較矩陣與技術探索章節
- <strong>文件品質</strong>: 從 B+ 提升 (87%) → A- (92%) 涵蓋 docs 資料夾：
  - 為重要命令範例新增預期輸出
  - 納入設定變更的驗證步驟
  - 透過實作練習強化動手學習

#### 變更
- <strong>學習進程</strong>: 更妥善地整合適合中階學習者的 AI 範例
- <strong>文件結構</strong>: 提供成果明確、可付諸實行的練習
- <strong>驗證流程</strong>: 在重要工作流程中加入明確的成功標準

#### 改進
- <strong>開發人員體驗</strong>: Microsoft Foundry Models 部署現在只需 35-45 分鐘 (相較之下，複雜替代方案需 60-90 分鐘)
- <strong>成本透明度</strong>: 明確的成本估算 ($50-200/月) 適用於 Microsoft Foundry Models 範例
- <strong>學習路徑</strong>: AI 開發人員可透過 azure-openai-chat 輕鬆入門
- <strong>文件標準</strong>: 一致的預期輸出與驗證步驟

#### 已驗證
- ✅ Microsoft Foundry Models 範例已完整運作，並使用 `azd up`
- ✅ 所有 11 個實作檔案的語法皆正確
- ✅ README 指示與實際部署體驗相符
- ✅ 已更新 8 個以上位置的文件連結
- ✅ 範例索引正確列出 4 個本機範例
- ✅ 表格中沒有重複的外部連結
- ✅ 所有導覽參照皆正確

#### 技術實作
- **Microsoft Foundry Models 架構**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 支援受控識別，並將祕密儲存在 Key Vault 中
- <strong>監控</strong>: Application Insights 整合
- <strong>成本管理</strong>: Token 追蹤與使用量最佳化
- <strong>部署</strong>: 單一 `azd up` 命令即可完成設定

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署範例
**此版本透過 Azure Developer CLI（AZD）新增完整、可供正式環境使用的容器應用程式部署範例，並提供完整文件及學習路徑整合 (AZD)，並附有完整文件及學習路徑整合.**

#### 新增
- **🚀 Container App 範例**: 新增的本機範例位於 `examples/container-app/`:
  - [主指南](examples/container-app/README.md)：完整概述容器化部署、快速入門、正式環境與進階模式
  - [簡易 Flask API](../../examples/container-app/simple-flask-api)：適合初學者的 REST API，具備縮減至零、健康狀態探查、監控與疑難排解功能
  - [微服務架構](../../examples/container-app/microservices)：可供正式環境使用的多服務部署 (API 閘道、產品、訂單、使用者、通知)、非同步訊息、Service Bus、Cosmos DB、Azure SQL、分散式追蹤、藍綠部署/金絲雀部署
- <strong>最佳做法</strong>: 容器化工作負載的安全性、監控、成本最佳化與 CI/CD 指引
- <strong>程式碼範例</strong>: 完整的 `azure.yaml`、Bicep 範本，以及多語言服務實作 (Python、Node.js、C#、Go)
- <strong>測試與疑難排解</strong>: 端對端測試案例、監控命令、疑難排解指引

#### 變更
- **README.md**: 已更新，於「本機範例 - 容器應用程式」中介紹並連結新的容器應用程式範例
- **範例/README.md**: 已更新，強調容器應用程式範例、加入比較矩陣項目，並更新技術/架構參照
- <strong>課程大綱與學習指南</strong>: 已更新相關章節，參照新的容器應用程式範例與部署模式

#### 已驗證
- ✅ 所有新範例皆可使用 `azd up` 部署，並遵循最佳做法
- ✅ 已更新文件交互連結與導覽
- ✅ 範例涵蓋從初學者到進階的情境，包括正式環境微服務

#### 備註
- <strong>範圍</strong>: 僅限英文文件與範例
- <strong>後續步驟</strong>: 在未來版本中加入更多進階容器模式與 CI/CD 自動化

### [v3.5.0] - 2025-11-19

#### 產品重新命名：Microsoft Foundry
**此版本將所有英文文件中的產品名稱從「Microsoft Foundry」全面更名為「Microsoft Foundry」，以反映 Microsoft 的官方重新命名.**

#### 變更
- **🔄 產品名稱更新**: 將「Microsoft Foundry」全面重新命名為「Microsoft Foundry」
  - 已更新資料夾中所有英文文件的參照 `docs/` 資料夾
  - 已重新命名資料夾： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 已重新命名檔案： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 在 7 個文件檔案中，總計更新了 23 個內容參照

- **📁 資料夾結構變更**:
  - `docs/ai-foundry/` 重新命名為 `docs/microsoft-foundry/`
  - 已更新所有交互參照，以反映新的資料夾結構
  - 已驗證所有文件中的導覽連結

- **📄 檔案重新命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已更新所有內部連結，改為參照新的檔名

#### 已更新檔案
- <strong>章節文件</strong> (7 個檔案):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新 3 個導覽連結
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 更新 4 個產品名稱參照
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 先前的更新已採用 Microsoft Foundry (名稱)
  - `docs/microsoft-foundry/production-ai-practices.md` - 更新 3 個參照 (概述、社群回饋、文件)
  - `docs/getting-started/azd-basics.md` - 更新 4 個交互參照連結
  - `docs/getting-started/first-project.md` - 更新 2 個章節導覽連結
  - `docs/getting-started/installation.md` - 更新 2 個下一章連結
  - `docs/troubleshooting/ai-troubleshooting.md` - 更新 3 個參照 (導覽、Discord 社群)
  - `docs/troubleshooting/common-issues.md` - 更新 1 個導覽連結
  - `docs/troubleshooting/debugging.md` - 更新 1 個導覽連結

- <strong>課程結構檔案</strong> (2 個檔案):
  - `README.md` - 更新 17 個參照 (課程概述、章節標題、範本章節、社群見解)
  - `course-outline.md` - 更新 14 個參照 (概述、學習目標、章節資源)

#### 已驗證
- ✅ 英文文件中不再有任何「ai-foundry」資料夾路徑參照
- ✅ 英文文件中不再有任何「Microsoft Foundry」產品名稱參照
- ✅ 新資料夾結構中的所有導覽連結皆可正常使用
- ✅ 已成功完成檔案與資料夾重新命名
- ✅ 已驗證各章節之間的交互參照

#### 備註
- <strong>範圍</strong>: 變更僅套用至以下資料夾中的英文文件 `docs/` 資料夾
- <strong>翻譯</strong>: 翻譯資料夾 (`translations/`) 此版本未更新
- <strong>工作坊</strong>: 工作坊教材 (`workshop/`) 此版本未更新
- <strong>範例</strong>: 範例檔案可能仍參照舊名稱 (將於未來更新處理)
- <strong>外部連結</strong>: 外部 URL 與 GitHub 儲存庫參照維持不變

#### 貢獻者遷移指南
如果您的本機分支或文件仍參照舊結構：
1. 更新資料夾參照： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新檔案參照： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替換產品名稱：「Microsoft Foundry」→「Microsoft Foundry」
4. 確認所有內部文件連結仍可正常使用

---

### [v3.4.0] - 2025-10-24

#### 基礎結構預覽與驗證功能強化
**此版本完整支援 Azure Developer CLI 的新預覽功能，並改善工作坊使用者體驗.**

#### 新增
- **🧪 azd provision --preview 功能文件**: 完整介紹新的基礎結構預覽功能
  - 小抄中的命令參考與使用範例
  - 在佈建指南中詳細說明整合方式、使用案例與優點
  - 整合部署前檢查，讓部署驗證更安全
  - 更新入門指南，採用安全優先的部署做法
- **🚧 工作坊狀態橫幅**: 專業的 HTML 橫幅，顯示工作坊的開發狀態
  - 採用漸層設計與施工指示圖示，清楚傳達資訊給使用者
  - 顯示上次更新時間戳記，提升透明度
  - 採用行動裝置自適應設計，適用於各種裝置

#### 強化
- <strong>基礎結構安全性</strong>: 將預覽功能整合至整份部署文件
- <strong>部署前驗證</strong>: 自動化指令碼現在會納入基礎結構預覽測試
- <strong>開發人員工作流程</strong>: 更新命令順序，將預覽納入最佳做法
- <strong>工作坊體驗</strong>: 明確告知使用者內容的開發狀態與預期

#### 變更
- <strong>部署最佳做法</strong>: 現在建議採用預覽優先的工作流程
- <strong>文件流程</strong>: 將基礎結構驗證提前至學習流程中
- <strong>工作坊呈現方式</strong>: 以專業方式說明狀態，並清楚列出開發時程

#### 改進
- <strong>安全優先的方法</strong>: 現在可在部署前驗證基礎結構變更
- <strong>團隊協作</strong>: 可分享預覽結果以供審查與核准
- <strong>成本意識</strong>: 在佈建前更了解資源成本
- <strong>風險降低</strong>: 透過事前驗證減少部署失敗

#### 技術實作
- <strong>多文件整合</strong>: 在 4 個重要檔案中記錄預覽功能
- <strong>命令模式</strong>: 整份文件中的語法與範例保持一致
- <strong>最佳做法整合</strong>: 在驗證工作流程與指令碼中加入預覽
- <strong>視覺指示</strong>: 清楚標示全新功能，方便使用者發現

#### 工作坊基礎架構
- <strong>狀態資訊</strong>: 採用漸層樣式的專業 HTML 橫幅
- <strong>使用者體驗</strong>: 清楚呈現開發狀態，避免造成混淆
- <strong>專業呈現</strong>: 維持儲存庫的可信度，同時明確說明預期
- <strong>時程透明度</strong>: 標示 2025 年 10 月的上次更新時間戳記，以利追蹤

### [v3.3.0] - 2025-09-24

#### 強化工作坊教材與互動式學習體驗
**此版本新增完整的工作坊教材，包含瀏覽器式互動指南與架構化學習路徑.**

#### 新增
- **🎥 互動式工作坊指南**: 可透過 MkDocs 預覽功能在瀏覽器中使用的工作坊體驗
- **📝 架構化工作坊指示**: 從探索到自訂的 7 步驟引導式學習路徑
  - 0-Introduction：工作坊概述與設定
  - 1-Select-AI-Template：範本探索與選取流程
  - 2-Validate-AI-Template：部署與驗證程序
  - 3-Deconstruct-AI-Template：了解範本架構
  - 4-Configure-AI-Template：設定與自訂
  - 5-Customize-AI-Template：進階修改與反覆調整
  - 6-Teardown-Infrastructure：清除與資源管理
  - 7-Wrap-up：摘要與後續步驟
- **🛠️ 工作坊工具**: 使用 Material 主題設定 MkDocs，提供更完善的學習體驗
- **🎯 實作學習路徑**: 3 步驟方法 (探索 → 部署 → 自訂)
- **📱 GitHub Codespaces 整合**: 輕鬆設定開發環境

#### 強化
- **AI 工作坊實驗室**: 擴充為完整的 2-3 小時架構化學習體驗
- <strong>工作坊文件</strong>: 提供專業呈現方式，包含導覽與視覺輔助
- <strong>學習進程</strong>: 從範本選取到正式環境部署，提供清楚的逐步指引
- <strong>開發人員體驗</strong>: 整合工具，簡化開發工作流程

#### 改進
- <strong>無障礙性</strong>: 瀏覽器式介面，具備搜尋、複製功能與主題切換
- <strong>自主學習</strong>: 彈性的工作坊架構，適合不同學習速度
- <strong>實務應用</strong>: 真實世界的 AI 範本部署情境
- <strong>社群整合</strong>: 整合 Discord，提供工作坊支援與協作

#### 工作坊功能
- <strong>內建搜尋</strong>: 快速搜尋關鍵字與課程
- <strong>複製程式碼區塊</strong>: 所有程式碼範例皆可透過滑鼠游標懸停來複製
- <strong>主題切換</strong>: 深色/支援淺色模式，滿足不同偏好
- <strong>視覺素材</strong>: 提供螢幕截圖和圖表，協助深入理解
- <strong>說明整合</strong>: 直接連結至 Discord，取得社群支援

### [v3.2.0] - 2025-09-17

#### 重大導覽重整與章節式學習系統
**此版本在整個儲存庫中導入完整的章節式學習架構，並強化導覽功能.**

#### 新增
- **📚 章節式學習系統**: 將整套課程重新規劃為 8 個循序漸進的學習章節
  - 第 1 章：基礎與快速入門 (⭐ - 30–45 分鐘)
  - 第 2 章：AI 優先開發 (⭐⭐ - 1–2 小時)
  - 第 3 章：設定與驗證 (⭐⭐ - 45–60 分鐘)
  - 第 4 章：基礎架構即程式碼與部署 (⭐⭐⭐ - 1–1.5 小時)
  - 第 5 章：多代理程式 AI 解決方案 (⭐⭐⭐⭐ - 2–3 小時)
  - 第 6 章：部署前驗證與規劃 (⭐⭐ - 1 小時)
  - 第 7 章：疑難排解與偵錯 (⭐⭐ - 1–1.5 小時)
  - 第 8 章：正式環境與企業模式 (⭐⭐⭐⭐ - 2–3 小時)
- **📚 完整導覽系統**: 所有文件皆採用一致的導覽頁首與頁尾
- **🎯 進度追蹤**: 課程完成檢查清單與學習驗證系統
- **🗺️ 學習路徑指引**: 為不同經驗程度和目標提供明確的起點
- **🔗 交叉參照導覽**: 清楚連結相關章節與先修內容

#### 強化
- **README 結構**: 改造成採用章節式組織架構的學習平台
- <strong>文件導覽</strong>: 每個頁面現在都包含章節脈絡和學習進度指引
- <strong>範本組織</strong>: 將範例和範本對應至適當的學習章節
- <strong>資源整合</strong>: 將速查表、常見問題和讀書指南連結至相關章節
- <strong>工作坊整合</strong>: 實作實驗室對應至多個章節的學習目標

#### 變更
- <strong>學習進程</strong>: 從線性文件改為彈性的章節式學習
- <strong>設定指南位置</strong>: 將設定指南調整至第 3 章，讓學習流程更順暢
- **AI 內容整合**: 在整個學習歷程中更完善地整合 AI 專屬內容
- <strong>正式環境內容</strong>: 將進階模式集中於第 8 章，供企業學習者參考

#### 改善
- <strong>使用者體驗</strong>: 提供清楚的導覽階層路徑和章節進度指示
- <strong>無障礙功能</strong>: 採用一致的導覽模式，讓課程瀏覽更輕鬆
- <strong>專業呈現</strong>: 適用於學術與企業訓練的大學式課程架構
- <strong>學習效率</strong>: 透過改善組織架構，縮短尋找相關內容所需的時間

#### 技術實作
- <strong>導覽頁首</strong>: 在 40 多個文件檔案中統一章節導覽
- <strong>頁尾導覽</strong>: 一致的進度指引和章節完成指示
- <strong>交叉連結</strong>: 建置完整的內部連結系統，串連相關概念
- <strong>章節對應</strong>: 範本和範例清楚對應至學習目標

#### 強化讀書指南
- **📚 完整的學習目標**: 重新規劃讀書指南，使其符合 8 章節系統
- **🎯 章節式評量**: 每個章節都包含明確的學習目標和實作練習
- **📋 進度追蹤**: 每週學習時程，包含可衡量的成果和完成檢查清單
- **❓ 評量問題**: 每章皆提供知識驗證問題，並設定專業成果目標
- **🛠️ 實作練習**: 透過真實部署情境和疑難排解進行實作活動
- **📊 技能進程**: 明確從基礎概念逐步進階至企業模式，並聚焦職涯發展
- **🎓 認證架構**: 專業發展成果與社群認可制度
- **⏱️ 時程管理**: 結構化的 10 週學習計畫，並設有里程碑驗證

### [v3.1.0] - 2025-09-17

#### 強化多代理程式 AI 解決方案
**此版本改善多代理程式零售解決方案，採用更完善的代理程式命名並強化文件.**

#### 變更
- <strong>多代理程式術語</strong>: 在整個零售多代理程式解決方案中，將「Cora agent」改為「Customer agent」，讓內容更容易理解
- <strong>代理程式架構</strong>: 更新所有文件、ARM 範本和程式碼範例，統一使用「Customer agent」名稱
- <strong>設定範例</strong>: 更新代理程式命名慣例，讓代理程式設定模式更符合現代需求
- <strong>文件一致性</strong>: 確保所有參照皆採用專業且具描述性的代理程式名稱

#### 強化
- **ARM 範本套件**: 更新 retail-multiagent-arm-template，加入 Customer agent 參照
- <strong>架構圖</strong>: 更新 Mermaid 圖表中的代理程式名稱
- <strong>程式碼範例</strong>: Python 類別和實作範例現在使用 CustomerAgent 命名
- <strong>環境變數</strong>: 更新所有部署指令碼，改用 CUSTOMER_AGENT_NAME 慣例

#### 改善
- <strong>開發人員體驗</strong>: 文件中更清楚地說明代理程式的角色和職責
- <strong>正式環境就緒度</strong>: 更符合企業命名慣例
- <strong>學習教材</strong>: 採用更直覺的代理程式命名，方便教學使用
- <strong>範本易用性</strong>: 簡化對代理程式功能和部署模式的理解

#### 技術詳細資訊
- 更新 Mermaid 架構圖，加入 CustomerAgent 參照
- 在 Python 範例中將 CoraAgent 類別名稱改為 CustomerAgent
- 修改 ARM 範本 JSON 設定，使用「customer」代理程式類型
- 將環境變數從 CORA_AGENT_* 改為 CUSTOMER_AGENT_* 模式
- 更新所有部署命令和容器設定

### [v3.0.0] - 2025-09-12

#### 重大變更 - 聚焦 AI 開發人員並整合 Microsoft Foundry
**此版本將儲存庫改造成完整的 AI 學習資源，並整合 Microsoft Foundry.**

#### 新增
- **🤖 AI 優先學習路徑**: 全面重新規劃，優先滿足 AI 開發人員和工程師的需求
- **Microsoft Foundry 整合指南**: 提供完整文件，說明如何將 AZD 連接至 Microsoft Foundry 服務
- **AI 模型部署模式**: 詳細指南，涵蓋模型選擇、設定和正式環境部署策略
- **AI 工作坊實驗室**: 為期 2–3 小時的實作工作坊，協助將 AI 應用程式轉換為可透過 AZD 部署的解決方案
- **AI 正式環境最佳做法**: 適用於擴展、監控和保護 AI 工作負載的企業級模式
- **AI 專屬疑難排解指南**: 針對 Microsoft Foundry Models、Cognitive Services 和 AI 部署問題提供完整的疑難排解資訊
- **AI 範本集**: 精選 Microsoft Foundry 範本，並標示複雜度等級
- <strong>工作坊教材</strong>: 完整的工作坊架構，包含實作實驗室和參考資料

#### 強化
- **README 結構**: 聚焦 AI 開發人員，並納入 Microsoft Foundry Discord 社群 45% 的興趣數據
- <strong>學習路徑</strong>: 除了學生和 DevOps 工程師的傳統學習路徑，也提供專屬的 AI 開發人員學習歷程
- <strong>範本建議</strong>: 精選 AI 範本，包括 azure-search-openai-demo、contoso-chat 和 openai-chat-app-quickstart
- <strong>社群整合</strong>: 強化 Discord 社群支援，加入 AI 專屬頻道和討論

#### 聚焦安全性與正式環境
- <strong>受控識別模式</strong>: AI 專屬驗證與安全性設定
- <strong>成本最佳化</strong>: 追蹤 Token 使用量並控管 AI 工作負載預算
- <strong>多區域部署</strong>: 全球部署 AI 應用程式的策略
- <strong>效能監控</strong>: AI 專屬指標和 Application Insights 整合

#### 文件品質
- <strong>線性課程架構</strong>: 依循合理流程，從初學者逐步進階至 AI 部署進階模式
- **已驗證的 URL**: 已驗證所有外部儲存庫連結，確保其有效且可存取
- <strong>完整參考資料</strong>: 已驗證所有內部文件連結，確保其有效運作
- <strong>正式環境就緒</strong>: 採用真實案例的企業部署模式

### [v2.0.0] - 2025-09-09

#### 重大變更 - 儲存庫重整與專業化改版
**此版本大幅改造儲存庫結構與內容呈現方式.**

#### 新增
- <strong>結構化學習架構</strong>: 所有文件頁面現在都包含簡介、學習目標和學習成果章節
- <strong>導覽系統</strong>: 新增上一課/在所有文件中新增下一課連結，引導循序漸進的學習流程
- <strong>讀書指南</strong>: 完整的 study-guide.md，包含學習目標、練習題和評量教材
- <strong>專業呈現</strong>: 移除所有表情符號圖示，提升無障礙性並呈現更專業的外觀
- <strong>強化內容結構</strong>: 改善學習教材的組織方式和流程

#### 變更
- <strong>文件格式</strong>: 統一所有文件格式，採用一致且以學習為核心的架構
- <strong>導覽流程</strong>: 為所有學習教材建立合乎邏輯的學習順序
- <strong>內容呈現</strong>: 移除裝飾元素，改採清晰、專業的格式
- <strong>連結結構</strong>: 更新所有內部連結，以支援新的導覽系統

#### 改善
- <strong>無障礙功能</strong>: 移除對表情符號的依賴，提升螢幕閱讀器相容性
- <strong>專業外觀</strong>: 簡潔的學術風格呈現方式，適合企業學習
- <strong>學習體驗</strong>: 採用結構化方法，為每堂課明確設定目標和成果
- <strong>內容組織</strong>: 改善邏輯流程，並加強相關主題之間的連結

### [v1.0.0] - 2025-09-09

#### 首次發布 - 完整的 AZD 學習儲存庫

#### 新增
- <strong>核心文件架構</strong>
  - 完整的入門指南系列
  - 完整的部署與佈建文件
  - 詳細的疑難排解資源和偵錯指南
  - 部署前驗證工具和程序

- <strong>入門模組</strong>
  - AZD 基礎：核心概念和術語
  - 安裝指南：各平台專屬的設定指示
  - 設定指南：環境設定與驗證
  - 第一個專案教學課程：逐步實作學習

- <strong>部署與佈建模組</strong>
  - 部署指南：完整的工作流程文件
  - 佈建指南：使用 Bicep 的基礎架構即程式碼
  - 正式環境部署的最佳做法
  - 多服務架構模式

- <strong>部署前驗證模組</strong>
  - 容量規劃：驗證 Azure 資源可用性
  - SKU 選擇：完整的服務層級指引
  - 部署前檢查：自動化驗證指令碼 (PowerShell 和 Bash)
  - 成本估算與預算規劃工具

- <strong>疑難排解模組</strong>
  - 常見問題：經常遇到的問題與解決方案
  - 偵錯指南：系統化疑難排解方法
  - 進階診斷技術與工具
  - 效能監控與最佳化

- <strong>資源與參考資料</strong>
  - 命令速查表：常用命令的快速參考
  - 詞彙表：完整的術語和縮寫定義
  - 常見問題集：常見問題的詳細解答
  - 外部資源連結與社群交流管道

- <strong>範例與範本</strong>
  - 簡易 Web 應用程式範例
  - 靜態網站部署範本
  - 容器應用程式設定
  - 資料庫整合模式
  - 微服務架構範例
  - 無伺服器函式實作

#### 功能
- <strong>多平台支援</strong>: Windows、macOS 和 Linux 的安裝與設定指南
- <strong>多種技能程度</strong>: 適用於學生到專業開發人員的內容
- <strong>重視實作</strong>: 實作範例和真實情境
- <strong>完整涵蓋</strong>: 從基礎概念到進階企業模式
- <strong>安全性優先</strong>: 將安全性最佳做法融入所有內容
- <strong>成本最佳化</strong>: 提供具成本效益的部署與資源管理指引

#### 文件品質
- <strong>詳細的程式碼範例</strong>: 實用且經過測試的程式碼範例
- <strong>逐步指示</strong>: 清晰且可立即採取行動的指引
- <strong>完整的錯誤處理</strong>: 常見問題的疑難排解資訊
- <strong>整合最佳做法</strong>: 業界標準與建議
- <strong>版本相容性</strong>: 符合最新 Azure 服務和 azd 功能

## 未來規劃的強化項目

### 版本 3.1.0 (規劃中)
#### 擴展 AI 平台
- <strong>多模型支援</strong>: Hugging Face、Azure Machine Learning 和自訂模型的整合模式
- **AI 代理程式架構**: 適用於 LangChain、Semantic Kernel 和 AutoGen 部署的範本
- **進階 RAG 模式**: Azure AI Search 以外的向量資料庫選項 (Pinecone、Weaviate 等)
- **AI 可觀測性**: 強化對模型效能、Token 使用量和回應品質的監控

#### 開發人員體驗
- **VS Code 擴充功能**: 整合式 AZD + Microsoft Foundry 開發體驗
- **GitHub Copilot 整合**: AI 輔助的 AZD 範本產生
- <strong>互動式教學課程</strong>: AI 情境的實作編碼練習，並提供自動驗證
- <strong>影片內容</strong>: 為視覺型學習者提供 AI 部署補充影片教學課程

### 版本 4.0.0 (規劃中)
#### 企業 AI 模式
- <strong>治理架構</strong>: AI 模型治理、法規遵循與稽核軌跡
- **多租用戶 AI**: 為多個客戶提供隔離式 AI 服務的模式
- **邊緣 AI 部署**: 與 Azure IoT Edge 和容器執行個體整合
- **混合雲 AI**: AI 工作負載的多雲端與混合部署模式

#### 進階功能
- **AI 管線自動化**: 與 Azure Machine Learning 管線整合 MLOps
- <strong>進階安全性</strong>: 零信任模式、私人端點和進階威脅防護
- <strong>效能最佳化</strong>: 高輸送量 AI 應用程式的進階調校與擴展策略
- <strong>全球散佈</strong>: AI 應用程式的內容傳遞與邊緣快取模式

### 版本 3.0.0 (規劃中) - 已由目前版本取代
#### 提議新增項目 - 已於 v3.0.0 實作
- ✅ **聚焦 AI 的內容**: 完整整合 Microsoft Foundry (已完成)
- ✅ <strong>互動式教學課程</strong>: AI 實作工作坊實驗室 (已完成)
- ✅ <strong>進階安全性模組</strong>: AI 專屬安全性模式 (已完成)
- ✅ <strong>效能最佳化</strong>: AI 工作負載調校策略 (已完成)

### 2.1.0 版 (已規劃) - 在 v3.0.0 中部分實作
#### 次要增強功能－部分已在目前版本中完成
- ✅ <strong>其他範例</strong>: 以 AI 為核心的部署情境 (已完成)
- ✅ <strong>擴充常見問題</strong>: AI 專屬問題與疑難排解 (已完成)
- <strong>工具整合</strong>: 強化 IDE 與編輯器整合指南
- ✅ <strong>監控擴充</strong>: AI 專屬監控與警示模式 (已完成)

#### 仍規劃於未來版本推出
- <strong>適合行動裝置的文件</strong>: 適用於行動裝置學習的回應式設計
- <strong>離線存取</strong>: 可下載的文件套件
- **強化 IDE 整合**: 適用於 AZD + AI 工作流程的 VS Code 擴充功能
- <strong>社群儀表板</strong>: 即時社群指標與貢獻追蹤

## 參與變更記錄

### 回報變更
為此存放庫貢獻內容時，請確保變更記錄項目包含：

1. <strong>版本號碼</strong>: 遵循語意化版本控制 (major.minor.patch)
2. <strong>日期</strong>: 以 YYYY-MM-DD 格式表示的發行或更新日期
3. <strong>類別</strong>: 新增、變更、淘汰、移除、修正、安全性
4. <strong>清楚的描述</strong>: 簡潔說明變更內容
5. <strong>影響評估</strong>: 變更對現有使用者的影響

### 變更類別

#### 新增
- 新功能、文件章節或功能
- 新範例、範本或學習資源
- 其他工具、指令碼或公用程式

#### 變更
- 對現有功能或文件的修改
- 改善清晰度或正確性的更新
- 內容或組織架構的重整

#### 淘汰
- 正在逐步淘汰的功能或方法
- 預定移除的文件章節
- 已有更佳替代方案的方法

#### 移除
- 已不再適用的功能、文件或範例
- 過時資訊或已淘汰的方法
- 重複或已整併的內容

#### 修正
- 修正文 件或程式碼中的錯誤
- 解決已回報的問題
- 改善正確性或功能

#### 安全性
- 與安全性相關的改進或修正
- 安全性最佳做法的更新
- 修正安全性弱點

### 語意化版本控制指南

#### 主要版本 (X.0.0)
- 需要使用者採取行動的重大變更
- 大幅重整內容或組織架構
- 改變基本方法或方法論的變更

#### 次要版本 (X.Y.0)
- 新功能或新增內容
- 維持回溯相容性的增強功能
- 其他範例、工具或資源

#### 修補程式版本 (X.Y.Z)
- 錯誤修正
- 對現有內容的小幅改進
- 釐清與小幅增強

## 社群意見回饋與建議

我們積極鼓勵社群提供意見回饋，以改善此學習資源：

### 提供意見回饋的方式
- **GitHub Issues**: 回報問題或提出改進建議 (歡迎回報 AI 專屬問題)
- **Discord 討論**: 分享想法並參與 Microsoft Foundry 社群交流
- <strong>提取要求</strong>: 直接貢獻改進內容，尤其是 AI 範本與指南
- **Microsoft Foundry Discord**: 參與 #Azure 頻道中的 AZD + AI 討論
- <strong>社群論壇</strong>: 參與更廣泛的 Azure 開發人員討論

### 意見回饋類別
- **AI 內容正確性**: 修正 AI 服務整合與部署資訊
- <strong>學習體驗</strong>: 改善 AI 開發人員學習流程的建議
- **缺少的 AI 內容**: 要求提供其他 AI 範本、模式或範例
- <strong>無障礙功能</strong>: 滿足不同學習需求的改進
- **AI 工具整合**: 改善 AI 開發工作流程整合的建議
- **正式環境 AI 模式**: 企業 AI 部署模式需求

### 回應承諾
- <strong>問題回覆</strong>: 針對已回報問題於 48 小時內回覆
- <strong>功能要求</strong>: 一週內評估
- <strong>社群貢獻</strong>: 一週內審查
- <strong>安全性問題</strong>: 立即優先處理並加速回應

## 維護時程

### 定期更新
- <strong>每月檢視</strong>: 內容正確性與連結驗證
- <strong>每季更新</strong>: 重大內容新增與改進
- <strong>每半年檢視</strong>: 全面重整與增強
- <strong>年度發行</strong>: 包含重大改進的主要版本更新

### 監控與品質保證
- <strong>自動化測試</strong>: 定期驗證程式碼範例與連結
- <strong>整合社群意見回饋</strong>: 定期納入使用者建議
- <strong>技術更新</strong>: 與最新 Azure 服務及 azd 版本保持一致
- <strong>無障礙功能稽核</strong>: 定期檢視是否符合包容性設計原則

## 版本支援政策

### 目前版本支援
- <strong>最新主要版本</strong>: 提供完整支援與定期更新
- <strong>前一個主要版本</strong>: 提供 12 個月的安全性更新與重大修正
- <strong>舊版</strong>: 僅提供社群支援，不提供官方更新

### 移轉指南
發行主要版本時，我們會提供：
- <strong>移轉指南</strong>: 逐步轉換說明
- <strong>相容性注意事項</strong>: 重大變更詳細資訊
- <strong>工具支援</strong>: 協助移轉的指令碼或公用程式
- <strong>社群支援</strong>: 專門解答移轉問題的論壇

---

<strong>導覽</strong>
- <strong>上一課</strong>: [學習指南](resources/study-guide.md)
- <strong>下一課</strong>: 返回 [主要 README](README.md)

<strong>掌握最新動態</strong>: 監看此存放庫，以接收有關新版本與學習教材重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->