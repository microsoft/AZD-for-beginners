# 變更記錄 - AZD 初學者指南

## 簡介

此變更記錄列出 AZD 初學者指南儲存庫中所有值得注意的變更、更新和改進。我們遵循語義化版本原則，並維護此記錄，協助使用者了解不同版本之間的變更。

## 學習目標

閱讀此變更記錄後，你將能夠：
- 了解新功能和新增內容
- 了解現有文件的改進之處
- 追蹤錯誤修正和更正，確保內容準確
- 了解學習材料隨時間的演變

## 學習成果

閱讀變更記錄項目後，你將能夠：
- 識別可供學習的新內容和資源
- 了解哪些章節已更新或改進
- 根據最新材料規劃學習路徑
- 為未來改進提供意見和建議

## 版本記錄

### [Unreleased] - 2026-12-10

#### 範例現代化及驗證
- 記錄 azd **1.40.2**, 目前的本機應用程式相依項目，以及目前核心版本與 Foundry 套件最低版本之間的差異。
- 將四個本機應用程式現代化，並驗證文件所述的 Azure 支援行為：Flask CRUD、閘道/產品要求及關聯遙測資料、使用正確受控識別的 SQL 持久性，以及附有對話記錄的無密碼聊天。
- 更正 retail 模型/版本/SKU 預設值，並新增以合成 Entra 資料為基礎的推論檢查器，設有已完成回應、精確答案、嵌入形狀、重新導向及私隱錯誤防護。文件 CI 中的 11 項 retail 回歸測試毋須 Azure 認證即可執行。
- 建置完整的 Bookworm 開發容器功能映像，並修正 Docker 功能、選用 Node 套件安裝及 Azure CLI 套件封裝問題。
- 固定十個外部儲存庫版本，並記錄全部 20 項元件檢查結果：四個映像、兩項 C# API 編譯和五項 Java 模組建置/測試檢查已完成；九個單元仍受阻。

#### 文件及學習路徑
- 連結至 [範例驗證記錄](examples/VALIDATION.md) ，並由課程和章節入口提供連結，將歷史章節檢視與新執行的範例檢查分開。
- 更新了 [學習指南](resources/study-guide.md) 和初學者快速入門，改用受維護的 Flask 範例，而非已封存的 todo 範本。
- 區分可執行的本機應用程式、retail 預留項目、外部來源建置、模型推論及生產就緒工作。
- 記錄五個獨立的外部部署計劃、僅使用合成輸入、無密碼驗證，以及明確的清理責任。

#### 限制與私隱
- 完整的多區域 retail 資源佈建仍受服務容量及服務端佈建限制影響。成功的庫存/嵌入推論並不代表整個 retail 應用程式已獲認證。
- 預設開發容器 post-create 遇到公開 PyPI TLS 失敗；明確指定並驗證憑證的鏡像路徑則成功。未有測試具特權的 Docker-in-Docker 執行階段及互動式 Codespaces 啟動。
- 外部建置檢查使用乾淨的公開來源，並明確標示替代的公開套件傳輸方式；未有使用外部雲端部署、私人資料、已儲存的 API 金鑰或密碼。
- 公開記錄不會披露私人帳戶/資源識別碼、端點值、環境傾印、權杖、模型輸出及向量。已封存的參考資料和較舊的變更記錄項目仍屬歷史資料，並非目前的部署建議。
- 另行批准的 retail 清理工作已完成，並已明確驗證資源群組不存在。專用的聊天 Foundry 群組仍存在並予以保留；原有臨時群組及未使用的後備群組均已不存在。沒有重新提交任何刪除要求，也沒有刪除無關資源或清除軟刪除項目。

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 擴充功能 1.0 現已正式推出

此 `microsoft.foundry` 1.0 套件已 <strong>正式推出並普遍提供</strong>, 正如 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)的公告所述。本課程現已教授正式推出的 GA 工作流程，而非即將推出的版本。開始使用 AZD **1.37.0 或更新版本** 以及 `azd ext install microsoft.foundry`.

