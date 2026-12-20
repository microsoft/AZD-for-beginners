# 學習指南－完整學習目標

<strong>學習路徑導覽</strong>
- **📚 課程首頁**: [AZD 初學者](../README.md)
- **📖 開始學習**: [第 1 章：基礎與快速入門](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進度追蹤**: [課程完成](../README.md#-course-completion--certification)

## 簡介

本份完整學習指南提供有系統的學習目標、重要概念、練習題與評量資料，協助您精通 Azure Developer CLI (azd)。請使用本指南追蹤進度，並確認您已涵蓋所有重要主題。

## 學習目標

完成本份學習指南後，您將能夠：
- 精通 Azure Developer CLI 的所有基礎與進階概念
- 培養部署及管理 Azure 應用程式的實務技能
- 建立疑難排解與最佳化部署的信心
- 了解適用於正式環境的部署實務與安全性考量

## 學習成果

完成本份學習指南的所有章節後，您將能夠：
- 使用 azd 設計、部署及管理完整的應用程式架構
- 實施完整的監視、安全性與成本最佳化策略
- 獨立排解複雜的部署問題
- 建立自訂範本並為 azd 社群做出貢獻

## 8 章學習架構

搭配使用 [附日期的範例驗證紀錄](../examples/VALIDATION.md) 。
本指南所採用的 12 月基準版本為 **azd 1.40.2**; ；Foundry 套件的
**最低版本 1.37.0** 並不表示它是最新版本。冒煙測試是對實際執行中的服務進行簡單檢查
，例如檢查其健康狀態回應。建置成功
本身並不能證明服務已部署或可正常運作。

請從 [本機應用程式學習路徑](../examples/README.md#recommended-learning-path).
開始。請使用產生的輸入資料與 Microsoft Entra 身分識別驗證，不要使用儲存的 API
金鑰或真實客戶資料。零售範本架構與外部專案在實作、套件網路及部署方面
各有不同限制；請根據已記錄的證據選擇練習，不要假設每個範例都能
不經修改直接執行。
。

### 第 1 章：基礎與快速入門 (第 1 週)
<strong>所需時間</strong>: 75–120 分鐘，包含首次部署 | <strong>難度</strong>: ⭐

#### 學習目標
- 了解 Azure Developer CLI 的核心概念與術語
- 在您的開發平台上成功安裝並設定 AZD
- 使用現有範本部署您的第一個應用程式
- 熟練使用 AZD 命令列介面

#### 必須掌握的核心概念
- AZD 專案結構與元件 (azure.yaml、infra/、src/)
- 以範本為基礎的部署工作流程
- 環境設定基礎
- 資源群組與訂用帳戶管理

#### 實作練習
1. <strong>驗證安裝</strong>: 安裝 AZD，並使用以下指令驗證 `azd version`
2. <strong>首次部署</strong>: 部署 [本機 Flask API](../../../examples/container-app/simple-flask-api) 並驗證其健康狀態與 CRUD 回應；不要從已封存的待辦事項範本開始
3. <strong>環境設定</strong>: 設定您的第一組環境變數
4. <strong>探索資源</strong>: 在 Azure 入口網站中瀏覽已部署的資源
5. <strong>開發環境</strong>: 檢查 `azd version` 中的 [開發容器](../docs/chapter-01-foundation/dev-containers.md)；請區分映像檔建置成功、建立後設定與互動式啟動
6. <strong>確認清除作業</strong>: 檢視 `azd down` 您所選環境的內容，並確認其資源已消失；不要自動清除或刪除重複使用的專案

#### 評量問題
- AZD 專案的核心元件有哪些？
- 如何從範本初始化新專案？
- 有什麼差異 `azd up` 與 `azd deploy`?
- 如何使用 AZD 管理多個環境？

---

### 第 2 章：AI 優先開發 (第 2 週)
<strong>所需時間</strong>: 4–5 小時，包含工作坊 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 將 Microsoft Foundry 服務整合至 AZD 工作流程
- 使用正式推出的 `microsoft.foundry` 套件搭配 AZD 1.37.0 以上版本進行代管代理程式開發
- 部署並設定 AI 驅動的應用程式
- 了解 RAG (檢索增強生成) 實作模式
- 管理 AI 模型部署與擴展

#### 必須掌握的核心概念
- Microsoft Foundry Models 服務整合與 API 管理
- AI Search 設定與向量索引
- 模型部署策略與容量規劃
- AI 應用程式監視與效能最佳化
- 本機 Agent Inspector 與雲端追蹤記錄、原始碼部署及版本控制中的評估資產

#### 實作練習
1. <strong>無密碼聊天</strong>: 依照 [本機聊天 CLI](../../../examples/azure-openai-chat) 佈建其專用資源，並驗證合成回應與對話歷程記錄
2. **選用 RAG 專案**: 在為產生的文件建立索引之前，先檢視 [Search + OpenAI 部署計畫](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ；其後端映像檔建置並不代表完整應用程式已通過驗證
3. <strong>模型設定</strong>: 設定多個用途不同的 AI 模型
4. **AI 監視**: 為 AI 工作負載實作 Application Insights
5. <strong>正式推出的代管代理程式</strong>: 依照 [代管代理程式逐步指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)；比較本機與雲端回應、檢視評估結果，並確認清除作業的負責人

#### 評量問題
- 如何在 AZD 範本中設定 Microsoft Foundry Models 服務？
- RAG 架構的關鍵元件有哪些？
- 如何管理 AI 模型容量與擴展？
- 哪些監視指標對 AI 應用程式很重要？
- 包含哪些擴充功能 `microsoft.foundry`，以及為何要另外安裝評估功能？
- 為什麼本機代理程式測試仍會產生 Azure 模型費用？
- 重複使用現有 Foundry 專案時， `azd down` 會留下什麼？
- 為什麼本機聊天 CLI 可正常運作，仍不能證明代管代理程式或 RAG 應用程式已部署？

---

### 第 3 章：設定與驗證 (第 3 週)
<strong>所需時間</strong>: 90–150 分鐘，包含整合練習 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 精通環境設定與管理策略
- 實作安全的驗證模式與受控識別
- 使用適當的命名慣例組織資源
- 設定多環境部署 (dev、staging、prod)

#### 必須掌握的核心概念
- 環境階層與設定優先順序
- 受控識別與服務主體驗證
- 整合 Key Vault 以管理密碼
- 環境專屬參數管理

#### 實作練習
1. <strong>多環境設定</strong>: 設定 dev、staging 和 prod 環境
2. <strong>安全性設定</strong>: 實作受控識別驗證
3. <strong>密碼管理</strong>: 整合 Azure Key Vault 以保護敏感資料
4. <strong>參數管理</strong>: 建立環境專屬設定

#### 評量問題
- 如何使用 AZD 設定不同環境？
- 相較於服務主體，使用受控識別有哪些優點？
- 如何安全地管理應用程式密碼？
- AZD 中的設定階層為何？

---

### 第 4 章：基礎結構即程式碼與部署 (第 4–5 週)
<strong>所需時間</strong>: 閱讀需 2–3 小時；請另外預留部署時間 | <strong>難度</strong>: ⭐⭐⭐

#### 學習目標
- 建立並自訂 Bicep 基礎結構範本
- 實作進階部署模式與工作流程
- 了解資源佈建策略
- 設計可擴展的多服務架構

- 使用 Azure Container Apps 與 AZD 部署容器化應用程式


#### 必須掌握的核心概念
- Bicep 範本結構與最佳做法
- 資源相依性與部署順序
- 參數檔案與範本模組化
- 自訂掛鉤與部署自動化
- 容器應用程式部署模式 (快速入門、正式環境、微服務)

#### 實作練習
1. <strong>建立自訂範本</strong>: 建置多服務應用程式範本
2. **精通 Bicep**: 建立模組化且可重複使用的基礎結構元件
3. <strong>部署自動化</strong>: 實作部署前/與部署後掛鉤
4. <strong>架構設計</strong>: 部署複雜的微服務架構
5. <strong>容器應用程式部署</strong>: 部署 [Simple Flask API](../../../examples/container-app/simple-flask-api) 與 [Microservices Architecture](../../../examples/container-app/microservices) 範例，並使用 AZD

#### 評量問題
- 如何為 AZD 建立自訂 Bicep 範本？
- 組織基礎結構程式碼的最佳做法有哪些？
- 如何處理範本中的資源相依性？
- 哪些部署模式可支援零停機更新？

---

### 第 5 章：多代理程式 AI 解決方案 (第 6–7 週)
<strong>所需時間</strong>: 2–3 小時 | <strong>難度</strong>: ⭐⭐⭐⭐

#### 學習目標
- 設計並實作多代理程式 AI 架構
- 協調代理程式之間的協作與通訊
- 找出正式上線前所需的實作與監視工作
- 了解代理程式專業分工與工作流程模式
- 將容器化微服務整合為多代理程式解決方案的一部分

#### 必須掌握的核心概念
- 多代理程式架構模式與設計原則
- 代理程式通訊協定與資料流
- AI 代理程式的負載平衡與擴展策略
- 多代理程式系統的正式環境監視
- 容器化環境中的服務對服務通訊

#### 實作練習
1. <strong>零售架構檢視</strong>: 分析零售藍圖，並找出部署前必須實作的應用程式元件
2. <strong>代理程式設計</strong>: 將 Customer 與 Inventory 代理程式行為列為待實作工作；零售容器中沒有代理程式程式碼
3. <strong>架構擴展</strong>: 擬定負載平衡與容錯移轉測試，不要假設已有相關測試可用
4. <strong>正式環境監視</strong>: 定義監視與警示需求；佈建 Application Insights 並不會自動為應用程式加入檢測功能
5. <strong>微服務整合</strong>: 擴充 [Microservices Architecture](../../../examples/container-app/microservices) 範例以支援以代理程式為基礎的工作流程
6. <strong>選用模型冒煙測試</strong>: 檢視零售方案中的 [合成推論檢查工具](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) 但須先另行核准佈建；四項部署都必須完成，而且模型推論不等於代理程式端對端測試

#### 評量問題
- 如何設計有效的多代理程式通訊模式？
- 擴展 AI 代理程式工作負載時有哪些重要考量？
- 如何監視及偵錯多代理程式 AI 系統？
- 哪些正式環境模式可確保 AI 代理程式的可靠性？

---

### 第 6 章：部署前驗證與規劃 (第 8 週)
<strong>所需時間</strong>: 閱讀需 2–4 小時；請另外預留調整後實驗的時間 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 執行完整的容量規劃與資源驗證
- 選擇最具成本效益的 Azure SKU
- 實作自動化部署前檢查與驗證
- 運用成本最佳化策略規劃部署

#### 必須掌握的核心概念
- Azure 資源配額與容量限制
- SKU 選擇準則與成本最佳化
- 自動化驗證指令碼與測試
- 部署規劃與風險評估

#### 實作練習
1. <strong>容量分析</strong>: 分析應用程式的資源需求
2. **SKU 最佳化**: 比較並選擇具成本效益的服務層級
3. <strong>自動化驗證</strong>: 實作部署前檢查指令碼
4. <strong>成本規劃</strong>: 建立部署成本估算與預算

#### 評量問題
- 如何在部署前驗證 Azure 容量？
- 哪些因素會影響 SKU 選擇？
- 如何自動化部署前驗證？
- 哪些策略有助於最佳化部署成本？
- 為什麼 ARM 驗證通過且模型配額充足，服務仍可能拒絕佈建？
- 當 Azure 回報的是帳戶層級佈建限制，而非容量不足時，您應該怎麼做？

---

### 第 7 章：疑難排解與偵錯 (第 9 週)
<strong>所需時間</strong>: 1–1.5 小時 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 為 AZD 部署建立系統化的偵錯方法
- 解決常見的部署與設定問題
- 偵錯 AI 特有問題與效能問題
- 實作監視與警示，以主動偵測問題

#### 必須掌握的核心概念
- 診斷技術與記錄策略
- 常見失敗模式及其解決方法
- 效能監視與最佳化
- 事件回應與復原程序

#### 實作練習
1. <strong>診斷技能</strong>: 練習處理刻意設為故障的部署
2. <strong>記錄分析</strong>: 有效使用 Azure Monitor 與 Application Insights
3. <strong>效能調校</strong>: 最佳化效能緩慢的應用程式
4. <strong>復原程序</strong>: 實作備份與災難復原
5. <strong>安全處理失敗</strong>: 將私人診斷資訊中的敏感資料遮蔽；若遇到服務端佈建限制，請停止操作並聯絡 Azure 支援，不要藉由變更身分識別、區域或 API 來規避限制

#### 評量問題
- 最常見的 AZD 部署失敗有哪些？
- 如何偵錯驗證與權限問題？
- 哪些監視策略有助於預防正式環境問題？
- 如何最佳化 Azure 中的應用程式效能？

---

### 第 8 章：正式環境與企業模式 (第 10–11 週)
<strong>所需時間</strong>: 2–3 小時 | <strong>難度</strong>: ⭐⭐⭐⭐

#### 學習目標
- 實作企業級部署策略
- 設計安全性模式與合規性架構
- 建立監視、治理與成本管理機制
- 建立可擴展的 CI/CD 管線並整合 AZD
- 套用容器應用程式正式環境部署的最佳做法 (安全性、監視、成本、CI/CD)

#### 必須掌握的核心概念
- 企業安全性與合規性需求
- 治理架構與原則實作
- 進階監視與成本管理
- CI/CD 整合與自動化部署管線
- 容器化工作負載的藍綠部署與金絲雀部署策略

#### 實作練習
1. <strong>企業安全性</strong>: 實作完整的安全性模式
2. <strong>治理架構</strong>: 設定 Azure Policy 與資源管理
3. <strong>進階監視</strong>: 建立儀表板與自動化警示
4. **CI/CD 整合**: 建置自動化部署管線
5. <strong>生產環境容器應用程式</strong>: 將安全性、監控和成本最佳化套用至 [微服務架構](../../../examples/container-app/microservices) 範例

#### 評量問題
- 如何在 AZD 部署中實作企業級安全性？
- 哪些治理模式可確保符合法規並控管成本？
- 如何為生產環境系統設計可擴充的監控？
- 哪些 CI/CD 模式最適合 AZD 工作流程？

#### 學習目標
- 了解 Azure Developer CLI 的基本原理和核心概念
- 在開發環境中成功安裝並設定 azd
- 使用現有範本完成首次部署
- 瀏覽 azd 專案結構並了解重要元件

#### 必須掌握的核心概念
- 範本、環境和服務
- azure.yaml 設定結構
- azd 基本命令 (init、up、down、deploy)
- 基礎結構即程式碼原則
- Azure 驗證與授權

#### 練習

**練習 1.1：安裝與設定**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**練習 1.2：首次部署**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**練習 1.3：專案結構分析**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### 自我評量問題
1. azd 架構的三個核心概念是什麼？
2. azure.yaml 檔案的用途是什麼？
3. 環境如何協助管理不同的部署目標？
4. azd 可使用哪些驗證方法？
5. 首次執行 `azd up` 時會發生什麼事？

---

## 進度追蹤與評量架構
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**練習 2.2：進階設定**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**練習 2.3：安全性設定**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### 自我評量問題
1. azd 如何處理環境變數的優先順序？
2. 什麼是部署勾點？什麼時候應該使用？
3. 如何為不同環境設定不同的 SKU？
4. 不同驗證方法會帶來哪些安全性影響？
5. 如何管理祕密和敏感設定資料？

### 模組 3：部署與佈建 (第 4 週)

#### 學習目標
- 精通部署工作流程和最佳做法
- 了解如何使用 Bicep 範本實作基礎結構即程式碼
- 實作複雜的多服務架構
- 最佳化部署效能與可靠性

#### 必須掌握的核心概念
- Bicep 範本結構和模組
- 資源相依性與排序
- 部署策略 (藍綠部署、輪替更新)
- 多區域部署
- 資料庫移轉與資料管理

#### 練習

**練習 3.1：自訂基礎結構**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**練習 3.2：多服務應用程式**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**練習 3.3：資料庫整合**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### 自我評量問題
1. 使用 Bicep 相較於 ARM 範本有哪些優點？
2. 如何在 azd 部署中處理資料庫移轉？
3. 有哪些零停機部署策略？
4. 如何管理服務之間的相依性？
5. 多區域部署有哪些考量事項？

### 模組 4：部署前驗證 (第 5 週)

#### 學習目標
- 實作完整的部署前檢查
- 精通容量規劃與資源驗證
- 了解 SKU 選擇與成本最佳化
- 建置自動化驗證管線

#### 必須掌握的核心概念
- Azure 資源配額與限制
- SKU 選擇標準與成本影響
- 自動化驗證指令碼與工具
- 容量規劃方法
- 效能測試與最佳化

#### 練習

**練習 4.1：容量規劃**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**練習 4.2：部署前檢查**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**練習 4.3：SKU 最佳化**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### 自我評量問題
1. 哪些因素應影響 SKU 選擇決策？
2. 如何在部署前驗證 Azure 資源是否可用？
3. 部署前檢查系統的關鍵元件有哪些？
4. 如何估算並控管部署成本？
5. 容量規劃需要哪些重要監控項目？

### 模組 5：疑難排解與偵錯 (第 6 週)

#### 學習目標
- 精通系統化疑難排解方法
- 培養偵錯複雜部署問題的專業能力
- 實作完整的監控與警示
- 建置事件回應與復原程序

#### 必須掌握的核心概念
- 常見部署失敗模式
- 記錄檔分析與關聯技術
- 效能監控與最佳化
- 安全性事件偵測與回應
- 災害復原與營運持續性

#### 練習

**練習 5.1：疑難排解情境**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**練習 5.2：實作監控**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**練習 5.3：事件回應**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### 自我評量問題
1. azd 部署的系統化疑難排解方法是什麼？
2. 如何關聯多個服務和資源的記錄檔？
3. 哪些監控指標對及早偵測問題最為重要？
4. 如何實作有效的災害復原程序？
5. 事件回應計畫有哪些關鍵元件？

### 模組 6：進階主題與最佳做法 (第 7 至 8 週)

#### 學習目標
- 實作企業級部署模式
- 精通 CI/CD 整合與自動化
- 開發自訂範本並為社群做出貢獻
- 了解進階安全性與法規遵循要求

#### 必須掌握的核心概念
- CI/CD 管線整合模式
- 自訂範本開發與散布
- 企業治理與法規遵循
- 進階網路與安全性設定
- 效能最佳化與成本管理

#### 練習

**練習 6.1：CI/CD 整合**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**練習 6.2：自訂範本開發**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**練習 6.3：企業級實作**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### 自我評量問題
1. 如何將 azd 整合至現有的 CI/CD 工作流程？
2. 自訂範本開發有哪些重要考量事項？
3. 如何在 azd 部署中實作治理與法規遵循？
4. 企業規模部署有哪些最佳做法？
5. 如何有效地為 azd 社群做出貢獻？

## 實作專案

### 專案 1：個人作品集網站
<strong>難度</strong>: 初級  
<strong>所需時間</strong>: 1 至 2 週

使用下列項目建置並部署個人作品集網站：
- 在 Azure Storage 上託管靜態網站
- 自訂網域設定
- 整合 CDN 以提升全球效能
- 自動化部署管線

<strong>交付項目</strong>:
- 部署至 Azure 並可正常運作的網站
- 用於作品集部署的自訂 azd 範本
- 部署流程文件
- 成本分析與最佳化建議

### 專案 2：工作管理應用程式
<strong>難度</strong>: 中級  
<strong>所需時間</strong>: 2 至 3 週

建立全端工作管理應用程式，包含：
- 部署至 App Service 的 React 前端
- 具備驗證功能的 Node.js API 後端
- 含移轉功能的 PostgreSQL 資料庫
- Application Insights 監控

<strong>交付項目</strong>:
- 具備使用者驗證功能的完整應用程式
- 資料庫結構描述與移轉指令碼
- 監控儀表板與警示規則
- 多環境部署設定

### 專案 3：微服務電子商務平台
<strong>難度</strong>: 進階  
<strong>所需時間</strong>: 4 至 6 週

設計並實作以微服務為基礎的電子商務平台：
- 多個 API 服務 (目錄、訂單、付款、使用者)
- 整合 Service Bus 訊息佇列
- 使用 Redis 快取最佳化效能
- 完整的記錄與監控

<strong>參考範例</strong>: 請參閱 [微服務架構](../../../examples/container-app/microservices) 以取得雙服務學習範例和部署指南。佇列、持續性、驗證、付款處理及生產環境強化屬於獨立的專案工作。

<strong>交付項目</strong>:
- 完整的微服務架構
- 服務間通訊模式
- 效能測試與最佳化
- 可供生產環境使用的安全性實作

## 評量與認證

### 知識檢核

完成每個模組後，請進行以下評量：

**模組 1 評量**: 基本概念與安裝
- 核心概念選擇題
- 實際安裝與設定任務
- 簡易部署練習

**模組 2 評量**: 設定與環境
- 環境管理情境
- 設定疑難排解練習
- 安全性設定實作

**模組 3 評量**: 部署與佈建
- 基礎結構設計挑戰
- 多服務部署情境
- 效能最佳化練習

**模組 4 評量**: 部署前驗證
- 容量規劃案例研究
- 成本最佳化情境
- 驗證管線實作

**模組 5 評量**: 疑難排解與偵錯
- 問題診斷練習
- 監控實作任務
- 事件回應模擬

**模組 6 評量**: 進階主題
- CI/CD 管線設計
- 自訂範本開發
- 企業架構情境

### 期末整合專案

設計並實作完整解決方案，展現對所有概念的熟練掌握：

<strong>需求</strong>:
- 多層式應用程式架構
- 多個部署環境
- 完整的監控與警示
- 安全性與法規遵循實作
- 成本最佳化與效能調校
- 完整文件與操作手冊

<strong>評量標準</strong>:
- 技術實作品質
- 文件完整性
- 遵循安全性與最佳做法的程度
- 效能與成本最佳化
- 疑難排解與監控成效

## 學習資源與參考資料

### 官方文件
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep 文件](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)

### 社群資源
- [AZD 範本庫](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub 組織](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub 存放庫](https://github.com/Azure/azure-dev)

### 練習環境
- [Azure 免費帳戶](https://azure.microsoft.com/free/)
- [Azure DevOps 免費層級](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### 其他工具
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools 擴充套件組](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## 建議學習時程

### 全職學習 (8 週)
- **第 1 至 2 週**: 模組 1 至 2 (入門、設定)
- **第 3 至 4 週**: 模組 3 至 4 (部署、部署前作業)
- **第 5 至 6 週**: 模組 5 至 6 (疑難排解、進階主題)
- **第 7 至 8 週**: 實作專案與期末評量

### 兼職學習 (16 週)
- **第 1 至 4 週**: 模組 1 (入門)
- **第 5 至 7 週**: 模組 2 (設定與環境)
- **第 8 至 10 週**: 模組 3 (部署與佈建)
- **第 11 至 12 週**: 模組 4 (部署前驗證)
- **第 13 至 14 週**: 模組 5 (疑難排解與偵錯)
- **第 15 至 16 週**: 模組 6 (進階主題與評量)

---

## 進度追蹤與評量架構

### 章節完成檢查清單

使用以下可衡量的成果追蹤各章節的學習進度：

#### 📚 第 1 章：基礎與快速入門
- [ ] <strong>完成安裝</strong>: 已在您的平台上安裝並驗證 AZD
- [ ] <strong>首次部署</strong>: 成功部署 todo-nodejs-mongo 範本
- [ ] <strong>環境設定</strong>: 已設定第一組環境變數
- [ ] <strong>資源瀏覽</strong>: 已在 Azure 入口網站中探索已部署的資源
- [ ] <strong>命令掌握</strong>: 熟悉 AZD 基本命令

#### 🤖 第 2 章：AI 優先開發  
- [ ] **AI 範本部署**: 成功部署 azure-search-openai-demo
- [ ] **RAG 實作**: 已設定文件索引與擷取
- [ ] <strong>模型設定</strong>: 已設定多個用途各異的 AI 模型
- [ ] **AI 監控**: 已為 AI 工作負載實作 Application Insights
- [ ] <strong>效能最佳化</strong>: 已調校 AI 應用程式效能

#### ⚙️ 第 3 章：設定與驗證
- [ ] <strong>多環境設定</strong>: 已設定開發、預備和生產環境
- [ ] <strong>安全性實作</strong>: 已設定受控識別驗證
- [ ] <strong>祕密管理</strong>: 已整合 Azure Key Vault 以管理敏感資料
- [ ] <strong>參數管理</strong>: 已建立環境專屬設定
- [ ] <strong>驗證掌握</strong>: 已實作安全存取模式

#### 🏗️ 第 4 章：基礎結構即程式碼與部署
- [ ] <strong>自訂範本建立</strong>: 已建置多服務應用程式範本
- [ ] **Bicep 掌握**: 已建立模組化、可重複使用的基礎結構元件
- [ ] <strong>部署自動化</strong>: 已實作部署前/部署後勾點
- [ ] <strong>架構設計</strong>: 已部署複雜的微服務架構
- [ ] <strong>範本最佳化</strong>: 已針對效能與成本最佳化範本

#### 🎯 第 5 章：多代理程式 AI 解決方案
- [ ] <strong>零售架構檢視</strong>: 已找出缺少的應用程式元件，並規劃其實作與驗證
- [ ] <strong>代理程式自訂</strong>: 已修改 Customer 和 Inventory 代理程式的行為
- [ ] <strong>架構擴充</strong>: 已實作負載平衡與自動調整
- [ ] <strong>生產環境監控</strong>: 已設定完整的監控與警示
- [ ] <strong>效能調校</strong>: 已最佳化多代理程式系統效能

#### 🔍 第 6 章：部署前驗證與規劃
- [ ] <strong>容量分析</strong>: 分析應用程式的資源需求
- [ ] **SKU 最佳化**: 選擇符合成本效益的服務層級
- [ ] <strong>驗證自動化</strong>: 實作部署前檢查指令碼
- [ ] <strong>成本規劃</strong>: 建立部署成本估算與預算
- [ ] <strong>風險評估</strong>: 識別並降低部署風險

#### 🚨 第 7 章：疑難排解與偵錯
- [ ] <strong>診斷技能</strong>: 成功為刻意設定錯誤的部署進行偵錯
- [ ] <strong>記錄分析</strong>: 有效使用 Azure Monitor 和 Application Insights
- [ ] <strong>效能調校</strong>: 最佳化執行速度緩慢的應用程式
- [ ] <strong>復原程序</strong>: 實作備份與災難復原
- [ ] <strong>監控設定</strong>: 建立主動式監控與警示

#### 🏢 第 8 章：正式環境與企業模式
- [ ] <strong>企業安全性</strong>: 實作全面的安全性模式
- [ ] <strong>治理架構</strong>: 設定 Azure Policy 和資源管理
- [ ] <strong>進階監控</strong>: 建立儀表板與自動化警示
- [ ] **CI/CD 整合**: 建立自動化部署管線
- [ ] <strong>合規性實作</strong>: 符合企業合規性要求

### 學習時程與里程碑

#### 第 1–2 週：奠定基礎
- <strong>里程碑</strong>: 使用 AZD 部署第一個 AI 應用程式
- <strong>驗證</strong>: 可透過公開 URL 存取的運作中應用程式
- <strong>技能</strong>: AZD 基本工作流程與 AI 服務整合

#### 第 3–4 週：精通設定
- <strong>里程碑</strong>: 使用安全驗證進行多環境部署
- <strong>驗證</strong>: 相同的應用程式已部署至開發環境/預備環境/正式環境
- <strong>技能</strong>: 環境管理與安全性實作

#### 第 5–6 週：精通基礎架構
- <strong>里程碑</strong>: 適用於複雜多服務應用程式的自訂範本
- <strong>驗證</strong>: 其他團隊成員已部署可重複使用的範本
- <strong>技能</strong>: 精通 Bicep 與基礎架構自動化

#### 第 7–8 週：進階 AI 實作
- <strong>里程碑</strong>: 可供正式環境使用的多代理程式 AI 解決方案
- <strong>驗證</strong>: 能處理真實世界負載且具備監控功能的系統
- <strong>技能</strong>: 多代理程式協調與效能最佳化

#### 第 9–10 週：正式環境就緒
- <strong>里程碑</strong>: 符合企業級標準且全面合規的部署
- <strong>驗證</strong>: 通過安全性審查與成本最佳化稽核
- <strong>技能</strong>: 治理、監控與 CI/CD 整合

### 評量與認證

#### 知識驗證方式
1. <strong>實作部署</strong>: 每章都能完成可運作的應用程式
2. <strong>程式碼審查</strong>: 範本與設定品質評估
3. <strong>問題解決</strong>: 疑難排解情境與解決方案
4. <strong>同儕教學</strong>: 向其他學習者說明概念
5. <strong>社群貢獻</strong>: 分享範本或改進成果

#### 專業發展成果
- <strong>作品集專案</strong>: 學習用部署與架構練習；正式環境就緒仍須另行實作與審查
- <strong>技術技能</strong>: 符合業界標準的 AZD 與 AI 部署專業能力
- <strong>問題解決能力</strong>: 獨立進行疑難排解與最佳化
- <strong>社群肯定</strong>: 積極參與 Azure 開發人員社群
- <strong>職涯發展</strong>: 可直接應用於雲端與 AI 職務的技能

#### 成功指標
- <strong>部署成功率</strong>: >95% 的部署成功
- <strong>疑難排解時間</strong>: <常見問題可在 30 分鐘內解決
- <strong>效能最佳化</strong>: 成本與效能皆有可驗證的改善
- <strong>安全性審查</strong>: 依據貴組織的要求記錄控制措施與尚待改善之處；完成課程並不代表已取得合規認證
- <strong>知識傳承</strong>: 具備指導其他開發人員的能力

### 持續學習與社群參與

#### 掌握最新資訊
- **Azure 更新**: 關注 Azure Developer CLI 版本資訊
- <strong>社群活動</strong>: 參與 Azure 與 AI 開發人員活動
- <strong>文件</strong>: 為社群文件與範例做出貢獻
- <strong>意見回饋循環</strong>: 提供對課程內容與 Azure 服務的意見回饋

#### 職涯發展
- <strong>專業人脈</strong>: 與 Azure 和 AI 專家建立聯繫
- <strong>演講機會</strong>: 在研討會或聚會中分享所學
- <strong>開放原始碼貢獻</strong>: 為 AZD 範本與工具做出貢獻
- <strong>指導</strong>: 引導其他開發人員踏上 AZD 學習之路

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **📖 開始學習**: [第 1 章：基礎與快速入門](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進度追蹤**: 追蹤您在完整的 8 章學習系統中的進展
- **🤝 社群**: [Azure Discord](https://discord.gg/microsoft-azure) 以取得支援並參與討論

<strong>學習進度追蹤</strong>: 使用這份結構化指南，透過循序漸進、重視實作的學習方式精通 Azure Developer CLI，並達成可衡量的成果與專業發展效益。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->