# 使用 AZD 的生產環境 AI 工作負載最佳實踐

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 8 章 - 生產環境及企業模式
- **⬅上一章**: [第 7 章：疑難排解](../chapter-07-troubleshooting/debugging.md)
- **⬅相關內容**: [AI 工作坊實驗室](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 完成課程**: [AZD 初學者指南](../../README.md)

## 概覽

本指南說明如何使用 Azure Developer CLI (AZD)設計生產環境 AI 的模式。這是一份設計參考，並非可部署的應用程式或生產環境認證。

**範例範圍:** 除非明確說明為完整範例，否則 Bicep 片段假設參數及所參照的資源已在外層範本中定義。片段未包含主機映像/方案、身分識別、角色指派、DNS、輸出及其他必要整合。YAML 服務路徑及 hook/測試指令碼只是示意檔案，需自行建立於 <strong>你自己的應用程式中</strong>; 課程不會提供這些檔案。請以可正常運作的 AZD 範例為基礎，編譯完整的基礎結構，並在隔離環境中測試後才用於生產環境。

## 涵蓋的主要挑戰

常見的生產環境考量包括多服務部署、身分識別及密碼管理、擴展、成本控制和監控。本指南並未聲稱這些問題出現的比率經過測量。

## 生產環境 AI 架構模式

### 模式 1：AI 微服務架構

<strong>適用情況</strong>: 具備多種功能的複雜 AI 應用程式

```mermaid
graph TD
    Frontend[Web Frontend] --- Gateway[API Gateway] --- LB[Load Balancer]
    Gateway --> Chat[Chat Service]
    Gateway --> Image[Image Service]
    Gateway --> Text[Text Service]
    Chat --> OpenAI[Microsoft Foundry Models]
    Image --> Vision[Computer Vision]
    Text --> DocIntel[Document Intelligence]
```

**AZD 實作**:

```yaml
# azure.yaml
name: enterprise-ai-platform
services:
  web:
    project: ./web
    host: staticwebapp
  api-gateway:
    project: ./api-gateway
    host: containerapp
  chat-service:
    project: ./services/chat
    host: containerapp
  vision-service:
    project: ./services/vision
    host: containerapp
  text-service:
    project: ./services/text
    host: containerapp
```

### 模式 2：事件驅動式 AI 處理

<strong>適用情況</strong>: 批次處理、文件分析、非同步工作流程

```bicep
// Event Hub for AI processing pipeline
resource eventHub 'Microsoft.EventHub/namespaces@2024-01-01' = {
  name: eventHubNamespaceName
  location: location
  sku: {
    name: 'Standard'
    tier: 'Standard'
    capacity: 1
  }
}

// Service Bus for reliable message processing
resource serviceBus 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
  name: serviceBusNamespaceName
  location: location
  sku: {
    name: 'Premium'
    tier: 'Premium'
    capacity: 1
  }
}

// Function App for processing
resource functionApp 'Microsoft.Web/sites@2023-01-01' = {
  name: functionAppName
  location: location
  kind: 'functionapp,linux'
  properties: {
    siteConfig: {
      appSettings: [
        {
          name: 'FUNCTIONS_EXTENSION_VERSION'
          value: '~4'
        }
        {
          name: 'AZURE_OPENAI_ENDPOINT'
          value: '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=openai-endpoint)'
        }
      ]
    }
  }
}
```

這只會建立命名空間片段，不會建立中樞、佇列、訂閱項目或 Function 觸發程序。可執行的 Function 亦需要主機方案、執行階段/儲存體設定、已連接的身分識別、RBAC 及網絡存取權。Key Vault 參考項目需要具備讀取密碼的權限；端點 URL 本身並非認證資料。

## 了解 AI 代理程式的健康狀況

傳統網頁應用程式出問題時，症狀通常很熟悉：頁面無法載入、API 傳回錯誤，或部署失敗。AI 驅動的應用程式也可能出現這些問題，但亦可能以較難察覺的方式失常，且不會產生明顯的錯誤訊息。

本節會協助你建立監控 AI 工作負載的思維模式，讓你知道在情況不對勁時應該從何處着手。

### 代理程式健康狀況與傳統應用程式健康狀況的分別

傳統應用程式也可能出現不易察覺的正確性問題。AI 代理程式除了常見的可用性及正確性考量外，其回應品質亦具有非確定性。可將代理程式健康狀況分為兩個層面：

| 層面 | 監察項目 | 查看位置 |
|-------|--------------|---------------|
| <strong>基礎結構健康狀況</strong> | 服務是否正在執行？資源是否已佈建？端點是否可連線？ | `azd monitor`、Azure Portal 資源健康狀況、容器/應用程式日誌 |
| <strong>行為健康狀況</strong> | 代理程式的回應是否準確？回應是否及時？模型呼叫是否正確？ | Application Insights 追蹤、模型呼叫延遲指標、回應品質日誌 |

基礎結構健康狀況很熟悉——任何 azd 應用程式都是如此。行為健康狀況則是 AI 工作負載帶來的新層面。

### AI 應用程式未如預期運作時的檢查位置

如果 AI 應用程式未能產生預期結果，可參考以下概念性檢查清單：

1. **先檢查基本項目.** 應用程式是否正在執行？能否連接其相依項目？請像檢查任何應用程式一樣，查看 `azd monitor` 及資源健康狀況。
2. **檢查模型連線.** 應用程式是否成功呼叫 AI 模型？模型呼叫失敗或逾時是 AI 應用程式問題最常見的成因，並會顯示在應用程式日誌中。
3. **安全地檢查輸入及接地資料.** 錯誤答案可能源於檢索、指示、模型限制或工具執行。請使用受存取控制且已遮蓋敏感資料的診斷資料；切勿在生產環境中啟用不加區分的提示/及回應記錄。
4. **檢視回應延遲.** AI 模型呼叫比一般 API 呼叫慢。如果應用程式反應遲緩，請檢查模型回應時間是否增加——這可能表示受到節流、容量受限或區域網絡擠塞。
5. **留意成本訊號.** Token 使用量或 API 呼叫次數意外飆升，可能表示出現迴圈、提示設定錯誤或重試過多。

你無須立即精通可觀測性工具。重點是 AI 應用程式多了一個需要監控的行為層面，而 azd 內置的監控功能 (`azd monitor`) 可讓你開始調查這兩個層面。

---

## 安全性最佳實踐

### 1. 零信任安全模型

<strong>實作策略</strong>:
- 服務之間未經驗證不得通訊
- 所有 API 呼叫均使用受控身分識別
- 透過私人端點隔離網絡
- 採用最低權限存取控制

```bicep
// Managed Identity for each service
resource chatServiceIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'chat-service-identity'
  location: location
}

// Role assignments with minimal permissions
resource openAIUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, chatServiceIdentity.id, '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: chatServiceIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 2. 安全管理密碼

**Key Vault 整合模式**:

```bicep
// Key Vault with proper access policies
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    sku: {
      family: 'A'
      name: 'standard' // Premium is needed for HSM-backed keys, not ordinary secrets
    }
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    enablePurgeProtection: true    // Prevent accidental deletion
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Optional legacy key-auth alternative; omit when using Entra ID.
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
    attributes: {
      enabled: true
    }
  }
}
```

指派執行階段身分識別 `Key Vault Secrets User` 至適當的範圍並連接至主機； `enableRbacAuthorization` 本身不會授予任何存取權。建議使用 OpenAI 受控身分識別驗證，並採用 `disableLocalAuth: true`。只有刻意啟用金鑰的帳戶才需要選用的金鑰密碼，而佈建主體亦需要具備寫入密碼的權限。

### 3. 網絡安全性

<strong>私人端點設定</strong>:

```bicep
// Virtual Network for AI services
resource virtualNetwork 'Microsoft.Network/virtualNetworks@2023-04-01' = {
  name: vnetName
  location: location
  properties: {
    addressSpace: {
      addressPrefixes: ['10.0.0.0/16']
    }
    subnets: [
      {
        name: 'ai-services-subnet'
        properties: {
          addressPrefix: '10.0.1.0/24'
          privateEndpointNetworkPolicies: 'Disabled'
        }
      }
      {
        name: 'app-services-subnet'
        properties: {
          addressPrefix: '10.0.2.0/24'
          delegations: [
            {
              name: 'Microsoft.Web/serverFarms'
              properties: {
                serviceName: 'Microsoft.Web/serverFarms'
              }
            }
          ]
        }
      }
    ]
  }
}

