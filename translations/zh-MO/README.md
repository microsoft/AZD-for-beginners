# AZD 初學者指南：循序漸進的學習旅程

![AZD 初學者指南](../../translated_images/zh-MO/azdbeginners.5527441dd9f74068.webp) 

[![GitHub 關注者](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub 分支](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub 星標](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 自動翻譯 (保持最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](./README.md) | [中文 (繁體，台灣)](../zh-TW/README.md) | [克羅地亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印地文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [意大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [尼日利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (法爾西語)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛文尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [斯瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [他加祿文 (菲律賓語)](../tl/README.md) | [泰米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏爾都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製儲存庫?**
>
> 此儲存庫包含 50 多種語言的翻譯，會大幅增加下載大小。如要在不下載翻譯的情況下複製儲存庫，請使用 sparse checkout：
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
> 這樣便能以快得多的速度下載完成課程所需的一切。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 azd 最新消息

> 📌 **Foundry 正式推出更新 (2026-11-09):** 已於 **`microsoft.foundry` 1.0 套件正式推出**, ，相關消息於 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)公布。使用 **`azd >= 1.37.0`** 並安裝 `azd ext install microsoft.foundry`。請依照 [託管代理程式操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 進行設定、本機測試及部署。此更新根據已發布的指引編寫，並非即時 Azure 部署；套件正式推出並不代表所有可選功能、擴充功能或 SDK 都已正式推出。

Azure Developer CLI 透過支援的主機、範本和擴充功能，支援多種應用程式類型，包括 Web 應用程式、API 和 AI 代理程式。

以下是這對你的意義：

- **用於 Foundry 開發的正式版套件.** `microsoft.foundry` 會安裝七個核心擴充功能，包括代理程式、專案和 Agent Inspector。代理程式程式碼和部署設定會一併保存在 `azure.yaml`.
- **先在本機測試，再部署程式碼.** 使用 `azd ai agent init --deploy-mode code`, `azd provision`，以及 `azd ai agent run` 檢查本機要求和回應。然後使用 `azd deploy` 在 Foundry 中進行遠端建置，無需在本機建置容器。
- **分開評估品質.** 安裝 **`azure.ai.evaluations`** 以支援 `azd ai eval generate`, `init`和 `run start`；它不包含在套件內。請將經審核的資料集和評分準則與程式碼一併保存。舊有專案請參閱 [評估與最佳化遷移指南](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **在 CI/／CD.** 成功完成 `azd up`後，使用 `azd pipeline config`設定管道。在執行器上安裝套件，並保留產生的驗證和環境設定。
- **日常使用更順暢.** 近期版本讓 `azd init` 變成具冪等性， (可安全地重複執行)，亦會 `azd auth login` 自動清除過期權杖，並新增友善的 `azd tool` 首次執行設定提示。
- **核心工作流程沒有改變.** 無論你要部署待辦事項應用程式、微服務，還是多代理程式 AI 解決方案，使用的命令都一樣。

> **Aspire 使用者注意:** Microsoft 現在只以 **Aspire** (（前稱「.NET Aspire」）)稱呼此產品。azd 對 Aspire 的支援維持不變，只有名稱有所更新。

如果你之前用過 azd，AI 支援是自然延伸，而非另一款工具或進階學習路線。如果你是從零開始，便會學到一套適用於各種情況的工作流程。

---

## 🚀 甚麼是 Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** 是一款方便開發人員使用的命令列工具，讓你輕鬆將應用程式部署到 Azure。你無需手動建立和連接數十個 Azure 資源，只需一個命令即可部署整個應用程式。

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

範本會提供應用程式和基礎結構設定。要成功部署，仍須具備受支援的服務/和模型、足夠的配額及權限、正確的輸入資料，並驗證已部署的應用程式。 `azd up` 並不會自動令範本安全、符合規範或適合用於正式環境。

---

## ❓ Azure Developer CLI 與 Azure CLI 有何分別？

這是初學者最常提出的問題。簡單來說：

| 功能 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>用途</strong> | 管理個別 Azure 資源 | 部署完整應用程式 |
| <strong>思維模式</strong> | 以基礎結構為中心 | 以應用程式為中心 |
| <strong>範例</strong> | `az webapp create --name myapp...` | `azd up` |
| <strong>學習難度</strong> | 必須了解 Azure 服務 | 只需了解自己的應用程式 |
| <strong>最適合</strong> | DevOps、基礎結構 | 開發人員、原型設計 |

### 簡單比喻

- **Azure CLI** 就像擁有建造房屋所需的所有工具，例如鎚、鋸和釘子。你可以建造任何東西，但需要懂得建築。
- **Azure Developer CLI** 就像聘請承建商：你說明想要甚麼，由他們負責建造。

### 何時使用哪一種工具

| 情境 | 使用此工具 |
|----------|----------|
| 「我想快速部署 Web 應用程式」 | `azd up` |
| 「我只需要建立一個儲存帳戶」 | `az storage account create` |
| 「我正在建置完整的 AI 應用程式」 | `azd init --template azure-search-openai-demo` |
| 「我需要偵錯特定的 Azure 資源」 | `az resource show` |
| 「我想部署到已設定的正式環境」 | 部署前請檢查設定、存取權限、成本和營運方面的關卡 `azd up --environment production` |

### 兩者可以配合使用!

AZD 和 Azure CLI 使用各自獨立的驗證和設定。AZD 請使用 `azd auth login` ，而 `az login` 只有在掛接或診斷命令明確需要 Azure CLI 時才使用。你可以同時使用兩者：
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 在 Awesome AZD 尋找範本

不用從零開始! **Awesome AZD** 是社群整理的即用型部署範本集合：

| 資源 | 說明 |
|----------|-------------|
| 🔗 [**Awesome AZD 範本庫**](https://azure.github.io/awesome-azd/) | 瀏覽 200 多個範本，並一鍵部署 |
| 🔗 [<strong>提交範本</strong>](https://github.com/Azure/awesome-azd/issues) | 向社群提交你自己的範本 |
| 🔗 [**GitHub 儲存庫**](https://github.com/Azure/awesome-azd) | 為專案加星標並瀏覽原始碼 |

### Awesome AZD 的熱門 AI 範本

請在專屬的空目錄中選擇一個範本；以下命令是不同選項。結尾的 `.` 會初始化該目錄。

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 三個步驟開始使用

開始之前，請確保你的電腦已準備好部署所選範本：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果任何必要檢查未能通過，請先修正問題，再繼續快速入門。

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

### 步驟 2：為 AZD 登入

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

如果不確定需要哪一種，請參閱 [安裝與設定](docs/chapter-01-foundation/installation.md#authentication-setup).

### 步驟 3：部署你的第一個應用程式

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 就是這樣!** 你的應用程式現在已在 Azure 上線。

### 清理資源 (切勿忘記!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 如何使用本課程

本課程旨在讓你 <strong>循序漸進地學習</strong> ——從你感到熟悉的部分開始，逐步深入：

| 你的經驗 | 從這裡開始 |
|-----------------|------------|
| **剛接觸 Azure** | [第 1 章：基礎知識](#-chapter-1-foundation--quick-start) |
| **了解 Azure，但剛接觸 AZD** | [第 1 章：基礎知識](#-chapter-1-foundation--quick-start) |
| **想部署 AI 應用程式** | [第 2 章：AI 優先開發](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| <strong>想親身練習</strong> | [🎓 互動式工作坊](workshop/README.md) ——3 至 4 小時的引導式實驗課 |
| <strong>需要正式環境的實踐模式</strong> | [第 8 章：正式環境與企業應用](#-chapter-8-production--enterprise-patterns) |

### 快速設定

1. <strong>建立此儲存庫的分支</strong>: [![GitHub 分支](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>複製儲存庫</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. <strong>尋求協助</strong>: [Azure Discord 社群](https://discord.com/invite/ByRwuEEgH4)

> **偏好在本機複製儲存庫嗎？?**

> 此儲存庫包含 50 多種語言的翻譯，大幅增加了下載大小。如要在複製時略過翻譯，請使用 sparse checkout：
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> 這樣便能取得完成課程所需的一切，同時大幅加快下載速度。


## 課程概覽

透過為循序漸進學習而設計的結構化章節，精通 Azure Developer CLI (azd)。**特別着重整合 Microsoft Foundry 以部署 AI 應用程式。**

### 為何本課程對現代開發人員至關重要

部署 AI 工作負載的開發人員通常需要以下方面的指引：
- 複雜的多服務 AI 架構
- AI 生產環境部署最佳做法  
- Azure AI 服務整合與設定
- AI 工作負載的成本最佳化
- 疑難排解 AI 專屬的部署問題

### 學習目標

完成本結構化課程後，你將能夠：
- **精通 AZD 基礎知識**：核心概念、安裝及設定
- **部署 AI 應用程式**：將 AZD 與 Microsoft Foundry 服務搭配使用
- <strong>實作基礎結構即程式碼</strong>：使用 Bicep 範本管理 Azure 資源
- <strong>疑難排解部署問題</strong>：解決常見問題並偵錯
- <strong>為生產環境作最佳化</strong>：安全性、擴展、監視及成本管理
- <strong>建置多代理程式解決方案</strong>：部署複雜的 AI 架構

## 開始之前：帳戶、存取權限和準備事項

開始第 1 章之前，請確保已準備好以下項目。本指南稍後的安裝步驟假設你已處理好這些基本事項。

- **Azure 訂用帳戶**：你可以使用現有的工作或個人帳戶訂用帳戶，也可以建立[免費試用版](https://aka.ms/azurefreetrial)以開始使用。
- **建立 Azure 資源的權限**：大部分練習都要求你至少在目標訂用帳戶或資源群組上擁有 **Contributor** 存取權。部分章節亦可能假設你可以建立資源群組、受控識別及 RBAC 指派。
- [**GitHub 帳戶**](https://github.com)：這對複製存放庫、追蹤自己的變更，以及在工作坊中使用 GitHub Codespaces 很有用。
- <strong>範本執行階段必要條件</strong>：部分範本需要 Node.js、Python、Java 或 Docker 等本機工具。開始前請執行設定驗證程式，以便及早發現缺少的工具。
- <strong>基本終端機操作知識</strong>：你不必是專家，但應熟悉執行 `git clone`、`azd auth login` 和 `azd up` 等命令。

> **使用企業訂用帳戶？**
> 如果你的 Azure 環境由管理員管理，請預先確認你可以在計劃使用的訂用帳戶或資源群組中部署資源。如果不可以，請在開始之前申請沙箱訂用帳戶或 Contributor 存取權。

> **初次使用 Azure？**
> 請先在 https://aka.ms/azurefreetrial 建立自己的 Azure 試用版或隨用隨付訂用帳戶，這樣便可以完整完成所有練習，無須等待租用戶層級的核准。

## 🗺️ 課程地圖：按章節快速導覽

每個章節均有專屬 README，包含學習目標、快速入門及練習：

| 章節 | 主題 | 課程 | 時長 | 複雜程度 |
|---------|-------|---------|----------|------------|
| **[第 1 章：基礎](docs/chapter-01-foundation/README.md)** | 開始使用 | [AZD 基礎知識](docs/chapter-01-foundation/azd-basics.md) &#124; [安裝](docs/chapter-01-foundation/installation.md) &#124; [第一個專案](docs/chapter-01-foundation/first-project.md) | 30-45 分鐘 | ⭐ |
| **[第 2 章：AI 開發](docs/chapter-02-ai-development/README.md)** | AI 優先應用程式 | [Foundry 整合](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI 代理程式](docs/chapter-02-ai-development/agents.md) &#124; [模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [工作坊](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 小時 | ⭐⭐ |
| **[第 3 章：設定](docs/chapter-03-configuration/README.md)** | 驗證與安全性 | [設定](docs/chapter-03-configuration/configuration.md) &#124; [驗證與安全性](docs/chapter-03-configuration/authsecurity.md) | 45-60 分鐘 | ⭐⭐ |
| **[第 4 章：基礎結構](docs/chapter-04-infrastructure/README.md)** | IaC 與部署 | [部署指南](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [佈建](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 小時 | ⭐⭐⭐ |
| **[第 5 章：多代理程式](docs/chapter-05-multi-agent/README.md)** | AI 代理程式解決方案 | [零售情境](examples/retail-scenario.md) &#124; [協調模式](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 小時 | ⭐⭐⭐⭐ |
| **[第 6 章：部署前準備](docs/chapter-06-pre-deployment/README.md)** | 規劃與驗證 | [部署前檢查](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [容量規劃](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU 選擇](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 小時 | ⭐⭐ |
| **[第 7 章：疑難排解](docs/chapter-07-troubleshooting/README.md)** | 偵錯與修正 | [常見問題](docs/chapter-07-troubleshooting/common-issues.md) &#124; [偵錯](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI 問題](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 小時 | ⭐⭐ |
| **[第 8 章：生產環境](docs/chapter-08-production/README.md)** | 企業模式 | [生產環境最佳做法](docs/chapter-08-production/production-ai-practices.md) | 2-3 小時 | ⭐⭐⭐⭐ |
| **[🎓 工作坊](workshop/README.md)** | 實作實驗室 | [簡介](workshop/docs/instructions/0-Introduction.md) &#124; [選擇](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [驗證](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [拆解](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [設定](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [自訂](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [總結](workshop/docs/instructions/7-Wrap-up.md) | 3-4 小時 | ⭐⭐ |

<strong>課程總時長：</strong>約 10-14 小時 | <strong>技能進階：</strong>初學者 → 可投入生產環境

---

## 📚 學習章節

<em>根據經驗程度和目標選擇學習路徑</em>

### 🚀 第 1 章：基礎與快速入門
<strong>先決條件</strong>：Azure 訂用帳戶、基本命令列知識  
<strong>時長</strong>：30-45 分鐘  
<strong>複雜程度</strong>：⭐

#### 你將學到甚麼
- 了解 Azure Developer CLI 基礎知識
- 在你的平台上安裝 AZD
- 成功部署你的第一個應用程式

#### 學習資源
- **🎯 從這裡開始**：[甚麼是 Azure Developer CLI？](#-what-is-azure-developer-cli-azd)
- **📖 理論**：[AZD 基礎知識](docs/chapter-01-foundation/azd-basics.md) - 核心概念和術語
- **⚙️ 設定**：[安裝與設定](docs/chapter-01-foundation/installation.md) - 特定平台指南
- **🛠️ 實作**：[你的第一個專案](docs/chapter-01-foundation/first-project.md) - 逐步教學
- **📋 快速參考**：[命令速查表](resources/cheat-sheet.md)

#### 實作練習
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 章節成果**：使用 AZD 成功將簡單的網絡應用程式部署至 Azure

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

**📊 所需時間：**30-45 分鐘  
<strong>📈 完成後的技能水平：</strong>能夠獨立部署基本應用程式

---

### 🤖 第 2 章：AI 優先開發（建議 AI 開發人員修讀）
<strong>先決條件</strong>：已完成第 1 章  
<strong>時長</strong>：1-2 小時  
<strong>複雜程度</strong>：⭐⭐

#### 你將學到甚麼
- Microsoft Foundry 與 AZD 整合
- 部署 AI 技術支援的應用程式
- 了解 AI 服務設定

#### 學習資源
- **🎯 從這裡開始**：[Microsoft Foundry 整合](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI 代理程式**：[AI 代理程式指南](docs/chapter-02-ai-development/agents.md) - 使用 AZD 部署智能代理程式
- **📖 模式**：[AI 模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) - 部署及管理 AI 模型
- **🛠️ 工作坊**：[AI 工作坊實驗室](docs/chapter-02-ai-development/ai-workshop-lab.md) - 讓你的 AI 解決方案做好使用 AZD 的準備
- **🎥 互動指南**：[工作坊教材](workshop/README.md) - 使用 MkDocs * DevContainer 環境進行瀏覽器學習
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

**📊 所需時間：**1-2 小時  
<strong>📈 完成後的技能水平：</strong>能夠部署 AI 學習應用程式，並識別其他投入生產環境前所需的準備事項
<strong>💰 成本認知：</strong>了解開發環境每月 $80-150 的成本，以及生產環境每月 $300-3500 的成本

#### 💰 AI 部署的成本考量

**開發環境（預估每月 $80-150）：**
- Microsoft Foundry Models（隨用隨付）：每月 $0-50（視乎權杖用量）
- AI Search（基本層）：每月 $75
- Container Apps（使用量）：每月 $0-20
- 儲存體（標準）：每月 $1-5

**生產環境（預估每月 $300-3,500+）：**
- Microsoft Foundry Models（PTU 以確保穩定效能）：每月 $3,000+，或按高用量隨用隨付
- AI Search（標準層）：每月 $250
- Container Apps（專用）：每月 $50-100
- Application Insights：每月 $5-50
- 儲存體（進階）：每月 $10-50

**💡 成本最佳化貼士：**
- 查看模型推論定價和帳戶專屬抵免額；Azure OpenAI 並未提供通用的每月 50,000 個權杖免費額度
- 不再需要時執行 `azd down` 以刪除資源，並先檢視所選環境
- 先採用按使用量計費，只有在生產環境中才升級至 PTU
- 使用 `azd provision --preview` 檢查計劃中的基礎結構，然後使用 Azure 定價計算器估算所產生資源的費用
- 啟用自動調整：只需為實際用量付費

**成本監視：**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 第 3 章：設定與驗證
<strong>先決條件</strong>：已完成第 1 章  
<strong>時長</strong>：45-60 分鐘  
<strong>複雜程度</strong>：⭐⭐

#### 你將學到甚麼
- 環境設定與管理
- 驗證與安全性最佳做法
- 資源命名與組織

#### 學習資源
- **📖 設定**：[設定指南](docs/chapter-03-configuration/configuration.md) - 環境設定
- **🔐 安全性**：[驗證模式與受控識別](docs/chapter-03-configuration/authsecurity.md) - 驗證模式
- **📝 範例**：[資料庫應用程式範例](examples/database-app/README.md) - AZD 資料庫範例

#### 實作練習
- 設定多個環境（開發、預備、生產）
- 設定受控識別驗證
- 實作特定環境設定

**💡 章節成果**：使用適當的驗證和安全性管理多個環境

---

### 🏗️ 第 4 章：基礎結構即程式碼與部署
<strong>先決條件</strong>：已完成第 1 至 3 章  
<strong>時長</strong>：1-1.5 小時  
<strong>複雜程度</strong>：⭐⭐⭐

#### 你將學到甚麼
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
<strong>先決條件</strong>：已完成第 1 至 2 章  
<strong>時長</strong>：2-3 小時  
<strong>複雜程度</strong>：⭐⭐⭐⭐

#### 你將學到甚麼
- 多代理程式架構模式
- 代理程式編排與協調
- 可投入生產環境的 AI 部署

#### 學習資源
- **🤖 精選設計**: [零售多代理解決方案](examples/retail-scenario.md) - 架構藍圖，並非完整應用程式
- **🛠️ ARM 範本**: [ARM 範本套件](../../examples/retail-multiagent-arm-template) - 基礎架構腳手架；請檢視先決條件及缺少的應用程式元件
- **📖 架構**: [多代理協調模式](docs/chapter-06-pre-deployment/coordination-patterns.md) - 模式

#### 實踐練習
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 章節成果**: 了解多代理設計，並識別基礎架構腳手架以外所需的實作、驗證及營運工作

---

### 🔍 第 6 章：部署前驗證與規劃
<strong>先決條件</strong>: 已完成第 4 章  
<strong>時長</strong>: 1 小時  
<strong>複雜程度</strong>: ⭐⭐

#### 您將學到
- 容量規劃及資源驗證
- SKU 選擇策略
- 預先檢查及自動化

#### 學習資源
- **📊 規劃**: [容量規劃](docs/chapter-06-pre-deployment/capacity-planning.md) - 資源驗證
- **💰 選擇**: [SKU 選擇](docs/chapter-06-pre-deployment/sku-selection.md) - 具成本效益的選擇
- **✅ 驗證**: [預先檢查](docs/chapter-06-pre-deployment/preflight-checks.md) - 自動化指令碼

#### 實踐練習
- 執行容量驗證指令碼
- 最佳化 SKU 選擇以節省成本
- 實作自動化部署前檢查

**💡 章節成果**: 在執行部署前驗證及最佳化部署

---

### 🚨 第 7 章：疑難排解與偵錯
<strong>先決條件</strong>: 已完成任何部署章節  
<strong>時長</strong>: 1-1.5 小時  
<strong>複雜程度</strong>: ⭐⭐

#### 您將學到
- 系統化偵錯方法
- 常見問題及解決方案
- AI 專屬疑難排解

#### 學習資源
- **🔧 常見問題**: [常見問題](docs/chapter-07-troubleshooting/common-issues.md) - 常見問題集及解決方案
- **🕵️ 偵錯**: [偵錯指南](docs/chapter-07-troubleshooting/debugging.md) - 逐步策略
- **🤖 AI 問題**: [AI 專屬疑難排解](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI 服務問題

#### 實踐練習
- 診斷部署失敗
- 解決驗證問題
- 偵錯 AI 服務連線

**💡 章節成果**: 獨立診斷並解決常見部署問題

---

### 🏢 第 8 章：生產環境與企業模式
<strong>先決條件</strong>: 已完成第 1 至 4 章  
<strong>時長</strong>: 2-3 小時  
<strong>複雜程度</strong>: ⭐⭐⭐⭐

#### 您將學到
- 生產環境部署策略
- 企業安全模式
- 監視及成本最佳化

#### 學習資源
- **🏭 生產環境**: [生產環境 AI 最佳實務](docs/chapter-08-production/production-ai-practices.md) - 企業模式
- **📝 範例**: [微服務範例](../../examples/microservices) - 複雜架構
- **📊 監視**: [Application Insights 整合](docs/chapter-06-pre-deployment/application-insights.md) - 監視

#### 實踐練習
- 實作企業安全模式
- 設定全面監視
- 透過適當的治理部署至生產環境

**💡 章節成果**: 部署具備完整生產環境功能的企業級應用程式

---

## 🎓 工作坊概覽：實作學習體驗

> **⚠️ 工作坊狀態：積極開發中**  
> 工作坊教材目前正在開發及完善中。核心模組已可使用，但部分進階章節尚未完成。我們正積極完成所有內容。[追蹤進度 →](workshop/README.md)

### 互動式工作坊教材
**透過瀏覽器工具及引導式練習，全面投入實作學習**

我們的工作坊教材提供有系統的互動式學習體驗，補充上述按章節編排的課程內容。工作坊適合自主進度學習及導師帶領的課堂。

#### 🛠️ 工作坊特色
- <strong>瀏覽器介面</strong>: 完整的 MkDocs 工作坊，具備搜尋、複製及佈景主題功能
- **GitHub Codespaces 整合**: 一鍵設定開發環境
- <strong>有系統的學習路徑</strong>: 8 個模組的引導式練習（總計 3-4 小時）
- <strong>循序漸進的方法</strong>: 簡介 → 選擇 → 驗證 → 解構 → 設定 → 自訂 → 拆除 → 總結
- **互動式 DevContainer 環境**: 預先設定的工具及相依性

#### 📚 工作坊模組結構
工作坊採用 **8 個模組的循序漸進方法**，帶您從探索一路掌握部署：

| 模組 | 主題 | 您將進行的操作 | 時長 |
|--------|-------|----------------|----------|
| **0. 簡介** | 工作坊概覽 | 了解學習目標、先決條件及工作坊結構 | 15 分鐘 |
| **1. 選擇** | 範本探索 | 探索 AZD 範本，並為您的情境選擇合適的 AI 範本 | 20 分鐘 |
| **2. 驗證** | 部署與驗證 | 使用 `azd up` 部署範本，並驗證基礎架構是否正常運作 | 30 分鐘 |
| **3. 解構** | 了解結構 | 使用 GitHub Copilot 探索範本架構、Bicep 檔案及程式碼組織方式 | 30 分鐘 |
| **4. 設定** | 深入了解 azure.yaml | 熟練掌握 `azure.yaml` 設定、生命週期掛鉤及環境變數 | 30 分鐘 |
| **5. 自訂** | 打造專屬方案 | 啟用 AI Search、追蹤及評估，並依照您的情境自訂 | 45 分鐘 |
| **6. 拆除** | 清理 | 使用 `azd down --purge` 安全地解除佈建資源 | 15 分鐘 |
| **7. 總結** | 後續步驟 | 回顧成果及重要概念，並繼續您的學習旅程 | 15 分鐘 |

**工作坊流程：**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 開始參加工作坊
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 工作坊學習成果
完成工作坊後，參加者將能夠：
- **部署生產級 AI 應用程式**: 使用 AZD 搭配 Microsoft Foundry 服務
- <strong>掌握多代理架構</strong>: 實作協同運作的 AI 代理解決方案
- <strong>實作安全最佳實務</strong>: 設定驗證及存取控制
- <strong>按規模最佳化</strong>: 設計具成本效益且效能出色的部署
- <strong>疑難排解部署</strong>: 獨立解決常見問題

#### 📖 工作坊資源
- **🎥 互動指南**: [工作坊教材](workshop/README.md) - 瀏覽器學習環境
- **📋 逐模組指示**:
  - [0. 簡介](workshop/docs/instructions/0-Introduction.md) - 工作坊概覽及目標
  - [1. 選擇](workshop/docs/instructions/1-Select-AI-Template.md) - 尋找及選擇 AI 範本
  - [2. 驗證](workshop/docs/instructions/2-Validate-AI-Template.md) - 部署及驗證範本
  - [3. 解構](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - 探索範本架構
  - [4. 設定](workshop/docs/instructions/4-Configure-AI-Template.md) - 熟練掌握 azure.yaml
  - [5. 自訂](workshop/docs/instructions/5-Customize-AI-Template.md) - 依照您的情境自訂
  - [6. 拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) - 清理資源
  - [7. 總結](workshop/docs/instructions/7-Wrap-up.md) - 回顧及後續步驟
- **🛠️ AI 工作坊實驗室**: [AI 工作坊實驗室](docs/chapter-02-ai-development/ai-workshop-lab.md) - 以 AI 為重點的練習
- **💡 快速入門**: [工作坊設定指南](workshop/README.md#browser-based-guide) - 環境設定

<strong>適合對象</strong>: 企業培訓、大學課程、自主進度學習及開發人員訓練營。

---

## 📖 深入探討：AZD 功能

除了基本功能外，AZD 還為生產環境部署提供強大的功能：

- <strong>以範本為基礎的部署</strong> - 使用預先建置的範本套用常見應用程式模式
- <strong>基礎架構即程式碼</strong> - 使用 Bicep 或 Terraform 管理 Azure 資源  
- <strong>整合式工作流程</strong> - 無縫佈建、部署及監視應用程式
- <strong>方便開發人員使用</strong> - 為提升開發人員生產力及體驗而最佳化

### **AZD + Microsoft Foundry：AI 部署的理想選擇**

**為何 AI 解決方案要使用 AZD？** AZD 可解決 AI 開發人員面對的主要挑戰：

- **為 AI 做好準備的範本** - 為 Microsoft Foundry Models、Azure AI Services 及 ML 工作負載預先設定的範本
- **安全的 AI 部署** - 為 AI 服務、API 金鑰及模型端點內建的安全模式  
- **生產級 AI 模式** - 可擴展且具成本效益的 AI 應用程式部署最佳實務
- **端對端 AI 工作流程** - 從模型開發到生產環境部署，並具備適當的監視
- <strong>成本最佳化</strong> - 為 AI 工作負載採用智慧資源配置及擴縮策略
- **Microsoft Foundry 整合** - 無縫連接至 Microsoft Foundry 模型目錄及端點

---

## 🎯 範本與範例庫

### 精選：Microsoft Foundry 範本
**如要部署 AI 應用程式，請從這裡開始！**

> **注意：** 這些範本展示各種 AI 模式。部分來自外部 Azure Samples，其他則是本機實作。

| 範本 | 章節 | 複雜程度 | 服務 | 類型 |
|----------|---------|------------|----------|------|
| [**開始使用 AI 聊天**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 第 2 章 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 外部 |
| [**開始使用 AI 代理**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 外部 |
| [**Azure Search + OpenAI 示範**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (預設) + Storage | 外部 |
| [**OpenAI 聊天應用程式快速入門**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 外部 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 外部 |
| [**Contoso 聊天 RAG**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 外部 |
| [<strong>零售多代理解決方案</strong>](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 擬議的架構及基礎架構腳手架；需要實作應用程式 | <strong>本機藍圖</strong> |

### 精選：完整學習情境
<strong>按學習章節分類的生產級應用程式範本</strong>

| 範本 | 學習章節 | 複雜程度 | 主要學習內容 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | 基本 AI 部署模式 |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | 使用 Azure AI Search 實作 RAG |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | 由代理支援的聊天及範例專屬評估測試 |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | 代理架構及函式呼叫 |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐ | 企業 AI 協調 |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 採用客戶及庫存代理的多代理架構 |

### 按範例類型學習

> **📌 本機與外部範例：**  
> <strong>本機範例</strong>（位於此存放庫中）= 請查看範例的 README，了解實作狀態及先決條件
> <strong>外部範例</strong>（Azure Samples）= 從連結的存放庫複製

#### 本機範例（可直接使用）
- [<strong>零售多代理解決方案</strong>](examples/retail-scenario.md) - 具備 ARM 基礎架構腳手架的架構藍圖
  - 擬議的客戶及庫存代理角色
  - 必須實作並驗證監視、評估及應用程式程式碼
  - 單是佈建資源並不能產生可運作的零售應用程式

#### 本機範例 - 容器應用程式（第 2 至 5 章）
**本存放庫中的全面容器部署範例：**
- [<strong>容器應用程式範例</strong>](examples/container-app/README.md) - 容器化部署完整指南
  - [簡易 Flask API](../../examples/container-app/simple-flask-api) - 具備縮減至零功能的基本 REST API
  - [微服務架構](../../examples/container-app/microservices) - 雙服務學習範例；生產環境強化工作須另行處理
  - 快速入門、生產環境及進階部署模式
  - 監視、安全及成本最佳化指引

#### 外部範例 - 簡易應用程式（第 1 至 2 章）
**複製這些 Azure Samples 存放庫以開始使用：**
- [簡易 Web 應用程式 - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 基本部署模式
- [靜態網站 - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 靜態內容部署
- [容器應用程式 - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API 部署

#### 外部範例 - 資料庫整合（第 3-4 章）  
- [資料庫應用程式 - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - 資料庫連線模式
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - 無伺服器資料工作流程

#### 外部範例 - 進階模式（第 4-8 章）
- [Java 微服務](https://github.com/Azure-Samples/java-microservices-aca-lab) - 多服務架構
- [容器應用程式作業](https://github.com/Azure-Samples/container-apps-jobs) - 背景處理  
- [企業 ML 管線](https://github.com/Azure/mlops-v2) - MLOps 參考模式；並非可直接套用的 AZD 範本

### 外部範本集
- [**官方 AZD 範本庫**](https://azure.github.io/awesome-azd/) - 精選官方及社群範本集
- [**Azure Developer CLI 範本**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn 範本文件
- [<strong>範例目錄</strong>](examples/README.md) - 附有詳細說明的本機學習範例

---

## 📚 學習資源與參考資料

### 快速參考
- [<strong>命令速查表</strong>](resources/cheat-sheet.md) - 按章節整理的重要 azd 命令
- [<strong>詞彙表</strong>](resources/glossary.md) - Azure 和 azd 術語  
- [<strong>常見問題</strong>](resources/faq.md) - 按學習章節整理的常見問題
- [<strong>學習指南</strong>](resources/study-guide.md) - 全面的練習題

### 實作工作坊
- [**AI 工作坊實驗室**](docs/chapter-02-ai-development/ai-workshop-lab.md) - 讓您的 AI 解決方案可透過 AZD 部署（2-3 小時）
- [<strong>互動式工作坊</strong>](workshop/README.md) - 使用 MkDocs 和 GitHub Codespaces 進行的 8 個模組引導式練習
  - 順序：簡介 → 選擇 → 驗證 → 解構 → 設定 → 自訂 → 拆除 → 總結

### 外部學習資源
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/)
- [Azure 狀態](https://status.azure.com/)

### 編輯器的 AI 代理技能
- [**skills.sh 上的 Microsoft Azure 技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 項開放式代理技能，涵蓋 Azure AI、Foundry、部署、診斷、成本最佳化等。可在 GitHub Copilot、Cursor、Claude Code 或任何受支援的代理中安裝：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 快速疑難排解指南

**初學者常遇到的問題及即時解決方案：**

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

**正常等候時間：**
- 簡單的 Web 應用程式：5-10 分鐘
- 含資料庫的應用程式：10-15 分鐘
- AI 應用程式：15-25 分鐘（OpenAI 佈建速度較慢）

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

- **常見問題指南：**[詳細解決方案](docs/chapter-07-troubleshooting/common-issues.md)
- **AI 專屬問題：**[AI 疑難排解](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **偵錯指南：**[逐步偵錯](docs/chapter-07-troubleshooting/debugging.md)
- **取得協助：**[Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 課程完成與認證

### 進度追蹤
追蹤您每個章節的學習進度：

- [ ] **第 1 章**：基礎與快速入門 ✅
- [ ] **第 2 章**：AI 優先開發 ✅  
- [ ] **第 3 章**：設定與驗證 ✅
- [ ] **第 4 章**：基礎結構即程式碼與部署 ✅
- [ ] **第 5 章**：多代理 AI 解決方案 ✅
- [ ] **第 6 章**：部署前驗證與規劃 ✅
- [ ] **第 7 章**：疑難排解與偵錯 ✅
- [ ] **第 8 章**：生產環境與企業模式 ✅

### 學習成效驗證
完成每個章節後，透過以下方式驗證您的知識：
1. <strong>實作練習</strong>：完成該章節的實際部署
2. <strong>知識檢核</strong>：查看該章節的常見問題部分
3. <strong>社群討論</strong>：在 Azure Discord 分享您的經驗
4. <strong>下一章節</strong>：前往下一個複雜程度級別

### 完成課程的益處
完成所有章節後，您將具備：
- <strong>生產環境經驗</strong>：已將真實 AI 應用程式部署至 Azure
- <strong>專業技能</strong>：符合企業需求的部署能力  
- <strong>社群認可</strong>：成為 Azure 開發人員社群的活躍成員
- <strong>職涯發展</strong>：掌握市場需求殷切的 AZD 和 AI 部署專業知識

---

## 🤝 社群與支援

### 取得協助與支援
- <strong>技術問題</strong>：[回報錯誤並提出功能要求](https://github.com/microsoft/azd-for-beginners/issues)
- <strong>學習問題</strong>：[Microsoft Azure Discord 社群](https://discord.gg/microsoft-azure) 和 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI 專屬協助**：加入 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>文件</strong>：[Azure Developer CLI 官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord 社群交流

**社群討論的主題：**
- 多服務部署、認證管理和生產環境就緒度
- AI 專屬範本、疑難排解指南和最佳做法

**加入我們的社群，您可以：**
- 分享您使用 AZD + AI 的經驗並取得協助
- 提前試用新的 AI 範本
- 為 AI 部署最佳做法作出貢獻
- 影響未來 AI + AZD 功能的開發

### 為課程作出貢獻
歡迎您作出貢獻！請參閱我們的[貢獻指南](CONTRIBUTING.md)，了解以下詳情：
- <strong>改善內容</strong>：完善現有章節和範例
- <strong>新增範例</strong>：加入真實情境和範本  
- <strong>翻譯</strong>：協助維護多語言支援
- <strong>錯誤回報</strong>：提升準確度和清晰度
- <strong>社群準則</strong>：遵守我們包容的社群指引

---

## 📄 課程資訊

### 授權
本專案採用 MIT 授權條款 - 詳情請參閱 [LICENSE](../../LICENSE) 檔案。

### 相關 Microsoft 學習資源

我們的團隊亦製作其他全面的學習課程：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![初學者 LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![初學者 LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![初學者 LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![初學者 AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者 Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者 MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者 AI Agents](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![初學者生成式 AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心學習
[![初學者 ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者資料科學](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者 AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者網絡安全](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![初學者 Web 開發](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者 IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![初學者 XR 開發](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![AI 結對程式設計 Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C#/.NET Copilot](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 探險之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ 課程導覽

**🚀 準備好開始學習了嗎？**

<strong>初學者</strong>：從[第 1 章：基礎與快速入門](#-chapter-1-foundation--quick-start)開始  
**AI 開發人員**：跳至[第 2 章：AI 優先開發](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
<strong>經驗豐富的開發人員</strong>：從[第 3 章：設定與驗證](#️-chapter-3-configuration--authentication)開始

<strong>下一步</strong>：[開始第 1 章 - AZD 基礎](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->