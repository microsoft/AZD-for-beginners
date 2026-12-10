# 常見問題 (FAQ)

<strong>按章節尋求協助</strong>
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **🚆 安裝問題**: [第 1 章：安裝及設定](../docs/chapter-01-foundation/installation.md)
- **🤖 AI 相關問題**: [第 2 章：AI 優先開發](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 疑難排解**: [第 7 章：疑難排解及除錯](../docs/chapter-07-troubleshooting/common-issues.md)

## 簡介

本常見問題集詳盡解答有關 Azure Developer CLI (azd) 及 Azure 部署的常見問題。快速找到常見問題的解決方法、了解最佳做法，並釐清 azd 概念及工作流程。

## 學習目標

參閱本常見問題集後，你將能夠：
- 快速找到常見 Azure Developer CLI 問題及疑難的解答
- 透過實用的問答形式了解重要概念及術語
- 找到常見問題及錯誤情況的疑難排解方法
- 透過常見的最佳化問題了解最佳做法
- 透過專家級問題探索進階功能及能力
- 快速參考成本、安全性及部署策略指引

## 學習成果

定期參閱本常見問題集後，你將能夠：
- 運用所提供的解決方法，自行解決常見的 Azure Developer CLI 問題
- 就部署策略及設定作出明智的決定
- 了解 azd 與其他 Azure 工具及服務之間的關係
- 根據社群經驗及專家建議採用最佳做法
- 有效疑難排解驗證、部署及設定問題
- 運用常見問題集中的見解及建議，最佳化成本及效能

## 目錄

- [開始使用](#getting-started)
- [驗證及存取](#authentication--access)
- [範本及專案](#templates--projects)
- [部署及基礎結構](#deployment--infrastructure)
- [設定及環境](#configuration--environments)
- [疑難排解](#troubleshooting)
- [成本及帳單](#cost--billing)
- [最佳做法](#best-practices)
- [進階主題](#advanced-topics)

---

## 開始使用

### 問：什麼是 Azure Developer CLI (azd)?
<strong>答</strong>: Azure Developer CLI (azd) 是一款以開發人員為本的命令列工具，可加快你將應用程式從本機開發環境部署至 Azure 的速度。它透過範本提供最佳做法，並協助處理整個部署生命週期。

### 問：azd 與 Azure CLI 有什麼分別？
<strong>答</strong>: 
- **Azure CLI**: 用於管理 Azure 資源的通用工具
- **azd**: 專為應用程式部署工作流程而設的開發人員工具
- azd 有自己的驗證及部署工作流程；Azure CLI 則是另一款互相補足的工具
- azd 包含範本、環境管理及部署自動化功能

### 問：使用 azd 是否需要安裝 Azure CLI？
<strong>答</strong>: 核心 AZD 工作流程毋須安裝。使用 `azd auth login`進行驗證。當範本掛鉤或練習明確執行 `az` 命令時，才需要另外安裝 Azure CLI。

### 問：azd 支援哪些程式語言？
<strong>答</strong>: azd 不受程式語言限制，支援：
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- 靜態網站
- 容器化應用程式

### 問：我可以在現有專案中使用 azd 嗎？
<strong>答</strong>: 可以! 你可以：
1. 使用 `azd init` 將 azd 設定新增至現有專案
2. 調整現有專案，使其符合 azd 範本結構
3. 根據現有架構建立自訂範本

### Foundry 擴充功能正式推出後有什麼變化？
<strong>答</strong>: 該 `microsoft.foundry` 套件於 2026 年 11 月 5 日推出 1.0 版並正式上市。使用 AZD 1.37.0 或更新版本時，可透過 `azd ext install microsoft.foundry` 安裝適用於代理程式、連線、檢查器、專案、例行程序、技能及工具箱的七個核心擴充功能。這並非新的命令命名空間，而且各元件都有獨立的版本。評估、資料集、微調及自訂模型須另行安裝；套件正式上市不代表可選的預覽功能也正式上市。

該 [託管代理程式操作指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 使用 Python 3.13 或更新版本，以及最新版 uv。 `azd ai agent run` 會在本機開啟 Agent Inspector，但模型呼叫仍會使用 Azure 並產生費用。程式碼模式 `azd deploy` 會上載原始碼以進行遠端建置，毋須在本機建置容器。

### 問： `azd down` 會否從現有的 Foundry 專案移除託管代理程式？
<strong>答</strong>: 就託管代理程式快速入門指南所述的重用專案流程而言，不會：它會保留專案、託管代理程式及其他資源。請另行移除不需要的資源，避免刪除共用資源。如果環境建立了新的 Foundry 專案， `azd down` 則會刪除其資源群組及其中所有內容。確認前請先查看 [清理指引](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) 及刪除提示。

---

## 驗證及存取

### 問：如何使用 azd 進行 Azure 驗證？
<strong>答</strong>: 使用 `azd auth login` ，系統會開啟瀏覽器視窗以進行 Azure 驗證。對於 CI/CD 情境，請使用服務主體或受控識別。

### 問：我可以在 azd 中使用多個 Azure 訂用帳戶嗎？
<strong>答</strong>: 可以。使用 `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` 指定每個環境要使用的訂用帳戶。

### 問：使用 azd 部署需要哪些權限？
<strong>答</strong>: 一般而言，你需要：
- **Contributor** 角色（指派於資源群組或訂用帳戶）
- **User Access Administrator** （部署需要角色指派的資源時）
- 所需的特定權限視乎範本及要部署的資源而定

### 問：我可以在 CI/CD 管線中使用 azd 嗎？
<strong>答</strong>: 當然可以! azd 專為整合至 CI/CD 而設。請使用服務主體進行驗證，並設定環境變數以作配置。

### 問：如何在 GitHub Actions 中處理驗證？
<strong>答</strong>: 建議使用工作負載身分識別聯合 (OIDC)，並透過 `azd pipeline config`進行設定。產生的工作流程會安裝 AZD，並直接以聯合身分驗證 AZD。單靠 `azure/login` 步驟並不會建立 AZD 登入。現有作業中的登入步驟如下：
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

登入後，請在設定好預定的 AZD 環境、訂用帳戶及位置後再佈建或部署。身分的聯合認證必須信任工作流程所屬的儲存庫/參照或 GitHub 環境，而其 Azure 角色必須允許所需的操作。

---

## 範本及專案

### 問：在哪裏可以找到 azd 範本？
<strong>答</strong>: 
- 官方及社群範本： [Awesome AZD](https://azure.github.io/awesome-azd/)
- 社群範本：在 GitHub 搜尋「azd-template」
- 使用 `azd template list` 瀏覽可用範本

### 問：如何建立自訂範本？
<strong>答</strong>: 
1. 以現有範本結構為起點
2. 修改 `azure.yaml`、基礎結構檔案及應用程式程式碼
3. 使用 `azd up`
4. 徹底測試

### 問：我可以不使用範本而使用 azd 嗎？
<strong>答</strong>: 可以，在現有專案中使用 `azd init` 建立所需的設定檔。你需要手動設定 `azure.yaml` 及基礎結構檔案。

### 問：官方範本與社群範本有什麼分別？
<strong>答</strong>: 
- <strong>官方範本</strong>: 由 Microsoft 維護、定期更新，並附有完整文件
- <strong>社群範本</strong>: 由開發人員建立，可能針對特定用途，品質及維護情況各異

### 問：如何更新專案中的範本？
<strong>答</strong>: 範本不會自動更新。你可以：
1. 手動比較並合併來源範本的變更
2. 使用更新後的範本 `azd init` 重新開始
3. 從更新後的範本挑選特定改進項目

---

## 部署及基礎結構

### 問：azd 可以部署哪些 Azure 服務？
<strong>答</strong>: azd 可透過 Bicep/及 ARM 範本部署任何 Azure 服務，包括：
- App Services、Container Apps、Functions
- 資料庫 (SQL、PostgreSQL、Cosmos DB)
- Storage、Key Vault、Application Insights
- 網絡、安全性及監控資源

### 問：我可以部署至多個區域嗎？
<strong>答</strong>: 可以，在 Bicep 範本中設定多個區域，並為每個環境適當設定位置參數。

### 問：如何處理資料庫結構描述遷移？
<strong>答</strong>: 在 `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### 中使用部署掛鉤
<strong>答</strong>: 可以，使用 `azd provision` 只部署範本中定義的基礎結構元件。

### 問：如何部署至現有的 Azure 資源？
<strong>答</strong>: 如果範本支援，就可以。使用 Bicep 的 `existing` 宣告或範本所記錄的現有資源參數，參照現有資源，並將應用程式服務對應至預定目標。這不會匯入資源擁有權，也不會自動建立缺少的權限。部署前請先檢視範本。

### 問：我可以使用 Terraform 代替 Bicep 嗎？
<strong>答</strong>: 可以。AZD 同時支援 Terraform 及 Bicep。選擇以 Terraform 為基礎的範本，或在 `infra.provider: terraform` 中設定 `azure.yaml`，並提供適當的 Terraform 檔案及狀態/後端設定。請參閱 [Terraform 工作流程](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## 設定及環境

### 問：如何管理不同的環境 (（開發、預備、正式）？)?
<strong>答</strong>: 使用 `azd env new <environment-name>` 建立個別環境，並為各環境設定不同的設定：
```bash
azd env new development
azd env new staging  
azd env new production
```

### 問：環境設定儲存在哪裏？
<strong>答</strong>: 在專案目錄中的 `.azure` 資料夾內。每個環境都有自己的資料夾及設定檔。

### 問：如何設定環境專屬的配置？
<strong>答</strong>: 使用 `azd env set` 設定環境變數：
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### 問：我可以與團隊成員共用環境設定嗎？
<strong>答</strong>: 資料夾包含敏感資訊，不應提交至版本控制。請改用以下方法： `.azure` 記錄所需的環境變數
1. 使用部署指令碼設定環境
2. 使用 Azure Key Vault 儲存敏感配置
3. 問：如何覆寫範本預設值？

### 答
**設定與範本參數相應的環境變數：**: 只會由範本使用的變數影響部署。
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

上方 `SKU_NAME` 是自訂輸入範例，並非通用的 AZD 設定。

---

## 疑難排解

### 問：為什麼 `azd up` 無法運作？
<strong>答</strong>: 常見原因：
1. <strong>驗證問題</strong>: 執行 `azd auth login`
2. <strong>權限不足</strong>: 檢查你的 Azure 角色指派
3. <strong>資源命名衝突</strong>: 檢查衝突資源及範本的命名輸入；如需隔離，請使用 `azd env new` 建立獨立環境
4. **配額/容量問題**: 檢查區域可用性
5. <strong>範本錯誤</strong>: 驗證 Bicep 範本

### 問：如何除錯部署失敗？
<strong>答</strong>: 
1. 使用 `azd deploy --debug` 取得詳細輸出
2. 檢查 Azure 入口網站中的部署記錄
3. 檢視 Azure 入口網站中的活動記錄
4. 使用 `azd show` 顯示目前環境狀態

### 問：為什麼我的環境變數不起作用？
<strong>答</strong>: 請檢查：
1. 變數名稱是否與範本參數完全相符
2. 值如包含空格，是否已妥善加上引號
3. 是否已選取環境： `azd env select <environment>`
4. 變數是否設定在正確的環境中

### 問：如何清理失敗的部署？
<strong>答</strong>: 
```bash
azd down
```
請先檢查所選環境及刪除確認提示。這會刪除已佈建的 Azure 資源，而不會刪除本機的 `.azure` 環境設定。 `--purge` 此外，還會要求永久刪除受支援的軟刪除資源，並可能受保留期/清除保護限制；這並非一般的復原步驟。

### 問：為什麼我的應用程式在部署後無法存取？
<strong>答</strong>: 請檢查：
1. 部署是否已成功完成
2. 應用程式是否正在執行 (在 Azure 入口網站中檢查記錄)
3. 網絡安全組是否允許流量
4. DNS/自訂網域是否已正確設定

---

## 成本及帳單

### 問：azd 部署需要多少費用？
<strong>答</strong>: 費用取決於：
- 部署的 Azure 服務
- 服務層級/所選 SKU
- 不同區域的價格差異
- 使用模式

使用 [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/) 估算費用。

### 問：如何控制 azd 部署的成本？
<strong>答</strong>: 
1. 開發環境使用較低層級的 SKU
2. 設定 Azure 預算及警示
3. 使用 `azd down` 在不需要資源時將其移除
4. 選擇合適的區域 (費用會因地點而異)
5. 使用 Azure 成本管理工具

### 問：azd 範本有免費層選項嗎？
<strong>答</strong>：部分服務提供免費 SKU 或每月免費額度，視乎資格、託管方案、區域及訂閱限制而定。這並不代表整個範本都免費：資料庫、搜尋、網絡、登錄、遙測及模型推論都可能各自產生費用。部署前，請查看 [Azure 免費服務清單](https://azure.microsoft.com/free/)，並查閱每項資源的最新價格。

### 問：部署前如何估算成本？
<strong>答</strong>： 
1. 檢視範本的 `main.bicep`，了解會建立哪些資源
2. 使用 Azure 定價計算器，並指定 SKU
3. 先部署至開發環境，以監察實際成本
4. 使用 Azure 成本管理進行詳細成本分析

---

## 最佳做法

### 問：azd 專案結構有哪些最佳做法？
<strong>答</strong>： 
1. 將應用程式程式碼與基礎結構分開
2. 在 `azure.yaml` 中使用有意義的服務名稱
3. 在組建指令碼中實作適當的錯誤處理
4. 使用環境專屬的設定
5. 附上完整的文件

### 問：應如何在 azd 中整理多個服務？
<strong>答</strong>：使用建議的結構：
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### 問：我應否將 `.azure` 資料夾提交至版本控制？
<strong>答</strong>：**不應！** `.azure` 資料夾包含敏感資料。請將它加入 `.gitignore`：
```gitignore
.azure/
```

### 問：如何處理密碼和敏感設定？
<strong>答</strong>： 
1. 使用 Azure Key Vault 儲存密碼
2. 在應用程式設定中參照 Key Vault 密碼
3. 絕不要將密碼提交至版本控制
4. 使用受控識別進行服務對服務驗證

### 問：使用 azd 進行 CI/CD 的建議做法是甚麼？
<strong>答</strong>： 
1. 為每個階段（dev/staging/prod）使用獨立環境
2. 在部署前實作自動化測試
3. 使用服務主體進行驗證
4. 將敏感設定儲存在管道密碼／變數中
5. 為正式環境部署設定核准關卡

---

## 進階主題

### 問：我可以透過自訂功能擴充 azd 嗎？
<strong>答</strong>：可以，透過 `azure.yaml` 中的部署掛鈎：
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### 問：如何將 azd 整合至現有的 DevOps 流程？
<strong>答</strong>： 
1. 在現有的管道指令碼中使用 azd 指令
2. 在各團隊間統一採用 azd 範本
3. 與現有的監察和警示系統整合
4. 使用 azd 的 JSON 輸出進行管道整合

### 問：我可以將 azd 與 Azure DevOps 搭配使用嗎？
<strong>答</strong>：可以，azd 適用於任何 CI/CD 系統。建立使用 azd 指令的 Azure DevOps 管道。

### 問：如何為 azd 作出貢獻或建立社群範本？
<strong>答</strong>： 
1. **azd 工具**：為 [Azure/azure-dev](https://github.com/Azure/azure-dev) 作出貢獻
2. <strong>範本</strong>：按照 [Awesome AZD 展示庫的貢獻指南](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. <strong>文件</strong>：為 [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs) 中的文件作出貢獻

### 問：azd 的發展路線圖是甚麼？
<strong>答</strong>：查看[官方路線圖](https://github.com/Azure/azure-dev/projects)，了解計劃中的功能和改進。

### 問：如何從其他部署工具遷移至 azd？
<strong>答</strong>： 
1. 分析目前的部署架構
2. 建立相應的 Bicep 範本
3. 設定 `azure.yaml` 以配合目前的服務
4. 在開發環境中徹底測試
5. 逐步遷移各個環境

---

## 還有疑問？

### <strong>先搜尋</strong>
- 查閱[官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- 在 [GitHub 問題](https://github.com/Azure/azure-dev/issues)中搜尋類似問題

### <strong>取得協助</strong>
- [GitHub 討論區](https://github.com/Azure/azure-dev/discussions) - 社群支援
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - 技術問題
- [Azure Discord](https://discord.gg/azure) - 即時社群聊天

### <strong>回報問題</strong>
- [GitHub 問題](https://github.com/Azure/azure-dev/issues/new) - 錯誤回報和功能要求
- 請附上相關記錄、錯誤訊息及重現步驟

### <strong>深入了解</strong>
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*技術指引審閱日期：2026 年 11 月 4 日。請確認適用於你的訂閱和區域的雲端服務供應情況及價格。*

---

<strong>導覽</strong>
- <strong>上一課</strong>：[詞彙表](glossary.md)
- <strong>下一課</strong>：[學習指南](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->