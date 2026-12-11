# AZD 初學者指南：結構化學習之旅

![AZD 初學者指南](../../translated_images/zh-TW/azdbeginners.5527441dd9f74068.webp) 

[![GitHub 追蹤者](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub 分支](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub 星號](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 自動翻譯 (隨時保持最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](../zh-MO/README.md) | [中文 (繁體，台灣)](./README.md) | [克羅埃西亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印度文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [義大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [奈及利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (波斯語)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古爾穆基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛維尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [史瓦希利文](../sw/README.md) | [瑞典文](../sv/README.md) | [塔加拉族文 (菲律賓文)](../tl/README.md) | [坦米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏爾都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製?**
>
> 此存放庫包含 50 多種語言的翻譯，會大幅增加下載量。若要在複製時略過翻譯，請使用稀疏簽出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 這樣就能取得完成課程所需的一切，同時大幅縮短下載時間。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 azd 今日新訊

> 📌 **Foundry 正式推出更新 (2026-11-09):** 此 **`microsoft.foundry` 1.0 套件已正式推出**, 公告於 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。使用 **`azd >= 1.37.0`** 並安裝 `azd ext install microsoft.foundry`。請參閱 [託管代理程式操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 以完成設定、本機測試和部署。此更新依據已發布的指引撰寫，並非即時 Azure 部署；套件正式推出並不代表所有選用功能、擴充功能或 SDK 都已正式推出。

Azure Developer CLI 透過支援的主機、範本和擴充功能，支援多種應用程式類型，包括 Web 應用程式、API 和 AI 代理程式。

這對你來說代表：

- **適用於 Foundry 開發的正式推出套件.** `microsoft.foundry` 會安裝七個核心擴充功能，包括代理程式、專案和 Agent Inspector。代理程式程式碼和部署設定會一併保存在 `azure.yaml`.
- **先在本機測試，再部署程式碼.** 使用 `azd ai agent init --deploy-mode code`, `azd provision`和 `azd ai agent run` 檢查本機要求和回應。接著使用 `azd deploy` 在 Foundry 中進行遠端組建，無須在本機建置容器。
- **分開衡量品質.** 安裝 **`azure.ai.evaluations`** 以支援 `azd ai eval generate`, `init`和 `run start`；此功能不包含在套件中。請將經審查的資料集和評分準則與程式碼一併保存。舊專案請參閱 [評估與最佳化移轉指南](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **在 CI/CD 中重複使用設定/CD.** 成功完成 `azd up`後，使用 `azd pipeline config`設定管線。在執行程式的環境中安裝套件，並保留產生的驗證和環境設定。
- **日常基本操作更順暢.** 近期版本讓 `azd init` 具備冪等性 (可安全地重複執行)、能 `azd auth login` 自動清除過期權杖，並新增友善的 `azd tool` 首次執行設定提示。
- **核心工作流程並未改變.** 無論你要部署待辦事項應用程式、微服務，還是多代理程式 AI 解決方案，使用的命令都相同。

> **Aspire 使用者注意事項:** Microsoft 現在僅以 **Aspire** (（舊稱「.NET Aspire」）)稱呼此產品。azd 對 Aspire 的支援維持不變，只更新了名稱。

如果你以前用過 azd，AI 支援是自然延伸，不是獨立工具或進階課程。如果你是從零開始，將會學到一套適用於各種情境的工作流程。

---

## 🚀 什麼是 Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** 是一款方便開發人員使用的命令列工具，讓你輕鬆將應用程式部署至 Azure。不必手動建立並連結數十個 Azure 資源，只要一個命令就能部署整個應用程式。

### 神奇之處在於 `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

範本會提供應用程式和基礎結構設定。要成功部署，仍須具備受支援的服務、/模型、足夠的配額和權限、正確的輸入值，並驗證已部署的應用程式。 `azd up` 並不會自動讓範本變得安全、符合規範或適用於正式環境。

---

## ❓ Azure Developer CLI 與 Azure CLI 有何不同？

這是初學者最常提出的問題。簡單來說：

| 功能 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>用途</strong> | 管理個別 Azure 資源 | 部署完整應用程式 |
| <strong>思維方式</strong> | 以基礎結構為核心 | 以應用程式為核心 |
| <strong>範例</strong> | `az webapp create --name myapp...` | `azd up` |
| <strong>學習曲線</strong> | 必須了解 Azure 服務 | 只需了解自己的應用程式 |
| <strong>最適合</strong> | DevOps、基礎結構 | 開發人員、原型製作 |

### 簡單比喻

- **Azure CLI** 就像擁有蓋房子的所有工具——槌子、鋸子、釘子。你可以建造任何東西，但必須懂得建築。
- **Azure Developer CLI** 則像是聘請承包商——你描述想要的成果，由他們負責建造。

### 何時使用哪一種

| 情境 | 使用此工具 |
|----------|----------|
| 「我想快速部署 Web 應用程式」 | `azd up` |
| 「我只需要建立一個儲存體帳戶」 | `az storage account create` |
| 「我正在建置完整的 AI 應用程式」 | `azd init --template azure-search-openai-demo` |
| 「我需要偵錯特定的 Azure 資源」 | `az resource show` |
| 「我想部署至已設定的正式環境」 | 執行前請先檢查設定、存取權、成本和作業管控條件 `azd up --environment production` |

### 兩者如何搭配使用!

AZD 和 Azure CLI 的驗證與設定彼此獨立。AZD 請使用 `azd auth login` ，而當掛鉤或診斷命令明確需要 Azure CLI 時，請使用 `az login` 。兩者可以搭配使用：
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 在 Awesome AZD 中尋找範本

別從頭開始! **Awesome AZD** 是社群整理的即用型部署範本集：

| 資源 | 說明 |
|----------|-------------|
| 🔗 [**Awesome AZD 範本集**](https://azure.github.io/awesome-azd/) | 瀏覽 200 多個範本，並一鍵部署 |
| 🔗 [<strong>提交範本</strong>](https://github.com/Azure/awesome-azd/issues) | 為社群貢獻自己的範本 |
| 🔗 [**GitHub 存放庫**](https://github.com/Azure/awesome-azd) | 為專案加星並探索原始碼 |

### Awesome AZD 的熱門 AI 範本

請在獨立的空目錄中選擇一個範本；下方命令是不同的選項。結尾的 `.` 會初始化該目錄。

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3 個步驟快速入門

開始之前，請確認你的電腦已準備好部署所選範本：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果有任何必要檢查未通過，請先解決問題，再繼續快速入門。

### 步驟 1：安裝 AZD (2 分鐘)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### 步驟 2：為 AZD 進行驗證

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

如果不確定需要哪一種，請依照 [安裝與設定](docs/chapter-01-foundation/installation.md#authentication-setup).

### 中的完整設定流程操作。

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 步驟 3：部署第一個應用程式!** 就這麼簡單

### 你的應用程式現在已在 Azure 上線。 (清除資源!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 別忘了

📚 如何使用本課程 <strong>循序漸進的學習</strong> ——從你熟悉的部分開始，逐步深入：

| 你的經驗 | 從這裡開始 |
|-----------------|------------|
| **完全不熟悉 Azure** | [第 1 章：基礎](#-chapter-1-foundation--quick-start) |
| **了解 Azure，但剛接觸 AZD** | [第 1 章：基礎](#-chapter-1-foundation--quick-start) |
| **想部署 AI 應用程式** | [第 2 章：AI 優先開發](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| <strong>想要動手練習</strong> | [🎓 互動式工作坊](workshop/README.md) ——3 至 4 小時的引導式實作 |
| <strong>需要正式環境模式</strong> | [第 8 章：正式環境與企業應用](#-chapter-8-production--enterprise-patterns) |

### 快速設定

1. <strong>建立此存放庫的分支</strong>: [![GitHub 分支](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>複製存放庫</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. <strong>取得協助</strong>: [Azure Discord 社群](https://discord.com/invite/ByRwuEEgH4)

> **偏好在本機複製?**

> 此儲存庫包含 50 多種語言的翻譯，會大幅增加下載大小。若要在不包含翻譯的情況下複製儲存庫，請使用稀疏簽出：
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> 這樣就能取得完成課程所需的一切，而且下載速度會快得多。


## 課程概覽

透過精心規劃、循序漸進的章節，精通 Azure Developer CLI (azd)。**特別著重於整合 Microsoft Foundry 的 AI 應用程式部署。**

### 為什麼本課程對現代開發人員不可或缺

部署 AI 工作負載的開發人員通常需要以下方面的指引：
- 複雜的多服務 AI 架構
- AI 生產環境部署最佳做法  
- Azure AI 服務整合與設定
- AI 工作負載的成本最佳化
- AI 專屬部署問題的疑難排解

### 學習目標

完成本結構化課程後，您將能夠：
- **精通 AZD 基礎知識**：核心概念、安裝與設定
- **部署 AI 應用程式**：搭配 Microsoft Foundry 服務使用 AZD
- <strong>實作基礎結構即程式碼</strong>：使用 Bicep 範本管理 Azure 資源
- <strong>疑難排解部署問題</strong>：解決常見問題並偵錯
- <strong>最佳化生產環境</strong>：安全性、擴縮、監視與成本管理
- <strong>建置多代理程式解決方案</strong>：部署複雜的 AI 架構

## 開始之前：帳戶、存取權與假設條件

開始第 1 章之前，請確認已備妥以下項目。本指南稍後的安裝步驟假設您已完成這些基本準備。

- **Azure 訂用帳戶**：您可以使用工作上的現有訂用帳戶或自己的帳戶，也可以建立[免費試用版](https://aka.ms/azurefreetrial)以開始使用。
- **建立 Azure 資源的權限**：大多數練習都需要您至少具備目標訂用帳戶或資源群組的 **Contributor** 存取權。有些章節也可能假設您能建立資源群組、受控識別和 RBAC 指派。
- [**GitHub 帳戶**](https://github.com)：這對於複製儲存庫、追蹤自己的變更，以及在工作坊中使用 GitHub Codespaces 都很有幫助。
- <strong>範本執行階段必要條件</strong>：有些範本需要 Node.js、Python、Java 或 Docker 等本機工具。開始之前請執行設定驗證程式，以便及早發現缺少的工具。
- <strong>基本終端機使用經驗</strong>：您不需要是專家，但應熟悉執行 `git clone`、`azd auth login` 和 `azd up` 等命令。

> **在企業訂用帳戶中工作？**
> 如果您的 Azure 環境由系統管理員管理，請事先確認您可以在預計使用的訂用帳戶或資源群組中部署資源。若無法部署，請在開始之前申請沙箱訂用帳戶或 Contributor 存取權。

> **剛接觸 Azure？**
> 請從您自己的 Azure 試用版或隨用隨付訂用帳戶開始，網址為 https://aka.ms/azurefreetrial，如此即可完整完成所有練習，不必等待租用戶層級的核准。

## 🗺️ 課程地圖：依章節快速瀏覽

每一章都有專屬的 README，內含學習目標、快速入門和練習：

| 章節 | 主題 | 課程 | 時長 | 難度 |
|---------|-------|---------|----------|------------|
| **[第 1 章：基礎](docs/chapter-01-foundation/README.md)** | 開始使用 | [AZD 基礎知識](docs/chapter-01-foundation/azd-basics.md) &#124; [安裝](docs/chapter-01-foundation/installation.md) &#124; [第一個專案](docs/chapter-01-foundation/first-project.md) | 30-45 分鐘 | ⭐ |
| **[第 2 章：AI 開發](docs/chapter-02-ai-development/README.md)** | AI 優先應用程式 | [Foundry 整合](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI 代理程式](docs/chapter-02-ai-development/agents.md) &#124; [模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [工作坊](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 小時 | ⭐⭐ |
| **[第 3 章：設定](docs/chapter-03-configuration/README.md)** | 驗證與安全性 | [設定](docs/chapter-03-configuration/configuration.md) &#124; [驗證與安全性](docs/chapter-03-configuration/authsecurity.md) | 45-60 分鐘 | ⭐⭐ |
| **[第 4 章：基礎結構](docs/chapter-04-infrastructure/README.md)** | IaC 與部署 | [部署指南](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [佈建](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 小時 | ⭐⭐⭐ |
| **[第 5 章：多代理程式](docs/chapter-05-multi-agent/README.md)** | AI 代理程式解決方案 | [零售情境](examples/retail-scenario.md) &#124; [協調模式](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 小時 | ⭐⭐⭐⭐ |
| **[第 6 章：部署前](docs/chapter-06-pre-deployment/README.md)** | 規劃與驗證 | [部署前檢查](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [容量規劃](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU 選擇](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 小時 | ⭐⭐ |
| **[第 7 章：疑難排解](docs/chapter-07-troubleshooting/README.md)** | 偵錯與修正 | [常見問題](docs/chapter-07-troubleshooting/common-issues.md) &#124; [偵錯](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI 問題](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 小時 | ⭐⭐ |
| **[第 8 章：生產環境](docs/chapter-08-production/README.md)** | 企業模式 | [生產環境實務](docs/chapter-08-production/production-ai-practices.md) | 2-3 小時 | ⭐⭐⭐⭐ |
| **[🎓 工作坊](workshop/README.md)** | 實作實驗室 | [簡介](workshop/docs/instructions/0-Introduction.md) &#124; [選擇](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [驗證](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [解構](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [設定](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [自訂](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [總結](workshop/docs/instructions/7-Wrap-up.md) | 3-4 小時 | ⭐⭐ |

<strong>課程總時長：</strong>約 10-14 小時 | <strong>技能進程：</strong>初學者 → 可投入生產環境

---

## 📚 學習章節

<em>根據經驗程度和目標選擇您的學習路徑</em>

### 🚀 第 1 章：基礎與快速入門
<strong>必要條件</strong>：Azure 訂用帳戶、基本命令列知識  
<strong>時長</strong>：30-45 分鐘  
<strong>難度</strong>：⭐

#### 您將學到什麼
- 了解 Azure Developer CLI 基礎知識
- 在您的平台上安裝 AZD
- 成功完成首次部署

#### 學習資源
- **🎯 從這裡開始**：[什麼是 Azure Developer CLI？](#-what-is-azure-developer-cli-azd)
- **📖 理論**：[AZD 基礎知識](docs/chapter-01-foundation/azd-basics.md) - 核心概念與術語
- **⚙️ 設定**：[安裝與設定](docs/chapter-01-foundation/installation.md) - 各平台專屬指南
- **🛠️ 動手實作**：[您的第一個專案](docs/chapter-01-foundation/first-project.md) - 逐步教學
- **📋 快速參考**：[命令速查表](resources/cheat-sheet.md)

#### 實作練習
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 章節成果**：使用 AZD 成功將簡單的 Web 應用程式部署至 Azure

**✅ 成功驗證：**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 投入時間：**30-45 分鐘  
<strong>📈 完成後的技能程度：</strong>能夠獨立部署基本應用程式

---

### 🤖 第 2 章：AI 優先開發（建議 AI 開發人員修習）
<strong>必要條件</strong>：已完成第 1 章  
<strong>時長</strong>：1-2 小時  
<strong>難度</strong>：⭐⭐

#### 您將學到什麼
- Microsoft Foundry 與 AZD 整合
- 部署 AI 技術支援的應用程式
- 了解 AI 服務設定

#### 學習資源
- **🎯 從這裡開始**：[Microsoft Foundry 整合](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI 代理程式**：[AI 代理程式指南](docs/chapter-02-ai-development/agents.md) - 使用 AZD 部署智慧型代理程式
- **📖 模式**：[AI 模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) - 部署和管理 AI 模型
- **🛠️ 工作坊**：[AI 工作坊實驗室](docs/chapter-02-ai-development/ai-workshop-lab.md) - 讓您的 AI 解決方案做好使用 AZD 的準備
- **🎥 互動指南**：[工作坊教材](workshop/README.md) - 使用 MkDocs * DevContainer 環境進行瀏覽器式學習
- **📋 範本**：[Microsoft Foundry 範本](#featured-microsoft-foundry-templates)
- **📝 範例**：[AZD 部署範例](examples/README.md)

#### 實作練習
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 章節成果**：部署並設定具備 RAG 功能的 AI 技術支援聊天應用程式

**✅ 成功驗證：**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 投入時間：**1-2 小時  
<strong>📈 完成後的技能程度：</strong>能夠部署 AI 學習應用程式，並找出其他讓應用程式具備生產環境就緒條件所需的項目
<strong>💰 成本概念：</strong>了解每月 $80-150 的開發成本，以及每月 $300-3500 的生產環境成本

#### 💰 AI 部署的成本考量

**開發環境（預估每月 $80-150）：**
- Microsoft Foundry 模型（隨用隨付）：每月 $0-50（依權杖使用量而定）
- AI Search（基本層）：每月 $75
- Container Apps（取用量）：每月 $0-20
- 儲存體（標準）：每月 $1-5

**生產環境（預估每月 $300-3,500+）：**
- Microsoft Foundry 模型（PTU，以確保效能穩定）：每月 $3,000+，或採高用量隨用隨付
- AI Search（標準層）：每月 $250
- Container Apps（專用）：每月 $50-100
- Application Insights：每月 $5-50
- 儲存體（進階）：每月 $10-50

**💡 成本最佳化秘訣：**
- 查看模型推論定價和帳戶專屬點數；Azure OpenAI 不提供通用的每月 50,000 個權杖免費額度
- 不再需要資源時，請檢查所選環境後執行 `azd down` 來刪除資源
- 先採用以取用量為基礎的計費方式，只有在生產環境中才升級為 PTU
- 使用 `azd provision --preview` 檢視規劃的基礎結構，再使用 Azure 定價計算機估算產生的資源價格
- 啟用自動調整：只需為實際使用量付費

**成本監視：**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 第 3 章：設定與驗證
<strong>必要條件</strong>：已完成第 1 章  
<strong>時長</strong>：45-60 分鐘  
<strong>難度</strong>：⭐⭐

#### 您將學到什麼
- 環境設定與管理
- 驗證與安全性最佳做法
- 資源命名與組織

#### 學習資源
- **📖 設定**：[設定指南](docs/chapter-03-configuration/configuration.md) - 環境設定
- **🔐 安全性**：[驗證模式與受控識別](docs/chapter-03-configuration/authsecurity.md) - 驗證模式
- **📝 範例**：[資料庫應用程式範例](examples/database-app/README.md) - AZD 資料庫範例

#### 實作練習
- 設定多個環境（開發、測試、生產）
- 設定受控識別驗證
- 實作環境專屬設定

**💡 章節成果**：使用適當的驗證與安全性管理多個環境

---

### 🏗️ 第 4 章：基礎結構即程式碼與部署
<strong>必要條件</strong>：已完成第 1-3 章  
<strong>時長</strong>：1-1.5 小時  
<strong>難度</strong>：⭐⭐⭐

#### 您將學到什麼
- 進階部署模式
- 使用 Bicep 實作基礎結構即程式碼
- 資源佈建策略

#### 學習資源
- **📖 部署**：[部署指南](docs/chapter-04-infrastructure/deployment-guide.md) - 完整工作流程
- **🏗️ 佈建**：[佈建資源](docs/chapter-04-infrastructure/provisioning.md) - Azure 資源管理
- **📝 範例**：[Container App 範例](../../examples/container-app) - 容器化部署

#### 實作練習
- 建立自訂 Bicep 範本
- 部署多服務應用程式
- 實作藍綠部署策略

**💡 章節成果**：使用自訂基礎結構範本部署複雜的多服務應用程式

---

### 🎯 第 5 章：多代理程式 AI 解決方案（進階）
<strong>必要條件</strong>：已完成第 1-2 章  
<strong>時長</strong>：2-3 小時  
<strong>難度</strong>：⭐⭐⭐⭐

#### 您將學到什麼
- 多代理程式架構模式
- 代理程式協調與編排
- 可供生產環境使用的 AI 部署

#### 學習資源
- **🤖 精選設計**: [零售多代理程式解決方案](examples/retail-scenario.md) - 架構藍圖，並非完整應用程式
- **🛠️ ARM 範本**: [ARM 範本套件](../../examples/retail-multiagent-arm-template) - 基礎架構骨架；請檢視先決條件與缺少的應用程式元件
- **📖 架構**: [多代理程式協調模式](docs/chapter-06-pre-deployment/coordination-patterns.md) - 模式

#### 實作練習
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 章節成果**: 了解多代理程式設計，並找出基礎架構骨架以外所需的實作、驗證與營運工作

---

### 🔍 第 6 章：部署前驗證與規劃
<strong>先決條件</strong>: 已完成第 4 章  
<strong>時間</strong>: 1 小時  
<strong>複雜度</strong>: ⭐⭐

#### 您將學到什麼
- 容量規劃與資源驗證
- SKU 選擇策略
- 部署前檢查與自動化

#### 學習資源
- **📊 規劃**: [容量規劃](docs/chapter-06-pre-deployment/capacity-planning.md) - 資源驗證
- **💰 選擇**: [SKU 選擇](docs/chapter-06-pre-deployment/sku-selection.md) - 符合成本效益的選擇
- **✅ 驗證**: [部署前檢查](docs/chapter-06-pre-deployment/preflight-checks.md) - 自動化指令碼

#### 實作練習
- 執行容量驗證指令碼
- 最佳化 SKU 選擇以降低成本
- 實作自動化部署前檢查

**💡 章節成果**: 在執行部署前先驗證並最佳化部署

---

### 🚨 第 7 章：疑難排解與偵錯
<strong>先決條件</strong>: 已完成任一部署章節  
<strong>時間</strong>: 1-1.5 小時  
<strong>複雜度</strong>: ⭐⭐

#### 您將學到什麼
- 系統化的偵錯方法
- 常見問題與解決方案
- AI 專屬疑難排解

#### 學習資源
- **🔧 常見問題**: [常見問題](docs/chapter-07-troubleshooting/common-issues.md) - 常見問答與解決方案
- **🕵️ 偵錯**: [偵錯指南](docs/chapter-07-troubleshooting/debugging.md) - 逐步策略
- **🤖 AI 問題**: [AI 專屬疑難排解](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI 服務問題

#### 實作練習
- 診斷部署失敗
- 解決驗證問題
- 偵錯 AI 服務連線

**💡 章節成果**: 獨立診斷並解決常見部署問題

---

### 🏢 第 8 章：生產環境與企業模式
<strong>先決條件</strong>: 已完成第 1-4 章  
<strong>時間</strong>: 2-3 小時  
<strong>複雜度</strong>: ⭐⭐⭐⭐

#### 您將學到什麼
- 生產環境部署策略
- 企業安全模式
- 監視與成本最佳化

#### 學習資源
- **🏭 生產環境**: [生產環境 AI 最佳做法](docs/chapter-08-production/production-ai-practices.md) - 企業模式
- **📝 範例**: [微服務範例](../../examples/microservices) - 複雜架構
- **📊 監視**: [Application Insights 整合](docs/chapter-06-pre-deployment/application-insights.md) - 監視

#### 實作練習
- 實作企業安全模式
- 設定完整的監視功能
- 在適當的治理機制下部署至生產環境

**💡 章節成果**: 部署具備完整生產環境功能、符合企業需求的應用程式

---

## 🎓 工作坊概覽：實作學習體驗

> **⚠️ 工作坊狀態：積極開發中**  
> 工作坊教材目前正在開發與改進中。核心模組已可使用，但部分進階章節尚未完成。我們正積極完成所有內容。[追蹤進度 →](workshop/README.md)

### 互動式工作坊教材
<strong>搭配瀏覽器工具與引導式練習的完整實作學習</strong>

工作坊教材提供有架構的互動學習體驗，與上述依章節編排的課程相輔相成。工作坊適合自學進度安排，也適用於講師帶領的課程。

#### 🛠️ 工作坊特色
- <strong>瀏覽器介面</strong>: 完整的 MkDocs 工作坊，提供搜尋、複製與佈景主題功能
- **GitHub Codespaces 整合**: 一鍵設定開發環境
- <strong>有架構的學習路徑</strong>: 8 個引導式模組練習（總計 3-4 小時）
- <strong>循序漸進的方法</strong>: 簡介 → 選擇 → 驗證 → 解構 → 設定 → 自訂 → 拆除 → 總結
- **互動式 DevContainer 環境**: 預先設定的工具與相依性

#### 📚 工作坊模組架構
工作坊採用<strong>循序漸進的 8 模組方法</strong>，帶領您從探索一路掌握部署：

| 模組 | 主題 | 您將進行的操作 | 時間 |
|--------|-------|----------------|----------|
| **0. 簡介** | 工作坊概覽 | 了解學習目標、先決條件與工作坊架構 | 15 分鐘 |
| **1. 選擇** | 範本探索 | 探索 AZD 範本，並為您的情境選擇合適的 AI 範本 | 20 分鐘 |
| **2. 驗證** | 部署與確認 | 使用 `azd up` 部署範本，並驗證基礎架構是否正常運作 | 30 分鐘 |
| **3. 解構** | 了解架構 | 使用 GitHub Copilot 探索範本架構、Bicep 檔案與程式碼組織方式 | 30 分鐘 |
| **4. 設定** | 深入了解 azure.yaml | 精通 `azure.yaml` 設定、生命週期掛鉤與環境變數 | 30 分鐘 |
| **5. 自訂** | 打造專屬版本 | 啟用 AI Search、追蹤與評估功能，並依您的情境進行自訂 | 45 分鐘 |
| **6. 拆除** | 清除資源 | 使用 `azd down --purge` 安全地解除佈建資源 | 15 分鐘 |
| **7. 總結** | 後續步驟 | 回顧成果與重要概念，並繼續您的學習旅程 | 15 分鐘 |

**工作坊流程：**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 開始工作坊
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 工作坊學習成果
完成工作坊後，參與者將能夠：
- **部署正式環境 AI 應用程式**: 使用 AZD 搭配 Microsoft Foundry 服務
- <strong>精通多代理程式架構</strong>: 實作協調式 AI 代理程式解決方案
- <strong>落實安全性最佳做法</strong>: 設定驗證與存取控制
- <strong>針對規模進行最佳化</strong>: 設計符合成本效益且效能良好的部署
- <strong>疑難排解部署問題</strong>: 獨立解決常見問題

#### 📖 工作坊資源
- **🎥 互動指南**: [工作坊教材](workshop/README.md) - 瀏覽器式學習環境
- **📋 逐模組指引**:
  - [0. 簡介](workshop/docs/instructions/0-Introduction.md) - 工作坊概覽與目標
  - [1. 選擇](workshop/docs/instructions/1-Select-AI-Template.md) - 尋找並選擇 AI 範本
  - [2. 驗證](workshop/docs/instructions/2-Validate-AI-Template.md) - 部署並驗證範本
  - [3. 解構](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - 探索範本架構
  - [4. 設定](workshop/docs/instructions/4-Configure-AI-Template.md) - 精通 azure.yaml
  - [5. 自訂](workshop/docs/instructions/5-Customize-AI-Template.md) - 依您的情境進行自訂
  - [6. 拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) - 清除資源
  - [7. 總結](workshop/docs/instructions/7-Wrap-up.md) - 回顧與後續步驟
- **🛠️ AI 工作坊實驗室**: [AI 工作坊實驗室](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI 專屬練習
- **💡 快速入門**: [工作坊設定指南](workshop/README.md#browser-based-guide) - 環境設定

<strong>適用對象</strong>: 企業訓練、大學課程、自學，以及開發人員訓練營。

---

## 📖 深入探索：AZD 功能

除了基本功能之外，AZD 也提供強大的功能以支援生產環境部署：

- <strong>以範本為基礎的部署</strong> - 使用預先建置的範本，套用常見的應用程式模式
- <strong>基礎架構即程式碼</strong> - 使用 Bicep 或 Terraform 管理 Azure 資源  
- <strong>整合式工作流程</strong> - 順暢地佈建、部署與監視應用程式
- <strong>開發人員友善</strong> - 針對開發人員生產力與體驗進行最佳化

### **AZD + Microsoft Foundry：AI 部署的理想選擇**

**為何 AI 解決方案要使用 AZD？** AZD 能解決 AI 開發人員面臨的主要挑戰：

- **適用於 AI 的範本** - 為 Microsoft Foundry Models、Azure AI 服務與 ML 工作負載預先設定的範本
- **安全的 AI 部署** - 內建 AI 服務、API 金鑰與模型端點的安全模式  
- **正式環境 AI 模式** - 可擴充且符合成本效益的 AI 應用程式部署最佳做法
- **端對端 AI 工作流程** - 從模型開發到正式環境部署，並具備適當的監視功能
- <strong>成本最佳化</strong> - 為 AI 工作負載採用智慧資源配置與擴縮策略
- **Microsoft Foundry 整合** - 順暢連線至 Microsoft Foundry 模型目錄與端點

---

## 🎯 範本與範例程式庫

### 精選：Microsoft Foundry 範本
**如果您要部署 AI 應用程式，請從這裡開始！**

> **注意：** 這些範本展示各種 AI 模式。有些來自外部 Azure Samples，其他則是本機實作。

| 範本 | 章節 | 複雜度 | 服務 | 類型 |
|----------|---------|------------|----------|------|
| [**開始使用 AI 聊天**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 第 2 章 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 外部 |
| [**開始使用 AI 代理程式**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 外部 |
| [**Azure Search + OpenAI 示範**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (default) + Storage | 外部 |
| [**OpenAI 聊天應用程式快速入門**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 外部 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 外部 |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 外部 |
| [<strong>零售多代理程式解決方案</strong>](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 建議架構與基礎架構骨架；需要實作應用程式 | <strong>本機藍圖</strong> |

### 精選：完整學習情境
**對應至學習章節、可供正式環境使用的應用程式範本**

| 範本 | 學習章節 | 複雜度 | 主要學習內容 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | 基本 AI 部署模式 |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | 使用 Azure AI Search 實作 RAG |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | 由代理程式支援的聊天與範例專屬評估測試 |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | 代理程式架構與函式呼叫 |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐ | 企業 AI 協調作業 |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 採用客戶與庫存代理程式的多代理程式架構 |

### 依範例類型學習

> **📌 本機與外部範例：**  
> <strong>本機範例</strong>（位於此存放庫）= 請查看範例的 README，了解實作狀態與先決條件
> <strong>外部範例</strong>（Azure Samples）= 從連結的存放庫複製

#### 本機範例（可立即使用）
- [<strong>零售多代理程式解決方案</strong>](examples/retail-scenario.md) - 採用 ARM 基礎架構骨架的架構藍圖
  - 建議的客戶與庫存代理程式角色
  - 監視、評估與應用程式程式碼必須實作並驗證
  - 僅佈建資源並不會產生可運作的零售應用程式

#### 本機範例 - 容器應用程式（第 2-5 章）
**此存放庫中的完整容器部署範例：**
- [**Container App 範例**](examples/container-app/README.md) - 容器化部署完整指南
  - [簡易 Flask API](../../examples/container-app/simple-flask-api) - 具備縮減至零功能的基本 REST API
  - [微服務架構](../../examples/container-app/microservices) - 雙服務學習範例；正式環境強化仍需額外作業
  - 快速入門、生產環境與進階部署模式
  - 監視、安全性與成本最佳化指引

#### 外部範例 - 簡易應用程式（第 1-2 章）
**複製這些 Azure Samples 存放庫即可開始使用：**
- [簡易 Web 應用程式 - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 基本部署模式
- [靜態網站 - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 靜態內容部署
- [容器應用程式 - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API 部署

#### 外部範例 - 資料庫整合 (第 3-4 章)  
- [資料庫應用程式 - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - 資料庫連線模式
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - 無伺服器資料工作流程

#### 外部範例 - 進階模式 (第 4-8 章)
- [Java 微服務](https://github.com/Azure-Samples/java-microservices-aca-lab) - 多服務架構
- [Container Apps 工作](https://github.com/Azure-Samples/container-apps-jobs) - 背景處理  
- [企業級 ML 管線](https://github.com/Azure/mlops-v2) - MLOps 參考模式；無法直接套用為 AZD 範本

### 外部範本集
- [**官方 AZD 範本庫**](https://azure.github.io/awesome-azd/) - 精選官方與社群範本
- [**Azure Developer CLI 範本**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn 範本文件
- [<strong>範例目錄</strong>](examples/README.md) - 附有詳細說明的本機學習範例

---

## 📚 學習資源與參考資料

### 快速參考
- [<strong>命令速查表</strong>](resources/cheat-sheet.md) - 依章節整理的必要 azd 命令
- [<strong>詞彙表</strong>](resources/glossary.md) - Azure 和 azd 術語  
- [<strong>常見問題</strong>](resources/faq.md) - 依學習章節整理的常見問題
- [<strong>讀書指南</strong>](resources/study-guide.md) - 完整的練習題

### 實作工作坊
- [**AI 工作坊實驗室**](docs/chapter-02-ai-development/ai-workshop-lab.md) - 讓您的 AI 解決方案可透過 AZD 部署 (2-3 小時)
- [<strong>互動式工作坊</strong>](workshop/README.md) - 透過 MkDocs 和 GitHub Codespaces 進行 8 個模組的引導式練習
  - 依序進行：簡介 → 選擇 → 驗證 → 解構 → 設定 → 自訂 → 拆除 → 總結

### 外部學習資源
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/)
- [Azure 狀態](https://status.azure.com/)

### 適用於編輯器的 AI 代理程式技能
- [**skills.sh 上的 Microsoft Azure 技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 項開放式代理程式技能，涵蓋 Azure AI、Foundry、部署、診斷、成本最佳化等。可安裝於 GitHub Copilot、Cursor、Claude Code 或任何支援的代理程式：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 快速疑難排解指南

**初學者常遇到的問題與即時解決方法:**

<details>
<summary><strong>❌「azd: command not found」</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌「No subscription found」或「Subscription not set」</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌「InsufficientQuota」或「Quota exceeded」</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌「azd up」執行到一半失敗</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌「Authentication failed」或「Token expired」</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌「Resource already exists」或命名衝突</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ 範本部署時間過長</strong></summary>

**正常等待時間:**
- 簡易 Web 應用程式：5-10 分鐘
- 含資料庫的應用程式：10-15 分鐘
- AI 應用程式：15-25 分鐘 (OpenAI 資源佈建速度較慢)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌「Permission denied」或「Forbidden」</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ 找不到已部署應用程式的 URL</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 完整疑難排解資源

- **常見問題指南:** [詳細解決方案](docs/chapter-07-troubleshooting/common-issues.md)
- **AI 專屬問題:** [AI 疑難排解](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **偵錯指南:** [逐步偵錯](docs/chapter-07-troubleshooting/debugging.md)
- **取得協助:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 課程完成與認證

### 進度追蹤
追蹤您在各章節的學習進度：

- [ ] **第 1 章**: 基礎與快速入門 ✅
- [ ] **第 2 章**: AI 優先開發 ✅  
- [ ] **第 3 章**: 設定與驗證 ✅
- [ ] **第 4 章**: 基礎結構即程式碼與部署 ✅
- [ ] **第 5 章**: 多代理程式 AI 解決方案 ✅
- [ ] **第 6 章**: 部署前驗證與規劃 ✅
- [ ] **第 7 章**: 疑難排解與偵錯 ✅
- [ ] **第 8 章**: 正式環境與企業級模式 ✅

### 學習成果驗證
完成每個章節後，請透過以下方式驗證您的知識：
1. <strong>實作練習</strong>: 完成本章的實際部署
2. <strong>知識檢核</strong>: 複習本章的常見問題區段
3. <strong>社群討論</strong>: 在 Azure Discord 分享您的經驗
4. <strong>下一章</strong>: 前往下一個難度等級

### 完成課程的收穫
完成所有章節後，您將具備：
- <strong>正式環境經驗</strong>: 已將實際的 AI 應用程式部署至 Azure
- <strong>專業技能</strong>: 具備企業級部署能力  
- <strong>社群認可</strong>: 成為 Azure 開發人員社群的活躍成員
- <strong>職涯發展</strong>: 掌握市場需求殷切的 AZD 與 AI 部署專業知識

---

## 🤝 社群與支援

### 取得協助與支援
- <strong>技術問題</strong>: [回報錯誤並提出功能需求](https://github.com/microsoft/azd-for-beginners/issues)
- <strong>學習相關問題</strong>: [Microsoft Azure Discord 社群](https://discord.gg/microsoft-azure) 以及 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI 專屬協助**: 加入 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>文件</strong>: [Azure Developer CLI 官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord 社群分享

**社群討論的主題:**
- 多服務部署、認證管理與正式環境準備
- AI 專屬範本、疑難排解指南與最佳做法

**加入我們的社群，您可以:**
- 分享 AZD + AI 使用經驗並取得協助
- 搶先體驗新的 AI 範本
- 為 AI 部署最佳做法貢獻心力
- 影響未來 AI + AZD 功能的開發

### 為課程做出貢獻
歡迎您貢獻心力! 請閱讀我們的 [貢獻指南](CONTRIBUTING.md) 了解以下詳細資訊：
- <strong>改善內容</strong>: 強化現有章節與範例
- <strong>新增範例</strong>: 新增真實案例與範本  
- <strong>翻譯</strong>: 協助維護多語言支援
- <strong>錯誤回報</strong>: 提升正確性與清晰度
- <strong>社群規範</strong>: 遵守我們的包容性社群指南

---

## 📄 課程資訊

### 授權條款
本專案採用 MIT 授權條款 - 詳情請參閱 [LICENSE](../../LICENSE) 檔案。

### Microsoft 相關學習資源

我們的團隊也製作了其他完整的學習課程：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初學者指南](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初學者指南](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初學者指南](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 代理程式
[![AZD 初學者指南](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初學者指南](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初學者指南](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 代理程式初學者指南](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初學者指南](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心學習
[![機器學習初學者指南](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![資料科學初學者指南](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初學者指南](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![網路安全初學者指南](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![網頁開發初學者指南](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT 初學者指南](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 開發初學者指南](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![Copilot AI 結對程式設計指南](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 冒險之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ 課程導覽

**🚀 準備好開始學習了嗎?**

<strong>初學者</strong>: 從以下課程開始 [第 1 章：基礎與快速入門](#-chapter-1-foundation--quick-start)  
**AI 開發人員**: 跳至 [第 2 章：AI 優先開發](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
<strong>有經驗的開發人員</strong>: 從以下章節開始 [第 3 章：設定與驗證](#️-chapter-3-configuration--authentication)

<strong>下一步</strong>: [開始第 1 章 - AZD 基礎](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->