// Private endpoints for all AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

私人端點亦需要私人 DNS 區域群組/虛擬網絡連結及應用程式虛擬網絡整合。這些設定不會自動封鎖公用存取：驗證私人連線及部署存取權後，請明確停用 AI 帳戶的公用網絡存取。

## 效能及擴展

### 1. 自動調整策略

**Container Apps 自動調整**:

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'http'
      }
    }
    template: {
      scale: {
        minReplicas: 2  // Always have 2 instances minimum
        maxReplicas: 50 // Scale up to 50 for high load
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '20'  // Scale when >20 concurrent requests
              }
            }
          }
          {
            name: 'cpu-scaling'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'  // Scale when CPU >70%
              }
            }
          }
        ]
      }
    }
  }
}
```

### 2. 快取策略

**AI 回應的 Redis 快取**:

```bicep
// Legacy Azure Cache for Redis example (not recommended for new deployments)
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Premium'
      family: 'P'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
    redisConfiguration: {
      'maxmemory-policy': 'allkeys-lru'
    }
    // Sharding distributes data; replication/failover provides availability.
    shardCount: 2
  }
}

// Cache configuration in application
var cacheConnectionString = '${redisCache.properties.hostName}:6380,password=${redisCache.listKeys().primaryKey},ssl=True,abortConnect=False'
```

Azure Cache for Redis Basic/Standard/Premium 正逐步 [淘汰](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)。新設計應使用 Azure Managed Redis 及其文件列明的 SKU、身分識別和 TLS 設定，而不要將這項舊版資源照搬至新的生產系統。連接字串一行只是無效的佔位內容，並非認證資料。快取金鑰應按授權、模型/指示及檢索版本劃分，並設定到期時間；只按查詢共用快取可能會洩露其他使用者的資料。

### 3. 負載平衡及流量管理

**配備 WAF 的 Application Gateway**:

```bicep
// Application Gateway with Web Application Firewall
resource applicationGateway 'Microsoft.Network/applicationGateways@2023-04-01' = {
  name: appGatewayName
  location: location
  properties: {
    sku: {
      name: 'WAF_v2'
      tier: 'WAF_v2'
      capacity: 2
    }
    webApplicationFirewallConfiguration: {
      enabled: true
      firewallMode: 'Prevention'
      ruleSetType: 'OWASP'
      ruleSetVersion: '3.2'
    }
    // Backend pools for AI services
    backendAddressPools: [
      {
        name: 'ai-services-pool'
        properties: {
          backendAddresses: [
            {
              fqdn: '${containerApp.properties.configuration.ingress.fqdn}'
            }
          ]
        }
      }
    ]
  }
}
```

這是部分閘道資源：實際部署亦需要閘道子網路/IP 設定、前端 IP 和連接埠、TLS 接聽程式/憑證、後端 HTTP 設定/探查、路由規則及優先次序，以及經審核的 WAF 原則。TLS 主機名稱/SNI 及驗證必須與 Container App 後端相符。

## 💰 成本最佳化

### 1. 資源調整至合適規格

<strong>按環境設定</strong>:

這些名稱是 <strong>示意用的自訂範本輸入項</strong>, 並非 AZD 自動設定。請先將每項輸入對應至 `infra/main.parameters.json`/Bicep 及主機設定。例如，RAG 範例使用 `AZURE_SEARCH_SERVICE_SKU` 及 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`，而非以下通用名稱。請在實際資源中為 Container Apps 記憶體設定受支援的單位，例如 `1Gi` 。使用 `azd up` 或 `azd provision`; `azd deploy` 本身不會套用 Bicep 變更。

```bash
# Development environment
azd env new development
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set CONTAINER_CPU 0.5
azd env set CONTAINER_MEMORY 1.0

# Production environment  
azd env new production
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 100
azd env set AZURE_SEARCH_SKU "standard"
azd env set CONTAINER_CPU 2.0
azd env set CONTAINER_MEMORY 4.0
```

### 2. 成本監控及預算

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Cost management and budgets
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 2000  // In the billing currency, not necessarily USD
    category: 'Cost'
    notifications: {
      warning: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'finance@company.com'
          'engineering@company.com'
        ]
        contactRoles: [
          'Owner'
          'Contributor'
        ]
      }
      critical: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 95
        contactEmails: [
          'cto@company.com'
        ]
      }
    }
  }
}
```

請替換範例收件者並檢查範圍/權限。預算警示使用延遲的帳單資料，並不會強制執行支出上限。

### 3. Token 使用量最佳化

**OpenAI 成本管理**:

這只是在 UI 預覽中使用的字元數估算方法， <strong>並非</strong> 模型 Token 限制驗證器。生產環境程式碼必須使用適用於所部署模型的 tokenizer，並將系統指示、工具結構描述、對話記錄及輸出預算計算在內。若使用者訊息過長，應予以拒絕，而非靜默截斷。

```typescript
// Application-level token optimization
class TokenOptimizer {
  private readonly maxTokens = 4000;
  private readonly reserveTokens = 500;
  
  optimizePrompt(userInput: string, context: string): string {
    const availableTokens = this.maxTokens - this.reserveTokens;
    if (this.estimateTokens(userInput) + 8 >= availableTokens) {
      throw new Error("User input exceeds the illustrative prompt budget");
    }
    const estimatedTokens = this.estimateTokens(userInput + context) + 8;
    
    if (estimatedTokens > availableTokens) {
      // Truncate context, not user input
      context = this.truncateContext(context, Math.max(0, availableTokens - this.estimateTokens(userInput) - 8));
    }
    
    return `${context}\n\nUser: ${userInput}`;
  }
  
