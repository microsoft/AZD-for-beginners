# 變更記錄 - AZD 初學者指南

## 簡介

此變更記錄記載 AZD 初學者指南儲存庫中所有值得注意的變更、更新和改進。我們遵循語義化版本原則，並維護此記錄，協助使用者了解各版本之間的變化。

## 學習目標

閱讀此變更記錄後，你將能夠：
- 掌握新功能和新增內容
- 了解現有文件的改進之處
- 追蹤錯誤修正和更正內容，確保資料準確
- 了解學習材料隨時間的演進

## 學習成果

閱讀變更記錄項目後，你將能夠：
- 找出可供學習的新內容和資源
- 了解哪些章節已更新或改進
- 根據最新材料規劃學習路徑
- 為未來的改進提供意見和建議

## 版本歷史

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 擴充功能 1.0 現已正式推出

此 `microsoft.foundry` 1.0 套件已 <strong>正式推出並全面提供使用</strong>, ，正如 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)所公布。課程現已教授正式推出的 GA 工作流程，而非即將推出的版本。請使用 AZD **1.37.0 或更新版本** 開始使用，並 `azd ext install microsoft.foundry`.

#### 此課程更新內容
- 英文指南以 GA 套件作為預設安裝方式，並說明其七個可獨立管理版本的核心擴充功能。
- 一個 [託管代理程式操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 涵蓋上游 Python Agent Framework Responses API 範例、最新版本的 uv、Python 3.13 或更新版本、新增的/現有專案選擇、模型重用，以及 `azure.yaml`.
- 本機到雲端工作流程涵蓋 Agent Inspector 測試、由 Azure 支援的模型呼叫成本、遠端程式碼建置、已部署應用程式呼叫、雲端追蹤、部署預覽、記錄和診斷。
- 另有獨立的評估指南，涵蓋產生和檢視資料集/評分準則、設定具名評估、註冊資產，以及檢查結果。舊版評估/最佳化指示屬於遷移歷史，而非目前版本的基準。
- Foundry CI/CD 指南涵蓋執行程式擴充功能安裝、已驗證的部署、評估資產/存取權，以及明確的品質關卡。
- 清理指南會區分新建和重用的 Foundry 專案。工作坊會連結至獨立的 GA 練習，但不會取代其特定範例的測試。
- 課程導覽、學習目標、設定先決條件、速查表、常見問題和學習指南均反映 GA 工作流程。產生的翻譯不會經過人工編輯。

#### 檢視範圍
- 根據 GA 公告、連結的 Microsoft Learn 指南，以及上游範例設定。未進行即時 Azure 資源佈建、部署、模型呼叫或評估。
- 套件 GA 並不代表所有選用功能、獨立擴充功能或 SDK 均已 GA，也不代表已認證範例適用於正式環境。

### [v3.24.0]- 2026-11-04

#### 已修正
- 修復英文課程導覽、已移動頁面的路徑、遺失的錨點和過時的外部參考資料，包括指向正式環境 AI 指南的第 2 章連結。
- 根據已發布的 AZD 1.37.2、agents 1.0.0-beta.23 和 evaluations 1.0.0-beta.2，檢視最新指南。記錄了獨立的 `azd ai eval` 工作流程和最佳化設定遷移。
- 更正不受支援的 CLI 旗標、驗證邊界、純文字環境/機密資料指南、基礎結構更新、模型設定，以及具破壞性的復原範例。
- 根據目前的 AI Agents 範例更新工作坊內容，包括實際的 hooks、設定輸入、評估測試、紅隊測試切入點和可觀測性。
- 更正範例實作的說明，並修復相關的應用程式/基礎結構/設定問題。明確指出零售架構材料並非完整可運作的應用程式。
- 還原 CodeQL 語言矩陣，為開發容器選用受支援的 Node.js 24，並讓設定驗證程式在版本指令失敗時回報錯誤。

#### 新增
- 僅限英文的離線連結/錨點檢查工具、回歸測試，以及會以嚴格模式建置工作坊的文件工作流程。產生的翻譯和翻譯後的圖片不包括在內。

#### 驗證範圍
- 原始碼、語法、設定、本機行為和網絡連結檢查，並不能證明可即時部署至 Azure、配額、RBAC、區域模型可用性、計費、安全合規性或正式環境就緒程度。
- 以下較早的項目是歷史記錄，並非目前的指令或版本指示。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：版本時效性更新
**此版本根據 `azd` `1.27.1` (2026 年 7 月的最新穩定版本) 以及目前的預覽版 AI 代理程式擴充功能 `azure.ai.agents` `1.0.0-beta.5`重新驗證課程內容，並在 1.26.0、1.27.0 和 1.27.1 版本推出後，更新所有「已根據……驗證」標記.**

#### 已變更
- **✅ 驗證基準已從** 由 `azd 1.25.6` (2026 年 6 月) 更新至 `azd 1.27.1` (2026 年 7 月) 涵蓋根目錄 README、所有章節 README、第 1 章開發容器課程 (包括固定版本範例)、第 4 章自訂範本課程、第 5 章多代理程式課程，以及工作坊文件
- **🤖 第 2 章基準已更新** 由 `azd 1.23.12` (2026 年 3 月) 更新至 `azd 1.27.1` 涵蓋 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`，以及 `microsoft-foundry-integration.md`；驗證備註日期已更新至 2026-07-13
- **🧩 AI 代理程式擴充功能已由** 從 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 更新至目前的 `1.0.0-beta.5` 版本，適用於第 2 章 README 和 `agents.md`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新至 `1.27.1`

#### 相關 azd 版本備註 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** 支援 Azure Functions 在 Flex Consumption 上執行、每個租用戶的訂用帳戶篩選器、獨立擴充功能套件 `azd config sub-filter` 、以及 (`azd x pack --bundle`)和 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 直接在/中建立 Model Azure AI Foundry 專案 `azure.yaml` (不使用 Bicep 的/不使用 Terraform 的初始化)、支援將容器部署至 App Service (`host: appservice` + `language: docker`)、直接 `-s/--source` 用於 `azd extension` 指令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 適用於 `azd extension install`；預設從目錄中排除已棄用的模型/配額提示，以及多項錯誤修正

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

#### 初學者內容補足 #2：範本編寫、開發容器、Pulumi、Azure DevOps、服務主體及更多內容
**此版本補足 azd-coverage 分析指出的剩餘中階內容缺口：如何編寫和發佈自己的範本、可重現的開發容器/Codespaces 環境、Pulumi 基礎結構提供者、Azure DevOps CI/CD 操作指南、服務主體驗證、主機選擇指南 (AKS/Spring Apps), `azd restore`/`azd package` 說明、hook 錯誤處理，以及團隊/共用環境實務.**

#### 新增
- **🧱 第 4 章新課程** `docs/chapter-04-infrastructure/custom-templates.md` — 編寫自己的 azd 範本：必要結構 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 欄位、使用 `uniqueString()` 資源 token 和 `azd-env-name` 標籤設定基礎結構參數、在本機使用 `azd init --template <local-path>`測試、發佈至 GitHub，以及提交至 Awesome AZD gallery
- **📦 第 1 章新課程** `docs/chapter-01-foundation/dev-containers.md` — 使用開發容器和 GitHub Codespaces 建立可重現的 azd 環境：精簡的 `.devcontainer/devcontainer.json` 搭配官方的 `ghcr.io/azure/azure-dev/azd` 功能、特定語言的功能、 `docker-in-docker` 容器主機的 `azd auth login --use-device-code` 遠端登入的
- **🧩 Pulumi 與 azd** 中的章節、 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`Pulumi 資料夾配置、對應至 azd 環境的堆疊、必要輸出/標籤，以及相同的 `azd up` / `azd down` 工作流程
- **🎯 主機選擇指南** 位於 `docs/chapter-04-infrastructure/provisioning.md` — 以初學者易懂的方式比較 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`，以及 `springapp`，並提供何時選擇 AKS 或 Azure Spring Apps 的指引
- **🛠️ Azure DevOps CI/CD 操作指南** 位於 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`，使用工作負載身分識別同盟的服務連線 (OIDC)、產生的 `azure-dev.yml`，以及變數群組設定
- **🔑 服務主體 (模式 4)** 已加入至 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`，非互動式 `azd auth login` 使用用戶端密碼或同盟式/OIDC 認證、使用時機及安全的認證儲存方式
- **🪝 Hook 錯誤處理** 中的子章節 `docs/chapter-04-infrastructure/deployment-guide.md` — 結束代碼和 `set -e`, `continueOnError`，使用 `azd hooks run`單獨測試 hooks、作業系統專屬的 shell，以及 `--debug`
- **👥 團隊 / 共用環境** 中的章節 `docs/chapter-03-configuration/configuration.md` — 哪些內容存放於 `.azure/`、哪些內容應加入 gitignore、每位開發人員各自的環境、 `azd env list`/`select`，以及在 CI 中提供環境值/CD
- **🧰 `azd restore` 以及擴充的 `azd package`** 說明，位於 `resources/cheat-sheet.md` — 還原相依項目並建置可部署的成品，而不進行部署

#### 已變更
- **🧭 第 4 章課程表** 已更新，加入新的「編寫自己的範本」課程 (第 3 課)
- **🧭 第 1 章課程表** 已更新，加入新的「開發容器與 Codespaces」課程 (第 5 課)；已連接各 `bring-your-own-app.md` 之間的導覽頁尾 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初學者內容補足：多代理程式實作課程、「自備應用程式」、Terraform 和 CI/CD 操作指南
**此版本新增兩個實作課程，補足完整初學者指南中最大的內容缺口 (一個可部署的多代理程式操作指南，以及如何將 azd 加入現有應用程式)，另有初學者易懂的 hooks 入門、Terraform 與 azd 章節、逐步講解 GitHub Actions 管線的操作指南、新預覽版擴充功能的說明，以及明確的部署驗證檢查清單.**

#### 新增
- **🤝 第 5 章新課程** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 完整的雙代理程式實作與可部署操作指南 (協調程式 + 專業代理程式) 使用實際範本 (`contoso-creative-writer`)，涵蓋何時使用多代理程式、 `azd up` 工作流程、了解已部署資源、跨代理程式追蹤、自訂和清理
- **📦 第 1 章新課程** `docs/chapter-01-foundation/bring-your-own-app.md` — 如何使用 azd 將 `azd init` (「使用目前目錄中的程式碼」)加入現有專案，並了解 `azure.yaml` 和 `infra/`, `azd infra generate`、主機偵測，以及使用 `azd up`
- **🌐 Terraform 與 azd** 章節已加入 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` 資料夾配置、必要的 `AZURE_*` 輸出和 `azd-env-name` 標籤，以及相同的 `azd up` / `azd down` 工作流程 (補足先前聲稱支援 Terraform，卻只展示 Bicep 的內容缺口)
- **⚙️ GitHub Actions 逐步教學** 由 `docs/chapter-08-production/production-ai-practices.md` ——由 GitHub 儲存庫到自動部署： `azd pipeline config`、OIDC 聯合認證憑證 (毋須儲存機密)、產生的 `azure-dev.yml`，以及機密與變數的使用指引
- **🪝 適合初學者的「初次接觸 hooks？」介紹** 包括 `docs/chapter-04-infrastructure/deployment-guide.md` ——介紹 hook 的概念、hook 階段表、第一個簡易 hook，以及手動執行 hooks 的方法，並使用 `azd hooks run`
- **✅ "「驗證部署」檢查清單** 已加入 `docs/chapter-01-foundation/first-project.md` 第 5 步，內容包括冒煙測試、健康端點檢查及明確的成功準則
- **🧩 為新預覽版擴充功能新增說明** `azure.ai.skills` ，介紹 `azure.ai.connections` (它們的用途，以及何時應該使用) 。 `docs/chapter-08-production/production-ai-practices.md`

#### 已變更
- **🧭 第 5 章課程表** 已更正： `multi-agent-basics.md` 現為第 1 課 (唯一一堂完全實作的課)，並如實標明第 2 課位於第 6 章，而 Retail 情境是架構藍圖，並非一鍵式範本
- **🧭 第 1 章課程表** 現已加入新的「自帶應用程式」課程 (第 4 課)
- **🔗 導覽頁尾** 已更新： `first-project.md` 現會連結至 `bring-your-own-app.md`

#### 已修正
- **🧱 補上「有提及但未提供」的 Terraform 內容缺口** ——課程先前提及支援 Terraform，卻沒有展示相關內容
- **🔀 更正第 5 章中具誤導性的交叉連結** 這些連結令人以為已有完整的多代理程式實作，但實際上只有架構藍圖

#### 已更新檔案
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

#### AZD 1.25.6 更新、完整代理程式生命週期指令及 Aspire 品牌更名
**此版本根據 `azd` `1.25.6` (2026 年 6 月版) 及 `azure.ai.agents` `0.1.40-preview` 擴充功能重新驗證課程，並將 AI 指引由「建立代理程式骨架」擴展至完整的代理程式生命週期 (測試 → 評估 → 優化 → 檢查 → 刪除)，並介紹新的 `azure.ai.skills` 及 `azure.ai.connections` 預覽版擴充功能，以及記錄「.NET Aspire」更名為「Aspire」.**

#### 新增
- **🔁 完整的代理程式生命週期內容** 為初學者及 AI 工程師提供全套文件：
  - `docs/chapter-01-foundation/azd-basics.md` ——新增生命週期表 (建立骨架 → 測試 → 衡量 → 改進 → 檢查 → 清理) 至「擴充功能及 AI 指令」部分
  - `docs/chapter-08-production/production-ai-practices.md` ——新增「管理代理程式生命週期」部分，涵蓋 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
  - `resources/cheat-sheet.md` ——擴充 AI 代理程式指令，加入 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
- **🧩 新的預覽版擴充功能** 已記錄： `azure.ai.skills` (可重複使用的代理程式技能) 及 `azure.ai.connections` (Foundry 連線) 已加入擴充功能表及速查表
- **⏱️ 回應時間指引** — `azd ai agent invoke` 範例現註明會輸出總延遲時間及首位元組時間
- **📌 版本橫幅** 已加入根目錄 README，提醒學員參閱 `azd version` 及 `azd upgrade`

#### 已變更
- **✅ 驗證基準已更新** 由 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.25.6` (2026 年 6 月) 適用於所有章節 README 及工作坊文件
- **🤖 第 2 章擴充功能說明** 已由 `azure.ai.agents` `0.1.18-preview` 更新為 `0.1.40-preview`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新為 `1.25.6`
- **🧭 README「azd 最新動態」"** 已更新，突顯端對端代理程式生命週期、新 AI 擴充功能，以及近期提升使用體驗的修正 (`azd init` 冪等性、 `azd auth login` 清除過期權杖、 `azd tool` 首次執行提示)
- **📖 第 2 章的 agents.md (選項 4)** 現引導學員使用部署後的生命週期指令，而非只介紹 `azd up`

#### 已修正
- **🏷️ 產品命名** ——新增 Aspire 品牌更名說明 (「.NET Aspire」現已簡稱為「Aspire」)；azd 對 Aspire 的支援維持不變
- **🔎 即時版本驗證** 已根據 Azure Developer CLI 發佈資訊確認：穩定版 CLI `1.25.6` (2026-06-12) 及 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 已更新檔案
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

#### 初學者入門說明、設定驗證及 AZD 指令整理
**此版本延續 AZD 1.23 驗證檢視，進一步針對初學者檢查文件：釐清以 AZD 為先的驗證指引、加入本機設定驗證指令碼、根據即時 AZD CLI 驗證重要指令，並移除變更記錄以外英文原始內容中最後幾處已過時的指令參照.**

#### 新增
- **🧪 初學者設定驗證指令碼** 包含 `validate-setup.ps1` 及 `validate-setup.sh` 讓學員可在開始第 1 章前確認所需工具
- **✅ 前置設定驗證步驟** 已加入根目錄 README 及第 1 章 README，讓學員在 `azd up`

#### 前發現缺少的必要條件
- **🔐 初學者驗證指引** 現一致以 `azd auth login` 作為 AZD 工作流程的主要途徑，並將 `az login` 列為選用方式，除非直接使用 Azure CLI 指令
- **📚 第 1 章入門流程** 現會引導學員在安裝、驗證及首次部署前先驗證本機設定
- **🛠️ 驗證程式訊息** 現會清楚區分 AZD 初學者路徑中的阻斷性必要條件，以及選用的 Azure CLI 警告
- **📖 設定、疑難排解及範例文件** 現會清楚區分必要的 AZD 驗證與選用的 Azure CLI 登入；兩者先前在缺乏說明的情況下一併呈現

#### 已修正
- **📋 原始英文中剩餘的指令參照** 已更新為目前的 AZD 格式，包括 `azd config show` 速查表中的指令及 `azd monitor --overview` 適用於原意為 Azure 入口網站概覽指引的內容
- **🧭 第 1 章中對初學者的承諾** 已調整措辭，避免誇大所有範本及 Azure 資源均能保證零錯誤或回復操作
- **🔎 即時 CLI 驗證** 已確認目前支援 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`及 `azd down --force --purge`

#### 已更新檔案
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

#### AZD 1.23.12 驗證、擴充工作坊環境及更新 AI 模型
**此版本根據 `azd` `1.23.12`進行文件驗證檢視，更新過時的 AZD 指令範例，將 AI 模型指引更新至目前的預設值，並擴大工作坊指引的適用範圍，除 GitHub Codespaces 外，也支援開發容器及本機複本.**

#### 新增
- **✅ 核心章節及工作坊文件中的驗證說明** 明確列出經測試的 AZD 基準，供使用較新或較舊 CLI 版本的學員參考
- **⏱️ 部署逾時指引** 適用於使用 `azd deploy --timeout 1800`
- **🔎 的長時間執行 AI 應用程式部署** 擴充功能檢查步驟 `azd extension show azure.ai.agents` 加入
- **🌐 AI 工作流程文件** 擴大工作坊環境指引

#### 涵蓋使用 MkDocs 的 GitHub Codespaces、開發容器及本機複本
- **📚 已變更** 章節簡介 README `azd 1.23.12` 現一致註明已根據
- **🛠驗證，涵蓋基礎、設定、基礎設施、多代理程式、部署前、疑難排解及生產環境部分** ️ AZD 指令參照
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 已在各份文件中更新為目前的格式： `azd env get-value(s)` 或
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 視乎內容而定
- **🧪 適用於 Application Insights 概覽內容** 佈建預覽範例 `azd provision --preview` 已簡化為目前支援的用法，例如 `azd provision --preview -e production`
- **🧭 及** 工作坊流程
- **🔐 已更新，讓學員可在 Codespaces、開發容器或本機複本中完成實驗，不再假設只能使用 Codespaces** 驗證指引 `azd auth login` 現優先使用 `az login` 處理 AZD 工作流程；直接使用 Azure CLI 指令時，則將

#### 列為選用方式
- **🪟 已修正** Windows 安裝指令 `winget` 已統一為安裝指南中目前使用的
- **🐧 套件名稱大小寫** Linux 安裝指引 `azd` 已修正，避免使用不受支援的特定發行版
- **📦 套件管理員指示，並在適當情況下改為連結至發佈資產** AI 模型範例 `gpt-35-turbo` 已由 `text-embedding-ada-002` 等舊有預設值更新為 `gpt-4.1-mini`, `gpt-4.1`及 `text-embedding-3-large`
- **📋 等目前範例** 部署及診斷程式碼片段
- **⚙已修正，讓日誌、指令碼及疑難排解步驟使用目前的環境及狀態指令** ️ GitHub Actions 指引 `Azure/setup-azd@v1.0.0` 已由 `Azure/setup-azd@v2`
- **🤖 更新為/MCP** Copilot 同意指引 `azd mcp consent` 已由 `azd copilot consent list`

#### 更新為
- **🧠 已改善** AI 章節指引 `azd ai` 現更清楚說明受預覽版影響的
- **🧪 行為、租戶專屬登入、目前的擴充功能用法，以及更新後的模型部署建議** 工作坊指引
- **📈 現採用更貼近實際的版本範例，並以更清晰的環境設定措辭說明實作練習** 生產環境及疑難排解文件

#### 現更符合目前的監控、後備模型及成本級別範例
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

#### 已更新檔案
**此版本在所有 AI 相關章節加入 `azd ai`、`azd extension` 和 `azd mcp` 命令涵蓋範圍，修正 agents.md 中失效的連結和已棄用程式碼，更新速查表，並全面改寫 Example Templates 一節，加入經驗證的描述和全新的 Azure AI AZD 範本。**

#### 新增
- **🤖 AZD AI CLI 涵蓋範圍** 擴展至 7 個檔案（此前僅在第 8 章）：
  - `docs/chapter-01-foundation/azd-basics.md` — 新增「擴充功能和 AI 命令」一節，介紹 `azd extension`、`azd ai agent init` 和 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 選項 4：`azd ai agent init`，附比較表（範本與資訊清單方式）
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — 「Foundry 的 AZD 擴充功能」和「代理程式優先部署」小節
  - `docs/chapter-05-multi-agent/README.md` — 快速入門現在展示範本和以資訊清單為基礎的部署路徑
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 部署一節現在加入 `azd ai agent init` 選項
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — 「用於診斷的 AZD AI 擴充功能命令」小節
  - `resources/cheat-sheet.md` — 新增「AI 和擴充功能命令」一節，包含 `azd extension`、`azd ai agent init`、`azd mcp` 和 `azd infra generate`
- **📦 全新的 AZD AI 範本範例**，位於 `microsoft-foundry-integration.md`：
  - **azure-search-openai-demo-csharp** — 使用 Blazor WebAssembly、Semantic Kernel，並支援語音聊天的 .NET RAG 聊天應用程式
  - **azure-search-openai-demo-java** — 使用 Langchain4J 的 Java RAG 聊天應用程式，提供 ACA/AKS 部署選項
  - **contoso-creative-writer** — 使用 Azure AI Agent Service、Bing Grounding 和 Prompty 的多代理程式創意寫作應用程式
  - **serverless-chat-langchainjs** — 使用 Azure Functions + LangChain.js + Cosmos DB 的無伺服器 RAG，並支援 Ollama 本機開發
  - **chat-with-your-data-solution-accelerator** — 企業級 RAG 加速器，提供管理入口網站、Teams 整合，以及 PostgreSQL/Cosmos DB 選項
  - **azure-ai-travel-agents** — 多代理程式 MCP 協調參考應用程式，包含以 .NET、Python、Java 和 TypeScript 編寫的伺服器
  - **azd-ai-starter** — 精簡的 Azure AI 基礎架構 Bicep 入門範本
  - **🔗 Awesome AZD AI Gallery 連結** — 參考 [awesome-azd AI gallery](https://azure.github.io/awesome-azd/?tags=ai)（80 多個範本）

#### 已修正
- **🔗 agents.md 導覽**：上一頁/下一頁連結現在與第 2 章 README 課程順序相符（Microsoft Foundry 整合 → 代理程式 → AI 模型部署）
- **🔗 agents.md 失效連結**：已將 `production-ai-practices.md` 修正為 `../chapter-08-production/production-ai-practices.md`（3 處）
- **📦 agents.md 已棄用程式碼**：已將 `opencensus` 替換為 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 無效 API**：已將 `max_tokens` 從 `create_agent()` 移至 `create_run()`，作為 `max_completion_tokens`
- **🔢 agents.md 權杖計算**：已將粗略的 `len//4` 估算替換為 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**：已將服務從「認知搜尋 + App Service」更正為「Azure AI 搜尋 + Azure Container Apps」（預設主機於 2024 年 10 月更改）
- **contoso-chat**：已更新描述，以提及 Azure AI Foundry + Prompty，與儲存庫的實際標題和技術堆疊相符

#### 已移除
- **ai-document-processing**：已移除無法運作的範本參考（該儲存庫無法作為 AZD 範本公開存取）

#### 已改進
- **📝 agents.md 練習**：練習 1 現在展示預期輸出和 `azd monitor` 步驟；練習 2 加入完整的 `FunctionTool` 註冊程式碼；練習 3 將含糊的指引替換為具體的 `prepdocs.py` 命令
- **📚 agents.md 資源**：已更新文件連結，指向最新的 Azure AI Agent Service 文件和快速入門
- **📋 agents.md 下一步表格**：已加入 AI Workshop Lab 連結，涵蓋完整章節內容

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
**此版本改進 README.md 章節導覽，採用更完善的表格格式。**

#### 已變更
- <strong>課程地圖表格</strong>：加入直接課程連結、預計所需時間和複雜程度評級
- <strong>資料夾清理</strong>：移除多餘的舊資料夾（deployment/、getting-started/、pre-deployment/、troubleshooting/）
- <strong>連結驗證</strong>：已驗證課程地圖表格中的全部 21 個以上內部連結

### [v3.16.0] - 2026-02-05

#### 產品名稱更新
**此版本更新產品參考，以符合 Microsoft 目前的品牌名稱。**

#### 已變更
- **Microsoft Foundry → Microsoft Foundry**：已更新所有非翻譯檔案中的參考
- **Azure AI Agent Service → Foundry Agents**：已更新服務名稱，以反映目前的品牌名稱

#### 已更新的檔案
- `README.md` - 課程主頁
- `changelog.md` - 版本歷程
- `course-outline.md` - 課程架構
- `docs/chapter-02-ai-development/agents.md` - AI 代理程式指南
- `examples/README.md` - 範例文件
- `workshop/README.md` - 工作坊主頁
- `workshop/docs/index.md` - 工作坊索引
- `workshop/docs/instructions/*.md` - 所有工作坊指引檔案

---

### [v3.15.0] - 2026-02-05

#### 儲存庫重大重組：以章節為基礎的資料夾名稱
**此版本將文件重組至專用章節資料夾，讓導覽更清晰。**

#### 資料夾重新命名
舊資料夾已由以章節編號命名的資料夾取代：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新增：`docs/chapter-05-multi-agent/`

#### 檔案遷移
| 檔案 | 從 | 至 |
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
| 所有 pre-deployment 檔案 | pre-deployment/ | chapter-06-pre-deployment/ |
| 所有 troubleshooting 檔案 | troubleshooting/ | chapter-07-troubleshooting/ |

#### 新增
- **📚 章節 README 檔案**：在每個章節資料夾中建立 README.md，包含：
  - 學習目標和所需時間
  - 附有描述的課程表格
  - 快速入門命令
  - 前往其他章節的導覽

#### 已變更
- **🔗 更新所有內部連結**：已更新所有文件檔案中的 78 條以上路徑
- **🗺️ 主 README.md**：已更新課程地圖，採用新的章節架構
- **📝 examples/README.md**：已更新指向章節資料夾的交叉參考

#### 已移除
- 舊資料夾架構（getting-started/、microsoft-foundry/、deployment/、pre-deployment/、troubleshooting/、ai-foundry/）

---

### [v3.14.0] - 2026-02-05

#### 儲存庫重組：章節導覽
**此版本新增章節導覽 README 檔案（已由 v3.15.0 取代）。**

---

### [v3.13.0] - 2026-02-05

#### 全新 AI 代理程式指南
**此版本新增全面指南，介紹如何使用 Azure Developer CLI 部署 AI 代理程式。**

#### 新增
- **🤖 docs/microsoft-foundry/agents.md**：完整指南，涵蓋：
  - AI 代理程式的定義及其與聊天機械人的分別
  - 三個快速入門代理程式範本（Foundry Agents、Prompty、RAG）
  - 代理程式架構模式（單一代理程式、RAG、多代理程式）
  - 工具的設定與自訂
  - 監視和指標追蹤
  - 成本考量和最佳化
  - 常見疑難排解情況
  - 三個附有成功準則的實作練習

#### 內容結構
- <strong>簡介</strong>：適合初學者的代理程式概念
- <strong>快速入門</strong>：使用 `azd init --template get-started-with-ai-agents` 部署代理程式
- <strong>架構模式</strong>：代理程式模式的視覺圖表
- <strong>設定</strong>：工具設定和環境變數
- <strong>監視</strong>：Application Insights 整合
- <strong>練習</strong>：循序漸進的實作學習（每個練習需時 20-45 分鐘）

---

### [v3.12.0] - 2026-02-05

#### DevContainer 環境更新
**此版本更新開發容器設定，加入現代化工具和更合適的預設值，改善 AZD 學習體驗。**

#### 已變更
- **🐳 基礎映像**：已從 `python:3.12-bullseye` 更新為 `python:3.12-bookworm`（最新 Debian 穩定版本）
- **📛 容器名稱**：為求清晰，已從「Python 3」重新命名為「AZD for Beginners」

#### 新增
- **🔧 新增 Dev Container 功能**：
  - `azure-cli`，已啟用 Bicep 支援
  - `node:20`（AZD 範本所用的 LTS 版本）
  - `github-cli`，用於管理範本
  - `docker-in-docker`，用於部署容器應用程式

- **🔌 連接埠轉送**：預先設定常用開發連接埠：
  - 8000（MkDocs 預覽）
  - 3000（網頁應用程式）
  - 5000（Python Flask）
  - 8080（API）

- **🧩 新增 VS Code 擴充功能**：
  - `ms-python.vscode-pylance` - 增強 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions 支援
  - `ms-azuretools.vscode-docker` - Docker 支援
  - `ms-azuretools.vscode-bicep` - Bicep 語言支援
  - `ms-azure-devtools.azure-resource-groups` - Azure 資源管理
  - `yzhang.markdown-all-in-one` - Markdown 編輯
  - `DavidAnson.vscode-markdownlint` - Markdown 檢查
  - `bierner.markdown-mermaid` - Mermaid 圖表支援
  - `redhat.vscode-yaml` - YAML 支援（適用於 azure.yaml）
  - `eamodio.gitlens` - Git 視覺化
  - `mhutchie.git-graph` - Git 歷程記錄

- **⚙️ VS Code 設定**：新增 Python 解譯器、儲存時格式化和修剪空白字元的預設設定

- **📦 已更新 requirements-dev.txt**：
  - 新增 MkDocs minify 外掛程式
  - 新增 pre-commit，以確保程式碼品質
  - 新增 Azure SDK 套件（azure-identity、azure-mgmt-resource）

#### 已修正
- <strong>建立後命令</strong>：現在會在容器啟動時驗證 AZD 和 Azure CLI 是否已安裝

---

### [v3.11.0] - 2026-02-05

#### 全面改進 README，讓初學者更易上手
**此版本大幅改進 README.md，讓初學者更容易閱讀，並為 AI 開發人員加入重要資源。**

#### 新增
- **🆚 Azure CLI 與 AZD 比較**：清晰說明何時使用各工具，並附實用範例
- **🌟 Awesome AZD 連結**：直達社群範本庫和貢獻資源：
  - [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) - 200 多個可直接部署的範本
  - [提交範本](https://github.com/Azure/awesome-azd/issues) - 社群貢獻
- **🎯 快速入門指南**：簡化為 3 個步驟的入門章節（安裝 → 登入 → 部署）
- **📊 按經驗程度分類的導覽表**：清晰指引開發人員根據經驗程度從何處開始

#### 已變更
- **README 結構**：重新整理內容，以循序漸進地呈現資訊，優先展示重要內容
- <strong>簡介一節</strong>：重新撰寫內容，向完全沒有經驗的初學者說明「`azd up` 的妙用」
- <strong>移除重複內容</strong>：刪除重複的疑難排解一節
- <strong>疑難排解命令</strong>：已修正 `azd logs` 引用，改用有效的 `azd monitor --logs`

#### 已修正
- **🔐 驗證命令**：已將 `azd auth login` 和 `azd auth logout` 加入 cheat-sheet.md
- <strong>無效命令引用</strong>：已從 README 疑難排解章節移除剩餘的 `azd logs`

#### 備註
- <strong>範圍</strong>：變更已套用至主 README.md 和 resources/cheat-sheet.md
- <strong>目標讀者</strong>：改進內容特別針對剛接觸 AZD 的開發人員

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 命令準確性更新
**此版本修正了文件中不存在的 AZD 命令，確保所有程式碼範例均使用有效的 Azure Developer CLI 語法。**

#### 已修正
- **🔧 已移除不存在的 AZD 命令**：全面審查並修正無效命令：
  - `azd logs`（不存在）→ 已替換為 `azd monitor --logs` 或 Azure CLI 替代方案
  - `azd service` 子命令（不存在）→ 已替換為 `azd show` 和 Azure CLI
  - `azd infra import/export/validate`（不存在）→ 已移除或替換為有效的替代方案
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 旗標（不存在）→ 已移除
  - `azd provision --what-if/--rollback` 旗標（不存在）→ 已更新為使用 `--preview`
  - `azd config validate`（不存在）→ 已替換為 `azd config list`
  - `azd info`、`azd history`、`azd metrics`（不存在）→ 已移除

- **📚 已更新命令修正的檔案**：
  - `resources/cheat-sheet.md`：全面更新命令參考
  - `docs/deployment/deployment-guide.md`：修正回復和部署策略
  - `docs/troubleshooting/debugging.md`：修正日誌分析章節
  - `docs/troubleshooting/common-issues.md`：更新疑難排解命令
  - `docs/troubleshooting/ai-troubleshooting.md`：修正 AZD 偵錯章節
  - `docs/getting-started/azd-basics.md`：修正監視命令
  - `docs/getting-started/first-project.md`：更新監視和偵錯範例
  - `docs/getting-started/installation.md`：修正說明和版本範例
  - `docs/pre-deployment/application-insights.md`：修正日誌檢視命令
  - `docs/pre-deployment/coordination-patterns.md`：修正代理程式偵錯命令

- **📝 版本參考已更新**：
  - `docs/getting-started/installation.md`：將硬編碼的 `1.5.0` 版本改為通用的 `1.x.x`，並加入指向版本發佈頁面的連結

#### 已變更
- <strong>回復策略</strong>：已更新文件，改用 Git 回復（AZD 沒有原生回復功能）
- <strong>日誌檢視</strong>：已將 `azd logs` 引用替換為 `azd monitor --logs`、`azd monitor --live` 和 Azure CLI 命令
- <strong>效能章節</strong>：已移除不存在的平行／增量部署旗標，並提供有效的替代方案

#### 技術詳情
- **有效的 AZD 命令**：`init`、`up`、`auth`、`deploy`、`down`、`provision`、`publish`、`completion`、`config`、`env`、`show`、`version`、`monitor`
- **有效的 azd monitor 旗標**：`--live`、`--logs`、`--overview`
- <strong>已移除的功能</strong>：`azd logs`、`azd service`、`azd infra import/export/validate`、`azd history`、`azd metrics`、`azd info`、`azd config validate`

#### 備註
- <strong>驗證</strong>：已根據 Azure Developer CLI v1.23.x 驗證命令

---

### [v3.9.0] - 2026-02-05

#### 工作坊完成及文件品質更新
**此版本完成互動式工作坊模組、修正所有失效的文件連結，並提升使用 Microsoft AZD 的 AI 開發人員整體內容品質。**

#### 已新增
- **📝 CONTRIBUTING.md**：新增貢獻指南文件，內容包括：
  - 清晰說明如何回報問題及提出變更
  - 新內容的文件標準
  - 程式碼範例指南及提交訊息慣例
  - 社群參與資訊

#### 已完成
- **🎯 工作坊模組 7（總結）**：已完整完成總結模組，內容包括：
  - 全面總結工作坊成果
  - 涵蓋 AZD、範本和 Microsoft Foundry 的核心概念掌握情況章節
  - 延續學習旅程的建議
  - 附有難度評級的工作坊挑戰練習
  - 社群意見回饋和支援連結

- **📚 工作坊模組 3（解構）**：已更新學習目標，內容包括：
  - 啟用含 MCP 伺服器的 GitHub Copilot 指引
  - AZD 範本資料夾結構說明
  - 基礎架構即程式碼（Bicep）組織模式
  - 實作實驗室指示

- **🔧 工作坊模組 6（拆除）**：已完成，內容包括：
  - 資源清理和成本管理目標
  - 使用 `azd down` 安全取消佈建基礎架構
  - 復原軟刪除認知服務的指引
  - GitHub Copilot 和 Azure 入口網站的額外探索提示

#### 已修正
- **🔗 失效連結修正**：已修復 15 個以上的失效文件內部連結：
  - `docs/ai-foundry/ai-model-deployment.md`：已修正指向 microsoft-foundry-integration.md 的路徑
  - `docs/troubleshooting/ai-troubleshooting.md`：已修正 ai-model-deployment.md 和 production-ai-practices.md 的路徑
  - `docs/getting-started/first-project.md`：已將不存在的 cicd-integration.md 替換為 deployment-guide.md
  - `examples/retail-scenario.md`：已修正常見問題和疑難排解指南的路徑
  - `examples/container-app/microservices/README.md`：已修正課程首頁和部署指南的路徑
  - `resources/faq.md` 和 `resources/glossary.md`：已更新 AI 章節引用
  - `course-outline.md`：已修正講師指南和 AI 工作坊實驗室引用

- **📅 工作坊狀態橫幅**：已從「建設中」更新為工作坊進行中狀態，並標示 2026 年 2 月日期

- **🔗 工作坊導覽**：已修正工作坊 README.md 中失效的導覽連結，這些連結原本指向不存在的 lab-1-azd-basics 資料夾

#### 已變更
- <strong>工作坊介紹</strong>：已移除「建設中」警告，工作坊現已完成並可供使用
- <strong>導覽一致性</strong>：確保所有工作坊模組均有適當的模組間導覽
- <strong>學習路徑引用</strong>：已更新章節交互參照，改用正確的 microsoft-foundry 路徑

#### 已驗證
- ✅ 所有英文 Markdown 檔案均有有效的內部連結
- ✅ 工作坊模組 0-7 均已完成並附有學習目標
- ✅ 章節與模組之間的導覽運作正常
- ✅ 內容適合使用 Microsoft AZD 的 AI 開發人員
- ✅ 全程維持適合初學者的語言和結構
- ✅ CONTRIBUTING.md 為社群貢獻者提供清晰指引

#### 技術實作
- <strong>連結驗證</strong>：已使用自動化 PowerShell 指令碼驗證所有 .md 內部連結
- <strong>內容審查</strong>：已手動檢查工作坊完整性及是否適合初學者
- <strong>導覽系統</strong>：已套用一致的章節及模組導覽模式

#### 備註
- <strong>範圍</strong>：變更僅套用至英文文件
- <strong>翻譯</strong>：此版本未更新翻譯資料夾（自動翻譯稍後會同步）
- <strong>工作坊時長</strong>：完整工作坊現提供 3-4 小時的實作學習

---

### [v3.8.0] - 2025-11-19

#### 進階文件：監視、安全性及多代理程式模式
**此版本新增全面且達 A 級的課程，涵蓋 Application Insights 整合、驗證模式，以及用於正式環境部署的多代理程式協調。**

#### 已新增
- **📊 Application Insights 整合課程**：位於 `docs/pre-deployment/application-insights.md`：
  - 以 AZD 為核心的部署，並自動佈建
  - Application Insights + Log Analytics 的完整 Bicep 範本
  - 使用自訂遙測的可運作 Python 應用程式（1,200 行以上）
  - AI/LLM 監視模式（Microsoft Foundry Models 權杖／成本追蹤）
  - 6 個 Mermaid 圖表（架構、分散式追蹤、遙測流程）
  - 3 個實作練習（警示、儀表板、AI 監視）
  - Kusto 查詢範例和成本最佳化策略
  - 即時度量串流和即時偵錯
  - 40-50 分鐘學習時間，並提供可用於正式環境的模式

- **🔐 驗證與安全性模式課程**：位於 `docs/getting-started/authsecurity.md`：
  - 3 種驗證模式（連接字串、Key Vault、受控識別）
  - 用於安全部署的完整 Bicep 基礎架構範本
  - 整合 Azure SDK 的 Node.js 應用程式程式碼
  - 3 個完整練習（啟用受控識別、使用者指派識別、Key Vault 輪替）
  - 安全性最佳做法和 RBAC 設定
  - 疑難排解指南和成本分析
  - 可用於正式環境的無密碼驗證模式

- **🤖 多代理程式協調模式課程**：位於 `docs/pre-deployment/coordination-patterns.md`：
  - 5 種協調模式（循序、平行、階層式、事件驅動、共識）
  - 完整的協調器服務實作（Python/Flask，1,500 行以上）
  - 3 種專用代理程式實作（研究、撰寫、編輯）
  - Service Bus 訊息佇列整合
  - 用於分散式系統的 Cosmos DB 狀態管理
  - 6 個顯示代理程式互動的 Mermaid 圖表
  - 3 個進階練習（逾時處理、重試邏輯、斷路器）
  - 成本明細（每月 $240-565）及最佳化策略
  - 整合 Application Insights 以進行監視

#### 已增強
- <strong>部署前章節</strong>：現已包含全面的監視和協調模式
- <strong>快速入門章節</strong>：已加入專業驗證模式
- <strong>正式環境就緒度</strong>：全面涵蓋從安全性到可觀測性的內容
- <strong>課程大綱</strong>：已更新，參照第 3 章和第 6 章的新課程

#### 已變更
- <strong>學習進程</strong>：更妥善地整合整個課程中的安全性和監視內容
- <strong>文件品質</strong>：新課程均維持一致的 A 級標準（95-97%）
- <strong>正式環境模式</strong>：全面涵蓋企業部署的端對端內容

#### 已改進
- <strong>開發人員體驗</strong>：提供從開發到正式環境監視的清晰路徑
- <strong>安全性標準</strong>：提供驗證和秘密管理的專業模式
- <strong>可觀測性</strong>：完整整合 Application Insights 與 AZD
- **AI 工作負載**：針對 Microsoft Foundry Models 和多代理程式系統提供專用監視

#### 已驗證
- ✅ 所有課程均包含完整可運作的程式碼（而非程式碼片段）
- ✅ 用於視覺化學習的 Mermaid 圖表（3 個課程合計 19 個）
- ✅ 附有驗證步驟的實作練習（共 9 個）
- ✅ 可透過 `azd up` 部署的正式環境就緒 Bicep 範本
- ✅ 成本分析和最佳化策略
- ✅ 疑難排解指南和最佳做法
- ✅ 附有驗證命令的知識檢查點

#### 文件評級結果
- **docs/pre-deployment/application-insights.md**：- 全面的監視指南
- **docs/getting-started/authsecurity.md**：- 專業安全性模式
- **docs/pre-deployment/coordination-patterns.md**：- 進階多代理程式架構
- <strong>整體新增內容</strong>：- 維持一致的高品質標準

#### 技術實作
- **Application Insights**：Log Analytics + 自訂遙測 + 分散式追蹤
- <strong>驗證</strong>：受控識別 + Key Vault + RBAC 模式
- <strong>多代理程式</strong>：Service Bus + Cosmos DB + Container Apps + 協調
- <strong>監視</strong>：即時度量 + Kusto 查詢 + 警示 + 儀表板
- <strong>成本管理</strong>：取樣策略、保留原則、預算控制

### [v3.7.0] - 2025-11-19

#### 文件品質改進及全新 Microsoft Foundry Models 範例
**此版本提升整個儲存庫的文件品質，並新增完整的 Microsoft Foundry Models 部署範例，包含 gpt-4.1 聊天介面。**

#### 已新增
- **🤖 Microsoft Foundry Models 聊天範例**：在 `examples/azure-openai-chat/` 中提供完整的 gpt-4.1 部署及可運作的實作：
  - 完整的 Microsoft Foundry Models 基礎架構（gpt-4.1 模型部署）
  - 附有對話記錄的 Python 命令列聊天介面
  - 整合 Key Vault，以安全儲存 API 金鑰
  - 權杖用量追蹤和成本估算
  - 速率限制和錯誤處理
  - 全面的 README，附有 35-45 分鐘部署指南
  - 11 個可用於正式環境的檔案（Bicep 範本、Python 應用程式、設定）
- **📚 文件練習**：已在設定指南中加入實作練習：
  - 練習 1：多環境設定（15 分鐘）
  - 練習 2：秘密管理實作（10 分鐘）
  - 清晰的成功準則和驗證步驟
- **✅ 部署驗證**：已在部署指南中加入驗證章節：
  - 健康狀態檢查程序
  - 成功準則檢查清單
  - 所有部署命令的預期輸出
  - 疑難排解快速參考

#### 已增強
- **examples/README.md**：已提升至 A 級品質（93%）：
  - 已將 azure-openai-chat 加入所有相關章節
  - 本機範例數量已從 3 個更新為 4 個
  - 已加入 AI 應用程式範例表格
  - 已整合至中級使用者快速入門
  - 已加入 Microsoft Foundry 範本章節
  - 已更新比較矩陣和技術探索章節
- <strong>文件質素</strong>: 由 B+（87%）提升 (87%) 至 A- (92%) ，涵蓋整個文件資料夾：
  - 為重要指令範例加入預期輸出
  - 為配置變更加上驗證步驟
  - 透過實用練習加強動手學習

#### 變更
- <strong>學習進程</strong>: 為中級學習者更好地整合 AI 範例
- <strong>文件結構</strong>: 提供更具可操作性且成果明確的練習
- <strong>驗證流程</strong>: 為主要工作流程加入明確的成功標準

#### 改進
- <strong>開發者體驗</strong>: Microsoft Foundry Models 部署現需 35–45 分鐘 (複雜替代方案需 60–90 分鐘)
- <strong>成本透明度</strong>: 清晰的成本估算 ($50-200/月) ，適用於 Microsoft Foundry Models 範例
- <strong>學習路徑</strong>: AI 開發者可透過 azure-openai-chat 清晰入門
- <strong>文件標準</strong>: 統一提供預期輸出和驗證步驟

#### 已驗證
- ✅ Microsoft Foundry Models 範例可完整運作，使用 `azd up`
- ✅ 全部 11 個實作檔案的語法均正確
- ✅ README 指示與實際部署體驗一致
- ✅ 已更新 8 處以上的文件連結
- ✅ 範例索引準確反映 4 個本機範例
- ✅ 表格中沒有重複的外部連結
- ✅ 所有導覽參照均正確

#### 技術實作
- **Microsoft Foundry Models 架構**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 支援 Managed Identity，機密儲存於 Key Vault
- <strong>監控</strong>: 整合 Application Insights
- <strong>成本管理</strong>: Token 追蹤及用量最佳化
- <strong>部署</strong>: 只需一條 `azd up` 指令即可完成設定

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署範例
**此版本引入使用 Azure Developer CLI 的完整容器應用程式部署範例，可用於正式環境 (AZD)，並提供完整文件及整合至學習路徑.**

#### 新增
- **🚀 Container App 範例**: 新增本機範例於 `examples/container-app/`:
  - [總覽指南](examples/container-app/README.md)：容器化部署、快速入門、正式環境及進階模式的完整概覽
  - [簡易 Flask API](../../examples/container-app/simple-flask-api)：適合初學者的 REST API，具備縮減至零、健康狀態探測、監控及疑難排解功能
  - [微服務架構](../../examples/container-app/microservices)：可用於正式環境的多服務部署 (API Gateway、Product、Order、User、Notification)、非同步訊息傳遞、Service Bus、Cosmos DB、Azure SQL、分散式追蹤、藍綠/金絲雀部署
- <strong>最佳實務</strong>: 容器化工作負載的安全性、監控、成本最佳化及 CI/CD 指引
- <strong>程式碼範例</strong>: 完整的 `azure.yaml`、Bicep 範本及多語言服務實作 (Python、Node.js、C#、Go)
- <strong>測試與疑難排解</strong>: 端到端測試情境、監控指令及疑難排解指引

#### 變更
- **README.md**: 已更新，在「Local Examples - Container Applications」下介紹並連結新的 Container App 範例
- **examples/README.md**: 已更新以突顯 Container App 範例、新增比較矩陣項目，並更新技術/架構參照
- <strong>課程大綱及學習指南</strong>: 已更新相關章節，參照新的 Container App 範例及部署模式

#### 已驗證
- ✅ 所有新範例均可使用 `azd up` 部署，並遵循最佳實務
- ✅ 文件交叉連結及導覽已更新
- ✅ 範例涵蓋初學者至進階情境，包括正式環境微服務

#### 備註
- <strong>範圍</strong>: 僅限英文文件及範例
- <strong>後續步驟</strong>: 在未來版本中加入更多進階容器模式及 CI/CD 自動化

### [v3.5.0] - 2025-11-19

#### 產品品牌重塑：Microsoft Foundry
**此版本在所有英文文件中全面將產品名稱由「Microsoft Foundry」改為「Microsoft Foundry」，以反映 Microsoft 的正式品牌重塑.**

#### 變更
- **🔄 產品名稱更新**: 全面將品牌由「Microsoft Foundry」改為「Microsoft Foundry」
  - 已更新英文文件中所有相關參照，位於 `docs/` 資料夾
  - 重新命名資料夾： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 重新命名檔案： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 總計：已更新 7 個文件檔案中的 23 處內容參照

- **📁 資料夾結構變更**:
  - `docs/ai-foundry/` 重新命名為 `docs/microsoft-foundry/`
  - 所有交叉參照均已更新，以反映新的資料夾結構
  - 已驗證所有文件中的導覽連結

- **📄 檔案重新命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 所有內部連結均已更新，指向新檔案名稱

#### 已更新的檔案
- <strong>章節文件</strong> (7 個檔案):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新 3 個導覽連結
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 更新 4 處產品名稱參照
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 已使用 Microsoft Foundry (來自先前的更新)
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
- ✅ 所有導覽連結在新資料夾結構下均可運作
- ✅ 檔案及資料夾已成功重新命名
- ✅ 章節之間的交叉參照已驗證

#### 備註
- <strong>範圍</strong>: 變更僅適用於 `docs/` 資料夾中的英文文件
- <strong>翻譯</strong>: 翻譯資料夾 (`translations/`) 未在此版本中更新
- <strong>工作坊</strong>: 工作坊教材 (`workshop/`) 未在此版本中更新
- <strong>範例</strong>: 範例檔案可能仍使用舊名稱 (將於未來更新中處理)
- <strong>外部連結</strong>: 外部 URL 及 GitHub 儲存庫參照維持不變

#### 貢獻者遷移指南
如果你的本機分支或文件參照舊結構：
1. 更新資料夾參照： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新檔案參照： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替換產品名稱：「Microsoft Foundry」→「Microsoft Foundry」
4. 驗證所有內部文件連結仍可運作

---

### [v3.4.0] - 2025-10-24

#### 基礎設施預覽及驗證增強
**此版本全面支援新的 Azure Developer CLI 預覽功能，並改善工作坊用戶體驗.**

#### 新增
- **🧪 azd provision --preview 功能文件**: 全面介紹新的基礎設施預覽功能
  - 速查表中的指令參考及使用範例
  - 在佈建指南中詳細整合使用情境及優點
  - 整合部署前檢查，令部署驗證更安全
  - 更新入門指南，加入安全優先的部署實務
- **🚧 工作坊狀態橫幅**: 專業的 HTML 橫幅，顯示工作坊開發狀態
  - 漸層設計配合施工標示，清晰向用戶傳達狀態
  - 顯示最後更新時間，提高透明度
  - 適用於各類裝置的流動裝置響應式設計

#### 增強
- <strong>基礎設施安全</strong>: 在部署文件中全面整合預覽功能
- <strong>部署前驗證</strong>: 自動化指令碼現已包含基礎設施預覽測試
- <strong>開發者工作流程</strong>: 更新指令順序，將預覽列為最佳實務
- <strong>工作坊體驗</strong>: 清晰說明內容開發狀態，讓用戶了解預期

#### 變更
- <strong>部署最佳實務</strong>: 現建議採用預覽優先的工作流程
- <strong>文件流程</strong>: 將基礎設施驗證提前至學習流程較早階段
- <strong>工作坊呈現</strong>: 以專業方式傳達狀態，並提供清晰的開發時間表

#### 改進
- <strong>安全優先方式</strong>: 現在可在部署前驗證基礎設施變更
- <strong>團隊協作</strong>: 可分享預覽結果以供審核及批准
- <strong>成本意識</strong>: 在佈建前更清楚了解資源成本
- <strong>風險緩解</strong>: 透過事前驗證減少部署失敗

#### 技術實作
- <strong>多文件整合</strong>: 在 4 個主要檔案中記錄預覽功能
- <strong>指令模式</strong>: 整份文件使用一致的語法及範例
- <strong>最佳實務整合</strong>: 在驗證工作流程及指令碼中加入預覽
- <strong>視覺標示</strong>: 清晰標示新功能，方便發現

#### 工作坊基礎設施
- <strong>狀態溝通</strong>: 採用漸層樣式的專業 HTML 橫幅
- <strong>用戶體驗</strong>: 清晰的開發狀態可避免混淆
- <strong>專業呈現</strong>: 在說明預期的同時維持儲存庫的可信度
- <strong>時間透明度</strong>: 以 2025 年 10 月的最後更新時間標示責任

### [v3.3.0] - 2025-09-24

#### 增強工作坊教材及互動學習體驗
**此版本引入完整的工作坊教材，包括瀏覽器互動指南及結構化學習路徑.**

#### 新增
- **🎥 互動式工作坊指南**: 透過瀏覽器參與工作坊，並支援 MkDocs 預覽
- **📝 結構化工作坊指引**: 由探索到自訂的 7 步引導式學習路徑
  - 0-Introduction：工作坊概覽及設定
  - 1-Select-AI-Template：範本探索及選擇流程
  - 2-Validate-AI-Template：部署及驗證程序
  - 3-Deconstruct-AI-Template：了解範本架構
  - 4-Configure-AI-Template：配置及自訂
  - 5-Customize-AI-Template：進階修改及迭代
  - 6-Teardown-Infrastructure：清理及資源管理
  - 7-Wrap-up：總結及後續步驟
- **🛠️ 工作坊工具**: 採用 Material 主題的 MkDocs 配置，提升學習體驗
- **🎯 動手實作學習路徑**: 三步方法 (探索 → 部署 → 自訂)
- **📱 GitHub Codespaces 整合**: 無縫設定開發環境

#### 增強
- **AI 工作坊實驗**: 擴充為完整的 2–3 小時結構化學習體驗
- <strong>工作坊文件</strong>: 專業呈現，配備導覽及視覺輔助
- <strong>學習進程</strong>: 由範本選擇至正式環境部署，提供清晰的逐步指引
- <strong>開發者體驗</strong>: 整合工具，簡化開發工作流程

#### 改進
- <strong>易用性</strong>: 瀏覽器介面具備搜尋、複製及主題切換功能
- <strong>自主學習</strong>: 靈活的工作坊結構，配合不同學習速度
- <strong>實際應用</strong>: 真實世界的 AI 範本部署情境
- <strong>社群整合</strong>: 整合 Discord，提供工作坊支援及協作

#### 工作坊功能
- <strong>內建搜尋</strong>: 快速搜尋關鍵字及課程
- <strong>複製程式碼區塊</strong>: 所有程式碼範例均可將游標移上以複製
- <strong>主題切換</strong>: 支援深色/淺色模式，滿足不同偏好
- <strong>視覺素材</strong>: 提供螢幕截圖及圖表，加深理解
- <strong>支援整合</strong>: 直接存取 Discord，獲得社群支援

### [v3.2.0] - 2025-09-17

#### 重大導覽重組及章節式學習系統
**此版本引入完整的章節式學習結構，並增強整個儲存庫的導覽.**

#### 新增
- **📚 章節式學習系統**: 將整個課程重組為 8 個循序漸進的學習章節
  - 第 1 章：基礎及快速入門 (⭐ - 30–45 分鐘)
  - 第 2 章：AI 優先開發 (⭐⭐ - 1–2 小時)
  - 第 3 章：配置及驗證 (⭐⭐ - 45–60 分鐘)
  - 第 4 章：基礎設施即程式碼及部署 (⭐⭐⭐ - 1–1.5 小時)
  - 第 5 章：多代理 AI 解決方案 (⭐⭐⭐⭐ - 2–3 小時)
  - 第 6 章：部署前驗證及規劃 (⭐⭐ - 1 小時)
  - 第 7 章：疑難排解及除錯 (⭐⭐ - 1–1.5 小時)
  - 第 8 章：正式環境及企業模式 (⭐⭐⭐⭐ - 2–3 小時)
- **📚 完整導覽系統**: 所有文件均使用一致的導覽頁首及頁尾
- **🎯 進度追蹤**: 課程完成清單及學習驗證系統
- **🗺️ 學習路徑指引**: 為不同經驗水平及目標提供清晰的入門點
- **🔗 交叉參照導覽**: 清晰連結相關章節及先決條件

#### 增強
- **README 結構**: 轉型為按章節組織的結構化學習平台
- <strong>文件導覽</strong>: 每頁現均包含章節背景及學習進度指引
- <strong>範本組織</strong>: 將範例及範本對應至適當的學習章節
- <strong>資源整合</strong>: 將速查表、常見問題及學習指南連結至相關章節
- <strong>工作坊整合</strong>: 將動手實驗對應至多個章節的學習目標

#### 變更
- <strong>學習進程</strong>：從線性文件轉為靈活的章節式學習
- <strong>配置位置</strong>：將配置指南重新安排為第 3 章，讓學習流程更順暢
- **AI 內容整合**：在整個學習過程中更好地整合 AI 專屬內容
- <strong>生產環境內容</strong>：將進階模式整合至第 8 章，供企業學員學習

#### 改進項目
- <strong>使用者體驗</strong>：清晰的導覽麵包屑和章節進度指示
- <strong>無障礙性</strong>：一致的導覽模式，讓課程更易瀏覽
- <strong>專業呈現</strong>：適合學術及企業培訓的大學式課程結構
- <strong>學習效率</strong>：透過改進組織方式，縮短尋找相關內容所需的時間

#### 技術實施
- <strong>導覽標題</strong>：在 40 多個文件檔案中標準化章節導覽
- <strong>頁尾導覽</strong>：一致的進度指引和章節完成指示
- <strong>交叉連結</strong>：全面的內部連結系統，連接相關概念
- <strong>章節對應</strong>：範本和範例均與學習目標清晰對應

#### 學習指南改進
- **📚 全面的學習目標**：重組學習指南，使其與 8 章系統一致
- **🎯 以章節為本的評估**：每章均包含特定學習目標和實踐練習
- **📋 進度追蹤**：每週學習時間表，附有可衡量的成果和完成檢查清單
- **❓ 評估問題**：每章均設有知識驗證問題，並附有專業成果
- **🛠️ 實踐練習**：透過真實部署情境和疑難排解活動進行實作
- **📊 技能進階**：從基本概念到企業模式的清晰進階路徑，着重職業發展
- **🎓 認證框架**：專業發展成果和社群認可系統
- **⏱️ 時間管理**：結構化的 10 週學習計劃，並驗證各個里程碑

### [v3.1.0] - 2025-09-17

#### 強化多代理程式 AI 解決方案
**此版本透過改進代理程式命名和強化文件，提升多代理程式零售解決方案。**

#### 變更
- <strong>多代理程式術語</strong>：在零售多代理程式解決方案中，將「Cora agent」替換為「Customer agent」，以便更清楚理解
- <strong>代理程式架構</strong>：更新所有文件、ARM 範本和程式碼範例，統一使用「Customer agent」命名
- <strong>配置範例</strong>：更新代理程式配置命名慣例，使其模式更現代化
- <strong>文件一致性</strong>：確保所有參照均使用專業且具描述性的代理程式名稱

#### 強化項目
- **ARM 範本套件**：更新 retail-multiagent-arm-template，加入 Customer agent 參照
- <strong>架構圖</strong>：更新 Mermaid 圖表中的代理程式命名
- <strong>程式碼範例</strong>：Python 類別和實作範例現已使用 CustomerAgent 命名
- <strong>環境變數</strong>：更新所有部署指令碼，使用 CUSTOMER_AGENT_NAME 慣例

#### 改進項目
- <strong>開發人員體驗</strong>：文件中的代理程式角色和職責更加清晰
- <strong>生產環境就緒度</strong>：更符合企業命名慣例
- <strong>學習材料</strong>：採用更直觀的代理程式命名，方便教學
- <strong>範本易用性</strong>：簡化對代理程式功能和部署模式的理解

#### 技術詳情
- 更新 Mermaid 架構圖，加入 CustomerAgent 參照
- 在 Python 範例中，將類別名稱 CoraAgent 替換為 CustomerAgent
- 修改 ARM 範本 JSON 配置，使用「customer」代理程式類型
- 將環境變數模式由 CORA_AGENT_* 更新為 CUSTOMER_AGENT_*
- 更新所有部署命令和容器配置

### [v3.0.0] - 2025-09-12

#### 主要變更 - 聚焦 AI 開發人員及整合 Microsoft Foundry
**此版本將此儲存庫轉型為全面的 AI 學習資源，並整合 Microsoft Foundry。**

#### 新增
- **🤖 AI 優先學習路徑**：全面重組，優先照顧 AI 開發人員和工程師的需要
- **Microsoft Foundry 整合指南**：提供全面文件，說明如何將 AZD 連接至 Microsoft Foundry 服務
- **AI 模型部署模式**：詳細指南，涵蓋模型選擇、配置和生產環境部署策略
- **AI 工作坊實驗室**：2-3 小時的實作工作坊，教你將 AI 應用程式轉換為可透過 AZD 部署的解決方案
- **生產環境 AI 最佳做法**：適用於擴展、監控和保護 AI 工作負載的企業級模式
- **AI 專屬疑難排解指南**：針對 Microsoft Foundry Models、Cognitive Services 和 AI 部署問題提供全面疑難排解指引
- **AI 範本庫**：精選 Microsoft Foundry 範本，並附有複雜程度評級
- <strong>工作坊材料</strong>：完整工作坊結構，附有實作實驗室和參考資料

#### 強化項目
- **README 結構**：聚焦 AI 開發人員，並納入 Microsoft Foundry Discord 中 45% 的社群興趣數據
- <strong>學習路徑</strong>：除了學生和 DevOps 工程師的傳統學習路徑外，另設 AI 開發人員專屬學習歷程
- <strong>範本推薦</strong>：精選 AI 範本，包括 azure-search-openai-demo、contoso-chat 和 openai-chat-app-quickstart
- <strong>社群整合</strong>：強化 Discord 社群支援，新增 AI 專屬頻道和討論

#### 安全性及生產環境焦點
- <strong>受控識別模式</strong>：AI 專屬驗證和安全配置
- <strong>成本最佳化</strong>：AI 工作負載的 Token 用量追蹤和預算控制
- <strong>多區域部署</strong>：全球部署 AI 應用程式的策略
- <strong>效能監控</strong>：AI 專屬指標和 Application Insights 整合

#### 文件品質
- <strong>線性課程結構</strong>：從初學者到進階 AI 部署模式的循序漸進學習路徑
- **已驗證的 URL**：已核實所有外部儲存庫連結，確保可存取
- <strong>完整參考資料</strong>：已驗證所有內部文件連結，確保其功能正常
- <strong>已做好生產環境部署準備</strong>：企業部署模式附有真實案例

### [v2.0.0] - 2025-09-09

#### 主要變更 - 儲存庫重組及專業化提升
**此版本對儲存庫結構和內容呈現方式進行了重大改革。**

#### 新增
- <strong>結構化學習框架</strong>：所有文件頁面現均包含「簡介」、「學習目標」和「學習成果」章節
- <strong>導覽系統</strong>：在所有文件中新增上一課／下一課連結，循序引導學習進度
- <strong>學習指南</strong>：全面的 study-guide.md，包含學習目標、實習練習和評估材料
- <strong>專業呈現</strong>：移除所有表情符號圖示，提升無障礙性和專業外觀
- <strong>強化內容結構</strong>：改進學習材料的組織方式和連貫性

#### 變更
- <strong>文件格式</strong>：以一致的學習導向結構標準化所有文件
- <strong>導覽流程</strong>：為所有學習材料實施合理的循序漸進安排
- <strong>內容呈現</strong>：移除裝飾元素，採用清晰、專業的格式
- <strong>連結結構</strong>：更新所有內部連結，以支援新的導覽系統

#### 改進項目
- <strong>無障礙性</strong>：移除對表情符號的依賴，以提升螢幕閱讀器相容性
- <strong>專業外觀</strong>：簡潔的學術風格呈現方式，適合企業學習
- <strong>學習體驗</strong>：採用結構化方式，為每堂課清晰列出目標和成果
- <strong>內容組織</strong>：改善邏輯流程及相關主題之間的連結

### [v1.0.0] - 2025-09-09

#### 初始版本 - 全面的 AZD 學習儲存庫

#### 新增
- <strong>核心文件結構</strong>
  - 完整的入門指南系列
  - 全面的部署和佈建文件
  - 詳細的疑難排解資源和偵錯指南
  - 部署前驗證工具和程序

- <strong>入門模組</strong>
  - AZD 基礎知識：核心概念和術語
  - 安裝指南：特定平台的設定指示
  - 配置指南：環境設定和驗證
  - 第一個專案教學課程：循序漸進的實作學習

- <strong>部署和佈建模組</strong>
  - 部署指南：完整工作流程文件
  - 佈建指南：使用 Bicep 的基礎設施即程式碼
  - 生產環境部署的最佳做法
  - 多服務架構模式

- <strong>部署前驗證模組</strong>
  - 容量規劃：驗證 Azure 資源是否可用
  - SKU 選擇：全面的服務層級指引
  - 部署前檢查：自動化驗證指令碼（PowerShell 和 Bash）
  - 成本估算和預算規劃工具

- <strong>疑難排解模組</strong>
  - 常見問題：經常遇到的問題及解決方案
  - 偵錯指南：系統化疑難排解方法
  - 進階診斷技術和工具
  - 效能監控和最佳化

- <strong>資源和參考資料</strong>
  - 命令速查表：基本命令的快速參考
  - 詞彙表：全面的術語和縮寫定義
  - 常見問題：常見問題的詳細解答
  - 外部資源連結和社群聯繫方式

- <strong>範例和範本</strong>
  - 簡單網頁應用程式範例
  - 靜態網站部署範本
  - 容器應用程式配置
  - 資料庫整合模式
  - 微服務架構範例
  - 無伺服器函式實作

#### 功能
- <strong>多平台支援</strong>：適用於 Windows、macOS 和 Linux 的安裝和配置指南
- <strong>多種技能水平</strong>：內容適合從學生到專業開發人員的不同程度
- <strong>注重實踐</strong>：實作範例和真實情境
- <strong>全面涵蓋</strong>：從基本概念到進階企業模式
- <strong>安全優先方針</strong>：貫徹整個內容的安全最佳做法
- <strong>成本最佳化</strong>：提供具成本效益的部署和資源管理指引

#### 文件品質
- <strong>詳細程式碼範例</strong>：實用且經過測試的程式碼範例
- <strong>循序漸進的指示</strong>：清晰、可執行的指引
- <strong>全面的錯誤處理</strong>：針對常見問題提供疑難排解指引
- <strong>整合最佳做法</strong>：業界標準和建議
- <strong>版本相容性</strong>：與最新 Azure 服務和 azd 功能保持同步

## 計劃中的未來改進

### 版本 3.1.0（計劃中）
#### 擴展 AI 平台
- <strong>多模型支援</strong>：整合 Hugging Face、Azure Machine Learning 和自訂模型的模式
- **AI 代理程式架構**：適用於 LangChain、Semantic Kernel 和 AutoGen 部署的範本
- **進階 RAG 模式**：Azure AI Search 以外的向量資料庫選項（Pinecone、Weaviate 等）
- **AI 可觀測性**：強化模型效能、Token 用量和回應品質的監控

#### 開發人員體驗
- **VS Code 擴充功能**：整合 AZD + Microsoft Foundry 開發體驗
- **GitHub Copilot 整合**：透過 AI 輔助產生 AZD 範本
- <strong>互動式教學課程</strong>：針對 AI 情境提供實作編碼練習，並自動驗證
- <strong>影片內容</strong>：為偏好視覺學習的學員提供 AI 部署補充影片教學

### 版本 4.0.0（計劃中）
#### 企業 AI 模式
- <strong>管治框架</strong>：AI 模型管治、合規性和稽核記錄
- **多租用戶 AI**：為多個客戶提供隔離 AI 服務的模式
- **邊緣 AI 部署**：與 Azure IoT Edge 和容器執行個體整合
- **混合雲 AI**：適用於 AI 工作負載的多雲和混合部署模式

#### 進階功能
- **AI 管線自動化**：與 Azure Machine Learning 管線整合 MLOps
- <strong>進階安全性</strong>：零信任模式、私人端點和進階威脅防護
- <strong>效能最佳化</strong>：適用於高輸送量 AI 應用程式的進階調校和擴展策略
- <strong>全球分發</strong>：適用於 AI 應用程式的內容傳遞和邊緣快取模式

### 版本 3.0.0（計劃中）- 已由目前版本取代
#### 擬議新增項目 - 現已於 v3.0.0 實施
- ✅ **AI 專屬內容**：全面整合 Microsoft Foundry（已完成）
- ✅ <strong>互動式教學課程</strong>：AI 實作工作坊實驗室（已完成）
- ✅ <strong>進階安全模組</strong>：AI 專屬安全模式（已完成）
- ✅ <strong>效能最佳化</strong>：AI 工作負載調校策略（已完成）

### 版本 2.1.0（計劃中）- 部分內容已於 v3.0.0 實施
#### 次要改進 - 部分項目已於目前版本完成
- ✅ <strong>更多範例</strong>：AI 專屬部署情境（已完成）
- ✅ <strong>擴充常見問題</strong>：AI 專屬問題和疑難排解（已完成）
- <strong>工具整合</strong>：強化 IDE 和編輯器整合指南
- ✅ <strong>擴展監控</strong>：AI 專屬監控和警示模式（已完成）

#### 仍計劃於未來版本推出
- <strong>適合流動裝置的文件</strong>：為流動學習提供響應式設計
- <strong>離線存取</strong>：可下載的文件套件
- **強化 IDE 整合**：適用於 AZD + AI 工作流程的 VS Code 擴充功能
- <strong>社群儀表板</strong>：即時社群指標和貢獻追蹤

## 為變更日誌作出貢獻

### 報告變更
為此儲存庫作出貢獻時，請確保變更日誌項目包括：

1. <strong>版本號碼</strong>：遵循語義化版本控制（major.minor.patch）
2. <strong>日期</strong>：以 YYYY-MM-DD 格式填寫發佈或更新日期
3. <strong>類別</strong>：新增、變更、棄用、移除、修正、安全性
4. <strong>清晰描述</strong>：簡潔描述變更內容
5. <strong>影響評估</strong>：說明變更對現有使用者的影響

### 變更類別

#### 新增
- 新功能、文件章節或功能
- 新範例、範本或學習資源
- 額外工具、指令碼或實用程式

#### 變更
- 修改現有功能或文件
- 改進清晰度或準確性的更新
- 重組內容或組織方式

#### 棄用
- 正逐步淘汰的功能或方法
- 計劃移除的文件章節
- 已有更佳替代方案的方法

#### 移除
- 不再相關的功能、文件或範例
- 過時資訊或已棄用的方法
- 重複或已整合的內容

#### 修正
- 修正文件或程式碼中的錯誤
- 解決已回報的問題或故障
- 提升準確性或功能的改進

#### 安全性
- 與安全相關的改進或修正
- 更新安全最佳做法
- 修正安全漏洞

### 語義化版本控制指引

#### 主版本（X.0.0）
- 需要使用者採取行動的重大變更
- 內容或組織架構的重大重整
- 改變基本方法或方法論的變更

#### 次要版本 (X.Y.0)
- 新功能或新增內容
- 維持向後相容性的增強功能
- 其他範例、工具或資源

#### 修補程式版本 (X.Y.Z)
- 錯誤修正及更正
- 現有內容的小幅改進
- 澄清及小幅增強

## 社群意見反饋及建議

我們積極鼓勵社群提供意見反饋，以改進此學習資源：

### 如何提供意見反饋
- **GitHub 問題**：回報問題或建議改進事項（歡迎提出 AI 相關問題）
- **Discord 討論**：分享想法，並與 Microsoft Foundry 社群交流
- **Pull Request**：直接協助改進內容，尤其是 AI 範本及指南
- **Microsoft Foundry Discord**：參與 #Azure 頻道的 AZD + AI 討論
- <strong>社群論壇</strong>：參與更廣泛的 Azure 開發人員討論

### 意見反饋類別
- **AI 內容準確性**：更正 AI 服務整合及部署資訊
- <strong>學習體驗</strong>：就改進 AI 開發人員學習流程提供建議
- **缺少的 AI 內容**：要求新增 AI 範本、模式或範例
- <strong>無障礙設計</strong>：為不同學習需求提供改進建議
- **AI 工具整合**：就更完善地整合 AI 開發工作流程提供建議
- **生產環境 AI 模式**：提出企業 AI 部署模式的需求

### 回應承諾
- <strong>問題回覆</strong>：在回報問題後 48 小時內回覆
- <strong>功能要求</strong>：在一星期內進行評估
- <strong>社群貢獻</strong>：在一星期內進行審核
- <strong>安全問題</strong>：列為即時優先事項並加快回應

## 維護時間表

### 定期更新
- <strong>每月檢視</strong>：核實內容準確性及連結
- <strong>每季更新</strong>：新增及改進主要內容
- <strong>每半年檢視</strong>：全面重整及增強內容
- <strong>年度發佈</strong>：發佈重大版本更新及顯著改進

### 監察及品質保證
- <strong>自動化測試</strong>：定期驗證程式碼範例及連結
- <strong>整合社群意見反饋</strong>：定期採納使用者建議
- <strong>技術更新</strong>：與最新 Azure 服務及 azd 發佈版本保持一致
- <strong>無障礙審核</strong>：定期檢視是否符合共融設計原則

## 版本支援政策

### 目前版本支援
- <strong>最新主要版本</strong>：提供全面支援及定期更新
- <strong>上一個主要版本</strong>：提供 12 個月的安全性更新及重大修正
- <strong>舊版</strong>：僅提供社群支援，不提供官方更新

### 移轉指南
發佈主要版本時，我們會提供：
- <strong>移轉指南</strong>：逐步轉換指引
- <strong>相容性備註</strong>：有關重大變更的詳細資料
- <strong>工具支援</strong>：協助移轉的指令碼或公用程式
- <strong>社群支援</strong>：專門解答移轉問題的論壇

---

<strong>導覽</strong>
- <strong>上一課</strong>：[學習指南](resources/study-guide.md)
- <strong>下一課</strong>：返回[主要 README](README.md)

<strong>保持最新資訊</strong>：關注此儲存庫，以接收有關新版本及學習材料重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->