# AZD 初學者指南：有系統的學習之旅

![AZD 初學者指南](../../translated_images/zh-MO/azdbeginners.5527441dd9f74068.webp) 

[![GitHub 監察者](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub 分支](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub 星標](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 自動翻譯 (保持最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯語](../ar/README.md) | [孟加拉語](../bn/README.md) | [保加利亞語](../bg/README.md) | [緬甸語 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](./README.md) | [中文 (繁體，台灣)](../zh-TW/README.md) | [克羅地亞語](../hr/README.md) | [捷克語](../cs/README.md) | [丹麥語](../da/README.md) | [荷蘭語](../nl/README.md) | [愛沙尼亞語](../et/README.md) | [芬蘭語](../fi/README.md) | [法語](../fr/README.md) | [德語](../de/README.md) | [希臘語](../el/README.md) | [希伯來語](../he/README.md) | [印地語](../hi/README.md) | [匈牙利語](../hu/README.md) | [印尼語](../id/README.md) | [意大利語](../it/README.md) | [日語](../ja/README.md) | [卡納達語](../kn/README.md) | [高棉語](../km/README.md) | [韓語](../ko/README.md) | [立陶宛語](../lt/README.md) | [馬來語](../ms/README.md) | [馬拉雅拉姆語](../ml/README.md) | [馬拉地語](../mr/README.md) | [尼泊爾語](../ne/README.md) | [奈及利亞皮欽語](../pcm/README.md) | [挪威語](../no/README.md) | [波斯語 (波斯語)](../fa/README.md) | [波蘭語](../pl/README.md) | [葡萄牙語 (巴西)](../pt-BR/README.md) | [葡萄牙語 (葡萄牙)](../pt-PT/README.md) | [旁遮普語 (古木基文)](../pa/README.md) | [羅馬尼亞語](../ro/README.md) | [俄語](../ru/README.md) | [塞爾維亞語 (西里爾字母)](../sr/README.md) | [斯洛伐克語](../sk/README.md) | [斯洛文尼亞語](../sl/README.md) | [西班牙語](../es/README.md) | [斯瓦希里語](../sw/README.md) | [瑞典語](../sv/README.md) | [他加祿語 (菲律賓語)](../tl/README.md) | [泰米爾語](../ta/README.md) | [泰盧固語](../te/README.md) | [泰語](../th/README.md) | [土耳其語](../tr/README.md) | [烏克蘭語](../uk/README.md) | [烏爾都語](../ur/README.md) | [越南語](../vi/README.md)

> **建議在本機複製存放庫?**
>
> 此存放庫包含 50 多種語言的翻譯，會大幅增加下載容量。如要在不下載翻譯的情況下複製存放庫，請使用稀疏檢出：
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
> 這樣就能取得完成課程所需的一切，同時大幅加快下載速度。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 azd 最新消息

> **範例驗證基準 (2026-12-10):** 最新的穩定核心版本是
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> 此版本變更了環境替代方式，以保留引號、反斜線，
> 以及 Bicep 中的新行/Terraform 參數。現有管道應重新執行
> `azd pipeline config` 並檢視產生的變更。新的
> `azd infra generate` 擴充功能提供者支援仍屬於 <strong>預覽</strong>.
> 請參閱 [範例驗證記錄](examples/VALIDATION.md) 以了解實際已
> 檢查的內容；發行版本檢閱並不代表成功部署至雲端。

### 12 月範例的檢查結果對你的學習有何意義

先從 [四個本機應用程式範例](examples/README.md)開始，它們有
附有日期的 Azure 驗證證據。零售庫存和嵌入呼叫
也已通過，但完整的多區域零售部署仍受阻；
其容器只是佔位內容，並非可運作的多代理程式應用程式。

完整的 Bookworm [開發容器映像](docs/chapter-01-foundation/dev-containers.md)
可成功建置。在驗證網絡上，預設的建立後步驟因公用 PyPI TLS 失敗而中止；
明確指定經憑證驗證的鏡像則完成了設定。在十個已鎖定版本的
外部存放庫中，20 項元件建置測試中有 11 項/已完成，另有 9 項
仍受阻。這些結果並不能證明外部 Azure 部署已獲驗證。
請使用 [學習指南](resources/study-guide.md) 了解練習步驟，並參閱
[驗證記錄](examples/VALIDATION.md) 了解確切的證據和限制。

> 📌 **Foundry 正式上市更新 (2026-11-09):** 此 **`microsoft.foundry` 1.0 套件已正式推出**, 並於 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)公布。請使用 **`azd >= 1.37.0`** 並安裝此套件。 `azd ext install microsoft.foundry`請按照 [託管代理程式逐步指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 進行設定、本機測試和部署。此更新以已發布的指引為依據，並非即時 Azure 部署結果；套件正式推出不代表每項選用功能、擴充功能或 SDK 都已正式推出。

Azure Developer CLI 透過支援的主機、範本和擴充功能，支援多種應用程式類型，包括 Web 應用程式、API 和 AI 代理程式。

這對你來說代表：

- **用於 Foundry 開發的正式版套件.** `microsoft.foundry` 會安裝七個核心擴充功能，包括代理程式、專案和 Agent Inspector。代理程式程式碼和部署設定會一同保存在 `azure.yaml`.
- **先在本機測試，再部署程式碼.** 使用 `azd ai agent init --deploy-mode code`, `azd provision`和 `azd ai agent run` 檢查本機要求和回應。然後使用 `azd deploy` 在 Foundry 中進行遠端建置，無需在本機建置容器。
- **分開衡量品質.** 安裝 **`azure.ai.evaluations`** 以支援 `azd ai eval generate`, `init`和 `run start`；此功能不包含在套件內。請將經審核的資料集和評分準則與程式碼一同保存。舊有專案應按照 [評估與最佳化移轉指南](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **在 CI 中重用設定/CD.** 成功完成 `azd up`後，使用 `azd pipeline config`設定管道。在執行器上安裝套件，並保留產生的驗證和環境設定。
- **日常操作更順暢.** 近期版本已讓 `azd init` 具備冪等性 (可安全地重複執行)，讓 `azd auth login` 自動清除過期權杖，並加入方便易用的 `azd tool` 首次執行設定提示。
- **核心工作流程並無改變.** 無論你要部署待辦事項應用程式、微服務，還是多代理程式 AI 解決方案，所使用的命令都相同。

> **Aspire 使用者須知:** Microsoft 現在只以 **Aspire** (（前稱「.NET Aspire」）)稱呼此產品。azd 對 Aspire 的支援並無改變，只有名稱更新。

如果你以前用過 azd，AI 支援是順理成章的延伸，而非獨立工具或進階學習路線。如果你是從零開始，便會學到一套適用於各類工作的流程。

---

## 🚀 甚麼是 Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** 是一款方便開發人員使用的命令列工具，讓你輕鬆將應用程式部署至 Azure。你無需手動建立和連接數十項 Azure 資源，只需一個命令即可部署整個應用程式。

### 的神奇之處 `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

範本提供應用程式和基礎架構設定。要成功部署，仍須具備受支援的服務/模型、足夠的配額和權限、正確的輸入，以及對已部署應用程式進行驗證。 `azd up` 並不會自動令範本變得安全、符合規範或適合用於正式環境。

---

## ❓ Azure Developer CLI 與 Azure CLI 有甚麼分別？

這是初學者最常問的問題。簡單來說：

| 功能 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>用途</strong> | 管理個別 Azure 資源 | 部署完整應用程式 |
| <strong>思維方式</strong> | 以基礎架構為重心 | 以應用程式為重心 |
| <strong>例子</strong> | `az webapp create --name myapp...` | `azd up` |
| <strong>學習曲線</strong> | 必須了解 Azure 服務 | 只需了解你的應用程式 |
| <strong>最適合</strong> | DevOps、基礎架構 | 開發人員、原型製作 |

### 簡單比喻

- **Azure CLI** 就像擁有建造房屋所需的所有工具——錘子、鋸子、釘子。你可以建造任何東西，但必須懂得建築。
- **Azure Developer CLI** 就像聘請承建商——你說明想要甚麼，由他們負責建造。

### 何時使用哪一種工具

| 情況 | 使用此工具 |
|----------|----------|
| 「我想快速部署 Web 應用程式」 | `azd up` |
| 「我只需要建立一個儲存體帳戶」 | `az storage account create` |
| 「我正在建置完整的 AI 應用程式」 | `azd init --template azure-search-openai-demo` |
| 「我需要偵錯特定的 Azure 資源」 | `az resource show` |
| 「我想部署至已設定的正式環境」 | 操作前請檢查設定、存取權限、成本和營運把關條件 `azd up --environment production` |

### 兩者如何配合使用!

AZD 和 Azure CLI 各自使用獨立的驗證和設定。AZD 請使用 `azd auth login` ，而在掛接或診斷命令明確需要 Azure CLI 時，則使用 `az login` 。你可以同時使用兩者：
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 在 Awesome AZD 尋找範本

無需從零開始! **Awesome AZD** 是社群整理的即用型範本集合：

| 資源 | 說明 |
|----------|-------------|
| 🔗 [**Awesome AZD 範本庫**](https://azure.github.io/awesome-azd/) | 瀏覽 200 多個範本，並一鍵部署 |
| 🔗 [<strong>提交範本</strong>](https://github.com/Azure/awesome-azd/issues) | 向社群貢獻你自己的範本 |
| 🔗 [**GitHub 存放庫**](https://github.com/Azure/awesome-azd) | 為專案加星標並探索原始碼 |

### Awesome AZD 的熱門 AI 範本

請在各自的空白目錄中選用一個範本；以下命令是不同的替代方案。結尾的 `.` 會初始化該目錄。

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 三步開始使用

開始前，請確保你的電腦已準備好部署所選範本：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果任何必要檢查未能通過，請先修正問題，然後再繼續快速開始。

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

如果你不確定需要哪一個，請按照 [安裝與設定](docs/chapter-01-foundation/installation.md#authentication-setup).

### 第 3 步：部署你的第一個應用程式

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200，並顯示 `"status": "healthy"`部署完成訊息
本身並不能證明應用程式正常運作。舊版 `todo-nodejs-mongo`
範本已封存；此快速入門請使用維護中的本機範例。

### 清理 (切勿忘記!)

```bash
# Review the resources before confirming their removal
azd down
```

請從已選取的範例目錄執行清理，並在確認前檢查正確的環境
和資源群組。請在 Azure 中驗證是否已移除；已提交
刪除要求不代表已完成刪除。重複使用的 Foundry 資源和零售 ARM
部署需要各自進行 [清理檢查](examples/README.md#cleanup).
請勿將憑證、私人帳戶/資源識別碼及環境傾印
提交至 commit、問題追蹤或提取要求中。

---

## 📚 如何使用本課程

本課程旨在讓你 <strong>循序漸進地學習</strong> ——從你熟悉的內容開始，逐步深入：

| 你的經驗 | 從這裡開始 |
|-----------------|------------|
| **完全不熟悉 Azure** | [第 1 章：基礎](#-chapter-1-foundation--quick-start) |
| **認識 Azure，但不熟悉 AZD** | [第 1 章：基礎](#-chapter-1-foundation--quick-start) |
| **想部署 AI 應用程式** | [第 2 章：AI 優先開發](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| <strong>想進行實作練習</strong> | [🎓 互動工作坊](workshop/README.md) — 3 至 4 小時的指導實驗 |
| <strong>需要正式環境模式</strong> | [第 8 章：正式環境與企業級](#-chapter-8-production--enterprise-patterns) |

### 快速設定

1. **Fork 此儲存庫**: [![GitHub 分支](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>複製儲存庫</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. <strong>尋求協助</strong>: [Azure Discord 社群](https://discord.com/invite/ByRwuEEgH4)

> **偏好在本機複製儲存庫？?**

> 此儲存庫包含 50 多種語言的翻譯，會大幅增加下載大小。若要在不下載翻譯的情況下複製，請使用 sparse checkout：
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> 這樣即可取得完成課程所需的一切，同時大幅加快下載速度。


## 課程概覽

精通 Azure Developer CLI (azd) 並透過按循序學習而設計的章節逐步掌握。 **特別著重於透過 Microsoft Foundry 整合部署 AI 應用程式.**

### 本課程對現代開發人員至關重要的原因

部署 AI 工作負載的開發人員通常需要以下方面的指引：
- 複雜的多服務 AI 架構
- 正式環境 AI 部署最佳做法  
- Azure AI 服務整合與設定
- AI 工作負載的成本最佳化
- AI 特定部署問題的疑難排解

### 學習目標

完成本課程後，你將能夠：
- **精通 AZD 基礎知識**: 核心概念、安裝及設定
- **部署 AI 應用程式**: 將 AZD 與 Microsoft Foundry 服務搭配使用
- <strong>實作基礎架構即程式碼</strong>: 使用 Bicep 範本管理 Azure 資源
- <strong>疑難排解部署</strong>: 解決常見問題並偵錯
- <strong>為正式環境作最佳化</strong>: 安全性、擴充、監察及成本管理
- <strong>建置多代理程式方案</strong>: 部署複雜的 AI 架構

## 開始之前：帳戶、存取權限及假設

開始第 1 章之前，請確保已準備好以下項目。本指南稍後的安裝步驟假設這些基本事項已處理妥當。

- **Azure 訂用帳戶**: 你可以使用工作帳戶或個人帳戶中的現有訂用帳戶，亦可建立 [免費試用](https://aka.ms/azurefreetrial) 以開始使用。
- **建立 Azure 資源的權限**: 大部分練習都要求你至少擁有目標訂用帳戶或資源群組的 **Contributor** 存取權。部分章節亦假設你可以建立資源群組、受控識別及 RBAC 指派。
- [**GitHub 帳戶**](https://github.com)：這有助於複製儲存庫、追蹤自己的變更，以及在工作坊中使用 GitHub Codespaces。
- <strong>範本執行階段先決條件</strong>: 部分範本需要 Node.js、Python、Java 或 Docker 等本機工具。開始之前請執行設定驗證程式，以便及早找出缺少的工具。
- <strong>基本終端機使用經驗</strong>: 你不必是專家，但應熟悉執行諸如 `git clone`, `azd auth login`，以及 `azd up`.

> **在企業訂用帳戶中工作?**
> 如果你的 Azure 環境由管理員管理，請預先確認你可以在計劃使用的訂用帳戶或資源群組中部署資源。如果不可以，請在開始前申請沙盒訂用帳戶或 Contributor 存取權。

> **初次使用 Azure?**
> 請使用自己的 Azure 試用或隨用隨付訂用帳戶，網址為 https://aka.ms/azurefreetrial 這樣便可從頭到尾完成練習，無需等待租用戶層級的核准。

## 🗺️ 課程地圖：按章節快速導覽

每章均有專屬 README，包含學習目標、快速入門及練習：

| 章節 | 主題 | 課程 | 時長 | 難度 |
|---------|-------|---------|----------|------------|
| **[第 1 章：基礎](docs/chapter-01-foundation/README.md)** | 開始使用 | [AZD 基礎](docs/chapter-01-foundation/azd-basics.md) &#124; [安裝](docs/chapter-01-foundation/installation.md) &#124; [第一個專案](docs/chapter-01-foundation/first-project.md) | 30–45 分鐘 | ⭐ |
| **[第 2 章：AI 開發](docs/chapter-02-ai-development/README.md)** | AI 優先應用程式 | [Foundry 整合](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI 代理程式](docs/chapter-02-ai-development/agents.md) &#124; [模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [工作坊](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 小時 | ⭐⭐ |
| **[第 3 章：設定](docs/chapter-03-configuration/README.md)** | 驗證與安全性 | [設定](docs/chapter-03-configuration/configuration.md) &#124; [驗證與安全性](docs/chapter-03-configuration/authsecurity.md) | 45–60 分鐘 | ⭐⭐ |
| **[第 4 章：基礎架構](docs/chapter-04-infrastructure/README.md)** | IaC 與部署 | [部署指南](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [佈建](docs/chapter-04-infrastructure/provisioning.md) | 1–1.5 小時 | ⭐⭐⭐ |
| **[第 5 章：多代理程式](docs/chapter-05-multi-agent/README.md)** | AI 代理程式方案 | [零售情境](examples/retail-scenario.md) &#124; [協調模式](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 小時 | ⭐⭐⭐⭐ |
| **[第 6 章：部署前](docs/chapter-06-pre-deployment/README.md)** | 規劃與驗證 | [部署前檢查](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [容量規劃](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU 選擇](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 小時 | ⭐⭐ |
| **[第 7 章：疑難排解](docs/chapter-07-troubleshooting/README.md)** | 偵錯與修正 | [常見問題](docs/chapter-07-troubleshooting/common-issues.md) &#124; [偵錯](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI 問題](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1.5 小時 | ⭐⭐ |
| **[第 8 章：正式環境](docs/chapter-08-production/README.md)** | 企業級模式 | [正式環境實務](docs/chapter-08-production/production-ai-practices.md) | 2–3 小時 | ⭐⭐⭐⭐ |
| **[🎓 工作坊](workshop/README.md)** | 實作實驗 | [介紹](workshop/docs/instructions/0-Introduction.md) &#124; [選擇](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [驗證](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [解構](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [設定](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [自訂](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [總結](workshop/docs/instructions/7-Wrap-up.md) | 3–4 小時 | ⭐⭐ |

**課程總時長:** ~10–14 小時 | **技能進程:** 初學者 → 可用於正式環境

---

## 📚 學習章節

<em>根據你的經驗程度和目標選擇學習路徑</em>

### 🚀 第 1 章：基礎與快速入門
<strong>先決條件</strong>: Azure 訂用帳戶、基本命令列知識  
<strong>時長</strong>: 30–45 分鐘  
<strong>難度</strong>: ⭐

#### 你將學到的內容
- 了解 Azure Developer CLI 基礎知識
- 在你的平台上安裝 AZD
- 首次成功部署

#### 學習資源
- **🎯 從這裡開始**: [甚麼是 Azure Developer CLI？](#-what-is-azure-developer-cli-azd)
- **📖 理論**: [AZD 基礎](docs/chapter-01-foundation/azd-basics.md) — 核心概念及術語
- **⚙設定**: [安裝與設定](docs/chapter-01-foundation/installation.md) — 各平台專屬指南
- **🛠實作**: [你的第一個專案](docs/chapter-01-foundation/first-project.md) — 逐步教學
- **📋 快速參考**: [命令速查表](resources/cheat-sheet.md)

#### 實作練習
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 章節成果**: 使用 AZD 成功將簡單的 Web 應用程式部署至 Azure

**✅ 成功驗證:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 所需時間:** 30–45 分鐘  
**📈 完成後的技能水平:** 能夠獨立部署基本應用程式

---

### 🤖 第 2 章：AI 優先開發 (建議 AI 開發人員閱讀)
<strong>先決條件</strong>: 已完成第 1 章  
<strong>時長</strong>: 1–2 小時  
<strong>難度</strong>: ⭐⭐

#### 你將學到的內容
- Microsoft Foundry 與 AZD 的整合
- 部署 AI 技術應用程式
- 了解 AI 服務設定

#### 學習資源
- **🎯 從這裡開始**: [Microsoft Foundry 整合](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI 代理程式**: [AI 代理程式指南](docs/chapter-02-ai-development/agents.md) — 使用 AZD 部署智能代理程式
- **📖 模式**: [AI 模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) — 部署及管理 AI 模型
- **🛠工作坊**: [AI 工作坊實驗](docs/chapter-02-ai-development/ai-workshop-lab.md) — 讓你的 AI 方案支援 AZD
- **🎥 互動指南**: [工作坊教材](workshop/README.md) — 透過 MkDocs 在瀏覽器中學習 * DevContainer 環境
- **📋 範本**: [Microsoft Foundry 範本](#featured-microsoft-foundry-templates)
- **📝 範例**: [AZD 部署範例](examples/README.md)

#### 實作練習
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 章節成果**: 部署及設定具備 RAG 功能的 AI 技術聊天應用程式

**✅ 成功驗證:**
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

**📊 所需時間:** 1–2 小時  
**📈 完成後的技能水平:** 能夠部署 AI 學習應用程式，並識別其他正式環境就緒要求
**💰 成本意識:** 了解 $80-150/每月開發成本， $300-3500/每月正式環境成本

#### 💰 AI 部署的成本考量

**開發環境 (預估 $80-150/每月):**
- Microsoft Foundry 模型 (隨用隨付): $0-50/每月 (根據 Token 使用量)
- AI Search (基本層): $75/每月
- Container Apps (Consumption): $0-20/每月
- 儲存體 (Standard): $1-5/每月

**正式環境 (預估 $300-3,500+/每月):**
- Microsoft Foundry 模型 (PTU，以確保效能穩定): $3,000+/每月或高用量隨用隨付
- AI Search (Standard 層): $250/每月
- Container Apps (Dedicated): $50-100/每月
- Application Insights： $5-50/每月
- 儲存體 (Premium): $10-50/每月

**💡 成本最佳化貼士:**
- 檢查模型推論定價及帳戶專屬抵免額；Azure OpenAI 並沒有通用的每月 50,000 個 Token 免費額度
- 執行 `azd down` 以便在不再需要時刪除資源，並先檢查已選取的環境
- 先採用以用量為基礎的計費方式，只有在正式環境中才升級至 PTU
- 使用 `azd provision --preview` 檢查規劃的基礎架構，然後使用 Azure 定價計算機為相關資源估價
- 啟用自動調整：只為實際用量付費

**成本監察:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 第 3 章：設定與驗證
<strong>先決條件</strong>: 已完成第 1 章  
<strong>時長</strong>: 45–60 分鐘  
<strong>複雜程度</strong>: ⭐⭐

#### 你將學到的內容
- 環境設定與管理
- 驗證與安全最佳做法
- 資源命名與組織

#### 學習資源
- **📖 設定**: [設定指南](docs/chapter-03-configuration/configuration.md) - 環境設定
- **🔐 安全性**: [驗證模式與受管理身分](docs/chapter-03-configuration/authsecurity.md) - 驗證模式
- **📝 範例**: [資料庫應用程式範例](examples/database-app/README.md) - AZD 資料庫範例

#### 實作練習
- 設定多個環境 (開發、預備、生產)
- 設定受管理身分驗證
- 實作環境專屬設定

**💡 章節成果**: 以適當的驗證和安全性管理多個環境

---

### 🏗️ 第 4 章：基礎結構即程式碼與部署
<strong>先決條件</strong>: 已完成第 1 至 3 章  
<strong>所需時間</strong>: 1–1.5 小時  
<strong>複雜程度</strong>: ⭐⭐⭐

#### 你將學到的內容
- 進階部署模式
- 使用 Bicep 實作基礎結構即程式碼
- 資源佈建策略

#### 學習資源
- **📖 部署**: [部署指南](docs/chapter-04-infrastructure/deployment-guide.md) - 完整工作流程
- **🏗️ 佈建**: [佈建資源](docs/chapter-04-infrastructure/provisioning.md) - Azure 資源管理
- **📝 範例**: [Container App 範例](../../examples/container-app) - 容器化部署

#### 實作練習
- 建立自訂 Bicep 範本
- 部署多服務應用程式
- 實作藍綠部署策略

**💡 章節成果**: 使用自訂基礎結構範本部署複雜的多服務應用程式

---

### 🎯 第 5 章：多代理程式 AI 解決方案 (進階)
<strong>先決條件</strong>: 已完成第 1 至 2 章  
<strong>所需時間</strong>: 2–3 小時  
<strong>複雜程度</strong>: ⭐⭐⭐⭐

#### 你將學到的內容
- 多代理程式架構模式
- 代理程式協調與協作
- 可供正式環境使用的 AI 部署

#### 學習資源
- **🤖 特色設計**: [零售業多代理程式解決方案](examples/retail-scenario.md) - 架構藍圖，並非完整應用程式
- **🛠️ ARM 範本**: [ARM 範本套件](../../examples/retail-multiagent-arm-template) - 基礎結構雛形；請檢視先決條件及缺少的應用程式元件
- **📖 架構**: [多代理程式協作模式](docs/chapter-06-pre-deployment/coordination-patterns.md) - 模式

#### 實作練習
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 章節成果**: 了解多代理程式設計，並找出基礎結構雛形以外所需的實作、驗證及營運工作

---

### 🔍 第 6 章：部署前驗證與規劃
<strong>先決條件</strong>: 已完成第 4 章  
<strong>所需時間</strong>: 1 小時  
<strong>複雜程度</strong>: ⭐⭐

#### 你將學到的內容
- 容量規劃與資源驗證
- SKU 選擇策略
- 部署前檢查與自動化

#### 學習資源
- **📊 規劃**: [容量規劃](docs/chapter-06-pre-deployment/capacity-planning.md) - 資源驗證
- **💰 選擇**: [SKU 選擇](docs/chapter-06-pre-deployment/sku-selection.md) - 具成本效益的選擇
- **✅ 驗證**: [部署前檢查](docs/chapter-06-pre-deployment/preflight-checks.md) - 自動化指令碼

#### 實作練習
- 執行容量驗證指令碼
- 最佳化 SKU 選擇以降低成本
- 實作自動化部署前檢查

**💡 章節成果**: 在執行部署前先驗證並最佳化部署

---

### 🚨 第 7 章：疑難排解與偵錯
<strong>先決條件</strong>: 已完成任何部署章節  
<strong>所需時間</strong>: 1–1.5 小時  
<strong>複雜程度</strong>: ⭐⭐

#### 你將學到的內容
- 系統化偵錯方法
- 常見問題與解決方法
- AI 專屬疑難排解

#### 學習資源
- **🔧 常見問題**: [常見問題](docs/chapter-07-troubleshooting/common-issues.md) - 常見問題與解決方法
- **🕵️ 偵錯**: [偵錯指南](docs/chapter-07-troubleshooting/debugging.md) - 逐步策略
- **🤖 AI 問題**: [AI 專屬疑難排解](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI 服務問題

#### 實作練習
- 診斷部署失敗
- 解決驗證問題
- 偵錯 AI 服務連線

**💡 章節成果**: 獨立診斷並解決常見部署問題

---

### 🏢 第 8 章：正式環境與企業模式
<strong>先決條件</strong>: 已完成第 1 至 4 章  
<strong>所需時間</strong>: 2–3 小時  
<strong>複雜程度</strong>: ⭐⭐⭐⭐

#### 你將學到的內容
- 正式環境部署策略
- 企業安全模式
- 監視與成本最佳化

#### 學習資源
- **🏭 正式環境**: [正式環境 AI 最佳做法](docs/chapter-08-production/production-ai-practices.md) - 企業模式
- **📝 範例**: [微服務範例](../../examples/microservices) - 複雜架構
- **📊 監視**: [Application Insights 整合](docs/chapter-06-pre-deployment/application-insights.md) - 監視

#### 實作練習
- 實作企業安全模式
- 設定全面監視
- 在適當的治理下部署至正式環境

**💡 章節成果**: 部署具備完整正式環境功能的企業級應用程式

---

## 🎓 工作坊概覽：實作學習體驗

> **⚠️ 工作坊狀態：積極開發中**  
> 工作坊教材目前正在編製和完善中。核心模組已可使用，但部分進階章節尚未完成。我們正積極完成所有內容。 [追蹤進度 →](workshop/README.md)

### 互動式工作坊教材
**透過瀏覽器工具和引導式練習，享受全面的實作學習體驗**

我們的工作坊教材提供有系統的互動式學習體驗，與上方以章節為基礎的課程相輔相成。工作坊適合自定進度學習及導師帶領的課程。

#### 🛠️ 工作坊特色
- <strong>瀏覽器介面</strong>: 完整的 MkDocs 工作坊，具備搜尋、複製和主題功能
- **GitHub Codespaces 整合**: 一鍵設定開發環境
- <strong>有系統的學習路徑</strong>: 8 個引導式練習模組 (總共 3–4 小時)
- <strong>循序漸進的方法</strong>: 簡介 → 選擇 → 驗證 → 解構 → 設定 → 自訂 → 拆除 → 總結
- **互動式 DevContainer 環境**: 預先設定的工具和相依項目

#### 📚 工作坊模組架構
工作坊採用 **8 模組循序漸進的方法** 帶領你從探索到精通部署：

| 模組 | 主題 | 活動內容 | 所需時間 |
|--------|-------|----------------|----------|
| **0. 簡介** | 工作坊概覽 | 了解學習目標、先決條件和工作坊架構 | 15 分鐘 |
| **1. 選擇** | 範本探索 | 探索 AZD 範本，並為你的情境選擇合適的 AI 範本 | 20 分鐘 |
| **2. 驗證** | 部署與確認 | 使用 `azd up` 部署範本，並驗證基礎結構是否正常運作 | 30 分鐘 |
| **3. 解構** | 了解結構 | 使用 GitHub Copilot 探索範本架構、Bicep 檔案及程式碼組織方式 | 30 分鐘 |
| **4. 設定** | 深入了解 azure.yaml | 精通 `azure.yaml` 設定、生命週期掛勾和環境變數 | 30 分鐘 |
| **5. 自訂** | 打造專屬版本 | 啟用 AI Search、追蹤、評估，並按你的情境進行自訂 | 45 分鐘 |
| **6. 拆除** | 清理 | 使用 `azd down --purge` | 15 分鐘 |
| **7. 總結** | 後續步驟 | 回顧成果和重要概念，繼續你的學習之旅 | 15 分鐘 |

**工作坊流程:**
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
完成工作坊後，參加者將能夠：
- **部署正式環境 AI 應用程式**: 搭配 Microsoft Foundry 服務使用 AZD
- <strong>精通多代理程式架構</strong>: 實作協作式 AI 代理程式解決方案
- <strong>實作安全最佳做法</strong>: 設定驗證和存取控制
- <strong>針對規模擴展進行最佳化</strong>: 設計具成本效益且高效能的部署
- <strong>疑難排解部署</strong>: 獨立解決常見問題

#### 📖 工作坊資源
- **🎥 互動式指南**: [工作坊教材](workshop/README.md) - 瀏覽器式學習環境
- **📋 逐模組指引**:
  - [0. 簡介](workshop/docs/instructions/0-Introduction.md) - 工作坊概覽和目標
  - [1. 選擇](workshop/docs/instructions/1-Select-AI-Template.md) - 尋找並選擇 AI 範本
  - [2. 驗證](workshop/docs/instructions/2-Validate-AI-Template.md) - 部署並確認範本
  - [3. 解構](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - 探索範本架構
  - [4. 設定](workshop/docs/instructions/4-Configure-AI-Template.md) - 精通 azure.yaml
  - [5. 自訂](workshop/docs/instructions/5-Customize-AI-Template.md) - 按你的情境進行自訂
  - [6. 拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) - 清理資源
  - [7. 總結](workshop/docs/instructions/7-Wrap-up.md) - 回顧與後續步驟
- **🛠️ AI 工作坊實驗室**: [AI 工作坊實驗室](docs/chapter-02-ai-development/ai-workshop-lab.md) - 以 AI 為重點的練習
- **💡 快速入門**: [工作坊設定指南](workshop/README.md#browser-based-guide) - 環境設定

<strong>適用對象</strong>: 企業培訓、大學課程、自定進度學習和開發人員訓練營。

---

## 📖 深入了解：AZD 功能

除了基本功能外，AZD 還提供強大的功能，以支援正式環境部署：

- <strong>以範本為基礎的部署</strong> - 使用預先建置的範本，套用常見的應用程式模式
- <strong>基礎結構即程式碼</strong> - 使用 Bicep 或 Terraform 管理 Azure 資源  
- <strong>整合式工作流程</strong> - 無縫佈建、部署和監視應用程式
- <strong>方便開發人員使用</strong> - 專為提升開發人員的工作效率和體驗而最佳化

### **AZD + Microsoft Foundry：AI 部署的完美組合**

**為何使用 AZD 開發 AI 解決方案?** AZD 可解決 AI 開發人員面對的首要挑戰：

- **適用於 AI 的範本** - 為 Microsoft Foundry Models、Azure AI Services 和 ML 工作負載預先設定的範本
- **安全的 AI 部署** - 內建 AI 服務、API 金鑰和模型端點的安全模式  
- **正式環境 AI 模式** - 可擴展且具成本效益的 AI 應用程式部署最佳做法
- **端對端 AI 工作流程** - 從模型開發到正式環境部署，並配合適當的監視
- <strong>成本最佳化</strong> - AI 工作負載的智慧型資源配置和擴展策略
- **Microsoft Foundry 整合** - 無縫連接至 Microsoft Foundry 模型目錄和端點

---

## 🎯 範本與範例程式庫

### 精選：Microsoft Foundry 範本
**如要部署 AI 應用程式，請由此開始!**

> **注意:** 這些範本展示不同的 AI 模式。部分來自外部 Azure Samples，其他則為本機實作。

| 範本 | 章節 | 複雜程度 | 服務 | 類型 |
|----------|---------|------------|----------|------|
| [**開始使用 AI 聊天**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 第 2 章 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 外部 |
| [**開始使用 AI 代理程式**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 外部 |
| [**Azure Search + OpenAI 示範**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (預設) + Storage | 外部 |
| [**OpenAI Chat App 快速入門**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 外部 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 外部 |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 外部 |
| [<strong>零售業多代理程式解決方案</strong>](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 建議架構和基礎結構雛形；需要實作應用程式 | <strong>本機藍圖</strong> |

### 精選：完整學習情境
**依章節整理的學習範本；請確認各上游專案的狀態**

以下 `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`，以及 `contoso-chat` 儲存庫已於 <strong>封存</strong>
（截至 2026 年 12 月 10 日的查核結果）。以下連結僅供歷史參考，
並非持續維護的部署建議。請使用
[本機應用程式](examples/README.md) 或已檢視其先決條件的有效範本。此處沒有任何外部範本獲認證為可供正式環境使用。
範本

| 學習章節 | 複雜程度 | 主要學習內容 | 主要學習內容 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | 基本 AI 部署模式 |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | 使用 Azure AI Search 實作 RAG |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | 具備代理的聊天及範例專屬評估測試 |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | 代理架構及函式呼叫 |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐ | 企業 AI 協調 |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 採用 Customer 和 Inventory 代理的多代理架構 |

### 按範例類型學習

> **📌 本機與外部範例:**  
> <strong>本機範例</strong> (在此存放庫中) = 查看範例的 README，了解實作狀態及先決條件
> <strong>外部範例</strong> (Azure 範例) = 從連結的存放庫複製

#### 本機範例 (可供使用)
- [<strong>零售多代理解決方案</strong>](examples/retail-scenario.md) - 採用 ARM 基礎架構框架的架構藍圖
  - 建議的 Customer 和 Inventory 代理角色
  - 監控、評估及應用程式程式碼必須實作並驗證
  - 單靠佈建資源並不能建立可運作的零售應用程式

#### 本機範例 - 容器應用程式 (第 2 至 5 章)
**此存放庫內完整的容器部署範例:**
- [<strong>容器應用程式範例</strong>](examples/container-app/README.md) - 容器化部署的完整指南
  - [簡易 Flask API](../../examples/container-app/simple-flask-api) - 具備縮減至零功能的基本 REST API
  - [微服務架構](../../examples/container-app/microservices) - 雙服務學習範例；正式環境強化工作屬額外事項
  - 快速入門、正式環境及進階部署模式
  - 監控、安全性及成本最佳化指南

#### 外部範例 - 簡易應用程式 (第 1 至 2 章)
**歷史參考資料及正在使用的容器範例 (使用前請先檢查狀態):**
- [簡易 Web 應用程式 - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 基本部署模式
- [靜態網站 - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 靜態內容部署
- [容器應用程式 - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API 部署

#### 外部範例 - 資料庫整合 (第 3 至 4 章)  
- [資料庫應用程式 - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - 資料庫連線模式
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - 無伺服器資料工作流程

#### 外部範例 - 進階模式 (第 4 至 8 章)
- [Java 微服務](https://github.com/Azure-Samples/java-microservices-aca-lab) - 多服務架構
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - 背景處理  
- [企業 ML 管道](https://github.com/Azure/mlops-v2) - MLOps 參考模式；並非可直接套用的 AZD 範本

### 外部範本集合
- [**官方 AZD 範本庫**](https://azure.github.io/awesome-azd/) - 精選的官方及社群範本集合
- [**Azure Developer CLI 範本**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn 範本文件
- [<strong>範例目錄</strong>](examples/README.md) - 附有詳細說明的本機學習範例

---

## 📚 學習資源及參考資料

### 快速參考
- [<strong>命令速查表</strong>](resources/cheat-sheet.md) - 按章節整理的基本 azd 命令
- [<strong>詞彙表</strong>](resources/glossary.md) - Azure 和 azd 術語  
- [<strong>常見問題</strong>](resources/faq.md) - 按學習章節整理的常見問題
- [<strong>學習指南</strong>](resources/study-guide.md) - 全面的練習題

### 實作工作坊
- [**AI 工作坊實驗室**](docs/chapter-02-ai-development/ai-workshop-lab.md) - 讓你的 AI 解決方案可透過 AZD 部署 (2 至 3 小時)
- [<strong>互動式工作坊</strong>](workshop/README.md) - 8 個單元的引導式練習，使用 MkDocs 和 GitHub Codespaces
  - 流程：簡介 → 選擇 → 驗證 → 拆解 → 設定 → 自訂 → 拆除 → 總結

### 外部學習資源
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure 價格計算器](https://azure.microsoft.com/pricing/calculator/)
- [Azure 狀態](https://status.azure.com/)

### 適用於編輯器的 AI 代理技能
- [**skills.sh 上的 Microsoft Azure 技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 項適用於 Azure AI、Foundry、部署、診斷、成本最佳化等領域的開放式代理技能。可將其安裝至 GitHub Copilot、Cursor、Claude Code 或任何支援的代理：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 快速疑難排解指南

**初學者常遇到的問題及即時解決方案:**

<details>
<summary><strong>❌「找不到 azd 命令」</strong></summary>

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
<summary><strong>❌「找不到訂用帳戶」或「未設定訂用帳戶」</strong></summary>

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
<summary><strong>❌「InsufficientQuota」或「超出配額」</strong></summary>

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
<summary><strong>❌「驗證失敗」或「權杖已過期」</strong></summary>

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
<summary><strong>❌「資源已存在」或命名衝突</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ 範本部署所需時間過長</strong></summary>

**正常等候時間:**
- 簡易 Web 應用程式：5 至 10 分鐘
- 附有資料庫的應用程式：10 至 15 分鐘
- AI 應用程式：15 至 25 分鐘 (OpenAI 佈建速度較慢)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌「權限遭拒」或「禁止」</strong></summary>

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
<summary><strong>❌ 找不到已部署的應用程式 URL</strong></summary>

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

## 🎓 課程完成及認證

### 進度追蹤
追蹤你在各章節的學習進度：

- [ ] **第 1 章**: 基礎知識及快速入門 ✅
- [ ] **第 2 章**: AI 優先開發 ✅  
- [ ] **第 3 章**: 設定及驗證 ✅
- [ ] **第 4 章**: 基礎架構即程式碼及部署 ✅
- [ ] **第 5 章**: 多代理 AI 解決方案 ✅
- [ ] **第 6 章**: 部署前驗證及規劃 ✅
- [ ] **第 7 章**: 疑難排解及偵錯 ✅
- [ ] **第 8 章**: 正式環境及企業模式 ✅

### 學習成效驗證
完成每章後，請透過以下方式驗證所學知識：
1. <strong>實作練習</strong>: 完成本章的實際部署
2. <strong>知識測驗</strong>: 查看本章的常見問題部分
3. <strong>社群討論</strong>: 在 Azure Discord 分享你的經驗
4. <strong>下一章</strong>: 進入下一個複雜程度

### 完成課程的收穫
完成所有章節後，你將具備：
- <strong>正式環境經驗</strong>: 已將實際 AI 應用程式部署至 Azure
- <strong>專業技能</strong>: 適用於企業的部署能力  
- <strong>社群認可</strong>: 成為 Azure 開發人員社群的活躍成員
- <strong>職涯發展</strong>: 市場需求殷切的 AZD 及 AI 部署專業知識

---

## 🤝 社群及支援

### 取得協助及支援
- <strong>技術問題</strong>: [回報錯誤及提出功能要求](https://github.com/microsoft/azd-for-beginners/issues)
- <strong>學習問題</strong>: [Microsoft Azure Discord 社群](https://discord.gg/microsoft-azure) 及 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI 專屬協助**: 加入 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>文件</strong>: [Azure Developer CLI 官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord 社群分享

**社群討論的主題:**
- 多服務部署、認證管理及正式環境準備
- AI 專屬範本、疑難排解指南及最佳做法

**加入我們的社群以便:**
- 分享你使用 AZD + AI 的經驗並取得協助
- 搶先體驗全新的 AI 範本
- 為 AI 部署最佳做法作出貢獻
- 影響未來 AI + AZD 功能的開發

### 為課程作出貢獻
歡迎你作出貢獻! 請閱讀我們的 [貢獻指南](CONTRIBUTING.md) 了解以下詳情：
- <strong>內容改進</strong>: 改進現有章節及範例
- <strong>新增範例</strong>: 加入真實情境及範本  
- <strong>翻譯</strong>: 協助維護多語言支援
- <strong>錯誤報告</strong>: 提高準確度及清晰度
- <strong>社群守則</strong>: 遵守我們的包容性社群指引

---

## 📄 課程資訊

### 授權條款
本專案採用 MIT 授權條款 - 詳情請參閱 [LICENSE](../../LICENSE) 檔案。

### Microsoft 相關學習資源

我們的團隊亦製作其他全面的學習課程：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初學者課程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初學者課程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初學者課程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 代理
[![AZD 初學者課程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初學者課程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初學者課程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 代理初學者課程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初學者課程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心學習
[![ML 初學者課程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![資料科學初學者課程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初學者課程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![網絡安全初學者課程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web 開發初學者課程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT 初學者課程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 開發初學者課程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![Copilot AI 結對程式設計課程](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 冒險](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ 課程導覽

**🚀 準備好開始學習?**

<strong>初學者</strong>: 從以下內容開始 [第 1 章：基礎與快速入門](#-chapter-1-foundation--quick-start)  
**AI 開發者**: 跳至 [AI 優先開發](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
<strong>有經驗的開發者</strong>: 從以下內容開始 [設定與驗證](#️-chapter-3-configuration--authentication)

<strong>下一步</strong>: [開始第 1 章 - AZD 基礎](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->