  private estimateTokens(text: string): number {
    // Rough estimation: 1 token ≈ 4 characters
    return Math.ceil(text.length / 4);
  }

  private truncateContext(text: string, estimatedBudget: number): string {
    return text.slice(0, Math.max(0, estimatedBudget) * 4);
  }
}
```

## 監控及可觀測性

### 1. 全面的 Application Insights

```bicep
// Application Insights with advanced features
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
    SamplingPercentage: 100  // Ingestion setting; review cost and SDK sampling separately
    DisableIpMasking: false  // Retain IP masking
  }
}

// Custom metrics for AI operations
resource aiMetricAlerts 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: 'ai-high-error-rate'
  location: 'global'
  properties: {
    description: 'Alert when failed request count exceeds 10 in five minutes'
    severity: 2
    enabled: true
    scopes: [
      applicationInsights.id
    ]
    evaluationFrequency: 'PT1M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'high-error-rate'
          metricName: 'requests/failed'
          operator: 'GreaterThan'
          threshold: 10
          timeAggregation: 'Count'
        }
      ]
    }
  }
}
```

### 2. AI 專屬監控

**AI 指標的自訂儀表板**:

```json
{
  "dashboard": {
    "name": "AI Application Monitoring",
    "tiles": [
      {
        "name": "OpenAI Request Volume",
        "query": "dependencies | where target contains 'openai' | summarize count() by bin(timestamp, 5m)"
      },
      {
        "name": "AI Response Latency",
        "query": "dependencies | where target contains 'openai' | summarize avg(duration) by bin(timestamp, 5m)"
      },
      {
        "name": "Token Usage",
        "query": "customMetrics | where name == 'openai_tokens_used' | summarize sum(value) by bin(timestamp, 1h)"
      },
      {
        "name": "Cost per Hour",
        "query": "customMetrics | where name == 'openai_cost' | summarize sum(value) by bin(timestamp, 1h)"
      }
    ]
  }
}
```

這份 JSON 只是由應用程式定義的示意內容，並非可匯入的 Azure 入口網站儀表板結構描述。Token/成本查詢要求應用程式發出完全相同的自訂指標；AZD 不會建立這些指標。請按實際模型端點調整相依性篩選條件/span 名稱。

### 3. 健康狀況檢查及運作時間監控

```bicep
// Application Insights availability tests
resource availabilityTest 'Microsoft.Insights/webtests@2022-06-15' = {
  name: 'ai-app-availability-test'
  location: location
  tags: {
    'hidden-link:${applicationInsights.id}': 'Resource'
  }
  properties: {
    SyntheticMonitorId: 'ai-app-availability-test'
    Name: 'AI Application Availability Test'
    Description: 'Tests AI application endpoints'
    Enabled: true
    Frequency: 300  // 5 minutes
    Timeout: 120    // 2 minutes
    Kind: 'standard'
    Locations: [
      {
        Id: 'us-east-2-azr'
      }
      {
        Id: 'us-west-2-azr'
      }
    ]
    Request: {
      RequestUrl: 'https://${webApp.properties.defaultHostName}/health'
      HttpVerb: 'GET'
      FollowRedirects: true
      ParseDependentRequests: false
    }
    ValidationRules: {
      ExpectedHttpStatusCode: 200
      SSLCheck: true
      SSLCertRemainingLifetimeCheck: 7
    }
  }
}
```

## 災難復原及高可用性

前述測試假設已有 App Service `webApp` 及 Application Insights 資源。標準可用性測試需收費，且需要可連線的端點；僅限私人存取的應用程式需要合適的私人監控設計。URL ping 測試已淘汰；請改用 [標準可用性測試](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. 多區域部署

```yaml
# azure.yaml - Multi-region configuration
name: ai-app-multiregion
services:
  api-primary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: eastus
  api-secondary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: westus2
```

```bicep
// Separate App Service topology, not the Container Apps declarations above
resource trafficManager 'Microsoft.Network/trafficManagerProfiles@2022-04-01' = {
  name: trafficManagerProfileName
  location: 'global'
  properties: {
    profileStatus: 'Enabled'
    trafficRoutingMethod: 'Priority'
    dnsConfig: {
      relativeName: trafficManagerProfileName
      ttl: 30
    }
    monitorConfig: {
      protocol: 'HTTPS'
      port: 443
      path: '/health'
      intervalInSeconds: 30
      toleratedNumberOfFailures: 3
      timeoutInSeconds: 10
    }
    endpoints: [
      {
        name: 'primary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: primaryAppService.id
          endpointStatus: 'Enabled'
          priority: 1
        }
      }
      {
        name: 'secondary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: secondaryAppService.id
          endpointStatus: 'Enabled'
          priority: 2
        }
      }
    ]
  }
}
```

環境變數不會選擇資源位置。基礎結構即程式碼必須佈建位於不同區域的主機，並使用 `resourceName` 或 `azd-service-name` 標籤繫結每項服務。Traffic Manager 範例屬於 **獨立的 App Service 拓撲** (`primaryAppService`/`secondaryAppService`)，並非用於 Container Apps 宣告的路由。Container Apps 需要適當設定的外部端點/Front Door、TLS/自訂網域路由及健康探查。

### 2. 資料備份及復原

```bicep
// Backup configuration for critical data
resource backupVault 'Microsoft.DataProtection/backupVaults@2023-05-01' = {
  name: backupVaultName
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    storageSettings: [
      {
        datastoreType: 'VaultStore'
        type: 'LocallyRedundant'
      }
    ]
  }
}

```

保存庫本身不會備份任何資料。請使用 <strong>適用於特定工作負載且受支援的原則及備份執行個體</strong>, 來源權限、保留期及還原測試，並參考 [Azure Backup 支援矩陣](https://learn.microsoft.com/azure/backup/backup-support-matrix)。Azure 託管 OpenAI 模型部署並沒有通用的 Azure Backup 原則。請將基礎結構/及模型部署定義保存在原始程式碼控制中；使用各後端服務支援的備份/及匯出功能，保護已上載文件、應用程式資料及微調成品。請明確定義並測試 RPO/及 RTO。

## DevOps 及 CI/CD 整合

### 1. GitHub Actions 工作流程

```yaml
# .github/workflows/deploy-ai-app.yml
name: Deploy AI Application

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
          
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest
          
      - name: Run tests
        run: pytest tests/
        
      - name: AI Safety Tests
        run: |
          python scripts/test_ai_safety.py
          python scripts/validate_prompts.py

