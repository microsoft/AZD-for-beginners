# 使用 AZD 的正式環境 AI 工作負載最佳實務

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 8 章－正式環境與企業模式
- **⬅️ 上一章**: [第 7 章：疑難排解](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 相關內容**: [AI 工作坊實驗室](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 課程完成**: [AZD 初學者指南](../../README.md)

## 概覽

本指南說明如何使用 Azure Developer CLI (AZD)設計正式環境 AI 的模式。這是設計參考資料，不是可部署的應用程式，也不代表已取得正式環境認證。

**範例範圍:** 除非明確說明為完整範例，否則 Bicep 片段假設參數與參照的資源定義在上層範本中。片段省略主機映像/方案、身分識別、角色指派、DNS、輸出及其他必要整合項目。YAML 服務路徑與 hook/測試指令碼僅為示意，需自行建立於 <strong>您自己的應用程式中</strong>; 這些檔案並非本課程提供。請以可運作的 AZD 範例為基礎，編譯完整的基礎結構，並在隔離環境中測試後再部署至正式環境。

## 涵蓋的主要挑戰

常見的正式環境考量包括多服務部署、身分識別與密碼管理、擴展、成本控管及監控。本指南未宣稱這些問題的發生率經過實測。

## 正式環境 AI 的架構模式

### 模式 1：微服務 AI 架構

<strong>適用時機</strong>: 具有多種功能的複雜 AI 應用程式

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

### 模式 2：事件驅動 AI 處理

<strong>適用時機</strong>: 批次處理、文件分析、非同步工作流程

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

這只會建立命名空間片段，不會建立 hub、佇列、訂閱或 Function 觸發程序。可執行的 Function 也需要主控方案、執行階段/儲存體設定、連結的身分識別、RBAC 與網路存取權。Key Vault 參照需要具備讀取密碼的權限；端點 URL 本身並非認證資料。

## 思考 AI 代理程式的健康狀態

傳統 Web 應用程式故障時，症狀通常很熟悉：頁面無法載入、API 傳回錯誤，或部署失敗。AI 技術支援的應用程式也可能發生這些問題，但還可能出現較不明顯的異常行為，不一定會產生明確的錯誤訊息。

本節將協助您建立監控 AI 工作負載的思維模型，讓您在狀況不如預期時知道該從何處著手。

### 代理程式健康狀態與傳統應用程式健康狀態的差異

傳統應用程式也可能出現不易察覺的正確性問題。除了常見的可用性與正確性考量，AI 代理程式還有非確定性的回應品質問題。可將代理程式的健康狀態分成兩個層面來看：

| 層面 | 監控項目 | 查看位置 |
|-------|--------------|---------------|
| <strong>基礎結構健康狀態</strong> | 服務是否正在執行？資源是否已佈建？端點是否可連線？ | `azd monitor`、Azure 入口網站中的資源健康狀態、容器/應用程式記錄 |
| <strong>行為健康狀態</strong> | 代理程式的回應是否準確？回應是否及時？模型是否正確呼叫？ | Application Insights 追蹤、模型呼叫延遲指標、回應品質記錄 |

基礎結構健康狀態很熟悉，與任何 azd 應用程式都相同。行為健康狀態則是 AI 工作負載新增的一個層面。

### AI 應用程式的行為不如預期時，該從何處著手

如果 AI 應用程式未產生預期結果，以下是概念性的檢查清單：

1. **先確認基本項目.** 應用程式是否正在執行？是否能連線至相依項目？請像檢查任何應用程式一樣，檢查 `azd monitor` 及資源健康狀態。
2. **檢查模型連線.** 應用程式是否成功呼叫 AI 模型？模型呼叫失敗或逾時是 AI 應用程式問題最常見的原因，也會出現在應用程式記錄中。
3. **安全地檢查輸入與基礎資料.** 錯誤答案可能源自擷取結果、指示、模型限制或工具執行。請使用受存取控制且已遮蔽的診斷資料；正式環境中請勿啟用不加區分的提示/與回應記錄。
4. **檢查回應延遲.** AI 模型呼叫通常比一般 API 呼叫慢。如果應用程式反應遲緩，請檢查模型回應時間是否增加，這可能表示遭到節流、容量受限或區域壅塞。
5. **留意成本訊號.** Token 用量或 API 呼叫次數意外暴增，可能表示發生迴圈、提示設定錯誤或重試次數過多。

您不必馬上精通可觀測性工具。重點是 AI 應用程式多了一個需要監控的行為層面，而 azd 內建的監控功能 (`azd monitor`) 可作為調查這兩個層面的起點。

---

## 安全性最佳實務

### 1. 零信任安全模型

<strong>實作策略</strong>:
- 服務對服務通訊一律須經過驗證
- 所有 API 呼叫都使用受控識別
- 透過私人端點隔離網路
- 遵循最低權限的存取控制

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

### 2. 安全的密碼管理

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

指派執行階段身分識別 `Key Vault Secrets User` 並在適當範圍內將其連結至主機； `enableRbacAuthorization` 本身不會授予任何存取權。建議使用 OpenAI 受控識別驗證搭配 `disableLocalAuth: true`。只有刻意啟用金鑰的帳戶才需要選用的金鑰密碼，而佈建主體也必須具備寫入密碼的權限。

### 3. 網路安全性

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

私人端點也需要私人 DNS 區域群組、/VNet 連結及應用程式 VNet 整合。這些設定不會自動封鎖公用存取：驗證私人連線與部署存取正常後，請明確停用 AI 帳戶的公用網路存取。

## 效能與擴展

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

Azure Cache for Redis Basic/Standard/Premium 正逐步 [停用](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)的路徑上。新設計請使用 Azure Managed Redis，並依據其文件設定 SKU、身分識別及 TLS，而不要將這項舊版資源照搬至新的正式環境系統。連線字串這一行只是無效的佔位文字，並非認證資料。請依據授權、模型/指示及擷取版本為快取金鑰分區，並設定到期時間；只以查詢內容作為快取鍵，可能會洩漏其他使用者的資料。

### 3. 負載平衡與流量管理

**含 WAF 的 Application Gateway**:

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

這只是部分閘道資源；實際部署還需要閘道子網路、/IP 設定、前端 IP 與連接埠、TLS 接聽程式、/憑證、後端 HTTP 設定、/探查、路由規則與優先順序，以及經過審核的 WAF 原則。TLS 主機名稱、/SNI 與驗證設定必須符合 Container App 後端。

## 💰 成本最佳化

### 1. 資源規格調整

<strong>依環境設定</strong>:

這些名稱是 <strong>示意用的自訂範本輸入值</strong>, 而非 AZD 自動設定。請先將每個值對應至 `infra/main.parameters.json`/Bicep 與主機設定。例如，RAG 範例使用 `AZURE_SEARCH_SERVICE_SKU` 和 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`，而不是以下的通用名稱。請在實際資源中，為 Container Apps 記憶體指定支援的單位，例如 `1Gi` 。請使用 `azd up` 或 `azd provision`; `azd deploy` 單靠它並不會套用 Bicep 變更。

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

### 2. 成本監控與預算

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

請替換範例收件者，並確認範圍/權限。預算警示使用延遲的計費資料，無法強制設下支出上限。

### 3. Token 用量最佳化

**OpenAI 成本管理**:

這只是供 UI 預覽使用的字元數估算方法， <strong>不是</strong> 模型 Token 限制驗證器。正式環境程式碼必須使用適用於已部署模型的 Tokenizer，並將系統指示、工具結構描述、歷史記錄及輸出預算納入計算。使用者訊息若過長，應予以拒絕，不要默默截斷。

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

## 監控與可觀測性

### 1. 完整的 Application Insights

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

此 JSON 是應用程式自訂的草案，並非可匯入 Azure 入口網站的儀表板結構描述。Token/成本查詢需要您的應用程式發出完全相同的自訂指標；AZD 不會建立這些指標。請依據實際模型端點調整相依性篩選條件/與 span 名稱。

### 3. 健康狀態檢查與正常運作時間監控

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

## 災害復原與高可用性

前述測試假設已有 App Service `webApp` 及 Application Insights 資源。標準可用性測試需要付費，且端點必須可連線；僅限私人網路的應用程式需要適當的私人監控設計。URL ping 測試已淘汰，請改用 [標準可用性測試](https://learn.microsoft.com/azure/azure-monitor/app/availability).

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

環境變數不會選擇資源位置。基礎結構即程式碼必須佈建不同區域的主機，並將每項服務繫結至相應的 `resourceName` 或 `azd-service-name` 標籤。Traffic Manager 範例是 **獨立的 App Service 拓撲** (`primaryAppService`/`secondaryAppService`)，不是 Container Apps 宣告的路由設定。Container Apps 需要設定妥當的外部端點、/Front Door、TLS、/自訂網域路由與健康狀態探查。

### 2. 資料備份與復原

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

保管庫本身不會備份任何內容。請使用 <strong>適用於特定工作負載且受支援的原則與備份執行個體</strong>, 來源權限、保留設定及還原測試，並參照 [Azure 備份支援矩陣](https://learn.microsoft.com/azure/backup/backup-support-matrix)。Azure 裝載的 OpenAI 模型部署沒有通用的 Azure 備份原則。請將基礎結構/與模型部署定義保存在原始檔控制中；使用各項後端服務支援的備份與/匯出功能保護上傳的文件、應用程式資料及微調成品。請明確定義並測試 RPO/與 RTO。

## DevOps 與 CI/CD 整合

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

這是工作流程中 <strong>僅供測試的部分</strong> ，並假設您已建立 `requirements.txt`, `tests/`以及兩個安全性指令碼。請新增經過驗證的 OIDC 佈建與/部署工作，並依據 [CI/CD 管線設定](#cicd-pipeline-configuration)，設定 `needs: test`、受信任的推送/手動觸發程序及受保護的 GitHub 環境。請勿使用雲端認證部署來自不受信任提取要求的程式碼。全新的執行器尚未選取本機 AZD 環境；請提供環境、/訂用帳戶、/位置輸入值，並使用 `azd auth login`，而非只使用 `azure/login`.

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

預期結果：只有在所有預期類型都存在且已佈建指定的模型部署時，才會以零結束碼結束並顯示完成訊息。這會檢查資源清單/佈建狀態， <strong>而非</strong> 資源健康狀態、確切拓撲、RBAC、網路連線能力或模型行為。請依據您的架構調整預期類型，然後另外執行經過驗證的應用程式就緒狀態測試。

## 正式環境就緒檢查清單

### 安全性 ✅
- [ ] 所有服務都使用受控識別
- [ ] 密碼儲存在 Key Vault
- [ ] 已設定私人端點
- [ ] 已實作網路安全性群組
- [ ] 遵循最低權限原則設定 RBAC
- [ ] 已在公用端點啟用 WAF

### 效能 ✅
- [ ] 已設定自動調整
- [ ] 已實作快取
- [ ] 已設定負載平衡
- [ ] 靜態內容使用 CDN
- [ ] 資料庫連線集區
- [ ] Token 用量最佳化

### 監控 ✅
- [ ] 已設定 Application Insights
- [ ] 已定義自訂指標
- [ ] 已設定警示規則
- [ ] 已建立儀表板
- [ ] 已實作健康狀態檢查
- [ ] 記錄保留原則

### 可靠性 ✅
- [ ] 多區域部署
- [ ] 備份與復原計畫
- [ ] 已實作斷路器
- [ ] 已設定重試原則
- [ ] 優雅降級
- [ ] 健康狀態檢查端點

### 成本管理 ✅
- [ ] 已設定預算警示
- [ ] 已調整資源規格
- [ ] Dev/已套用測試折扣
- [ ] 已購買保留執行個體
- [ ] 成本監控儀表板
- [ ] 定期檢視成本

### 合規性 ✅
- [ ] 符合資料落地要求
- [ ] 已啟用稽核記錄
- [ ] 已套用合規性原則
- [ ] 已實作安全性基準
- [ ] 定期進行安全性評估
- [ ] 事件回應計畫

## 效能基準

### 示意性的正式環境目標

這些是需協商並透過負載測試驗證的 SLO 範例，不是實測基準或保證值。回應延遲取決於模型/輸出長度；每月 Token 費用則取決於流量與價格，而不只取決於 Token 數量。

| 指標 | 目標 | 監控方式 |
|--------|--------|------------|
| <strong>回應時間</strong> | < 2 秒 | Application Insights |
| <strong>可用性</strong> | 99.9% | 正常運作時間監控 |
| <strong>錯誤率</strong> | < 0.1% | 應用程式記錄 |
| <strong>模型費用</strong> | < $500/月 (範例預算) | 成本管理 |
| <strong>並行使用者數</strong> | 1000+ | 負載測試 |
| <strong>復原時間</strong> | < 1 小時 | 災難復原測試 |

### 負載測試

以下是負載測試指令碼的介面草圖， <strong>您必須自行實作</strong>; 此儲存庫未提供 `scripts/load_test.py`。執行前，請在所選的負載測試工具中定義請求酬載、驗證、具代表性的工作負載、百分位數延遲/錯誤斷言及支出上限：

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

1. **從小規模開始，逐步擴展**: 從基本 SKU 開始，再根據實際使用情況擴充
2. <strong>監控所有項目</strong>: 從第一天起就建立全面的監控
3. <strong>自動化安全性</strong>: 使用基礎結構即程式碼，確保安全性設定一致
4. <strong>徹底測試</strong>: 在管線中納入 AI 專屬測試
5. <strong>規劃成本</strong>: 監控權杖用量，並及早設定預算警示

### 應避免的常見陷阱：

- ❌ 在程式碼中硬式編碼 API 金鑰
- ❌ 未設定適當的監控
- ❌ 忽略成本最佳化
- ❌ 未測試失敗情境
- ❌ 未進行健康情況檢查就部署

## AZD AI CLI 命令與延伸模組

AZD 包含越來越多的 AI 專屬命令與延伸模組，可簡化正式環境中的 AI 工作流程。這些工具彌合了 AI 工作負載從本機開發到正式部署之間的落差。

> **Foundry 正式推出更新 (2026-11-09):** 此 `microsoft.foundry` 套件組合已於 **1.0 / 正式推出** ，日期為 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。此工作流程請使用 **`azd >= 1.37.0`** 。下方保留先前的 `azd 1.37.2`、agents beta.23 和 evaluations beta.2 審查內容作為移轉歷史，並非目前的套件組合版本。這是文件/來源審查，並非實際部署驗證，也不表示所有選用延伸模組、API 或預覽功能都已正式推出。

### AZD AI 延伸模組

AZD 使用延伸模組系統新增 AI 專屬功能。請使用下列命令安裝及管理延伸模組：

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

**可用的 AI 延伸模組:**

| 延伸模組 | 用途 | 狀態 |
|-----------|---------|--------|
| `microsoft.foundry` | 安裝下列七個核心延伸模組的中繼套件；本身沒有命令群組 | 正式推出的 1.0 套件組合 |
| `azure.ai.agents` | `azd ai agent`：代理程式設定、本機執行與操作 | 已包含；獨立版本管理 |
| `azure.ai.connections` | `azd ai connection`：專案連線 | 已包含；獨立版本管理 |
| `azure.ai.inspector` | `azd ai inspector`：本機 Agent Inspector UI | 已包含；獨立版本管理 |
| `azure.ai.projects` | `azd ai project`：專案資源與模型部署 | 已包含；獨立版本管理 |
| `azure.ai.routines` | `azd ai routine`：排程與觸發程序 | 已包含；獨立版本管理 |
| `azure.ai.skills` | `azd ai skill`：可重複使用的行為準則 | 已包含；獨立版本管理 |
| `azure.ai.toolboxes` | `azd ai toolbox`：具版本管理的工具集合 | 已包含；獨立版本管理 |
| `azure.ai.evaluations` | 評估資料集、評估器、評估群組及執行 | 另行安裝/發行版 |
| `azure.ai.dataset` | 資料集註冊與版本管理 | 另行安裝/發行版 |
| `azure.ai.finetune` | Foundry 模型微調 | 另行安裝/發行版 |
| `azure.ai.models` | Foundry 自訂模型 | 另行安裝/發行版 |

仍支援個別安裝 `azure.ai.agents` ，並會安裝其相依項目；此套件組合是本課程正式推出工作流程的預設選項。套件組合正式推出不代表其元件的所有選用功能都已正式發行。請參閱 [延伸模組封裝與驗證](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ，並在使用前查看已安裝命令的說明。

> 請先使用 `azd update` 或適當的 [安裝/更新方法](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)升級核心 CLI，然後執行 `azd ext upgrade microsoft.foundry`。視需要使用下列命令更新另行安裝的 evaluations： `azd ext upgrade azure.ai.evaluations`。核心 CLI 沒有 `azd upgrade` 命令。請在正式環境自動化作業中記錄並審查獨立版本管理的延伸模組；升級不會自動移轉舊設定。

### 近期版本變更與修正

| 版本 | 對本課程的影響 |
|---------|------------------------------|
| `microsoft.foundry` 1.0 正式推出 (2026-11-05) | 預設使用七個延伸模組的套件組合，將代理程式/部署設定保留在 `azure.yaml`，使用 Agent Inspector 在本機測試，並上傳程式碼以供 Foundry 遠端建置。請另行安裝 evaluations，並在 CI 執行器上重新安裝所需的延伸模組。 |
| `azd 1.37.0` | 新增穩定的部署預覽 API，並修正編輯延伸模組時會改寫不相關的 `azure.yaml` 設定的問題。 |
| `azd 1.37.1` | 修正 Ctrl+C 在延伸模組間傳遞的問題，並將取消/逾時與一般失敗區分開來。 |
| `azd 1.37.2` | 改善佈建驗證：重大警告預設為 <strong>否</strong>, ，在無人值守執行時若未確認則會失敗，取消作業也會略過佈建後掛鉤。啟用該 Alpha 功能時，也會修正 Deployment Stacks 拒絕清單中未解析的環境值。 |
| Agents `beta.22` | 將評估移轉至 `azd ai eval`，將最佳化改用正式推出的 v1 API，要求使用複數形式的 `toolboxes`，並將受控執行環境、語音及長時間執行功能的預覽啟用設定分開。修正環境專屬模型選取與工具箱驗證問題。 |
| Agents `beta.23` | 公開 `init --harness`；修正 A2A 0.3 回答輸出、跨基礎結構層的無效提示代理程式路徑/模組、啟用逾時診斷，以及持續顯示的開發人員 RBAC 警告。 |
| Evaluations `beta.2` | 要求使用駝峰式大小寫的評估設定，新增靜態/模擬對話撰寫與明確指定的本機檔案來源，並修正資料集身分識別/版本處理、品質關卡計數及失敗執行的診斷。 |

代理程式啟用逾時 <strong>不</strong> 代表部署失敗：重試前請檢查嘗試啟用的版本及其狀態。即使佈建成功，開發人員 RBAC 警告仍可能存在；以該開發人員身分呼叫之前，請先解決缺少的存取權。

上述 Beta 版本列說明較早的修正與移轉界限，並非要求新專案固定使用那些版本。

來源： [Foundry 正式推出公告](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD 發行版本](https://github.com/Azure/azure-dev/releases), [agents beta.23 發行版本](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 移轉指南](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)，以及 [evaluations beta.2 發行版本](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**套件組合中的 `skills` 和 `connections` 延伸模組是什麼?**

它們隨核心套件組合安裝，但用途不同：

- **`azure.ai.skills`** — <strong>技能</strong> 將可重複使用的代理程式行為準則封裝起來。請在代理程式之間共用已審查的指示，而非複製指示。技能本身不會實作工具或授予資料存取權；請使用工具箱和應用程式碼執行工具。
- **`azure.ai.connections`** — <strong>連線</strong> 是從 Foundry 專案連至代理程式所需外部資源的受控連結，該資源可以是資料來源 (例如 Azure AI Search)、工具端點或其他服務。連線集中管理代理程式存取資料的 <em>位置</em> 與 <em>方式</em> ，讓認證和端點保存在同一個受控位置，而不是散落在程式碼中。

部署第一個代理程式時，不需要設定套件組合中的每項功能。代理程式共用行為準則時使用技能，共用外部資源時使用連線。

### 使用下列命令初始化代理程式專案： `azd ai agent init`

此 `azd ai agent init` 命令會建立 Microsoft Foundry 代理程式專案的基本架構。若要取得使用 Python 3.13 以上版本和目前版本 uv 的可執行程式碼部署範例，請遵循 [正式推出的託管代理程式逐步解說](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)。下列命令則示範如何採用 <strong>您自己的</strong> 目前 `azure.yaml` 專案範本；本課程未提供指定名稱的本機範本：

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
| `-t, --template` | 指向 `azure.yaml` 專案文件的路徑或支援的 GitHub URI |
| `-p, --project-id` | azd 環境中現有的 Microsoft Foundry 專案 ID |
| `-s, --src` | 產生的代理程式來源目錄，或採用專案時的目標目錄 |
| `--deploy-mode code` | 上傳原始碼供 Foundry 遠端建置，而非建置本機容器 |
| `--model-deployment` | 初始化時重複使用指定名稱的現有模型部署 |
| `--kind` | 初始化 `hosted`, `prompt`或預覽版 `prompt-voice` 代理程式 |
| `--harness` | 適用於 `--kind prompt`的選用執行環境；需要啟用其預覽功能 |
| `-e, --environment` | 要使用的 azd 環境 |

`--manifest`/`-m` 是已淘汰的別名，對應 `--template`/`-t`；重新命名旗標不會將舊資訊清單轉換成目前的專案文件。 `--host containerapp` 不是目前的代理程式初始化旗標。一般 Container Apps 應用程式請使用 `azd init --template` ，並搭配宣告了下列項目的範本： `host: containerapp`.

對於恰好包含一個 `azure.ai.project` 服務的現有專案， `azd ai agent add support-agent --file ./agents/support-agent.yaml` 會新增或更新直接代理程式定義，而不會佈建或部署。執行階段命令會拒絕舊式隱含 `agent.yaml`/AgentManifest 及巢狀服務 `config:` 定義；請將其移轉至目前的 `azure.ai.agent` 服務。當 init 顯示 `cd` 後續步驟時，請先執行該步驟，再執行 `azd up`：init 不會變更您的殼層目錄。

<strong>正式環境提示</strong>: 使用 `--project-id` 直接連線至現有 Foundry 專案，從一開始就讓代理程式碼與雲端資源保持連結。

#### 選用預覽功能

受控執行環境、語音及長時間執行呼叫各自預設為停用。請只在 **殼層/CI 行程環境中設定所需功能的開關**, ，不要使用 `azd env set`:

| 功能 | 行程環境變數 |
|---------|------------------------------|
| 受控執行環境 (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| 語音 (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| 長時間執行呼叫 | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

例如，在執行相關命令前，於 Bash 中使用 `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` 或在 PowerShell 中使用 `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` 。啟用一個開關不會啟用其他開關。所有預覽開關與限制請參閱 [已發行的 agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) 。

### 管理代理程式生命週期

套件組合中的 `azure.ai.agents` 延伸模組支援本機測試及已部署代理程式的操作。請另行安裝 `azure.ai.evaluations` 以衡量品質：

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

**生命週期概覽:**

| 階段 | 命令 | 正式環境用途 |
|-------|---------|----------------|
| 本機測試 | `azd ai agent run`，然後 `azd ai agent invoke --local "Test prompt"` | 部署前檢查要求與回應；Azure 模型呼叫仍會產生費用 |
| 部署 | `azd deploy` | 在程式碼模式下，於 Foundry 遠端建置上傳的原始碼 |
| 測試 | `azd ai agent invoke` | 發行前驗證回應並測量延遲 |
| 診斷 | `azd ai agent doctor`, `azd ai agent monitor --follow` | 檢查設定/權限並串流代理程式記錄 |
| 檢查 | `azd ai agent endpoint show` | 審查端點驗證/設定；及早發現重大變更 |
| 衡量 | `azd ai eval init`, `generate`, `run start` | 定義、部署並執行可重複的評估 |
| 改善 | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 重複使用相容的評估來最佳化代理程式 |
| 復原 | `azd ai agent code download` | 擷取完全相同的已部署原始碼，以供稽核/回復 |
| 淘汰 | `azd ai agent delete --force` | 妥善移除代理程式及其版本 |

> 執行 `azd ai agent --help` 以檢查已安裝版本中的命令。套件組合已正式推出；受獨立控制的預覽功能仍須選擇啟用。清理前，請區分刪除代理程式與刪除專案： `azd down` 會刪除新建專案的資源群組，但會保留重複使用的專案資源。請遵循 [清理指引](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` 支援託管、提示和語音代理程式，但端點更新僅支援託管代理程式；不支援工作流程代理程式。程式碼下載及上述託管代理程式淘汰範例並非適用於所有代理程式類型的通用操作。

#### 評估移轉與品質檢查

從 agents **1.0.0-beta.22 (2026-10-23)**, 開始，舊版 `azd ai agent eval` 命令會提供移轉指引，取代先前的評估工作流程。請勿複製舊的 `eval generate --dataset ...` 範例：評估功能現在位於 **`azd ai eval`**.

在已初始化的代理程式專案中，請使用 `azd auth login`確認所選環境/Foundry 專案，並安裝 `azure.ai.evaluations`。模型評分需要部署評審模型；生成和對話模擬可能需要各自選擇模型，並產生額外費用。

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

在 GA 公告的範例中，請選取 <strong>資料集與評估器</strong> 和 <strong>回合</strong> 進行生成，然後在初始化期間選取這些已審核的資產和評審模型。請依照顯示的後續步驟操作，不要假設生成的資產已經註冊。您也可以針對現有且已審核的資料集/和評分規準進行初始化，而不生成新資料。評估組態通常位於 `evals/azure.eval.yaml`，並由 `azure.ai.eval` 服務在 `azure.yaml`中參照。索引鍵採用 **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)；舊版 snake_case 組態索引鍵會遭到拒絕。參照組態內的路徑是相對於該檔案，而非存放庫根目錄。

進行對話評估時，請選擇 <strong>靜態</strong> ，在不叫用代理程式的情況下為已完成的逐字稿評分；或選擇 <strong>模擬</strong> ，根據情境種子生成對話。模擬需要代理程式目標、模擬器模型，以及另外選擇的評審模型。對於無人值守的命令，請提供 `azd ai eval init --help` 和 `azd ai eval generate --help`列出的輸入；不要假設生成模型也會是評審模型或模擬器模型。

對於 CI，請使用 `azd ai eval run start --help` (`--fail-on`) 設定明確的品質原則，並將主機非零結束碼視為失敗。執行完成不代表品質自動通過。請檢查失敗的/錯誤列和診斷資訊；結果數量遺漏或不一致不能作為成功的證據。已註冊的資料集會保留其服務識別碼/和版本； `--max-samples` 無法對已註冊的資料集進行子集篩選。請刻意發布較小的資料集，或使用支援的本機檔案來源。

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

通過率閘門以通過的測試案例數除以測試案例總數計算；失敗、錯誤、略過及其他未通過的列都會拉低通過率。請勿將閘門與 `--no-wait`合併使用，因為該選項會在取得判定前返回。

#### 最佳化組態遷移

最佳化現在使用 GA v1 API。若要在新的工作流程中重複使用相容的 **以回合為層級、以資料集為基礎的** 評估：

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` 會選取評估； `--eval-config` 會選取其組態檔 (包括以檔案為基礎的定義). `--config` 則改為接收 **獨立的最佳化 API 要求** ，格式為 YAML 或 JSON。請勿傳入舊版代理程式 `eval.yaml` 或新版 `azure.eval.yaml` 給 `--config`，也不要將 `--config` 與 `--eval`/`--eval-config`合併使用。對話、以追蹤記錄為基礎，或模擬評估，無法與以資料集為基礎的最佳化捷徑互換；這些情境請使用受支援的最佳化要求格式。套用或部署候選項目前，請先審查。

請參閱 [已審核版本的評估參考文件](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) 以及 [已審核版本的最佳化命令來源](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ，查看確切選項。

#### 唯讀代管代理程式部署預覽

對於已綁定 Foundry 且具有統一 `azure.ai.agent` 服務的現有環境 `kind: hosted`，請在部署前比較支援的組態：

```bash
azd deploy <service-name> --preview --no-prompt
```

此預覽不會部署代理程式，也不是完整的基礎結構/安全性差異檢查：提示/語音/工作流程代理程式、舊版組態配置，以及部分代管設定均不在其支援範圍內。 `unknown` 結果 `azd ai agent deploy` 不能視為部署核准。沒有獨立的 `--dry-run` 或代理程式命令；請使用核心部署工作流程。

### 模型內容通訊協定 (MCP) 搭配 `azd mcp`

AZD 內建 MCP 伺服器支援 (Alpha 版)，可讓 AI 代理程式和工具透過標準化通訊協定與 Azure 資源互動：

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP 伺服器會向 AI 驅動的開發工具公開您的 azd 專案內容，包括環境、服務和 Azure 資源。這項功能可讓您：

- **AI 輔助部署**: 讓程式設計代理程式查詢專案狀態並觸發部署
- <strong>資源探索</strong>: 讓 AI 工具探索專案使用的 Azure 資源
- <strong>環境管理</strong>: 讓代理程式在開發/暫存/和正式環境之間切換

### 使用以下項目產生基礎結構 `azd infra generate`

對於正式環境的 AI 工作負載，您可以產生並自訂基礎結構即程式碼，而不是依賴自動佈建：

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

支援情況取決於專案/主機和已安裝的提供者；這不是能對任意 Azure 資源進行反向工程的一般命令，也不保證會同時產生 Bicep 和 Terraform。請執行 `azd infra generate --help` 並檢查產生的格式。在支援的情況下，將 IaC 寫入磁碟可讓您：
- 在部署前審查和稽核基礎結構
- 新增自訂安全性原則 (網路規則、私人端點)
- 整合現有的 IaC 審查流程
- 將基礎結構變更與應用程式程式碼分開進行版本控制

### 正式環境生命週期掛勾

AZD 掛勾可讓您在部署生命週期的每個階段插入自訂邏輯，這對正式環境的 AI 工作流程至關重要：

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

**AI 工作負載建議的正式環境掛勾:**

| 掛勾 | 用途 |
|------|----------|
| `preprovision` | 驗證 AI 模型容量的訂用帳戶配額 |
| `postprovision` | 確認私人連線能力和必要的資源輸出 |
| `predeploy` | 執行 AI 安全性測試、驗證提示範本 |
| `postdeploy` | 對代理程式回應執行冒煙測試、確認模型連線能力 |

### CI/CD 管線組態

先在本機驗證專案，並成功完成一次 `azd up`。接著使用 `azd pipeline config` 透過安全的 Azure 驗證，將其連線至 GitHub Actions 或 Azure Pipelines：

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

此命令會：
- 建立或設定管線識別；請檢查產生的角色範圍/和權限，不要假設其遵循最低權限原則
- 設定同盟認證 (不儲存任何祕密)
- 產生或更新管線定義檔
- 在 CI 中設定必要的環境變數/CD 系統

#### 逐步指南：建立您的第一個 GitHub Actions 管線

以下將完整說明如何將可運作的 azd 專案設定為在每次推送時自動部署。

**1. 確認您的專案已放在 GitHub 上**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. 執行管線組態設定**

```bash
azd pipeline config --provider github
```

azd 會以互動方式：
- 詢問要使用哪個 Azure 訂用帳戶和環境
- 建立 Entra <strong>應用程式註冊和服務主體</strong> 供管線使用
- 設定 **同盟認證 (OIDC)**—讓 GitHub 使用短效權杖向 Azure 驗證，並且 <strong>不儲存任何祕密</strong>
- 將必要的 <strong>變數</strong> 推送至您的 GitHub 存放庫 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. 了解產生的工作流程**

對於支援的範本，請設定/review `.github/workflows/azure-dev.yml`。以下 Foundry 範例保留簽出、OIDC 登入和目標環境設定，並在執行程式的工作環境中安裝 GA 套件與評估功能。請加入應用程式所需的工具鏈和基礎結構提供者需求；若使用 Terraform，請保留其產生的設定、遠端狀態和驗證步驟。請選擇並固定使用經審核且不低於 1.37.0 的 AZD 版本；此範例使用公告中的最低版本。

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

評估步驟需要已提交至存放庫的 `evals/azure.eval.yaml`、在 `azure.yaml`中的服務參照、已審核且不含機密的測試資產，以及管線存取所參照資料集、評估器和模型部署的權限。請先設定 `quality` 評估，再啟用此步驟；若專案不使用評估功能，請同時省略此步驟和評估功能安裝。執行完成本身不是品質閘門：此範例要求所有案例中至少有 90% 通過。

每個階段請使用不同的 AZD 環境，並設定適當的核准。並行群組只會將此工作流程中的執行序列化，不會涵蓋其他工具或存放庫對同一代理程式所做的更新。請授予管線識別必要的資源和 Foundry 權限，並將必要的執行階段認證存放在祕密中，而非提交至組態。請參閱 [完整的 Foundry CI/CD 指南](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) ，了解提供者特定需求。

**4. 驗證是否正常運作**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

開啟 GitHub 存放庫中的 **Actions** 索引標籤，並觀察工作流程執行 `azd provision` 和 `azd deploy` 自動執行。

> **同盟認證的重要性:** 舊版管線會將用戶端祕密儲存在 GitHub 中。OIDC 同盟認證可完全移除此祕密：GitHub 會在執行階段要求短效權杖，更安全，也不需要輪替或擔心外洩。這是 `azd pipeline config` 所設定的預設值。

> **祕密與變數:** 非敏感識別碼 (`AZURE_CLIENT_ID`等) 放入存放庫 <strong>變數</strong>. 如果您的應用程式確實需要在建置時使用祕密，請將其新增為 GitHub <strong>祕密</strong> ，並使用 `${{ secrets.NAME }}`參照；但在執行階段，請優先使用 Key Vault 和受控識別 (（請參閱 [第 3 章](../chapter-03-configuration/authsecurity.md)).

**使用管線組態設定正式環境工作流程:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### 逐步指南：Azure DevOps Pipelines

偏好使用 Azure DevOps 而非 GitHub Actions？azd 原生支援 `azdo` 提供者。流程幾乎相同：azd 會產生管線檔案、建立服務連線並設定驗證。

**1. 確認您有 Azure DevOps 專案**

您需要一個組織和專案，網址位於 `https://dev.azure.com/<your-org>`。請產生個人存取權杖 (PAT) ，並授予 **建置 (讀取與執行)**, **程式碼 (讀取與寫入)**, 以及 **服務連線 (讀取、查詢與管理)** 範圍；azd 會提示您輸入。

**2. 設定管線**

```bash
azd pipeline config --provider azdo
```

azd 會：
- 詢問您的 Azure DevOps 組織和專案
- 建立 (或重複使用) 一個 <strong>服務連線</strong> ，透過服務主體連線至 Azure
- 設定 **工作負載識別同盟 (OIDC)** 因此不會儲存用戶端祕密
- 設定管線定義 (通常 `.azdo/pipelines/azure-dev.yml`) 會使用專案的管線範本

**3. 檢查產生的管線**

使用專案產生的管線，其中包括 **Azure 服務連線和 AZD 驗證步驟**. 官方的 [Azure Pipelines 設定指南](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) 展示了以下安裝程式片段；這只是 <strong>安裝程序</strong>, ，不是可執行且已驗證的部署工作流程：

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

如果您的組織尚未提供該工作，請安裝 AZD Azure DevOps 擴充功能。對於 Foundry 工作，請確認使用 AZD 1.37.0 以上版本，並在執行程式上安裝 `microsoft.foundry` ，若需要評估功能，還要安裝 `azure.ai.evaluations` 。請勿複製缺少驗證的純 `azd provision`/`azd deploy` Shell 步驟：即使已設定服務連線，也不代表每個程序都會自動登入 AZD。請依照產生範本中的 OIDC 登入和已授權工作內容操作，並提供所選環境的/訂用帳戶/和位置。

**4. 變數的來源**

azd 會將環境值 (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) 以 <strong>變數群組</strong> 的形式儲存在 Azure DevOps，讓管線讀取。您可以在 **管線 → 程式庫**.

> **與 GitHub 一樣，OIDC 也有相同優點:** ： `azdo` 提供者也會依預設設定工作負載識別同盟，因此服務連線不會儲存用戶端祕密；Azure DevOps 會在執行階段交換短效權杖。只有在您的組織目前無法使用 OIDC 時，才傳入 `--auth-type client-credentials` 。

**5. 執行**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

在 Azure DevOps 中開啟 <strong>管線</strong> 以觀察 `azd provision` 和 `azd deploy` 執行情況。

### 使用以下項目新增元件 `azd add`

逐步將 Azure 服務新增至現有專案：

```bash
# Add a new service component interactively
azd add
```

這對擴展正式環境 AI 應用程式特別實用，例如在現有部署中新增向量搜尋服務、新的代理程式端點或監視元件。

## 其他資源

- **Azure Well-Architected Framework**: [AI 工作負載指南](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry 文件**: [官方文件](https://learn.microsoft.com/azure/ai-studio/)
- <strong>社群範本</strong>: [Azure 範例](https://github.com/Azure-Samples)
- **Discord 社群**: [#Azure 頻道](https://discord.gg/microsoft-azure)
- **Azure 代理程式技能**: [microsoft/skills.sh 上的 github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - 可重複使用的 Azure AI、Foundry、部署、成本最佳化和診斷代理程式技能。可在編輯器中安裝：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 8 章－正式環境與企業模式
- **⬅️ 上一章**: [第 7 章：疑難排解](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 相關內容**: [AI 工作坊實驗室](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 課程完成**: [AZD 初學者指南](../../README.md)

<strong>請記住</strong>：正式環境中的 AI 工作負載需要仔細規劃、監控及持續最佳化。請從這些模式著手，並根據您的特定需求進行調整。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->