# 變更紀錄 - AZD 初學者指南

## 簡介

本變更紀錄記錄 AZD 初學者指南儲存庫中所有重要變更、更新與改進。我們遵循語意化版本原則，並維護此紀錄，協助使用者瞭解各版本之間的變更。

## 學習目標

檢視此變更紀錄後，您將能夠：
- 掌握新功能與新增內容
- 瞭解現有文件的改進之處
- 追蹤錯誤修正與更正，確保內容準確
- 瞭解學習教材隨時間的演進

## 學習成果

檢視變更紀錄項目後，您將能夠：
- 找出可供學習的新內容與資源
- 瞭解哪些章節已更新或改進
- 根據最新教材規劃學習路徑
- 提供意見回饋與建議，協助未來改進

## 版本記錄

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 擴充功能 1.0 現已正式推出

此 `microsoft.foundry` 1.0 套件已 <strong>正式推出並全面供應</strong>, 如 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)所宣布。課程現在教授已正式推出的 GA 工作流程，而非即將推出的版本。開始使用 AZD **1.37.0 或更新版本** 和 `azd ext install microsoft.foundry`.

#### 本次課程更新內容
- 英文版指南將 GA 套件列為預設安裝路徑，並說明其七個可獨立設定版本的核心擴充功能。
- 一個 [代管代理程式操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 涵蓋上游 Python Agent Framework Responses API 範例、最新版 uv、Python 3.13 以上版本、新的/現有專案選取、模型重複使用，以及審查 `azure.yaml`.
- 本機到雲端的工作流程涵蓋 Agent Inspector 測試、由 Azure 支援的模型呼叫成本、遠端程式碼建置、已部署的呼叫、雲端追蹤、部署預覽、記錄檔與診斷。
- 另有獨立的評估指南，說明如何產生與檢視資料集/評分規準、設定具名評估、註冊資產，以及檢查結果。較舊的評估/最佳化指示僅供遷移歷程參考，並非目前版本基準。
- Foundry CI/CD 指南涵蓋執行器擴充功能安裝、已驗證的部署、評估資產/存取權，以及明確的品質閘門。
- 清除指南會區分新建與重複使用的 Foundry 專案。工作坊連結至獨立的 GA 練習，不會取代該練習專屬的測試。
- 課程導覽、學習目標、設定必要條件、速查表、常見問題集與學習指南皆反映 GA 工作流程。產生的翻譯不會手動編輯。

#### 審查範圍
- 內容依據 GA 公告、連結的 Microsoft Learn 指南與上游範例設定。未執行即時 Azure 佈建、部署、模型呼叫或評估。
- 套件 GA 不代表每項選用功能、獨立擴充功能或 SDK 都已 GA，也不代表範例已通過正式環境使用認證。

### [v3.24.0]- 2026-11-04

#### 修正
- 修復英文課程導覽、已移動頁面的路徑、缺少的錨點及過時的外部參照，包括第 2 章中指向正式環境 AI 指南的連結。
- 依據已發布的 AZD 1.37.2、agents 1.0.0-beta.23 與 evaluations 1.0.0-beta.2，檢查目前指南。記錄獨立的 `azd ai eval` 工作流程與最佳化設定遷移。
- 更正 CLI 不支援的旗標、驗證界線、明文環境變數/機密資訊指南、基礎結構更新、模型設定與可能造成破壞的復原範例。
- 依據目前的 AI Agents 範例更新工作坊內容，包括實際使用的 hooks、設定輸入、評估測試、紅隊測試入口與可觀測性。
- 更正範例實作說明，並修復相關的應用程式/基礎結構/設定問題。明確區分 Retail 架構教材與完整可運作的應用程式。
- 恢復 CodeQL 語言矩陣、為開發容器選用支援的 Node.js 24，並使設定驗證工具在版本指令失敗時回報錯誤。

#### 新增
- 僅限英文的離線連結/錨點檢查工具、迴歸測試，以及會以嚴格模式建置工作坊的文件工作流程。排除產生的翻譯與翻譯後的圖片。

#### 驗證範圍
- 原始碼、語法、設定、本機行為與網路連結檢查，無法證明 Azure 即時部署能力、配額、RBAC、區域模型供應情況、計費、安全性合規或正式環境就緒程度。
- 以下較早的項目僅為歷史紀錄，並非目前的指令或版本指示。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：版本時效性更新
**此版本重新依據 `azd` `1.27.1` (2026 年 7 月的最新穩定版本) 以及目前的預覽版 AI agent 擴充功能 `azure.ai.agents` `1.0.0-beta.5`驗證課程，並在 1.26.0、1.27.0 與 1.27.1 版本推出後，更新所有「已依據……驗證」標示.**

#### 變更
- **✅ 更新驗證基準** 從 `azd 1.25.6` (2026 年 6 月) 至 `azd 1.27.1` (2026 年 7 月) 涵蓋根目錄 README、所有章節 README、第 1 章開發容器課程 (包括固定版本範例)、第 4 章自訂範本課程、第 5 章多代理程式課程與工作坊文件
- **🤖 更新第 2 章基準** 從 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.27.1` 涵蓋 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`，並 `microsoft-foundry-integration.md`將驗證備註日期更新為 2026-07-13
- **🧩 升級 AI agent 擴充功能** 從 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 至目前的 `1.0.0-beta.5` 版本，更新第 2 章 README 與 `agents.md`
- **🧪 工作坊驗證範例的** (`azd version` 輸出) 更新為 `1.27.1`

#### azd 相關版本備註 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** 支援 Azure Functions 的 Flex Consumption 方案、依租用戶篩選訂用帳戶， `azd config sub-filter` 自含式擴充功能套件 (`azd x pack --bundle`)，以及 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 直接在/中建立 Model Azure AI Foundry 專案 `azure.yaml` (不使用 Bicep/不使用 Terraform 的 init)、App Service 的容器部署支援 (`host: appservice` + `language: docker`)、直接 `-s/--source` 用於 `azd extension` 命令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 用於 `azd extension install`從目錄中排除已棄用的模型/預設配額提示，以及多項錯誤修正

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

#### 初學者內容補強 #2：範本撰寫、開發容器、Pulumi、Azure DevOps、服務主體等
**此版本補足 azd-coverage 分析所發現的剩餘中階內容缺口：如何撰寫並發佈自己的範本、可重現的開發容器/Codespaces 環境、Pulumi 基礎結構提供者、Azure DevOps CI/CD 操作指南、服務主體驗證、主機選擇指南 (AKS/Spring Apps), `azd restore`/`azd package` 說明、hook 錯誤處理，以及團隊/共用環境的實務做法.**

#### 新增
- **🧱 第 4 章新課程** `docs/chapter-04-infrastructure/custom-templates.md` — 撰寫自己的 azd 範本：必要結構 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 欄位、使用 `uniqueString()` 資源權杖與 `azd-env-name` 標籤將基礎結構參數化、在本機測試 `azd init --template <local-path>`、發佈至 GitHub，並提交至 Awesome AZD 展示庫
- **📦 第 1 章新課程** `docs/chapter-01-foundation/dev-containers.md` — 使用 Dev Containers 與 GitHub Codespaces 建立可重現的 azd 環境：最小化 `.devcontainer/devcontainer.json` 使用官方 `ghcr.io/azure/azure-dev/azd` 功能、語言專屬功能、 `docker-in-docker` 適用於容器主機的 `azd auth login --use-device-code` 遠端登入
- **🧩 使用 azd 搭配 Pulumi** 中的章節 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`、Pulumi 資料夾配置、對應至 azd 環境的堆疊、必要輸出/標記，以及相同的 `azd up` / `azd down` 工作流程
- **🎯 主機選擇指南** 位於 `docs/chapter-04-infrastructure/provisioning.md` — 初學者也易於理解的比較，涵蓋 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`，以及 `springapp`，並說明何時選擇 AKS 或 Azure Spring Apps
- **🛠️ Azure DevOps CI/CD 操作指南** 位於 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`、使用工作負載識別同盟的服務連線 (OIDC)、產生的 `azure-dev.yml`，以及變數群組設定
- **🔑 服務主體 (模式 4)** 新增至 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`、非互動式 `azd auth login` 使用用戶端密碼或同盟/OIDC 認證、使用時機與安全的認證儲存方式
- **🪝 Hook 錯誤處理** 位於 `docs/chapter-04-infrastructure/deployment-guide.md` 的子章節，說明結束代碼與 `set -e`, `continueOnError`、使用 `azd hooks run`單獨測試 hooks、依作業系統區分的 shell，以及 `--debug`
- **👥 團隊 / 共用環境** 位於 `docs/chapter-03-configuration/configuration.md` 中的內容 `.azure/`、應加入 gitignore 的內容、每位開發人員各自的環境、 `azd env list`/`select`，以及在 CI 中提供環境值/CD
- **🧰 `azd restore` 和擴充 `azd package`** 中的說明 `resources/cheat-sheet.md` — 還原相依套件並建置可部署的成品，但不進行部署

#### 變更
- **🧭 第 4 章課程表** 已更新，納入新的「撰寫自己的範本」課程 (第 3 課)
- **🧭 第 1 章課程表** 已更新，納入新的「開發容器與 Codespaces」課程 (第 5 課)；導覽頁尾已串接 `bring-your-own-app.md` 與 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初學者內容補強：動手操作多代理程式課程、「使用自己的應用程式」、Terraform 與 CI/CD 操作指南
**此版本新增兩個動手操作課程，補足完整初學者指南中的最大缺口 (包括可部署的多代理程式操作指南，以及將 azd 加入現有應用程式)，另新增初學者適用的 hooks 入門、Terraform 搭配 azd 章節、逐步操作的 GitHub Actions 管線指南、新預覽版擴充功能說明，以及明確的部署驗證檢查清單.**

#### 新增
- **🤝 第 5 章新課程** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 完整的動手操作課程，示範如何部署雙代理程式 (協調器 + 專家代理程式) 並使用實際範本 (`contoso-creative-writer`)，涵蓋何時使用多代理程式、 `azd up` 工作流程、瞭解已部署的資源、跨代理程式追蹤、自訂與清除
- **📦 第 1 章新課程** `docs/chapter-01-foundation/bring-your-own-app.md` — 如何使用 `azd init` (「在目前目錄中使用程式碼」)將 azd 加入現有專案、瞭解 `azure.yaml` 與 `infra/`, `azd infra generate`、偵測主機，以及使用 `azd up`
- **🌐 Terraform 搭配 azd** 章節新增至 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` 資料夾配置、必要 `AZURE_*` 輸出與 `azd-env-name` 標記，以及相同的 `azd up` / `azd down` 工作流程 (補足先前宣稱支援 Terraform，卻只展示 Bicep 的內容缺口)
- **⚙GitHub Actions 逐步操作指南** 於 `docs/chapter-08-production/production-ai-practices.md` — 從 GitHub 儲存庫到自動化部署： `azd pipeline config`、OIDC 聯合憑證 (不儲存秘密)，產生的 `azure-dev.yml`，以及秘密與變數的使用指引
- **🪝 新手「剛接觸 hooks？」入門介紹** 於 `docs/chapter-04-infrastructure/deployment-guide.md` — 說明 hook 是什麼、列出 hook 階段表、介紹第一個最精簡的 hook，以及如何手動執行 hooks，並使用 `azd hooks run`
- **✅ "「確認部署」檢查清單** 新增至 `docs/chapter-01-foundation/first-project.md` 第 5 步 — 冒煙測試、健康狀態端點檢查，以及明確的成功條件
- **🧩 新 preview 擴充功能說明** `azure.ai.skills` 和 `azure.ai.connections` (它們是什麼，以及何時適合使用) 於 `docs/chapter-08-production/production-ai-practices.md`

#### 變更
- **🧭 第 5 章課程表** 已修正： `multi-agent-basics.md` 現在是第 1 課 (唯一一堂完整的實作課程)，並如實標示第 2 課位於第 6 章，而 Retail 情境是架構藍圖，不是可用單一命令執行的範本
- **🧭 第 1 章課程表** 現在已納入新的「自備應用程式」課程 (第 4 課)
- **🔗 導覽頁尾** 已更新： `first-project.md` 現在會連結至 `bring-your-own-app.md`

#### 已修正
- **🧱 補上「有提及但缺少內容」的 Terraform 缺口** — 課程先前提到了 Terraform 支援，卻沒有實際說明
- **🔀 修正容易誤導的第 5 章交叉連結** 這些連結原先讓人以為已有完整的多代理程式實作，但實際上只有架構藍圖

#### 更新的檔案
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
**此版本重新依據 `azd` `1.25.6` (2026 年 6 月) 以及 `azure.ai.agents` `0.1.40-preview` 擴充功能重新驗證課程，並將 AI 指引從「建置代理程式範本」擴展至完整的代理程式生命週期 (測試 → 評估 → 最佳化 → 檢查 → 刪除)，介紹新的 `azure.ai.skills` 和 `azure.ai.connections` preview 擴充功能，並說明產品品牌從「.NET Aspire」更名為「Aspire」.**

#### 新增
- **🔁 完整的代理程式生命週期說明** 供文件中的初學者和 AI 工程師參考：
  - `docs/chapter-01-foundation/azd-basics.md` — 生命週期表 (建置範本 → 測試 → 衡量 → 改進 → 檢查 → 清理) 新增至擴充功能與 AI 命令一節
  - `docs/chapter-08-production/production-ai-practices.md` — 新增「管理代理程式生命週期」一節，涵蓋 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
  - `resources/cheat-sheet.md` — 擴充 AI 代理程式命令，加入 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
- **🧩 新的 preview 擴充功能** 已加入文件： `azure.ai.skills` (可重複使用的代理程式技能) 和 `azure.ai.connections` (Foundry 連線) 已新增至擴充功能表格和速查表
- **⏱️ 回應時間指引** — `azd ai agent invoke` 範例現在會註明它會輸出總延遲時間和第一個位元組所需時間
- **📌 版本橫幅** 已新增至根目錄 README，指引學習者查看 `azd version` 和 `azd upgrade`

#### 變更
- **✅ 已更新驗證基準** 從 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.25.6` (2026 年 6 月) 適用於所有章節 README 和工作坊文件
- **🤖 第 2 章擴充功能備註** 已更新，從 `azure.ai.agents` `0.1.18-preview` 改為 `0.1.40-preview`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新為 `1.25.6`
- **🧭 README「azd 最新動態」"** 已更新，重點介紹端對端代理程式生命週期、新的 AI 擴充功能，以及近期提升易用性的修正 (`azd init` 冪等性、 `azd auth login` 清除過期權杖、 `azd tool` 首次執行提示)
- **📖 第 2 章 agents.md (選項 4)** 現在會引導學習者使用部署後的生命週期命令，而非只介紹到 `azd up`

#### 已修正
- **🏷️ 產品命名** — 新增 Aspire 品牌更名說明 (「.NET Aspire」現在簡稱為「Aspire」)；azd 對 Aspire 的支援維持不變
- **🔎 即時發行版本驗證** 已根據 Azure Developer CLI 發行動態消息確認：穩定版 CLI `1.25.6` (2026-06-12) 和 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 更新的檔案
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

#### 新手入門說明釐清、設定驗證與 AZD 命令全面整理
**此版本延續 AZD 1.23 驗證檢查，進一步以新手為重點檢視文件：釐清以 AZD 為優先的驗證指引、加入本機設定驗證指令碼、依據即時 AZD CLI 確認重要命令，並移除變更記錄以外英文原始文件中最後幾處過時的命令參照.**

#### 新增
- **🧪 新手設定驗證指令碼** 搭配 `validate-setup.ps1` 和 `validate-setup.sh` 讓學習者在開始第 1 章前確認所需工具
- **✅ 前置設定驗證步驟** 已新增至根目錄 README 和第 1 章 README，讓缺少必要條件的情況能在 `azd up`

#### 之前先行發現
- **🔐 新手驗證指引** 現在一致地將 `azd auth login` 視為 AZD 工作流程的主要方式，並將 `az login` 標示為選用項目，除非直接使用 Azure CLI 命令
- **📚 第 1 章入門流程** 現在會引導學習者在安裝、驗證和首次部署之前，先確認本機設定
- **🛠️ 驗證器訊息** 現在會明確區分 AZD 新手流程中的必要條件和非必要的 Azure CLI 警告
- **📖 設定、疑難排解和範例文件** 現在會區分必要的 AZD 驗證與非必要的 Azure CLI 登入；先前兩者並列時未提供說明

#### 已修正
- **📋 英文原始文件中剩餘的命令參照** 已更新為目前的 AZD 格式，包括 `azd config show` 速查表中的內容，以及 `azd monitor --overview` 原本預期提供 Azure 入口網站總覽指引的位置
- **🧭 第 1 章的新手聲明** 已調整措辭，避免過度承諾所有範本和 Azure 資源都能保證零錯誤或回復行為
- **🔎 即時 CLI 驗證** 已確認目前支援 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`，以及 `azd down --force --purge`

#### 更新的檔案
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
**此版本依據 `azd` `1.23.12`執行文件驗證檢查、更新過時的 AZD 命令範例、將 AI 模型指引更新為目前的預設值，並擴大工作坊指示的適用範圍，不再只支援 GitHub Codespaces，也支援開發容器和本機複製的存放庫.**

#### 新增
- **✅ 核心章節和工作坊文件中的驗證說明** 讓使用較新或較舊 CLI 版本的學習者清楚了解已測試的 AZD 基準
- **⏱️ 部署逾時指引** 適用於使用以下項目的長時間執行 AI 應用程式部署： `azd deploy --timeout 1800`
- **🔎 擴充功能檢查步驟** 使用 `azd extension show azure.ai.agents` AI 工作流程文件中的內容
- **🌐 擴充工作坊環境指引** 涵蓋 GitHub Codespaces、開發容器和搭配 MkDocs 的本機複製存放庫

#### 變更
- **📚 章節簡介 README** 現在統一註明已依據 `azd 1.23.12` 完成基礎、組態、基礎結構、多代理程式、部署前、疑難排解和正式環境等章節的驗證
- **🛠️ AZD 命令參照** 已在文件中更新為目前的格式：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 或 `azd env get-value(s)` 視情境而定
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 適用於原本預期介紹 Application Insights 概觀的位置
- **🧪 佈建 preview 範例** 已簡化為目前支援的用法，例如 `azd provision --preview` 和 `azd provision --preview -e production`
- **🧭 工作坊流程** 已更新，讓學習者可在 Codespaces、開發容器或本機複製的存放庫中完成實驗，不再假設只能在 Codespaces 執行
- **🔐 驗證指引** 現在優先使用 `azd auth login` 執行 AZD 工作流程，並將 `az login` 列為直接使用 Azure CLI 命令時的選用方式

#### 已修正
- **🪟 Windows 安裝命令** 已統一為目前的 `winget` 安裝指南中的套件名稱大小寫
- **🐧 Linux 安裝指引** 已修正，避免提供不受支援的發行版專屬 `azd` 套件管理員指示，並在適當情況下改為指向發行資產
- **📦 AI 模型範例** 已將舊版預設值（例如 `gpt-35-turbo` 和 `text-embedding-ada-002` ）更新為目前的範例，例如 `gpt-4.1-mini`, `gpt-4.1`，以及 `text-embedding-3-large`
- **📋 部署與診斷程式碼片段** 已修正日誌、指令碼和疑難排解步驟中的環境與狀態命令，使其符合目前格式
- **⚙️ GitHub Actions 指引** 已從 `Azure/setup-azd@v1.0.0` 更新為 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 同意指引** 已從 `azd mcp consent` 更新為 `azd copilot consent list`

#### 改進
- **🧠 AI 章節指引** 現在更清楚說明容易受 preview 版本影響的 `azd ai` 行為、依租用戶而異的登入方式、目前的擴充功能用法，以及更新後的模型部署建議
- **🧪 工作坊指示** 現在採用更貼近實際情況的版本範例，並以更清楚的語言說明實作實驗的環境設定
- **📈 正式環境和疑難排解文件** 現在更符合目前的監視、備援模型和成本層級範例

#### 更新的檔案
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

#### AZD AI CLI 命令、內容驗證與範本擴充
**此版本新增 `azd ai`, `azd extension`並 `azd mcp` 涵蓋所有 AI 相關章節的命令，修正 agents.md 中的失效連結與已棄用程式碼、更新速查表，並全面改版 Example Templates 區段，加入經驗證的說明和新的 Azure AI AZD 範本.**

#### 新增
- **🤖 AZD AI CLI 涵蓋範圍** 涵蓋 7 個檔案 (先前僅在第 8 章介紹):
  - `docs/chapter-01-foundation/azd-basics.md` — 新增「擴充功能與 AI 命令」區段，介紹 `azd extension`, `azd ai agent init`和 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 選項 4： `azd ai agent init` 並附比較表 (範本與資訊清單方法)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` —「Foundry 的 AZD 擴充功能」和「以代理程式為優先的部署」子區段
  - `docs/chapter-05-multi-agent/README.md` — 快速入門現在同時說明以範本和資訊清單為基礎的部署方式
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 部署區段現在包含 `azd ai agent init` 選項
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` —「用於診斷的 AZD AI 擴充功能命令」子區段
  - `resources/cheat-sheet.md` — 新增「AI 與擴充功能命令」區段，包含 `azd extension`, `azd ai agent init`, `azd mcp`和 `azd infra generate`
- **📦 新的 AZD AI 範例範本** 位於 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — 使用 Blazor WebAssembly、Semantic Kernel 的 .NET RAG 聊天應用程式，並支援語音聊天
  - **azure-search-openai-demo-java** — 使用 Langchain4J 和 ACA 的 Java RAG 聊天應用程式/AKS 部署選項
  - **contoso-creative-writer** — 使用 Azure AI Agent Service、Bing Grounding 和 Prompty 的多代理程式創意寫作應用程式
  - **serverless-chat-langchainjs** — 使用 Azure Functions、LangChain.js 和 Cosmos DB 的無伺服器 RAG，並支援 Ollama 本機開發
  - **chat-with-your-data-solution-accelerator** — 企業級 RAG 加速器，包含管理入口網站、Teams 整合和 PostgreSQL/Cosmos DB 選項
  - **azure-ai-travel-agents** — 多代理程式 MCP 協調參考應用程式，伺服器使用 .NET、Python、Java 和 TypeScript
  - **azd-ai-starter** — 精簡的 Azure AI 基礎架構 Bicep 起始範本
  - **🔗 Awesome AZD AI Gallery 連結** — 參考 [awesome-azd AI 圖庫](https://azure.github.io/awesome-azd/?tags=ai) (80 多個範本)

#### 修正
- **🔗 agents.md 導覽**: 上一頁/下一頁連結現在符合第 2 章 README 的課程順序 (Microsoft Foundry 整合 → 代理程式 → AI 模型部署)
- **🔗 agents.md 失效連結**: `production-ai-practices.md` 已更正為 `../chapter-08-production/production-ai-practices.md` (3 處)
- **📦 agents.md 已棄用程式碼**: 已將 `opencensus` 替換為 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 無效 API**: 已將 `max_tokens` 從 `create_agent()` 移至 `create_run()` ，作為 `max_completion_tokens`
- **🔢 agents.md 權杖計數**: 已將粗略的 `len//4` 估算替換為 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 已將服務從「Cognitive Search + App Service」更正為「Azure AI Search + Azure Container Apps」 (預設主機於 2024 年 10 月變更)
- **contoso-chat**: 已更新說明，改為參照 Azure AI Foundry + Prompty，與儲存庫實際標題及技術堆疊一致

#### 移除
- **ai-document-processing**: 已移除無法使用的範本參照 (儲存庫無法以 AZD 範本公開存取)

#### 改善
- **📝 agents.md 練習**: 練習 1 現在會顯示預期輸出和 `azd monitor` 步驟；練習 2 加入完整的 `FunctionTool` 註冊程式碼；練習 3 將模糊的指引改為具體的 `prepdocs.py` 命令
- **📚 agents.md 資源**: 已將文件連結更新為目前的 Azure AI Agent Service 文件和快速入門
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

#### 課程導覽強化
**此版本以強化的表格格式改善 README.md 章節導覽.**

#### 變更
- <strong>課程地圖表格</strong>: 已強化，加入直接課程連結、課程時間估計和複雜度評等
- <strong>資料夾清理</strong>: 已移除重複的舊資料夾 (deployment/、getting-started/、pre-deployment/、troubleshooting/)
- <strong>連結驗證</strong>: 已驗證課程地圖表格中的 21 個以上內部連結

### [v3.16.0] - 2026-02-05

#### 產品名稱更新
**此版本將產品參照更新為 Microsoft 目前的品牌名稱.**

#### 變更
- **Microsoft Foundry → Microsoft Foundry**: 已更新所有非翻譯檔案中的參照
- **Azure AI Agent Service → Foundry Agents**: 已更新服務名稱以符合目前品牌

#### 已更新的檔案
- `README.md` - 主要課程首頁
- `changelog.md` - 版本歷程
- `course-outline.md` - 課程結構
- `docs/chapter-02-ai-development/agents.md` - AI 代理程式指南
- `examples/README.md` - 範例文件
- `workshop/README.md` - Workshop 首頁
- `workshop/docs/index.md` - Workshop 索引
- `workshop/docs/instructions/*.md` - 所有 Workshop 指示檔案

---

### [v3.15.0] - 2026-02-05

#### 重大儲存庫重組：依章節命名資料夾
**此版本將文件重組至專屬章節資料夾，讓導覽更清楚.**

#### 資料夾重新命名
舊資料夾已替換為依章節編號命名的資料夾：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新增： `docs/chapter-05-multi-agent/`

#### 檔案遷移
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
  - 學習目標和所需時間
  - 附有說明的課程表格
  - 快速入門命令
  - 前往其他章節的導覽

#### 變更
- **🔗 更新所有內部連結**: 已更新所有文件檔案中的 78 個以上路徑
- **🗺️ 主要 README.md**: 已使用新的章節結構更新課程地圖
- **📝 examples/README.md**: 已更新指向章節資料夾的交叉參照

#### 移除
- 舊資料夾結構 (getting-started/、microsoft-foundry/、deployment/、pre-deployment/、troubleshooting/、ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 儲存庫重組：章節導覽
**此版本新增章節導覽 README 檔案 (已由 v3.15.0 取代).**

---

### [v3.13.0] - 2026-02-05

#### 全新 AI 代理程式指南
**此版本新增完整指南，說明如何使用 Azure Developer CLI 部署 AI 代理程式.**

#### 新增
- **🤖 docs/microsoft-foundry/agents.md**: 完整指南涵蓋：
  - AI 代理程式的定義及其與聊天機器人的差異
  - 三個快速入門代理程式範本 (Foundry Agents、Prompty、RAG)
  - 代理程式架構模式 (單一代理程式、RAG、多代理程式)
  - 工具設定與自訂
  - 監視和指標追蹤
  - 成本考量與最佳化
  - 常見疑難排解情境
  - 三個附有成功準則的實作練習

#### 內容結構
- <strong>簡介</strong>: 適合初學者的代理程式概念
- <strong>快速入門</strong>: 使用以下方式部署代理程式： `azd init --template get-started-with-ai-agents`
- <strong>架構模式</strong>: 代理程式模式的視覺化圖表
- <strong>設定</strong>: 工具設定和環境變數
- <strong>監視</strong>: Application Insights 整合
- <strong>練習</strong>: 循序漸進的實作學習 (每個 20 到 45 分鐘)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 環境更新
**此版本使用現代化工具和更完善的預設值更新開發容器設定，改善 AZD 學習體驗.**

#### 變更
- **🐳 基礎映像**: 已從 `python:3.12-bullseye` 更新為 `python:3.12-bookworm` (最新的 Debian 穩定版)
- **📛 容器名稱**: 為了清楚易懂，已從「Python 3」重新命名為「AZD 初學者」

#### 新增
- **🔧 新的 Dev Container 功能**:
  - `azure-cli` 並啟用 Bicep 支援
  - `node:20` (用於 AZD 範本的 LTS 版本)
  - `github-cli` 用於範本管理
  - `docker-in-docker` 用於容器應用程式部署

- **🔌 連接埠轉送**: 已預先設定常用開發連接埠：
  - 8000 (MkDocs 預覽)
  - 3000 (Web 應用程式)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 新的 VS Code 擴充功能**:
  - `ms-python.vscode-pylance` - 強化 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions 支援
  - `ms-azuretools.vscode-docker` - Docker 支援
  - `ms-azuretools.vscode-bicep` - Bicep 語言支援
  - `ms-azure-devtools.azure-resource-groups` - Azure 資源管理
  - `yzhang.markdown-all-in-one` - Markdown 編輯
  - `DavidAnson.vscode-markdownlint` - Markdown 檢查
  - `bierner.markdown-mermaid` - Mermaid 圖表支援
  - `redhat.vscode-yaml` - YAML 支援 (適用於 azure.yaml)
  - `eamodio.gitlens` - Git 視覺化
  - `mhutchie.git-graph` - Git 歷程記錄

- **⚙️ VS Code 設定**: 新增 Python 解譯器、儲存時格式化及移除空白字元的預設設定

- **📦 已更新 requirements-dev.txt**:
  - 新增 MkDocs minify 外掛程式
  - 新增 pre-commit 以確保程式碼品質
  - 新增 Azure SDK 套件 (azure-identity、azure-mgmt-resource)

#### 修正
- <strong>建立後命令</strong>: 現在會在容器啟動時驗證 AZD 和 Azure CLI 是否已安裝

---

### [v3.11.0] - 2026-02-05

#### 全面改版 README，讓初學者更容易上手
**此版本大幅改善 README.md，讓初學者更容易閱讀，並新增 AI 開發人員必備的資源.**

#### 新增
- **🆚 Azure CLI 與 AZD 比較**: 清楚說明各工具的適用時機，並提供實際範例
- **🌟 Awesome AZD 連結**: 直接連結至社群範本圖庫和貢獻資源：
  - [Awesome AZD 圖庫](https://azure.github.io/awesome-azd/) - 200 多個可立即部署的範本
  - [提交範本](https://github.com/Azure/awesome-azd/issues) - 社群貢獻
- **🎯 快速入門指南**: 精簡為 3 個步驟的入門區段 (安裝 → 登入 → 部署)
- **📊 依經驗程度分類的導覽表格**: 清楚指引不同經驗程度的開發人員從何處開始

#### 變更
- **README 結構**: 重新組織內容，循序呈現資訊，優先顯示重要資訊
- <strong>簡介區段</strong>: 已改寫，向完全的初學者說明「 `azd up`」
- <strong>移除重複內容</strong>: 已刪除重複的疑難排解區段
- <strong>疑難排解命令</strong>：修正 `azd logs` 參照，改用有效的 `azd monitor --logs`

#### 已修正
- **🔐 驗證命令**：在 cheat-sheet.md 新增 `azd auth login` 和 `azd auth logout`
- <strong>無效的命令參照</strong>：從 README 疑難排解章節移除剩餘的 `azd logs`

#### 備註
- <strong>範圍</strong>：變更套用至主要 README.md 和 resources/cheat-sheet.md
- <strong>目標對象</strong>：改進內容特別針對 AZD 新手開發人員

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 命令準確性更新
**此版本修正文件中不存在的 AZD 命令，確保所有程式碼範例都使用有效的 Azure Developer CLI 語法。**

#### 已修正
- **🔧 移除不存在的 AZD 命令**：全面稽核並修正無效命令：
  - `azd logs`（不存在）→ 替換為 `azd monitor --logs` 或 Azure CLI 替代方案
  - `azd service` 子命令（不存在）→ 替換為 `azd show` 和 Azure CLI
  - `azd infra import/export/validate`（不存在）→ 移除或替換為有效的替代方案
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 旗標（不存在）→ 移除
  - `azd provision --what-if/--rollback` 旗標（不存在）→ 更新為使用 `--preview`
  - `azd config validate`（不存在）→ 替換為 `azd config list`
  - `azd info`、`azd history`、`azd metrics`（不存在）→ 移除

- **📚 已修正命令的檔案**：
  - `resources/cheat-sheet.md`：全面改寫命令參考
  - `docs/deployment/deployment-guide.md`：修正回復和部署策略
  - `docs/troubleshooting/debugging.md`：修正記錄分析章節
  - `docs/troubleshooting/common-issues.md`：更新疑難排解命令
  - `docs/troubleshooting/ai-troubleshooting.md`：修正 AZD 偵錯章節
  - `docs/getting-started/azd-basics.md`：修正監視命令
  - `docs/getting-started/first-project.md`：更新監視和偵錯範例
  - `docs/getting-started/installation.md`：修正說明和版本範例
  - `docs/pre-deployment/application-insights.md`：修正記錄檢視命令
  - `docs/pre-deployment/coordination-patterns.md`：修正代理程式偵錯命令

- **📝 更新版本參考**：
  - `docs/getting-started/installation.md`：將寫死的 `1.5.0` 版本改為通用的 `1.x.x`，並加入發行版本連結

#### 已變更
- <strong>回復策略</strong>：更新文件，改用以 Git 為基礎的回復方式（AZD 沒有原生回復功能）
- <strong>記錄檢視</strong>：將 `azd logs` 參照替換為 `azd monitor --logs`、`azd monitor --live` 和 Azure CLI 命令
- <strong>效能章節</strong>：移除不存在的平行／增量部署旗標，並提供有效的替代方案

#### 技術詳細資料
- **有效的 AZD 命令**：`init`、`up`、`auth`、`deploy`、`down`、`provision`、`publish`、`completion`、`config`、`env`、`show`、`version`、`monitor`
- **有效的 azd monitor 旗標**：`--live`、`--logs`、`--overview`
- <strong>已移除的功能</strong>：`azd logs`、`azd service`、`azd infra import/export/validate`、`azd history`、`azd metrics`、`azd info`、`azd config validate`

#### 備註
- <strong>驗證</strong>：已根據 Azure Developer CLI v1.23.x 驗證命令

---

### [v3.9.0] - 2026-02-05

#### 工作坊完成與文件品質更新
**此版本完成互動式工作坊模組、修正所有失效的文件連結，並提升使用 Microsoft AZD 的 AI 開發人員所需的整體內容品質。**

#### 新增
- **📝 CONTRIBUTING.md**：新增貢獻指南文件，包含：
  - 回報問題和提出變更的明確指示
  - 新內容的文件標準
  - 程式碼範例指南和提交訊息慣例
  - 社群參與資訊

#### 已完成
- **🎯 工作坊模組 7（總結）**：完整完成總結模組，包含：
  - 工作坊成果的全面摘要
  - 涵蓋 AZD、範本和 Microsoft Foundry 的核心概念掌握情況章節
  - 延續學習旅程的建議
  - 附有難度評級的工作坊挑戰練習
  - 社群意見回饋和支援連結

- **📚 工作坊模組 3（拆解）**：更新學習目標，包含：
  - 啟用含 MCP 伺服器的 GitHub Copilot 指引
  - AZD 範本資料夾結構說明
  - 基礎結構即程式碼 (Bicep) 組織模式
  - 實作實驗室指示

- **🔧 工作坊模組 6（拆除）**：已完成，包含：
  - 資源清理和成本管理目標
  - 使用 `azd down` 安全取消佈建基礎結構
  - 復原軟刪除認知服務的指引
  - GitHub Copilot 和 Azure 入口網站的額外探索提示

#### 已修正
- **🔗 修正失效連結**：解決 15 個以上失效的內部文件連結：
  - `docs/ai-foundry/ai-model-deployment.md`：修正指向 microsoft-foundry-integration.md 的路徑
  - `docs/troubleshooting/ai-troubleshooting.md`：修正 ai-model-deployment.md 和 production-ai-practices.md 的路徑
  - `docs/getting-started/first-project.md`：以 deployment-guide.md 替換不存在的 cicd-integration.md
  - `examples/retail-scenario.md`：修正 FAQ 和疑難排解指南的路徑
  - `examples/container-app/microservices/README.md`：修正課程首頁和部署指南的路徑
  - `resources/faq.md` 和 `resources/glossary.md`：更新 AI 章節參照
  - `course-outline.md`：修正講師指南和 AI 工作坊實驗室參照

- **📅 工作坊狀態橫幅**：將「施工中」更新為工作坊進行中狀態，日期為 2026 年 2 月

- **🔗 工作坊導覽**：修正工作坊 README.md 中指向不存在的 lab-1-azd-basics 資料夾的失效導覽連結

#### 已變更
- <strong>工作坊呈現方式</strong>：移除「施工中」警告，工作坊現已完成並可供使用
- <strong>導覽一致性</strong>：確保所有工作坊模組都有適當的模組間導覽
- <strong>學習路徑參照</strong>：更新章節交互參照，改用正確的 microsoft-foundry 路徑

#### 已驗證
- ✅ 所有英文 Markdown 檔案的內部連結皆有效
- ✅ 工作坊模組 0-7 均已完成並包含學習目標
- ✅ 章節與模組之間的導覽運作正常
- ✅ 內容適用於使用 Microsoft AZD 的 AI 開發人員
- ✅ 全文維持適合初學者的語言和結構
- ✅ CONTRIBUTING.md 為社群貢獻者提供明確指引

#### 技術實作
- <strong>連結驗證</strong>：自動化 PowerShell 指令碼已驗證所有 .md 內部連結
- <strong>內容稽核</strong>：人工檢閱工作坊完整性和對初學者的適用性
- <strong>導覽系統</strong>：採用一致的章節和模組導覽模式

#### 備註
- <strong>範圍</strong>：變更僅套用至英文文件
- <strong>翻譯</strong>：此版本未更新翻譯資料夾（自動翻譯稍後會同步）
- <strong>工作坊時長</strong>：完整工作坊現在提供 3-4 小時的實作學習

---

### [v3.8.0] - 2025-11-19

#### 進階文件：監視、安全性與多代理程式模式
**此版本新增 A 級完整課程，涵蓋 Application Insights 整合、驗證模式，以及適用於正式環境部署的多代理程式協調。**

#### 新增
- **📊 Application Insights 整合課程**：位於 `docs/pre-deployment/application-insights.md`：
  - 以 AZD 為核心的部署與自動佈建
  - Application Insights + Log Analytics 的完整 Bicep 範本
  - 可運作的 Python 應用程式與自訂遙測資料（1,200 多行）
  - AI/LLM 監視模式（Microsoft Foundry Models 權杖／成本追蹤）
  - 6 個 Mermaid 圖表（架構、分散式追蹤、遙測資料流程）
  - 3 個實作練習（警示、儀表板、AI 監視）
  - Kusto 查詢範例和成本最佳化策略
  - 即時計量串流和即時偵錯
  - 40-50 分鐘學習時間，並採用可用於正式環境的模式

- **🔐 驗證與安全性模式課程**：位於 `docs/getting-started/authsecurity.md`：
  - 3 種驗證模式（連接字串、Key Vault、受控識別）
  - 安全部署所需的完整 Bicep 基礎結構範本
  - 整合 Azure SDK 的 Node.js 應用程式程式碼
  - 3 個完整練習（啟用受控識別、使用者指派識別、Key Vault 輪替）
  - 安全性最佳做法和 RBAC 設定
  - 疑難排解指南和成本分析
  - 可用於正式環境的無密碼驗證模式

- **🤖 多代理程式協調模式課程**：位於 `docs/pre-deployment/coordination-patterns.md`：
  - 5 種協調模式（循序、平行、階層式、事件驅動、共識）
  - 完整協調器服務實作（Python/Flask，1,500 多行）
  - 3 種專用代理程式實作（研究、撰寫、編輯）
  - Service Bus 訊息佇列整合
  - Cosmos DB 分散式系統狀態管理
  - 6 個顯示代理程式互動的 Mermaid 圖表
  - 3 個進階練習（逾時處理、重試邏輯、斷路器）
  - 成本明細（每月 $240-565）及最佳化策略
  - 整合 Application Insights 進行監視

#### 強化
- <strong>部署前章節</strong>：現在包含完整的監視和協調模式
- <strong>快速入門章節</strong>：新增專業驗證模式
- <strong>正式環境就緒</strong>：完整涵蓋從安全性到可觀測性的內容
- <strong>課程大綱</strong>：更新內容，參照第 3 章和第 6 章的新課程

#### 已變更
- <strong>學習進程</strong>：在整門課程中更完善地整合安全性和監視內容
- <strong>文件品質</strong>：新課程皆符合一致的 A 級標準（95-97%）
- <strong>正式環境模式</strong>：完整涵蓋企業部署的端對端流程

#### 改進
- <strong>開發人員體驗</strong>：提供從開發到正式環境監視的清晰路徑
- <strong>安全性標準</strong>：提供驗證和祕密管理的專業模式
- <strong>可觀測性</strong>：與 AZD 完整整合 Application Insights
- **AI 工作負載**：針對 Microsoft Foundry Models 和多代理程式系統提供專用監視

#### 已驗證
- ✅ 所有課程都包含完整可運作的程式碼（而非程式碼片段）
- ✅ 提供 Mermaid 圖表以利視覺化學習（3 門課程共 19 個）
- ✅ 提供含驗證步驟的實作練習（共 9 個）
- ✅ 可透過 `azd up` 部署的正式環境就緒 Bicep 範本
- ✅ 成本分析和最佳化策略
- ✅ 疑難排解指南和最佳做法
- ✅ 附有驗證命令的知識檢查點

#### 文件評級結果
- **docs/pre-deployment/application-insights.md**：- 完整的監視指南
- **docs/getting-started/authsecurity.md**：- 專業安全性模式
- **docs/pre-deployment/coordination-patterns.md**：- 進階多代理程式架構
- <strong>整體新增內容</strong>：- 維持一致的高品質標準

#### 技術實作
- **Application Insights**：Log Analytics + 自訂遙測資料 + 分散式追蹤
- <strong>驗證</strong>：受控識別 + Key Vault + RBAC 模式
- <strong>多代理程式</strong>：Service Bus + Cosmos DB + Container Apps + 協調
- <strong>監視</strong>：即時計量 + Kusto 查詢 + 警示 + 儀表板
- <strong>成本管理</strong>：取樣策略、保留原則、預算控制

### [v3.7.0] - 2025-11-19

#### 文件品質改進與全新 Microsoft Foundry Models 範例
**此版本提升整個存放庫的文件品質，並新增完整的 Microsoft Foundry Models 部署範例，提供 gpt-4.1 聊天介面。**

#### 新增
- **🤖 Microsoft Foundry Models 聊天範例**：在 `examples/azure-openai-chat/` 中提供完整的 gpt-4.1 部署和可運作的實作：
  - 完整的 Microsoft Foundry Models 基礎結構（gpt-4.1 模型部署）
  - 具備對話歷程記錄的 Python 命令列聊天介面
  - 整合 Key Vault，以安全儲存 API 金鑰
  - 權杖使用量追蹤和成本估算
  - 速率限制和錯誤處理
  - 完整的 README，附有 35-45 分鐘部署指南
  - 11 個可用於正式環境的檔案（Bicep 範本、Python 應用程式、設定）
- **📚 文件練習**：在設定指南中新增實作練習：
  - 練習 1：多環境設定（15 分鐘）
  - 練習 2：祕密管理實作（10 分鐘）
  - 明確的成功條件和驗證步驟
- **✅ 部署驗證**：在部署指南中新增驗證章節：
  - 健全狀況檢查程序
  - 成功條件檢查清單
  - 所有部署命令的預期輸出
  - 疑難排解快速參考

#### 強化
- **examples/README.md**：更新為 A 級品質（93%）：
  - 在所有相關章節新增 azure-openai-chat
  - 將本機範例數量從 3 個更新為 4 個
  - 新增至 AI 應用程式範例表格
  - 整合至中階使用者快速入門
  - 新增至 Microsoft Foundry 範本章節
  - 更新比較矩陣和技術探索章節
- <strong>文件品質</strong>: 改善至 B+ (87%) → A- (92%) ，涵蓋 docs 資料夾：
  - 在關鍵命令範例中新增預期輸出
  - 加入設定變更的驗證步驟
  - 透過實作練習強化動手學習

#### 變更
- <strong>學習進程</strong>: 為中階學習者更完善地整合 AI 範例
- <strong>文件結構</strong>: 提供結果明確、可實際操作的練習
- <strong>驗證流程</strong>: 為重要工作流程新增明確的成功條件

#### 改善
- <strong>開發人員體驗</strong>: 部署 Microsoft Foundry Models 現在只需 35–45 分鐘 (複雜替代方案則需 60–90 分鐘)
- <strong>成本透明度</strong>: 明確的成本估算 ($50-200/月) 適用於 Microsoft Foundry Models 範例
- <strong>學習路徑</strong>: AI 開發人員可透過 azure-openai-chat 找到明確的入門方式
- <strong>文件標準</strong>: 一致的預期輸出與驗證步驟

#### 已驗證
- ✅ Microsoft Foundry Models 範例可正常運作，並附有 `azd up`
- ✅ 所有 11 個實作檔案的語法均正確
- ✅ README 指示與實際部署體驗一致
- ✅ 已更新 8 個以上位置的文件連結
- ✅ 範例索引正確列出 4 個本機範例
- ✅ 表格中沒有重複的外部連結
- ✅ 所有導覽參照皆正確

#### 技術實作
- **Microsoft Foundry Models 架構**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 可使用受控識別，機密資訊儲存於 Key Vault
- <strong>監控</strong>: Application Insights 整合
- <strong>成本管理</strong>: 權杖追蹤與使用量最佳化
- <strong>部署</strong>: 單一 `azd up` 命令即可完成整個設定流程

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署範例
**此版本透過 Azure Developer CLI (AZD)推出完整且適合正式環境使用的容器應用程式部署範例，並附上完整文件及學習路徑整合.**

#### 新增
- **🚀 Container App 範例**: 新增本機範例，位於 `examples/container-app/`:
  - [總覽指南](examples/container-app/README.md)：完整介紹容器化部署、快速入門、正式環境及進階模式
  - [簡易 Flask API](../../examples/container-app/simple-flask-api)適合初學者的 REST API，包含縮減至零、健康狀態探測、監控及疑難排解
  - [微服務架構](../../examples/container-app/microservices)適合正式環境的多服務部署 (API 閘道、產品、訂單、使用者、通知)、非同步訊息、Service Bus、Cosmos DB、Azure SQL、分散式追蹤、藍綠部署/金絲雀部署
- <strong>最佳做法</strong>: 容器化工作負載的安全性、監控、成本最佳化及 CI/CD 指引
- <strong>程式碼範例</strong>: 完整範例 `azure.yaml`、Bicep 範本及多語言服務實作 (Python、Node.js、C#、Go)
- <strong>測試與疑難排解</strong>: 端對端測試案例、監控命令、疑難排解指引

#### 變更
- **README.md**: 更新內容，加入新的容器應用程式範例連結，並置於「本機範例 - 容器應用程式」之下
- **範例/README.md**: 更新內容，醒目呈現容器應用程式範例、新增比較矩陣項目，並更新技術/架構參照
- <strong>課程大綱與讀書指南</strong>: 更新內容，在相關章節中參照新的容器應用程式範例及部署模式

#### 已驗證
- ✅ 所有新範例皆可使用 `azd up` 部署，並遵循最佳做法
- ✅ 已更新文件交互連結與導覽
- ✅ 範例涵蓋從初學者到進階的情境，包括正式環境微服務

#### 備註
- <strong>範圍</strong>: 僅包含英文文件與範例
- <strong>後續步驟</strong>: 未來版本將加入更多進階容器模式及 CI/CD 自動化

### [v3.5.0] - 2025-11-19

#### 產品重新命名：Microsoft Foundry
**此版本在所有英文文件中，將產品名稱從「Microsoft Foundry」全面更名為「Microsoft Foundry」，以反映 Microsoft 的官方重新命名.**

#### 變更
- **🔄 產品名稱更新**: 將「Microsoft Foundry」全面更名為「Microsoft Foundry」
  - 更新英文文件中位於 `docs/` 資料夾
  - 重新命名資料夾： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 重新命名檔案： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 總計：在 7 個文件檔案中更新了 23 處內容參照

- **📁 資料夾結構變更**:
  - `docs/ai-foundry/` 已重新命名為 `docs/microsoft-foundry/`
  - 已更新所有交互參照，以反映新的資料夾結構
  - 已驗證所有文件中的導覽連結

- **📄 檔案重新命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已更新所有內部連結，使其指向新的檔名

#### 已更新的檔案
- <strong>章節文件</strong> (7 個檔案):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新 3 個導覽連結
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 更新 4 處產品名稱參照
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 已使用 Microsoft Foundry (（先前更新已完成）)
  - `docs/microsoft-foundry/production-ai-practices.md` - 更新 3 處參照 (（總覽、社群意見回饋、文件）)
  - `docs/getting-started/azd-basics.md` - 更新 4 個交互參照連結
  - `docs/getting-started/first-project.md` - 更新 2 個章節導覽連結
  - `docs/getting-started/installation.md` - 更新 2 個下一章連結
  - `docs/troubleshooting/ai-troubleshooting.md` - 更新 3 處參照 (（導覽、Discord 社群）)
  - `docs/troubleshooting/common-issues.md` - 更新 1 個導覽連結
  - `docs/troubleshooting/debugging.md` - 更新 1 個導覽連結

- <strong>課程結構檔案</strong> (2 個檔案):
  - `README.md` - 更新 17 處參照 (（課程總覽、章節標題、範本章節、社群見解）)
  - `course-outline.md` - 更新 14 處參照 (（總覽、學習目標、課程資源）)

#### 已驗證
- ✅ 英文文件中不再有任何「ai-foundry」資料夾路徑參照
- ✅ 英文文件中不再有任何「Microsoft Foundry」產品名稱參照
- ✅ 新資料夾結構中的所有導覽連結均可正常使用
- ✅ 已成功完成檔案與資料夾重新命名
- ✅ 已驗證各章節之間的交互參照

#### 備註
- <strong>範圍</strong>: 變更僅套用於 `docs/` 資料夾中的英文文件
- <strong>翻譯</strong>: 翻譯資料夾 (`translations/`) 此版本未更新
- <strong>工作坊</strong>: 工作坊教材 (`workshop/`) 此版本未更新
- <strong>範例</strong>: 範例檔案可能仍使用舊名稱 (將於未來更新中處理)
- <strong>外部連結</strong>: 外部 URL 與 GitHub 儲存庫參照維持不變

#### 貢獻者遷移指南
如果您的本機分支或文件仍參照舊結構：
1. 更新資料夾參照： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新檔案參照： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替換產品名稱：「Microsoft Foundry」→「Microsoft Foundry」
4. 確認所有內部文件連結仍可正常運作

---

### [v3.4.0] - 2025-10-24

#### 基礎結構預覽與驗證功能增強
**此版本全面支援 Azure Developer CLI 新推出的預覽功能，並改善工作坊使用者體驗.**

#### 新增
- **🧪 azd provision --preview 功能文件**: 完整介紹新的基礎結構預覽功能
  - 速查表中的命令參考與使用範例
  - 在佈建指南中詳細說明整合方式、使用案例及優點
  - 整合部署前檢查，讓部署驗證更安全
  - 更新入門指南，介紹安全優先的部署實務
- **🚧 工作坊狀態橫幅**: 以專業的 HTML 橫幅標示工作坊開發狀態
  - 採用漸層設計及施工指示標記，清楚傳達資訊給使用者
  - 顯示最後更新時間，確保資訊透明
  - 適用於各類裝置的行動裝置回應式設計

#### 強化
- <strong>基礎結構安全性</strong>: 在整份部署文件中整合預覽功能
- <strong>部署前驗證</strong>: 自動化指令碼現在會納入基礎結構預覽測試
- <strong>開發人員工作流程</strong>: 更新命令順序，將預覽納入最佳做法
- <strong>工作坊體驗</strong>: 明確告知使用者內容目前的開發狀態

#### 變更
- <strong>部署最佳做法</strong>: 現在建議採用預覽優先的工作流程
- <strong>文件流程</strong>: 將基礎結構驗證提前至學習流程的早期階段
- <strong>工作坊呈現方式</strong>: 以專業方式清楚說明狀態與開發時程

#### 改善
- <strong>安全優先的方法</strong>: 現在可在部署前驗證基礎結構變更
- <strong>團隊協作</strong>: 可分享預覽結果，以供審查與核准
- <strong>成本意識</strong>: 在佈建前更了解資源成本
- <strong>風險降低</strong>: 透過事前驗證減少部署失敗

#### 技術實作
- <strong>多文件整合</strong>: 在 4 個重要檔案中記錄預覽功能
- <strong>命令模式</strong>: 整份文件採用一致的語法與範例
- <strong>整合最佳做法</strong>: 在驗證工作流程與指令碼中納入預覽功能
- <strong>視覺提示</strong>: 以明確的「全新」功能標示，方便使用者發現

#### 工作坊基礎結構
- <strong>狀態傳達</strong>: 採用漸層樣式的專業 HTML 橫幅
- <strong>使用者體驗</strong>: 清楚標示開發狀態，避免造成混淆
- <strong>專業呈現</strong>: 在建立明確預期的同時維護儲存庫的可信度
- <strong>時程透明度</strong>: 標示 2025 年 10 月的最後更新時間，確保資訊可追溯

### [v3.3.0] - 2025-09-24

#### 強化工作坊教材與互動式學習體驗
**此版本提供完整的工作坊教材，包括瀏覽器式互動指南及結構化學習路徑.**

#### 新增
- **🎥 互動式工作坊指南**: 可在瀏覽器中使用的工作坊體驗，支援 MkDocs 預覽功能
- **📝 結構化工作坊指引**: 從探索到自訂的 7 步驟引導式學習路徑
  - 0-Introduction：工作坊總覽與設定
  - 1-Select-AI-Template：範本探索與選取流程
  - 2-Validate-AI-Template：部署與驗證程序
  - 3-Deconstruct-AI-Template：了解範本架構
  - 4-Configure-AI-Template：設定與自訂
  - 5-Customize-AI-Template：進階修改與反覆調整
  - 6-Teardown-Infrastructure：清除與資源管理
  - 7-Wrap-up：總結與後續步驟
- **🛠️ 工作坊工具**: 使用 Material 主題的 MkDocs 設定，提供更完善的學習體驗
- **🎯 實作學習路徑**: 三步驟方法 (探索 → 部署 → 自訂)
- **📱 GitHub Codespaces 整合**: 輕鬆設定開發環境

#### 強化
- **AI 工作坊實驗室**: 擴充為完整的 2–3 小時結構化學習體驗
- <strong>工作坊文件</strong>: 提供專業呈現方式、導覽與視覺輔助
- <strong>學習進程</strong>: 從選取範本到部署至正式環境，提供清楚的逐步指引
- <strong>開發人員體驗</strong>: 整合工具，簡化開發工作流程

#### 改善
- <strong>易用性</strong>: 提供瀏覽器介面，支援搜尋、複製功能及主題切換
- <strong>自主學習</strong>: 彈性的工作坊架構，適用於不同的學習速度
- <strong>實際應用</strong>: 真實世界的 AI 範本部署情境
- <strong>社群整合</strong>: 整合 Discord，支援工作坊交流與協作

#### 工作坊功能
- <strong>內建搜尋</strong>: 快速搜尋關鍵字與課程
- <strong>複製程式碼區塊</strong>: 所有程式碼範例皆可在游標懸停時複製
- <strong>主題切換</strong>: 深色/與淺色模式，滿足不同偏好
- <strong>視覺素材</strong>: 提供螢幕擷取畫面與圖表，幫助深入理解
- <strong>說明整合</strong>: 直接前往 Discord 尋求社群支援

### [v3.2.0] - 2025-09-17

#### 重大導覽重整與章節式學習系統
**此版本在整個儲存庫中導入完整的章節式學習架構，並強化導覽功能.**

#### 新增
- **📚 章節式學習系統**: 將整套課程重新規劃為 8 個循序漸進的學習章節
  - 第 1 章：基礎與快速入門 (⭐ - 30–45 分鐘)
  - 第 2 章：AI 優先開發 (⭐⭐ - 1–2 小時)
  - 第 3 章：設定與驗證 (⭐⭐ - 45–60 分鐘)
  - 第 4 章：基礎結構即程式碼與部署 (⭐⭐⭐ - 1–1.5 小時)
  - 第 5 章：多代理程式 AI 解決方案 (⭐⭐⭐⭐ - 2–3 小時)
  - 第 6 章：部署前驗證與規劃 (⭐⭐ - 1 小時)
  - 第 7 章：疑難排解與偵錯 (⭐⭐ - 1–1.5 小時)
  - 第 8 章：正式環境與企業模式 (⭐⭐⭐⭐ - 2–3 小時)
- **📚 完整的導覽系統**: 所有文件均採用一致的導覽頁首與頁尾
- **🎯 進度追蹤**: 課程完成檢查清單與學習驗證系統
- **🗺️ 學習路徑指引**: 為不同經驗程度與目標提供明確的入門方式
- **🔗 交互參照導覽**: 清楚連結相關章節與先修內容

#### 強化
- **README 結構**: 改造成採用章節式架構的結構化學習平台
- <strong>文件導覽</strong>: 每一頁現在都包含章節脈絡與學習進度指引
- <strong>範本組織方式</strong>: 將範例與範本對應至適當的學習章節
- <strong>資源整合</strong>: 將速查表、常見問題與讀書指南連結至相關章節
- <strong>工作坊整合</strong>: 將實作實驗室對應至多個章節的學習目標

#### 變更
- <strong>學習進程</strong>：從線性文件轉變為彈性的章節式學習
- <strong>組態指南位置</strong>：將組態指南重新安排為第 3 章，讓學習流程更加順暢
- **AI 內容整合**：在整個學習過程中更完善地整合 AI 專屬內容
- <strong>正式環境內容</strong>：將進階模式整合至第 8 章，適合企業學習者

#### 改進項目
- <strong>使用者體驗</strong>：清楚的導覽麵包屑與章節進度指示
- <strong>無障礙性</strong>：一致的導覽模式，讓課程瀏覽更輕鬆
- <strong>專業呈現</strong>：適合學術與企業訓練的大學式課程架構
- <strong>學習效率</strong>：透過改善組織方式，縮短尋找相關內容所需的時間

#### 技術實作
- <strong>導覽標頭</strong>：在 40 多個文件檔案中統一章節導覽
- <strong>頁尾導覽</strong>：一致的進度指引與章節完成指示
- <strong>交叉連結</strong>：完善的內部連結系統，串聯相關概念
- <strong>章節對應</strong>：範本與範例皆清楚對應學習目標

#### 學習指南強化
- **📚 完整的學習目標**：重新建構學習指南，以符合 8 章節系統
- **🎯 依章節進行評量**：每章都包含特定學習目標與實作練習
- **📋 進度追蹤**：每週學習時程，包含可衡量的成果與完成檢查清單
- **❓ 評量問題**：每章皆提供知識驗證問題，並具備專業成果
- **🛠️ 實作練習**：透過真實部署情境與疑難排解，進行動手操作
- **📊 技能進程**：從基本概念到企業級模式的明確進階路徑，著重職涯發展
- **🎓 認證架構**：專業發展成果與社群認可系統
- **⏱️ 時程管理**：結構化的 10 週學習計畫，並設有里程碑驗證

### [v3.1.0] - 2025-09-17

#### 強化多代理程式 AI 解決方案
**此版本透過改進代理程式命名與強化文件，改善多代理程式零售解決方案。**

#### 變更
- <strong>多代理程式術語</strong>：在零售多代理程式解決方案中，全面將「Cora agent」替換為「Customer agent」，使其更易於理解
- <strong>代理程式架構</strong>：更新所有文件、ARM 範本與程式碼範例，統一使用「Customer agent」命名
- <strong>組態範例</strong>：採用更新的命名慣例，改良代理程式組態模式
- <strong>文件一致性</strong>：確保所有參照皆使用專業且具描述性的代理程式名稱

#### 強化項目
- **ARM 範本套件**：更新 retail-multiagent-arm-template，加入 Customer agent 參照
- <strong>架構圖</strong>：更新 Mermaid 圖表中的代理程式命名
- <strong>程式碼範例</strong>：Python 類別與實作範例現在使用 CustomerAgent 命名
- <strong>環境變數</strong>：更新所有部署指令碼，使用 CUSTOMER_AGENT_NAME 慣例

#### 改進項目
- <strong>開發人員體驗</strong>：在文件中更清楚說明代理程式的角色與責任
- <strong>正式環境就緒度</strong>：更符合企業命名慣例
- <strong>學習教材</strong>：採用更直覺的代理程式命名，便於教學
- <strong>範本易用性</strong>：簡化對代理程式功能與部署模式的理解

#### 技術詳細資料
- 更新 Mermaid 架構圖，加入 CustomerAgent 參照
- 在 Python 範例中將類別名稱 CoraAgent 替換為 CustomerAgent
- 修改 ARM 範本 JSON 組態，使用「customer」代理程式類型
- 將環境變數從 CORA_AGENT_* 更新為 CUSTOMER_AGENT_* 模式
- 更新所有部署命令與容器組態

### [v3.0.0] - 2025-09-12

#### 重大變更 - 著重 AI 開發人員並整合 Microsoft Foundry
**此版本將存放庫轉型為完整的 AI 導向學習資源，並整合 Microsoft Foundry。**

#### 新增
- **🤖 AI 優先學習路徑**：全面重新建構，優先服務 AI 開發人員與工程師
- **Microsoft Foundry 整合指南**：提供 AZD 與 Microsoft Foundry 服務連線的完整文件
- **AI 模型部署模式**：詳細說明模型選擇、組態與正式環境部署策略
- **AI 工作坊實驗室**：提供 2-3 小時的實作工作坊，將 AI 應用程式轉換為可透過 AZD 部署的解決方案
- **正式環境 AI 最佳做法**：可供企業採用的模式，用於擴充、監視及保護 AI 工作負載
- **AI 專屬疑難排解指南**：針對 Microsoft Foundry Models、Cognitive Services 與 AI 部署問題提供完整的疑難排解資訊
- **AI 範本集**：精選 Microsoft Foundry 範本，並標示複雜度評級
- <strong>工作坊教材</strong>：完整的工作坊架構，包含實作實驗室與參考資料

#### 強化項目
- **README 架構**：著重 AI 開發人員，並納入來自 Microsoft Foundry Discord 的 45% 社群興趣數據
- <strong>學習路徑</strong>：除了學生與 DevOps 工程師的傳統路徑，也提供專屬的 AI 開發人員學習歷程
- <strong>範本推薦</strong>：精選 AI 範本，包括 azure-search-openai-demo、contoso-chat 與 openai-chat-app-quickstart
- <strong>社群整合</strong>：強化 Discord 社群支援，新增 AI 專屬頻道與討論

#### 安全性與正式環境焦點
- <strong>受控識別模式</strong>：AI 專屬的驗證與安全性組態
- <strong>成本最佳化</strong>：AI 工作負載的 Token 使用量追蹤與預算控制
- <strong>多區域部署</strong>：全球部署 AI 應用程式的策略
- <strong>效能監視</strong>：AI 專屬指標與 Application Insights 整合

#### 文件品質
- <strong>線性課程架構</strong>：從初學者逐步進階至 AI 部署進階模式
- **已驗證的 URL**：已確認所有外部存放庫連結有效且可存取
- <strong>完整參考資料</strong>：已驗證所有內部文件連結，確保其正常運作
- <strong>正式環境就緒</strong>：提供企業部署模式與真實案例

### [v2.0.0] - 2025-09-09

#### 重大變更 - 存放庫重構與專業度提升
**此版本大幅改造存放庫架構與內容呈現方式。**

#### 新增
- <strong>結構化學習架構</strong>：現在所有文件頁面皆包含簡介、學習目標與學習成果章節
- <strong>導覽系統</strong>：在所有文件中新增上一課／下一課連結，引導學習進程
- <strong>學習指南</strong>：完整的 study-guide.md，包含學習目標、練習題與評量教材
- <strong>專業呈現</strong>：移除所有表情符號圖示，提升無障礙性與專業外觀
- <strong>強化內容架構</strong>：改善學習教材的組織方式與流程

#### 變更
- <strong>文件格式</strong>：統一所有文件，使其採用一致且著重學習的架構
- <strong>導覽流程</strong>：在所有學習教材中實作符合邏輯的進程
- <strong>內容呈現</strong>：移除裝飾元素，改採清晰、專業的格式
- <strong>連結架構</strong>：更新所有內部連結，以支援新的導覽系統

#### 改進項目
- <strong>無障礙性</strong>：移除對表情符號的依賴，提升與螢幕閱讀器的相容性
- <strong>專業外觀</strong>：簡潔的學術風格呈現方式，適合企業學習
- <strong>學習體驗</strong>：採用結構化方法，為每堂課明確訂定目標與成果
- <strong>內容組織</strong>：改善邏輯流程，並加強相關主題之間的連結

### [v1.0.0] - 2025-09-09

#### 初始版本 - 完整的 AZD 學習存放庫

#### 新增
- <strong>核心文件架構</strong>
  - 完整的入門指南系列
  - 完整的部署與佈建文件
  - 詳細的疑難排解資源與偵錯指南
  - 部署前驗證工具與程序

- <strong>入門模組</strong>
  - AZD 基礎：核心概念與術語
  - 安裝指南：依平台提供的設定指示
  - 組態指南：環境設定與驗證
  - 第一個專案教學課程：逐步動手學習

- <strong>部署與佈建模組</strong>
  - 部署指南：完整的工作流程文件
  - 佈建指南：使用 Bicep 進行基礎結構即程式碼
  - 正式環境部署的最佳做法
  - 多服務架構模式

- <strong>部署前驗證模組</strong>
  - 容量規劃：驗證 Azure 資源可用性
  - SKU 選擇：完整的服務層級指引
  - 飛行前檢查：自動化驗證指令碼（PowerShell 和 Bash）
  - 成本估算與預算規劃工具

- <strong>疑難排解模組</strong>
  - 常見問題：常遇到的問題與解決方案
  - 偵錯指南：系統化疑難排解方法
  - 進階診斷技術與工具
  - 效能監視與最佳化

- <strong>資源與參考資料</strong>
  - 命令速查表：重要命令的快速參考
  - 詞彙表：完整的術語與縮寫定義
  - 常見問題集：常見問題的詳細解答
  - 外部資源連結與社群交流管道

- <strong>範例與範本</strong>
  - 簡易 Web 應用程式範例
  - 靜態網站部署範本
  - 容器應用程式組態
  - 資料庫整合模式
  - 微服務架構範例
  - 無伺服器函式實作

#### 功能
- <strong>多平台支援</strong>：提供 Windows、macOS 與 Linux 的安裝及組態指南
- <strong>多種技能程度</strong>：內容適用於學生到專業開發人員
- <strong>實務導向</strong>：動手操作範例與真實情境
- <strong>完整涵蓋</strong>：從基本概念到進階企業模式
- <strong>安全性優先的方法</strong>：將安全性最佳做法融入各處
- <strong>成本最佳化</strong>：提供具成本效益的部署與資源管理指引

#### 文件品質
- <strong>詳細的程式碼範例</strong>：實用且經過測試的程式碼範例
- <strong>逐步指示</strong>：清晰且可執行的指引
- <strong>完整的錯誤處理</strong>：常見問題的疑難排解資訊
- <strong>整合最佳做法</strong>：業界標準與建議
- <strong>版本相容性</strong>：與最新的 Azure 服務和 azd 功能保持同步

## 未來規劃的強化項目

### 版本 3.1.0（規劃中）
#### AI 平台擴充
- <strong>多模型支援</strong>：整合 Hugging Face、Azure Machine Learning 與自訂模型的模式
- **AI 代理程式架構**：適用於 LangChain、Semantic Kernel 與 AutoGen 部署的範本
- **進階 RAG 模式**：Azure AI Search 以外的向量資料庫選項（Pinecone、Weaviate 等）
- **AI 可觀測性**：強化模型效能、Token 使用量與回應品質的監視

#### 開發人員體驗
- **VS Code 擴充功能**：整合式 AZD + Microsoft Foundry 開發體驗
- **GitHub Copilot 整合**：運用 AI 輔助產生 AZD 範本
- <strong>互動式教學課程</strong>：針對 AI 情境提供動手操作的程式設計練習與自動化驗證
- <strong>影片內容</strong>：為視覺型學習者提供 AI 部署的補充影片教學課程

### 版本 4.0.0（規劃中）
#### 企業 AI 模式
- <strong>治理架構</strong>：AI 模型治理、法規遵循與稽核追蹤記錄
- **多租用戶 AI**：為多個客戶提供隔離式 AI 服務的模式
- **邊緣 AI 部署**：與 Azure IoT Edge 和容器執行個體整合
- **混合雲端 AI**：適用於 AI 工作負載的多雲端與混合式部署模式

#### 進階功能
- **AI 管線自動化**：與 Azure Machine Learning 管線進行 MLOps 整合
- <strong>進階安全性</strong>：零信任模式、私人端點與進階威脅防護
- <strong>效能最佳化</strong>：適用於高輸送量 AI 應用程式的進階調校與擴充策略
- <strong>全球散佈</strong>：適用於 AI 應用程式的內容傳遞與邊緣快取模式

### 版本 3.0.0（規劃中）- 已由目前版本取代
#### 提議新增項目 - 現已在 v3.0.0 實作
- ✅ **AI 導向內容**：完整整合 Microsoft Foundry（已完成）
- ✅ <strong>互動式教學課程</strong>：AI 實作工作坊實驗室（已完成）
- ✅ <strong>進階安全性模組</strong>：AI 專屬安全模式（已完成）
- ✅ <strong>效能最佳化</strong>：AI 工作負載調校策略（已完成）

### 版本 2.1.0（規劃中）- 部分內容已在 v3.0.0 實作
#### 次要強化項目 - 部分已在目前版本完成
- ✅ <strong>其他範例</strong>：AI 導向的部署情境（已完成）
- ✅ <strong>擴充常見問題集</strong>：AI 專屬問題與疑難排解（已完成）
- <strong>工具整合</strong>：強化 IDE 與編輯器整合指南
- ✅ <strong>監視功能擴充</strong>：AI 專屬監視與警示模式（已完成）

#### 仍規劃於未來版本推出
- <strong>行動裝置友善文件</strong>：提供適用於行動裝置學習的回應式設計
- <strong>離線存取</strong>：可下載的文件套件
- **強化 IDE 整合**：適用於 AZD + AI 工作流程的 VS Code 擴充功能
- <strong>社群儀表板</strong>：即時社群指標與貢獻追蹤

## 參與更新記錄

### 回報變更
對此存放庫做出貢獻時，請確保更新記錄項目包含：

1. <strong>版本號碼</strong>：遵循語意化版本編號（major.minor.patch）
2. <strong>日期</strong>：以 YYYY-MM-DD 格式標示發行或更新日期
3. <strong>類別</strong>：新增、變更、棄用、移除、修正、安全性
4. <strong>清楚的描述</strong>：簡潔描述變更內容
5. <strong>影響評估</strong>：說明變更對現有使用者的影響

### 變更類別

#### 新增
- 新功能、文件章節或功能
- 新範例、範本或學習資源
- 其他工具、指令碼或公用程式

#### 變更
- 修改現有功能或文件
- 提升清晰度或準確性的更新
- 重整內容或組織方式

#### 棄用
- 即將淘汰的功能或方法
- 預定移除的文件章節
- 已有更佳替代方案的方法

#### 移除
- 不再相關的功能、文件或範例
- 過時資訊或已棄用的方法
- 多餘或已整合的內容

#### 修正
- 修正文件或程式碼中的錯誤
- 解決回報的問題或疑難
- 提升準確度或功能

#### 安全性
- 與安全性相關的改進或修正
- 安全性最佳做法的更新
- 解決安全性弱點

### 語意化版本編號指南

#### 主要版本（X.0.0）
- 需要使用者採取行動的重大變更
- 內容或組織架構的重大重整
- 改變基本方法或方法論的變更

#### 次要版本 (X.Y.0)
- 新功能或新增內容
- 維持回溯相容性的增強功能
- 額外範例、工具或資源

#### 修補程式版本 (X.Y.Z)
- 錯誤修正
- 現有內容的小幅改進
- 說明與小幅增強

## 社群意見回饋與建議

我們積極鼓勵社群提供意見回饋，以改進此學習資源：

### 如何提供意見回饋
- **GitHub Issues**：回報問題或提出改進建議（歡迎提出 AI 相關問題）
- **Discord 討論**：分享想法並參與 Microsoft Foundry 社群交流
- **Pull Requests**：直接貢獻內容改進，尤其是 AI 範本與指南
- **Microsoft Foundry Discord**：參與 #Azure 頻道中的 AZD + AI 討論
- <strong>社群論壇</strong>：參與更廣泛的 Azure 開發人員討論

### 意見回饋類別
- **AI 內容準確性**：修正 AI 服務整合與部署資訊
- <strong>學習體驗</strong>：改進 AI 開發人員學習流程的建議
- **缺少的 AI 內容**：要求新增 AI 範本、模式或範例
- <strong>無障礙設計</strong>：針對不同學習需求提出改進
- **AI 工具整合**：改善 AI 開發工作流程整合的建議
- **正式環境 AI 模式**：企業 AI 部署模式的需求

### 回應承諾
- <strong>問題回覆</strong>：在回報問題後 48 小時內
- <strong>功能要求</strong>：在一週內評估
- <strong>社群貢獻</strong>：在一週內審查
- <strong>安全性問題</strong>：優先立即處理並加速回覆

## 維護時程

### 定期更新
- <strong>每月檢查</strong>：內容準確性與連結驗證
- <strong>每季更新</strong>：重大內容新增與改進
- <strong>每半年檢查</strong>：全面重整與增強
- <strong>年度發行版本</strong>：包含重大改進的主要版本更新

### 監控與品質保證
- <strong>自動化測試</strong>：定期驗證程式碼範例與連結
- <strong>整合社群意見回饋</strong>：定期納入使用者建議
- <strong>技術更新</strong>：與最新 Azure 服務和 azd 發行版本保持一致
- <strong>無障礙稽核</strong>：定期檢視是否符合包容性設計原則

## 版本支援政策

### 目前版本支援
- <strong>最新主要版本</strong>：提供完整支援與定期更新
- <strong>前一個主要版本</strong>：提供安全性更新與重大修正，為期 12 個月
- <strong>舊版</strong>：僅提供社群支援，不提供官方更新

### 移轉指南
發行主要版本時，我們會提供：
- <strong>移轉指南</strong>：逐步轉換指示
- <strong>相容性注意事項</strong>：重大變更的詳細資訊
- <strong>工具支援</strong>：協助移轉的指令碼或公用程式
- <strong>社群支援</strong>：專門解答移轉問題的論壇

---

<strong>導覽</strong>
- <strong>上一課</strong>：[學習指南](resources/study-guide.md)
- <strong>下一課</strong>：返回[主要 README](README.md)

<strong>隨時掌握最新資訊</strong>：關注此存放庫，以接收有關新發行版本及學習教材重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->