```

這是工作流程中 <strong>僅供測試的部分</strong> ，並假設你已建立 `requirements.txt`, `tests/`及兩個安全性指令碼。請加入經驗證的 OIDC 佈建/部署工作，並從 [CI/CD 管道設定](#cicd-pipeline-configuration)中設定 `needs: test`、受信任的推送/手動觸發程序及受保護的 GitHub 環境。不要使用雲端認證部署來自不受信任提取要求的程式碼。全新執行器並沒有已選取的本機 AZD 環境；請提供環境/訂用帳戶/位置輸入，並使用 `azd auth login`，而非只使用 `azure/login`.

### 2. 基礎結構驗證

```bash
# scripts/validate_infrastructure.sh
#!/bin/bash
set -euo pipefail

echo "Validating AI infrastructure deployment..."

# Requires Azure CLI login and the resource group selected explicitly.
: "${AZURE_RESOURCE_GROUP:?Set AZURE_RESOURCE_GROUP}"
: "${AZURE_OPENAI_NAME:?Set AZURE_OPENAI_NAME}"
: "${AZURE_OPENAI_CHAT_DEPLOYMENT:?Set the actual deployment name}"

# A successful empty list is not proof that resources exist.
types=("Microsoft.CognitiveServices/accounts" "Microsoft.Search/searchServices"
       "Microsoft.Storage/storageAccounts" "Microsoft.KeyVault/vaults")
for resource_type in "${types[@]}"; do
    count=$(az resource list --resource-group "$AZURE_RESOURCE_GROUP" \
        --resource-type "$resource_type" --query "length(@)" -o tsv)
    if [[ "$count" -lt 1 ]]; then
        echo "ERROR: No $resource_type found in $AZURE_RESOURCE_GROUP"
        exit 1
    fi
done

# Validate OpenAI model deployments
echo "Validating OpenAI model deployments..."
state=$(az cognitiveservices account deployment show \
  --name "$AZURE_OPENAI_NAME" --resource-group "$AZURE_RESOURCE_GROUP" \
  --deployment-name "$AZURE_OPENAI_CHAT_DEPLOYMENT" \
  --query "properties.provisioningState" -o tsv)
if [[ "$state" != "Succeeded" ]]; then
    echo "ERROR: Required model deployment is not provisioned successfully"
    exit 1
fi

echo "Infrastructure validation completed successfully!"
```

預期結果：只有在所有預期類型均存在，且已佈建指定模型部署時，才會以零結束碼結束並顯示完成訊息。這項檢查會確認資源清單/及佈建狀態， <strong>而非</strong> 資源健康狀況、確切拓撲、RBAC、網絡連線能力或模型行為。請按你的架構調整預期類型，然後另行執行經驗證的應用程式就緒狀態測試。

## 生產環境就緒檢查清單

### 安全性 ✅
- [ ] 所有服務均使用受控身分識別
- [ ] 密碼儲存於 Key Vault
- [ ] 已設定私人端點
- [ ] 已實作網絡安全性群組
- [ ] 採用最低權限的 RBAC
- [ ] 公用端點已啟用 WAF

### 效能 ✅
- [ ] 已設定自動調整
- [ ] 已實作快取
- [ ] 已設定負載平衡
- [ ] 靜態內容使用 CDN
- [ ] 資料庫連線集區
- [ ] 已最佳化 Token 使用量

### 監控 ✅
- [ ] 已設定 Application Insights
- [ ] 已定義自訂指標
- [ ] 已設定警示規則
- [ ] 已建立儀表板
- [ ] 已實作健康狀況檢查
- [ ] 日誌保留原則

### 可靠性 ✅
- [ ] 多區域部署
- [ ] 備份及復原計劃
- [ ] 已實作斷路器
- [ ] 已設定重試原則
- [ ] 優雅降級
- [ ] 健康狀況檢查端點

### 成本管理 ✅
- [ ] 已設定預算警示
- [ ] 資源調整至合適規格
- [ ] 開發/已套用測試折扣
- [ ] 已購買保留執行個體
- [ ] 成本監控儀表板
- [ ] 定期檢視成本

### 合規性 ✅
- [ ] 符合資料所在地要求
- [ ] 已啟用稽核記錄
- [ ] 已套用合規性原則
- [ ] 已實作安全性基準
- [ ] 定期進行安全性評估
- [ ] 事件應變計劃

## 效能基準

### 示意性生產環境目標

這些是供商議及負載測試的 SLO 範例，並非經測量的基準或保證。回應延遲取決於模型/輸出長度；每月 Token 開支取決於流量及價格，而非單看 Token 數量。

| 指標 | 目標 | 監控方式 |
|--------|--------|------------|
| <strong>回應時間</strong> | < 2 秒 | Application Insights |
| <strong>可用性</strong> | 99.9% | 運作時間監控 |
| <strong>錯誤率</strong> | < 0.1% | 應用程式日誌 |
| <strong>模型開支</strong> | < $500/月 (預算範例) | 成本管理 |
| <strong>並發使用者數</strong> | 1000+ | 負載測試 |
| <strong>復原時間</strong> | < 1 小時 | 災難復原測試 |

### 負載測試

以下是負載測試指令碼的介面示意 <strong>你必須自行實作</strong>; 此儲存庫不會提供 `scripts/load_test.py`. 請在執行前，於你選用的負載測試工具中定義要求承載資料、驗證、具代表性的工作負載、百分位延遲/錯誤斷言，以及支出上限：

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 社群最佳實務

根據 Microsoft Foundry Discord 社群的意見：

### 社群的首要建議：

1. **由小規模開始，逐步擴展**: 先從基本 SKU 開始，再根據實際用量擴展
2. <strong>監察所有項目</strong>: 從第一天起設定全面的監察
3. <strong>將安全性自動化</strong>: 使用基礎架構即程式碼，以確保安全設定一致
4. <strong>徹底測試</strong>: 在你的管道中加入 AI 專用測試
5. <strong>規劃成本</strong>: 及早監察 Token 用量並設定預算警示

### 應避免的常見陷阱：

- ❌ 在程式碼中硬編碼 API 金鑰
- ❌ 未有設定適當的監察
- ❌ 忽略成本最佳化
- ❌ 未有測試失敗情況
- ❌ 未設定健康狀態檢查便部署

## AZD AI CLI 指令和擴充功能

AZD 包含一系列持續增加的 AI 專用指令和擴充功能，可簡化 AI 工作負載的正式環境工作流程。這些工具連接本機開發與 AI 工作負載的正式環境部署。

> **Foundry GA 更新 (2026-11-09):** 該 `microsoft.foundry` 套件已達 **1.0 / 正式推出** 日期為 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。此工作流程請使用 **`azd >= 1.37.0`** 。以下保留較早期的 `azd 1.37.2`、agents beta.23 和 evaluations beta.2 檢視內容，作為遷移歷史，而非目前的套件版本。這是文件/來源檢視，並非即時部署驗證，也不表示每項選用擴充功能、API 或預覽功能都已正式推出。

### 適用於 AI 的 AZD 擴充功能

AZD 使用擴充功能系統來新增 AI 專用功能。你可以使用以下指令安裝和管理擴充功能：

```bash
# List all available extensions (including AI)
azd extension list

