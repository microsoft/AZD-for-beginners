# 使用 AZD 的生產環境 AI 工作負載最佳實踐

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 8 章 - 生產環境與企業模式
- **⬅️ 上一章**: [第 7 章：疑難排解](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 亦相關**: [AI 工作坊實驗室](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 課程完成**: [AZD 初學者指南](../../README.md)

## 概覽

本指南說明如何使用 Azure Developer CLI (AZD)設計生產環境 AI 模式。這是一份設計參考，並非可部署的應用程式或生產環境認證。

**範例範圍:** 除非明確說明為完整內容，否則 Bicep 片段均假設參數和所參照的資源已在包含它的範本中定義。片段省略了主機映像/方案、身分識別、角色指派、DNS、輸出及其他必要整合。YAML 服務路徑和 hook/測試指令碼僅為示意檔案，需在 <strong>你自己的應用程式</strong>; 中建立；本課程不會提供這些檔案。請以可正常運作的 AZD 範例為基礎，編譯完整的基礎結構，並在隔離環境中測試後才部署至生產環境。

## 涵蓋的主要挑戰

常見的生產環境考量包括多服務部署、身分識別與密碼管理、擴展、成本控制和監視。本文並未聲稱這些問題的實際發生率。

## 生產環境 AI 架構模式

### 模式 1：微服務 AI 架構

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

### 模式 2：事件驅動 AI 處理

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

這只會建立命名空間片段，不會建立中樞、佇列、訂閱或 Function 觸發程序。可執行的 Function 亦需要託管方案、執行階段/儲存體設定、附加的身分識別、RBAC 和網絡存取權。Key Vault 參考需要具備讀取密碼的權限；端點 URL 本身並非憑證。

## 了解 AI 代理程式的健康狀況

傳統網絡應用程式出現故障時，症狀通常很明顯：頁面無法載入、API 傳回錯誤，或部署失敗。AI 應用程式也可能出現上述所有問題，但亦可能以較隱晦的方式失常，而不會產生明顯的錯誤訊息。

本節協助你建立監視 AI 工作負載的思維模型，讓你在情況不如預期時知道該從何處着手。

### 代理程式健康狀況與傳統應用程式健康狀況的分別

傳統應用程式也可能出現不易察覺的正確性問題。除了常見的可用性和正確性問題，AI 代理程式還會帶來非確定性的回應品質問題。可從兩個層面思考代理程式的健康狀況：

| 層面 | 監察項目 | 查看位置 |
|-------|--------------|---------------|
| <strong>基礎結構健康狀況</strong> | 服務是否正在執行？資源是否已佈建？端點是否可連線？ | `azd monitor`、Azure 入口網站的資源健康狀況、容器/應用程式記錄 |
| <strong>行為健康狀況</strong> | 代理程式是否準確回應？回應是否及時？模型呼叫是否正確？ | Application Insights 追蹤、模型呼叫延遲指標、回應品質記錄 |

基礎結構健康狀況並不陌生——任何 azd 應用程式都一樣。AI 工作負載新增的層面是行為健康狀況。

### AI 應用程式表現不如預期時該查看的位置

如果 AI 應用程式沒有產生預期結果，以下是概念性檢查清單：

1. **先檢查基本項目.** 應用程式是否正在執行？能否連線至相依項目？請像檢查任何其他應用程式一樣，檢查 `azd monitor` 及資源健康狀況。
2. **檢查模型連線.** 應用程式是否成功呼叫 AI 模型？模型呼叫失敗或逾時，是 AI 應用程式問題最常見的原因，並會顯示在應用程式記錄中。
3. **安全地檢查輸入內容和接地資訊.** 錯誤答案可能源於擷取、指示、模型限制或工具執行。請使用受存取控制並經過遮蔽的診斷資料；不要在生產環境中啟用不加區分的提示詞/和回應記錄。
4. **檢視回應延遲.** AI 模型呼叫比一般 API 呼叫慢。如果應用程式反應遲緩，請檢查模型回應時間是否增加——這可能表示發生節流、容量限制或區域層級的擁塞。
5. **留意成本訊號.** Token 使用量或 API 呼叫次數突然飆升，可能表示存在迴圈、提示詞設定錯誤或重試過多。

你不必立即精通可觀測性工具。重點是 AI 應用程式多了一層需要監視的行為，而 azd 內建的監視功能 (`azd monitor`) 可作為調查這兩個層面的起點。

---

## 安全最佳實踐

### 1. 零信任安全模型

<strong>實作策略</strong>:
- 服務對服務通訊一律需要驗證
- 所有 API 呼叫均使用受控識別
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

指派執行階段身分識別 `Key Vault Secrets User` 並在適當的範圍內將其附加至主機； `enableRbacAuthorization` 本身不會授予任何存取權。建議使用 OpenAI 受控識別驗證搭配 `disableLocalAuth: true`。選用的金鑰密碼只適用於刻意啟用金鑰的帳戶，而佈建主體亦需要具備寫入密碼的權限。

### 3. 網絡安全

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

私人端點亦需要私人 DNS 區域群組、/VNet 連結和應用程式 VNet 整合。它們不會自動封鎖公用存取：驗證私人連線和部署存取權後，請明確停用 AI 帳戶的公用網絡存取。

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

**用於 AI 回應的 Redis 快取**:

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

Azure Cache for Redis Basic/Standard/Premium 已進入 [退役階段](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)。新設計應使用 Azure Managed Redis，並採用其文件所述的 SKU、身分識別和 TLS 設定，而不要將這項舊版資源直接複製到新的生產系統。連接字串一行只是無法運作的佔位符，並非憑證。請按授權、模型/指示和擷取版本劃分快取金鑰，並設定到期時間；只按查詢共用快取，可能會暴露其他使用者的資料。

### 3. 負載平衡和流量管理

**具備 WAF 的 Application Gateway**:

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

這只是部分閘道資源：實際部署還需要閘道子網路、/IP 設定、前端 IP 和連接埠、TLS 接聽程式、/憑證、後端 HTTP 設定、/探查、路由規則和優先次序，以及經審核的 WAF 原則。TLS 主機名稱、/SNI 和驗證必須與 Container App 後端相符。

## 💰 成本最佳化

### 1. 資源規格調整

<strong>依環境設定</strong>:

這些名稱是 <strong>示意性的自訂範本輸入項目</strong>, 並非 AZD 自動設定。請先將各項對應至 `infra/main.parameters.json`/Bicep 和主機設定。例如，RAG 範例使用 `AZURE_SEARCH_SERVICE_SKU` 和 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`，而非以下通用名稱。請在實際資源中，為 Container Apps 記憶體指定受支援的單位，例如 `1Gi` 。請使用 `azd up` 或 `azd provision`; `azd deploy` 只用並不會套用 Bicep 變更。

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

### 2. 成本監視和預算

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

請替換範例收件者，並檢查範圍/權限。預算警示使用延遲的帳單資料，並不會強制設定支出上限。

### 3. Token 使用量最佳化

**OpenAI 成本管理**:

這只是用於 UI 預覽的字元數估算方法， <strong>並非</strong> 模型 Token 限制驗證器。生產程式碼必須使用適用於已部署模型的 Tokenizer，並將系統指示、工具結構描述、對話記錄和輸出預算納入考量。如果使用者訊息超出大小限制，應予以拒絕，而非靜默截斷。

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

## 監視與可觀測性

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

### 2. AI 專用監視

**AI 指標自訂儀表板**:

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

此 JSON 是由應用程式自行定義的示意內容，並非可匯入的 Azure 入口網站儀表板結構描述。Token/成本查詢需要應用程式發出完全相同的自訂指標；AZD 不會建立這些指標。請按實際模型端點調整相依性篩選條件/Span 名稱。

### 3. 健康狀況檢查和運作時間監視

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

## 災難復原與高可用性

上述測試假設已存在 App Service `webApp` 和 Application Insights 資源。標準可用性測試需要付費，並要求端點可連線；僅限私人存取的應用程式需要合適的私人監視設計。URL ping 測試已棄用；請使用 [標準可用性測試](https://learn.microsoft.com/azure/azure-monitor/app/availability).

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

環境變數不會選擇資源位置。IaC 必須佈建不同區域的主機，並使用 `resourceName` 或 `azd-service-name` 標籤連接各項服務。Traffic Manager 範例採用 **獨立的 App Service 拓撲** (`primaryAppService`/`secondaryAppService`)，並非用於 Container Apps 宣告的路由。Container Apps 需要經適當設定的外部端點、/Front Door、TLS、/自訂網域路由和健康狀況探查。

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

Key Vault 本身不會備份任何內容。請使用 <strong>適用於特定工作負載且受支援的原則和備份執行個體</strong>, 來源權限、保留期和還原測試，並參照 [Azure 備份支援矩陣](https://learn.microsoft.com/azure/backup/backup-support-matrix)。Azure 託管的 OpenAI 模型部署沒有通用的 Azure 備份原則。請將基礎結構和/模型部署定義保存在原始碼控制中；使用各個後端服務所支援的備份和/匯出功能，保護上傳的文件、應用程式資料和微調成品。請明確定義並測試 RPO/和 RTO。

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

這是工作流程中的 <strong>僅供測試部分</strong> ，並假設你已建立 `requirements.txt`, `tests/`及兩個安全性指令碼。請加入已驗證的 OIDC 佈建和/部署工作，取自 [CI/CD 管道設定](#cicd-pipeline-configuration)，並設定 `needs: test`、受信任的推送/和手動觸發程序，以及受保護的 GitHub 環境。請勿使用雲端憑證部署不受信任的提取要求程式碼。全新執行器沒有已選取的本機 AZD 環境；請提供環境、/訂用帳戶、/位置輸入項目，並使用 `azd auth login`，而非只使用 `azure/login`.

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

預期結果：只有在所有預期類型都存在，且指定的模型部署已完成佈建時，才會以零結束碼結束並顯示完成訊息。這會檢查資源清單、/佈建狀態， <strong>而非</strong> 資源健康狀況、確切拓撲、RBAC、網絡連線能力或模型行為。請按架構調整預期類型，再另外執行已驗證的應用程式就緒狀況測試。

## 生產環境就緒檢查清單

### 安全性 ✅
- [ ] 所有服務均使用受控識別
- [ ] 密碼儲存在 Key Vault
- [ ] 已設定私人端點
- [ ] 已實作網絡安全群組
- [ ] 採用最低權限的 RBAC
- [ ] 公用端點已啟用 WAF

### 效能 ✅
- [ ] 已設定自動調整
- [ ] 已實作快取
- [ ] 已設定負載平衡
- [ ] 靜態內容使用 CDN
- [ ] 資料庫連線集區
- [ ] Token 使用量最佳化

### 監視 ✅
- [ ] 已設定 Application Insights
- [ ] 已定義自訂指標
- [ ] 已設定警示規則
- [ ] 已建立儀表板
- [ ] 已實作健康狀況檢查
- [ ] 記錄保留原則

### 可靠性 ✅
- [ ] 多區域部署
- [ ] 備份與復原計劃
- [ ] 已實作斷路器
- [ ] 已設定重試原則
- [ ] 妥善降級
- [ ] 健康狀況檢查端點

### 成本管理 ✅
- [ ] 已設定預算警示
- [ ] 已調整資源規格
- [ ] Dev/已套用測試折扣
- [ ] 已購買保留執行個體
- [ ] 成本監視儀表板
- [ ] 定期檢視成本

### 合規性 ✅
- [ ] 符合資料駐留要求
- [ ] 已啟用稽核記錄
- [ ] 已套用合規性原則
- [ ] 已實作安全性基準
- [ ] 定期進行安全評估
- [ ] 事件回應計劃

## 效能基準

### 示意性生產環境目標

這些是需要協商並透過負載測試驗證的 SLO 範例，並非實測基準或保證值。回應延遲取決於模型/輸出長度；每月 Token 支出則取決於流量和價格，而非單靠 Token 數量。

| 指標 | 目標 | 監視方式 |
|--------|--------|------------|
| <strong>回應時間</strong> | < 2 秒 | Application Insights |
| <strong>可用性</strong> | 99.9% | 運作時間監視 |
| <strong>錯誤率</strong> | < 0.1% | 應用程式記錄 |
| <strong>模型支出</strong> | < $500/月 (預算範例) | 成本管理 |
| <strong>並行使用者</strong> | 1000+ | 負載測試 |
| <strong>復原時間</strong> | < 1 小時 | 災難復原測試 |

### 負載測試

以下是負載測試指令碼的介面草圖 <strong>你必須自行實作</strong>; 此儲存庫不提供 `scripts/load_test.py`。執行前，請在所選的負載測試工具中定義請求負載、驗證方式、具代表性的工作負載、百分位延遲/錯誤斷言及支出上限：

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

### 社群的主要建議：

1. **從小規模開始，逐步擴展**: 從基本 SKU 開始，並根據實際使用量逐步擴展
2. <strong>監察所有項目</strong>: 從第一天起設置全面的監察
3. <strong>自動化安全措施</strong>: 使用基礎架構即程式碼，確保安全措施一致
4. <strong>徹底測試</strong>: 在流程中加入 AI 專用測試
5. <strong>規劃成本</strong>: 監察 token 用量並及早設置預算警報

### 應避免的常見陷阱：

- ❌ 在程式碼中硬編碼 API 金鑰
- ❌ 未設置適當的監察
- ❌ 忽略成本優化
- ❌ 未測試故障情境
- ❌ 部署時沒有健康檢查

## AZD AI CLI 命令及擴充功能

AZD 包含越來越多 AI 專用命令及擴充功能，可簡化正式環境中的 AI 工作流程。這些工具銜接了 AI 工作負載的本機開發與正式環境部署。

> **Foundry GA 更新 (2026-11-09):** 此 `microsoft.foundry` 套件已推出 **1.0 / 正式版** ，日期為 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。此工作流程請使用 **`azd >= 1.37.0`** 。下方保留了較早前的 `azd 1.37.2`、agents beta.23 及 evaluations beta.2 審查，作為遷移歷史，而非目前的套件版本。這是文件/來源審查，並非實際部署驗證，也不代表所有可選擴充功能、API 或預覽功能均已正式推出。

### AZD AI 擴充功能

AZD 使用擴充系統新增 AI 專用功能。使用以下命令安裝及管理擴充功能：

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
| `microsoft.foundry` | 安裝以下七個核心擴充功能的中繼套件；本身沒有命令群組 | GA 套件 1.0 |
| `azure.ai.agents` | `azd ai agent`：代理設定、本機執行及操作 | 已包含；獨立管理版本 |
| `azure.ai.connections` | `azd ai connection`：專案連線 | 已包含；獨立管理版本 |
| `azure.ai.inspector` | `azd ai inspector`：本機 Agent Inspector 使用者介面 | 已包含；獨立管理版本 |
| `azure.ai.projects` | `azd ai project`：專案資源及模型部署 | 已包含；獨立管理版本 |
| `azure.ai.routines` | `azd ai routine`：排程及觸發器 | 已包含；獨立管理版本 |
| `azure.ai.skills` | `azd ai skill`：可重用的行為準則 | 已包含；獨立管理版本 |
| `azure.ai.toolboxes` | `azd ai toolbox`：具版本管理的工具集合 | 已包含；獨立管理版本 |
| `azure.ai.evaluations` | 評估資料集、評估器、評估群組及執行 | 獨立安裝/發行版 |
| `azure.ai.dataset` | 資料集註冊及版本管理 | 獨立安裝/發行版 |
| `azure.ai.finetune` | Foundry 模型微調 | 獨立安裝/發行版 |
| `azure.ai.models` | Foundry 自訂模型 | 獨立安裝/發行版 |

仍支援單獨安裝 `azure.ai.agents` ，並會安裝其相依套件；此套件是本課程 GA 工作流程的預設選擇。套件正式推出並不保證其元件的可選功能均已正式推出。使用前請參閱 [擴充功能封裝及驗證](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ，並檢查已安裝命令的說明。

> 先使用 `azd update` 或適當的 [安裝/更新方法](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)升級核心 CLI，然後執行 `azd ext upgrade microsoft.foundry`。如有需要，使用以下命令更新獨立安裝的 evaluations： `azd ext upgrade azure.ai.evaluations`。核心 CLI 沒有 `azd upgrade` 命令。在正式環境自動化流程中記錄並審查獨立管理版本的擴充功能；升級不會自動遷移舊設定。

### 近期版本變更及修正

| 版本 | 對本課程的影響 |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | 預設使用包含七個擴充功能的套件，將代理/部署設定保留在 `azure.yaml`，使用 Agent Inspector 在本機測試，並上傳程式碼以供 Foundry 遠端建置。獨立安裝 evaluations，並在 CI 執行器上重新安裝所需的擴充功能。 |
| `azd 1.37.0` | 新增穩定的部署預覽 API，並修正編輯擴充功能時改寫無關 `azure.yaml` 設定的問題。 |
| `azd 1.37.1` | 修正跨擴充功能傳遞 Ctrl+C 的問題，並區分取消/逾時與一般失敗。 |
| `azd 1.37.2` | 改善佈建驗證：嚴重警告預設為 <strong>否</strong>, ，在無人值守執行時未經確認便會失敗，而取消操作會跳過佈建後掛鈎。亦修正在啟用該 Alpha 功能時，Deployment Stacks 拒絕清單中未解析的環境值問題。 |
| Agents `beta.22` | 將評估遷移至 `azd ai eval`，將最佳化改用 GA v1 API，要求使用複數形式的 `toolboxes`，並將受管理執行環境、語音及長時間執行的預覽功能選用設定分開。修正特定環境的模型選擇及工具箱驗證問題。 |
| Agents `beta.23` | 公開 `init --harness`；修正 A2A 0.3 答案輸出、無效的提示代理路徑/跨基礎架構層的模組、啟用逾時診斷及持續顯示的開發者 RBAC 警告。 |
| Evaluations `beta.2` | 要求評估設定使用 camelCase，新增靜態/模擬對話編寫及明確的本機檔案來源，並修正資料集身分/版本處理、品質關卡計數及執行失敗診斷。 |

代理啟用逾時 <strong>不</strong> 代表部署失敗：重試前應檢查所嘗試的版本及其狀態。即使佈建成功，開發者 RBAC 警告仍可能存在；以該開發者身分呼叫前，請先解決缺少的存取權限。

上述 beta 版本列描述較早前的修正及遷移分界，並非要求新專案固定使用這些版本。

來源： [Foundry GA 公告](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD 版本](https://github.com/Azure/azure-dev/releases), [agents beta.23 版本](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 遷移](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)，以及 [evaluations beta.2 版本](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**套件中的 `skills` 及 `connections` 擴充功能是甚麼?**

這些功能隨核心套件安裝，但用途不同：

- **`azure.ai.skills`** — <strong>技能</strong> 為代理封裝可重用的行為準則。應在代理之間共用經審查的指示，而非複製指示。技能本身不會實作工具或授予資料存取權；請使用工具箱及應用程式碼來執行工具。
- **`azure.ai.connections`** — <strong>連線</strong> 是從 Foundry 專案連接至代理所需外部資源的受管理連結，例如資料來源 (如 Azure AI Search)、工具端點或其他服務。連線集中管理代理 <em>在哪裏</em> 以及 <em>如何</em> 存取資料，讓憑證及端點集中在一個受管位置，而非散落在程式碼中。

部署第一個代理時，無須設定套件中的每項功能。代理共用行為準則時使用技能，共用外部資源時使用連線。

### 使用以下命令初始化代理專案： `azd ai agent init`

此 `azd ai agent init` 命令會建立 Microsoft Foundry 代理專案的基本結構。如需使用 Python 3.13 以上版本及目前版本 uv 的可執行程式碼部署範例，請參考 [GA 託管代理逐步指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)。以下命令則示範如何採用 <strong>你自己的</strong> 目前 `azure.yaml` 專案範本；本課程不提供指定的本機範本：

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
| `-t, --template` | 指向 `azure.yaml` 專案文件的路徑或受支援的 GitHub URI |
| `-p, --project-id` | azd 環境中現有的 Microsoft Foundry Project ID |
| `-s, --src` | 產生代理的來源目錄，或採用專案時的目標目錄 |
| `--deploy-mode code` | 上傳來源以供 Foundry 遠端建置，而非建置本機容器 |
| `--model-deployment` | 初始化時重用指定的現有模型部署 |
| `--kind` | 初始化 `hosted`, `prompt`或預覽版 `prompt-voice` 代理 |
| `--harness` | 適用於 `--kind prompt`的可選執行環境；須選用其預覽功能 |
| `-e, --environment` | 要使用的 azd 環境 |

`--manifest`/`-m` 是以下旗標的已棄用別名： `--template`/`-t`；重新命名旗標不會將舊資訊清單轉換為目前的專案文件。 `--host containerapp` 不是目前的代理初始化旗標。對於一般 Container Apps 應用程式，請使用 `azd init --template` 及宣告以下內容的範本： `host: containerapp`.

對於恰好有一個 `azure.ai.project` 服務的現有專案， `azd ai agent add support-agent --file ./agents/support-agent.yaml` 會新增或更新直接代理定義，而不進行佈建或部署。執行階段命令會拒絕舊式隱含 `agent.yaml`/AgentManifest 及巢狀服務 `config:` 定義；請將它們遷移至目前的 `azure.ai.agent` 服務。當 init 顯示 `cd` 作為下一步時，請在執行以下命令前先執行該步驟： `azd up`；init 不會變更 shell 目錄。

<strong>正式環境提示</strong>: 使用 `--project-id` 直接連接至現有 Foundry 專案，從一開始便將代理程式碼與雲端資源連結。

#### 可選預覽功能

受管理執行環境、語音及長時間執行呼叫預設均各自停用。只在以下環境中設定所需功能的開關： **shell/CI 程序環境**, ，不要使用 `azd env set`:

| 功能 | 程序環境變數 |
|---------|------------------------------|
| 受管理執行環境 (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| 語音 (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| 長時間執行呼叫 | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

例如，在執行相關命令前，於 Bash 中使用 `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` 或在 PowerShell 中使用 `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` 。啟用一個開關不會啟用其他開關。所有預覽開關及限制請參閱 [已發行的 agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) 。

### 管理代理生命週期

套件中的 `azure.ai.agents` 擴充功能支援本機測試及已部署代理的操作。請獨立安裝 `azure.ai.evaluations` 以衡量品質：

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

| 階段 | 命令 | 正式環境用途 |
|-------|---------|----------------|
| 本機測試 | `azd ai agent run`，然後 `azd ai agent invoke --local "Test prompt"` | 部署前檢查請求及回應；Azure 模型呼叫仍會產生費用 |
| 部署 | `azd deploy` | 在程式碼模式下，於 Foundry 遠端建置已上傳的來源 |
| 測試 | `azd ai agent invoke` | 發佈前驗證回應並量度延遲 |
| 診斷 | `azd ai agent doctor`, `azd ai agent monitor --follow` | 檢查設定/權限並串流代理日誌 |
| 檢查 | `azd ai agent endpoint show` | 審查端點驗證/設定；及早發現重大變更 |
| 衡量 | `azd ai eval init`, `generate`, `run start` | 定義、部署及執行可重複的評估 |
| 改善 | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 重用相容的評估以最佳化代理 |
| 復原 | `azd ai agent code download` | 擷取確切的已部署來源以供稽核/回滾 |
| 退役 | `azd ai agent delete --force` | 妥善移除代理及其版本 |

> 執行 `azd ai agent --help` 以檢查已安裝版本中的命令。套件已正式推出；仍受獨立限制的預覽功能仍須自行選用。清理前，請區分刪除代理與刪除專案： `azd down` 會刪除新建專案的資源群組，但會保留重用專案的資源。請遵循 [清理指引](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` 支援託管、提示及語音代理，但端點更新僅適用於託管代理；不支援工作流程代理。程式碼下載及上述託管代理退役範例並非適用於所有代理類型的一般操作。

#### 評估遷移及品質檢查

由 agents **1.0.0-beta.22 (2026-10-23)**, 開始，舊版 `azd ai agent eval` 命令會提供遷移指引，而不再執行以往的評估工作流程。不要複製舊版 `eval generate --dataset ...` 範例：評估功能現已移至 **`azd ai eval`**.

在已初始化的代理程式專案中，使用 `azd auth login`進行驗證，確認所選環境/Foundry 專案，並安裝 `azure.ai.evaluations`。基於模型的評分需要部署評判模型；生成和對話模擬可能需要各自選擇模型，並產生額外費用。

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

對於 GA 公告中的範例，請選擇 <strong>資料集和評估器</strong> 及 <strong>回合</strong> 進行生成，然後在初始化時選取這些已審核的資產和評判模型。請遵循輸出的後續步驟，不要假設生成的資產已經註冊。你亦可以使用現有且已審核的資料集/評分準則進行初始化，而無須生成新資料。評估設定通常位於 `evals/azure.eval.yaml`，由 `azure.ai.eval` 中的服務 `azure.yaml`參照。設定鍵使用 **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)；舊式 snake_case 設定鍵會被拒絕。被參照設定內的路徑以該檔案為基準解析，而非以儲存庫根目錄為基準。

對於對話評估，選擇 <strong>靜態</strong> 可在不呼叫代理程式的情況下為已完成的對話記錄評分；選擇 <strong>模擬</strong> 則可根據情境種子生成對話。模擬需要代理程式目標、模擬器模型及另行選擇的評判模型。執行無人值守命令時，請提供 `azd ai eval init --help` 和 `azd ai eval generate --help`列出的輸入；不要假設生成模型同時也是評判模型或模擬器。

在 CI 中，使用 `azd ai eval run start --help` (`--fail-on`) 設定明確的品質政策，並將非零的主機結束代碼視為失敗。執行完成不代表自動通過品質檢查。請檢查失敗/出錯的資料列及診斷資訊；結果數量缺失或不一致並不代表成功。已註冊的資料集會保留其服務身分/版本； `--max-samples` 無法擷取已註冊資料集的子集。請有意識地發佈較小的資料集，或使用支援的本機檔案來源。

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

通過率閘門以通過的測試案例數除以測試案例總數計算；失敗、出錯、略過及其他未通過的資料列都會降低通過率。不要將閘門與 `--no-wait`一起使用，因為該選項會在判定結果可用前返回。

#### 最佳化設定遷移

最佳化現已使用 GA v1 API。若要重用新工作流程中相容的 **回合層級、以資料集為基礎的** 評估：

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` 用於選擇評估； `--eval-config` 用於選擇其設定檔 (包括以檔案為基礎的定義). `--config` 則接受 **獨立的最佳化 API 請求** ，格式為 YAML 或 JSON。不要將舊版代理程式 `eval.yaml` 或新版 `azure.eval.yaml` 傳給 `--config`，亦不要將 `--config` 與 `--eval`/`--eval-config`結合使用。對話、以追蹤記錄為基礎或模擬評估不能與以資料集為基礎的最佳化捷徑互換；在這些情境中，請使用受支援的最佳化請求格式。套用或部署候選項目前，請先加以審核。

請參閱 [所審核版本的評估參考文件](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) 和 [所審核版本的最佳化命令原始碼](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ，了解確切選項。

#### 唯讀託管代理程式部署預覽

對於現有且已綁定 Foundry 的環境，若其統一 `azure.ai.agent` 服務為 `kind: hosted`，請在部署前比較受支援的設定：

```bash
azd deploy <service-name> --preview --no-prompt
```

此預覽不會部署代理程式。它並非完整的基礎架構/安全性差異比較：提示/語音/工作流程代理程式、舊版設定結構及部分託管設定均不在其範圍內。 `unknown` 結果不代表已批准部署。沒有獨立的 `azd ai agent deploy` 或代理程式 `--dry-run` 命令；請使用核心部署工作流程。

### 模型上下文協定 (MCP) 搭配 `azd mcp`

AZD 內建 MCP 伺服器支援 (Alpha)，讓 AI 代理程式和工具透過標準化協定與你的 Azure 資源互動：

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP 伺服器向 AI 開發工具提供你的 azd 專案上下文，包括環境、服務和 Azure 資源，從而實現：

- **AI 輔助部署**: 讓程式碼代理程式查詢專案狀態並觸發部署
- <strong>資源探索</strong>: AI 工具可以探索專案使用的 Azure 資源
- <strong>環境管理</strong>: 代理程式可以在開發/預備/生產環境之間切換

### 使用以下工具生成基礎架構： `azd infra generate`

對於生產環境的 AI 工作負載，你可以生成及自訂基礎架構即程式碼，而不必依賴自動佈建：

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

支援情況取決於專案/主機和已安裝的供應者；這不是適用於任意 Azure 資源的通用逆向工程命令，亦不保證同時生成 Bicep 和 Terraform。請執行 `azd infra generate --help` 並檢查生成的格式。在受支援的情況下，將 IaC 寫入磁碟可讓你：
- 在部署前檢視和稽核基礎架構
- 新增自訂安全性政策 (網絡規則、私人端點)
- 整合現有的 IaC 審查流程
- 將基礎架構變更與應用程式碼分開進行版本控制

### 生產生命週期掛鈎

AZD 掛鈎讓你在部署生命週期的每個階段注入自訂邏輯，這對生產環境的 AI 工作流程至關重要：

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

**AI 工作負載建議使用的生產掛鈎:**

| 掛鈎 | 使用情境 |
|------|----------|
| `preprovision` | 驗證 AI 模型容量的訂閱配額 |
| `postprovision` | 驗證私人連線及必要的資源輸出 |
| `predeploy` | 執行 AI 安全測試，驗證提示範本 |
| `postdeploy` | 對代理程式回應進行冒煙測試，驗證模型連線 |

### CI/CD 管線設定

首先在本機驗證專案，並成功完成 `azd up`。然後使用 `azd pipeline config` 透過安全的 Azure 驗證，將其連接至 GitHub Actions 或 Azure Pipelines：

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

此命令會：
- 建立或設定管線身分；請審查其生成的角色範圍/權限，不要假設已符合最小權限原則
- 設定聯合憑證 (不儲存密碼)
- 生成或更新管線定義檔
- 在你的 CI/CD 系統中設定必要的環境變數

#### 逐步教學：你的第一條 GitHub Actions 管線

以下完整說明如何從可運作的 azd 專案，實現每次推送時自動部署。

**1. 確保你的專案位於 GitHub**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. 執行管線設定**

```bash
azd pipeline config --provider github
```

azd 將以互動方式：
- 詢問要使用的 Azure 訂閱和目標環境
- 為管線建立 Entra <strong>應用程式註冊及服務主體</strong> 。
- 設定 **聯合憑證 (OIDC)**—讓 GitHub 使用短效權杖向 Azure 驗證，並且 <strong>不儲存密碼</strong>
- 將必要的 <strong>變數</strong> 推送至你的 GitHub 儲存庫 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. 了解生成的工作流程**

對於受支援的範本，請設定/審查 `.github/workflows/azure-dev.yml`。以下 Foundry 範例保留簽出、OIDC 登入和目標環境設定，並在執行器上安裝 GA 套件及評估功能。請加入應用程式所需的工具鏈和基礎架構供應者；使用 Terraform 時，請保留其生成的設定、遠端狀態及驗證步驟。選擇並固定已審核的 AZD 版本，版本須為 1.37.0 或以上；此範例使用公告中的最低版本。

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

評估步驟需要已提交的 `evals/azure.eval.yaml`、其在 `azure.yaml`中的服務參照、已審核的非機密測試資產，以及管線對所參照資料集、評估器和模型部署的存取權限。啟用此步驟前，請先設定 `quality` 評估；如果你的專案不使用評估，請同時省略該步驟及評估功能的安裝。僅完成執行並不等於通過品質閘門：此範例要求至少 90% 的案例通過。

請為每個階段使用獨立的 AZD 環境和適當的核准程序。並行群組只會序列化此工作流程，不會序列化更新同一代理程式的其他工具或儲存庫。請向管線身分授予必要的資源和 Foundry 權限，並將所需的執行階段憑證存放為密碼，而非提交至設定中。有關供應者的特定要求，請參閱 [完整的 Foundry CI/CD 指南](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) 。

**4. 驗證是否運作**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

在 GitHub 儲存庫中開啟 **Actions** 分頁，觀察工作流程自動執行 `azd provision` 和 `azd deploy` 。

> **聯合憑證為何重要:** 舊式管線會在 GitHub 中儲存用戶端密碼。OIDC 聯合憑證完全消除了這個密碼：GitHub 在執行階段請求短效權杖，不但更安全，亦無須輪換密碼或擔心密碼外洩。這是 `azd pipeline config` 預設設定的方式。

> **密碼與變數:** 非敏感識別碼 (`AZURE_CLIENT_ID`等) 應放在儲存庫 <strong>變數中</strong>. 如果你的應用程式確實在建置時需要密碼，請將其新增為 GitHub <strong>密碼</strong> ，並使用 `${{ secrets.NAME }}`參照；但在執行階段，應優先使用 Key Vault 加受控身分 (參閱 [第 3 章](../chapter-03-configuration/authsecurity.md)).

**使用管線設定的生產工作流程:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### 逐步教學：Azure DevOps Pipelines

比起 GitHub Actions 更喜歡 Azure DevOps？azd 透過 `azdo` 供應者原生支援 Azure DevOps。流程幾乎相同：azd 生成管線檔案、建立服務連線並設定驗證。

**1. 確保你有 Azure DevOps 專案**

你需要在 `https://dev.azure.com/<your-org>`擁有組織和專案。請生成具備 (PAT) 以下權限範圍的個人存取權杖： **Build (Read & execute)**, **Code (Read & write)**, 以及 **Service Connections (Read, query & manage)** 。azd 會提示你輸入該權杖。

**2. 設定管線**

```bash
azd pipeline config --provider azdo
```

azd 會：
- 詢問你的 Azure DevOps 組織和專案
- 建立 (或重用) 一個 <strong>服務連線</strong> ，使用服務主體連接 Azure
- 設定 **工作負載身分識別聯合 (OIDC)** ，使系統不會儲存用戶端密碼
- 根據專案的管線範本設定管線定義 (通常為 `.azdo/pipelines/azure-dev.yml`) 。

**3. 審查生成的管線**

請使用專案生成的管線，包括其中的 **Azure 服務連線和 AZD 驗證步驟**. 官方 [Azure Pipelines 設定指南](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) 列出以下安裝程式片段；這 <strong>僅供安裝</strong>, 並非可執行且已驗證的部署工作流程：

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

如果你的組織未提供該工作，請安裝 AZD Azure DevOps 擴充功能。對於 Foundry 工作，請確認 AZD 版本為 1.37.0 或以上，並在執行器上安裝 `microsoft.foundry` ；需要評估時，亦要安裝 `azure.ai.evaluations` 。不要複製沒有驗證的裸 `azd provision`/`azd deploy` Shell 步驟：已設定服務連線不代表每個程序都會自動登入 AZD。請遵循生成範本的 OIDC 登入和已授權工作上下文，並提供所選的環境/訂閱/位置。

**4. 變數的來源**

azd 會將環境值 (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) 以 <strong>變數群組</strong> 的形式儲存在 Azure DevOps 中，讓管線讀取。你可以在以下位置檢視及編輯： **Pipelines → Library**.

> **與 GitHub 相同的 OIDC 優點:** 供應者 `azdo` 亦會預設設定工作負載身分識別聯合，因此服務連線中不會儲存用戶端密碼：Azure DevOps 會在執行階段交換短效權杖。只有當你的組織暫時無法使用 OIDC 時，才傳入 `--auth-type client-credentials` 。

**5. 執行管線**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

在 Azure DevOps 中開啟 **Pipelines** ，觀察 `azd provision` 和 `azd deploy` 執行。

### 使用以下工具新增元件： `azd add`

逐步將 Azure 服務新增至現有專案：

```bash
# Add a new service component interactively
azd add
```

這對擴展生產環境的 AI 應用程式特別有用，例如在現有部署中新增向量搜尋服務、代理程式端點或監控元件。

## 其他資源

- **Azure Well-Architected Framework**: [AI 工作負載指引](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry 文件**: [官方文件](https://learn.microsoft.com/azure/ai-studio/)
- <strong>社群範本</strong>: [Azure Samples](https://github.com/Azure-Samples)
- **Discord 社群**: [#Azure 頻道](https://discord.gg/microsoft-azure)
- **Agent Skills for Azure**: [microsoft/skills.sh 上的 github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) －適用於 Azure AI、Foundry、部署、成本最佳化和診斷的可重用代理程式技能。在編輯器中安裝：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 8 章－生產與企業模式
- **⬅️ 上一章**: [第 7 章：疑難排解](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 亦相關**: [AI 工作坊實驗室](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 課程完成**: [初學者 AZD](../../README.md)

<strong>請記住</strong>：生產環境中的 AI 工作負載需要仔細規劃、監察及持續最佳化。請從這些模式開始，並根據您的特定需求作出調整。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->