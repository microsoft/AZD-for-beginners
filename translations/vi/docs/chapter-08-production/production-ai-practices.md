# Các phương pháp hay nhất cho khối lượng công việc AI trong môi trường production với AZD

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD dành cho người mới bắt đầu](../../README.md)
- **📖 Chương hiện tại**: Chương 8 - Các mẫu production và doanh nghiệp
- **⬅️ Chương trước**: [Chương 7: Khắc phục sự cố](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Cũng liên quan**: [Phòng thực hành AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Hoàn thành khóa học**: [AZD dành cho người mới bắt đầu](../../README.md)

## Tổng quan

Hướng dẫn này giải thích các mẫu thiết kế AI cho môi trường production bằng Azure Developer CLI (AZD). Đây là tài liệu tham khảo về thiết kế, không phải ứng dụng có thể triển khai hay chứng nhận production.

**Giới hạn của ví dụ:** Trừ khi được mô tả rõ là hoàn chỉnh, các đoạn Bicep giả định có các tham số và tài nguyên được tham chiếu từ một mẫu bao quanh. Chúng lược bỏ hình ảnh máy chủ/gói dịch vụ, danh tính, phân công vai trò, DNS, đầu ra và các tích hợp bắt buộc khác. Các đường dẫn dịch vụ YAML và hook/tập lệnh kiểm thử chỉ là các tệp minh họa cần tạo trong **ứng dụng của riêng bạn**; chúng không được khóa học này cung cấp. Hãy dùng một mẫu AZD đang hoạt động làm cơ sở, biên dịch toàn bộ cơ sở hạ tầng và kiểm thử trong môi trường cô lập trước khi đưa vào production.

## Các thách thức chính được giải quyết

Những mối quan tâm phổ biến trong môi trường production bao gồm triển khai nhiều dịch vụ, quản lý danh tính và bí mật, mở rộng quy mô, kiểm soát chi phí và giám sát. Ở đây không đưa ra tuyên bố nào về mức độ phổ biến đã được đo lường.

## Các mẫu kiến trúc cho AI trong môi trường production

### Mẫu 1: Kiến trúc AI vi dịch vụ

**Nên dùng khi**: Các ứng dụng AI phức tạp với nhiều chức năng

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

**Triển khai AZD**:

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

### Mẫu 2: Xử lý AI hướng sự kiện

**Nên dùng khi**: Xử lý hàng loạt, phân tích tài liệu, quy trình bất đồng bộ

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

Phần này tạo ra các đoạn namespace, chứ không tạo hub, hàng đợi, subscription hay trình kích hoạt Function. Một Function có thể chạy được cũng cần gói dịch vụ lưu trữ, cấu hình runtime/lưu trữ, danh tính được gắn vào, RBAC và quyền truy cập mạng. Tham chiếu Key Vault cần có quyền đọc bí mật; bản thân URL điểm cuối không phải thông tin xác thực.

## Tìm hiểu về tình trạng hoạt động của tác tử AI

Khi một ứng dụng web truyền thống gặp sự cố, các triệu chứng thường rất quen thuộc: trang không tải được, API trả về lỗi hoặc triển khai thất bại. Ứng dụng hỗ trợ AI cũng có thể gặp tất cả những vấn đề đó—nhưng chúng còn có thể hoạt động sai theo những cách tinh vi hơn mà không tạo ra thông báo lỗi rõ ràng.

Phần này giúp bạn xây dựng mô hình tư duy để giám sát khối lượng công việc AI, nhờ đó biết cần kiểm tra ở đâu khi mọi thứ có vẻ không ổn.

### Tình trạng hoạt động của tác tử khác với ứng dụng truyền thống như thế nào

Ứng dụng truyền thống cũng có thể gặp lỗi tính đúng đắn khó phát hiện. Tác tử AI bổ sung chất lượng phản hồi không xác định bên cạnh các vấn đề thường thấy về tính sẵn sàng và tính đúng đắn. Hãy xem tình trạng hoạt động của tác tử qua hai lớp:

| Lớp | Nội dung cần theo dõi | Nơi cần kiểm tra |
|-------|--------------|---------------|
| **Tình trạng hạ tầng** | Dịch vụ có đang chạy không? Tài nguyên đã được cấp phát chưa? Có thể truy cập các điểm cuối không? | `azd monitor`, tình trạng tài nguyên trên Azure Portal, nhật ký vùng chứa/nhật ký ứng dụng |
| **Tình trạng hành vi** | Tác tử có phản hồi chính xác không? Phản hồi có kịp thời không? Mô hình có được gọi đúng cách không? | dấu vết Application Insights, chỉ số độ trễ lệnh gọi mô hình, nhật ký chất lượng phản hồi |

Tình trạng hạ tầng đã quen thuộc—nó giống nhau với mọi ứng dụng azd. Tình trạng hành vi là lớp mới mà khối lượng công việc AI bổ sung.

### Cần kiểm tra ở đâu khi ứng dụng AI không hoạt động như mong đợi

Nếu ứng dụng AI không tạo ra kết quả như mong đợi, đây là danh sách kiểm tra mang tính khái niệm:

1. **Bắt đầu với những điều cơ bản.** Ứng dụng có đang chạy không? Ứng dụng có thể kết nối với các phần phụ thuộc không? Kiểm tra `azd monitor` và tình trạng tài nguyên như với bất kỳ ứng dụng nào.
2. **Kiểm tra kết nối với mô hình.** Ứng dụng của bạn có gọi mô hình AI thành công không? Lệnh gọi mô hình thất bại hoặc hết thời gian chờ là nguyên nhân phổ biến nhất gây ra sự cố ứng dụng AI và sẽ xuất hiện trong nhật ký ứng dụng.
3. **Kiểm tra đầu vào và dữ liệu nền một cách an toàn.** Câu trả lời sai có thể do truy xuất, hướng dẫn, giới hạn của mô hình hoặc việc thực thi công cụ. Hãy dùng dữ liệu chẩn đoán đã được kiểm soát quyền truy cập và ẩn thông tin nhạy cảm; không bật ghi nhật ký không giới hạn cho lời nhắc/và phản hồi trong môi trường production.
4. **Xem xét độ trễ phản hồi.** Lệnh gọi mô hình AI chậm hơn các lệnh gọi API thông thường. Nếu ứng dụng có vẻ chậm, hãy kiểm tra xem thời gian phản hồi của mô hình có tăng lên không—điều này có thể cho thấy bị giới hạn tốc độ, giới hạn dung lượng hoặc tắc nghẽn ở cấp khu vực.
5. **Theo dõi các dấu hiệu về chi phí.** Mức sử dụng token hoặc số lệnh gọi API tăng đột biến ngoài dự kiến có thể là dấu hiệu của vòng lặp, lời nhắc cấu hình sai hoặc số lần thử lại quá nhiều.

Bạn chưa cần thành thạo các công cụ quan sát ngay. Điều quan trọng là ứng dụng AI có thêm một lớp hành vi cần giám sát, và chức năng giám sát tích hợp của azd (`azd monitor`) giúp bạn bắt đầu điều tra cả hai lớp.

---

## Các phương pháp hay nhất về bảo mật

### 1. Mô hình bảo mật Zero Trust

**Chiến lược triển khai**:
- Không giao tiếp giữa các dịch vụ nếu không xác thực
- Mọi lệnh gọi API đều sử dụng danh tính được quản lý
- Cô lập mạng bằng điểm cuối riêng tư
- Kiểm soát quyền truy cập theo nguyên tắc đặc quyền tối thiểu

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

### 2. Quản lý bí mật an toàn

**Mẫu tích hợp Key Vault**:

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

Gán danh tính runtime `Key Vault Secrets User` ở phạm vi phù hợp và gắn danh tính đó vào máy chủ; `enableRbacAuthorization` riêng lẻ không cấp quyền truy cập nào. Ưu tiên xác thực OpenAI bằng danh tính được quản lý với `disableLocalAuth: true`. Bí mật khóa tùy chọn chỉ phù hợp với tài khoản được chủ ý bật khóa, và danh tính cấp phát cũng cần có quyền ghi bí mật.

### 3. Bảo mật mạng

**Cấu hình điểm cuối riêng tư**:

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

Điểm cuối riêng tư cũng cần nhóm vùng DNS riêng tư/liên kết VNet và tích hợp VNet cho ứng dụng. Chúng không tự động chặn quyền truy cập công khai: hãy tắt rõ ràng quyền truy cập mạng công khai của tài khoản AI sau khi xác thực kết nối riêng tư và quyền truy cập triển khai.

## Hiệu năng và khả năng mở rộng

### 1. Chiến lược tự động mở rộng

**Tự động mở rộng Container Apps**:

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

### 2. Chiến lược bộ nhớ đệm

**Bộ nhớ đệm Redis cho phản hồi AI**:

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

Azure Cache for Redis Basic/Standard/Premium đang trên lộ trình [ngừng cung cấp](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Với thiết kế mới, hãy dùng Azure Managed Redis và cấu hình SKU, danh tính, TLS theo tài liệu, thay vì sao chép tài nguyên cũ này vào hệ thống production mới. Dòng chuỗi kết nối là chỗ giữ chỗ không hoạt động, không phải thông tin xác thực. Phân vùng khóa bộ nhớ đệm theo quyền truy cập, mô hình/hướng dẫn và phiên bản truy xuất, đồng thời đặt thời hạn hết hạn; bộ nhớ đệm chỉ dùng truy vấn chung có thể làm lộ dữ liệu của người dùng khác.

### 3. Cân bằng tải và quản lý lưu lượng

**Application Gateway với WAF**:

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

Đây là tài nguyên gateway chưa hoàn chỉnh: một triển khai thực tế cũng cần mạng con gateway/cấu hình IP, IP và cổng giao diện người dùng, trình nghe TLS/chứng chỉ, cài đặt HTTP cho back-end/probe, quy tắc định tuyến và mức ưu tiên, cùng chính sách WAF đã được đánh giá. Tên máy chủ TLS/SNI và xác thực phải khớp với back-end Container App.

## 💰 Tối ưu hóa chi phí

### 1. Định cỡ tài nguyên phù hợp

**Cấu hình theo từng môi trường**:

Các tên này là **đầu vào minh họa cho mẫu tùy chỉnh**, không phải cài đặt AZD tự động. Trước tiên, hãy ánh xạ từng giá trị vào `infra/main.parameters.json`/Bicep và cấu hình máy chủ. Ví dụ, mẫu RAG sử dụng `AZURE_SEARCH_SERVICE_SKU` và `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, chứ không dùng các tên chung bên dưới. Đặt bộ nhớ Container Apps bằng đơn vị được hỗ trợ như `1Gi` trong tài nguyên thực tế. Áp dụng các thay đổi hạ tầng bằng `azd up` hoặc `azd provision`; `azd deploy` tự nó không áp dụng các thay đổi Bicep.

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

### 2. Giám sát chi phí và ngân sách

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

Thay người nhận ví dụ và kiểm tra quyền/phạm vi. Cảnh báo ngân sách sử dụng dữ liệu thanh toán có độ trễ và không áp đặt giới hạn chi tiêu.

### 3. Tối ưu hóa mức sử dụng token

**Quản lý chi phí OpenAI**:

Đây chỉ là phương pháp phỏng đoán dựa trên ký tự dành cho bản xem trước giao diện người dùng, **không phải** trình xác thực giới hạn token của mô hình. Mã production phải dùng bộ tách token phù hợp với mô hình được triển khai, đồng thời tính đến hướng dẫn hệ thống, lược đồ công cụ, lịch sử và ngân sách đầu ra. Hãy từ chối thông báo người dùng quá dài thay vì âm thầm cắt bớt.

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

## Giám sát và khả năng quan sát

### 1. Application Insights toàn diện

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

### 2. Giám sát dành riêng cho AI

**Bảng điều khiển tùy chỉnh cho chỉ số AI**:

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

JSON này là bản phác thảo do ứng dụng định nghĩa, không phải lược đồ bảng điều khiển Azure Portal có thể nhập. Các truy vấn chi phí token/yêu cầu ứng dụng của bạn phát ra chính xác các chỉ số tùy chỉnh đó; AZD không tạo ra chúng. Điều chỉnh bộ lọc dependency cho điểm cuối mô hình thực tế của bạn/tên span.

### 3. Kiểm tra tình trạng và giám sát thời gian hoạt động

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

## Khôi phục sau thảm họa và tính sẵn sàng cao

Bài kiểm tra trước đó giả định đã có tài nguyên App Service `webApp` và Application Insights. Các bài kiểm tra tính sẵn sàng tiêu chuẩn có tính phí và yêu cầu điểm cuối có thể truy cập; ứng dụng chỉ dùng mạng riêng cần thiết kế giám sát riêng phù hợp. Kiểm tra ping URL đã lỗi thời; hãy dùng [các bài kiểm tra tính sẵn sàng tiêu chuẩn](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Triển khai đa khu vực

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

Biến môi trường không chọn vị trí tài nguyên. IaC phải cấp phát máy chủ riêng biệt ở từng khu vực và liên kết từng dịch vụ bằng `resourceName` hoặc `azd-service-name` thẻ. Ví dụ Traffic Manager là một **mô hình cấu trúc App Service riêng biệt** (`primaryAppService`/`secondaryAppService`), không phải định tuyến cho các khai báo Container Apps. Container Apps cần một điểm cuối bên ngoài được cấu hình phù hợp/front door, TLS/định tuyến tên miền tùy chỉnh và probe tình trạng.

### 2. Sao lưu và khôi phục dữ liệu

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

Chỉ riêng vault không sao lưu được gì. Hãy cấu hình **chính sách được hỗ trợ phù hợp với khối lượng công việc và một phiên bản sao lưu**, quyền truy cập nguồn, thời gian lưu giữ và các bài kiểm tra khôi phục bằng cách sử dụng [ma trận hỗ trợ Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix). Không có chính sách Azure Backup chung cho các triển khai mô hình Azure OpenAI được lưu trữ. Hãy giữ các định nghĩa hạ tầng/và triển khai mô hình trong hệ thống quản lý mã nguồn; bảo vệ tài liệu đã tải lên, dữ liệu ứng dụng và cấu phần tinh chỉnh bằng các tính năng sao lưu được dịch vụ lưu trữ tương ứng hỗ trợ/và xuất dữ liệu. Xác định và kiểm thử RPO/và RTO một cách rõ ràng.

## Tích hợp DevOps/và CI/CD

### 1. Quy trình GitHub Actions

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

Đây là **phần chỉ dành cho kiểm thử** của một quy trình và giả định bạn đã tạo `requirements.txt`, `tests/`, cùng hai tập lệnh an toàn. Bổ sung các công việc cấp phát/và triển khai có xác thực OIDC từ [CI/cấu hình quy trình CD](#cicd-pipeline-configuration), với `needs: test`, trình kích hoạt push đáng tin cậy/trình kích hoạt thủ công và các môi trường GitHub được bảo vệ. Không triển khai mã từ pull request không đáng tin cậy bằng thông tin xác thực đám mây. Runner mới không có môi trường AZD cục bộ được chọn; hãy cung cấp đầu vào môi trường/subscription/và vị trí, đồng thời dùng `azd auth login`, không chỉ `azure/login`.

### 2. Xác thực cơ sở hạ tầng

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

Kết quả mong đợi: mã thoát bằng 0 và thông báo hoàn tất chỉ xuất hiện khi mọi loại dự kiến đều tồn tại và triển khai mô hình được chỉ định đã được cấp phát. Phần này kiểm tra danh mục/trạng thái cấp phát, **chứ không kiểm tra** tình trạng tài nguyên, cấu trúc liên kết chính xác, RBAC, khả năng truy cập mạng hay hành vi mô hình. Điều chỉnh các loại tài nguyên dự kiến cho phù hợp với kiến trúc, sau đó thực hiện một bài kiểm tra mức độ sẵn sàng riêng của ứng dụng có xác thực.

## Danh sách kiểm tra mức độ sẵn sàng production

### Bảo mật ✅
- [ ] Mọi dịch vụ đều dùng danh tính được quản lý
- [ ] Bí mật được lưu trong Key Vault
- [ ] Đã cấu hình điểm cuối riêng tư
- [ ] Đã triển khai nhóm bảo mật mạng
- [ ] RBAC với quyền tối thiểu cần thiết
- [ ] Đã bật WAF trên các điểm cuối công khai

### Hiệu năng ✅
- [ ] Đã cấu hình tự động mở rộng
- [ ] Đã triển khai bộ nhớ đệm
- [ ] Đã thiết lập cân bằng tải
- [ ] CDN cho nội dung tĩnh
- [ ] Gộp kết nối cơ sở dữ liệu
- [ ] Tối ưu hóa mức sử dụng token

### Giám sát ✅
- [ ] Đã cấu hình Application Insights
- [ ] Đã xác định các chỉ số tùy chỉnh
- [ ] Đã thiết lập quy tắc cảnh báo
- [ ] Đã tạo bảng điều khiển
- [ ] Đã triển khai kiểm tra tình trạng
- [ ] Chính sách lưu giữ nhật ký

### Độ tin cậy ✅
- [ ] Triển khai đa khu vực
- [ ] Kế hoạch sao lưu và khôi phục
- [ ] Đã triển khai cầu dao ngắt mạch
- [ ] Đã cấu hình chính sách thử lại
- [ ] Suy giảm dịch vụ một cách có kiểm soát
- [ ] Các điểm cuối kiểm tra tình trạng

### Quản lý chi phí ✅
- [ ] Đã cấu hình cảnh báo ngân sách
- [ ] Định cỡ tài nguyên phù hợp
- [ ] Đã áp dụng ưu đãi cho môi trường phát triển/và kiểm thử
- [ ] Đã mua phiên bản dành riêng
- [ ] Bảng điều khiển giám sát chi phí
- [ ] Đánh giá chi phí định kỳ

### Tuân thủ ✅
- [ ] Đáp ứng yêu cầu về vị trí lưu trữ dữ liệu
- [ ] Đã bật ghi nhật ký kiểm toán
- [ ] Đã áp dụng chính sách tuân thủ
- [ ] Đã triển khai các cấu hình bảo mật cơ sở
- [ ] Đánh giá bảo mật định kỳ
- [ ] Kế hoạch ứng phó sự cố

## Chuẩn hiệu năng

### Các mục tiêu production mang tính minh họa

Đây là các SLO ví dụ cần thỏa thuận và kiểm thử tải, không phải chuẩn hiệu năng đã đo lường hay cam kết. Độ trễ phản hồi phụ thuộc vào mô hình/và độ dài đầu ra; chi phí token hằng tháng phụ thuộc vào lưu lượng và giá, chứ không chỉ số lượng token.

| Chỉ số | Mục tiêu | Giám sát |
|--------|--------|------------|
| **Thời gian phản hồi** | < 2 giây | Application Insights |
| **Tính sẵn sàng** | 99.9% | Giám sát thời gian hoạt động |
| **Tỷ lệ lỗi** | < 0.1% | Nhật ký ứng dụng |
| **Chi phí mô hình** | < $500/tháng (ngân sách ví dụ) | Quản lý chi phí |
| **Người dùng đồng thời** | 1000+ | 1000+ |
| **Thời gian khôi phục** | < 1 giờ | Kiểm thử khôi phục sau thảm họa |

### Kiểm thử tải

Sau đây là bản phác thảo giao diện cho tập lệnh kiểm thử tải **bạn phải triển khai**; kho lưu trữ này không cung cấp `scripts/load_test.py`. Hãy xác định payload yêu cầu, xác thực, khối lượng công việc đại diện, độ trễ phân vị/các xác nhận lỗi và giới hạn chi tiêu trong công cụ kiểm thử tải bạn chọn trước khi chạy:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Các phương pháp hay nhất của cộng đồng

Dựa trên phản hồi từ cộng đồng Microsoft Foundry Discord:

### Các đề xuất hàng đầu từ cộng đồng:

1. **Bắt đầu nhỏ, mở rộng dần**: Bắt đầu với các SKU cơ bản rồi mở rộng dựa trên mức sử dụng thực tế
2. **Giám sát mọi thứ**: Thiết lập giám sát toàn diện ngay từ ngày đầu tiên
3. **Tự động hóa bảo mật**: Sử dụng cơ sở hạ tầng dưới dạng mã để bảo đảm bảo mật nhất quán
4. **Kiểm thử kỹ lưỡng**: Đưa kiểm thử dành riêng cho AI vào quy trình của bạn
5. **Lập kế hoạch chi phí**: Theo dõi mức sử dụng token và sớm thiết lập cảnh báo ngân sách

### Các lỗi thường gặp cần tránh:

- ❌ Ghi cứng khóa API trong mã
- ❌ Không thiết lập giám sát phù hợp
- ❌ Bỏ qua việc tối ưu hóa chi phí
- ❌ Không kiểm thử các tình huống lỗi
- ❌ Triển khai mà không có kiểm tra tình trạng hoạt động

## Lệnh và tiện ích mở rộng AZD AI CLI

AZD có một bộ lệnh và tiện ích mở rộng dành riêng cho AI ngày càng phát triển, giúp đơn giản hóa quy trình làm việc AI trong môi trường sản xuất. Các công cụ này kết nối khoảng cách giữa phát triển cục bộ và triển khai sản xuất cho khối lượng công việc AI.

> **Cập nhật Foundry GA (2026-11-09):** Gói `microsoft.foundry` đã đạt **1.0 / tính khả dụng chung** vào ngày [5 tháng 11 năm 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Hãy dùng **`azd >= 1.37.0`** cho quy trình làm việc này. Bản đánh giá trước đó về `azd 1.37.2`, agents beta.23 và evaluations beta.2 được giữ lại bên dưới làm lịch sử di chuyển, không phải phiên bản gói hiện tại. Đây là tài liệu/đánh giá nguồn, không phải xác thực triển khai trực tiếp hay tuyên bố rằng mọi tiện ích mở rộng tùy chọn, API hoặc tính năng xem trước đều đã đạt GA.

### Tiện ích mở rộng AZD dành cho AI

AZD sử dụng hệ thống tiện ích mở rộng để bổ sung các khả năng dành riêng cho AI. Cài đặt và quản lý tiện ích mở rộng bằng:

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

**Các tiện ích mở rộng AI hiện có:**

| Tiện ích mở rộng | Mục đích | Trạng thái |
|-----------|---------|--------|
| `microsoft.foundry` | Gói meta cài đặt bảy tiện ích mở rộng cốt lõi bên dưới; không có nhóm lệnh riêng | Gói GA 1.0 |
| `azure.ai.agents` | `azd ai agent`: thiết lập agent, thực thi cục bộ và vận hành | Được bao gồm; có phiên bản độc lập |
| `azure.ai.connections` | `azd ai connection`: kết nối dự án | Được bao gồm; có phiên bản độc lập |
| `azure.ai.inspector` | `azd ai inspector`: giao diện Agent Inspector cục bộ | Được bao gồm; có phiên bản độc lập |
| `azure.ai.projects` | `azd ai project`: tài nguyên dự án và triển khai mô hình | Được bao gồm; có phiên bản độc lập |
| `azure.ai.routines` | `azd ai routine`: lịch và trình kích hoạt | Được bao gồm; có phiên bản độc lập |
| `azure.ai.skills` | `azd ai skill`: hướng dẫn hành vi có thể tái sử dụng | Được bao gồm; có phiên bản độc lập |
| `azure.ai.toolboxes` | `azd ai toolbox`: bộ công cụ có phiên bản | Được bao gồm; có phiên bản độc lập |
| `azure.ai.evaluations` | Tập dữ liệu đánh giá, bộ đánh giá, nhóm đánh giá và lượt chạy | Cài đặt riêng/bản phát hành |
| `azure.ai.dataset` | Đăng ký và quản lý phiên bản tập dữ liệu | Cài đặt riêng/bản phát hành |
| `azure.ai.finetune` | Tinh chỉnh mô hình Foundry | Cài đặt riêng/bản phát hành |
| `azure.ai.models` | Mô hình tùy chỉnh Foundry | Cài đặt riêng/bản phát hành |

Cài đặt `azure.ai.agents` riêng lẻ vẫn được hỗ trợ và sẽ cài đặt các phần phụ thuộc; gói là lựa chọn mặc định của khóa học cho quy trình GA. GA của gói không phải là bảo đảm chung về trạng thái phát hành cho các tính năng tùy chọn của những thành phần bên trong. Xem [đóng gói và xác minh tiện ích mở rộng](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) và kiểm tra trợ giúp lệnh đã cài đặt trước khi sử dụng.

> Trước tiên, nâng cấp CLI cốt lõi bằng `azd update` hoặc phương thức [cài đặt/cập nhật](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), sau đó chạy `azd ext upgrade microsoft.foundry`. Khi cần, hãy cập nhật riêng các tiện ích mở rộng evaluations đã cài đặt bằng `azd ext upgrade azure.ai.evaluations`. Không có lệnh `azd upgrade` cốt lõi. Ghi lại và xem xét các tiện ích mở rộng có phiên bản độc lập trong tự động hóa sản xuất; nâng cấp không tự động di chuyển cấu hình cũ.

### Các thay đổi và bản sửa lỗi gần đây

| Bản phát hành | Thay đổi có ý nghĩa gì đối với khóa học này |
|---------|------------------------------|
| `microsoft.foundry` GA 1.0 (2026-11-05) | Mặc định dùng gói gồm bảy tiện ích mở rộng, giữ lại các thiết lập triển khai agent/trong `azure.yaml`, kiểm thử cục bộ bằng Agent Inspector và tải mã lên để Foundry dựng từ xa. Cài đặt evaluations riêng và cài đặt lại các tiện ích mở rộng cần thiết trên trình chạy CI. |
| `azd 1.37.0` | Bổ sung API xem trước triển khai ổn định và sửa lỗi chỉnh sửa tiện ích mở rộng ghi đè các `azure.yaml` thiết lập không liên quan. |
| `azd 1.37.1` | Sửa lỗi truyền Ctrl+C qua các tiện ích mở rộng và phân biệt thao tác hủy với/hết thời gian chờ và lỗi chung. |
| `azd 1.37.2` | Cải thiện xác thực cấp phát: cảnh báo nghiêm trọng mặc định là **Không**, thất bại nếu không có xác nhận trong các lần chạy không giám sát, và thao tác hủy bỏ qua các hook sau cấp phát. Đồng thời sửa các giá trị môi trường chưa được phân giải trong danh sách từ chối Deployment Stacks khi bật tính năng alpha đó. |
| Agents `beta.22` | Di chuyển evaluation sang `azd ai eval`, chuyển tối ưu hóa sang API GA v1, yêu cầu `toolboxes`dạng số nhiều và tách các tùy chọn tham gia xem trước cho managed-harness, voice và tác vụ chạy lâu. Sửa lỗi chọn mô hình theo môi trường và xác thực toolbox. |
| Agents `beta.23` | Cung cấp `init --harness`; sửa lỗi đầu ra câu trả lời A2A 0.3, đường dẫn prompt-agent không hợp lệ/các mô-đun giữa những lớp cơ sở hạ tầng, chẩn đoán thời gian chờ kích hoạt và cảnh báo RBAC dành cho nhà phát triển được giữ lại. |
| Evaluations `beta.2` | Yêu cầu cấu hình evaluation theo camelCase, bổ sung cách soạn hội thoại mô phỏng/tĩnh và nguồn tệp cục bộ được chỉ định rõ ràng; đồng thời sửa lỗi nhận dạng tập dữ liệu/xử lý phiên bản, số lượng cổng chất lượng và chẩn đoán lượt chạy thất bại. |

Thời gian chờ kích hoạt agent **không** chứng minh rằng triển khai thất bại: hãy kiểm tra phiên bản đã thử triển khai và trạng thái của phiên bản đó trước khi thử lại. Cảnh báo RBAC dành cho nhà phát triển có thể vẫn còn dù cấp phát thành công; hãy khắc phục quyền truy cập còn thiếu trước khi gọi với tư cách nhà phát triển đó.

Các hàng beta ở trên mô tả những bản sửa lỗi và ranh giới di chuyển trước đây, không phải yêu cầu ghim các dự án mới vào những phiên bản đó.

Nguồn: [Thông báo Foundry GA](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [Các bản phát hành AZD](https://github.com/Azure/azure-dev/releases), [Bản phát hành agents beta.23](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [Di chuyển agents beta.22](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), và [Bản phát hành evaluations beta.2](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Các tiện ích mở rộng `skills` và `connections` được đóng gói là gì?**

Các tiện ích này được cài đặt cùng gói cốt lõi nhưng phục vụ những mục đích khác nhau:

- **`azure.ai.skills`** — Một **kỹ năng** đóng gói các hướng dẫn hành vi có thể tái sử dụng cho agent. Chia sẻ hướng dẫn đã được xem xét giữa các agent thay vì sao chép chúng. Bản thân kỹ năng không triển khai công cụ hay cấp quyền truy cập dữ liệu; hãy dùng toolbox và mã ứng dụng để thực thi công cụ.
- **`azure.ai.connections`** — Một **kết nối** là liên kết được quản lý từ dự án Foundry đến tài nguyên bên ngoài mà agent cần—chẳng hạn như nguồn dữ liệu (như Azure AI Search), điểm cuối công cụ hoặc dịch vụ khác. Kết nối tập trung hóa *nơi* và *cách* agent truy cập dữ liệu, nhờ đó thông tin xác thực và điểm cuối được quản lý tập trung thay vì phân tán trong mã.

Bạn không cần cấu hình mọi khả năng trong gói để triển khai agent đầu tiên. Hãy dùng kỹ năng khi các agent chia sẻ hướng dẫn hành vi và dùng kết nối khi chúng chia sẻ tài nguyên bên ngoài.

### Khởi tạo dự án Agent bằng `azd ai agent init`

Lệnh `azd ai agent init` tạo bộ khung cho một dự án agent Microsoft Foundry. Để xem ví dụ triển khai mã có thể chạy được với Python 3.13+ và uv hiện hành, hãy làm theo [hướng dẫn về hosted agent GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Thay vào đó, các lệnh bên dưới minh họa cách áp dụng **của riêng bạn** mẫu dự án `azure.yaml` hiện hành; mẫu cục bộ được nêu tên không có trong khóa học này:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Các cờ chính:**

| Cờ | Mô tả |
|------|-------------|
| `-t, --template` | Đường dẫn hoặc URI GitHub được hỗ trợ tới một `azure.yaml` tài liệu dự án |
| `-p, --project-id` | ID dự án Microsoft Foundry hiện có cho môi trường azd của bạn |
| `-s, --src` | Thư mục nguồn cho các agent được tạo, hoặc thư mục đích khi áp dụng một dự án |
| `--deploy-mode code` | Tải mã nguồn lên để Foundry dựng từ xa thay vì dựng bộ chứa cục bộ |
| `--model-deployment` | Dùng lại một triển khai mô hình hiện có có tên khi khởi tạo |
| `--kind` | Khởi tạo một `hosted`, `prompt`, hoặc bản xem trước `prompt-voice` agent |
| `--harness` | Bộ thực thi tùy chọn cho `--kind prompt`; cần bật tùy chọn tham gia xem trước tương ứng |
| `-e, --environment` | Môi trường azd cần sử dụng |

`--manifest`/`-m` là bí danh đã lỗi thời của `--template`/`-t`; đổi tên cờ không chuyển đổi tệp kê khai cũ thành tài liệu dự án hiện hành. `--host containerapp` không phải là cờ hiện hành của agent-init. Với ứng dụng Container Apps thông thường, hãy dùng `azd init --template` với mẫu khai báo `host: containerapp`.

Với một dự án hiện có có chính xác một `azure.ai.project` dịch vụ, `azd ai agent add support-agent --file ./agents/support-agent.yaml` thêm hoặc cập nhật định nghĩa agent trực tiếp mà không cấp phát hay triển khai. Các lệnh runtime từ chối định nghĩa ngầm kiểu cũ `agent.yaml`/AgentManifest và service lồng nhau; hãy di chuyển chúng sang một `config:` dịch vụ hiện hành. Khi init in ra một `azure.ai.agent` bước tiếp theo, hãy chạy bước đó trước khi `cd` : init không thay đổi thư mục shell của bạn. `azd up`trong shell.

**Mẹo dành cho môi trường sản xuất**: Dùng `--project-id` để kết nối trực tiếp với một dự án Foundry hiện có, liên kết mã agent và tài nguyên đám mây ngay từ đầu.

#### Tính năng xem trước tùy chọn

Managed harness, voice và lệnh gọi chạy lâu đều bị tắt riêng theo mặc định. Chỉ đặt công tắc tương ứng với tính năng bạn cần trong **shell/môi trường của tiến trình CI**, chứ không phải bằng `azd env set`:

| Tính năng | Biến môi trường tiến trình |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Lệnh gọi chạy lâu | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Ví dụ, dùng `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` trong Bash hoặc `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` trong PowerShell trước khi chạy lệnh tương ứng. Một công tắc không bật các tính năng khác. Xem [README agents đã phát hành](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) để biết tất cả công tắc xem trước và giới hạn.

### Quản lý vòng đời Agent

Tiện ích mở rộng `azure.ai.agents` trong gói hỗ trợ kiểm thử cục bộ và vận hành agent đã triển khai. Cài đặt `azure.ai.evaluations` riêng để đo lường chất lượng:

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

**Tổng quan vòng đời:**

| Giai đoạn | Lệnh | Mục đích trong sản xuất |
|-------|---------|----------------|
| Kiểm thử cục bộ | `azd ai agent run`, sau đó `azd ai agent invoke --local "Test prompt"` | Kiểm tra yêu cầu và phản hồi trước khi triển khai; các lệnh gọi mô hình Azure vẫn phát sinh chi phí |
| Triển khai | `azd deploy` | Ở chế độ mã, dựng mã nguồn đã tải lên từ xa trong Foundry |
| Kiểm thử | `azd ai agent invoke` | Xác thực phản hồi và đo độ trễ trước khi phát hành |
| Chẩn đoán | `azd ai agent doctor`, `azd ai agent monitor --follow` | Kiểm tra thiết lập/quyền và truyền luồng nhật ký agent |
| Kiểm tra | `azd ai agent endpoint show` | Xem lại xác thực điểm cuối/cấu hình; phát hiện sớm các thay đổi có thể gây lỗi |
| Đo lường | `azd ai eval init`, `generate`, `run start` | Xác định, triển khai và chạy các đánh giá có thể lặp lại |
| Cải thiện | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Dùng lại một evaluation tương thích để tối ưu hóa agent |
| Khôi phục | `azd ai agent code download` | Truy xuất chính xác mã nguồn đã triển khai để kiểm tra/và khôi phục phiên bản trước |
| Ngừng hoạt động | `azd ai agent delete --force` | Dọn dẹp agent và các phiên bản của agent |

> Chạy `azd ai agent --help` để kiểm tra các lệnh trong phiên bản đã cài đặt. Gói đã đạt GA; các tính năng xem trước có cổng kiểm soát độc lập vẫn cần được chủ động bật. Trước khi dọn dẹp, hãy phân biệt việc xóa agent với việc xóa dự án: `azd down` xóa nhóm tài nguyên của dự án mới tạo nhưng giữ nguyên tài nguyên của dự án được dùng lại. Làm theo [hướng dẫn dọn dẹp](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hỗ trợ hosted, prompt và voice agent, nhưng chỉ cập nhật điểm cuối cho hosted agent; workflow agent không được hỗ trợ. Tải mã xuống và ví dụ ngừng hoạt động hosted agent ở trên không phải là thao tác chung cho mọi loại agent.

#### Di chuyển Evaluation và kiểm tra chất lượng

Bắt đầu từ agents **1.0.0-beta.22 (2026-10-23)**, các lệnh `azd ai agent eval` cũ cung cấp hướng dẫn di chuyển thay cho quy trình evaluation trước đây. Đừng sao chép các ví dụ `eval generate --dataset ...` cũ: evaluation hiện nằm dưới **`azd ai eval`**.

Trong một dự án agent đã khởi tạo, hãy xác thực bằng `azd auth login`, xác nhận môi trường được chọn/dự án Foundry rồi cài đặt `azure.ai.evaluations`. Cần có một lượt triển khai mô hình giám khảo để chấm điểm dựa trên mô hình; việc tạo dữ liệu và mô phỏng hội thoại có thể cần lựa chọn mô hình riêng và phát sinh thêm chi phí.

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

Với ví dụ trong thông báo GA, hãy chọn **Bộ dữ liệu và bộ đánh giá** và **Lượt** trong quá trình tạo, sau đó chọn những tài sản đã được rà soát đó cùng một mô hình giám khảo trong lúc khởi tạo. Hãy làm theo các bước tiếp theo được in ra thay vì cho rằng tài sản đã tạo được đăng ký sẵn. Bạn cũng có thể khởi tạo với bộ dữ liệu đã được rà soát hiện có/rubric mà không tạo dữ liệu mới. Cấu hình đánh giá thường nằm trong `evals/azure.eval.yaml`, được tham chiếu bởi `azure.ai.eval` dịch vụ trong `azure.yaml`. Các khóa dùng **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); các khóa cấu hình snake_case cũ sẽ bị từ chối. Đường dẫn bên trong cấu hình được tham chiếu được phân giải tương đối với tệp đó, không phải thư mục gốc của kho lưu trữ.

Đối với đánh giá hội thoại, hãy chọn **tĩnh** để chấm điểm các bản ghi hội thoại đã hoàn tất mà không gọi agent, hoặc **mô phỏng** để tạo hội thoại từ các hạt giống tình huống. Mô phỏng cần có một đích agent, một mô hình mô phỏng và một lựa chọn mô hình giám khảo riêng. Với các lệnh chạy không cần giám sát, hãy cung cấp những đầu vào được liệt kê bởi `azd ai eval init --help` và `azd ai eval generate --help`; đừng cho rằng mô hình tạo dữ liệu cũng là mô hình giám khảo hoặc mô hình mô phỏng.

Đối với CI, hãy định cấu hình chính sách chất lượng tường minh bằng `azd ai eval run start --help` (`--fail-on`) và xem mã thoát khác 0 của máy chủ là lỗi. Một lượt chạy hoàn tất không đồng nghĩa với việc đạt yêu cầu chất lượng. Hãy xem xét các hàng/bị lỗi và chẩn đoán; số lượng kết quả bị thiếu hoặc không nhất quán không phải là bằng chứng thành công. Bộ dữ liệu đã đăng ký giữ nguyên danh tính dịch vụ và/phiên bản; `--max-samples` không thể tạo tập con từ bộ dữ liệu đã đăng ký. Hãy chủ động phát hành một bộ dữ liệu nhỏ hơn hoặc dùng nguồn tệp cục bộ được hỗ trợ.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Cổng tỷ lệ đạt sử dụng số trường hợp kiểm thử đạt chia cho tổng số trường hợp kiểm thử; các hàng không đạt, bị lỗi, bị bỏ qua và không đạt theo cách khác đều được tính là không đạt. Đừng kết hợp cổng này với `--no-wait`, lệnh này trả về trước khi có kết quả đánh giá.

#### Di chuyển cấu hình tối ưu hóa

Tính năng tối ưu hóa hiện sử dụng API GA v1. Để sử dụng lại một lượt đánh giá tương thích **dựa trên bộ dữ liệu ở cấp lượt** từ quy trình mới:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` chọn một lượt đánh giá; `--eval-config` chọn tệp cấu hình của lượt đánh giá đó (bao gồm các định nghĩa dựa trên tệp). `--config` thay vào đó, hãy dùng một **yêu cầu API tối ưu hóa độc lập** ở định dạng YAML hoặc JSON. Đừng truyền một agent cũ `eval.yaml` hoặc `azure.eval.yaml` mới `--config`cho `--config` cùng với `--eval`/`--eval-config`. Các lượt đánh giá hội thoại, dựa trên trace hoặc mô phỏng không thể thay thế cho lối tắt tối ưu hóa dựa trên bộ dữ liệu; hãy dùng định dạng yêu cầu tối ưu hóa được hỗ trợ cho những tình huống đó. Hãy xem xét các ứng viên trước khi áp dụng hoặc triển khai chúng.

Xem [tài liệu tham khảo về các lượt đánh giá trong bản phát hành đã được rà soát](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) và [mã nguồn lệnh tối ưu hóa trong bản phát hành đã được rà soát](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) để biết chính xác các tùy chọn.

#### Bản xem trước triển khai agent được lưu trữ chỉ đọc

Đối với môi trường hiện có được liên kết với Foundry, có một `azure.ai.agent` dịch vụ hợp nhất với `kind: hosted`, hãy so sánh cấu hình được hỗ trợ trước khi triển khai:

```bash
azd deploy <service-name> --preview --no-prompt
```

Bản xem trước này không triển khai agent. Đây không phải là bản so sánh đầy đủ về cơ sở hạ tầng và/bảo mật: prompt/giọng nói/các agent quy trình, bố cục cấu hình cũ và một số thiết lập được lưu trữ nằm ngoài phạm vi. Kết quả `unknown` không đồng nghĩa với việc được phê duyệt triển khai. Không có lệnh `azd ai agent deploy` độc lập hoặc lệnh agent `--dry-run` ; hãy dùng quy trình triển khai cốt lõi.

### Model Context Protocol (MCP) với `azd mcp`

AZD có hỗ trợ tích hợp sẵn cho máy chủ MCP (Alpha), cho phép các agent AI và công cụ tương tác với tài nguyên Azure của bạn thông qua một giao thức được chuẩn hóa:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

Máy chủ MCP cung cấp ngữ cảnh dự án azd của bạn—môi trường, dịch vụ và tài nguyên Azure—cho các công cụ phát triển ứng dụng AI. Điều này cho phép:

- **Triển khai có hỗ trợ AI**: Cho phép các agent lập trình truy vấn trạng thái dự án và kích hoạt triển khai
- **Khám phá tài nguyên**: Các công cụ AI có thể khám phá những tài nguyên Azure mà dự án của bạn sử dụng
- **Quản lý môi trường**: Các agent có thể chuyển đổi giữa môi trường dev/staging/và production

### Tạo cơ sở hạ tầng bằng `azd infra generate`

Đối với khối lượng công việc AI trong môi trường production, bạn có thể tạo và tùy chỉnh Cơ sở hạ tầng dưới dạng mã thay vì dựa vào việc cấp phát tự động:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Mức hỗ trợ phụ thuộc vào máy chủ/dự án và các nhà cung cấp đã cài đặt; đây không phải là lệnh đảo ngược tổng quát để phân tích bất kỳ tài nguyên Azure nào hoặc cam kết tạo cả Bicep lẫn Terraform. Hãy chạy `azd infra generate --help` và kiểm tra định dạng được tạo. Khi được hỗ trợ, việc ghi IaC ra đĩa cho phép bạn:
- Rà soát và kiểm tra cơ sở hạ tầng trước khi triển khai
- Thêm chính sách bảo mật tùy chỉnh (quy tắc mạng, điểm cuối riêng)
- Tích hợp với các quy trình rà soát IaC hiện có
- Quản lý phiên bản các thay đổi cơ sở hạ tầng riêng biệt với mã ứng dụng

### Hook trong vòng đời production

Hook của AZD cho phép bạn chèn logic tùy chỉnh vào mọi giai đoạn của vòng đời triển khai—điều tối quan trọng đối với quy trình AI production:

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

**Các hook production được khuyến nghị cho khối lượng công việc AI:**

| Hook | Trường hợp sử dụng |
|------|----------|
| `preprovision` | Xác thực hạn mức thuê bao cho dung lượng mô hình AI |
| `postprovision` | Xác minh kết nối riêng và đầu ra tài nguyên bắt buộc |
| `predeploy` | Chạy kiểm thử an toàn AI, xác thực mẫu prompt |
| `postdeploy` | Kiểm thử phản hồi agent, xác minh kết nối mô hình |

### Cấu hình quy trình/CI/CD

Trước tiên, hãy xác thực dự án cục bộ và hoàn tất thành công một lượt chạy `azd up`. Sau đó dùng `azd pipeline config` để kết nối dự án với GitHub Actions hoặc Azure Pipelines bằng xác thực Azure an toàn:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Lệnh này:
- Tạo hoặc cấu hình danh tính quy trình; hãy rà soát phạm vi vai trò/và quyền thay vì cho rằng chúng tuân theo nguyên tắc đặc quyền tối thiểu
- Cấu hình thông tin xác thực liên kết (không lưu bí mật)
- Tạo hoặc cập nhật tệp định nghĩa quy trình
- Đặt các biến môi trường cần thiết trong hệ thống/CI/CD của bạn

#### Từng bước: quy trình GitHub Actions đầu tiên của bạn

Dưới đây là hướng dẫn đầy đủ từ một dự án azd đang hoạt động đến triển khai tự động mỗi khi có lần đẩy mã.

**1. Đảm bảo dự án của bạn nằm trên GitHub**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Chạy cấu hình quy trình**

```bash
azd pipeline config --provider github
```

azd sẽ tương tác với bạn để:
- Hỏi bạn muốn nhắm đến thuê bao Azure và môi trường nào
- Tạo một **đăng ký ứng dụng + service principal Entra** cho quy trình
- Thiết lập **thông tin xác thực liên kết (OIDC)**—để GitHub xác thực với Azure bằng token ngắn hạn và **không lưu trữ bí mật**
- Đẩy các **biến** bắt buộc lên repo GitHub của bạn (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Tìm hiểu quy trình làm việc được tạo**

Đối với một mẫu được hỗ trợ, hãy cấu hình và/rà soát `.github/workflows/azure-dev.yml`. Ví dụ Foundry sau đây giữ lại các thiết lập checkout, đăng nhập OIDC và môi trường đích, đồng thời cài đặt gói GA cùng tính năng đánh giá trên runner. Bổ sung yêu cầu về bộ công cụ và nhà cung cấp cơ sở hạ tầng của ứng dụng; với Terraform, giữ lại các bước thiết lập, trạng thái từ xa và xác thực được tạo. Chọn và ghim phiên bản AZD đã được rà soát, từ 1.37.0 trở lên; đoạn trích này dùng phiên bản tối thiểu trong thông báo.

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

Bước đánh giá yêu cầu một tệp `evals/azure.eval.yaml`được commit, tham chiếu dịch vụ trong `azure.yaml`, các tài sản kiểm thử không chứa bí mật đã được rà soát và quyền truy cập của quy trình vào bộ dữ liệu, bộ đánh giá và lượt triển khai mô hình được tham chiếu. Hãy cấu hình lượt `quality` đánh giá trước khi bật bước này; nếu dự án không sử dụng tính năng đánh giá, hãy bỏ cả bước này lẫn phần cài đặt tính năng đó. Chỉ riêng việc chạy hoàn tất không tạo thành cổng chất lượng: ví dụ này yêu cầu ít nhất 90% tổng số trường hợp phải đạt.

Dùng một môi trường AZD riêng và các phê duyệt phù hợp cho từng giai đoạn. Nhóm đồng thời hóa chỉ tuần tự hóa quy trình này, không bao gồm các công cụ hoặc kho lưu trữ khác đang cập nhật cùng agent. Cấp cho danh tính quy trình các quyền Foundry và quyền tài nguyên cần thiết; lưu mọi thông tin xác thực thời gian chạy cần dùng trong secrets, không phải trong cấu hình được commit. Xem [hướng dẫn CI Foundry đầy đủ/CD](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) để biết các yêu cầu cụ thể theo nhà cung cấp.

**4. Xác minh hoạt động**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Mở tab **Actions** trong repo GitHub của bạn và theo dõi lượt chạy quy trình `azd provision` và `azd deploy` một cách tự động.

> **Vì sao thông tin xác thực liên kết lại quan trọng:** các quy trình cũ lưu client secret trong GitHub. Thông tin xác thực liên kết OIDC loại bỏ hoàn toàn bí mật đó—GitHub yêu cầu một token ngắn hạn khi chạy, an toàn hơn và không cần xoay vòng hay lo bị rò rỉ. Đây là thiết lập mặc định mà `azd pipeline config` cấu hình.

> **Secrets và biến:** các mã định danh không nhạy cảm (`AZURE_CLIENT_ID`, v.v.) được đưa vào **biến**. Nếu ứng dụng thực sự cần một bí mật trong lúc build, hãy thêm bí mật đó dưới dạng GitHub **secret** và tham chiếu bằng `${{ secrets.NAME }}`—nhưng nên ưu tiên Key Vault + danh tính được quản lý trong lúc chạy (xem [Chương 3](../chapter-03-configuration/authsecurity.md)).

**Quy trình production với cấu hình quy trình:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Từng bước: Azure DevOps Pipelines

Bạn thích Azure DevOps hơn GitHub Actions? azd hỗ trợ sẵn thông qua `azdo` nhà cung cấp. Quy trình gần như giống hệt—azd tạo tệp quy trình, tạo kết nối dịch vụ và thiết lập xác thực.

**1. Đảm bảo bạn có một dự án Azure DevOps**

Bạn cần có một tổ chức và một dự án tại `https://dev.azure.com/<your-org>`. Tạo Personal Access Token (PAT) với các phạm vi **Build (Read & execute)**, **Code (Read & write)**, và **Service Connections (Read, query & manage)** —azd sẽ yêu cầu bạn cung cấp token này.

**2. Cấu hình quy trình**

```bash
azd pipeline config --provider azdo
```

azd sẽ:
- Yêu cầu tổ chức và dự án Azure DevOps của bạn
- Tạo (hoặc dùng lại) một **kết nối dịch vụ** tới Azure bằng service principal
- Cấu hình **liên kết danh tính khối lượng công việc (OIDC)** để không lưu client secret
- Cấu hình định nghĩa quy trình (thường `.azdo/pipelines/azure-dev.yml`) từ mẫu quy trình của dự án

**3. Rà soát quy trình được tạo**

Dùng quy trình được tạo cho dự án, bao gồm các bước **kết nối dịch vụ Azure và xác thực AZD**. Tài liệu chính thức về [thiết lập Azure Pipelines](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) cung cấp đoạn cài đặt bên dưới; đây chỉ là phần **cài đặt**, , không phải quy trình triển khai có xác thực có thể chạy được:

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

Cài tiện ích AZD Azure DevOps nếu tác vụ đó chưa có trong tổ chức của bạn. Đối với các tác vụ Foundry, hãy xác minh AZD 1.37.0+ và cài đặt `microsoft.foundry` trên runner, cùng với `azure.ai.evaluations` khi cần đánh giá. Đừng sao chép các bước `azd provision`/`azd deploy` shell rời rạc mà không có xác thực: việc đã cấu hình kết nối dịch vụ không tự động đăng nhập mọi tiến trình vào AZD. Hãy làm theo đăng nhập OIDC và ngữ cảnh tác vụ được ủy quyền trong mẫu đã tạo, đồng thời cung cấp môi trường đã chọn,/thuê bao/vị trí.

**4. Nguồn của các biến**

azd lưu các giá trị môi trường (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) dưới dạng **nhóm biến** trong Azure DevOps để quy trình có thể đọc. Bạn có thể xem và chỉnh sửa chúng tại **Pipelines → Library**.

> **Lợi ích OIDC tương tự GitHub:** nhà cung cấp `azdo` cũng cấu hình liên kết danh tính khối lượng công việc theo mặc định, vì vậy không có client secret nào được lưu trong kết nối dịch vụ—Azure DevOps trao đổi token ngắn hạn khi chạy. Chỉ truyền `--auth-type client-credentials` nếu tổ chức của bạn chưa thể dùng OIDC.

**5. Chạy quy trình**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Mở **Pipelines** trong Azure DevOps để theo dõi `azd provision` và `azd deploy` chạy.

### Thêm thành phần bằng `azd add`

Thêm dần các dịch vụ Azure vào dự án hiện có:

```bash
# Add a new service component interactively
azd add
```

Điều này đặc biệt hữu ích khi mở rộng các ứng dụng AI production—ví dụ như thêm dịch vụ tìm kiếm vector, điểm cuối agent mới hoặc thành phần giám sát vào một triển khai hiện có.

## Tài nguyên bổ sung

- **Khung kiến trúc Azure Well-Architected**: [Hướng dẫn về khối lượng công việc AI](https://learn.microsoft.com/azure/well-architected/ai/)
- **Tài liệu Microsoft Foundry**: [Tài liệu chính thức](https://learn.microsoft.com/azure/ai-studio/)
- **Mẫu cộng đồng**: [Mẫu Azure](https://github.com/Azure-Samples)
- **Cộng đồng Discord**: [#kênh Azure](https://discord.gg/microsoft-azure)
- **Agent Skills cho Azure**: [microsoft/github-copilot-for-azure trên skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - Các kỹ năng agent có thể tái sử dụng cho Azure AI, Foundry, triển khai, tối ưu hóa chi phí và chẩn đoán. Cài đặt trong trình soạn thảo của bạn:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Điều hướng chương:**
- **📚 Trang chủ khóa học**: [AZD Cho Người Mới Bắt Đầu](../../README.md)
- **📖 Chương hiện tại**: Chương 8 - Mẫu hình production và doanh nghiệp
- **⬅️ Chương trước**: [Chương 7: Khắc phục sự cố](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Cũng liên quan**: [Phòng thực hành AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Hoàn thành khóa học**: [AZD dành cho người mới bắt đầu](../../README.md)

**Hãy nhớ rằng**: Khối lượng công việc AI trong môi trường sản xuất đòi hỏi phải lập kế hoạch cẩn thận, giám sát và tối ưu hóa liên tục. Hãy bắt đầu với các mẫu này và điều chỉnh cho phù hợp với yêu cầu cụ thể của bạn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->