# Inspect installed versions
azd version
azd ext list --installed

# Install the GA Foundry bundle
azd ext install microsoft.foundry

# Install the separate Foundry evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Upgrade the Foundry bundle
azd ext upgrade microsoft.foundry
```

**可用的 AI 擴充功能:**

| 擴充功能 | 用途 | 狀態 |
|-----------|---------|--------|
| `microsoft.foundry` | 會安裝以下七個核心擴充功能的中繼套件；本身沒有指令群組 | GA 套件 1.0 |
| `azure.ai.agents` | `azd ai agent`：代理程式設定、本機執行及作業 | 已包含；版本獨立管理 |
| `azure.ai.connections` | `azd ai connection`：專案連線 | 已包含；版本獨立管理 |
| `azure.ai.inspector` | `azd ai inspector`：本機 Agent Inspector UI | 已包含；版本獨立管理 |
| `azure.ai.projects` | `azd ai project`：專案資源和模型部署 | 已包含；版本獨立管理 |
| `azure.ai.routines` | `azd ai routine`：排程和觸發程序 | 已包含；版本獨立管理 |
| `azure.ai.skills` | `azd ai skill`：可重複使用的行為指引 | 已包含；版本獨立管理 |
| `azure.ai.toolboxes` | `azd ai toolbox`：有版本控制的工具集合 | 已包含；版本獨立管理 |
| `azure.ai.evaluations` | 評估資料集、評估器、評估群組及執行 | 需另外安裝/版本 |
| `azure.ai.dataset` | 資料集註冊和版本控制 | 需另外安裝/版本 |
| `azure.ai.finetune` | Foundry 模型微調 | 需另外安裝/版本 |
| `azure.ai.models` | Foundry 自訂模型 | 需另外安裝/版本 |

個別安裝 `azure.ai.agents` 仍受支援，並會安裝其相依項目；對於本課程的 GA 工作流程，預設使用套件。套件 GA 並不代表其元件的選用功能一律已推出。請參閱 [擴充功能封裝和驗證](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) 並在使用前查看已安裝指令的說明。

> 先使用以下指令升級核心 CLI `azd update` 或使用相應的 [安裝/更新方法](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)，然後執行 `azd ext upgrade microsoft.foundry`。如有需要，請另外更新獨立安裝的 evaluations，方法是使用 `azd ext upgrade azure.ai.evaluations`。核心沒有 `azd upgrade` 指令。在正式環境自動化中記錄並檢視版本獨立管理的擴充功能；升級不會自動遷移舊設定。

### 近期版本變更和修正

| 版本 | 本課程的變更內容 |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | 預設使用七擴充功能套件，並將代理程式/部署設定保留在 `azure.yaml`，使用 Agent Inspector 在本機測試，並上載程式碼以便在遠端 Foundry 建置。請另外安裝 evaluations，並在 CI 執行器上重新安裝所需擴充功能。 |
| `azd 1.37.0` | 加入穩定的部署預覽 API，並修正擴充功能編輯時重寫無關的 `azure.yaml` 設定。 |
| `azd 1.37.1` | 修正擴充功能間的 Ctrl+C 傳遞問題，並將取消/逾時與一般失敗區分。 |
| `azd 1.37.2` | 改善佈建驗證：在無人值守執行期間，重要警告預設會 <strong>否</strong>, 未經確認便繼續，取消時則會略過佈建後掛鈎。亦修正啟用 Deployment Stacks deny lists alpha 功能時，環境值無法解析的問題。 |
| 代理程式 `beta.22` | 將評估遷移至 `azd ai eval`，將最佳化改為 GA v1 API，要求使用複數形式的 `toolboxes`，並將受管理的 harness、語音及長時間執行預覽功能改為個別選擇加入。修正環境專屬的模型選擇和工具箱驗證。 |
| 代理程式 `beta.23` | 提供 `init --harness`；修正 A2A 0.3 答案輸出、無效的 prompt-agent 路徑/基礎架構各層的模組、啟用逾時診斷，以及保留開發人員 RBAC 警告。 |
| 評估 `beta.2` | 要求使用 camelCase 評估設定，新增靜態/模擬對話撰寫和明確的本機檔案來源，並修正資料集識別碼/版本處理、品質閘計數及失敗執行診斷。 |

代理程式啟用逾時 <strong>並不</strong> 能證明部署失敗：重試前請檢查已嘗試的版本及其狀態。即使佈建成功，開發人員 RBAC 警告仍可能存在；以該開發人員身分呼叫之前，請先解決存取權不足的問題。

以上 beta 項目說明較早期的修正和遷移界線，並非要求新專案固定使用那些版本。

資料來源： [Foundry GA 公告](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD 版本](https://github.com/Azure/azure-dev/releases), [agents beta.23 版本](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 遷移](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)，以及 [evaluations beta.2 版本](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**套件包含哪些 `skills` 和 `connections` 擴充功能?**

這些項目會隨核心套件一同安裝，但用途各有不同：

- **`azure.ai.skills`** — <strong>技能</strong> 會為代理程式封裝可重複使用的行為指引。你可以在代理程式之間分享經審核的指示，而毋須複製內容。技能本身不會實作工具，也不會授予資料存取權；如要執行工具，請使用工具箱和應用程式程式碼。
- **`azure.ai.connections`** — <strong>連線</strong> 是從 Foundry 專案連接至代理程式所需外部資源的受管理連結，例如資料來源 (例如 Azure AI Search)、工具端點或其他服務。連線會集中管理 <em>位置</em> 以及 <em>方式</em> ，讓代理程式存取資料，使認證和端點集中於一個受管制的位置，而不是散落在程式碼各處。

你毋須設定套件中的每項功能，便可部署第一個代理程式。代理程式需要共用行為指引時可使用技能，需要共用外部資源時則可使用連線。

### 使用 `azd ai agent init`

初始化代理程式專案 `azd ai agent init` 指令會建置 Microsoft Foundry 代理程式專案的基本架構。如要參閱使用 Python 3.13+ 和目前版本 uv 的可執行程式碼部署範例，請依照 [GA 託管代理程式操作指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)。以下指令則示範如何採用 <strong>你自己的</strong> 目前 `azure.yaml` 專案範本；本課程並未提供所述的本機範本：

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**主要旗標:**

| 旗標 | 說明 |
|------|-------------|
| `-t, --template` | 下列其中一項的路徑或支援的 GitHub URI： `azure.yaml` 專案文件 |
| `-p, --project-id` | 供 azd 環境使用的現有 Microsoft Foundry 專案 ID |
| `-s, --src` | 產生代理程式的來源目錄；採用專案時則為目標目錄 |
| `--deploy-mode code` | 上載來源，以便在遠端 Foundry 建置，而不是建置本機容器 |
| `--model-deployment` | 初始化時重用已命名的現有模型部署 |
| `--kind` | 初始化 `hosted`, `prompt`，或預覽 `prompt-voice` 代理程式 |
| `--harness` | 可選的執行 harness，適用於 `--kind prompt`；需要選擇加入預覽功能 |
| `-e, --environment` | 要使用的 azd 環境 |

`--manifest`/`-m` 是已棄用的別名，對應 `--template`/`-t`；重新命名旗標不會將舊資訊清單轉換為目前的專案文件。 `--host containerapp` 並非目前 agent-init 旗標。對於一般的 Container Apps 應用程式，請使用 `azd init --template` ，並採用宣告了 `host: containerapp`.

的範本。對於剛好有一個 `azure.ai.project` 服務的現有專案， `azd ai agent add support-agent --file ./agents/support-agent.yaml` 會新增或更新直接代理程式定義，而不會佈建或部署。執行階段指令會拒絕舊式隱含的 `agent.yaml`/AgentManifest 和巢狀服務 `config:` 定義；請將它們遷移至目前的 `azure.ai.agent` 服務。當 init 顯示 `cd` 下一步 `azd up`時，請先執行該步驟：init 不會變更你的 shell 目錄。

<strong>正式環境提示</strong>: 使用 `--project-id` 直接連接至現有的 Foundry 專案，從一開始便將代理程式程式碼與雲端資源連結起來。

#### 選用預覽功能

受管理的 harness、語音及長時間執行呼叫預設會各自停用。只需在 **shell/CI 程序環境**, 中設定所需功能的開關，而非使用 `azd env set`:

| 功能 | 程序環境變數 |
|---------|------------------------------|
| 受管理的 harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| 語音 (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| 長時間執行呼叫 | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

例如，請在執行相關指令前，於 Bash 使用 `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` ，或於 PowerShell 使用 `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` 。某個開關不會啟用其他功能。所有預覽開關和限制請參閱 [已推出的 agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) 。

### 管理代理程式生命週期

套件中的 `azure.ai.agents` 擴充功能支援本機測試和已部署代理程式的作業。請另外安裝 `azure.ai.evaluations` 以評估品質：

```bash
# Start the local agent and Agent Inspector (leave running)
azd ai agent run

