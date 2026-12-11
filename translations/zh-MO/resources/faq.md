# 常見問題 (FAQ)

<strong>按章節取得協助</strong>
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **🚆 安裝問題**: [第 1 章：安裝及設定](../docs/chapter-01-foundation/installation.md)
- **🤖 AI 相關問題**: [第 2 章：AI 優先開發](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 疑難排解**: [第 7 章：疑難排解及除錯](../docs/chapter-07-troubleshooting/common-issues.md)

## 簡介

這份全面的常見問題集解答了有關 Azure Developer CLI (azd) 及 Azure 部署的常見問題。快速尋找常見問題的解決方法、了解最佳做法，並深入認識 azd 概念及工作流程。

## 學習目標

參閱這份常見問題集後，你將能夠：
- 快速找到 Azure Developer CLI 常見問題及疑難的解答
- 透過實用的問答形式了解重要概念及術語
- 取得常見問題及錯誤情況的疑難排解方法
- 透過常見的最佳化問題了解最佳做法
- 透過專家級問題發掘進階功能及能力
- 有效查閱成本、安全及部署策略指引

## 學習成果

定期參閱這份常見問題集後，你將能夠：
- 使用所提供的解決方法，獨立解決 Azure Developer CLI 的常見問題
- 就部署策略及設定作出明智的決定
- 了解 azd 與其他 Azure 工具及服務之間的關係
- 根據社群經驗及專家建議採用最佳做法
- 有效排查驗證、部署及設定問題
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
<strong>答</strong>: Azure Developer CLI (azd) 是一款以開發人員為中心的命令列工具，可加快將應用程式從本機開發環境部署至 Azure 的過程。它透過範本提供最佳做法，並協助處理整個部署生命週期。

### 問：azd 與 Azure CLI 有何不同？
<strong>答</strong>: 
- **Azure CLI**: 用於管理 Azure 資源的通用工具
- **azd**: 以開發人員為中心，專為應用程式部署工作流程而設的工具
- azd 有自己的驗證及部署工作流程；Azure CLI 則是獨立但互補的工具
- azd 包括範本、環境管理及部署自動化功能

### 問：使用 azd 是否需要安裝 Azure CLI？
<strong>答</strong>: azd 的核心工作流程不需要。請使用 `azd auth login`進行驗證。如範本掛接或練習明確執行 `az` 命令，請另行安裝 Azure CLI。

### 問：azd 支援哪些程式設計語言？
<strong>答</strong>: azd 不受程式語言限制，適用於：
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- 靜態網站
- 容器化應用程式

### 問：我可以將 azd 用於現有專案嗎？
<strong>答</strong>: 可以! 你可以：
1. 使用 `azd init` 將 azd 設定加入現有專案
2. 調整現有專案，使其符合 azd 範本結構
3. 根據現有架構建立自訂範本

### Foundry 擴充功能正式推出後有何變化？
<strong>答</strong>: 此 `microsoft.foundry` 套件於 2026 年 11 月 5 日推出 1.0 版並正式發佈。使用 AZD 1.37.0 或更新版本時，請使用 `azd ext install microsoft.foundry` 安裝適用於代理程式、連線、檢查器、專案、例行程序、技能及工具箱的七個核心擴充功能。它不是新的命令命名空間，其元件各自獨立編版本。評估、資料集、微調及自訂模型需另行安裝；套件正式發佈並不代表選用的預覽功能也正式發佈。

此 [託管代理程式操作指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 使用 Python 3.13 或更新版本及最新版本的 uv。 `azd ai agent run` 會在本機開啟 Agent Inspector，但模型呼叫仍會使用 Azure 並產生費用。程式碼模式 `azd deploy` 會上載原始碼以進行遠端建置，無需在本機建置容器。

### 問： `azd down` 會否從現有 Foundry 專案中移除託管代理程式？
<strong>答</strong>: 若沿用現有專案並按照託管代理程式快速入門所述操作，則不會：專案、託管代理程式及其他資源都會保留。請個別移除不需要的資源，避免刪除共用資源。若環境建立了新的 Foundry 專案， `azd down` 則會刪除其資源群組及其中所有資源。確認前請先查看 [清理指引](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) 及刪除提示。

---

## 驗證及存取

### 問：如何使用 azd 進行 Azure 驗證？
<strong>答</strong>: 使用 `azd auth login` ，這會開啟瀏覽器視窗以進行 Azure 驗證。在 CI/CD 情境中，請使用服務主體或受控識別。

### 問：我可以在 azd 中使用多個 Azure 訂用帳戶嗎？
<strong>答</strong>: 可以。使用 `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` 指定每個環境要使用的訂用帳戶。

### 問：使用 azd 部署需要哪些權限？
<strong>答</strong>: 通常需要：
- **Contributor** 資源群組或訂用帳戶上的角色
- **User Access Administrator** 若要部署需要角色指派的資源
- 具體所需權限視範本及要部署的資源而定

### 問：我可以在 CI/CD 管道中使用 azd 嗎？
<strong>答</strong>: 當然可以! azd 專為 CI/CD 整合而設。請使用服務主體進行驗證，並設定環境變數以進行設定。

### 問：如何在 GitHub Actions 中處理驗證？
<strong>答</strong>: 建議使用工作負載身分識別聯合 (OIDC)，並透過 `azd pipeline config`進行設定。產生的工作流程會安裝 AZD，並直接使用聯合身分識別進行 AZD 驗證。單靠一個 `azure/login` 步驟並不能建立 AZD 登入。若要在現有工作中登入，請使用以下步驟：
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

登入後，請設定預期的 AZD 環境、訂用帳戶及位置，再進行佈建或部署。身分識別的聯合認證必須信任工作流程的存放庫/ref 或 GitHub 環境，而其 Azure 角色亦必須允許所需操作。

---

## 範本及專案

### 問：在哪裏可以找到 azd 範本？
<strong>答</strong>: 
- 官方及社群範本： [Awesome AZD](https://azure.github.io/awesome-azd/)
- 社群範本：在 GitHub 搜尋「azd-template」
- 使用 `azd template list` 瀏覽可用範本

### 問：如何建立自訂範本？
<strong>答</strong>: 
1. 從現有範本結構開始
2. 修改 `azure.yaml`、基礎結構檔案及應用程式程式碼
3. 使用 `azd up`
4. 徹底測試

### 在 GitHub 發佈並加上適當標籤
**問：我可以不使用範本而使用 azd 嗎？**: 答 `azd init` 可以，在現有專案中使用 `azure.yaml` 建立所需的設定檔。你需要手動設定

### 及基礎結構檔案。
**問：官方範本與社群範本有何分別？**: 
- <strong>答</strong>: 官方範本
- **由 Microsoft 維護、定期更新，並附有完整文件**: 社群範本

### 由開發人員建立，可能適用於特定用途，品質及維護狀況各異
**問：如何更新專案中的範本？**: 答
1. 範本不會自動更新。你可以：
2. 手動比較來源範本的變更並合併 `azd init` 使用更新後的範本
3. 重新開始

---

## 從更新後的範本中挑選特定改進並套用

### 部署及基礎結構
**問：azd 可以部署哪些 Azure 服務？**: 答/azd 可透過 Bicep
- 及 ARM 範本部署任何 Azure 服務，包括：
- App Services、Container Apps、Functions (資料庫)
- SQL、PostgreSQL、Cosmos DB
- 儲存體、Key Vault、Application Insights

### 網絡、安全及監視資源
**問：我可以部署至多個區域嗎？**: 答

### 可以，在 Bicep 範本中設定多個區域，並為每個環境適當設定位置參數。
**問：如何處理資料庫結構描述遷移？**: 答 `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### 使用
<strong>中的部署掛接</strong>: 問：我可以只部署基礎結構而不部署應用程式嗎？ `azd provision` 答

### 可以，使用
**只部署範本中定義的基礎結構元件。**: 問：如何部署至現有 Azure 資源？ `existing` 答

### 可以，前提是範本支援此做法。使用 Bicep 的
**宣告或範本文件中記載的現有資源參數參照現有資源，並將應用程式服務對應至預定目標。這不會匯入資源擁有權，也不會自動建立缺少的權限。部署前請先檢查範本。**: 問：我可以使用 Terraform 代替 Bicep 嗎？ `infra.provider: terraform` 答 `azure.yaml`可以。AZD 同時支援 Terraform 及 Bicep。選用以 Terraform 為基礎的範本，或在/中設定 [，並準備適當的 Terraform 檔案及狀態](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## 後端設定。請參閱

### Terraform 工作流程 (設定及環境)?
**問：如何管理不同環境**: （開發、預備、生產）？ `azd env new <environment-name>` 答
```bash
azd env new development
azd env new staging  
azd env new production
```

### 使用
**建立獨立環境，並為每個環境設定不同設定：**: 問：環境設定儲存在哪裏？ `.azure` 答

### 在專案目錄中的
**資料夾內。每個環境都有自己的資料夾及設定檔。**: 問：如何設定環境專屬設定？ `azd env set` 答
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### 使用
**設定環境變數：**: 問：我可以在團隊成員之間共用環境設定嗎？ `.azure` 答
1. 資料夾包含敏感資料，不應提交至版本控制。請改用以下方法：
2. 記錄所需的環境變數
3. 使用部署指令碼設定環境

### 使用 Azure Key Vault 儲存敏感設定
**問：如何覆寫範本預設值？**: 答
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

設定與範本參數對應的環境變數： `SKU_NAME` 只有範本會使用的變數才會影響部署。

---

## 以上是自訂輸入範例，並非通用的 AZD 設定。

### 疑難排解 `azd up` 問：為甚麼
**會失敗？**: 答
1. **常見原因：**: 驗證問題 `azd auth login`
2. <strong>執行</strong>: 權限不足
3. **檢查 Azure 角色指派**: 資源命名衝突 `azd env new` 檢查衝突的資源及範本中的命名輸入；如需隔離，請使用
4. **建立獨立環境/配額**: 或容量問題
5. <strong>檢查區域是否提供所需資源</strong>: 範本錯誤

### 驗證 Bicep 範本
**問：如何偵錯部署失敗？**: 
1. 答 `azd deploy --debug` 使用
2. 取得詳細輸出
3. 查看 Azure 入口網站中的部署記錄
4. 查看 Azure 入口網站中的活動記錄 `azd show` 使用

### 顯示目前環境狀態
**問：為甚麼環境變數沒有作用？**: 答
1. 請檢查：
2. 變數名稱與範本參數完全相符
3. 如值包含空格，請正確加上引號 `azd env select <environment>`
4. 已選取環境：

### 變數已在正確的環境中設定
**問：如何清理失敗的部署？**: 
```bash
azd down
```
答 `.azure` 先檢查所選環境及刪除確認提示。這會刪除已佈建的 Azure 資源，不會刪除本機的 `--purge` 環境設定。/另外，這也會要求永久刪除支援軟刪除的資源，並可能因保留

### 及清除保護而無法執行；這並非一般的復原步驟。
**問：為甚麼部署後無法存取我的應用程式？**: 答
1. 請檢查：
2. 部署已成功完成 (應用程式正在執行)
3. 在 Azure 入口網站中檢查記錄
4. 網絡安全組允許流量通過/DNS

---

## 及自訂網域已正確設定

### 成本及帳單
**問：azd 部署會產生多少費用？**: 答
- 費用取決於：
- 所部署的 Azure 服務/服務層級
- 所選 SKU
- 不同區域的價格差異

使用模式 [使用](https://azure.microsoft.com/pricing/calculator/) Azure 定價計算器

### 估算費用。
**問：如何控制 azd 部署的成本？**: 
1. 答
2. 在開發環境中使用較低層級的 SKU
3. 設定 Azure 預算及警示 `azd down` 使用
4. 在不需要時移除資源 (選擇合適的區域)
5. 費用會因地點而異；請使用 Azure 成本管理工具

### 問：azd 範本有免費層級選項嗎？
<strong>答</strong>：部分服務提供免費 SKU 或每月贈額，視乎資格、託管方案、區域及訂閱限制而定。這並不代表整個範本免費：資料庫、搜尋、網絡、登錄、遙測及模型推理都可能各自產生費用。部署前，請查看 [Azure 免費服務清單](https://azure.microsoft.com/free/)，並查閱每項資源的最新價格。

### 問：如何在部署前估算成本？
<strong>答</strong>： 
1. 查看範本的 `main.bicep`，了解會建立哪些資源
2. 使用 Azure 定價計算機，並選擇特定 SKU
3. 先部署至開發環境，以監察實際成本
4. 使用 Azure 成本管理進行詳細的成本分析

---

## 最佳做法

### 問：azd 專案結構的最佳做法是甚麼？
<strong>答</strong>： 
1. 將應用程式程式碼與基礎結構分開
2. 在 `azure.yaml` 中使用有意義的服務名稱
3. 在建置指令碼中實作適當的錯誤處理
4. 使用環境專屬的設定
5. 附上詳盡的文件

### 問：如何在 azd 中整理多個服務？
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
<strong>答</strong>：**不應！** `.azure` 資料夾包含敏感資料。請將其加入 `.gitignore`：
```gitignore
.azure/
```

### 問：如何處理密碼及敏感設定？
<strong>答</strong>： 
1. 使用 Azure Key Vault 存放密碼
2. 在應用程式設定中參照 Key Vault 密碼
3. 切勿將密碼提交至版本控制
4. 使用受控識別進行服務對服務驗證

### 問：azd 的 CI/CD 建議做法是甚麼？
<strong>答</strong>： 
1. 為每個階段使用獨立環境（開發／預備／正式）
2. 在部署前實作自動化測試
3. 使用服務主體進行驗證
4. 將敏感設定存放在管道密碼／變數中
5. 為正式環境部署實作審批關卡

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
1. 在現有的管道指令碼中使用 azd 命令
2. 在各團隊中統一使用 azd 範本
3. 與現有的監察及警示系統整合
4. 使用 azd 的 JSON 輸出進行管道整合

### 問：我可以在 Azure DevOps 中使用 azd 嗎？
<strong>答</strong>：可以，azd 適用於任何 CI/CD 系統。建立使用 azd 命令的 Azure DevOps 管道。

### 問：如何為 azd 作出貢獻或建立社群範本？
<strong>答</strong>： 
1. **azd 工具**：為 [Azure/azure-dev](https://github.com/Azure/azure-dev) 作出貢獻
2. <strong>範本</strong>：按照 [Awesome AZD 圖庫的貢獻指引](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. <strong>文件</strong>：為 [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs) 中的文件作出貢獻

### 問：azd 的發展路線圖是甚麼？
<strong>答</strong>：請查看[官方發展路線圖](https://github.com/Azure/azure-dev/projects)，了解計劃推出的功能及改進。

### 問：如何從其他部署工具遷移至 azd？
<strong>答</strong>： 
1. 分析目前的部署架構
2. 建立相應的 Bicep 範本
3. 設定 `azure.yaml`，以符合目前的服務
4. 在開發環境中徹底測試
5. 逐步遷移各個環境

---

## 還有疑問？

### <strong>先搜尋</strong>
- 查看[官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- 在 [GitHub 問題](https://github.com/Azure/azure-dev/issues)中搜尋類似問題

### <strong>取得協助</strong>
- [GitHub 討論區](https://github.com/Azure/azure-dev/discussions) - 社群支援
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - 技術問題
- [Azure Discord](https://discord.gg/azure) - 即時社群聊天

### <strong>回報問題</strong>
- [GitHub 問題](https://github.com/Azure/azure-dev/issues/new) - 錯誤回報及功能要求
- 請附上相關記錄、錯誤訊息及重現步驟

### <strong>了解更多</strong>
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*技術指引審閱日期：2026 年 11 月 4 日。請確認雲端服務在你的訂閱及區域中的供應情況和價格。*

---

<strong>導覽</strong>
- <strong>上一課</strong>：[詞彙表](glossary.md)
- <strong>下一課</strong>：[學習指南](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->