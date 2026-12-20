# 學習指南——全面學習目標

<strong>學習路徑導覽</strong>
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **📖 開始學習**: [第 1 章：基礎與快速入門](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進度追蹤**: [課程完成情況](../README.md#-course-completion--certification)

## 簡介

本綜合學習指南提供有系統的學習目標、核心概念、實作練習及評估材料，助你掌握 Azure Developer CLI (azd)。請使用本指南追蹤學習進度，確保涵蓋所有重要主題。

## 學習目標

完成本學習指南後，你將會：
- 掌握 Azure Developer CLI 的所有基礎及進階概念
- 培養部署及管理 Azure 應用程式的實務技能
- 建立排解問題及優化部署的信心
- 了解適用於正式環境的部署實務及安全考量

## 學習成果

完成本學習指南的所有部分後，你將能夠：
- 使用 azd 設計、部署及管理完整的應用程式架構
- 實施全面的監察、安全及成本優化策略
- 獨立排解複雜的部署問題
- 建立自訂範本並為 azd 社群作出貢獻

## 八章學習架構

使用 [附日期的範例驗證記錄](../examples/VALIDATION.md) 配合
本指南。其 12 月基準版本為 **azd 1.40.2**; Foundry 套件的
**最低要求 1.37.0** 並非聲稱該版本是最新版本。冒煙測試是對
實際運行的服務進行的小規模檢查，例如檢查其健康狀態回應。單靠成功建置
並不能證明服務已部署或能正常運作。

請從 [本機應用程式學習路徑](../examples/README.md#recommended-learning-path).
開始。使用產生的輸入及 Microsoft Entra 身分驗證，不要使用已儲存的 API
金鑰或真實客戶資料。零售應用程式骨架與外部專案各有
實作、套件網絡及部署限制；請根據其
記錄的證據選擇練習，不要假設每個範例都
可以不經修改直接執行。

### 第 1 章：基礎與快速入門 (第 1 週)
<strong>所需時間</strong>: 75 至 120 分鐘，包括首次部署 | <strong>複雜程度</strong>: ⭐

#### 學習目標
- 了解 Azure Developer CLI 的核心概念及術語
- 在開發平台上成功安裝及設定 AZD
- 使用現有範本部署你的第一個應用程式
- 有效使用 AZD 命令列介面

#### 需要掌握的核心概念
- AZD 專案結構及元件 (azure.yaml, infra/, src/)
- 以範本為基礎的部署工作流程
- 環境設定基礎
- 資源群組及訂閱管理

#### 實作練習
1. <strong>安裝驗證</strong>: 安裝 AZD 並使用以下命令驗證： `azd version`
2. <strong>首次部署</strong>: 部署 [本機 Flask API](../../../examples/container-app/simple-flask-api) 並驗證其健康狀態及 CRUD 回應；不要從已封存的 todo 範本開始
3. <strong>環境設定</strong>: 設定你的第一批環境變數
4. <strong>資源探索</strong>: 在 Azure Portal 中瀏覽已部署的資源
5. <strong>開發環境</strong>: 在 `azd version` 中檢查 [開發容器](../docs/chapter-01-foundation/dev-containers.md)；區分映像建置成功、建立後設定及互動式啟動
6. <strong>清理驗證</strong>: 檢視 `azd down` 以確認所選環境的資源已消失；不要自動清除或刪除重用的專案

#### 評估問題
- AZD 專案的核心元件有哪些？
- 如何從範本初始化新專案？
- 以下兩者有甚麼分別： `azd up` 及 `azd deploy`?
- 如何使用 AZD 管理多個環境？

---

### 第 2 章：AI 優先開發 (第 2 週)
<strong>所需時間</strong>: 4 至 5 小時，包括工作坊 | <strong>複雜程度</strong>: ⭐⭐

#### 學習目標
- 將 Microsoft Foundry 服務整合至 AZD 工作流程
- 使用正式推出的 `microsoft.foundry` 套件，配合 AZD 1.37.0 或以上版本開發託管代理
- 部署及設定 AI 驅動的應用程式
- 了解 RAG (檢索增強生成) 的實作模式
- 管理 AI 模型的部署及擴展

#### 需要掌握的核心概念
- Microsoft Foundry Models 服務整合及 API 管理
- AI Search 設定及向量索引
- 模型部署策略及容量規劃
- AI 應用程式監察及效能優化
- 本機 Agent Inspector 與雲端追蹤記錄的比較、原始碼部署，以及版本控制中的評估資產

#### 實作練習
1. <strong>無密碼聊天</strong>: 按照 [本機聊天 CLI](../../../examples/azure-openai-chat) 的指引佈建其專用資源，並驗證合成回應及對話記錄
2. **選修 RAG 專案**: 在為產生的文件建立索引前，先檢閱 [Search + OpenAI 部署計劃](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ；其後端映像建置成功並不代表整個應用程式已獲驗證
3. <strong>模型設定</strong>: 設定多個用途不同的 AI 模型
4. **AI 監察**: 為 AI 工作負載實施 Application Insights
5. <strong>正式推出的託管代理</strong>: 按照 [託管代理逐步指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)，比較本機與雲端回應、檢閱評估結果，並確認清理責任

#### 評估問題
- 如何在 AZD 範本中設定 Microsoft Foundry Models 服務？
- RAG 架構的核心元件有哪些？
- 如何管理 AI 模型的容量及擴展？
- 哪些監察指標對 AI 應用程式重要？
- 以下套件包含哪些擴充功能： `microsoft.foundry`，為何評估功能要另行安裝？
- 為何本機代理測試仍會產生 Azure 模型費用？
- 重用現有 Foundry 專案時， `azd down` 會留下甚麼？
- 為何本機聊天 CLI 能正常運作，並不能證明託管代理或 RAG 應用程式已部署？

---

### 第 3 章：設定與驗證 (第 3 週)
<strong>所需時間</strong>: 90 至 150 分鐘，包括整合練習 | <strong>複雜程度</strong>: ⭐⭐

#### 學習目標
- 掌握環境設定及管理策略
- 實施安全的驗證模式及受控身分
- 使用適當的命名慣例組織資源
- 設定多環境部署 (dev、staging、prod)

#### 需要掌握的核心概念
- 環境階層及設定優先次序
- 受控身分及服務主體驗證
- 整合 Key Vault 以管理密碼等機密資料
- 環境專屬參數管理

#### 實作練習
1. <strong>多環境設定</strong>: 設定 dev、staging 及 prod 環境
2. <strong>安全設定</strong>: 實施受控身分驗證
3. <strong>機密資料管理</strong>: 整合 Azure Key Vault 以管理敏感資料
4. <strong>參數管理</strong>: 建立環境專屬設定

#### 評估問題
- 如何使用 AZD 設定不同環境？
- 使用受控身分而非服務主體有甚麼好處？
- 如何安全地管理應用程式的機密資料？
- AZD 的設定階層是甚麼？

---

### 第 4 章：基礎設施即程式碼與部署 (第 4 至 5 週)
<strong>所需時間</strong>: 閱讀需時 2 至 3 小時；部署需預留額外時間 | <strong>複雜程度</strong>: ⭐⭐⭐

#### 學習目標
- 建立及自訂 Bicep 基礎設施範本
- 實施進階部署模式及工作流程
- 了解資源佈建策略
- 設計可擴展的多服務架構

- 使用 Azure Container Apps 及 AZD 部署容器化應用程式


#### 需要掌握的核心概念
- Bicep 範本結構及最佳實務
- 資源相依關係及部署次序
- 參數檔案及範本模組化
- 自訂掛鈎及部署自動化
- 容器應用程式部署模式 (快速入門、正式環境、微服務)

#### 實作練習
1. <strong>建立自訂範本</strong>: 建置多服務應用程式範本
2. **掌握 Bicep**: 建立模組化、可重用的基礎設施元件
3. <strong>部署自動化</strong>: 實施部署前/部署後掛鈎
4. <strong>架構設計</strong>: 部署複雜的微服務架構
5. <strong>容器應用程式部署</strong>: 使用 AZD 部署 [簡單 Flask API](../../../examples/container-app/simple-flask-api) 及 [微服務架構](../../../examples/container-app/microservices) 範例

#### 評估問題
- 如何為 AZD 建立自訂 Bicep 範本？
- 組織基礎設施程式碼有哪些最佳實務？
- 如何處理範本中的資源相依關係？
- 哪些部署模式支援零停機更新？

---

### 第 5 章：多代理 AI 解決方案 (第 6 至 7 週)
<strong>所需時間</strong>: 2 至 3 小時 | <strong>複雜程度</strong>: ⭐⭐⭐⭐

#### 學習目標
- 設計及實施多代理 AI 架構
- 協調代理之間的合作及通訊
- 識別投入正式環境前所需的實作及監察工作
- 了解代理專職分工及工作流程模式
- 將容器化微服務整合為多代理解決方案的一部分

#### 需要掌握的核心概念
- 多代理架構模式及設計原則
- 代理通訊協定及資料流
- AI 代理的負載平衡及擴展策略
- 多代理系統的正式環境監察
- 容器化環境中的服務間通訊

#### 實作練習
1. <strong>零售架構檢閱</strong>: 分析零售架構藍圖，並識別部署前必須實作的應用程式元件
2. <strong>代理設計</strong>: 將 Customer 及 Inventory 代理行為列為實作工作；零售容器不包含代理程式碼
3. <strong>架構擴展</strong>: 草擬負載平衡及故障轉移測試，不要假設這些測試已提供
4. <strong>正式環境監察</strong>: 定義監察及警報要求；佈建 Application Insights 不會自動為應用程式加入監察功能
5. <strong>微服務整合</strong>: 擴充 [微服務架構](../../../examples/container-app/microservices) 範例，以支援以代理為基礎的工作流程
6. <strong>選修模型冒煙測試</strong>: 在獲得獨立批准並完成佈建後，檢閱零售 [合成推論檢查工具](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) ；必須完成全部四項部署，而模型推論並非代理的端到端測試

#### 評估問題
- 如何設計有效的多代理通訊模式？
- 擴展 AI 代理工作負載時有哪些關鍵考量？
- 如何監察及偵錯多代理 AI 系統？
- 哪些正式環境模式可確保 AI 代理的可靠性？

---

### 第 6 章：部署前驗證與規劃 (第 8 週)
<strong>所需時間</strong>: 閱讀需時 2 至 4 小時；調整後的實驗需預留額外時間 | <strong>複雜程度</strong>: ⭐⭐

#### 學習目標
- 進行全面的容量規劃及資源驗證
- 選擇最具成本效益的 Azure SKU
- 實施自動化部署前檢查及驗證
- 運用成本優化策略規劃部署

#### 需要掌握的核心概念
- Azure 資源配額及容量限制
- SKU 選擇準則及成本優化
- 自動化驗證指令碼及測試
- 部署規劃及風險評估

#### 實作練習
1. <strong>容量分析</strong>: 分析應用程式的資源需求
2. **SKU 優化**: 比較及選擇具成本效益的服務層級
3. <strong>驗證自動化</strong>: 實作部署前檢查指令碼
4. <strong>成本規劃</strong>: 建立部署成本估算及預算

#### 評估問題
- 部署前如何驗證 Azure 容量？
- 哪些因素會影響 SKU 的選擇？
- 如何自動化部署前驗證？
- 哪些策略有助優化部署成本？
- 為何 ARM 驗證及可用模型配額檢查均通過，服務仍可能拒絕佈建？
- 當 Azure 回報帳戶層級的佈建限制而非容量不足時，你應該怎樣做？

---

### 第 7 章：問題排解與偵錯 (第 9 週)
<strong>所需時間</strong>: 1 至 1.5 小時 | <strong>複雜程度</strong>: ⭐⭐

#### 學習目標
- 制定有系統的方法，為 AZD 部署偵錯
- 解決常見部署及設定問題
- 偵錯 AI 專屬問題及效能問題
- 實施監察及警報，主動偵測問題

#### 需要掌握的核心概念
- 診斷技巧及記錄策略
- 常見故障模式及其解決方案
- 效能監察及優化
- 事故應變及復原程序

#### 實作練習
1. <strong>診斷技能</strong>: 使用刻意設定為失敗的部署進行練習
2. <strong>記錄分析</strong>: 有效使用 Azure Monitor 及 Application Insights
3. <strong>效能調校</strong>: 優化效能緩慢的應用程式
4. <strong>復原程序</strong>: 實施備份及災難復原
5. <strong>安全處理故障</strong>: 遮蓋診斷資料中的私人資訊；遇到服務端佈建限制時，應停止操作並聯絡 Azure 支援，而非透過更換身分、區域或 API 來繞過限制

#### 評估問題
- 最常見的 AZD 部署故障有哪些？
- 如何偵錯驗證及權限問題？
- 哪些監察策略有助預防正式環境問題？
- 如何優化 Azure 中的應用程式效能？

---

### 第 8 章：正式環境與企業模式 (第 10 至 11 週)
<strong>所需時間</strong>: 2 至 3 小時 | <strong>複雜程度</strong>: ⭐⭐⭐⭐

#### 學習目標
- 實施企業級部署策略
- 設計安全模式及合規框架
- 建立監察、治理及成本管理機制
- 建立可擴展的 CI/CD 管道，並整合 AZD
- 應用正式環境容器應用程式部署的最佳實務 (安全、監察、成本、CI/CD)

#### 需要掌握的核心概念
- 企業安全及合規要求
- 治理框架及原則實施
- 進階監察及成本管理
- CI/CD 整合及自動化部署管道
- 容器化工作負載的藍綠及金絲雀部署策略

#### 實作練習
1. <strong>企業安全</strong>: 實施全面的安全模式
2. <strong>治理框架</strong>: 設定 Azure Policy 及資源管理
3. <strong>進階監察</strong>: 建立儀表板及自動化警報
4. **CI/CD 整合**: 建置自動化部署管道
5. **生產環境 Container Apps**: 將安全性、監視和成本最佳化套用至 [微服務架構](../../../examples/container-app/microservices) 範例

#### 評估問題
- 如何在 AZD 部署中實作企業級安全性？
- 哪些管治模式可確保合規性並控制成本？
- 如何為生產系統設計可擴展的監視功能？
- 哪些 CI/CD 模式最適合 AZD 工作流程？

#### 學習目標
- 了解 Azure Developer CLI 的基礎知識和核心概念
- 在開發環境中成功安裝及設定 azd
- 使用現有範本完成首次部署
- 瀏覽 azd 專案結構並了解主要元件

#### 需要掌握的主要概念
- 範本、環境和服務
- azure.yaml 設定結構
- 基本 azd 命令 (init、up、down、deploy)
- 基礎結構即程式碼原則
- Azure 驗證和授權

#### 練習

**練習 1.1：安裝和設定**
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

**練習 1.3：分析專案結構**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### 自我評估問題
1. azd 架構的三個核心概念是甚麼？
2. azure.yaml 檔案有甚麼用途？
3. 環境如何協助管理不同的部署目標？
4. azd 可使用哪些驗證方法？
5. 首次執行 `azd up` 時會發生甚麼事？

---

## 進度追蹤和評估架構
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

#### 自我評估問題
1. azd 如何處理環境變數的優先次序？
2. 甚麼是部署掛鉤，何時應該使用？
3. 如何為不同環境設定不同 SKU？
4. 不同驗證方法會帶來甚麼安全影響？
5. 如何管理機密和敏感設定資料？

### 模組 3：部署和佈建 (第 4 週)

#### 學習目標
- 掌握部署工作流程和最佳做法
- 了解使用 Bicep 範本的基礎結構即程式碼
- 實作複雜的多服務架構
- 最佳化部署效能和可靠性

#### 需要掌握的主要概念
- Bicep 範本結構和模組
- 資源相依性和排序
- 部署策略 (藍綠部署、滾動更新)
- 多區域部署
- 資料庫移轉和資料管理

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

#### 自我評估問題
1. 相較於 ARM 範本，使用 Bicep 有甚麼優點？
2. 如何在 azd 部署中處理資料庫移轉？
3. 有哪些零停機部署策略？
4. 如何管理服務之間的相依性？
5. 多區域部署有哪些注意事項？

### 模組 4：部署前驗證 (第 5 週)

#### 學習目標
- 實作全面的部署前檢查
- 掌握容量規劃和資源驗證
- 了解 SKU 選擇和成本最佳化
- 建置自動化驗證管道

#### 需要掌握的主要概念
- Azure 資源配額和限制
- SKU 選擇準則和成本影響
- 自動化驗證指令碼和工具
- 容量規劃方法
- 效能測試和最佳化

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

#### 自我評估問題
1. 哪些因素應影響 SKU 選擇決策？
2. 如何在部署前驗證 Azure 資源是否可用？
3. 部署前檢查系統的主要元件是甚麼？
4. 如何估算和控制部署成本？
5. 容量規劃必須進行哪些監視？

### 模組 5：疑難排解和偵錯 (第 6 週)

#### 學習目標
- 掌握系統化的疑難排解方法
- 培養偵錯複雜部署問題的專業能力
- 實作全面的監視和警示
- 建置事件回應和復原程序

#### 需要掌握的主要概念
- 常見部署失敗模式
- 記錄分析和關聯技術
- 效能監視和最佳化
- 安全事件偵測和回應
- 災難復原和業務持續性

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

**練習 5.2：實作監視**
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

#### 自我評估問題
1. azd 部署的系統化疑難排解方法是甚麼？
2. 如何關聯多個服務和資源的記錄？
3. 哪些監視指標最有助及早偵測問題？
4. 如何實作有效的災難復原程序？
5. 事件回應計劃的主要元件是甚麼？

### 模組 6：進階主題和最佳做法 (第 7 至 8 週)

#### 學習目標
- 實作企業級部署模式
- 掌握 CI/CD 整合和自動化
- 開發自訂範本並為社群作出貢獻
- 了解進階安全性和合規要求

#### 需要掌握的主要概念
- CI/CD 管道整合模式
- 自訂範本開發和散佈
- 企業管治和合規
- 進階網絡和安全性設定
- 效能最佳化和成本管理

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

#### 自我評估問題
1. 如何將 azd 整合至現有的 CI/CD 工作流程？
2. 開發自訂範本有哪些主要注意事項？
3. 如何在 azd 部署中實作管治和合規？
4. 企業規模部署有哪些最佳做法？
5. 如何有效地為 azd 社群作出貢獻？

## 實作專案

### 專案 1：個人作品集網站
<strong>複雜程度</strong>: 初級  
<strong>所需時間</strong>: 1 至 2 週

使用以下項目建置及部署個人作品集網站：
- 在 Azure Storage 上託管靜態網站
- 自訂網域設定
- 整合 CDN 以提升全球效能
- 自動化部署管道

<strong>交付成果</strong>:
- 已部署至 Azure 的可運作網站
- 用於部署作品集的自訂 azd 範本
- 部署程序文件
- 成本分析和最佳化建議

### 專案 2：工作管理應用程式
<strong>複雜程度</strong>: 中級  
<strong>所需時間</strong>: 2 至 3 週

建立全端工作管理應用程式，包含：
- 部署至 App Service 的 React 前端
- 具備驗證功能的 Node.js API 後端
- 具備移轉功能的 PostgreSQL 資料庫
- Application Insights 監視

<strong>交付成果</strong>:
- 具備使用者驗證功能的完整應用程式
- 資料庫結構描述和移轉指令碼
- 監視儀表板和警示規則
- 多環境部署設定

### 專案 3：微服務電子商務平台
<strong>複雜程度</strong>: 進階  
<strong>所需時間</strong>: 4 至 6 週

設計和實作以微服務為基礎的電子商務平台：
- 多個 API 服務 (目錄、訂單、付款、使用者)
- 與 Service Bus 整合訊息佇列
- 使用 Redis 快取提升效能
- 全面的記錄和監視

<strong>參考範例</strong>: 請參閱 [微服務架構](../../../examples/container-app/microservices) 了解雙服務學習範例和部署指南。佇列、持續性、驗證、付款處理和生產環境強化屬於獨立的專案工作。

<strong>交付成果</strong>:
- 完整的微服務架構
- 服務間通訊模式
- 效能測試和最佳化
- 可供生產環境使用的安全性實作

## 評估和認證

### 知識測驗

完成每個模組後，請完成以下評估：

**模組 1 評估**: 基本概念和安裝
- 核心概念選擇題
- 實際安裝和設定工作
- 簡單部署練習

**模組 2 評估**: 設定和環境
- 環境管理情境
- 設定疑難排解練習
- 安全性設定實作

**模組 3 評估**: 部署和佈建
- 基礎結構設計挑戰
- 多服務部署情境
- 效能最佳化練習

**模組 4 評估**: 部署前驗證
- 容量規劃個案研究
- 成本最佳化情境
- 驗證管道實作

**模組 5 評估**: 疑難排解和偵錯
- 問題診斷練習
- 監視實作工作
- 事件回應模擬

**模組 6 評估**: 進階主題
- CI/CD 管道設計
- 自訂範本開發
- 企業架構情境

### 最終綜合專案

設計並實作完整方案，展示對所有概念的掌握：

<strong>要求</strong>:
- 多層應用程式架構
- 多個部署環境
- 全面的監視和警示
- 安全性和合規實作
- 成本最佳化和效能調校
- 完整文件和操作手冊

<strong>評估準則</strong>:
- 技術實作質素
- 文件完整度
- 遵循安全性和最佳做法
- 效能和成本最佳化
- 疑難排解和監視成效

## 學習資源和參考資料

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
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## 學習時間表建議

### 全日制學習 (8 週)
- **第 1 至 2 週**: 模組 1 至 2 (入門、設定)
- **第 3 至 4 週**: 模組 3 至 4 (部署、部署前準備)
- **第 5 至 6 週**: 模組 5 至 6 (疑難排解、進階主題)
- **第 7 至 8 週**: 實作專案和最終評估

### 兼讀制學習 (16 週)
- **第 1 至 4 週**: 模組 1 (入門)
- **第 5 至 7 週**: 模組 2 (設定和環境)
- **第 8 至 10 週**: 模組 3 (部署和佈建)
- **第 11 至 12 週**: 模組 4 (部署前驗證)
- **第 13 至 14 週**: 模組 5 (疑難排解和偵錯)
- **第 15 至 16 週**: 模組 6 (進階主題和評估)

---

## 進度追蹤和評估架構

### 章節完成檢查清單

使用以下可衡量成果追蹤各章節的學習進度：

#### 📚 第 1 章：基礎知識和快速入門
- [ ] <strong>完成安裝</strong>: 已在你的平台安裝並驗證 AZD
- [ ] <strong>首次部署</strong>: 成功部署 todo-nodejs-mongo 範本
- [ ] <strong>環境設定</strong>: 已設定首批環境變數
- [ ] <strong>資源瀏覽</strong>: 已在 Azure 入口網站探索已部署的資源
- [ ] <strong>命令掌握</strong>: 熟悉基本 AZD 命令

#### 🤖 第 2 章：AI 優先開發  
- [ ] **AI 範本部署**: 成功部署 azure-search-openai-demo
- [ ] **RAG 實作**: 已設定文件索引和擷取
- [ ] <strong>模型設定</strong>: 已設定多個用途各異的 AI 模型
- [ ] **AI 監視**: 已為 AI 工作負載實作 Application Insights
- [ ] <strong>效能最佳化</strong>: 已調校 AI 應用程式效能

#### ⚙️ 第 3 章：設定和驗證
- [ ] <strong>多環境設定</strong>: 已設定開發、測試和正式環境
- [ ] <strong>安全性實作</strong>: 已設定受控識別驗證
- [ ] <strong>機密管理</strong>: 已整合 Azure Key Vault 以保護敏感資料
- [ ] <strong>參數管理</strong>: 已建立環境專用設定
- [ ] <strong>掌握驗證</strong>: 已實作安全存取模式

#### 🏗️ 第 4 章：基礎結構即程式碼和部署
- [ ] <strong>建立自訂範本</strong>: 已建置多服務應用程式範本
- [ ] **掌握 Bicep**: 已建立模組化、可重用的基礎結構元件
- [ ] <strong>部署自動化</strong>: 已實作部署前/部署後掛鉤
- [ ] <strong>架構設計</strong>: 已部署複雜的微服務架構
- [ ] <strong>範本最佳化</strong>: 已最佳化範本效能和成本

#### 🎯 第 5 章：多代理程式 AI 解決方案
- [ ] <strong>零售架構檢閱</strong>: 已識別缺少的應用程式元件，並規劃其實作和驗證
- [ ] <strong>自訂代理程式</strong>: 已修改 Customer 和 Inventory 代理程式的行為
- [ ] <strong>架構擴展</strong>: 已實作負載平衡和自動調整
- [ ] <strong>生產環境監視</strong>: 已設定全面的監視和警示
- [ ] <strong>效能調校</strong>: 已最佳化多代理程式系統效能

#### 🔍 第 6 章：部署前驗證和規劃
- [ ] <strong>容量分析</strong>: 分析應用程式的資源需求
- [ ] **SKU 最佳化**: 選擇具成本效益的服務層級
- [ ] <strong>驗證自動化</strong>: 實作部署前檢查指令碼
- [ ] <strong>成本規劃</strong>: 制定部署成本估算和預算
- [ ] <strong>風險評估</strong>: 識別並降低部署風險

#### 🚨 第 7 章：疑難排解與偵錯
- [ ] <strong>診斷技能</strong>: 成功為刻意設置故障的部署進行偵錯
- [ ] <strong>記錄檔分析</strong>: 有效使用 Azure Monitor 和 Application Insights
- [ ] <strong>效能調校</strong>: 為效能緩慢的應用程式進行最佳化
- [ ] <strong>復原程序</strong>: 實作備份和災難復原
- [ ] <strong>監視設定</strong>: 建立主動式監視和警示

#### 🏢 第 8 章：正式環境與企業模式
- [ ] <strong>企業安全性</strong>: 實作全面的安全模式
- [ ] <strong>治理架構</strong>: 設定 Azure Policy 和資源管理
- [ ] <strong>進階監視</strong>: 建立儀表板和自動化警示
- [ ] **CI/CD 整合**: 建立自動化部署管線
- [ ] <strong>合規性實作</strong>: 符合企業合規要求

### 學習時間表與里程碑

#### 第 1–2 週：打好基礎
- <strong>里程碑</strong>: 使用 AZD 部署第一個 AI 應用程式
- <strong>驗證</strong>: 可透過公開 URL 存取的運作中應用程式
- <strong>技能</strong>: 基本 AZD 工作流程和 AI 服務整合

#### 第 3–4 週：精通設定
- <strong>里程碑</strong>: 使用安全驗證進行多環境部署
- <strong>驗證</strong>: 同一個應用程式部署至開發環境/預備環境/正式環境
- <strong>技能</strong>: 環境管理和安全性實作

#### 第 5–6 週：精通基礎結構
- <strong>里程碑</strong>: 適用於複雜多服務應用程式的自訂範本
- <strong>驗證</strong>: 由另一位團隊成員部署可重複使用的範本
- <strong>技能</strong>: 精通 Bicep 和基礎結構自動化

#### 第 7–8 週：進階 AI 實作
- <strong>里程碑</strong>: 可供正式環境使用的多代理程式 AI 解決方案
- <strong>驗證</strong>: 可在監視下處理真實負載的系統
- <strong>技能</strong>: 多代理程式協調和效能最佳化

#### 第 9–10 週：準備正式環境
- <strong>里程碑</strong>: 符合全面合規要求的企業級部署
- <strong>驗證</strong>: 通過安全性審查和成本最佳化稽核
- <strong>技能</strong>: 治理、監視和 CI/CD 整合

### 評估與認證

#### 知識驗證方法
1. <strong>實作部署</strong>: 每章均有可運作的應用程式
2. <strong>程式碼審查</strong>: 範本和設定品質評估
3. <strong>解決問題</strong>: 疑難排解情境和解決方案
4. <strong>同儕教學</strong>: 向其他學習者解釋概念
5. <strong>社群貢獻</strong>: 分享範本或改進項目

#### 專業發展成果
- <strong>作品集專案</strong>: 學習用途的部署和架構練習；準備正式環境則需要另外實作和審查
- <strong>技術技能</strong>: 符合業界標準的 AZD 和 AI 部署專業知識
- <strong>解決問題的能力</strong>: 獨立進行疑難排解和最佳化
- <strong>社群認可</strong>: 積極參與 Azure 開發人員社群
- <strong>職涯發展</strong>: 可直接應用於雲端和 AI 職位的技能

#### 成功指標
- <strong>部署成功率</strong>: >95% 的部署成功
- <strong>疑難排解時間</strong>: <常見問題可在 30 分鐘內解決
- <strong>效能最佳化</strong>: 可證明成本和效能有所改善
- <strong>安全性審查</strong>: 根據貴機構的要求記錄控制措施和未解決的差距；完成課程並不代表已獲得合規認證
- <strong>知識轉移</strong>: 指導其他開發人員的能力

### 持續學習與社群參與

#### 掌握最新資訊
- **Azure 更新**: 留意 Azure Developer CLI 版本資訊
- <strong>社群活動</strong>: 參與 Azure 和 AI 開發人員活動
- <strong>文件</strong>: 為社群文件和範例作出貢獻
- <strong>意見回饋循環</strong>: 就課程內容和 Azure 服務提供意見

#### 職涯發展
- <strong>專業人脈</strong>: 聯繫 Azure 和 AI 專家
- <strong>演講機會</strong>: 在會議或聚會上分享所學
- <strong>開放原始碼貢獻</strong>: 為 AZD 範本和工具作出貢獻
- <strong>指導</strong>: 引導其他開發人員踏上 AZD 學習之旅

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **📖 開始學習**: [第 1 章：基礎與快速入門](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進度追蹤**: 追蹤你在全面的 8 章學習系統中的進度
- **🤝 社群**: [Azure Discord](https://discord.gg/microsoft-azure) 以取得支援和參與討論

<strong>學習進度追蹤</strong>: 使用這份結構化指南，透過循序漸進的實踐學習，掌握 Azure Developer CLI，並取得可衡量的成果和專業發展效益。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->