# From a second terminal in the project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Invoke a deployed agent and view server response timing
# (total latency and time to first byte)
azd ai agent invoke

# Show the live endpoint configuration before changing it
azd ai agent endpoint show

# Download the deployed source of a code-based hosted agent
# (with SHA-256 verification)
azd ai agent code download

# Delete a hosted agent and all of its versions
# (--force terminates active sessions)
azd ai agent delete --force
```

**生命週期一覽:**

| 階段 | 指令 | 正式環境用途 |
|-------|---------|----------------|
| 本機測試 | `azd ai agent run`，然後 `azd ai agent invoke --local "Test prompt"` | 在部署前檢查要求和回應；呼叫 Azure 模型仍會產生費用 |
| 部署 | `azd deploy` | 在程式碼模式下，於 Foundry 遠端建置已上載的來源 |
| 測試 | `azd ai agent invoke` | 在推出前驗證回應並測量延遲 |
| 診斷 | `azd ai agent doctor`, `azd ai agent monitor --follow` | 檢查設定/權限並串流代理程式記錄 |
| 檢查 | `azd ai agent endpoint show` | 檢視端點驗證/設定；及早找出重大變更 |
| 測量 | `azd ai eval init`, `generate`, `run start` | 定義、部署並執行可重複的評估 |
| 改善 | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 重用相容的評估以最佳化代理程式 |
| 復原 | `azd ai agent code download` | 擷取確切的已部署來源以供稽核/回復 |
| 停用 | `azd ai agent delete --force` | 妥善刪除代理程式及其版本 |

> 執行 `azd ai agent --help` 以查看已安裝版本中的指令。套件已 GA；各自受限制的預覽功能仍須選擇加入。清理前，請分清楚刪除代理程式和刪除專案： `azd down` 會刪除新建專案的資源群組，但會保留重用專案中的資源。請遵循 [清理指引](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` 支援託管、prompt 和語音代理程式，但只有託管代理程式支援端點更新；不支援工作流程代理程式。上述程式碼下載和託管代理程式停用範例並非適用於所有代理程式類型的一般操作。

#### 評估遷移和品質檢查

由 agents **1.0.0-beta.22 (2026-10-23)**, 開始，舊版 `azd ai agent eval` 指令會提供遷移指引，取代先前的評估工作流程。請勿複製舊有的 `eval generate --dataset ...` 範例：評估現時位於 **`azd ai eval`**.

在已初始化的代理程式專案中，使用 `azd auth login`進行驗證，並確認所選環境/Foundry 專案，然後安裝 `azure.ai.evaluations`。以模型評分需要部署評判模型；生成和對話模擬可能需要各自選取模型，並產生額外費用。

```bash
# Generate a draft rubric and dataset from the deployed agent
azd ai eval generate

# After reviewing the assets, configure a named evaluation
azd ai eval init --name quality

# Review generated files, then register datasets, evaluators, and eval groups
azd up

# Start an evaluation and wait for its results
azd ai eval run start --eval quality --wait

# Inspect runs and available test-case output
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>
```

在 GA 公告的範例中，選取 <strong>資料集和評估器</strong> 及 <strong>回合</strong> 作為生成時所用項目，然後在初始化期間選取這些已審核的資產和評判模型。請依照列印的後續步驟操作，不要假設生成的資產已經註冊。你亦可以初始化並使用現有的已審核資料集/評分準則，而毋須生成新資料。評估設定通常位於 `evals/azure.eval.yaml`，並由 `azure.ai.eval` 中的服務 `azure.yaml`參照。索引鍵採用 **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)；舊有的 snake_case 設定索引鍵會被拒絕。參照設定中的路徑是相對於該檔案，而非儲存庫根目錄。

對於對話評估，選擇 <strong>靜態</strong> 以在不呼叫代理程式的情況下為已完成的對話記錄評分，或選擇 <strong>模擬</strong> 以根據情境種子生成對話。模擬需要代理程式目標、模擬器模型，以及另外選取評判模型。執行無人值守命令時，請提供 `azd ai eval init --help` 和 `azd ai eval generate --help`列出的輸入；不要假設生成模型同時也是評判模型或模擬器。

對於 CI，請設定明確的品質政策，使用 `azd ai eval run start --help` (`--fail-on`) ，並將主機傳回非零結束碼視為失敗。執行完成並不代表品質自動合格。請檢查失敗的/錯誤列和診斷資料；結果數目缺漏或不一致並不能證明成功。已註冊資料集會保留其服務識別碼/和版本； `--max-samples` 無法對已註冊資料集套用子集。請明確發佈較小的資料集，或使用支援的本機檔案來源。

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

