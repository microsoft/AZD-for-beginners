# AZD 初學者指南更新日誌

## 簡介

本更新日誌記錄 AZD For Beginners 儲存庫的所有重大變更、更新和改進。我們遵循語義化版本控制原則，並維護此日誌，幫助使用者了解不同版本之間的變更。

## 學習目標

閱讀此更新日誌後，你將會：
- 掌握新功能和新增內容的最新資訊
- 了解現有文件的改進
- 追蹤錯誤修正和更正，以確保準確性
- 了解學習材料隨時間的演變

## 學習成果

閱讀更新日誌條目後，你將能夠：
- 找出可供學習的新內容和資源
- 了解哪些章節已更新或改進
- 根據最新材料規劃學習路線
- 提供意見和建議，促進未來改進

## 版本歷史

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 擴充功能 1.0 現已正式推出

現時 `microsoft.foundry` 1.0 套件已 **正式推出，全面開放使用**, 有關消息已於 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)公佈。課程現時教授已正式推出的 GA 工作流程，而非即將推出的版本。開始使用時，請採用 AZD **1.37.0 或以上版本** 以及 `azd ext install microsoft.foundry`.

#### 本次課程更新提供的內容
- 英文指南以 GA 套件作為預設安裝方式，並說明其中七個各自獨立管理版本的核心擴充功能。
- 一篇 [託管代理逐步教學](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 涵蓋上游 Python Agent Framework Responses API 範例、目前的 uv、Python 3.13+、選擇新建/現有專案、重用模型，以及檢視 `azure.yaml`.
- 本機至雲端工作流程涵蓋 Agent Inspector 測試、Azure 模型呼叫費用、遠端程式碼建置、已部署服務的呼叫、雲端追蹤、部署預覽、記錄和診斷。
- 獨立的評估指南涵蓋產生和檢視資料集/評分準則、設定具名評估、註冊資產及檢查結果。舊版評估/最佳化指示僅作遷移歷史記錄，並非目前版本的基準。
- Foundry CI/CD 指南包括在執行器上安裝擴充功能、經驗證的部署、評估資產/存取，以及明確的品質關卡。
- 清理指南區分新建立和重用的 Foundry 專案。工作坊連結至獨立的 GA 練習，但不會取代其範例專用測試。
- 課程導覽、學習目標、設定先決條件、速查表、常見問題及學習指南均已反映 GA 工作流程。產生的翻譯不會經人手編輯。

#### 檢視範圍
- 以 GA 公告、所連結的 Microsoft Learn 指南及上游範例設定為依據。並未實際執行 Azure 資源佈建、部署、模型呼叫或評估。
- 套件正式推出不代表所有可選功能、獨立擴充功能或 SDK 均已正式推出，亦不代表範例已獲認證可用於正式生產環境。

### [v3.24.0]- 2026-11-04

#### 修正
- 修復英文課程導覽、已移動頁面的路徑、缺失的錨點及過時的外部參照，包括第 2 章連往生產環境 AI 指南的連結。
- 根據已發布的 AZD 1.37.2、agents 1.0.0-beta.23 和 evaluations 1.0.0-beta.2 檢視現行指南，並記錄獨立的 `azd ai eval` 工作流程及最佳化設定遷移。
- 修正不受支援的 CLI 旗標、身分驗證邊界、純文字環境/密鑰指南、基礎架構更新、模型設定及具破壞性的復原範例。
- 根據現行 AI Agents 範例更新工作坊，包括實際的掛鈎、設定輸入、評估測試、紅隊測試入口及可觀測性。
- 更正有關範例實作的說明，並修復相關的應用程式/基礎架構/設定問題。零售架構材料已明確標示為不同於完整可運作的應用程式。
- 還原 CodeQL 語言矩陣、為開發容器選用受支援的 Node.js 24，並讓設定驗證工具回報執行失敗的版本查詢指令。

#### 新增
- 僅適用於英文內容的離線連結/錨點檢查工具、回歸測試，以及同時以嚴格模式建置工作坊的文件工作流程。產生的翻譯及已翻譯圖片不包括在內。

#### 驗證範圍
- 原始碼、語法、設定、本機行為及網絡連結檢查，均不能證明可實際部署至 Azure，也不能確定配額、RBAC、區域模型可用性、收費、安全合規性或生產就緒程度。
- 以下較舊的條目為歷史記錄，並非現行指令或版本指引。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：版本時效更新
**此版本重新驗證課程，使其符合 `azd` `1.27.1` (2026 年 7 月，最新穩定版本) 及目前預覽版 AI 代理擴充功能 `azure.ai.agents` `1.0.0-beta.5`，並在 1.26.0、1.27.0 和 1.27.1 發布後更新所有「驗證依據」橫額.**

#### 變更
- **✅ 更新驗證基準** 由 `azd 1.25.6` (2026 年 6 月) 更新至 `azd 1.27.1` (2026 年 7 月) ，適用於根目錄 README、所有章節 README、第 1 章開發容器課程 (包括固定版本範例)、第 4 章自訂範本課程、第 5 章多代理課程及工作坊文件
- **🤖 更新第 2 章基準** 由 `azd 1.23.12` (2026 年 3 月) 更新至 `azd 1.27.1` ，涵蓋 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`及 `microsoft-foundry-integration.md`；驗證備註日期已更新至 2026-07-13
- **🧩 升級 AI 代理擴充功能** 由 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 升級至目前的 `1.0.0-beta.5` 版本，適用於第 2 章 README 及 `agents.md`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新為 `1.27.1`

#### 相關 azd 版本備註 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions 在 Flex Consumption 上支援 Go、 `azd config sub-filter` 按租戶篩選訂閱、獨立擴充功能套件 (`azd x pack --bundle`)，以及 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 直接在/中將 Azure AI Foundry 專案和代理建模 `azure.yaml` (無需 Bicep/無需 Terraform 的初始化)、App Service 容器部署支援 (`host: appservice` + `language: docker`)、直接 `-s/--source` 用於 `azd extension` 指令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 旗標適用於 `azd extension install`、預設從目錄/配額提示中排除已淘汰的模型，以及多項錯誤修正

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

#### 初學者內容補足 #2：範本編寫、開發容器、Pulumi、Azure DevOps、服務主體等
**此版本補足 azd 涵蓋範圍分析所發現的其餘中階內容缺口：如何編寫及發布自己的範本、可重現的開發容器/Codespaces 環境、Pulumi 基礎架構提供者、Azure DevOps CI/CD 逐步教學、服務主體身分驗證、主機選擇指南 (AKS/Spring Apps), `azd restore`/`azd package` 說明、掛鈎錯誤處理，以及團隊/共用環境的做法.**

#### 新增
- **🧱 第 4 章新課程** `docs/chapter-04-infrastructure/custom-templates.md` — 編寫自己的 azd 範本：所需結構 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 欄位、使用 `uniqueString()` 資源權杖和 `azd-env-name` 標籤將基礎架構參數化、使用 `azd init --template <local-path>`在本機測試、發布至 GitHub，以及提交至 Awesome AZD 圖集
- **📦 第 1 章新課程** `docs/chapter-01-foundation/dev-containers.md` — 使用 Dev Containers 和 GitHub Codespaces 建立可重現的 azd 環境：使用官方 `.devcontainer/devcontainer.json` 功能的最簡 `ghcr.io/azure/azure-dev/azd` 、特定語言的功能、適用於容器主機的 `docker-in-docker` ，以及適用於遠端登入的 `azd auth login --use-device-code` 設定
- **🧩 搭配 azd 使用 Pulumi** 中新增章節 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`、Pulumi 資料夾結構、對應至 azd 環境的堆疊、所需輸出/標籤，以及相同的 `azd up` / `azd down` 工作流程
- **🎯 主機選擇指南** 位於 `docs/chapter-04-infrastructure/provisioning.md` — 以適合初學者的方式比較 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`及 `springapp`，並提供何時選用 AKS 或 Azure Spring Apps 的指南
- **🛠️ Azure DevOps CI/CD 逐步教學** 位於 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`、使用工作負載身分聯盟的服務連線 (OIDC)、產生的 `azure-dev.yml`及變數群組設定
- **🔑 服務主體 (模式 4)** 已新增至 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`、非互動式 `azd auth login` 使用用戶端密鑰與聯盟/OIDC 認證的比較、使用時機及安全儲存認證的方法
- **🪝 掛鈎錯誤處理** 子章節位於 `docs/chapter-04-infrastructure/deployment-guide.md` — 結束代碼及 `set -e`, `continueOnError`、使用 `azd hooks run`獨立測試掛鈎、作業系統專用殼層，以及 `--debug`
- **👥 團隊 / 共用環境** 章節位於 `docs/chapter-03-configuration/configuration.md` — 存放於 `.azure/`的內容、應加入 gitignore 的內容、每位開發者的環境、 `azd env list`/`select`，以及在 CI/CD 中提供環境值
- **🧰 `azd restore` 及擴充 `azd package`** 的說明，位於 `resources/cheat-sheet.md` — 還原相依套件並建置可部署的成品，而不進行部署

#### 變更
- **🧭 第 4 章課程表** 已更新，加入新的「編寫自己的範本」課程 (第 3 課)
- **🧭 第 1 章課程表** 已更新，加入新的「Dev Containers 和 Codespaces」課程 (第 5 課)；導覽頁尾已連接 `bring-your-own-app.md` 與 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初學者內容補足：多代理實作課程、「自備應用程式」、Terraform 及 CI/CD 逐步教學
**此版本新增兩個實作課程，填補完整初學者指南中最大的缺口 (可部署的多代理逐步教學，以及將 azd 加入現有應用程式)，另加入適合初學者的掛鈎介紹、Terraform 搭配 azd 的章節、GitHub Actions 管線逐步教學、新預覽擴充功能的說明，以及明確的部署驗證清單.**

#### 新增
- **🤝 第 5 章新課程** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 完全以實作為主、可部署的雙代理逐步教學 (協調代理 + 專家代理) ，使用真實範本 (`contoso-creative-writer`)，涵蓋何時使用多代理、 `azd up` 工作流程、了解已部署的資源、跨代理追蹤、自訂及清理
- **📦 第 1 章新課程** `docs/chapter-01-foundation/bring-your-own-app.md` — 如何使用 `azd init` (「使用目前目錄中的程式碼」)將 azd 加入現有專案、了解 `azure.yaml` 及 `infra/`, `azd infra generate`、主機偵測，以及使用 `azd up`
- **🌐 搭配 azd 使用 Terraform** 章節已新增至 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` 資料夾結構、所需的 `AZURE_*` 輸出和 `azd-env-name` 標籤，以及相同的 `azd up` / `azd down` 工作流程 (填補了聲稱支援 Terraform 卻只展示 Bicep 的內容缺口)
- **⚙️ GitHub Actions 逐步操作指南** 載於 `docs/chapter-08-production/production-ai-practices.md` — 從 GitHub 儲存庫到自動部署： `azd pipeline config`、OIDC 聯合認證憑證 (毋須儲存密碼)、產生的 `azure-dev.yml`，以及密碼與變數的使用指引
- **🪝 面向初學者的「不熟悉 hooks？」入門介紹** 載於 `docs/chapter-04-infrastructure/deployment-guide.md` — 介紹 hook 是甚麼、hook 階段表、第一個簡單 hook，以及如何手動執行 hooks `azd hooks run`
- **✅ "部署驗證清單」** 新增至第 5 步 `docs/chapter-01-foundation/first-project.md` — 冒煙測試、健康端點檢查，以及明確的成功準則
- **🧩 面向新手的預覽版擴充功能說明** `azure.ai.skills` 及 `azure.ai.connections` (它們是甚麼，以及何時適合使用) 載於 `docs/chapter-08-production/production-ai-practices.md`

#### 已變更
- **🧭 第 5 章課程表** 已更正： `multi-agent-basics.md` 現為第 1 課 (唯一完全以實作為主的課程)，並清楚說明第 2 課位於第 6 章，而 Retail 情境是架構藍圖，並非一鍵即可套用的範本
- **🧭 第 1 章課程表** 現已加入新的「自備應用程式」課程 (第 4 課)
- **🔗 導覽頁尾** 已更新： `first-project.md` 現已連結至 `bring-your-own-app.md`

#### 已修正
- **🧱 填補了「提及支援但內容缺失」的 Terraform 缺口** — 課程此前提及支援 Terraform，卻沒有展示相關內容
- **🔀 更正了容易誤導的第 5 章交叉連結** 這些連結令人以為已有完整的多代理程式實作，但實際上只有架構藍圖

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

#### AZD 1.25.6 更新、完整代理程式生命週期命令及 Aspire 品牌更名
**此版本重新根據 `azd` `1.25.6` (2026 年 6 月版本) 及 `azure.ai.agents` `0.1.40-preview` 擴充功能重新驗證課程，並將 AI 指引由「建立代理程式骨架」擴展至完整的代理程式生命週期 (測試 → 評估 → 最佳化 → 檢視 → 刪除)，並介紹新的 `azure.ai.skills` 及 `azure.ai.connections` 預覽版擴充功能，同時註明產品品牌已由「.NET Aspire」更名為「Aspire」.**

#### 新增
- **🔁 完整的代理程式生命週期內容** 涵蓋文件中面向初學者及 AI 工程師的內容：
  - `docs/chapter-01-foundation/azd-basics.md` — 生命週期表 (建立骨架 → 測試 → 量度 → 改進 → 檢視 → 清理) 已新增至「擴充功能與 AI 命令」一節
  - `docs/chapter-08-production/production-ai-practices.md` — 新增「管理代理程式生命週期」一節，涵蓋 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
  - `resources/cheat-sheet.md` — 擴充 AI 代理程式命令，加入 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
- **🧩 新的預覽版擴充功能** 已加入文件： `azure.ai.skills` (可重複使用的代理程式技能) 及 `azure.ai.connections` (Foundry 連線) 已加入擴充功能表及速查表
- **⏱️ 回應時間指引** — `azd ai agent invoke` 範例現已註明會列印總延遲時間及首位元組時間
- **📌 版本橫幅** 已加入根目錄 README，指引學員參閱 `azd version` 及 `azd upgrade`

#### 已變更
- **✅ 驗證基準已更新** 由 `azd 1.23.12` (2026 年 3 月) 至 `azd 1.25.6` (2026 年 6 月) 涵蓋所有章節 README 及工作坊文件
- **🤖 第 2 章擴充功能說明** 已更新，從 `azure.ai.agents` `0.1.18-preview` 改為 `0.1.40-preview`
- **🧪 工作坊驗證範例** (`azd version` 輸出) 已更新至 `1.25.6`
- **🧭 README「azd 最新動態」"** 已更新，重點介紹端到端代理程式生命週期、新 AI 擴充功能，以及近期提升使用體驗的修正 (`azd init` 冪等性、 `azd auth login` 清除過期權杖、 `azd tool` 首次執行提示)
- **📖 第 2 章 agents.md (選項 4)** 現已引導學員使用部署後的生命週期命令，而非到此為止 `azd up`

#### 已修正
- **🏷️ 產品名稱** — 新增 Aspire 品牌更名說明 (「.NET Aspire」現簡稱「Aspire」)；azd 對 Aspire 的支援維持不變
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

#### 釐清初學者入門指引、驗證設定及完成 AZD 命令清理
**此版本承接 AZD 1.23 驗證檢查，進一步完善面向初學者的文件：釐清以 AZD 為先的驗證指引、新增本機設定驗證指令碼、根據即時 AZD CLI 核實重要命令，並移除變更記錄以外最後幾處過時的英文原始命令參照.**

#### 新增
- **🧪 初學者設定驗證指令碼** 使用 `validate-setup.ps1` 及 `validate-setup.sh` 讓學員可在開始第 1 章前確認所需工具是否齊備
- **✅ 設定驗證步驟** 已加入根目錄 README 及第 1 章 README，讓缺少的必要項目可在 `azd up`

#### 之前及早發現
- **🔐 初學者驗證指引** 現一致地以 `azd auth login` 作為 AZD 工作流程的主要驗證方式，並將 `az login` 列為可選項，除非直接使用 Azure CLI 命令
- **📚 第 1 章入門流程** 現已指引學員在安裝、驗證及首次部署前，先驗證本機設定
- **🛠️ 驗證器訊息** 現已清楚區分阻止操作的必要條件，與僅使用 AZD 的初學者流程中 Azure CLI 的可選警告
- **📖 設定、疑難排解及範例文件** 現已區分 AZD 必要驗證與可選的 Azure CLI 登入；此前兩者的介紹均欠缺背景說明

#### 已修正
- **📋 剩餘的英文原始命令參照** 已更新為目前的 AZD 格式，包括速查表中的 `azd config show` 及 `azd monitor --overview` 用於原意為 Azure 入口網站概覽指引的內容
- **🧭 第 1 章中對初學者的承諾** 已調整措辭，避免對所有範本及 Azure 資源都能保證零錯誤或回復行為作出過度承諾
- **🔎 即時 CLI 驗證** 已確認目前支援 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`，以及 `azd down --force --purge`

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
**此版本根據 `azd` `1.23.12`進行文件驗證檢查、更新過時的 AZD 命令範例、將 AI 模型指引更新至目前的預設值，並擴展工作坊指引，不再只支援 GitHub Codespaces，亦支援開發容器及本機複製的儲存庫.**

#### 新增
- **✅ 核心章節及工作坊文件中的驗證說明** 明確列出已測試的 AZD 基準，供使用較新或較舊 CLI 版本的學員參考
- **⏱️ 部署逾時指引** 適用於使用 `azd deploy --timeout 1800`
- **🔎 部署需時較長的 AI 應用程式** 擴充功能檢視步驟 `azd extension show azure.ai.agents` 並加入 AI 工作流程文件中的
- **🌐 擴展工作坊環境指引** 涵蓋 GitHub Codespaces、開發容器及透過 MkDocs 使用本機複製的儲存庫

#### 已變更
- **📚 章節入門 README** 現一致註明已根據 `azd 1.23.12` 進行驗證，涵蓋基礎、設定、基礎架構、多代理程式、部署前、疑難排解及正式環境各部分
- **🛠️ AZD 命令參照** 已在文件中更新為目前格式：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 或 `azd env get-value(s)` 視乎情況而定
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 適用於原意為 Application Insights 概覽的內容
- **🧪 佈建預覽範例** 已簡化為目前支援的用法，例如 `azd provision --preview` 及 `azd provision --preview -e production`
- **🧭 工作坊流程** 已更新，讓學員可在 Codespaces、開發容器或本機複製的儲存庫中完成實驗，不再假設只能使用 Codespaces
- **🔐 驗證指引** 現優先採用 `azd auth login` 處理 AZD 工作流程，並將 `az login` 列為直接使用 Azure CLI 命令時的可選項

#### 已修正
- **🪟 Windows 安裝命令** 已統一採用目前的 `winget` 安裝指南中的套件大小寫格式
- **🐧 Linux 安裝指引** 已更正，避免提供不受支援的發行版專屬 `azd` 套件管理員指示，並在適當情況下改為指向發佈資產
- **📦 AI 模型範例** 已由較舊的預設值，例如 `gpt-35-turbo` 及 `text-embedding-ada-002` 更新為目前範例，例如 `gpt-4.1-mini`, `gpt-4.1`，以及 `text-embedding-3-large`
- **📋 部署及診斷程式碼片段** 已更正，改用目前的環境及狀態命令，涵蓋記錄、指令碼及疑難排解步驟
- **⚙️ GitHub Actions 指引** 已由 `Azure/setup-azd@v1.0.0` 更新為 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 同意指引** 已由 `azd mcp consent` 更新為 `azd copilot consent list`

#### 已改進
- **🧠 AI 章節指引** 現更清楚說明受預覽狀態影響的 `azd ai` 行為、租戶專屬登入、目前的擴充功能用法，以及更新後的模型部署建議
- **🧪 工作坊指引** 現採用更貼近實際的版本範例，並以更清晰的環境設定措辭說明實作練習
- **📈 正式環境及疑難排解文件** 現更符合目前的監控、備用模型及成本層級範例

#### 已更新檔案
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

#### AZD AI CLI 命令、內容驗證及範本擴展
**此版本新增 `azd ai`, `azd extension`，並 `azd mcp` 涵蓋所有 AI 相關章節的命令，修正 agents.md 中失效的連結和已棄用程式碼、更新速查表，並全面改寫 Example Templates 一節，加入經驗證的描述和新的 Azure AI AZD 範本.**

#### 新增
- **🤖 AZD AI CLI 涵蓋範圍** 涵蓋 7 個檔案 (此前只在第 8 章提及):
  - `docs/chapter-01-foundation/azd-basics.md` — 新增「Extensions and AI Commands」一節，介紹 `azd extension`, `azd ai agent init`及 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 選項 4： `azd ai agent init` 並附比較表 (範本與 manifest 方案)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — 「AZD Extensions for Foundry」和「Agent-First Deployment」小節
  - `docs/chapter-05-multi-agent/README.md` — 快速入門現在展示範本和以 manifest 為基礎的部署路徑
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 部署一節現在包括 `azd ai agent init` 選項
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — 「AZD AI Extension Commands for Diagnostics」小節
  - `resources/cheat-sheet.md` — 新增「AI & Extensions Commands」一節，包含 `azd extension`, `azd ai agent init`, `azd mcp`及 `azd infra generate`
- **📦 新增 AZD AI 範例範本** 位於 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — 使用 Blazor WebAssembly、Semantic Kernel 和語音聊天支援的 .NET RAG 聊天應用程式
  - **azure-search-openai-demo-java** — 使用 Langchain4J 和 ACA 的 Java RAG 聊天應用程式/AKS 部署選項
  - **contoso-creative-writer** — 使用 Azure AI Agent Service、Bing Grounding 和 Prompty 的多代理創意寫作應用程式
  - **serverless-chat-langchainjs** — 使用 Azure Functions + LangChain.js + Cosmos DB 的無伺服器 RAG，並支援 Ollama 本機開發
  - **chat-with-your-data-solution-accelerator** — 企業級 RAG 加速器，具備管理員入口網站、Teams 整合和 PostgreSQL/Cosmos DB 選項
  - **azure-ai-travel-agents** — 多代理 MCP 協調參考應用程式，伺服器使用 .NET、Python、Java 和 TypeScript
  - **azd-ai-starter** — 精簡的 Azure AI 基礎結構 Bicep 入門範本
  - **🔗 Awesome AZD AI Gallery 連結** — 參考 [awesome-azd AI Gallery](https://azure.github.io/awesome-azd/?tags=ai) (80 多個範本)

#### 已修正
- **🔗 agents.md 導覽**: 上一頁/下一頁連結現在與第 2 章 README 的課程次序一致 (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md 失效連結**: `production-ai-practices.md` 已修正 `../chapter-08-production/production-ai-practices.md` (3 處)
- **📦 agents.md 已棄用程式碼**: 已將 `opencensus` 替換為 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 無效 API**: 已將 `max_tokens` 從 `create_agent()` 移至 `create_run()` 作為 `max_completion_tokens`
- **🔢 agents.md 權杖計數**: 已將粗略的 `len//4` 估算替換為 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 已將服務從「Cognitive Search + App Service」修正為「Azure AI Search + Azure Container Apps」 (預設主機於 2024 年 10 月變更)
- **contoso-chat**: 已更新描述，提及 Azure AI Foundry + Prompty，以配合存放庫的實際標題和技術堆疊

#### 已移除
- **ai-document-processing**: 已移除無法運作的範本參考 (存放庫無法公開存取，也不是 AZD 範本)

#### 已改善
- **📝 agents.md 練習**: 練習 1 現在會顯示預期輸出和 `azd monitor` 步驟；練習 2 加入完整的 `FunctionTool` 註冊程式碼；練習 3 以具體的 `prepdocs.py` 命令取代含糊的指引
- **📚 agents.md 資源**: 已將文件連結更新為目前的 Azure AI Agent Service 文件和快速入門
- **📋 agents.md 下一步表格**: 已加入 AI Workshop Lab 連結，涵蓋完整章節內容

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
- <strong>課程地圖表格</strong>: 加入直接課程連結、所需時間估算和複雜度評級
- <strong>資料夾清理</strong>: 已移除多餘的舊資料夾 (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- <strong>連結驗證</strong>: 已驗證課程地圖表格中 21 個以上的內部連結

### [v3.16.0] - 2026-02-05

#### 產品名稱更新
**此版本將產品名稱更新為 Microsoft 目前採用的品牌名稱.**

#### 已變更
- **Microsoft Foundry → Microsoft Foundry**: 已更新所有非翻譯檔案中的參照
- **Azure AI Agent Service → Foundry Agents**: 已更新服務名稱以反映目前的品牌名稱

#### 已更新的檔案
- `README.md` - 課程主頁
- `changelog.md` - 版本歷程
- `course-outline.md` - 課程結構
- `docs/chapter-02-ai-development/agents.md` - AI 代理指南
- `examples/README.md` - 範例文件
- `workshop/README.md` - 工作坊主頁
- `workshop/docs/index.md` - 工作坊索引
- `workshop/docs/instructions/*.md` - 所有工作坊指示檔案

---

### [v3.15.0] - 2026-02-05

#### 存放庫重大重組：以章節命名資料夾
**此版本將文件重組至專屬章節資料夾，方便導覽.**

#### 資料夾重新命名
舊資料夾已替換為附有章節編號的資料夾：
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
- **📚 章節 README 檔案**: 在每個章節資料夾建立 README.md，內容包括：
  - 學習目標和所需時間
  - 附有說明的課程表格
  - 快速入門命令
  - 前往其他章節的導覽

#### 已變更
- **🔗 已更新所有內部連結**: 已更新所有文件檔案中的 78 條以上路徑
- **🗺️ 主 README.md**: 已更新課程地圖，採用新的章節結構
- **📝 examples/README.md**: 已更新指向章節資料夾的交叉參照

#### 已移除
- 舊資料夾結構 (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 存放庫重組：章節導覽
**此版本新增章節導覽 README 檔案 (已由 v3.15.0 取代).**

---

### [v3.13.0] - 2026-02-05

#### 全新 AI 代理指南
**此版本新增完整指南，介紹如何使用 Azure Developer CLI 部署 AI 代理.**

#### 新增
- **🤖 docs/microsoft-foundry/agents.md**: 完整指南涵蓋：
  - AI 代理的定義，以及與聊天機械人的分別
  - 三個快速入門代理範本 (Foundry Agents、Prompty、RAG)
  - 代理架構模式 (單一代理、RAG、多代理)
  - 工具設定和自訂
  - 監控和指標追蹤
  - 成本考量和最佳化
  - 常見疑難排解情況
  - 三個附有成功準則的實作練習

#### 內容結構
- <strong>簡介</strong>: 適合初學者的代理概念
- <strong>快速入門</strong>: 使用以下項目部署代理： `azd init --template get-started-with-ai-agents`
- <strong>架構模式</strong>: 代理模式的視覺圖示
- <strong>設定</strong>: 工具設定和環境變數
- <strong>監控</strong>: Application Insights 整合
- <strong>練習</strong>: 循序漸進的實作學習 (每項 20 至 45 分鐘)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 環境更新
**此版本更新開發容器設定，加入現代化工具和更佳預設值，改善 AZD 學習體驗.**

#### 已變更
- **🐳 基礎映像**: 已從 `python:3.12-bullseye` 更新為 `python:3.12-bookworm` (最新 Debian 穩定版)
- **📛 容器名稱**: 為求清晰，已將名稱從「Python 3」改為「AZD for Beginners」

#### 新增
- **🔧 新的 Dev Container 功能**:
  - `azure-cli` 並啟用 Bicep 支援
  - `node:20` (適用於 AZD 範本的 LTS 版本)
  - `github-cli` 用於範本管理
  - `docker-in-docker` 用於容器應用程式部署

- **🔌 連接埠轉送**: 已預先設定常用開發連接埠：
  - 8000 (MkDocs 預覽)
  - 3000 (網頁應用程式)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 新的 VS Code 擴充功能**:
  - `ms-python.vscode-pylance` - 增強 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions 支援
  - `ms-azuretools.vscode-docker` - Docker 支援
  - `ms-azuretools.vscode-bicep` - Bicep 語言支援
  - `ms-azure-devtools.azure-resource-groups` - Azure 資源管理
  - `yzhang.markdown-all-in-one` - Markdown 編輯
  - `DavidAnson.vscode-markdownlint` - Markdown 檢查
  - `bierner.markdown-mermaid` - Mermaid 圖表支援
  - `redhat.vscode-yaml` - YAML 支援 (適用於 azure.yaml)
  - `eamodio.gitlens` - Git 視覺化
  - `mhutchie.git-graph` - Git 歷程

- **⚙️ VS Code 設定**: 新增 Python 解譯器、儲存時格式化和修剪空白字元的預設設定

- **📦 已更新 requirements-dev.txt**:
  - 新增 MkDocs minify 外掛程式
  - 新增 pre-commit，以提升程式碼品質
  - 新增 Azure SDK 套件 (azure-identity、azure-mgmt-resource)

#### 已修正
- <strong>建立後命令</strong>: 現在會在容器啟動時驗證 AZD 和 Azure CLI 是否已安裝

---

### [v3.11.0] - 2026-02-05

#### 全面改進初學者適用的 README
**此版本大幅改善 README.md，令初學者更容易上手，並為 AI 開發人員新增重要資源.**

#### 新增
- **🆚 Azure CLI 與 AZD 比較**: 清楚解釋何時使用各工具，並附上實用範例
- **🌟 Awesome AZD 連結**: 社群範本庫和貢獻資源的直接連結：
  - [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) - 200 多個可即時部署的範本
  - [提交範本](https://github.com/Azure/awesome-azd/issues) - 社群貢獻
- **🎯 快速入門指南**: 精簡的三步入門章節 (安裝 → 登入 → 部署)
- **📊 按經驗導覽表**: 清楚指引不同經驗的開發人員從何開始

#### 已變更
- **README 結構**: 重新編排內容，以循序漸進地呈現資訊——先列出重要內容
- <strong>簡介一節</strong>: 重新撰寫，向完全初學者解釋「The Magic of `azd up`」
- <strong>已移除重複內容</strong>: 已刪除重複的疑難排解一節
- <strong>疑難排解指令</strong>：修正 `azd logs` 引用，改為使用有效的 `azd monitor --logs`

#### 已修正
- **🔐 驗證指令**：在 cheat-sheet.md 加入 `azd auth login` 和 `azd auth logout`
- <strong>無效指令引用</strong>：從 README 疑難排解章節移除剩餘的 `azd logs`

#### 備註
- <strong>範圍</strong>：變更已套用至主 README.md 和 resources/cheat-sheet.md
- <strong>目標讀者</strong>：改進內容專為 AZD 新手而設

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 指令準確性更新
**此版本修正文件中不存在的 AZD 指令，確保所有程式碼範例均使用有效的 Azure Developer CLI 語法。**

#### 已修正
- **🔧 移除不存在的 AZD 指令**：全面審核並修正無效指令：
  - `azd logs`（不存在）→ 替換為 `azd monitor --logs` 或 Azure CLI 替代指令
  - `azd service` 子命令（不存在）→ 替換為 `azd show` 和 Azure CLI
  - `azd infra import/export/validate`（不存在）→ 移除或替換為有效的替代項目
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 旗標（不存在）→ 移除
  - `azd provision --what-if/--rollback` 旗標（不存在）→ 更新為使用 `--preview`
  - `azd config validate`（不存在）→ 替換為 `azd config list`
  - `azd info`、`azd history`、`azd metrics`（不存在）→ 移除

- **📚 已修正指令的檔案**：
  - `resources/cheat-sheet.md`：大幅改寫指令參考
  - `docs/deployment/deployment-guide.md`：修正回復和部署策略
  - `docs/troubleshooting/debugging.md`：修正記錄分析章節
  - `docs/troubleshooting/common-issues.md`：更新疑難排解指令
  - `docs/troubleshooting/ai-troubleshooting.md`：修正 AZD 偵錯章節
  - `docs/getting-started/azd-basics.md`：修正監控指令
  - `docs/getting-started/first-project.md`：更新監控和偵錯範例
  - `docs/getting-started/installation.md`：修正說明和版本範例
  - `docs/pre-deployment/application-insights.md`：修正記錄檢視指令
  - `docs/pre-deployment/coordination-patterns.md`：修正代理程式偵錯指令

- **📝 版本參考已更新**：
  - `docs/getting-started/installation.md`：將硬編碼的 `1.5.0` 版本改為通用的 `1.x.x`，並加入發行版本連結

#### 已變更
- <strong>回復策略</strong>：更新文件以使用 Git 回復（AZD 沒有原生回復功能）
- <strong>記錄檢視</strong>：將 `azd logs` 引用替換為 `azd monitor --logs`、`azd monitor --live` 和 Azure CLI 指令
- <strong>效能章節</strong>：移除不存在的平行／增量部署旗標，並提供有效的替代方案

#### 技術詳情
- **有效的 AZD 指令**：`init`、`up`、`auth`、`deploy`、`down`、`provision`、`publish`、`completion`、`config`、`env`、`show`、`version`、`monitor`
- **有效的 azd monitor 旗標**：`--live`、`--logs`、`--overview`
- <strong>已移除的功能</strong>：`azd logs`、`azd service`、`azd infra import/export/validate`、`azd history`、`azd metrics`、`azd info`、`azd config validate`

#### 備註
- <strong>驗證</strong>：已根據 Azure Developer CLI v1.23.x 驗證指令

---

### [v3.9.0] - 2026-02-05

#### 工作坊完成及文件品質更新
**此版本完成互動式工作坊模組、修正所有失效的文件連結，並提升使用 Microsoft AZD 的 AI 開發人員整體內容品質。**

#### 新增
- **📝 CONTRIBUTING.md**：新增貢獻指引文件，內容包括：
  - 清晰說明如何回報問題及提出變更建議
  - 新增內容的文件標準
  - 程式碼範例指引和提交訊息慣例
  - 社群參與資訊

#### 已完成
- **🎯 工作坊模組 7（總結）**：全面完成總結模組，內容包括：
  - 工作坊成果的全面摘要
  - 涵蓋 AZD、範本和 Microsoft Foundry 的關鍵概念掌握情況章節
  - 延續學習旅程的建議
  - 設有難度評級的工作坊挑戰練習
  - 社群意見回饋和支援連結

- **📚 工作坊模組 3（解構）**：更新學習目標，內容包括：
  - 啟用 GitHub Copilot 搭配 MCP 伺服器的指引
  - AZD 範本資料夾結構概念
  - 基礎架構即程式碼（Bicep）組織模式
  - 實作實驗指示

- **🔧 工作坊模組 6（拆除）**：已完成，內容包括：
  - 資源清理和成本管理目標
  - 使用 `azd down` 安全地解除佈建基礎架構
  - 復原軟刪除認知服務的指引
  - 使用 GitHub Copilot 和 Azure Portal 進行額外探索的提示

#### 已修正
- **🔗 修正失效連結**：修正 15 個以上失效的內部文件連結：
  - `docs/ai-foundry/ai-model-deployment.md`：修正指向 microsoft-foundry-integration.md 的路徑
  - `docs/troubleshooting/ai-troubleshooting.md`：修正 ai-model-deployment.md 和 production-ai-practices.md 的路徑
  - `docs/getting-started/first-project.md`：以 deployment-guide.md 取代不存在的 cicd-integration.md
  - `examples/retail-scenario.md`：修正 FAQ 和疑難排解指南的路徑
  - `examples/container-app/microservices/README.md`：修正課程首頁和部署指南的路徑
  - `resources/faq.md` 和 `resources/glossary.md`：更新 AI 章節參考
  - `course-outline.md`：修正講師指南和 AI 工作坊實驗的參考

- **📅 工作坊狀態橫幅**：將「Under Construction」更新為工作坊進行中狀態，日期為 2026 年 2 月

- **🔗 工作坊導覽**：修正工作坊 README.md 中指向不存在的 lab-1-azd-basics 資料夾的失效導覽連結

#### 已變更
- <strong>工作坊介紹</strong>：移除「under construction」警告；工作坊現已完成並可供使用
- <strong>導覽一致性</strong>：確保所有工作坊模組都有適當的模組間導覽
- <strong>學習路徑參考</strong>：更新章節交叉參考，使用正確的 microsoft-foundry 路徑

#### 已驗證
- ✅ 所有英文 Markdown 檔案均有有效的內部連結
- ✅ 工作坊模組 0-7 均已完成並包含學習目標
- ✅ 章節和模組之間的導覽運作正常
- ✅ 內容適合使用 Microsoft AZD 的 AI 開發人員
- ✅ 全文維持適合初學者的用語和結構
- ✅ CONTRIBUTING.md 為社群貢獻者提供清晰指引

#### 技術實作
- <strong>連結驗證</strong>：自動化 PowerShell 指令碼已驗證所有 .md 內部連結
- <strong>內容審核</strong>：人工檢視工作坊完整度及是否適合初學者
- <strong>導覽系統</strong>：套用一致的章節和模組導覽模式

#### 備註
- <strong>範圍</strong>：變更僅套用至英文文件
- <strong>翻譯</strong>：此版本未更新翻譯資料夾（自動翻譯稍後會同步）
- <strong>工作坊時長</strong>：完整工作坊現提供 3-4 小時的實作學習

---

### [v3.8.0] - 2025-11-19

#### 進階文件：監控、安全性和多代理程式模式
**此版本新增關於 Application Insights 整合、驗證模式和正式環境部署多代理程式協調的全面 A 級課程。**

#### 新增
- **📊 Application Insights 整合課程**：位於 `docs/pre-deployment/application-insights.md`：
  - 以 AZD 為核心的部署並自動佈建
  - Application Insights + Log Analytics 的完整 Bicep 範本
  - 採用自訂遙測的可執行 Python 應用程式（1,200 行以上）
  - AI/LLM 監控模式（Microsoft Foundry Models 權杖／成本追蹤）
  - 6 個 Mermaid 圖表（架構、分散式追蹤、遙測流程）
  - 3 個實作練習（警示、儀表板、AI 監控）
  - Kusto 查詢範例和成本最佳化策略
  - 即時指標串流和即時偵錯
  - 40-50 分鐘學習時間，涵蓋可用於正式環境的模式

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
  - 3 個專用代理程式實作（研究、撰寫、編輯）
  - 整合 Service Bus 進行訊息佇列處理
  - 使用 Cosmos DB 管理分散式系統狀態
  - 6 個展示代理程式互動的 Mermaid 圖表
  - 3 個進階練習（逾時處理、重試邏輯、斷路器）
  - 成本明細（每月 $240-565）及最佳化策略
  - 整合 Application Insights 進行監控

#### 已增強
- <strong>部署前章節</strong>：現已包含全面的監控和協調模式
- <strong>開始使用章節</strong>：新增專業驗證模式
- <strong>正式環境就緒度</strong>：完整涵蓋從安全性到可觀測性的內容
- <strong>課程大綱</strong>：更新內容以在第 3 章和第 6 章參照新課程

#### 已變更
- <strong>學習進程</strong>：在整個課程中更完善地整合安全性和監控
- <strong>文件品質</strong>：新課程均維持一致的 A 級標準（95-97%）
- <strong>正式環境模式</strong>：完整涵蓋企業部署的端對端流程

#### 已改進
- <strong>開發人員體驗</strong>：提供從開發到正式環境監控的清晰路徑
- <strong>安全性標準</strong>：採用專業的驗證和機密管理模式
- <strong>可觀測性</strong>：完整整合 Application Insights 與 AZD
- **AI 工作負載**：為 Microsoft Foundry Models 和多代理程式系統提供專門監控

#### 已驗證
- ✅ 所有課程均包含完整可執行程式碼（並非程式碼片段）
- ✅ 提供供視覺學習使用的 Mermaid 圖表（3 個課程共 19 個）
- ✅ 提供含驗證步驟的實作練習（共 9 個）
- ✅ 可透過 `azd up` 部署的正式環境就緒 Bicep 範本
- ✅ 成本分析和最佳化策略
- ✅ 疑難排解指南和最佳做法
- ✅ 附有驗證指令的知識檢查點

#### 文件評級結果
- **docs/pre-deployment/application-insights.md**：- 全面的監控指南
- **docs/getting-started/authsecurity.md**：- 專業的安全性模式
- **docs/pre-deployment/coordination-patterns.md**：- 進階多代理程式架構
- <strong>整體新增內容</strong>：- 維持一致的高品質標準

#### 技術實作
- **Application Insights**：Log Analytics + 自訂遙測 + 分散式追蹤
- <strong>驗證</strong>：受控識別 + Key Vault + RBAC 模式
- <strong>多代理程式</strong>：Service Bus + Cosmos DB + Container Apps + 協調
- <strong>監控</strong>：即時指標 + Kusto 查詢 + 警示 + 儀表板
- <strong>成本管理</strong>：取樣策略、保留原則、預算控制

### [v3.7.0] - 2025-11-19

#### 文件品質改進及全新 Microsoft Foundry Models 範例
**此版本提升整個存放庫的文件品質，並新增完整的 Microsoft Foundry Models 部署範例，配備 gpt-4.1 聊天介面。**

#### 新增
- **🤖 Microsoft Foundry Models 聊天範例**：在 `examples/azure-openai-chat/` 中提供完整的 gpt-4.1 部署及可執行實作：
  - 完整的 Microsoft Foundry Models 基礎架構（gpt-4.1 模型部署）
  - 附有對話記錄的 Python 命令列聊天介面
  - 整合 Key Vault 以安全儲存 API 金鑰
  - 權杖使用量追蹤和成本估算
  - 速率限制和錯誤處理
  - 全面的 README，附有 35-45 分鐘部署指南
  - 11 個可用於正式環境的檔案（Bicep 範本、Python 應用程式、設定）
- **📚 文件練習**：在設定指南中新增實作練習：
  - 練習 1：多環境設定（15 分鐘）
  - 練習 2：機密管理練習（10 分鐘）
  - 清晰的成功準則和驗證步驟
- **✅ 部署驗證**：在部署指南中新增驗證章節：
  - 健康狀態檢查程序
  - 成功準則檢查清單
  - 所有部署指令的預期輸出
  - 疑難排解快速參考

#### 已增強
- **examples/README.md**：提升至 A 級品質（93%）：
  - 在所有相關章節加入 azure-openai-chat
  - 將本機範例數量由 3 個更新為 4 個
  - 加入 AI 應用程式範例表格
  - 整合至中階使用者快速入門
  - 加入 Microsoft Foundry 範本章節
  - 更新比較矩陣和技術探索章節
- <strong>文件質素</strong>: 有所提升，達到 B+ (87%) → A- (92%) （涵蓋 docs 資料夾）：
  - 為重要指令範例加入預期輸出
  - 加入設定變更的驗證步驟
  - 透過實用練習加強動手學習

#### 變更
- <strong>學習進程</strong>: 為中級學習者更妥善地整合 AI 範例
- <strong>文件結構</strong>: 加入更具行動性的練習，並列明清晰成果
- <strong>驗證程序</strong>: 為重要工作流程加入明確的成功準則

#### 改進
- <strong>開發者體驗</strong>: 部署 Microsoft Foundry Models 現需 35–45 分鐘 (複雜替代方案則需 60–90 分鐘)
- <strong>成本透明度</strong>: 清晰的成本估算 ($50-200/月) 適用於 Microsoft Foundry Models 範例
- <strong>學習路徑</strong>: AI 開發者可透過 azure-openai-chat 找到清晰的入門途徑
- <strong>文件標準</strong>: 統一提供預期輸出及驗證步驟

#### 已驗證
- ✅ Microsoft Foundry Models 範例功能完整，並可正常運作 `azd up`
- ✅ 全部 11 個實作檔案的語法均正確
- ✅ README 指示與實際部署體驗一致
- ✅ 已更新 8 個以上位置的文件連結
- ✅ 範例索引準確反映 4 個本機範例
- ✅ 表格中沒有重複的外部連結
- ✅ 所有導覽參照均正確

#### 技術實作
- **Microsoft Foundry Models 架構**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 支援 Managed Identity，並將密碼存放在 Key Vault
- <strong>監察</strong>: 整合 Application Insights
- <strong>成本管理</strong>: 追蹤 Token 並最佳化用量
- <strong>部署</strong>: 一條 `azd up` 指令即可完成整個設定

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署範例
**此版本透過 Azure Developer CLI 推出全面且適合正式環境使用的容器應用程式部署範例 (AZD)，並附有完整文件，亦已整合至學習路徑.**

#### 新增
- **🚀 Container App 範例**: 新增本機範例，位於 `examples/container-app/`:
  - [主指南](examples/container-app/README.md)：全面介紹容器化部署、快速入門、正式環境及進階模式
  - [簡易 Flask API](../../examples/container-app/simple-flask-api)適合初學者的 REST API，具備縮減至零、健康探測、監察及疑難排解功能
  - [微服務架構](../../examples/container-app/microservices)適合正式環境使用的多服務部署 (API 閘道、Product、Order、User、Notification)、非同步訊息、Service Bus、Cosmos DB、Azure SQL、分散式追蹤、藍綠部署/金絲雀部署
- <strong>最佳實務</strong>: 容器化工作負載的安全性、監察、成本最佳化及 CI/CD 指引
- <strong>程式碼範例</strong>: 完整 `azure.yaml`、Bicep 範本，以及多種語言的服務實作 (Python、Node.js、C#、Go)
- <strong>測試及疑難排解</strong>: 端對端測試情境、監察指令及疑難排解指引

#### 變更
- **README.md**: 已更新，於「本機範例 - 容器應用程式」下展示並連結新的 container app 範例
- **examples/README.md**: 已更新以突顯 container app 範例、加入比較矩陣項目，並更新技術/架構參照
- <strong>課程大綱及學習指南</strong>: 已更新相關章節，加入新的 container app 範例及部署模式

#### 已驗證
- ✅ 所有新範例均可使用 `azd up` 部署，並遵循最佳實務
- ✅ 已更新文件交叉連結及導覽
- ✅ 範例涵蓋初階至進階情境，包括正式環境微服務

#### 備註
- <strong>範圍</strong>: 僅限英文文件及範例
- <strong>後續工作</strong>: 在日後版本加入更多進階容器模式及 CI/CD 自動化

### [v3.5.0] - 2025-11-19

#### 產品重新命名：Microsoft Foundry
**此版本將所有英文文件中的產品名稱由「Microsoft Foundry」全面改為「Microsoft Foundry」，以反映 Microsoft 官方重新命名.**

#### 變更
- **🔄 產品名稱更新**: 將產品名稱由「Microsoft Foundry」全面改為「Microsoft Foundry」
  - 已更新英文文件中位於 `docs/` 資料夾
  - 的所有參照。資料夾已重新命名： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 檔案已重新命名： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 共更新 7 個文件檔案中的 23 項內容參照

- **📁 資料夾結構變更**:
  - `docs/ai-foundry/` 已重新命名為 `docs/microsoft-foundry/`
  - 已更新所有交叉參照，以反映新的資料夾結構
  - 已驗證所有文件中的導覽連結

- **📄 檔案重新命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已更新所有內部連結，以指向新檔名

#### 已更新的檔案
- <strong>章節文件</strong> (7 個檔案):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新 3 個導覽連結
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 更新 4 項產品名稱參照
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 已使用 Microsoft Foundry (（於先前更新中）)
  - `docs/microsoft-foundry/production-ai-practices.md` - 更新 3 項參照 (概覽、社群意見、文件)
  - `docs/getting-started/azd-basics.md` - 更新 4 個交叉參照連結
  - `docs/getting-started/first-project.md` - 更新 2 個章節導覽連結
  - `docs/getting-started/installation.md` - 更新 2 個下一章節連結
  - `docs/troubleshooting/ai-troubleshooting.md` - 更新 3 項參照 (導覽、Discord 社群)
  - `docs/troubleshooting/common-issues.md` - 更新 1 個導覽連結
  - `docs/troubleshooting/debugging.md` - 更新 1 個導覽連結

- <strong>課程結構檔案</strong> (2 個檔案):
  - `README.md` - 更新 17 項參照 (課程概覽、章節標題、範本部分、社群心得)
  - `course-outline.md` - 更新 14 項參照 (概覽、學習目標、章節資源)

#### 已驗證
- ✅ 英文文件中不再有任何「ai-foundry」資料夾路徑參照
- ✅ 英文文件中不再有任何「Microsoft Foundry」產品名稱參照
- ✅ 新資料夾結構中的所有導覽連結均可正常使用
- ✅ 已成功完成檔案及資料夾重新命名
- ✅ 已驗證章節之間的交叉參照

#### 備註
- <strong>範圍</strong>: 變更僅套用於 `docs/` 資料夾內的英文文件
- <strong>翻譯</strong>: 翻譯資料夾 (`translations/`) 此版本未作更新
- <strong>工作坊</strong>: 工作坊教材 (`workshop/`) 此版本未作更新
- <strong>範例</strong>: 範例檔案可能仍使用舊名稱 (將於日後更新處理)
- <strong>外部連結</strong>: 外部 URL 及 GitHub 儲存庫參照維持不變

#### 貢獻者遷移指南
如果你的本機分支或文件仍參照舊結構：
1. 更新資料夾參照： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新檔案參照： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替換產品名稱：「Microsoft Foundry」→「Microsoft Foundry」
4. 驗證所有內部文件連結仍可正常使用

---

### [v3.4.0] - 2025-10-24

#### 基礎架構預覽及驗證功能改進
**此版本全面支援 Azure Developer CLI 的全新預覽功能，並提升工作坊使用體驗.**

#### 新增
- **🧪 azd provision --preview 功能文件**: 全面介紹全新的基礎架構預覽功能
  - 在速查表中加入指令參照及使用範例
  - 在佈建指南中詳細介紹整合方式、使用情境及優點
  - 整合部署前檢查，讓部署驗證更安全
  - 更新入門指南，採用安全優先的部署實務
- **🚧 工作坊狀態橫幅**: 以專業 HTML 橫幅顯示工作坊開發狀態
  - 採用漸層設計及施工標示，清晰傳達資訊
  - 顯示最後更新時間，提升透明度
  - 適用於各類裝置的流動裝置自適應設計

#### 加強
- <strong>基礎架構安全</strong>: 在整個部署文件中整合預覽功能
- <strong>部署前驗證</strong>: 自動化指令碼現已加入基礎架構預覽測試
- <strong>開發者工作流程</strong>: 更新指令順序，將預覽納入最佳實務
- <strong>工作坊體驗</strong>: 清晰告知使用者內容的開發狀態及預期

#### 變更
- <strong>部署最佳實務</strong>: 現建議採用預覽優先的工作流程
- <strong>文件流程</strong>: 將基礎架構驗證安排在學習流程的較前部分
- <strong>工作坊展示</strong>: 以專業方式清晰傳達狀態及開發時間表

#### 改進
- <strong>安全優先方針</strong>: 現在可在部署前驗證基礎架構變更
- <strong>團隊協作</strong>: 可分享預覽結果以供審閱及核准
- <strong>成本意識</strong>: 佈建前更了解資源成本
- <strong>風險緩解</strong>: 透過預先驗證減少部署失敗

#### 技術實作
- <strong>多文件整合</strong>: 在 4 個重要檔案中介紹預覽功能
- <strong>指令模式</strong>: 整份文件採用一致的語法及範例
- <strong>整合最佳實務</strong>: 在驗證工作流程及指令碼中加入預覽
- <strong>視覺標示</strong>: 清晰標示「全新」功能，方便讀者發現

#### 工作坊基礎架構
- <strong>狀態傳達</strong>: 採用漸層樣式的專業 HTML 橫幅
- <strong>使用者體驗</strong>: 清晰顯示開發狀態，避免混淆
- <strong>專業展示</strong>: 維持儲存庫的可信度，同時說明使用者預期
- <strong>時間表透明度</strong>: 列明 2025 年 10 月的最後更新時間，確保問責

### [v3.3.0] - 2025-09-24

#### 改善工作坊教材及互動學習體驗
**此版本推出全面的工作坊教材，提供瀏覽器互動指南及有系統的學習路徑.**

#### 新增
- **🎥 互動式工作坊指南**: 以瀏覽器為本的工作坊體驗，支援 MkDocs 預覽功能
- **📝 有系統的工作坊指示**: 由探索至自訂的 7 步引導式學習路徑
  - 0-Introduction：工作坊概覽及設定
  - 1-Select-AI-Template：範本探索及選擇流程
  - 2-Validate-AI-Template：部署及驗證程序
  - 3-Deconstruct-AI-Template：了解範本架構
  - 4-Configure-AI-Template：設定及自訂
  - 5-Customize-AI-Template：進階修改及反覆調整
  - 6-Teardown-Infrastructure：清理及資源管理
  - 7-Wrap-up：總結及後續步驟
- **🛠️ 工作坊工具**: 使用 Material 主題設定 MkDocs，提升學習體驗
- **🎯 動手學習路徑**: 3 步方法 (探索 → 部署 → 自訂)
- **📱 GitHub Codespaces 整合**: 輕鬆設定開發環境

#### 加強
- **AI 工作坊實驗室**: 擴展為全面的 2–3 小時有系統學習體驗
- <strong>工作坊文件</strong>: 提供專業展示、導覽及視覺輔助
- <strong>學習進程</strong>: 由選擇範本到部署至正式環境，提供清晰的逐步指引
- <strong>開發者體驗</strong>: 整合工具，簡化開發工作流程

#### 改進
- <strong>易用性</strong>: 提供瀏覽器介面，支援搜尋、複製功能及主題切換
- <strong>自選進度學習</strong>: 靈活的工作坊結構，配合不同的學習速度
- <strong>實際應用</strong>: 真實世界的 AI 範本部署情境
- <strong>社群整合</strong>: 整合 Discord，支援工作坊交流及協作

#### 工作坊功能
- <strong>內置搜尋</strong>: 快速搜尋關鍵字及課堂
- <strong>複製程式碼區塊</strong>: 所有程式碼範例均可游標懸停複製
- <strong>主題切換</strong>: 深色/及淺色模式，配合不同偏好
- <strong>視覺素材</strong>: 透過螢幕截圖及圖表加深理解
- <strong>協助整合</strong>: 直接前往 Discord，尋求社群支援

### [v3.2.0] - 2025-09-17

#### 重大導覽重整及按章節編排的學習系統
**此版本在整個儲存庫中推出全面的章節式學習架構，並改進導覽.**

#### 新增
- **📚 章節式學習系統**: 將整個課程重整為 8 個循序漸進的學習章節
  - 第 1 章：基礎及快速入門 (⭐ - 30–45 分鐘)
  - 第 2 章：AI 優先開發 (⭐⭐ - 1–2 小時)
  - 第 3 章：設定及驗證 (⭐⭐ - 45–60 分鐘)
  - 第 4 章：基礎架構即程式碼及部署 (⭐⭐⭐ - 1–1.5 小時)
  - 第 5 章：多代理 AI 解決方案 (⭐⭐⭐⭐ - 2–3 小時)
  - 第 6 章：部署前驗證及規劃 (⭐⭐ - 1 小時)
  - 第 7 章：疑難排解及除錯 (⭐⭐ - 1–1.5 小時)
  - 第 8 章：正式環境及企業模式 (⭐⭐⭐⭐ - 2–3 小時)
- **📚 全面的導覽系統**: 所有文件均採用一致的導覽頁首及頁尾
- **🎯 進度追蹤**: 課程完成清單及學習驗證系統
- **🗺️ 學習路徑指引**: 為不同經驗程度及目標提供清晰的入門途徑
- **🔗 交叉參照導覽**: 清晰連結相關章節及先修要求

#### 加強
- **README 結構**: 改造成按章節編排的有系統學習平台
- <strong>文件導覽</strong>: 每頁現均包含章節背景及進度指引
- <strong>範本整理</strong>: 將範例及範本對應至合適的學習章節
- <strong>資源整合</strong>: 將速查表、常見問題及學習指南連結至相關章節
- <strong>工作坊整合</strong>: 將動手實驗室對應至多個章節的學習目標

#### 變更
- <strong>學習進程</strong>：由線性文件轉為靈活的章節式學習
- <strong>設定指南位置</strong>：將設定指南重新編排為第 3 章，令學習流程更順暢
- **AI 內容整合**：在整個學習過程中更妥善地整合 AI 專屬內容
- <strong>生產環境內容</strong>：將進階模式整合至第 8 章，供企業學員學習

#### 改進項目
- <strong>使用者體驗</strong>：清晰的導覽路徑和章節進度指示
- <strong>無障礙功能</strong>：一致的導覽模式，方便瀏覽課程
- <strong>專業呈現方式</strong>：大學式課程結構，適合學術及企業培訓
- <strong>學習效率</strong>：透過改進組織方式，縮短尋找相關內容所需的時間

#### 技術實作
- <strong>導覽頁首</strong>：在 40 多個文件檔案中統一章節導覽
- <strong>頁尾導覽</strong>：一致的進度指引和章節完成指示
- <strong>交叉連結</strong>：全面的內部連結系統，連繫相關概念
- <strong>章節對應</strong>：範本和範例均清楚對應學習目標

#### 加強學習指南
- **📚 全面的學習目標**：重新編排學習指南，以配合 8 章系統
- **🎯 以章節為本的評估**：每章均包含具體學習目標和實踐練習
- **📋 進度追蹤**：每週學習時間表，包含可衡量的成果和完成檢查清單
- **❓ 評估問題**：每章均設有知識驗證問題，並列出專業成果
- **🛠️ 實踐練習**：透過實際部署情境和疑難排解活動，親自動手操作
- **📊 技能進程**：清晰地由基本概念逐步進階至企業模式，並著重職涯發展
- **🎓 認證架構**：專業發展成果和社群認可系統
- **⏱️ 時間規劃**：有系統的 10 週學習計劃，並設有里程碑驗證

### [v3.1.0] - 2025-09-17

#### 強化多代理 AI 解決方案
**此版本改進了多代理零售解決方案，採用更完善的代理命名方式，並加強文件說明。**

#### 變更
- <strong>多代理術語</strong>：在整個零售多代理解決方案中，將「Cora agent」改為「Customer agent」，令內容更易理解
- <strong>代理架構</strong>：更新所有文件、ARM 範本和程式碼範例，統一採用「Customer agent」命名
- <strong>設定範例</strong>：更新命名慣例，令代理設定模式更符合現代需求
- <strong>文件一致性</strong>：確保所有參照均使用專業且具描述性的代理名稱

#### 強化項目
- **ARM 範本套件**：更新 retail-multiagent-arm-template，加入 Customer agent 參照
- <strong>架構圖</strong>：更新 Mermaid 圖表，採用新的代理命名方式
- <strong>程式碼範例</strong>：Python 類別和實作範例現已採用 CustomerAgent 命名
- <strong>環境變數</strong>：更新所有部署指令碼，採用 CUSTOMER_AGENT_NAME 命名慣例

#### 改進項目
- <strong>開發人員體驗</strong>：在文件中更清楚說明代理的角色和職責
- <strong>生產環境準備度</strong>：更符合企業命名慣例
- <strong>學習材料</strong>：採用更直觀的代理命名方式，方便教學
- <strong>範本易用性</strong>：簡化對代理功能和部署模式的理解

#### 技術詳情
- 更新 Mermaid 架構圖，加入 CustomerAgent 參照
- 在 Python 範例中將 CoraAgent 類別名稱改為 CustomerAgent
- 修改 ARM 範本 JSON 設定，採用「customer」代理類型
- 將環境變數由 CORA_AGENT_* 模式更新為 CUSTOMER_AGENT_* 模式
- 更新所有部署命令和容器設定

### [v3.0.0] - 2025-09-12

#### 重大變更 - 聚焦 AI 開發人員及整合 Microsoft Foundry
**此版本將儲存庫轉型為全面的 AI 學習資源，並整合 Microsoft Foundry。**

#### 新增
- **🤖 AI 優先學習路徑**：全面重整內容，優先照顧 AI 開發人員和工程師的需要
- **Microsoft Foundry 整合指南**：提供全面文件，說明如何將 AZD 連接至 Microsoft Foundry 服務
- **AI 模型部署模式**：詳細指南，涵蓋模型選擇、設定和生產環境部署策略
- **AI 工作坊實驗室**：為時 2 至 3 小時的實作工作坊，示範如何將 AI 應用程式轉換為可透過 AZD 部署的解決方案
- **生產環境 AI 最佳做法**：適用於企業的模式，用於擴展、監察及保護 AI 工作負載
- **AI 專屬疑難排解指南**：全面涵蓋 Microsoft Foundry Models、Cognitive Services 和 AI 部署問題的疑難排解方法
- **AI 範本庫**：精選 Microsoft Foundry 範本，並列出複雜程度評級
- <strong>工作坊材料</strong>：完整的工作坊架構，包含實作實驗和參考材料

#### 強化項目
- **README 結構**：聚焦 AI 開發人員，並加入來自 Microsoft Foundry Discord 的 45% 社群關注度數據
- <strong>學習路徑</strong>：除了為學生和 DevOps 工程師提供傳統路徑外，另設 AI 開發人員專屬學習旅程
- <strong>範本建議</strong>：精選 AI 範本，包括 azure-search-openai-demo、contoso-chat 和 openai-chat-app-quickstart
- <strong>社群整合</strong>：加強 Discord 社群支援，增設 AI 專屬頻道和討論

#### 安全性及生產環境重點
- <strong>受控識別模式</strong>：AI 專屬驗證和安全性設定
- <strong>成本最佳化</strong>：追蹤 Token 使用量，並為 AI 工作負載設定預算控制
- <strong>多區域部署</strong>：全球部署 AI 應用程式的策略
- <strong>效能監察</strong>：AI 專屬指標和 Application Insights 整合

#### 文件品質
- <strong>線性課程結構</strong>：由初階到進階 AI 部署模式的循序學習安排
- **已驗證 URL**：已驗證所有外部儲存庫連結，確保均可存取
- <strong>完整參考資料</strong>：已驗證所有內部文件連結，確保均可正常使用
- <strong>適用於生產環境</strong>：企業部署模式，並提供真實案例

### [v2.0.0] - 2025-09-09

#### 重大變更 - 重整儲存庫並提升專業程度
**此版本大幅改進了儲存庫結構和內容呈現方式。**

#### 新增
- <strong>有系統的學習架構</strong>：所有文件頁面現均包含簡介、學習目標和學習成果章節
- <strong>導覽系統</strong>：在所有文件中加入上一課／下一課連結，引導學習者逐步學習
- <strong>學習指南</strong>：完整的 study-guide.md，包含學習目標、練習和評估材料
- <strong>專業呈現方式</strong>：移除所有表情符號圖示，提升無障礙程度和專業形象
- <strong>強化內容結構</strong>：改進學習材料的組織方式和流程

#### 變更
- <strong>文件格式</strong>：統一所有文件格式，採用一致且以學習為本的結構
- <strong>導覽流程</strong>：為所有學習材料建立合理的學習進程
- <strong>內容呈現方式</strong>：移除裝飾元素，改用清晰而專業的格式
- <strong>連結結構</strong>：更新所有內部連結，以支援新的導覽系統

#### 改進項目
- <strong>無障礙功能</strong>：移除對表情符號的依賴，提升與螢幕閱讀器的相容性
- <strong>專業外觀</strong>：簡潔的學術風格呈現方式，適合企業學習
- <strong>學習體驗</strong>：採用有系統的方法，為每節課清楚列出目標和成果
- <strong>內容組織</strong>：改善邏輯流程，並加強相關主題之間的聯繫

### [v1.0.0] - 2025-09-09

#### 首個版本 - 全面的 AZD 學習儲存庫

#### 新增
- <strong>核心文件結構</strong>
  - 完整的入門指南系列
  - 全面的部署和佈建文件
  - 詳細的疑難排解資源和偵錯指南
  - 部署前驗證工具和程序

- <strong>入門模組</strong>
  - AZD 基礎知識：核心概念和術語
  - 安裝指南：各平台專屬的設定指示
  - 設定指南：環境設定和驗證
  - 首個專案教學課程：逐步實作學習

- <strong>部署和佈建模組</strong>
  - 部署指南：完整的工作流程文件
  - 佈建指南：使用 Bicep 的基礎結構即程式碼
  - 生產環境部署的最佳做法
  - 多服務架構模式

- <strong>部署前驗證模組</strong>
  - 容量規劃：驗證 Azure 資源可用性
  - SKU 選擇：全面的服務層級指引
  - 預先檢查：自動化驗證指令碼（PowerShell 和 Bash）
  - 成本估算和預算規劃工具

- <strong>疑難排解模組</strong>
  - 常見問題：常遇到的問題和解決方法
  - 偵錯指南：有系統的疑難排解方法
  - 進階診斷技術和工具
  - 效能監察和最佳化

- <strong>資源和參考資料</strong>
  - 命令速查表：常用命令的快速參考
  - 詞彙表：全面的術語和縮寫定義
  - 常見問題：常見問題的詳細解答
  - 外部資源連結和社群聯繫方式

- <strong>範例和範本</strong>
  - 簡易 Web 應用程式範例
  - 靜態網站部署範本
  - 容器應用程式設定
  - 資料庫整合模式
  - 微服務架構範例
  - 無伺服器函式實作

#### 功能
- <strong>多平台支援</strong>：提供適用於 Windows、macOS 和 Linux 的安裝和設定指南
- <strong>多種技能程度</strong>：內容適合學生以至專業開發人員
- <strong>注重實踐</strong>：提供實作範例和真實情境
- <strong>全面涵蓋</strong>：由基本概念到進階企業模式
- <strong>安全優先方針</strong>：在整個內容中融入安全最佳做法
- <strong>成本最佳化</strong>：提供具成本效益的部署和資源管理指引

#### 文件品質
- <strong>詳細程式碼範例</strong>：實用且經過測試的程式碼範例
- <strong>逐步指示</strong>：清晰而可執行的指引
- <strong>全面的錯誤處理</strong>：針對常見問題提供疑難排解方法
- <strong>融入最佳做法</strong>：業界標準和建議
- <strong>版本相容性</strong>：與最新 Azure 服務和 azd 功能保持同步

## 未來計劃中的改進

### 版本 3.1.0（計劃中）
#### 擴展 AI 平台
- <strong>多模型支援</strong>：整合 Hugging Face、Azure Machine Learning 和自訂模型的模式
- **AI 代理架構**：適用於 LangChain、Semantic Kernel 和 AutoGen 部署的範本
- **進階 RAG 模式**：Azure AI Search 以外的向量資料庫選項（Pinecone、Weaviate 等）
- **AI 可觀測性**：加強模型效能、Token 使用量和回應品質的監察

#### 開發人員體驗
- **VS Code 擴充功能**：整合 AZD 和 Microsoft Foundry 的開發體驗
- **GitHub Copilot 整合**：運用 AI 協助產生 AZD 範本
- <strong>互動式教學課程</strong>：針對 AI 情境設計的實作程式練習，並提供自動驗證
- <strong>影片內容</strong>：為偏好視覺學習的學員提供 AI 部署相關的輔助教學影片

### 版本 4.0.0（計劃中）
#### 企業級 AI 模式
- <strong>管治架構</strong>：AI 模型管治、合規性和審核記錄
- **多租用戶 AI**：使用隔離 AI 服務為多位客戶提供服務的模式
- **邊緣 AI 部署**：與 Azure IoT Edge 和容器執行個體整合
- **混合雲 AI**：適用於 AI 工作負載的多雲和混合部署模式

#### 進階功能
- **AI 管線自動化**：與 Azure Machine Learning 管線整合 MLOps
- <strong>進階安全性</strong>：零信任模式、私人端點和進階威脅防護
- <strong>效能最佳化</strong>：針對高輸送量 AI 應用程式的進階調校和擴展策略
- <strong>全球分發</strong>：適用於 AI 應用程式的內容傳遞和邊緣快取模式

### 版本 3.0.0（計劃中）- 已由目前版本取代
#### 擬議新增項目 - 已於 v3.0.0 實作
- ✅ **AI 專屬內容**：全面整合 Microsoft Foundry（已完成）
- ✅ <strong>互動式教學課程</strong>：AI 實作工作坊實驗室（已完成）
- ✅ <strong>進階安全性模組</strong>：AI 專屬安全模式（已完成）
- ✅ <strong>效能最佳化</strong>：AI 工作負載調校策略（已完成）

### 版本 2.1.0（計劃中）- 部分項目已於 v3.0.0 實作
#### 次要改進 - 部分項目已於目前版本完成
- ✅ <strong>更多範例</strong>：以 AI 為重點的部署情境（已完成）
- ✅ <strong>擴充常見問題</strong>：AI 專屬問題和疑難排解（已完成）
- <strong>工具整合</strong>：加強 IDE 和編輯器整合指南
- ✅ <strong>擴展監察功能</strong>：AI 專屬監察和警示模式（已完成）

#### 仍計劃於未來版本推出
- <strong>適合流動裝置的文件</strong>：為流動裝置學習提供回應式設計
- <strong>離線存取</strong>：可下載的文件套件
- **加強 IDE 整合**：適用於 AZD 和 AI 工作流程的 VS Code 擴充功能
- <strong>社群儀表板</strong>：即時社群指標和貢獻追蹤

## 為變更記錄作出貢獻

### 回報變更
為此儲存庫作出貢獻時，請確保變更記錄項目包含：

1. <strong>版本號碼</strong>：遵循語意化版本控制（major.minor.patch）
2. <strong>日期</strong>：採用 YYYY-MM-DD 格式的發佈或更新日期
3. <strong>類別</strong>：新增、變更、棄用、移除、修正、安全性
4. <strong>清晰描述</strong>：簡潔描述變更內容
5. <strong>影響評估</strong>：說明變更對現有使用者的影響

### 變更類別

#### 新增
- 新功能、文件章節或功能
- 新範例、範本或學習資源
- 新增工具、指令碼或公用程式

#### 變更
- 修改現有功能或文件
- 更新內容以提升清晰度或準確性
- 重整內容或組織方式

#### 棄用
- 正逐步淘汰的功能或方法
- 計劃移除的文件章節
- 已有更佳替代方案的方法

#### 移除
- 已不再相關的功能、文件或範例
- 過時資訊或已棄用的方法
- 重複或已整合的內容

#### 修正
- 修正文檔或程式碼中的錯誤
- 解決已回報的問題或故障
- 提升準確性或功能

#### 安全性
- 與安全性相關的改進或修正
- 更新安全最佳做法
- 修正安全漏洞

### 語意化版本控制指引

#### 主版本（X.0.0）
- 需要使用者採取行動的重大變更
- 內容或組織架構的重大重整
- 改變基本方法或方法論的變更

#### 次要版本 (X.Y.0)
- 新功能或新增內容
- 維持向後相容性的改進
- 額外範例、工具或資源

#### 修補程式版本 (X.Y.Z)
- 錯誤修正及更正
- 現有內容的小幅改進
- 說明及小幅改進

## 社群意見及建議

我們積極鼓勵社群提供意見，以改進這項學習資源：

### 如何提供意見
- **GitHub Issues**：回報問題或建議改進之處（歡迎提出 AI 相關問題）
- **Discord 討論**：分享想法並參與 Microsoft Foundry 社群交流
- **Pull Requests**：直接為內容作出改進，特別是 AI 範本及指南
- **Microsoft Foundry Discord**：參與 #Azure 頻道，討論 AZD + AI
- <strong>社群論壇</strong>：參與更廣泛的 Azure 開發人員討論

### 意見類別
- **AI 內容準確性**：更正 AI 服務整合及部署資訊
- <strong>學習體驗</strong>：就改進 AI 開發人員學習流程提出建議
- **缺少的 AI 內容**：索取額外的 AI 範本、模式或範例
- <strong>無障礙設計</strong>：針對不同學習需要作出改進
- **AI 工具整合**：就更完善地整合 AI 開發工作流程提出建議
- **正式環境 AI 模式**：索取企業級 AI 部署模式

### 回應承諾
- <strong>問題回應</strong>：於回報問題後 48 小時內回覆
- <strong>功能要求</strong>：於一星期內評估
- <strong>社群貢獻</strong>：於一星期內審核
- <strong>安全問題</strong>：即時優先處理並加快回應

## 維護時間表

### 定期更新
- <strong>每月檢視</strong>：內容準確性及連結驗證
- <strong>每季更新</strong>：新增及改進主要內容
- <strong>每半年檢視</strong>：全面重整及改進
- <strong>年度發佈</strong>：推出重大版本更新及顯著改進

### 監察及品質保證
- <strong>自動化測試</strong>：定期驗證程式碼範例及連結
- <strong>整合社群意見</strong>：定期納入使用者建議
- <strong>技術更新</strong>：配合最新的 Azure 服務及 azd 發佈版本
- <strong>無障礙審核</strong>：定期檢視是否符合共融設計原則

## 版本支援政策

### 目前版本支援
- <strong>最新主要版本</strong>：提供全面支援及定期更新
- <strong>上一個主要版本</strong>：提供 12 個月的安全性更新及重要修正
- <strong>舊版</strong>：僅提供社群支援，不提供官方更新

### 遷移指引
發佈主要版本時，我們會提供：
- <strong>遷移指南</strong>：逐步轉換指示
- <strong>相容性說明</strong>：重大變更的詳細資訊
- <strong>工具支援</strong>：協助遷移的指令碼或公用程式
- <strong>社群支援</strong>：專設的遷移問題論壇

---

<strong>導覽</strong>
- <strong>上一課</strong>：[學習指南](resources/study-guide.md)
- <strong>下一課</strong>：返回[主要 README](README.md)

<strong>掌握最新資訊</strong>：關注此儲存庫，以接收有關新版本及學習材料重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->