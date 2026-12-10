# 常見問題 (FAQ)

<strong>依章節取得協助</strong>
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **🚆 安裝問題**: [第 1 章：安裝與設定](../docs/chapter-01-foundation/installation.md)
- **🤖 AI 問題**: [第 2 章：AI 優先開發](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 疑難排解**: [第 7 章：疑難排解與偵錯](../docs/chapter-07-troubleshooting/common-issues.md)

## 簡介

這份完整的常見問題集解答了有關 Azure Developer CLI (azd) 和 Azure 部署最常見的問題。快速找到常見問題的解決方法、了解最佳做法，並釐清 azd 的概念與工作流程。

## 學習目標

閱讀本常見問題集後，您將能夠：
- 快速找到 Azure Developer CLI 常見問題與疑難的解答
- 透過實用的問答形式了解重要概念與術語
- 取得常見問題與錯誤情況的疑難排解方法
- 透過常見的最佳化相關問題學習最佳做法
- 透過專家級問題探索進階功能與能力
- 有效查閱成本、安全性與部署策略相關指引

## 學習成果

定期參考本常見問題集後，您將能夠：
- 運用提供的解決方法，自行解決常見的 Azure Developer CLI 問題
- 針對部署策略與設定做出明智決策
- 了解 azd 與其他 Azure 工具及服務之間的關係
- 根據社群經驗與專家建議採取最佳做法
- 有效疑難排解驗證、部署與設定問題
- 運用常見問題集中的見解與建議最佳化成本與效能

## 目錄

- [開始使用](#getting-started)
- [驗證與存取](#authentication--access)
- [範本與專案](#templates--projects)
- [部署與基礎結構](#deployment--infrastructure)
- [設定與環境](#configuration--environments)
- [疑難排解](#troubleshooting)
- [成本與計費](#cost--billing)
- [最佳做法](#best-practices)
- [進階主題](#advanced-topics)

---

## 開始使用

### 問：什麼是 Azure Developer CLI (azd)?
<strong>答</strong>: Azure Developer CLI (azd) 是一款以開發人員為核心的命令列工具，可加快將應用程式從本機開發環境部署至 Azure 的速度。它透過範本提供最佳做法，並協助您處理整個部署生命週期。

### 問：azd 與 Azure CLI 有何不同？
<strong>答</strong>: 
- **Azure CLI**: 用於管理 Azure 資源的通用工具
- **azd**: 以開發人員為核心的應用程式部署工作流程工具
- azd 有自己的驗證與部署工作流程；Azure CLI 則是獨立且可搭配使用的工具
- azd 包含範本、環境管理與部署自動化功能

### 問：使用 azd 必須安裝 Azure CLI 嗎？
<strong>答</strong>: 核心 AZD 工作流程不需要。請使用 `azd auth login`進行驗證。如果範本勾點或練習明確執行 Azure CLI `az` 命令，請另外安裝 Azure CLI。

### 問：azd 支援哪些程式語言？
<strong>答</strong>: azd 不受程式語言限制，可搭配下列項目使用：
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- 靜態網站
- 容器化應用程式

### 問：我可以將 azd 用於現有專案嗎？
<strong>答</strong>: 可以! 您可以選擇：
1. 使用 `azd init` 將 azd 設定新增至現有專案
2. 調整現有專案，使其符合 azd 範本結構
3. 根據現有架構建立自訂範本

### 問：Foundry 擴充功能正式推出後有哪些變更？
<strong>答</strong>: 該 `microsoft.foundry` 組合於 2026 年 11 月 5 日達到 1.0 版並正式推出。使用 AZD 1.37.0 以上版本時，請使用 `azd ext install microsoft.foundry` 安裝七個核心擴充功能，分別用於代理程式、連線、檢查器、專案、例行作業、技能與工具箱。它並不是新的命令命名空間，各個元件也有各自獨立的版本。評估、資料集、微調與自訂模型需另外安裝；組合正式推出並不代表選用的預覽功能也隨之正式推出。

這個 [代管代理程式操作指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 需要 Python 3.13 以上版本及最新版 uv。 `azd ai agent run` 會在本機開啟 Agent Inspector，但模型呼叫仍會使用 Azure 並產生費用。程式碼模式 `azd deploy` 會將原始碼上傳以進行遠端組建，無須在本機建置容器。

### 問： `azd down` 會從現有的 Foundry 專案中移除代管代理程式嗎？
<strong>答</strong>: 在代管代理程式快速入門指南所述的沿用既有專案流程中不會；該流程會保留專案、代管代理程式及其他資源。請另外移除不需要的資源，並避免刪除共用資源。如果環境建立了新的 Foundry 專案， `azd down` 則會刪除其資源群組及其中的所有項目。請先查看 [清除指引](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) 與刪除確認提示，再確認操作。

---

## 驗證與存取

### 問：如何使用 azd 向 Azure 進行驗證？
<strong>答</strong>: 使用 `azd auth login` ，系統會開啟瀏覽器視窗以進行 Azure 驗證。在 CI/CD 情境中，請使用服務主體或受控識別。

### 問：我可以透過 azd 使用多個 Azure 訂用帳戶嗎？
<strong>答</strong>: 可以。使用 `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` 指定每個環境要使用的訂用帳戶。

### 問：使用 azd 部署需要哪些權限？
<strong>答</strong>: 通常需要：
- **Contributor** 角色，指派範圍為資源群組或訂用帳戶
- **User Access Administrator** 角色，用於部署需要角色指派的資源
- 具體權限會依範本及要部署的資源而異

### 問：我可以在 CI/CD 管線中使用 azd 嗎？
<strong>答</strong>: 當然可以! azd 專為 CI/CD 整合而設計。請使用服務主體進行驗證，並設定環境變數以進行設定。

### 問：如何在 GitHub Actions 中處理驗證？
<strong>答</strong>: 建議使用工作負載識別同盟 (OIDC)，並搭配 `azd pipeline config`進行設定。產生的工作流程會安裝 AZD，並直接使用同盟識別向 AZD 驗證。單獨的 `azure/login` 步驟不會建立 AZD 登入狀態。在現有作業中加入登入步驟的範例如下：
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

登入後再佈建或部署，並設定預期使用的 AZD 環境、訂用帳戶與位置。識別的同盟認證必須信任工作流程的存放庫/參照或 GitHub 環境，其 Azure 角色也必須允許所要求的操作。

---

## 範本與專案

### 問：在哪裡可以找到 azd 範本？
<strong>答</strong>: 
- 官方與社群範本： [Awesome AZD](https://azure.github.io/awesome-azd/)
- 社群範本：在 GitHub 搜尋「azd-template」
- 使用 `azd template list` 瀏覽可用的範本

### 問：如何建立自訂範本？
<strong>答</strong>: 
1. 從現有範本結構開始
2. 修改 `azure.yaml`、基礎結構檔案與應用程式程式碼
3. 使用 `azd up`
4. 充分測試，並加上適當標籤發布至 GitHub

### 問：不使用範本也能使用 azd 嗎？
<strong>答</strong>: 可以，在現有專案中使用 `azd init` 來建立必要的設定檔。您需要手動設定 `azure.yaml` 與基礎結構檔案。

### 問：官方範本與社群範本有何不同？
<strong>答</strong>: 
- <strong>官方範本</strong>: 由 Microsoft 維護、定期更新，並提供完整文件
- <strong>社群範本</strong>: 由開發人員建立，可能適用於特定用途，品質與維護狀況不一

### 問：如何更新專案中的範本？
<strong>答</strong>: 範本不會自動更新。您可以：
1. 手動比較並合併來源範本的變更
2. 使用更新後的範本，透過 `azd init` 重新開始
3. 從更新後的範本中挑選特定改進項目

---

## 部署與基礎結構

### 問：azd 可以部署哪些 Azure 服務？
<strong>答</strong>: azd 可透過 Bicep/ARM 範本部署任何 Azure 服務，包括：
- App Service、Container Apps、Functions
- 資料庫 (SQL、PostgreSQL、Cosmos DB)
- 儲存體、Key Vault、Application Insights
- 網路、安全性與監視資源

### 問：我可以部署至多個區域嗎？
<strong>答</strong>: 可以，請在 Bicep 範本中設定多個區域，並為每個環境適當設定位置參數。

### 問：如何處理資料庫結構描述移轉？
<strong>答</strong>: 在 `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### 中使用部署勾點
<strong>答</strong>: 可以，使用 `azd provision` 只部署範本中定義的基礎結構元件。

### 問：如何部署至現有的 Azure 資源？
<strong>答</strong>: 如果範本支援即可。使用 Bicep 的 `existing` 宣告參照現有資源，或使用範本文件中記載的現有資源參數，並將應用程式服務對應至預定目標。這不會匯入資源擁有權，也不會自動建立缺少的權限。部署前請先檢閱範本。

### 問：我可以使用 Terraform 而非 Bicep 嗎？
<strong>答</strong>: 可以。AZD 同時支援 Terraform 與 Bicep。請選擇以 Terraform 為基礎的範本，或在 `infra.provider: terraform` 中設定 `azure.yaml`，並提供適當的 Terraform 檔案與狀態/後端設定。請參閱 [Terraform 工作流程](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## 設定與環境

### 問：如何管理不同環境 (開發、預備、正式環境)?
<strong>答</strong>: 使用 `azd env new <environment-name>` 建立個別環境，並為每個環境設定不同的設定：
```bash
azd env new development
azd env new staging  
azd env new production
```

### 問：環境設定儲存在哪裡？
<strong>答</strong>: 在專案目錄中的 `.azure` 資料夾內。每個環境都有自己的資料夾，其中包含設定檔。

### 問：如何設定環境專屬的組態？
<strong>答</strong>: 使用 `azd env set` 設定環境變數：
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### 問：我可以與團隊成員共用環境設定嗎？
<strong>答</strong>: 資料夾 `.azure` 包含機密資訊，不應提交至版本控制。請改用：
1. 記錄必要的環境變數
2. 使用部署指令碼設定環境
3. 使用 Azure Key Vault 儲存機密設定

### 問：如何覆寫範本預設值？
<strong>答</strong>: 設定與範本參數相對應的環境變數：
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

只有範本會使用的變數才會影響部署。 `SKU_NAME` 上述範例是自訂輸入，並非通用的 AZD 設定。

---

## 疑難排解

### 問：為什麼 `azd up` 會失敗？
<strong>答</strong>: 常見原因：
1. <strong>驗證問題</strong>: 執行 `azd auth login`
2. <strong>權限不足</strong>: 檢查 Azure 角色指派
3. <strong>資源命名衝突</strong>: 檢查衝突的資源與範本的命名輸入；如需隔離，請使用 `azd env new` 建立個別環境
4. **配額/容量問題**: 檢查區域可用性
5. <strong>範本錯誤</strong>: 驗證 Bicep 範本

### 問：如何偵錯部署失敗？
<strong>答</strong>: 
1. 使用 `azd deploy --debug` 取得詳細輸出
2. 檢查 Azure 入口網站中的部署記錄
3. 檢視 Azure 入口網站中的活動記錄
4. 使用 `azd show` 顯示目前環境狀態

### 問：為什麼我的環境變數沒有作用？
<strong>答</strong>: 請檢查：
1. 變數名稱與範本參數完全相符
2. 值若包含空格，請正確加上引號
3. 已選取環境： `azd env select <environment>`
4. 變數是在正確的環境中設定

### 問：如何清除失敗的部署？
<strong>答</strong>: 
```bash
azd down
```
請先確認所選環境與刪除提示。這會刪除已佈建的 Azure 資源，但不會刪除本機 `.azure` 環境設定。 `--purge` 也會要求永久刪除受支援的軟刪除資源，且可能受到保留期限/清除保護的限制；這不是一般的復原步驟。

### 問：為什麼我的應用程式部署後無法存取？
<strong>答</strong>: 請檢查：
1. 部署是否順利完成
2. 應用程式是否正在執行 (請在 Azure 入口網站中檢查記錄)
3. 網路安全性群組是否允許流量
4. DNS/自訂網域是否設定正確

---

## 成本與計費

### 問：azd 部署會花多少錢？
<strong>答</strong>: 成本取決於：
- 部署的 Azure 服務
- 服務層級/所選 SKU
- 各區域的定價差異
- 使用模式

使用 [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/) 估算費用。

### 問：如何控制 azd 部署的成本？
<strong>答</strong>: 
1. 在開發環境中使用較低階的 SKU
2. 設定 Azure 預算與警示
3. 使用 `azd down` 在不需要時移除資源
4. 選擇適當的區域 (成本會因地點而異)
5. 使用 Azure 成本管理工具

### 問：azd 範本有免費方案選項嗎？
<strong>答</strong>：部分服務提供免費 SKU 或每月額度，但須符合資格、託管方案、區域和訂用帳戶限制。這並不代表整個範本都是免費的：資料庫、搜尋、網路、登錄、遙測和模型推論都可能各自產生費用。部署前，請查看 [Azure 免費服務清單](https://azure.microsoft.com/free/)，並確認每項資源的最新價格。

### 問：如何在部署前估算費用？
<strong>答</strong>： 
1. 檢閱範本的 `main.bicep`，了解會建立哪些資源
2. 使用 Azure 定價計算機，並指定 SKU
3. 先部署至開發環境，以監控實際費用
4. 使用 Azure 成本管理進行詳細的成本分析

---

## 最佳做法

### 問：azd 專案結構的最佳做法是什麼？
<strong>答</strong>： 
1. 將應用程式程式碼與基礎結構分開
2. 在 `azure.yaml` 中使用有意義的服務名稱
3. 在建置指令碼中妥善實作錯誤處理
4. 使用環境專屬的組態
5. 提供完整的文件

### 問：我該如何在 azd 中組織多個服務？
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

### 問：我應該將 `.azure` 資料夾提交至版本控制嗎？
<strong>答</strong>：**不可以！** `.azure` 資料夾包含敏感資訊。請將它加入 `.gitignore`：
```gitignore
.azure/
```

### 問：我該如何處理秘密和敏感組態？
<strong>答</strong>： 
1. 使用 Azure Key Vault 儲存秘密
2. 在應用程式組態中參照 Key Vault 秘密
3. 絕不將秘密提交至版本控制
4. 使用受控識別進行服務對服務驗證

### 問：azd 的 CI/CD 建議做法是什麼？
<strong>答</strong>： 
1. 為每個階段（dev/staging/prod）使用個別環境
2. 在部署前實作自動化測試
3. 使用服務主體進行驗證
4. 將敏感組態儲存在管線秘密／變數中
5. 為正式環境部署設定核准關卡

---

## 進階主題

### 問：我可以透過自訂功能擴充 azd 嗎？
<strong>答</strong>：可以，透過 `azure.yaml` 中的部署掛鉤：
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### 問：我該如何將 azd 整合至現有的 DevOps 流程？
<strong>答</strong>： 
1. 在現有的管線指令碼中使用 azd 命令
2. 在各團隊中統一使用 azd 範本
3. 與現有的監視和警示系統整合
4. 使用 azd 的 JSON 輸出與管線整合

### 問：我可以搭配 Azure DevOps 使用 azd 嗎？
<strong>答</strong>：可以，azd 可搭配任何 CI/CD 系統使用。建立使用 azd 命令的 Azure DevOps 管線。

### 問：我該如何為 azd 做出貢獻或建立社群範本？
<strong>答</strong>： 
1. **azd 工具**：為 [Azure/azure-dev](https://github.com/Azure/azure-dev) 做出貢獻
2. <strong>範本</strong>：遵循 [Awesome AZD 展示庫的貢獻說明](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. <strong>文件</strong>：為 [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs) 中的文件做出貢獻

### 問：azd 的發展藍圖是什麼？
<strong>答</strong>：請查看[官方發展藍圖](https://github.com/Azure/azure-dev/projects)，了解規劃中的功能和改進項目。

### 問：我該如何從其他部署工具遷移至 azd？
<strong>答</strong>： 
1. 分析目前的部署架構
2. 建立相應的 Bicep 範本
3. 設定 `azure.yaml`，以符合目前的服務
4. 在開發環境中徹底測試
5. 逐步遷移各個環境

---

## 還有疑問嗎？

### <strong>先搜尋</strong>
- 查看[官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- 在 [GitHub 問題](https://github.com/Azure/azure-dev/issues)中搜尋類似問題

### <strong>取得協助</strong>
- [GitHub 討論區](https://github.com/Azure/azure-dev/discussions) - 社群支援
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - 技術問題
- [Azure Discord](https://discord.gg/azure) - 即時社群聊天

### <strong>回報問題</strong>
- [GitHub 問題](https://github.com/Azure/azure-dev/issues/new) - 錯誤回報和功能要求
- 請附上相關記錄、錯誤訊息和重現步驟

### <strong>深入了解</strong>
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*技術指引檢閱日期：2026 年 11 月 4 日。請確認您所用訂用帳戶和區域的雲端服務供應情況與價格。*

---

<strong>導覽</strong>
- <strong>上一課</strong>：[詞彙表](glossary.md)
- <strong>下一課</strong>：[學習指南](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->