通過率閘門以通過的測試案例數除以測試案例總數計算；失敗、錯誤、已略過及其他未通過的列均會拉低通過率。請勿將閘門與 `--no-wait`一併使用，因為它會在有評定結果前返回。

#### 最佳化設定遷移

最佳化現在使用 GA v1 API。若要在新工作流程中重用相容的 **以回合為層級、以資料集為基礎的** 評估：

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` 會選取評估； `--eval-config` 會選取其設定檔 (（包括以檔案為基礎的定義）). `--config` 則改為使用 **獨立的最佳化 API 要求** （YAML 或 JSON 格式）。請勿傳入舊有的代理程式 `eval.yaml` 或新的 `azure.eval.yaml` 至 `--config`，亦不要將 `--config` 與 `--eval`/`--eval-config`合併使用。對話、以追蹤為基礎或模擬評估，不能與以資料集為基礎的最佳化捷徑互換；對於這些情境，請使用支援的最佳化要求格式。套用或部署候選項目前，請先審核。

如需確切選項，請參閱 [已審核版本的評估參考資料](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) 及 [已審核版本的最佳化命令原始碼](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) 。

#### 唯讀託管代理程式部署預覽

對於現有、已連結至 Foundry 且具有統一 `azure.ai.agent` 服務的環境 `kind: hosted`，請在部署前比較支援的設定：

```bash
azd deploy <service-name> --preview --no-prompt
```

此預覽不會部署代理程式。它並非完整的基礎結構/安全性差異比較：提示/語音/工作流程代理程式、舊式設定版面，以及部分託管設定均不在其涵蓋範圍內。 `unknown` 結果並不代表已批准部署。此功能沒有獨立的 `azd ai agent deploy` 或代理程式 `--dry-run` 命令；請使用核心部署工作流程。

### 模型上下文通訊協定 (MCP) 與 `azd mcp`

AZD 內置 MCP 伺服器支援 (Alpha)，讓 AI 代理程式和工具透過標準化協定與 Azure 資源互動：

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP 伺服器會向 AI 開發工具公開你的 azd 專案內容，包括環境、服務和 Azure 資源。這可讓你：

- **AI 輔助部署**: 讓程式編寫代理程式查詢專案狀態並觸發部署
- <strong>資源探索</strong>: AI 工具可探索專案使用的 Azure 資源
- <strong>環境管理</strong>: 代理程式可在開發環境、/預備環境和/正式環境之間切換

### 使用 `azd infra generate`

為基礎結構生成程式碼

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

支援情況取決於專案/主機和已安裝的提供者；這並非適用於任意 Azure 資源的一般反向工程命令，也不保證會同時生成 Bicep 和 Terraform。請執行 `azd infra generate --help` 並檢查生成的格式。在支援的情況下，將 IaC 寫入磁碟可讓你：
- 在部署前審核和稽核基礎結構
- 加入自訂安全性政策 (網絡規則、私人端點)
- 整合至現有的 IaC 審核流程
- 將基礎結構變更與應用程式程式碼分開進行版本控制

### 正式環境生命週期掛鉤

AZD 掛鉤讓你能在部署生命週期的每個階段插入自訂邏輯，這對正式環境 AI 工作流程至關重要：

```yaml
# azure.yaml - Production hooks example
name: ai-production-app
hooks:
  preprovision:
    shell: sh
    run: scripts/validate-quotas.sh    # Check AI model quota before provisioning
  postprovision:
    shell: sh
    run: scripts/verify-networking.sh  # Verify IaC-provisioned private connectivity
  predeploy:
    shell: sh
    run: scripts/run-ai-safety-tests.sh  # Run prompt safety checks
  postdeploy:
    shell: sh
    run: scripts/smoke-test.sh           # Verify agent responses post-deploy
services:
  agent-api:
    project: ./src/agent
    host: containerapp
    hooks:
      predeploy:
        shell: sh
        run: scripts/validate-model-access.sh  # Per-service hook
```

```bash
# Run a specific hook manually during development
azd hooks run predeploy
```

**AI 工作負載的正式環境建議掛鉤:**

| 掛鉤 | 用途 |
|------|----------|
| `preprovision` | 驗證訂用帳戶的 AI 模型容量配額 |
| `postprovision` | 確認私人連線能力及所需的資源輸出 |
| `predeploy` | 執行 AI 安全性測試、驗證提示範本 |
| `postdeploy` | 對代理程式回應進行冒煙測試、確認模型連線能力 |

### CI/CD 管道設定

先在本機驗證專案，並成功完成一次 `azd up`。然後使用 `azd pipeline config` 透過安全的 Azure 驗證將其連接至 GitHub Actions 或 Azure Pipelines：

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

此命令會：
- 建立或設定管道識別碼；請檢查其生成的角色範圍/和權限，不要假設其符合最低權限原則
- 設定聯合憑證 (不儲存機密)
- 生成或更新管道定義檔
- 在 CI/CD 系統中設定所需的環境變數

#### 逐步教學：你的第一個 GitHub Actions 管道

以下是從可運作的 azd 專案到每次推送時自動部署的完整操作指南。

**1&#46; 確保你的專案已放在 GitHub 上**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2&#46; 執行管道設定**

```bash
azd pipeline config --provider github
```

azd 會以互動方式：
- 詢問要使用哪個 Azure 訂用帳戶和環境
- 為管道建立 Entra <strong>應用程式註冊和服務主體</strong> 設定
- 聯合憑證 **（OIDC） (，)**—讓 GitHub 使用短期權杖向 Azure 進行驗證，並且 <strong>不會儲存任何機密</strong>
- 將所需的 <strong>變數</strong> 推送至你的 GitHub 儲存庫 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3&#46; 了解生成的工作流程**

對於支援的範本，請設定並/審核 `.github/workflows/azure-dev.yml`。以下 Foundry 範例保留了結帳、OIDC 登入和目標環境設定，並在執行程式上安裝 GA 套件及評估功能。請加入應用程式所需的工具鏈和基礎結構提供者設定；若使用 Terraform，請保留其生成的設定、遠端狀態和驗證步驟。選擇並固定使用已審核的 AZD 版本，且版本須為 1&#46;37&#46;0 或以上；此節錄採用公告中列出的最低版本。

```yaml
# .github/workflows/azure-dev.yml
on:
  push:
    branches: [ main ]
  workflow_dispatch:        # lets you run it manually too

permissions:
  id-token: write           # required for OIDC federated login
  contents: read

concurrency:
  group: foundry-production-deployment
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    env:
      AZURE_CLIENT_ID: ${{ vars.AZURE_CLIENT_ID }}
      AZURE_TENANT_ID: ${{ vars.AZURE_TENANT_ID }}
      AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
      AZURE_ENV_NAME: ${{ vars.AZURE_ENV_NAME }}
      AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
    steps:
      - uses: actions/checkout@v4
      - name: Install azd
        uses: Azure/setup-azd@v2
        with:
          version: 1.37.0
      - name: Install Foundry extensions
        run: azd ext install microsoft.foundry azure.ai.evaluations
      - name: Log in with OIDC
        run: azd auth login --client-id "$AZURE_CLIENT_ID" --federated-credential-provider "github" --tenant-id "$AZURE_TENANT_ID"
      - name: Provision infrastructure
        run: azd provision --no-prompt
      - name: Deploy application
        run: azd deploy --no-prompt
      - name: Evaluate deployed agent
        run: azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

