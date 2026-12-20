# 學習指南－全面學習目標

<strong>學習路徑導覽</strong>
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **📖 開始學習**: [第 1 章：基礎與快速入門](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進度追蹤**: [課程完成度](../README.md#-course-completion--certification)

## 簡介

本全面學習指南提供有系統的學習目標、核心概念、練習及評估材料，協助你掌握 Azure Developer CLI (azd)。使用本指南追蹤進度，並確保已涵蓋所有必要主題。

## 學習目標

完成本學習指南後，你將能夠：
- 掌握 Azure Developer CLI 的所有基礎及進階概念
- 培養部署及管理 Azure 應用程式的實務技能
- 建立排解部署問題及最佳化部署的信心
- 了解適用於正式環境的部署實務及安全考量

## 學習成果

完成本學習指南的所有部分後，你將能夠：
- 使用 azd 設計、部署及管理完整的應用程式架構
- 實施全面的監視、安全及成本最佳化策略
- 獨立排解複雜的部署問題
- 建立自訂範本並為 azd 社群作出貢獻

## 八章學習架構

請將 [附有日期的範例驗證紀錄](../examples/VALIDATION.md) 與
本指南一併使用。其 12 月基準版本為 **azd 1.40.2**; Foundry 套件的
**最低版本 1.37.0** 並不表示這是最新版本。冒煙測試是對實際執行中的服務所作的簡單檢查，例如檢查其健康狀態回應。單是成功建置
並不能證明服務已成功部署或正常運作。
單是成功建置並不能證明服務已成功部署或正常運作。

請從 [本機應用程式學習路徑](../examples/README.md#recommended-learning-path).
開始。使用產生的輸入及 Microsoft Entra 身分識別驗證，不要使用已儲存的 API
金鑰或真實客戶資料。零售範本架構及外部專案在實作、套件網絡及部署方面
均有各自的限制；請根據已記錄的證據選擇練習，切勿假設每個範例都
可在不作修改的情況下直接執行。
可在不作修改的情況下直接執行。

### 第 1 章：基礎與快速入門 (第 1 週)
<strong>所需時間</strong>: 75–120 分鐘，包括首次部署 | <strong>難度</strong>: ⭐

#### 學習目標
- 了解 Azure Developer CLI 的核心概念及術語
- 在你的開發平台上成功安裝及設定 AZD
- 使用現有範本部署你的第一個應用程式
- 熟練使用 AZD 命令列介面

#### 須掌握的核心概念
- AZD 專案結構及組成部分 (azure.yaml、infra/、src/)
- 以範本為基礎的部署工作流程
- 環境設定基礎
- 資源群組及訂閱管理

#### 實務練習
1. <strong>驗證安裝</strong>: 安裝 AZD，並透過以下指令驗證 `azd version`
2. <strong>首次部署</strong>: 部署 [本機 Flask API](../../../examples/container-app/simple-flask-api) 並驗證其健康狀態及 CRUD 回應；不要使用已封存的待辦事項範本開始
3. <strong>環境設定</strong>: 設定你的首批環境變數
4. <strong>資源探索</strong>: 在 Azure 入口網站瀏覽已部署的資源
5. <strong>開發環境</strong>: 檢查 `azd version` 開發容器中的 [開發容器](../docs/chapter-01-foundation/dev-containers.md)；區分映像檔建置成功、建立後設定及互動式啟動
6. <strong>清理驗證</strong>: 檢視 `azd down` 所選環境的相關內容，並確認其資源已消失；不要自動清除或刪除重複使用的專案

#### 評估問題
- AZD 專案的核心組成部分有哪些？
- 如何從範本初始化新專案？
- 與 `azd up` 有何分別？ `azd deploy`?
- 如何使用 AZD 管理多個環境？

---

### 第 2 章：AI 優先開發 (第 2 週)
<strong>所需時間</strong>: 4–5 小時，包括工作坊 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 將 Microsoft Foundry 服務整合至 AZD 工作流程
- 使用正式推出的 `microsoft.foundry` 套件及 AZD 1.37.0 或更新版本進行託管代理程式開發
- 部署及設定 AI 應用程式
- 了解 RAG (檢索增強生成) 的實作模式
- 管理 AI 模型部署及擴展

#### 須掌握的核心概念
- Microsoft Foundry Models 服務整合及 API 管理
- AI Search 設定及向量索引
- 模型部署策略及容量規劃
- AI 應用程式監視及效能最佳化
- 本機 Agent Inspector 與雲端追蹤、原始碼部署及版本控制中的評估資產

#### 實務練習
1. <strong>免密碼聊天</strong>: 按照 [本機聊天 CLI](../../../examples/azure-openai-chat) 佈建專用資源，並驗證合成回應及對話記錄
2. **選做 RAG 專案**: 在為產生的文件建立索引之前，先檢視 [Search + OpenAI 部署計劃](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) ；其後端映像檔建置並不能證明整個應用程式已可運作
3. <strong>模型設定</strong>: 設定多個用途各異的 AI 模型
4. **AI 監視**: 為 AI 工作負載實施 Application Insights
5. <strong>正式推出的託管代理程式</strong>: 按照 [託管代理程式操作指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)；比較本機與雲端回應、檢視評估結果，並確認清理責任歸屬

#### 評估問題
- 如何在 AZD 範本中設定 Microsoft Foundry Models 服務？
- RAG 架構的主要組成部分有哪些？
- 如何管理 AI 模型容量及擴展？
- 哪些監視指標對 AI 應用程式十分重要？
- 包含哪些擴充功能 `microsoft.foundry`？為甚麼要另外安裝評估功能？
- 為甚麼本機代理程式測試仍會產生 Azure 模型費用？
- 重複使用現有 Foundry 專案時， `azd down` 會留下甚麼？
- 為甚麼本機聊天 CLI 能正常運作，並不能證明託管代理程式或 RAG 應用程式已部署？

---

### 第 3 章：設定與驗證 (第 3 週)
<strong>所需時間</strong>: 90–150 分鐘，包括整合練習 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 掌握環境設定及管理策略
- 實施安全的驗證模式及受控識別
- 使用適當的命名慣例整理資源
- 設定多環境部署 (dev、staging、prod)

#### 須掌握的核心概念
- 環境層級及設定優先次序
- 受控識別及服務主體驗證
- 整合 Key Vault 以管理秘密
- 環境專屬參數管理

#### 實務練習
1. <strong>多環境設定</strong>: 設定 dev、staging 及 prod 環境
2. <strong>安全設定</strong>: 實施受控識別驗證
3. <strong>秘密管理</strong>: 整合 Azure Key Vault 以處理敏感資料
4. <strong>參數管理</strong>: 建立環境專屬設定

#### 評估問題
- 如何使用 AZD 設定不同環境？
- 使用受控識別相比服務主體有甚麼好處？
- 如何安全地管理應用程式秘密？
- AZD 中的設定層級是甚麼？

---

### 第 4 章：基礎結構即程式碼與部署 (第 4–5 週)
<strong>所需時間</strong>: 閱讀需時 2–3 小時；部署另需預留時間 | <strong>難度</strong>: ⭐⭐⭐

#### 學習目標
- 建立及自訂 Bicep 基礎結構範本
- 實施進階部署模式及工作流程
- 了解資源佈建策略
- 設計可擴展的多服務架構

- 使用 Azure Container Apps 及 AZD 部署容器化應用程式


#### 須掌握的核心概念
- Bicep 範本結構及最佳實務
- 資源相依性及部署次序
- 參數檔案及範本模組化
- 自訂掛勾及部署自動化
- 容器應用程式部署模式 (快速入門、正式環境、微服務)

#### 實務練習
1. <strong>建立自訂範本</strong>: 建置多服務應用程式範本
2. **精通 Bicep**: 建立模組化、可重複使用的基礎結構元件
3. <strong>部署自動化</strong>: 實施部署前/及部署後掛勾
4. <strong>架構設計</strong>: 部署複雜的微服務架構
5. <strong>容器應用程式部署</strong>: 部署 [Simple Flask API](../../../examples/container-app/simple-flask-api) 及 [Microservices Architecture](../../../examples/container-app/microservices) 範例，並使用 AZD

#### 評估問題
- 如何為 AZD 建立自訂 Bicep 範本？
- 整理基礎結構程式碼的最佳實務有哪些？
- 如何處理範本中的資源相依性？
- 哪些部署模式支援零停機更新？

---

### 第 5 章：多代理程式 AI 解決方案 (第 6–7 週)
<strong>所需時間</strong>: 2–3 小時 | <strong>難度</strong>: ⭐⭐⭐⭐

#### 學習目標
- 設計及實作多代理程式 AI 架構
- 協調代理程式之間的協作及通訊
- 識別正式環境所需的實作及監視工作
- 了解代理程式專業分工及工作流程模式
- 將容器化微服務整合至多代理程式解決方案

#### 須掌握的核心概念
- 多代理程式架構模式及設計原則
- 代理程式通訊協定及資料流
- AI 代理程式的負載平衡及擴展策略
- 多代理程式系統的正式環境監視
- 容器化環境中的服務間通訊

#### 實務練習
1. <strong>零售架構檢視</strong>: 分析零售藍圖，並識別部署前必須實作的應用程式元件
2. <strong>代理程式設計</strong>: 將 Customer 及 Inventory 代理程式行為列為實作工作；零售容器並不包含代理程式程式碼
3. <strong>架構擴展</strong>: 擬定負載平衡及容錯移轉測試，不要假設相關測試已提供
4. <strong>正式環境監視</strong>: 訂定監視及警示要求；佈建 Application Insights 並不會自動為應用程式加入監測功能
5. <strong>微服務整合</strong>: 擴展 [Microservices Architecture](../../../examples/container-app/microservices) 範例以支援代理程式工作流程
6. <strong>選做模型冒煙測試</strong>: 檢視零售項目的 [合成推論檢查工具](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) 但須先另行獲准佈建；必須完成全部四項部署，而模型推論並非代理程式端對端測試

#### 評估問題
- 如何設計有效的多代理程式通訊模式？
- 擴展 AI 代理程式工作負載時有哪些重要考量？
- 如何監視及偵錯多代理程式 AI 系統？
- 哪些正式環境模式可確保 AI 代理程式的可靠性？

---

### 第 6 章：部署前驗證與規劃 (第 8 週)
<strong>所需時間</strong>: 閱讀需時 2–4 小時；改編實驗室練習另需預留時間 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 進行全面的容量規劃及資源驗證
- 選擇最具成本效益的 Azure SKU
- 實施自動化部署前檢查及驗證
- 運用成本最佳化策略規劃部署

#### 須掌握的核心概念
- Azure 資源配額及容量限制
- SKU 選擇準則及成本最佳化
- 自動化驗證指令碼及測試
- 部署規劃及風險評估

#### 實務練習
1. <strong>容量分析</strong>: 分析應用程式的資源需求
2. **SKU 最佳化**: 比較並選擇具成本效益的服務層級
3. <strong>驗證自動化</strong>: 實施部署前檢查指令碼
4. <strong>成本規劃</strong>: 制定部署成本估算及預算

#### 評估問題
- 如何在部署前驗證 Azure 容量？
- 哪些因素會影響 SKU 選擇？
- 如何自動執行部署前驗證？
- 哪些策略有助最佳化部署成本？
- 為甚麼 ARM 驗證及可用模型配額均通過，但服務仍會拒絕佈建？
- Azure 回報的是帳戶層級佈建限制而非容量不足時，你應如何處理？

---

### 第 7 章：疑難排解與偵錯 (第 9 週)
<strong>所需時間</strong>: 1–1.5 小時 | <strong>難度</strong>: ⭐⭐

#### 學習目標
- 為 AZD 部署制定有系統的偵錯方法
- 解決常見的部署及設定問題
- 偵錯 AI 特定問題及效能問題
- 實施監視及警示，以主動偵測問題

#### 須掌握的核心概念
- 診斷技術及記錄策略
- 常見故障模式及解決方法
- 效能監視及最佳化
- 事件回應及復原程序

#### 實務練習
1. <strong>診斷技能</strong>: 練習排解刻意設定錯誤的部署
2. <strong>記錄分析</strong>: 有效使用 Azure Monitor 及 Application Insights
3. <strong>效能調校</strong>: 最佳化效能欠佳的應用程式
4. <strong>復原程序</strong>: 實施備份及災難復原
5. <strong>安全處理失敗</strong>: 遮蔽私人診斷資料；如遇服務端佈建限制，應停止操作並聯絡 Azure 支援，不要更改身分識別、區域或 API 以規避限制

#### 評估問題
- 最常見的 AZD 部署失敗有哪些？
- 如何偵錯驗證及權限問題？
- 哪些監視策略有助預防正式環境問題？
- 如何最佳化 Azure 中的應用程式效能？

---

### 第 8 章：正式環境與企業模式 (第 10–11 週)
<strong>所需時間</strong>: 2–3 小時 | <strong>難度</strong>: ⭐⭐⭐⭐

#### 學習目標
- 實施企業級部署策略
- 設計安全模式及合規架構
- 建立監視、管治及成本管理機制
- 建立可擴展的 CI/CD 管線，並整合 AZD
- 將最佳實務應用於正式環境的容器應用程式部署 (安全、監視、成本、CI/CD)

#### 須掌握的核心概念
- 企業安全及合規要求
- 管治架構及原則實施
- 進階監視及成本管理
- CI/CD 整合及自動化部署管線
- 適用於容器化工作負載的藍綠部署及金絲雀部署策略

#### 實務練習
1. <strong>企業安全</strong>: 實施全面的安全模式
2. <strong>管治架構</strong>: 設定 Azure Policy 及資源管理
3. <strong>進階監視</strong>: 建立儀表板及自動化警示
4. **CI/CD 整合**: 建置自動化部署管線
5. <strong>正式環境容器應用程式</strong>: 為以下項目套用安全性、監控及成本最佳化： [微服務架構](../../../examples/container-app/microservices) 範例

#### 評估問題
- 如何在 AZD 部署中實施企業級安全性？
- 哪些治理模式可確保合規及成本控制？
- 如何為正式環境系統設計可擴展的監控？
- 哪些 CI/CD 模式最適合 AZD 工作流程？

#### 學習目標
- 了解 Azure Developer CLI 的基礎知識及核心概念
- 在開發環境中成功安裝及設定 azd
- 使用現有範本完成首次部署
- 瀏覽 azd 專案結構並了解主要元件

#### 必須掌握的核心概念
- 範本、環境及服務
- azure.yaml 設定結構
- 基本 azd 命令 (init、up、down、deploy)
- 基礎架構即程式碼原則
- Azure 驗證及授權

#### 實作練習

**練習 1.1：安裝及設定**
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

#### 自我評估問題
1. azd 架構的三個核心概念是甚麼？
2. azure.yaml 檔案的用途是甚麼？
3. 環境如何協助管理不同的部署目標？
4. azd 可使用哪些驗證方法？
5. 首次執行 `azd up` 時會發生甚麼事？

---

## 進度追蹤及評估框架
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
2. 甚麼是部署掛鉤？應在甚麼情況下使用？
3. 如何為不同環境設定不同 SKU？
4. 不同驗證方法會帶來哪些安全影響？
5. 如何管理秘密及敏感設定資料？

### 模組 3：部署及佈建 (第 4 週)

#### 學習目標
- 掌握部署工作流程及最佳做法
- 了解使用 Bicep 範本的基礎架構即程式碼
- 實施複雜的多服務架構
- 最佳化部署效能及可靠性

#### 必須掌握的核心概念
- Bicep 範本結構及模組
- 資源相依關係及排序
- 部署策略 (藍綠部署、滾動更新)
- 多區域部署
- 資料庫遷移及資料管理

#### 實作練習

**練習 3.1：自訂基礎架構**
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
2. 如何在 azd 部署中處理資料庫遷移？
3. 有哪些實現零停機部署的策略？
4. 如何管理服務之間的相依關係？
5. 多區域部署有哪些注意事項？

### 模組 4：部署前驗證 (第 5 週)

#### 學習目標
- 實施全面的部署前檢查
- 掌握容量規劃及資源驗證
- 了解 SKU 選擇及成本最佳化
- 建置自動化驗證管道

#### 必須掌握的核心概念
- Azure 資源配額及限制
- SKU 選擇準則及成本影響
- 自動化驗證指令碼及工具
- 容量規劃方法
- 效能測試及最佳化

#### 實作練習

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
3. 部署前檢查系統有哪些主要元件？
4. 如何估算及控制部署成本？
5. 容量規劃需要哪些監控？

### 模組 5：疑難排解及偵錯 (第 6 週)

#### 學習目標
- 掌握系統化疑難排解方法
- 培養偵錯複雜部署問題的專業能力
- 實施全面的監控及警示
- 建立事件回應及復原程序

#### 必須掌握的核心概念
- 常見部署失敗模式
- 記錄分析及關聯技巧
- 效能監控及最佳化
- 安全事件偵測及回應
- 災難復原及業務持續性

#### 實作練習

**練習 5.1：疑難排解情境**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**練習 5.2：實施監控**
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
1. 疑難排解 azd 部署的系統化方法是甚麼？
2. 如何關聯多個服務及資源的記錄？
3. 哪些監控指標對及早發現問題最為關鍵？
4. 如何實施有效的災難復原程序？
5. 事件回應計劃有哪些主要元件？

### 模組 6：進階主題及最佳做法 (第 7 至 8 週)

#### 學習目標
- 實施企業級部署模式
- 掌握 CI/CD 整合及自動化
- 開發自訂範本並為社群作出貢獻
- 了解進階安全性及合規要求

#### 必須掌握的核心概念
- CI/CD 管道整合模式
- 自訂範本開發及分發
- 企業治理及合規
- 進階網絡及安全性設定
- 效能最佳化及成本管理

#### 實作練習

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

**練習 6.3：企業級實施**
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
2. 開發自訂範本時有哪些主要注意事項？
3. 如何在 azd 部署中實施治理及合規？
4. 企業級部署有哪些最佳做法？
5. 如何有效地為 azd 社群作出貢獻？

## 實作專案

### 專案 1：個人作品集網站
<strong>難度</strong>: 初級  
<strong>所需時間</strong>: 1 至 2 週

使用以下項目建置並部署個人作品集網站：
- 在 Azure Storage 上託管靜態網站
- 自訂網域設定
- 整合 CDN 以提升全球效能
- 自動化部署管道

<strong>交付成果</strong>:
- 已部署至 Azure 的可運作網站
- 用於部署作品集的自訂 azd 範本
- 部署流程文件
- 成本分析及最佳化建議

### 專案 2：任務管理應用程式
<strong>難度</strong>: 中級  
<strong>所需時間</strong>: 2 至 3 週

建立全端任務管理應用程式，包含：
- 部署至 App Service 的 React 前端
- 具備驗證功能的 Node.js API 後端
- 具備遷移功能的 PostgreSQL 資料庫
- Application Insights 監控

<strong>交付成果</strong>:
- 具備使用者驗證功能的完整應用程式
- 資料庫結構描述及遷移指令碼
- 監控儀表板及警示規則
- 多環境部署設定

### 專案 3：微服務電子商務平台
<strong>難度</strong>: 高級  
<strong>所需時間</strong>: 4 至 6 週

設計及實施以微服務為基礎的電子商務平台：
- 多個 API 服務 (目錄、訂單、付款、使用者)
- 整合 Service Bus 訊息佇列
- 使用 Redis 快取提升效能
- 全面的記錄及監控

<strong>參考範例</strong>: 請參閱 [微服務架構](../../../examples/container-app/microservices) 以了解雙服務學習範例及部署指南。佇列、持續性、驗證、付款處理及正式環境強化，均屬於獨立的專案工作。

<strong>交付成果</strong>:
- 完整的微服務架構
- 服務間通訊模式
- 效能測試及最佳化
- 符合正式環境要求的安全性實施

## 評估及認證

### 知識測驗

請在每個模組完成後進行以下評估：

**模組 1 評估**: 基本概念及安裝
- 核心概念選擇題
- 實際安裝及設定任務
- 簡單部署練習

**模組 2 評估**: 設定及環境
- 環境管理情境
- 設定疑難排解練習
- 安全性設定實施

**模組 3 評估**: 部署及佈建
- 基礎架構設計挑戰
- 多服務部署情境
- 效能最佳化練習

**模組 4 評估**: 部署前驗證
- 容量規劃個案研究
- 成本最佳化情境
- 驗證管道實施

**模組 5 評估**: 疑難排解及偵錯
- 問題診斷練習
- 監控實施任務
- 事件回應模擬

**模組 6 評估**: 進階主題
- CI/CD 管道設計
- 自訂範本開發
- 企業架構情境

### 期末綜合專案

設計並實施完整方案，以展示您對所有概念的掌握：

<strong>要求</strong>:
- 多層應用程式架構
- 多個部署環境
- 全面的監控及警示
- 安全性及合規實施
- 成本最佳化及效能調校
- 完整的文件及操作手冊

<strong>評核準則</strong>:
- 技術實施質素
- 文件完整程度
- 對安全性及最佳做法的遵循程度
- 效能及成本最佳化
- 疑難排解及監控成效

## 學習資源及參考資料

### 官方文件
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep 文件](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)

### 社群資源
- [AZD 範本庫](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub 組織](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub 儲存庫](https://github.com/Azure/azure-dev)

### 練習環境
- [Azure 免費帳戶](https://azure.microsoft.com/free/)
- [Azure DevOps 免費層級](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### 其他工具
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools 擴充套件組](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## 學習時間表建議

### 全日制學習 (8 週)
- **第 1 至 2 週**: 模組 1 至 2 (入門、設定)
- **第 3 至 4 週**: 模組 3 至 4 (部署、部署前準備)
- **第 5 至 6 週**: 模組 5 至 6 (疑難排解、進階主題)
- **第 7 至 8 週**: 實作專案及期末評估

### 兼讀制學習 (16 週)
- **第 1 至 4 週**: 模組 1 (入門)
- **第 5 至 7 週**: 模組 2 (設定及環境)
- **第 8 至 10 週**: 模組 3 (部署及佈建)
- **第 11 至 12 週**: 模組 4 (部署前驗證)
- **第 13 至 14 週**: 模組 5 (疑難排解及偵錯)
- **第 15 至 16 週**: 模組 6 (進階主題及評估)

---

## 進度追蹤及評估框架

### 章節完成檢查清單

透過以下可衡量的成果追蹤各章節的學習進度：

#### 📚 第 1 章：基礎知識及快速入門
- [ ] <strong>完成安裝</strong>: 已在您的平台安裝並驗證 AZD
- [ ] <strong>首次部署</strong>: 成功部署 todo-nodejs-mongo 範本
- [ ] <strong>環境設定</strong>: 已設定首批環境變數
- [ ] <strong>資源瀏覽</strong>: 已在 Azure 入口網站探索已部署的資源
- [ ] <strong>命令掌握</strong>: 熟悉基本 AZD 命令

#### 🤖 第 2 章：AI 優先開發  
- [ ] **AI 範本部署**: 成功部署 azure-search-openai-demo
- [ ] **RAG 實作**: 已設定文件索引及擷取
- [ ] <strong>模型設定</strong>: 已設定多個用途各異的 AI 模型
- [ ] **AI 監控**: 已為 AI 工作負載實施 Application Insights
- [ ] <strong>效能最佳化</strong>: 已調校 AI 應用程式效能

#### ⚙️ 第 3 章：設定及驗證
- [ ] <strong>多環境設定</strong>: 已設定 dev、staging 及 prod 環境
- [ ] <strong>安全性實施</strong>: 已設定受管理識別驗證
- [ ] <strong>秘密管理</strong>: 已整合 Azure Key Vault 以處理敏感資料
- [ ] <strong>參數管理</strong>: 已建立環境專屬設定
- [ ] <strong>掌握驗證</strong>: 已實施安全存取模式

#### 🏗️ 第 4 章：基礎架構即程式碼及部署
- [ ] <strong>自訂範本建立</strong>: 已建置多服務應用程式範本
- [ ] **掌握 Bicep**: 已建立模組化、可重用的基礎架構元件
- [ ] <strong>部署自動化</strong>: 已實施部署前/部署後掛鉤
- [ ] <strong>架構設計</strong>: 已部署複雜的微服務架構
- [ ] <strong>範本最佳化</strong>: 已針對效能及成本最佳化範本

#### 🎯 第 5 章：多代理程式 AI 方案
- [ ] <strong>零售架構檢視</strong>: 已識別缺少的應用程式元件，並規劃其實施及驗證
- [ ] <strong>代理程式自訂</strong>: 已修改 Customer 及 Inventory 代理程式的行為
- [ ] <strong>架構擴展</strong>: 已實施負載平衡及自動調整
- [ ] <strong>正式環境監控</strong>: 已設定全面的監控及警示
- [ ] <strong>效能調校</strong>: 已最佳化多代理程式系統效能

#### 🔍 第 6 章：部署前驗證及規劃
- [ ] <strong>容量分析</strong>: 分析應用程式的資源需求
- [ ] **SKU 最佳化**: 選擇具成本效益的服務層級
- [ ] <strong>驗證自動化</strong>: 實作部署前檢查指令碼
- [ ] <strong>成本規劃</strong>: 制定部署成本估算及預算
- [ ] <strong>風險評估</strong>: 識別並降低部署風險

#### 🚨 第 7 章：疑難排解與除錯
- [ ] <strong>診斷技能</strong>: 成功為刻意設置故障的部署進行除錯
- [ ] <strong>記錄分析</strong>: 有效使用 Azure Monitor 和 Application Insights
- [ ] <strong>效能調校</strong>: 最佳化效能緩慢的應用程式
- [ ] <strong>復原程序</strong>: 實作備份和災難復原
- [ ] <strong>監察設定</strong>: 建立主動監察和警示

#### 🏢 第 8 章：生產環境與企業模式
- [ ] <strong>企業安全性</strong>: 實作全面的安全模式
- [ ] <strong>管治架構</strong>: 設定 Azure Policy 和資源管理
- [ ] <strong>進階監察</strong>: 建立儀表板和自動化警示
- [ ] **CI/CD 整合**: 建立自動化部署管道
- [ ] <strong>合規性實作</strong>: 符合企業合規要求

### 學習時間表與里程碑

#### 第 1 至 2 週：奠定基礎
- <strong>里程碑</strong>: 使用 AZD 部署首個 AI 應用程式
- <strong>驗證</strong>: 可透過公開 URL 存取的正常運作應用程式
- <strong>技能</strong>: 基本 AZD 工作流程和 AI 服務整合

#### 第 3 至 4 週：精通設定
- <strong>里程碑</strong>: 使用安全驗證進行多環境部署
- <strong>驗證</strong>: 同一個應用程式部署至開發環境/預備環境/正式環境
- <strong>技能</strong>: 環境管理和安全性實作

#### 第 5 至 6 週：基礎架構專業知識
- <strong>里程碑</strong>: 適用於複雜多服務應用程式的自訂範本
- <strong>驗證</strong>: 由另一位團隊成員部署可重用範本
- <strong>技能</strong>: 精通 Bicep 和基礎架構自動化

#### 第 7 至 8 週：進階 AI 實作
- <strong>里程碑</strong>: 可供生產環境使用的多代理程式 AI 解決方案
- <strong>驗證</strong>: 可在監察下承受真實負載的系統
- <strong>技能</strong>: 多代理程式協調和效能最佳化

#### 第 9 至 10 週：做好投入生產環境的準備
- <strong>里程碑</strong>: 符合全面合規要求的企業級部署
- <strong>驗證</strong>: 通過安全性審查和成本最佳化稽核
- <strong>技能</strong>: 管治、監察及 CI/CD 整合

### 評估與認證

#### 知識驗證方法
1. <strong>實際部署</strong>: 為每一章建立可運作的應用程式
2. <strong>程式碼審查</strong>: 評估範本和設定的質素
3. <strong>解決問題</strong>: 疑難排解情境及解決方案
4. <strong>同儕教學</strong>: 向其他學員講解概念
5. <strong>社群貢獻</strong>: 分享範本或改進建議

#### 專業發展成果
- <strong>作品集專案</strong>: 學習部署和架構練習；要做好投入生產環境的準備，仍須另行實作和審查
- <strong>技術技能</strong>: 掌握業界標準的 AZD 和 AI 部署專業知識
- <strong>解決問題的能力</strong>: 獨立進行疑難排解和最佳化
- <strong>社群認可</strong>: 積極參與 Azure 開發人員社群
- <strong>職涯發展</strong>: 可直接應用於雲端和 AI 職位的技能

#### 成功指標
- <strong>部署成功率</strong>: >95% 的部署成功
- <strong>疑難排解時間</strong>: <常見問題可在 30 分鐘內解決
- <strong>效能最佳化</strong>: 成本和效能有可展示的改善
- <strong>安全性審查</strong>: 根據所屬機構的要求，記錄控制措施和仍存在的差距；完成課程並不代表已獲合規認證
- <strong>知識傳授</strong>: 指導其他開發人員的能力

### 持續學習與社群參與

#### 緊貼最新資訊
- **Azure 更新**: 留意 Azure Developer CLI 發行說明
- <strong>社群活動</strong>: 參與 Azure 和 AI 開發人員活動
- <strong>文件</strong>: 為社群文件和範例作出貢獻
- <strong>意見回饋循環</strong>: 就課程內容和 Azure 服務提供意見

#### 職涯發展
- <strong>專業人脈</strong>: 聯繫 Azure 和 AI 專家
- <strong>演講機會</strong>: 在會議或聚會上分享所學
- <strong>開源貢獻</strong>: 為 AZD 範本和工具作出貢獻
- <strong>指導</strong>: 指導其他開發人員學習 AZD

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **📖 開始學習**: [第 1 章：基礎知識與快速入門](../README.md#-chapter-1-foundation--quick-start)
- **🎯 進度追蹤**: 追蹤你在這個全面的 8 章學習系統中的進度
- **🤝 社群**: [Azure Discord](https://discord.gg/microsoft-azure) 以獲取支援和參與討論

<strong>學習進度追蹤</strong>: 使用這份結構化指南，透過循序漸進、注重實踐的學習，掌握 Azure Developer CLI，並取得可衡量的成果和專業發展裨益。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->