#### 本課程更新內容
- 英文指南以 GA 套件作為預設安裝途徑，並說明七個各自獨立採用版本管理的核心擴充功能。
- 一個 [託管代理程式教學](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 涵蓋上游 Python Agent Framework Responses API 範例、目前版本的 uv、Python 3.13 或更新版本、新建/或選取現有專案、重用模型，以及檢視 `azure.yaml`.
- 從本機到雲端的工作流程涵蓋 Agent Inspector 測試、Azure 支援的模型呼叫成本、遠端程式碼建置、已部署的呼叫、雲端追蹤、部署預覽、記錄和診斷。
- 獨立的評估指南涵蓋產生及檢視資料集/評分準則、設定具名評估、註冊資產，以及檢視結果。較舊的評估/最佳化指示屬於遷移歷史記錄，而非目前版本基準。
- Foundry CI/CD 指南涵蓋執行器擴充功能安裝、經驗證的部署、評估資產/存取，以及明確的品質閘道。
- 清理指南區分新建和重用的 Foundry 專案。工作坊會連結至獨立的 GA 練習，但不會取代該練習專屬的測試。
- 課程導覽、學習目標、設定先決條件、速查表、常見問題和學習指南均反映 GA 工作流程。產生的翻譯不會手動編輯。

#### 檢視範圍
- 根據 GA 公告、連結的 Microsoft Learn 指南及上游範例設定。未有執行即時 Azure 佈建、部署、模型呼叫或評估。
- 套件 GA 並不代表所有選用功能、獨立擴充功能或 SDK 均已 GA，也不代表範例已獲認證可供生產環境使用。

### [v3.24.0]- 2026-11-04

#### 已修正
- 修復英文課程導覽、已移動頁面的路徑、缺失的錨點及過時的外部參考資料，包括第 2 章中指向生產環境 AI 指南的連結。
- 根據已發布的 AZD 1.37.2、agents 1.0.0-beta.23 和 evaluations 1.0.0-beta.2 檢視目前指南。記錄了獨立的 `azd ai eval` 工作流程及最佳化設定遷移。
- 更正不受支援的 CLI 旗標、驗證界線、純文字環境/密碼指南、基礎結構更新、模型設定及具破壞性的復原範例。
- 根據目前的 AI Agents 範例更新工作坊內容，包括實際 hooks、設定輸入、評估測試、紅隊測試入口及可觀測性。
- 更正範例實作說明，並修復相關應用程式/基礎結構/設定問題。Retail 架構資料已明確區別於完整可運作的應用程式。
- 還原 CodeQL 語言矩陣，為開發容器選用受支援的 Node.js 24，並讓設定驗證器回報版本指令失敗。

#### 新增
- 僅限英文的離線連結/錨點檢查器、回歸測試，以及亦會以嚴格模式建置工作坊的文件工作流程。產生的翻譯和翻譯圖片不在此列。

#### 驗證範圍
- 來源、語法、設定、本機行為及網絡連結檢查，並不能證明可即時部署至 Azure、符合配額、RBAC、區域模型供應情況、計費、安全合規或生產就緒要求。
- 以下較舊的項目屬於歷史記錄，並非目前的指令或版本說明。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：版本時效性更新
**此版本根據以下版本重新驗證課程： `azd` `1.27.1` (2026 年 7 月的最新穩定版本) 以及目前的預覽版 AI agent 擴充功能 `azure.ai.agents` `1.0.0-beta.5`，在 1.26.0、1.27.0 和 1.27.1 推出後，更新所有「已根據以下版本驗證」橫幅.**

#### 變更
- **✅ 已更新驗證基準** 由 `azd 1.25.6` (2026 年 6 月) 至 `azd 1.27.1` (2026 年 7 月) 涵蓋根目錄 README、所有章節 README、第 1 章開發容器課程 (包括固定版本範例)、第 4 章自訂範本課程、第 5 章多代理程式課程，以及工作坊文件
- **🤖 已更新第 2 章基準** 由 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.27.1` 涵蓋 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`，以及 `microsoft-foundry-integration.md`；驗證備註日期已更新至 2026-07-13
- **🧩 已升級 AI agent 擴充功能** 由 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 至目前的 `1.0.0-beta.5` 版本，並更新第 2 章 README 及 `agents.md`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新至 `1.27.1`

#### 相關 azd 版本備註 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** 支援 Azure Functions 的 Flex Consumption、 `azd config sub-filter` 每個租用戶的訂用帳戶篩選器、自包含擴充功能套件 (`azd x pack --bundle`)，以及 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 直接在/中建模 Azure AI Foundry 專案代理程式 `azure.yaml` (毋須 Bicep 的/毋須 Terraform 的初始化)，支援將容器部署至 App Service (`host: appservice` + `language: docker`)，直接使用 `-s/--source` 執行 `azd extension` 指令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 用於 `azd extension install`預設從目錄排除已淘汰的模型/配額提示，並修正多項錯誤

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

#### 補足初學者知識缺口 #2：範本撰寫、開發容器、Pulumi、Azure DevOps、服務主體等
**此版本補足 azd-coverage 分析所指出的其餘進階知識缺口：如何撰寫及發布自己的範本、可重現的開發容器/Codespaces 環境、Pulumi 基礎結構提供者、Azure DevOps CI/CD 教學、服務主體驗證、主機選擇指南 (AKS/Spring Apps), `azd restore`/`azd package` 說明、hook 錯誤處理，以及團隊/共用環境實務.**

#### 新增
- **🧱 第 4 章新課程** `docs/chapter-04-infrastructure/custom-templates.md` — 撰寫自己的 azd 範本：必要結構 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 欄位、使用以下項目參數化基礎結構： `uniqueString()` 資源權杖和 `azd-env-name` 標籤，使用以下項目進行本機測試： `azd init --template <local-path>`，發布至 GitHub，並提交至 Awesome AZD 展示庫
- **📦 第 1 章新課程** `docs/chapter-01-foundation/dev-containers.md` — 使用 Dev Containers 和 GitHub Codespaces 建立可重現的 azd 環境：精簡的 `.devcontainer/devcontainer.json` 使用官方 `ghcr.io/azure/azure-dev/azd` 功能、特定程式語言的功能、 `docker-in-docker` 適用於容器主機的功能，以及 `azd auth login --use-device-code` 用於遠端登入的功能
- **🧩 使用 Pulumi 搭配 azd** 中的部分內容 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`、Pulumi 資料夾配置、對應至 azd 環境的堆疊、必要輸出/標記，以及相同的 `azd up` / `azd down` 工作流程
- **🎯 主機選擇指南** 位於 `docs/chapter-04-infrastructure/provisioning.md` — 以初學者易懂的方式比較 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`，以及 `springapp`，並提供何時選用 AKS 或 Azure Spring Apps 的指南
- **🛠️ Azure DevOps CI/CD 教學** 位於 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`，以及使用工作負載識別聯合的服務連線 (OIDC)、產生的 `azure-dev.yml`，以及變數群組設定
- **🔑 服務主體 (模式 4)** 已加入 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`，非互動式 `azd auth login` 使用用戶端密碼或聯合式/OIDC 認證、適用情況，以及安全的認證儲存方式
- **🪝 Hook 錯誤處理** 中的小節 `docs/chapter-04-infrastructure/deployment-guide.md` — 結束代碼和 `set -e`, `continueOnError`，使用以下項目獨立測試 hooks： `azd hooks run`、作業系統專用殼層，以及 `--debug`
- **👥 團隊 / 共用環境** 中的小節 `docs/chapter-03-configuration/configuration.md` — 哪些內容位於 `.azure/`、哪些項目應加入 gitignore、每位開發人員的環境、 `azd env list`/`select`，以及在 CI/CD 中提供環境值
- **🧰 `azd restore` 及擴充 `azd package`** 中的說明 `resources/cheat-sheet.md` — 還原相依項目並建置可部署的成品，而不進行部署

#### 已變更
- **🧭 第 4 章課程表** 已更新，加入新課程「編寫自己的範本」 (第 3 課)
- **🧭 第 1 章課程表** 已更新，加入新課程「開發容器與 Codespaces」 (第 5 課)；已連接 `bring-your-own-app.md` 之間的導覽頁尾 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初學者補足缺口：動手操作多代理程式課程、「自備應用程式」、Terraform 及 CI/CD 逐步教學
**此版本新增兩個動手操作課程，補足初學者指南中最重要的缺漏 (可部署的多代理程式逐步教學，以及在現有應用程式加入 azd)、適合初學者的 hooks 入門介紹、Terraform 搭配 azd 章節、逐步介紹 GitHub Actions 管線的教學、新預覽擴充功能的說明，以及明確的部署驗證檢查清單.**

#### 已新增
- **🤝 第 5 章新課程** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 完全動手操作、可部署的雙代理程式逐步教學 (協調器 + 專家代理程式) 使用實際範本 (`contoso-creative-writer`)，涵蓋何時使用多代理程式、 `azd up` 工作流程、了解已部署的資源、跨代理程式追蹤、自訂及清理
- **📦 第 1 章新課程** `docs/chapter-01-foundation/bring-your-own-app.md` — 如何在現有專案中加入 azd，並使用 `azd init` (「使用目前目錄中的程式碼」)、了解 `azure.yaml` 及 `infra/`, `azd infra generate`、主機偵測，以及使用 `azd up`
- **🌐 Terraform 搭配 azd** 章節已加入 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` 資料夾配置、必要的 `AZURE_*` 輸出及 `azd-env-name` 標籤，以及相同的 `azd up` / `azd down` 工作流程 (填補了先前聲稱支援 Terraform，卻只展示 Bicep 的缺口)
- **⚙️ GitHub Actions 逐步教學** 章節 `docs/chapter-08-production/production-ai-practices.md` — 從 GitHub 存放庫到自動部署： `azd pipeline config`、OIDC 聯合認證 (不儲存機密)、產生的 `azure-dev.yml`，以及機密與變數的使用指引
- **🪝 初學者「Hook 新手？」入門介紹** 章節 `docs/chapter-04-infrastructure/deployment-guide.md` — 介紹 hook、hook 階段表、第一個簡易 hook，以及如何手動執行 hook： `azd hooks run`
- **✅ "「驗證部署」檢查清單** 已加入至第 5 步 `docs/chapter-01-foundation/first-project.md` — 冒煙測試、健康端點檢查，以及明確的成功準則
- **🧩 新預覽擴充功能說明** `azure.ai.skills` 及 `azure.ai.connections` (介紹其用途，以及何時使用) 章節 `docs/chapter-08-production/production-ai-practices.md`

#### 已變更
- **🧭 第 5 章課程表** 已更正： `multi-agent-basics.md` 現為第 1 課 (唯一完全動手操作的課程)，並明確標示第 2 課位於第 6 章，而 Retail 情境是架構藍圖，並非一鍵範本
- **🧭 第 1 章課程表** 現已加入新課程「自備應用程式」 (第 4 課)
- **🔗 導覽頁尾** 已更新： `first-project.md` 現在會連結至 `bring-your-own-app.md`

#### 已修正
- **🧱 填補了「聲稱支援但內容缺失」的 Terraform 缺口** — 課程先前提及支援 Terraform，卻沒有展示相關內容
- **🔀 已更正具誤導性的第 5 章交叉連結** 那些連結讓人以為已有完整的多代理程式實作，但實際上只有架構藍圖

#### 已更新的檔案
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(新)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(新)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 更新、完整代理程式生命週期命令及 Aspire 品牌重塑
**此版本重新驗證課程內容，確保符合 `azd` `1.25.6` (2026 年 6 月) 及 `azure.ai.agents` `0.1.40-preview` 擴充功能，並將 AI 指引從「建立代理程式雛型」擴展至完整代理程式生命週期 (測試 → 評估 → 最佳化 → 檢查 → 刪除)，介紹新的 `azure.ai.skills` 及 `azure.ai.connections` 預覽擴充功能，並註明產品品牌已由「.NET Aspire」更名為「Aspire」.**

#### 已新增
- **🔁 完整代理程式生命週期內容** 適用於文件中的初學者及 AI 工程師：
  - `docs/chapter-01-foundation/azd-basics.md` — 生命週期表 (建立雛型 → 測試 → 量度 → 改進 → 檢查 → 清理) 已加入至「擴充功能與 AI 命令」一節
  - `docs/chapter-08-production/production-ai-practices.md` — 新增「管理代理程式生命週期」一節，涵蓋 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`及 `delete --force`
  - `resources/cheat-sheet.md` — 擴充 AI 代理程式命令，加入 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`及 `delete --force`
- **🧩 新預覽擴充功能** 已記錄： `azure.ai.skills` (可重複使用的代理程式技能) 及 `azure.ai.connections` (Foundry 連線) 已加入擴充功能表及速查表
- **⏱️ 回應時間指引** — `azd ai agent invoke` 範例現已註明會輸出總延遲時間及首位元組時間
- **📌 版本橫幅** 已加入根目錄 README，指引學員參閱 `azd version` 及 `azd upgrade`

#### 已變更
- **✅ 已更新驗證基準** 由 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.25.6` (2026 年 6 月) 適用於所有章節 README 及工作坊文件
- **🤖 第 2 章擴充功能說明** 已由 `azure.ai.agents` `0.1.18-preview` 更新至 `0.1.40-preview`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新至 `1.25.6`
- **🧭 README「azd 今日新功能」"** 已更新，重點介紹端對端代理程式生命週期、新 AI 擴充功能，以及近期提升易用性的修正 (`azd init` 冪等性、 `azd auth login` 清除過期權杖、 `azd tool` 首次執行提示)
- **📖 第 2 章 agents.md (選項 4)** 現在會指引學員使用部署後的生命週期命令，而非只介紹至 `azd up`

#### 已修正
- **🏷️ 產品名稱** — 已加入 Aspire 品牌重塑說明 (「.NET Aspire」現在簡稱為「Aspire」)；azd 對 Aspire 的支援維持不變
- **🔎 即時版本驗證** 已根據 Azure Developer CLI 版本摘要確認：穩定版 CLI `1.25.6` (2026-06-12) 及 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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

#### 釐清初學者入門指引、驗證設定及完成 AZD 命令清理
**此版本延續 AZD 1.23 驗證檢查，針對初學者檢視文件：釐清以 AZD 為先的驗證指引、加入本機設定驗證指令碼、根據即時 AZD CLI 驗證重要命令，並移除變更記錄以外最後幾處過時的英文原始來源命令參考.**

#### 已新增
- **🧪 初學者設定驗證指令碼** 包括 `validate-setup.ps1` 及 `validate-setup.sh` 讓學員可在開始第 1 章前確認所需工具
- **✅ 預先設定驗證步驟** 已加入根目錄 README 及第 1 章 README，讓學員在開始前發現缺少的先決條件 `azd up`

#### 已變更
- **🔐 初學者驗證指引** 現在一致地以 `azd auth login` 作為 AZD 工作流程的主要途徑，並將 `az login` 列為選用項目，除非直接使用 Azure CLI 命令
- **📚 第 1 章入門流程** 現在會指引學員在安裝、驗證及首次部署前，先驗證本機設定
- **🛠️ 驗證程式訊息** 現在會清楚區分 AZD 初學者專用流程中的必要條件與選用 Azure CLI 警告
- **📖 設定、疑難排解及範例文件** 現在會區分必要的 AZD 驗證與選用的 Azure CLI 登入；先前兩者一併呈現時並無說明

#### 已修正
- **📋 剩餘的英文原始來源命令參考** 已更新為目前的 AZD 格式，包括 `azd config show` 速查表中的命令，以及 `azd monitor --overview` 原意為 Azure 入口網站概覽指引之處
- **🧭 第 1 章中的初學者相關宣稱** 已調整措辭，避免過度承諾所有範本及 Azure 資源都能保證零錯誤或回復操作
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
**此版本根據 `azd` `1.23.12`進行文件驗證檢查、更新過時的 AZD 命令範例、將 AI 模型指引更新至目前的預設值，並擴展工作坊指引，除了 GitHub Codespaces 外，亦支援開發容器及本機複製版本.**

#### 已新增
- **✅ 核心章節及工作坊文件的驗證備註** 讓使用較新或較舊 CLI 組建版本的學員清楚了解已測試的 AZD 基準
- **⏱️ 部署逾時指引** 適用於使用以下項目的長時間 AI 應用程式部署： `azd deploy --timeout 1800`
- **🔎 檢查擴充功能的步驟** 使用 `azd extension show azure.ai.agents` AI 工作流程文件中
- **🌐 更廣泛的工作坊環境指引** 涵蓋 GitHub Codespaces、開發容器，以及使用 MkDocs 的本機複製版本

#### 已變更
- **📚 章節簡介 README** 現在一致地註明已根據以下版本完成驗證： `azd 1.23.12` 涵蓋基礎、設定、基礎結構、多代理程式、部署前、疑難排解及正式環境各部分
- **🛠️ AZD 命令參考** 已在文件中更新為目前格式：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 或 `azd env get-value(s)` 視乎內容而定
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 適用於原意為 Application Insights 概覽的地方
- **🧪 佈建預覽範例** 已簡化為目前支援的用法，例如 `azd provision --preview` 及 `azd provision --preview -e production`
- **🧭 工作坊流程** 已更新，讓學員可在 Codespaces、開發容器或本機複製版本中完成實驗室，不再假設只能在 Codespaces 執行
- **🔐 驗證指引** 現在會優先使用 `azd auth login` 處理 AZD 工作流程，並在直接使用 Azure CLI 命令時將 `az login` 列為選用項目

#### 已修正
- **🪟 Windows 安裝命令** 已統一為目前的 `winget` 安裝指南中的套件大小寫格式
- **🐧 Linux 安裝指引** 已更正，避免提供不受支援的特定發行版 `azd` 套件管理員指示，並改為在適當情況下連結至版本資產
- **📦 AI 模型範例** 由舊有預設值（例如 `gpt-35-turbo` 和 `text-embedding-ada-002` 更新為現時的範例，例如 `gpt-4.1-mini`, `gpt-4.1`，以及 `text-embedding-3-large`
- **📋 部署和診斷程式碼片段** 已修正為在記錄、指令碼和疑難排解步驟中使用現時的環境和狀態指令
- **⚙️ GitHub Actions 指引** 已由 `Azure/setup-azd@v1.0.0` 更新為 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 同意指引** 已由 `azd mcp consent` 更新為 `azd copilot consent list`

#### 改進
- **🧠 AI 章節指引** 現時更清楚說明預覽版本相關的 `azd ai` 行為、租戶專屬登入、現時的擴充功能用法，以及更新後的模型部署建議
- **🧪 工作坊指示** 現時採用更貼近實際的版本範例，並以更清晰的環境設定用語說明實作實驗室
- **📈 正式環境和疑難排解文件** 現時更符合現時的監察、備援模型和成本層級範例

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
**此版本新增 `azd ai`, `azd extension`，並 `azd mcp` 涵蓋所有 AI 相關章節的指令，修正 agents.md 中失效的連結和已棄用程式碼，更新速查表，並全面改寫 Example Templates 一節，加入經驗證的說明和全新的 Azure AI AZD 範本.**

#### 新增
- **🤖 AZD AI CLI 涵蓋範圍** 遍及 7 個檔案 (先前只在第 8 章中提供):
  - `docs/chapter-01-foundation/azd-basics.md` — 新增「Extensions and AI Commands」一節，介紹 `azd extension`, `azd ai agent init`，以及 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 選項 4： `azd ai agent init` 並附有比較表 (範本與資訊清單方案)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` —「AZD Extensions for Foundry」和「Agent-First Deployment」小節
  - `docs/chapter-05-multi-agent/README.md` — Quick Start 現在會展示範本和以資訊清單為本的兩種部署途徑
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy 一節現已加入 `azd ai agent init` 選項
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` —「AZD AI Extension Commands for Diagnostics」小節
  - `resources/cheat-sheet.md` — 新增「AI & Extensions Commands」一節，包含 `azd extension`, `azd ai agent init`, `azd mcp`，以及 `azd infra generate`
- **📦 全新的 AZD AI 範例範本** 位於 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — 使用 Blazor WebAssembly、Semantic Kernel 和語音聊天支援的 .NET RAG 聊天應用程式
  - **azure-search-openai-demo-java** — 使用 Langchain4J 和 ACA 的 Java RAG 聊天應用程式/AKS 部署選項
  - **contoso-creative-writer** — 使用 Azure AI Agent Service、Bing Grounding 和 Prompty 的多代理創意寫作應用程式
  - **serverless-chat-langchainjs** — 使用 Azure Functions、LangChain.js 和 Cosmos DB 的無伺服器 RAG，並支援 Ollama 本機開發
  - **chat-with-your-data-solution-accelerator** — 企業級 RAG 加速器，具備管理員入口網站、Teams 整合和 PostgreSQL/Cosmos DB 選項
  - **azure-ai-travel-agents** — 多代理 MCP 協調參考應用程式，伺服器使用 .NET、Python、Java 和 TypeScript
  - **azd-ai-starter** — 精簡的 Azure AI 基礎架構 Bicep 入門範本
  - **🔗 Awesome AZD AI Gallery 連結** — 參考 [awesome-azd AI 圖庫](https://azure.github.io/awesome-azd/?tags=ai) (80 多個範本)

#### 已修正
- **🔗 agents.md 導覽**: 上一頁/和下一頁連結現時符合第 2 章 README 的課程次序 (Microsoft Foundry 整合 → Agents → AI 模型部署)
- **🔗 agents.md 中的失效連結**: `production-ai-practices.md` 已修正為 `../chapter-08-production/production-ai-practices.md` (3 處)
- **📦 agents.md 中已棄用的程式碼**: 已取代 `opencensus` 為 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 中無效的 API**: 已將 `max_tokens` 由 `create_agent()` 移至 `create_run()` 作為 `max_completion_tokens`
- **🔢 agents.md 權杖計數**: 已將粗略的 `len//4` 估算值取代為 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 已將服務由「Cognitive Search + App Service」修正為「Azure AI Search + Azure Container Apps」 (預設主機於 2024 年 10 月變更)
- **contoso-chat**: 已更新說明以提及 Azure AI Foundry + Prompty，與存放庫的實際標題和技術堆疊一致

#### 已移除
- **ai-document-processing**: 已移除無法運作的範本參考 (存放庫無法以 AZD 範本形式公開存取)

#### 已改進
- **📝 agents.md 練習**: 練習 1 現在會顯示預期輸出和 `azd monitor` 步驟；練習 2 包含完整的 `FunctionTool` 註冊程式碼；練習 3 以具體的 `prepdocs.py` 指令取代含糊的指引
- **📚 agents.md 資源**: 已將文件連結更新為現時的 Azure AI Agent Service 文件和快速入門
- **📋 agents.md 後續步驟表格**: 已加入 AI Workshop Lab 連結，完整涵蓋整個章節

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
**此版本改良了 README.md 章節導覽，並採用加強版表格格式.**

#### 已變更
- <strong>課程地圖表格</strong>: 加入直接課程連結、課程時間估算和複雜程度評級
- <strong>資料夾整理</strong>: 已移除多餘的舊資料夾 (部署/、入門/、部署前/、疑難排解/)
- <strong>連結驗證</strong>: 已驗證課程地圖表格中全部 21 個以上的內部連結

### [v3.16.0] - 2026-02-05

#### 產品名稱更新
**此版本將產品參考更新為 Microsoft 現時的品牌名稱.**

#### 已變更
- **Microsoft Foundry → Microsoft Foundry**: 已更新所有非翻譯檔案中的參考
- **Azure AI Agent Service → Foundry Agents**: 已更新服務名稱以反映現時品牌

#### 已更新的檔案
- `README.md` - 課程主頁
- `changelog.md` - 版本記錄
- `course-outline.md` - 課程結構
- `docs/chapter-02-ai-development/agents.md` - AI 代理指南
- `examples/README.md` - 範例文件
- `workshop/README.md` - 工作坊主頁
- `workshop/docs/index.md` - 工作坊索引
- `workshop/docs/instructions/*.md` - 所有工作坊指示檔案

---

### [v3.15.0] - 2026-02-05

#### 存放庫重大重組：以章節命名資料夾
**此版本將文件重組至專屬章節資料夾，讓導覽更清晰.**

#### 資料夾重新命名
舊資料夾已由以章節編號命名的資料夾取代：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新增： `docs/chapter-05-multi-agent/`

#### 檔案移轉
| 檔案 | 從 | 移至 |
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
- **📚 章節 README 檔案**: 在每個章節資料夾中建立 README.md，包含：
  - 學習目標和所需時間
  - 附有說明的課程表格
  - 快速入門指令
  - 前往其他章節的導覽

#### 已變更
- **🔗 已更新所有內部連結**: 已更新所有文件中的 78 個以上路徑
- **🗺️ 主 README.md**: 已使用新的章節結構更新課程地圖
- **📝 範例/README.md**: 已更新指向章節資料夾的交叉參照

#### 已移除
- 舊資料夾結構 (getting-started/、microsoft-foundry/、deployment/、pre-deployment/、troubleshooting/、ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 存放庫重組：章節導覽
**此版本新增了章節導覽 README 檔案 (已由 v3.15.0 取代).**

---

### [v3.13.0] - 2026-02-05

#### 全新 AI 代理指南
**此版本新增全面指南，說明如何使用 Azure Developer CLI 部署 AI 代理.**

#### 新增
- **🤖 docs/microsoft-foundry/agents.md**: 完整指南涵蓋：
  - AI 代理是甚麼，以及它們與聊天機械人的分別
  - 三個快速入門代理範本 (Foundry Agents、Prompty、RAG)
  - 代理架構模式 (單一代理、RAG、多代理)
  - 工具設定和自訂
  - 監察和指標追蹤
  - 成本考量和最佳化
  - 常見疑難排解情況
  - 三個附有成功準則的實作練習

#### 內容結構
- <strong>簡介</strong>: 適合初學者的代理概念
- <strong>快速入門</strong>: 使用以下項目部署代理： `azd init --template get-started-with-ai-agents`
- <strong>架構模式</strong>: 代理模式的視覺圖表
- <strong>設定</strong>: 工具設定和環境變數
- <strong>監察</strong>: Application Insights 整合
- <strong>練習</strong>: 循序漸進的實作學習 (每項需時 20 至 45 分鐘)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 環境更新
**此版本更新了開發容器設定，提供現代化工具和更佳預設值，提升 AZD 學習體驗.**

#### 已變更
- **🐳 基礎映像**: 已由 `python:3.12-bullseye` 更新為 `python:3.12-bookworm` (最新 Debian 穩定版)
- **📛 容器名稱**: 為了更清晰易明，已由「Python 3」重新命名為「AZD for Beginners」

#### 新增
- **🔧 全新 Dev Container 功能**:
  - `azure-cli` 並啟用 Bicep 支援
  - `node:20` (供 AZD 範本使用的 LTS 版本)
  - `github-cli` 用於範本管理
  - `docker-in-docker` 用於容器應用程式部署

- **🔌 連接埠轉送**: 已預先設定常見開發用途的連接埠：
  - 8000 (MkDocs 預覽)
  - 3000 (網頁應用程式)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 全新 VS Code 擴充功能**:
  - `ms-python.vscode-pylance` - 強化 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - 支援 Azure Functions
  - `ms-azuretools.vscode-docker` - Docker 支援
  - `ms-azuretools.vscode-bicep` - Bicep 語言支援
  - `ms-azure-devtools.azure-resource-groups` - Azure 資源管理
  - `yzhang.markdown-all-in-one` - Markdown 編輯
  - `DavidAnson.vscode-markdownlint` - Markdown lint
  - `bierner.markdown-mermaid` - Mermaid 圖表支援
  - `redhat.vscode-yaml` - YAML 支援 (適用於 azure.yaml)
  - `eamodio.gitlens` - Git 視覺化
  - `mhutchie.git-graph` - Git 歷程記錄

- **⚙️ VS Code 設定**: 加入 Python 解譯器、儲存時格式化及修剪空白字元的預設設定

- **📦 已更新 requirements-dev.txt**:
  - 加入 MkDocs minify 外掛程式
  - 加入 pre-commit 以確保程式碼質素
  - 加入 Azure SDK 套件 (azure-identity、azure-mgmt-resource)

#### 修正
- <strong>建立後命令</strong>: 現在會在容器啟動時驗證 AZD 和 Azure CLI 是否已安裝

---

### [v3.11.0] - 2026-02-05

#### 更易上手的 README 全面改版
**此版本大幅改善 README.md，令初學者更容易閱讀，並加入 AI 開發人員必備的資源.**

#### 新增
- **🆚 Azure CLI 與 AZD 比較**: 清楚說明何時使用各工具，並提供實用範例
- **🌟 優質 AZD 連結**: 直接連結至社群範本庫和貢獻資源：
  - [優質 AZD 圖庫](https://azure.github.io/awesome-azd/) - 200 多個可立即部署的範本
  - [提交範本](https://github.com/Azure/awesome-azd/issues) - 社群貢獻
- **🎯 快速入門指南**: 簡化為 3 個步驟的入門章節 (安裝 → 登入 → 部署)
- **📊 按經驗分類的導覽表**: 清楚指引不同經驗程度的開發人員從何處開始

#### 已變更
- **README 結構**: 重新編排內容，循序漸進地呈現資訊，並優先列出重點
- <strong>簡介章節</strong>: 改寫以向完全初學者解釋「 `azd up`」的運作原理
- <strong>移除重複內容</strong>: 移除重複的疑難排解章節
- <strong>疑難排解命令</strong>: 修正 `azd logs` 參照以使用有效的 `azd monitor --logs`

#### 已修正
- **🔐 驗證命令**: 加入 `azd auth login` 及 `azd auth logout` 至 cheat-sheet.md
- <strong>無效命令參照</strong>: 從 README 疑難排解章節移除剩餘的 `azd logs` 備註

#### 範圍
- **已套用至主要 README.md 和資源**: cheat-sheet.md/目標對象
- **改進內容專為剛接觸 AZD 的開發人員而設**: Azure Developer CLI 命令準確性更新

---

### [v3.10.0] - 2026-02-05

#### 此版本修正文件中不存在的 AZD 命令，確保所有程式碼範例均使用有效的 Azure Developer CLI 語法
**已修正.**

#### 移除不存在的 AZD 命令
- **🔧 全面審核並修正無效命令：**: 不存在
  - `azd logs` (→ 已替換為) 或 Azure CLI 替代方案 `azd monitor --logs` 子命令
  - `azd service` 不存在 (→ 已替換為) 及 Azure CLI `azd show` 不存在
  - `azd infra import/export/validate` (→ 已移除或替換為有效的替代方案) 旗標
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 不存在 (→ 已移除) 旗標
  - `azd provision --what-if/--rollback` 不存在 (→ 已更新為使用) 不存在 `--preview`
  - `azd config validate` (→ 已替換為) 不存在 `azd config list`
  - `azd info`, `azd history`, `azd metrics` (→ 已移除) 已更正命令的檔案

- **📚 : 大幅更新命令參考**:
  - `resources/cheat-sheet.md`: 修正回復和部署策略
  - `docs/deployment/deployment-guide.md`: 修正記錄分析章節
  - `docs/troubleshooting/debugging.md`: 更新疑難排解命令
  - `docs/troubleshooting/common-issues.md`: 修正 AZD 偵錯章節
  - `docs/troubleshooting/ai-troubleshooting.md`: 修正監視命令
  - `docs/getting-started/azd-basics.md`: 更新監視和偵錯範例
  - `docs/getting-started/first-project.md`: 修正說明和版本範例
  - `docs/getting-started/installation.md`: 修正檢視記錄的命令
  - `docs/pre-deployment/application-insights.md`: 修正代理程式偵錯命令
  - `docs/pre-deployment/coordination-patterns.md`已更新版本參考

- **📝 : 將硬編碼的**: 
  - `docs/getting-started/installation.md`版本改為通用的 `1.5.0` 並連結至版本發佈頁面 `1.x.x` 已變更

#### 回復策略
- **更新文件以使用 Git 回復**: AZD 沒有原生回復功能 (檢視記錄)
- <strong>已將</strong>: 參照替換為 `azd logs` 以及 Azure CLI 命令 `azd monitor --logs`, `azd monitor --live`效能章節
- <strong>已移除不存在的平行</strong>: 和增量部署旗標，並提供有效的替代方案/技術細節

#### 有效的 AZD 命令
- **有效的 azd monitor 旗標**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- <strong>已移除的功能</strong>: `--live`, `--logs`, `--overview`
- <strong>備註</strong>: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 驗證
- **已根據 Azure Developer CLI v1.23.x 驗證命令**: 工作坊完成及文件質素更新

---

### [v3.9.0] - 2026-02-05

#### 此版本完成互動式工作坊模組、修正所有失效的文件連結，並提升 Microsoft AZD AI 開發人員文件的整體質素
**新增.**

#### CONTRIBUTING.md
- **📝 新增貢獻指南文件，內容包括：**: 清楚說明如何回報問題及提出修改建議
  - 新增內容的文件標準
  - 程式碼範例指南及提交訊息慣例
  - 社群參與資訊
  - 已完成

#### 工作坊模組 7
- **🎯 總結 (已全面完成總結模組，內容包括：)**: 工作坊成果的完整摘要
  - 涵蓋 AZD、範本及 Microsoft Foundry 的已掌握關鍵概念章節
  - 延續學習旅程的建議
  - 附有難度評級的工作坊挑戰練習
  - 社群意見和支援連結
  - 工作坊模組 3

- **📚 拆解 (已更新學習目標，內容包括：)**: 啟用 GitHub Copilot 和 MCP 伺服器的指引
  - 了解 AZD 範本資料夾結構
  - 基礎結構即程式碼
  - Bicep (組織模式) 實作實驗室指引
  - 工作坊模組 6

- **🔧 拆除 (已完成，內容包括：)**: 資源清理及成本管理目標
  - 使用 usage 安全地解除佈建基礎結構
  - `azd down` 復原軟刪除認知服務的指引
  - GitHub Copilot 和 Azure Portal 的額外探索提示
  - 已修正

#### 失效連結修正
- **🔗 已修正 15 個以上失效的內部文件連結：**: : 修正指向 microsoft-foundry-integration.md 的路徑
  - `docs/ai-foundry/ai-model-deployment.md`: 修正 ai-model-deployment.md 和 production-ai-practices.md 的路徑
  - `docs/troubleshooting/ai-troubleshooting.md`: 以 deployment-guide.md 取代不存在的 cicd-integration.md
  - `docs/getting-started/first-project.md`: 修正 FAQ 和疑難排解指南的路徑
  - `examples/retail-scenario.md`: 修正課程首頁和部署指南的路徑
  - `examples/container-app/microservices/README.md`及
  - `resources/faq.md` : 更新 AI 章節參照 `resources/glossary.md`: 修正講師指南和 AI 工作坊實驗室參照
  - `course-outline.md`工作坊狀態橫幅

- **📅 已由「建構中」更新為工作坊現正進行的狀態，並加上 2026 年 2 月日期**: 工作坊導覽

- **🔗 修正工作坊 README.md 中指向不存在的 lab-1-azd-basics 資料夾的失效導覽連結**: 已變更

#### 工作坊簡介
- **移除「建構中」警告，工作坊現已完成並可供使用**: 導覽一致性
- <strong>確保所有工作坊模組都有適當的模組間導覽</strong>: 學習路徑參照
- **已更新章節交叉參照，以使用正確的 microsoft-foundry 路徑**: 已驗證

#### ✅ 所有英文 Markdown 檔案的內部連結均有效
- ✅ 工作坊模組 0 至 7 均已完成並附有學習目標
- ✅ 章節和模組之間的導覽運作正常
- ✅ 內容適合使用 Microsoft AZD 的 AI 開發人員
- ✅ 全文維持適合初學者的語言和結構
- ✅ CONTRIBUTING.md 為社群貢獻者提供清晰指引
- 技術實作

#### 連結驗證
- **自動化 PowerShell 指令碼已驗證所有 .md 內部連結**: 內容審核
- <strong>人工檢視工作坊的完整程度及是否適合初學者</strong>: 導覽系統
- <strong>已套用一致的章節和模組導覽模式</strong>: 備註

#### 範圍
- <strong>變更僅套用至英文文件</strong>: 翻譯
- <strong>此版本未更新翻譯資料夾</strong>: 之後會透過自動翻譯同步 (工作坊時長)
- **完整工作坊現提供 3 至 4 小時的實作學習內容**: 進階文件：監視、安全性及多代理程式模式

---

### [v3.8.0] - 2025-11-19

#### 此版本加入有關 Application Insights 整合、驗證模式及用於正式環境部署的多代理程式協調的全面 A 級課程
**新增.**

#### Application Insights 整合課程
- **📊 於**: 以 AZD 為重點的部署，並自動佈建 `docs/pre-deployment/application-insights.md`:
  - Application Insights + Log Analytics 的完整 Bicep 範本
  - 使用自訂遙測資料的可運作 Python 應用程式
  - 超過 1,200 行 (AI)
  - LLM 監視模式/Microsoft Foundry Models token (成本追蹤/6 個 Mermaid 圖表)
  - 架構、分散式追蹤、遙測流程 (3 個實作練習)
  - 警示、儀表板、AI 監視 (Kusto 查詢範例及成本最佳化策略)
  - 即時指標串流及即時偵錯
  - 40 至 50 分鐘的學習時間，並涵蓋可用於正式環境的模式
  - 驗證與安全性模式課程

- **🔐 於**: 3 種驗證模式 `docs/getting-started/authsecurity.md`:
  - 連接字串、Key Vault、受控識別 (適用於安全部署的完整 Bicep 基礎結構範本)
  - 整合 Azure SDK 的 Node.js 應用程式程式碼
  - 3 個完整練習
  - 啟用受控識別、使用者指派識別、Key Vault 輪替 (安全性最佳做法及 RBAC 設定)
  - 疑難排解指南及成本分析
  - 可用於正式環境的無密碼驗證模式
  - 多代理程式協調模式課程

- **🤖 於**: 5 種協調模式 `docs/pre-deployment/coordination-patterns.md`:
  - 循序、平行、階層式、事件驅動、一致性 (完整的協調器服務實作)
  - Python (Flask，超過 1,500 行/3 個專用代理程式實作)
  - 研究、撰寫、編輯 (用於訊息佇列的 Service Bus 整合)
  - 適用於分散式系統的 Cosmos DB 狀態管理
  - 展示代理程式互動的 6 個 Mermaid 圖表
  - 3 個進階練習
  - 逾時處理、重試邏輯、斷路器 (成本明細)
  - 每月 ($240-565/並提供最佳化策略) Application Insights 監視整合
  - 已強化

#### 部署前章節
- <strong>現已涵蓋全面的監視和協調模式</strong>: 入門章節
- <strong>已加入專業驗證模式以作強化</strong>: 正式環境就緒程度
- <strong>涵蓋從安全性到可觀測性的完整內容</strong>: 課程大綱
- **已更新，加入第 3 章和第 6 章的新課程參照**: 已變更

#### 學習進程
- <strong>在整個課程中更完善地整合安全性和監視</strong>: 文件質素
- **新課程一律符合 A 級標準**: 涵蓋新課程 (95-97%) 正式環境模式
- <strong>為企業部署提供完整的端對端內容</strong>: 已改善

#### 開發人員體驗
- <strong>清晰呈現從開發到正式環境監視的路徑</strong>: 安全性標準
- <strong>驗證和秘密管理的專業模式</strong>: 可觀測性
- **與 AZD 完整整合 Application Insights**: AI 工作負載
- **專為 Microsoft Foundry Models 和多代理程式系統而設的監視**: 已驗證

#### ✅ 所有課程均包含完整可運作的程式碼
- 而非程式碼片段 (✅ 以 Mermaid 圖表輔助視覺學習)
- 3 個課程合共 19 個 (✅ 附有驗證步驟的實作練習)
- 合共 9 個 (✅ 可透過以下工具部署的正式環境 Bicep 範本：)
- ✅ 成本分析及最佳化策略 `azd up`
- ✅ 疑難排解指南及最佳做法
- ✅ 附有驗證命令的知識檢查點
- 文件評級結果

#### docs
- **pre-deployment/application-insights.md/全面的監視指南**: - docs
- **getting-started/authsecurity.md/專業安全性模式**: - docs
- **pre-deployment/coordination-patterns.md/進階多代理程式架構**: - 進階多代理程式架構
- <strong>整體新增內容</strong>: - 一致的高質素標準

#### 技術實作
- **Application Insights**: Log Analytics + 自訂遙測 + 分散式追蹤
- <strong>驗證</strong>: 受控識別 + Key Vault + RBAC 模式
- <strong>多代理程式</strong>: Service Bus + Cosmos DB + Container Apps + 協調
- <strong>監控</strong>: 即時指標 + Kusto 查詢 + 警示 + 儀表板
- <strong>成本管理</strong>: 抽樣策略、保留政策、預算控制

### [v3.7.0] - 2025-11-19

#### 改善文件質素及新增 Microsoft Foundry Models 範例
**此版本提升整個儲存庫的文件質素，並新增完整的 Microsoft Foundry Models 部署範例，提供 gpt-4.1 聊天介面.**

#### 新增
- **🤖 Microsoft Foundry Models 聊天範例**: 完整的 gpt-4.1 部署，並在以下位置提供可運作的實作 `examples/azure-openai-chat/`:
  - 完整的 Microsoft Foundry Models 基礎結構 (gpt-4.1 模型部署)
  - 具備對話記錄的 Python 命令列聊天介面
  - 整合 Key Vault，以安全地儲存 API 金鑰
  - 追蹤 Token 使用量及估算成本
  - 速率限制和錯誤處理
  - 完整的 README，附有 35-45 分鐘部署指南
  - 11 個可供正式環境使用的檔案 (Bicep 範本、Python 應用程式、設定)
- **📚 文件練習**: 在設定指南中新增實作練習：
  - 練習 1：多環境設定 (15 分鐘)
  - 練習 2：秘密管理實作 (10 分鐘)
  - 清晰的成功準則和驗證步驟
- **✅ 部署驗證**: 在部署指南中新增驗證部分：
  - 健康狀況檢查程序
  - 成功準則檢查清單
  - 所有部署命令的預期輸出
  - 疑難排解速查參考

#### 已強化
- **範例/README.md**: 提升至 A 級質素 (93%):
  - 在所有相關部分加入 azure-openai-chat
  - 將本機範例數量由 3 個更新為 4 個
  - 加入 AI 應用程式範例表格
  - 整合至中級使用者的快速入門
  - 加入 Microsoft Foundry 範本部分
  - 更新比較矩陣和技術探索部分
- <strong>文件質素</strong>: 由 B+ 提升 (87%) → A- (92%) 涵蓋 docs 資料夾：
  - 在重要命令範例中加入預期輸出
  - 為設定變更加入驗證步驟
  - 透過實作練習加強動手學習

#### 已變更
- <strong>學習進程</strong>: 更妥善地整合 AI 範例，供中級學習者使用
- <strong>文件結構</strong>: 更具實踐性的練習，並提供清晰成果
- <strong>驗證程序</strong>: 在重要工作流程中加入明確的成功準則

#### 已改善
- <strong>開發人員體驗</strong>: Microsoft Foundry Models 部署現只需 35-45 分鐘 (複雜替代方案則需 60-90 分鐘)
- <strong>成本透明度</strong>: 清晰的成本估算 ($50-200/月) 適用於 Microsoft Foundry Models 範例
- <strong>學習路徑</strong>: AI 開發人員可透過 azure-openai-chat 清晰入門
- <strong>文件標準</strong>: 一致的預期輸出和驗證步驟

#### 已驗證
- ✅ Microsoft Foundry Models 範例可正常運作，並已全面驗證 `azd up`
- ✅ 全部 11 個實作檔案的語法均正確
- ✅ README 指示與實際部署體驗一致
- ✅ 已更新 8 個以上位置的文件連結
- ✅ 範例索引準確列出 4 個本機範例
- ✅ 表格中沒有重複的外部連結
- ✅ 所有導覽參照均正確

#### 技術實作
- **Microsoft Foundry Models 架構**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 支援受控識別，秘密資料存放於 Key Vault
- <strong>監控</strong>: 整合 Application Insights
- <strong>成本管理</strong>: Token 追蹤和使用量最佳化
- <strong>部署</strong>: 單一 `azd up` 命令即可完成整個設定

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署範例
**此版本透過 Azure Developer CLI 引入全面且可供正式環境使用的容器應用程式部署範例 (AZD)，並提供完整文件及整合至學習路徑.**

#### 新增
- **🚀 Container App 範例**: 新增的本機範例位於 `examples/container-app/`:
  - [主指南](examples/container-app/README.md)：全面概覽容器化部署、快速入門、正式環境及進階模式
  - [簡易 Flask API](../../examples/container-app/simple-flask-api)：適合初學者的 REST API，具備縮減至零、健康狀況探測、監控及疑難排解功能
  - [微服務架構](../../examples/container-app/microservices)：可供正式環境使用的多服務部署 (API Gateway、Product、Order、User、Notification)、非同步訊息傳遞、Service Bus、Cosmos DB、Azure SQL、分散式追蹤、藍綠部署/金絲雀部署
- <strong>最佳做法</strong>: 容器化工作負載的安全性、監控、成本最佳化及 CI/CD 指引
- <strong>程式碼範例</strong>: 完整的 `azure.yaml`、Bicep 範本，以及多語言服務實作 (Python、Node.js、C#、Go)
- <strong>測試及疑難排解</strong>: 端對端測試情境、監控命令、疑難排解指引

#### 已變更
- **README.md**: 已更新，在「本機範例 - 容器應用程式」下介紹並連結至新的容器應用程式範例
- **範例/README.md**: 已更新，突顯容器應用程式範例、加入比較矩陣項目，並更新技術/架構參照
- <strong>課程大綱及學習指南</strong>: 已更新，在相關章節參照新的容器應用程式範例和部署模式

#### 已驗證
- ✅ 所有新範例均可使用 `azd up` 部署，並遵循最佳做法
- ✅ 已更新文件交叉連結和導覽
- ✅ 範例涵蓋由初學至進階的情境，包括正式環境微服務

#### 備註
- <strong>範圍</strong>: 只限英文文件和範例
- <strong>下一步</strong>: 在未來版本加入更多進階容器模式和 CI/CD 自動化

### [v3.5.0] - 2025-11-19

#### 產品品牌重塑：Microsoft Foundry
**此版本在所有英文文件中，將產品名稱由「Microsoft Foundry」全面更改為「Microsoft Foundry」，以反映 Microsoft 的官方品牌重塑.**

#### 已變更
- **🔄 產品名稱更新**: 由「Microsoft Foundry」全面重塑為「Microsoft Foundry」
  - 已更新英文文件中所有相關參照，涵蓋 `docs/` 資料夾
  - 已重新命名資料夾： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 已重新命名檔案： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 在 7 個文件檔案中共更新 23 處內容參照

- **📁 資料夾結構變更**:
  - `docs/ai-foundry/` 已重新命名為 `docs/microsoft-foundry/`
  - 已更新所有交叉參照，以反映新的資料夾結構
  - 已驗證所有文件中的導覽連結

- **📄 檔案重新命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已更新所有內部連結，改為指向新檔名

#### 已更新的檔案
- <strong>章節文件</strong> (7 個檔案):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新了 3 個導覽連結
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 更新了 4 處產品名稱參照
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 之前的更新已使用 Microsoft Foundry (之前的更新)
  - `docs/microsoft-foundry/production-ai-practices.md` - 更新了 3 處參照 (概覽、社群意見回饋、文件)
  - `docs/getting-started/azd-basics.md` - 更新了 4 個交叉參照連結
  - `docs/getting-started/first-project.md` - 更新了 2 個章節導覽連結
  - `docs/getting-started/installation.md` - 更新了 2 個下一章連結
  - `docs/troubleshooting/ai-troubleshooting.md` - 更新了 3 處參照 (導覽、Discord 社群)
  - `docs/troubleshooting/common-issues.md` - 更新了 1 個導覽連結
  - `docs/troubleshooting/debugging.md` - 更新了 1 個導覽連結

- <strong>課程結構檔案</strong> (2 個檔案):
  - `README.md` - 更新了 17 處參照 (課程概覽、章節標題、範本部分、社群洞見)
  - `course-outline.md` - 更新了 14 處參照 (概覽、學習目標、章節資源)

#### 已驗證
- ✅ 英文文件中已沒有任何「ai-foundry」資料夾路徑參照
- ✅ 英文文件中已沒有任何「Microsoft Foundry」產品名稱參照
- ✅ 新資料夾結構中的所有導覽連結均可正常使用
- ✅ 已成功完成檔案和資料夾重新命名
- ✅ 已驗證各章節之間的交叉參照

#### 備註
- <strong>範圍</strong>: 變更只套用至以下資料夾中的英文文件 `docs/` 資料夾
- <strong>翻譯</strong>: 翻譯資料夾 (`translations/`) 此版本未有更新
- <strong>工作坊</strong>: 工作坊材料 (`workshop/`) 此版本未有更新
- <strong>範例</strong>: 範例檔案可能仍有舊名稱參照 (將於未來更新處理)
- <strong>外部連結</strong>: 外部 URL 和 GitHub 儲存庫參照維持不變

#### 貢獻者遷移指南
如果你的本機分支或文件仍參照舊結構：
1. 更新資料夾參照： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新檔案參照： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替換產品名稱：「Microsoft Foundry」→「Microsoft Foundry」
4. 驗證所有內部文件連結仍可正常使用

---

### [v3.4.0] - 2025-10-24

#### 基礎結構預覽及驗證功能改進
**此版本全面支援 Azure Developer CLI 的全新預覽功能，並提升工作坊使用體驗.**

#### 新增
- **🧪 azd provision --preview 功能文件**: 全面介紹全新的基礎結構預覽功能
  - 速查表中的命令參照和使用範例
  - 在佈建指南中詳細介紹整合方式、用途和優點
  - 整合部署前檢查，讓部署驗證更安全
  - 更新入門指南，採用安全優先的部署做法
- **🚧 工作坊狀態橫幅**: 以專業 HTML 橫幅顯示工作坊開發狀態
  - 採用漸層設計及施工指示標記，方便清晰傳達資訊
  - 顯示最後更新時間，提升透明度
  - 適用於各類裝置的流動響應式設計

#### 已強化
- <strong>基礎結構安全性</strong>: 預覽功能已整合至整個部署文件
- <strong>部署前驗證</strong>: 自動化指令碼現已加入基礎結構預覽測試
- <strong>開發人員工作流程</strong>: 已更新命令流程，將預覽納入最佳做法
- <strong>工作坊體驗</strong>: 清晰說明內容的開發狀態，讓使用者了解預期情況

#### 已變更
- <strong>部署最佳做法</strong>: 現建議採用預覽優先的工作流程
- <strong>文件流程</strong>: 在學習過程中提早進行基礎結構驗證
- <strong>工作坊展示</strong>: 專業地傳達狀態，並清晰列出開發時間表

#### 已改善
- <strong>安全優先的方法</strong>: 現在可在部署前驗證基礎結構變更
- <strong>團隊協作</strong>: 可分享預覽結果以供審核和批核
- <strong>成本認知</strong>: 在佈建前更清楚了解資源成本
- <strong>風險緩解</strong>: 透過預先驗證減少部署失敗

#### 技術實作
- <strong>多文件整合</strong>: 在 4 個主要檔案中記錄預覽功能
- <strong>命令模式</strong>: 整份文件採用一致的語法和範例
- <strong>最佳做法整合</strong>: 在驗證工作流程和指令碼中加入預覽
- <strong>視覺標示</strong>: 清晰標示新功能，方便使用者發現

#### 工作坊基礎設施
- <strong>狀態傳達</strong>: 採用漸層樣式的專業 HTML 橫幅
- <strong>使用者體驗</strong>: 清晰的開發狀態可避免混淆
- <strong>專業展示</strong>: 在說明預期情況的同時維持儲存庫的公信力
- <strong>時間表透明度</strong>: 標示 2025 年 10 月最後更新時間，確保問責

### [v3.3.0] - 2025-09-24

#### 強化工作坊材料及互動式學習體驗
**此版本推出全面的工作坊材料，提供以瀏覽器為基礎的互動指南及結構化學習路徑.**

#### 新增
- **🎥 互動式工作坊指南**: 以瀏覽器為基礎的工作坊體驗，支援 MkDocs 預覽功能
- **📝 結構化工作坊指示**: 由探索到自訂的 7 步引導式學習路徑
  - 0-簡介：工作坊概覽及設定
  - 1-選取-AI-範本：範本探索及選取流程
  - 2-驗證-AI-範本：部署及驗證程序
  - 3-剖析-AI-範本：了解範本架構
  - 4-設定-AI-範本：設定及自訂
  - 5-自訂-AI-範本：進階修改和反覆調整
  - 6-拆除-基礎結構：清理及資源管理
  - 7-總結：摘要及後續步驟
- **🛠️ 工作坊工具**: 使用 Material 主題設定 MkDocs，提升學習體驗
- **🎯 實作學習路徑**: 3 步方法 (探索 → 部署 → 自訂)
- **📱 GitHub Codespaces 整合**: 無縫設定開發環境

#### 已強化
- **AI 工作坊實驗室**: 擴展為全面的 2-3 小時結構化學習體驗
- <strong>工作坊文件</strong>: 採用專業展示方式，附有導覽和視覺輔助
- <strong>學習進程</strong>: 由範本選取到正式環境部署，提供清晰的逐步指引
- <strong>開發人員體驗</strong>: 整合工具，簡化開發工作流程

#### 已改善
- <strong>無障礙使用</strong>: 以瀏覽器為基礎的介面，具備搜尋、複製功能及主題切換
- <strong>自定步調學習</strong>: 靈活的工作坊結構，配合不同的學習速度
- <strong>實際應用</strong>: 真實情境中的 AI 範本部署案例
- <strong>社群整合</strong>: 整合 Discord，支援工作坊諮詢和協作

#### 工作坊功能
- <strong>內置搜尋</strong>: 快速搜尋關鍵字和課堂內容
- <strong>複製程式碼區塊</strong>: 所有程式碼範例均支援滑鼠懸停即可複製
- <strong>主題切換</strong>: 深色/淺色模式，照顧不同偏好
- <strong>視覺素材</strong>: 螢幕截圖及圖表，助你更容易理解
- <strong>求助整合</strong>: 可直接前往 Discord 尋求社群支援

### [v3.2.0] - 2025-09-17

#### 重大導覽重整及以章節為本的學習系統
**此版本引入全面的章節式學習架構，並改善整個儲存庫的導覽體驗.**

#### 新增
- **📚 章節式學習系統**: 將整個課程重整為 8 個循序漸進的學習章節
  - 第 1 章：基礎知識及快速入門 (⭐ - 30 至 45 分鐘)
  - 第 2 章：AI 優先開發 (⭐⭐ - 1 至 2 小時)
  - 第 3 章：設定及驗證 (⭐⭐ - 45 至 60 分鐘)
  - 第 4 章：基礎架構即程式碼及部署 (⭐⭐⭐ - 1 至 1.5 小時)
  - 第 5 章：多代理 AI 解決方案 (⭐⭐⭐⭐ - 2 至 3 小時)
  - 第 6 章：部署前驗證及規劃 (⭐⭐ - 1 小時)
  - 第 7 章：疑難排解及除錯 (⭐⭐ - 1 至 1.5 小時)
  - 第 8 章：生產及企業模式 (⭐⭐⭐⭐ - 2 至 3 小時)
- **📚 全面的導覽系統**: 所有文件均採用一致的導覽頁首及頁尾
- **🎯 進度追蹤**: 課程完成清單及學習驗證系統
- **🗺️ 學習路徑指引**: 為不同經驗程度及目標提供清晰的起點
- **🔗 交叉參照導覽**: 清楚連結相關章節及先修內容

#### 改善
- **README 結構**: 改造成具章節式架構的結構化學習平台
- <strong>文件導覽</strong>: 每頁現均包含章節背景及進度指引
- <strong>範本整理</strong>: 將範例及範本對應至適當的學習章節
- <strong>資源整合</strong>: 將速查表、常見問題及學習指南連結至相關章節
- <strong>工作坊整合</strong>: 將實作實驗室對應至多個章節的學習目標

#### 變更
- <strong>學習進度</strong>: 由線性文件改為靈活的章節式學習
- <strong>設定指南位置</strong>: 將設定指南重新定位為第 3 章，令學習流程更順暢
- **AI 內容整合**: 在整個學習旅程中更妥善地整合 AI 專屬內容
- <strong>生產環境內容</strong>: 將進階模式集中於第 8 章，供企業學員學習

#### 改善
- <strong>使用者體驗</strong>: 提供清晰的導覽路徑及章節進度指示
- <strong>無障礙程度</strong>: 採用一致的導覽模式，讓學員更容易瀏覽課程
- <strong>專業呈現方式</strong>: 採用適合學術及企業培訓的大學式課程架構
- <strong>學習效率</strong>: 透過改善內容整理，縮短尋找相關內容所需的時間

#### 技術實作
- <strong>導覽頁首</strong>: 在 40 多個文件檔案中統一章節導覽
- <strong>頁尾導覽</strong>: 提供一致的進度指引及章節完成指示
- <strong>交叉連結</strong>: 全面的內部連結系統，串連相關概念
- <strong>章節對應</strong>: 將範本及範例清晰連結至學習目標

#### 學習指南提升
- **📚 全面的學習目標**: 重整學習指南，使其配合 8 章節系統
- **🎯 章節式評估**: 每章均包含特定學習目標及實作練習
- **📋 進度追蹤**: 每週學習時間表，附有可衡量的成果及完成清單
- **❓ 評估問題**: 每章均設有知識驗證問題，並提供專業成果
- **🛠️ 實作練習**: 透過真實部署情境及疑難排解進行實作活動
- **📊 技能進階**: 清晰地由基礎概念進階至企業模式，並著重職涯發展
- **🎓 認證架構**: 專業發展成果及社群認可系統
- **⏱️ 時間規劃**: 有架構的 10 週學習計劃，並設有里程碑驗證

### [v3.1.0] - 2025-09-17

#### 強化多代理 AI 解決方案
**此版本改善多代理零售解決方案，採用更清晰的代理名稱並增強文件內容.**

#### 變更
- <strong>多代理術語</strong>: 在整個零售多代理解決方案中，將「Cora agent」改為「Customer agent」，令內容更易理解
- <strong>代理架構</strong>: 更新所有文件、ARM 範本及程式碼範例，統一使用「Customer agent」名稱
- <strong>設定範例</strong>: 更新代理命名慣例，令代理設定模式更切合現代需求
- <strong>文件一致性</strong>: 確保所有參照均採用專業且具描述性的代理名稱

#### 強化
- **ARM 範本套件**: 更新 retail-multiagent-arm-template，加入 Customer agent 參照
- <strong>架構圖</strong>: 更新 Mermaid 圖表中的代理名稱
- <strong>程式碼範例</strong>: Python 類別及實作範例現均採用 CustomerAgent 命名
- <strong>環境變數</strong>: 更新所有部署指令碼，改為使用 CUSTOMER_AGENT_NAME 命名慣例

#### 改善
- <strong>開發人員體驗</strong>: 文件中對代理角色及職責的說明更清晰
- <strong>生產環境就緒程度</strong>: 更符合企業命名慣例
- <strong>學習教材</strong>: 採用更直觀的代理名稱，方便教學
- <strong>範本易用性</strong>: 更容易理解代理功能及部署模式

#### 技術細節
- 更新 Mermaid 架構圖，加入 CustomerAgent 參照
- 在 Python 範例中將 CoraAgent 類別名稱改為 CustomerAgent
- 修改 ARM 範本 JSON 設定，改用「customer」代理類型
- 將環境變數由 CORA_AGENT_* 改為 CUSTOMER_AGENT_* 模式
- 更新所有部署指令及容器設定

### [v3.0.0] - 2025-09-12

#### 重大變更 - 專注 AI 開發者並整合 Microsoft Foundry
**此版本將儲存庫改造成全面的 AI 學習資源，並整合 Microsoft Foundry.**

#### 新增
- **🤖 AI 優先學習路徑**: 全面重整內容，優先照顧 AI 開發者及工程師
- **Microsoft Foundry 整合指南**: 提供全面文件，說明如何將 AZD 連接至 Microsoft Foundry 服務
- **AI 模型部署模式**: 詳細指南，涵蓋模型選擇、設定及生產環境部署策略
- **AI 工作坊實驗室**: 為期 2 至 3 小時的實作工作坊，帶你將 AI 應用程式轉換為可透過 AZD 部署的解決方案
- **AI 生產環境最佳做法**: 適用於擴展、監察及保護 AI 工作負載的企業級模式
- **AI 專屬疑難排解指南**: 全面排解 Microsoft Foundry Models、Cognitive Services 及 AI 部署問題
- **AI 範本集**: 精選 Microsoft Foundry 範本，並標示複雜程度
- <strong>工作坊教材</strong>: 完整工作坊架構，附有實作實驗室及參考資料

#### 強化
- **README 結構**: 以 AI 開發者為中心，並納入 Microsoft Foundry Discord 社群 45% 的興趣數據
- <strong>學習路徑</strong>: 除傳統的學生及 DevOps 工程師學習路徑外，亦設有 AI 開發者專屬學習旅程
- <strong>範本建議</strong>: 精選 AI 範本，包括 azure-search-openai-demo、contoso-chat 及 openai-chat-app-quickstart
- <strong>社群整合</strong>: 透過 AI 專屬頻道及討論，強化 Discord 社群支援

#### 安全性及生產環境重點
- <strong>受控識別模式</strong>: AI 專屬驗證及安全性設定
- <strong>成本最佳化</strong>: 追蹤 AI 工作負載的 Token 用量及預算控制
- <strong>多區域部署</strong>: 全球部署 AI 應用程式的策略
- <strong>效能監察</strong>: AI 專屬指標及 Application Insights 整合

#### 文件質素
- <strong>循序漸進的課程結構</strong>: 按邏輯循序學習由入門至進階的 AI 部署模式
- **已驗證的 URL**: 已驗證所有外部儲存庫連結，確保可正常存取
- <strong>完整參考資料</strong>: 已驗證所有內部文件連結，確保正常運作
- <strong>適用於生產環境</strong>: 提供企業部署模式及真實案例

### [v2.0.0] - 2025-09-09

#### 重大變更 - 儲存庫重整及專業化提升
**此版本大幅翻新儲存庫結構及內容呈現方式.**

#### 新增
- <strong>結構化學習架構</strong>: 所有文件頁面現均包含簡介、學習目標及學習成果章節
- <strong>導覽系統</strong>: 新增上一課/及下一課連結，協助循序學習所有文件內容
- <strong>學習指南</strong>: 全面的 study-guide.md，包含學習目標、練習及評估教材
- <strong>專業呈現方式</strong>: 移除所有 Emoji 圖示，提升無障礙程度及專業外觀
- <strong>強化內容結構</strong>: 改善學習教材的整理方式及內容流程

#### 變更
- <strong>文件格式</strong>: 統一所有文件，採用以學習為本的一致結構
- <strong>導覽流程</strong>: 為所有學習教材建立合乎邏輯的學習順序
- <strong>內容呈現方式</strong>: 移除裝飾元素，改用清晰而專業的格式
- <strong>連結結構</strong>: 更新所有內部連結，以支援新的導覽系統

#### 改善
- <strong>無障礙程度</strong>: 移除對 Emoji 的依賴，提升螢幕閱讀器相容性
- <strong>專業外觀</strong>: 簡潔的學術風格呈現方式，適合企業學習
- <strong>學習體驗</strong>: 採用結構化方式，為每堂課清晰列出目標及成果
- <strong>內容整理</strong>: 改善邏輯流程，並加強相關主題之間的連繫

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
  - 首個專案教學：循序漸進的實作學習

- <strong>部署及佈建模組</strong>
  - 部署指南：完整的工作流程文件
  - 佈建指南：使用 Bicep 的基礎架構即程式碼
  - 生產環境部署的最佳做法
  - 多服務架構模式

- <strong>部署前驗證模組</strong>
  - 容量規劃：驗證 Azure 資源是否可用
  - SKU 選擇：全面的服務層級指引
  - 部署前檢查：自動化驗證指令碼 (PowerShell 及 Bash)
  - 成本估算及預算規劃工具

- <strong>疑難排解模組</strong>
  - 常見問題：經常遇到的問題及解決方案
  - 除錯指南：有系統的疑難排解方法
  - 進階診斷技術及工具
  - 效能監察及最佳化

- <strong>資源及參考資料</strong>
  - 指令速查表：必要指令的快速參考
  - 詞彙表：全面的術語及縮寫定義
  - 常見問題：常見問題的詳細解答
  - 外部資源連結及社群聯繫方式

- <strong>範例及範本</strong>
  - 簡易網頁應用程式範例
  - 靜態網站部署範本
  - 容器應用程式設定
  - 資料庫整合模式
  - 微服務架構範例
  - 無伺服器函式實作

#### 功能
- <strong>多平台支援</strong>: 適用於 Windows、macOS 及 Linux 的安裝及設定指南
- <strong>多種技能程度</strong>: 內容適合由學生至專業開發人員
- <strong>注重實作</strong>: 實作範例及真實情境
- <strong>內容全面</strong>: 涵蓋由基礎概念至進階企業模式
- <strong>安全性優先方針</strong>: 在整個內容中融入安全性最佳做法
- <strong>成本最佳化</strong>: 提供具成本效益的部署及資源管理指引

#### 文件質素
- <strong>詳細的程式碼範例</strong>: 實用且經測試的程式碼範例
- <strong>循序漸進的指示</strong>: 清晰且可採取行動的指引
- <strong>全面的錯誤處理</strong>: 排解常見問題的指引
- <strong>融入最佳做法</strong>: 業界標準及建議
- <strong>版本相容性</strong>: 與最新 Azure 服務及 azd 功能同步更新

## 未來計劃中的改進

### 版本 3.1.0 (計劃中)
#### 擴展 AI 平台
- <strong>多模型支援</strong>: Hugging Face、Azure Machine Learning 及自訂模型的整合模式
- **AI 代理架構**: LangChain、Semantic Kernel 及 AutoGen 部署範本
- **進階 RAG 模式**: Azure AI Search 以外的向量資料庫選項 (Pinecone、Weaviate 等)
- **AI 可觀測性**: 加強模型效能、Token 用量及回應質素的監察

#### 開發人員體驗
- **VS Code 擴充功能**: 整合式 AZD + Microsoft Foundry 開發體驗
- **GitHub Copilot 整合**: 由 AI 輔助產生 AZD 範本
- <strong>互動式教學</strong>: 適用於 AI 情境、附有自動驗證的實作編碼練習
- <strong>影片內容</strong>: 為視覺型學習者提供 AI 部署相關的補充影片教學

### 版本 4.0.0 (計劃中)
#### 企業 AI 模式
- <strong>管治架構</strong>: AI 模型管治、合規及稽核追蹤
- **多租戶 AI**: 為多位客戶提供服務並隔離 AI 服務的模式
- **邊緣 AI 部署**: 與 Azure IoT Edge 及容器執行個體整合
- **混合雲 AI**: AI 工作負載的多雲及混合部署模式

#### 進階功能
- **AI 管線自動化**: 與 Azure Machine Learning 管線整合 MLOps
- <strong>進階安全性</strong>: 零信任模式、私人端點及進階威脅防護
- <strong>效能最佳化</strong>: 高吞吐量 AI 應用程式的進階調校及擴展策略
- <strong>全球分發</strong>: AI 應用程式的內容傳遞及邊緣快取模式

### 版本 3.0.0 (計劃中) - 已由目前版本取代
#### 建議新增項目 - 現已於 v3.0.0 實作
- ✅ **AI 專屬內容**: 全面整合 Microsoft Foundry (已完成)
- ✅ <strong>互動式教學</strong>: AI 實作工作坊實驗室 (已完成)
- ✅ <strong>進階安全性模組</strong>: AI 專屬安全性模式 (已完成)
- ✅ <strong>效能最佳化</strong>: AI 工作負載調校策略 (已完成)

### 版本 2.1.0 (計劃中) - 部分內容已於 v3.0.0 實作
#### 次要增強功能－部分已於目前版本完成
- ✅ <strong>額外範例</strong>: 以 AI 為重點的部署情境 (已完成)
- ✅ <strong>擴充常見問題</strong>: AI 專屬問題及疑難排解 (已完成)
- <strong>工具整合</strong>: 加強 IDE 和編輯器整合指南
- ✅ <strong>監察功能擴展</strong>: AI 專屬監察及警示模式 (已完成)

#### 仍計劃於未來版本推出
- <strong>適合流動裝置的文件</strong>: 適用於流動裝置學習的自適應設計
- <strong>離線存取</strong>: 可下載的文件套件
- **加強 IDE 整合**: 適用於 AZD + AI 工作流程的 VS Code 擴充功能
- <strong>社群儀表板</strong>: 即時社群指標及貢獻追蹤

## 為變更記錄作出貢獻

### 回報變更
為此存放庫作出貢獻時，請確保變更記錄項目包含：

1. <strong>版本號碼</strong>: 遵循語義化版本控制 (major.minor.patch)
2. <strong>日期</strong>: 以 YYYY-MM-DD 格式顯示的發行或更新日期
3. <strong>類別</strong>: 新增、變更、棄用、移除、修正、安全性
4. <strong>清晰描述</strong>: 簡潔描述變更內容
5. <strong>影響評估</strong>: 變更對現有使用者的影響

### 變更類別

#### 新增
- 新功能、文件章節或功能
- 新範例、範本或學習資源
- 其他工具、指令碼或公用程式

#### 變更
- 對現有功能或文件作出的修改
- 提升清晰度或準確性的更新
- 內容或編排方式的重組

#### 棄用
- 正逐步淘汰的功能或方法
- 計劃移除的文件章節
- 已有更佳替代方案的方法

#### 移除
- 已不再相關的功能、文件或範例
- 過時資訊或已棄用的方法
- 重複或已整合的內容

#### 修正
- 修正文件或程式碼中的錯誤
- 解決已回報的問題或故障
- 提升準確度或功能

#### 安全性
- 與安全性相關的改進或修正
- 安全性最佳做法的更新
- 修正安全漏洞

### 語義化版本控制指引

#### 主要版本 (X.0.0)
- 需要使用者採取行動的重大變更
- 內容或編排方式的重大重組
- 改變基本方法或理念的變更

#### 次要版本 (X.Y.0)
- 新功能或新增內容
- 維持回溯相容性的增強功能
- 額外範例、工具或資源

#### 修補程式版本 (X.Y.Z)
- 錯誤修正
- 現有內容的細微改進
- 說明及小幅增強

## 社群意見及建議

我們積極鼓勵社群提供意見，以改善這項學習資源：

### 如何提供意見
- **GitHub 問題**: 回報問題或提出改進建議 (歡迎回報 AI 相關問題)
- **Discord 討論**: 分享想法並參與 Microsoft Foundry 社群交流
- <strong>提取要求</strong>: 直接協助改善內容，尤其是 AI 範本和指南
- **Microsoft Foundry Discord**: 參與 #供 AZD + AI 討論的 Azure 頻道
- <strong>社群論壇</strong>: 參與更廣泛的 Azure 開發人員討論

### 意見類別
- **AI 內容準確度**: 修正 AI 服務整合及部署資訊
- <strong>學習體驗</strong>: 改善 AI 開發人員學習流程的建議
- **缺少的 AI 內容**: 要求提供更多 AI 範本、模式或範例
- <strong>無障礙功能</strong>: 為不同學習需要作出的改進
- **AI 工具整合**: 改善 AI 開發工作流程整合的建議
- **正式環境 AI 模式**: 企業 AI 部署模式的要求

### 回應承諾
- <strong>問題回覆</strong>: 已回報問題會在 48 小時內回覆
- <strong>功能要求</strong>: 一星期內評估
- <strong>社群貢獻</strong>: 一星期內審核
- <strong>安全性問題</strong>: 列為即時優先處理，並加快回覆

## 維護時間表

### 定期更新
- <strong>每月檢視</strong>: 內容準確度及連結驗證
- <strong>每季更新</strong>: 新增及改進主要內容
- <strong>每半年檢視</strong>: 全面重組及增強
- <strong>每年發行</strong>: 推出帶有重大改進的主要版本更新

### 監察及品質保證
- <strong>自動化測試</strong>: 定期驗證程式碼範例及連結
- <strong>整合社群意見</strong>: 定期採納使用者建議
- <strong>技術更新</strong>: 配合最新的 Azure 服務及 azd 發行版本
- <strong>無障礙功能審核</strong>: 定期檢視是否符合共融設計原則

## 版本支援政策

### 目前版本支援
- <strong>最新主要版本</strong>: 提供全面支援及定期更新
- <strong>上一個主要版本</strong>: 提供安全性更新及重要修正，為期 12 個月
- <strong>舊版</strong>: 僅提供社群支援，不提供官方更新

### 移轉指引
發行主要版本時，我們會提供：
- <strong>移轉指南</strong>: 逐步轉換指示
- <strong>相容性注意事項</strong>: 有關重大變更的詳情
- <strong>工具支援</strong>: 協助移轉的指令碼或公用程式
- <strong>社群支援</strong>: 專供移轉問題使用的論壇

---

<strong>導覽</strong>
- <strong>上一課</strong>: [學習指南](resources/study-guide.md)
- <strong>下一課</strong>: 返回 [主要 README](README.md)

<strong>接收最新消息</strong>: 監視此存放庫，以接收有關新版本及學習教材重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->