評估步驟需要已提交的 `evals/azure.eval.yaml`、位於 `azure.yaml`中的服務參照、已審核且不含機密的測試資產，以及管道對所參照資料集、評估器和模型部署的存取權。啟用此步驟前，請先設定 `quality` 評估；如果專案不使用評估功能，請同時省略此步驟和評估套件的安裝。僅僅完成執行並不構成品質閘門：此範例要求所有案例中至少 90% 通過。

每個階段請使用獨立的 AZD 環境，並設定適當的核准程序。並行群組只會序列化此工作流程，不會涵蓋其他工具或儲存庫對同一代理程式所作的更新。請向管道識別碼授予所需的資源和 Foundry 權限，並將任何必要的執行階段憑證存放在機密中，而非提交的設定檔內。如需提供者專屬要求，請參閱 [完整的 Foundry CI/CD 指南](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) 。

**4&#46; 確認運作正常**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

在 GitHub 儲存庫中開啟 **Actions** 索引標籤，並查看工作流程執行 `azd provision` 及 `azd deploy` 自動完成的情況。

> **聯合憑證為何重要:** 舊有管道會將用戶端密碼存放在 GitHub。OIDC 聯合憑證可完全移除該密碼——GitHub 會在執行階段要求短期權杖，安全性更高，而且無須輪換或擔心外洩。這是 `azd pipeline config` 的預設設定。

> **機密與變數:** 非敏感識別碼 (`AZURE_CLIENT_ID`等) 應放在儲存庫 <strong>變數中</strong>. 如果你的應用程式確實需要在建置時使用機密，請將其加入 GitHub <strong>機密</strong> ，並使用 `${{ secrets.NAME }}`參照它——但在執行階段應優先使用 Key Vault 和受控識別 (（請參閱 [第 3 章](../chapter-03-configuration/authsecurity.md)).

**）。:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### 使用管道設定的正式環境工作流程

逐步教學：Azure DevOps Pipelines `azdo` 偏好使用 Azure DevOps 而非 GitHub Actions？azd 原生支援 Azure DevOps，並提供

**提供者。流程幾乎相同——azd 會生成管道檔案、建立服務連線，並設定驗證。**

1&#46; 確保你擁有 Azure DevOps 專案 `https://dev.azure.com/<your-org>`你需要一個組織和一個位於 (的專案。請生成具備) 權限的個人存取權杖 **（PAT），包括 (Build)**, **讀取及執行 (Code)**, 讀取及寫入 **，以及 (Service Connections)** 讀取、查詢及管理

**範圍——azd 會提示你輸入該權杖。**

```bash
azd pipeline config --provider azdo
```

2&#46; 設定管道
- azd 會：
- 詢問你的 Azure DevOps 組織和專案 (建立) 或重用 <strong>一個</strong> 使用服務主體連接至 Azure 的服務連線
- 設定 **工作負載身分識別聯合 (（OIDC）)** ，因此不會儲存用戶端密碼
- 設定管道定義 (通常 `.azdo/pipelines/azure-dev.yml`) 會使用專案的管道範本

**3&#46; 審核生成的管道**

使用專案生成的管道，包括其 **Azure 服務連線和 AZD 驗證步驟**. 官方的 [Azure Pipelines 設定指南](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) 展示了以下安裝程式片段；這只是 <strong>安裝步驟</strong>, ，並非可執行且已驗證的部署工作流程：

```yaml
# .azdo/pipelines/azure-dev.yml (installer fragment only)
trigger:
  - main

pool:
  vmImage: ubuntu-latest

steps:
  - task: setup-azd@0
    displayName: Install azd
```

如果你的組織尚未提供該工作，請安裝 AZD Azure DevOps 擴充功能。對於 Foundry 工作，請確認 AZD 版本為 1&#46;37&#46;0 或以上，並在執行程式上安裝 `microsoft.foundry` ；如有需要進行評估，亦要安裝 `azure.ai.evaluations` 。不要在沒有驗證的情況下複製單獨的 `azd provision`/`azd deploy` 殼層步驟：設定服務連線並不會自動讓每個程序都登入 AZD。請遵循生成範本的 OIDC 登入和已授權工作內容，並提供所選環境、/訂用帳戶和/位置。

**4&#46; 變數的來源**

azd 會將環境值 (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) 儲存為 Azure DevOps 中的 <strong>變數群組</strong> ，讓管道讀取。你可以在 **Pipelines → Library**.

> **查看和編輯這些值:** 。 `azdo` 與 GitHub 相同的 OIDC 優點： `--auth-type client-credentials` 提供者亦會預設設定工作負載身分識別聯合，因此服務連線不會儲存用戶端密碼——Azure DevOps 會在執行階段交換短期權杖。只有在你的組織目前無法使用 OIDC 時，才傳入

**。**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

5&#46; 執行 **在 Azure DevOps 中開啟** Pipelines `azd provision` 以查看 `azd deploy` 及執行。

### 使用 `azd add`

新增元件

```bash
# Add a new service component interactively
azd add
```

逐步為現有專案新增 Azure 服務：

## 這對擴展正式環境 AI 應用程式特別有用，例如在現有部署中新增向量搜尋服務、新的代理程式端點或監控元件。

- <strong>其他資源</strong>: [Azure Well&#45;Architected Framework](https://learn.microsoft.com/azure/well-architected/ai/)
- **AI 工作負載指引**: [Microsoft Foundry 文件](https://learn.microsoft.com/azure/ai-studio/)
- <strong>官方文件</strong>: [社群範本](https://github.com/Azure-Samples)
- **Azure 範例**: [#Discord 社群](https://discord.gg/microsoft-azure)
- **Azure 頻道**: [Azure 代理程式技能/microsoft](https://skills.sh/microsoft/github-copilot-for-azure) github&#45;copilot&#45;for&#45;azure on skills&#46;sh
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**&#45; 可重用的代理程式技能，涵蓋 Azure AI、Foundry、部署、成本最佳化和診斷。請在你的編輯器中安裝：:**
- **📚 章節導覽**: [課程首頁](../../README.md)
- **📖 AZD 初學者指南**: 目前章節：第 8 章 &#45; 正式環境和企業模式
- **⬅️ 上一章**: [第 7 章：疑難排解](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 另請參閱**: [AI 工作坊實驗室](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 課程完成**: [AZD 入門](../../README.md)

<strong>記住</strong>: 生產環境中的 AI 工作負載需要審慎規劃、監察及持續最佳化。請從這些模式開始，並按你的特定要求作出調整。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->