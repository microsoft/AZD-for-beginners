# AZD를 활용한 프로덕션 AI 워크로드 모범 사례

**챕터 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 8장 - 프로덕션 및 엔터프라이즈 패턴
- **⬅이전 챕터**: [7장: 문제 해결](../chapter-07-troubleshooting/debugging.md)
- **⬅관련 자료**: [AI 워크숍 실습](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 강좌 완료**: [초보자를 위한 AZD](../../README.md)

## 개요

이 가이드에서는 Azure Developer CLI를 사용하는 프로덕션 AI 설계 패턴을 설명합니다 (AZD). 이 문서는 설계 참고 자료이며, 배포 가능한 애플리케이션이나 프로덕션 인증이 아닙니다.

**예제의 범위:** 완전한 것으로 명시하지 않는 한, Bicep 조각은 상위 템플릿의 매개 변수와 참조 리소스가 있다고 가정합니다. 호스트 이미지/플랜, ID, 역할 할당, DNS, 출력 및 기타 필수 통합 요소는 생략되어 있습니다. YAML 서비스 경로와 훅/테스트 스크립트는 **자체 애플리케이션**; 에서 만들어야 하는 예시 파일이며, 이 강좌에서 제공하지 않습니다. 작동하는 AZD 샘플을 기반으로 전체 인프라를 컴파일하고 프로덕션에 적용하기 전에 격리된 환경에서 테스트하세요.

## 다루는 주요 과제

일반적인 프로덕션 과제에는 다중 서비스 배포, ID 및 비밀 관리, 확장, 비용 제어, 모니터링이 포함됩니다. 여기서는 각 과제의 발생 빈도를 측정했다고 주장하지 않습니다.

## 프로덕션 AI 아키텍처 패턴

### 패턴 1: 마이크로서비스 AI 아키텍처

**사용 시기**: 여러 기능을 갖춘 복잡한 AI 애플리케이션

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

**AZD 구현**:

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

### 패턴 2: 이벤트 기반 AI 처리

**사용 시기**: 일괄 처리, 문서 분석, 비동기 워크플로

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

이 코드는 네임스페이스 조각만 생성하며 허브, 큐, 구독 또는 Function 트리거는 생성하지 않습니다. 실행 가능한 Function에는 호스팅 플랜, 런타임/스토리지 구성, 연결된 ID, RBAC 및 네트워크 액세스도 필요합니다. Key Vault 참조에는 비밀 읽기 권한이 필요하며, 엔드포인트 URL 자체는 자격 증명이 아닙니다.

## AI 에이전트 상태 이해하기

기존 웹 앱에 문제가 생기면 페이지가 로드되지 않거나, API가 오류를 반환하거나, 배포가 실패하는 등 익숙한 증상이 나타납니다. AI 기반 애플리케이션에서도 같은 문제가 모두 발생할 수 있지만, 명확한 오류 메시지 없이 더 미묘하게 잘못 동작할 수도 있습니다.

이 섹션은 AI 워크로드 모니터링에 대한 개념을 정립하여 문제가 의심될 때 어디를 살펴봐야 하는지 이해하도록 돕습니다.

### 에이전트 상태와 기존 앱 상태의 차이

기존 앱에서도 미묘한 정확성 문제가 발생할 수 있습니다. AI 에이전트는 일반적인 가용성 및 정확성 문제에 더해 비결정적인 응답 품질이라는 요소를 추가합니다. 에이전트 상태를 두 계층으로 생각해 보세요.

| 계층 | 확인할 사항 | 확인할 위치 |
|-------|--------------|---------------|
| **인프라 상태** | 서비스가 실행 중인가요? 리소스가 프로비저닝되었나요? 엔드포인트에 연결할 수 있나요? | `azd monitor`, Azure Portal 리소스 상태, 컨테이너/앱 로그 |
| **동작 상태** | 에이전트가 정확하게 응답하나요? 응답이 적시에 제공되나요? 모델이 올바르게 호출되고 있나요? | Application Insights 추적, 모델 호출 지연 시간 메트릭, 응답 품질 로그 |

인프라 상태는 익숙한 개념으로, 모든 azd 앱에서 동일합니다. 동작 상태는 AI 워크로드에 추가되는 새로운 계층입니다.

### AI 앱이 예상대로 동작하지 않을 때 확인할 곳

AI 애플리케이션이 예상한 결과를 생성하지 않는다면 다음 개념적 체크리스트를 참고하세요.

1. **기본 사항부터 확인.** 앱이 실행 중인가요? 종속 항목에 연결할 수 있나요? 다른 앱과 마찬가지로 `azd monitor` 및 리소스 상태를 확인하세요.
2. **모델 연결 확인.** 애플리케이션이 AI 모델을 성공적으로 호출하고 있나요? 실패하거나 시간이 초과된 모델 호출은 AI 앱 문제의 가장 흔한 원인이며 애플리케이션 로그에 표시됩니다.
3. **입력과 그라운딩을 안전하게 검사.** 잘못된 답변은 검색, 지침, 모델의 한계 또는 도구 실행으로 인해 발생할 수 있습니다. 액세스가 통제되고 민감 정보가 제거된 진단 데이터를 사용하고, 프로덕션에서 프롬프트/응답 로깅을 무분별하게 활성화하지 마세요.
4. **응답 지연 시간 검토.** AI 모델 호출은 일반적인 API 호출보다 느립니다. 앱이 느리게 느껴진다면 모델 응답 시간이 늘어났는지 확인하세요. 이는 스로틀링, 용량 제한 또는 지역 수준의 혼잡을 나타낼 수 있습니다.
5. **비용 신호 주시.** 예상치 못한 토큰 사용량 또는 API 호출 급증은 반복 실행, 잘못 구성된 프롬프트 또는 과도한 재시도를 나타낼 수 있습니다.

관측 도구를 당장 숙달할 필요는 없습니다. 핵심은 AI 애플리케이션에는 모니터링해야 할 추가 동작 계층이 있으며, azd의 기본 제공 모니터링 (`azd monitor`) 이 두 계층을 모두 조사할 수 있는 출발점을 제공한다는 점입니다.

---

## 보안 모범 사례

### 1. 제로 트러스트 보안 모델

**구현 전략**:
- 인증 없는 서비스 간 통신 금지
- 모든 API 호출에 관리 ID 사용
- 프라이빗 엔드포인트를 통한 네트워크 격리
- 최소 권한 액세스 제어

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

### 2. 안전한 비밀 관리

**Key Vault 통합 패턴**:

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

런타임 ID에 `Key Vault Secrets User` 를 적절한 범위에서 할당하고 호스트에 연결하세요. `enableRbacAuthorization` 만으로는 액세스 권한이 부여되지 않습니다. OpenAI 관리 ID 인증에는 `disableLocalAuth: true`을 사용하는 것이 좋습니다. 선택적 키 비밀은 의도적으로 키를 활성화한 계정에서만 의미가 있으며, 프로비저닝 주체에도 비밀 쓰기 권한이 필요합니다.

### 3. 네트워크 보안

**프라이빗 엔드포인트 구성**:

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

프라이빗 엔드포인트에는 프라이빗 DNS 영역 그룹/VNet 링크 및 애플리케이션 VNet 통합도 필요합니다. 프라이빗 엔드포인트가 퍼블릭 액세스를 자동으로 차단하지는 않습니다. 프라이빗 연결과 배포 액세스를 검증한 후 AI 계정의 퍼블릭 네트워크 액세스를 명시적으로 비활성화하세요.

## 성능 및 확장

### 1. 자동 확장 전략

**Container Apps 자동 확장**:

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

### 2. 캐싱 전략

**AI 응답용 Redis 캐시**:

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

Azure Cache for Redis Basic/Standard/Premium은 [서비스 종료 절차](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)를 밟고 있습니다. 새 프로덕션 시스템에 이 레거시 리소스를 복사하는 대신 새 설계에는 Azure Managed Redis와 문서화된 SKU, ID 및 TLS 구성을 사용하세요. 연결 문자열 줄은 자격 증명이 아닌, 작동하지 않는 자리 표시자입니다. 캐시 키는 권한 부여, 모델/지침 및 검색 버전별로 분할하고 만료를 설정하세요. 쿼리만 기준으로 공유하는 캐시는 다른 사용자의 데이터를 노출할 수 있습니다.

### 3. 부하 분산 및 트래픽 관리

**WAF가 포함된 Application Gateway**:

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

이는 게이트웨이 리소스의 일부입니다. 실제 배포에는 게이트웨이 서브넷/IP 구성, 프런트 엔드 IP 및 포트, TLS 수신기/인증서, 백엔드 HTTP 설정/프로브, 라우팅 규칙과 우선순위 및 검토된 WAF 정책도 필요합니다. TLS 호스트 이름/SNI 및 인증은 Container App 백엔드와 일치해야 합니다.

## 💰 비용 최적화

### 1. 리소스 적정 크기 조정

**환경별 구성**:

이 이름들은 **예시용 사용자 지정 템플릿 입력**, 이며 자동 AZD 설정이 아닙니다. 먼저 각각을 `infra/main.parameters.json`/Bicep 및 호스트 구성에 매핑하세요. 예를 들어 RAG 샘플은 아래의 일반적인 이름 대신 `AZURE_SEARCH_SERVICE_SKU` 및 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`을 사용합니다. 실제 리소스에서 Container Apps 메모리에는 다음과 같은 지원 단위를 지정하세요. `1Gi` 인프라 변경 사항을 적용하려면 `azd up` 또는 `azd provision`; `azd deploy` 을 사용하세요. 이것만으로는 Bicep 변경 사항이 적용되지 않습니다.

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

### 2. 비용 모니터링 및 예산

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

예제의 수신자를 바꾸고 범위/권한을 확인하세요. 예산 경고는 지연된 청구 데이터를 사용하며 지출 한도를 강제하지 않습니다.

### 3. 토큰 사용량 최적화

**OpenAI 비용 관리**:

이는 UI 미리 보기를 위한 문자 기반 추정일 뿐이며, <strong>아닙니다</strong> : 모델 토큰 제한 검증기가 아닙니다. 프로덕션 코드에서는 배포된 모델에 적합한 토크나이저를 사용하고 시스템 지침, 도구 스키마, 대화 기록 및 출력 예산을 고려해야 합니다. 크기가 너무 큰 사용자 메시지는 조용히 잘라내지 말고 거부하세요.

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

## 모니터링 및 관측 가능성

### 1. 포괄적인 Application Insights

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

### 2. AI 전용 모니터링

**AI 메트릭용 사용자 지정 대시보드**:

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

이 JSON은 가져올 수 있는 Azure 포털 대시보드 스키마가 아니라 애플리케이션에서 정의한 개략적인 예시입니다. 토큰/비용 쿼리를 사용하려면 앱이 해당 사용자 지정 메트릭을 정확히 내보내야 하며, AZD가 메트릭을 생성하지는 않습니다. 종속성 필터를 실제 모델 엔드포인트/스팬 이름에 맞게 조정하세요.

### 3. 상태 확인 및 가동 시간 모니터링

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

## 재해 복구 및 고가용성

앞의 테스트는 기존 App Service `webApp` 및 Application Insights 리소스를 가정합니다. 표준 가용성 테스트는 유료이며 연결 가능한 엔드포인트가 필요합니다. 프라이빗 전용 앱에는 적절한 프라이빗 모니터링 설계가 필요합니다. URL ping 테스트는 더 이상 사용되지 않으므로 다음을 사용하세요. [표준 가용성 테스트](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. 다중 지역 배포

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

환경 변수는 리소스 위치를 선택하지 않습니다. IaC는 서로 다른 지역 호스트를 프로비저닝하고 각 서비스를 `resourceName` 또는 `azd-service-name` 태그로 바인딩해야 합니다. Traffic Manager 예제는 **별도의 App Service 토폴로지** (`primaryAppService`/`secondaryAppService`)이며 Container Apps 선언을 위한 라우팅이 아닙니다. Container Apps에는 적절하게 구성된 외부 엔드포인트/프런트 도어, TLS/사용자 지정 도메인 라우팅 및 상태 프로브가 필요합니다.

### 2. 데이터 백업 및 복구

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

자격 증명 모음만으로는 아무것도 백업되지 않습니다. 다음을 구성하세요. **워크로드별로 지원되는 정책과 백업 인스턴스**, 원본 권한, 보존 및 복원 테스트. 다음 자료를 참고하세요. [Azure Backup 지원 매트릭스](https://learn.microsoft.com/azure/backup/backup-support-matrix). 호스팅되는 Azure OpenAI 모델 배포를 위한 범용 Azure Backup 정책은 없습니다. 인프라/모델 배포 정의는 소스 제어 시스템에 보관하고, 업로드된 문서, 애플리케이션 데이터 및 미세 조정 아티팩트는 각 백업 서비스가 지원하는 백업/내보내기 기능으로 보호하세요. RPO/RTO를 명시적으로 정의하고 테스트하세요.

## DevOps 및 CI/CD 통합

### 1. GitHub Actions 워크플로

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

이는 워크플로의 **테스트 전용 부분** 이며 다음을 만들었다고 가정합니다. `requirements.txt`, `tests/`및 두 안전 스크립트. 인증된 OIDC 프로비저닝/배포 작업을 다음에서 추가하세요. [CI/CD 파이프라인 구성](#cicd-pipeline-configuration). 여기에 다음을 사용하세요. `needs: test`, 신뢰할 수 있는 푸시/수동 트리거 및 보호된 GitHub 환경. 신뢰할 수 없는 끌어오기 요청 코드를 클라우드 자격 증명으로 배포하지 마세요. 새 실행기에는 선택된 로컬 AZD 환경이 없으므로 환경/구독/위치 입력을 제공하고 다음을 사용하세요. `azd auth login`. 다음만 사용해서는 안 됩니다. `azure/login`.

### 2. 인프라 유효성 검사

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

예상 결과: 예상된 유형이 모두 존재하고 지정된 모델 배포가 프로비저닝된 경우에만 종료 코드가 0이고 완료 메시지가 표시됩니다. 이는 인벤토리/프로비저닝 상태를 확인하며, **확인하지 않습니다** : 리소스 상태, 정확한 토폴로지, RBAC, 네트워크 연결 가능성 또는 모델 동작은 확인하지 않습니다. 예상 유형을 아키텍처에 맞게 조정한 다음 별도의 인증된 애플리케이션 준비 상태 테스트를 수행하세요.

## 프로덕션 준비 상태 체크리스트

### 보안 ✅
- [ ] 모든 서비스에서 관리 ID 사용
- [ ] Key Vault에 비밀 저장
- [ ] 프라이빗 엔드포인트 구성
- [ ] 네트워크 보안 그룹 구현
- [ ] 최소 권한 RBAC 적용
- [ ] 퍼블릭 엔드포인트에서 WAF 활성화

### 성능 ✅
- [ ] 자동 확장 구성
- [ ] 캐싱 구현
- [ ] 부하 분산 설정
- [ ] 정적 콘텐츠용 CDN
- [ ] 데이터베이스 연결 풀링
- [ ] 토큰 사용량 최적화

### 모니터링 ✅
- [ ] Application Insights 구성
- [ ] 사용자 지정 메트릭 정의
- [ ] 경고 규칙 설정
- [ ] 대시보드 생성
- [ ] 상태 확인 구현
- [ ] 로그 보존 정책

### 안정성 ✅
- [ ] 다중 지역 배포
- [ ] 백업 및 복구 계획
- [ ] 회로 차단기 구현
- [ ] 재시도 정책 구성
- [ ] 단계적 기능 저하
- [ ] 상태 확인 엔드포인트

### 비용 관리 ✅
- [ ] 예산 경고 구성
- [ ] 리소스 적정 크기 조정
- [ ] 개발/테스트 할인 적용
- [ ] 예약 인스턴스 구매
- [ ] 비용 모니터링 대시보드
- [ ] 정기적인 비용 검토

### 규정 준수 ✅
- [ ] 데이터 보존 위치 요구 사항 충족
- [ ] 감사 로깅 활성화
- [ ] 규정 준수 정책 적용
- [ ] 보안 기준 구현
- [ ] 정기적인 보안 평가
- [ ] 인시던트 대응 계획

## 성능 벤치마크

### 예시 프로덕션 목표

이는 협의하고 부하 테스트할 예시 SLO이며, 측정된 벤치마크나 보장치가 아닙니다. 응답 지연 시간은 모델/출력 길이에 따라 달라지며, 월간 토큰 비용은 토큰 수뿐 아니라 트래픽과 가격에 따라 달라집니다.

| 메트릭 | 목표 | 모니터링 |
|--------|--------|------------|
| **응답 시간** | < 2초 | Application Insights |
| <strong>가용성</strong> | 99.9% | 가동 시간 모니터링 |
| <strong>오류율</strong> | < 0.1% | 애플리케이션 로그 |
| **모델 비용** | < $500/월 (예시 예산) | 비용 관리 |
| **동시 사용자** | 1000+ | 부하 테스트 |
| **복구 시간** | < 1시간 | 재해 복구 테스트 |

### 부하 테스트

다음은 부하 테스트 스크립트의 인터페이스 개요입니다 **직접 구현해야 합니다**; 이 저장소에는 제공되지 않습니다 `scripts/load_test.py`. 선택한 부하 테스트 도구에서 실행하기 전에 요청 페이로드, 인증, 대표 워크로드, 백분위수 지연 시간/오류 검증 및 지출 한도를 정의하세요:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 커뮤니티 모범 사례

Microsoft Foundry Discord 커뮤니티의 의견을 바탕으로 작성:

### 커뮤니티의 주요 권장 사항:

1. **작게 시작해 점진적으로 확장하기**: 기본 SKU로 시작하고 실제 사용량을 바탕으로 확장하세요
2. **모든 항목 모니터링하기**: 첫날부터 종합적인 모니터링을 설정하세요
3. **보안 자동화하기**: 일관된 보안을 위해 인프라를 코드로 관리하세요
4. **철저히 테스트하기**: 파이프라인에 AI 관련 테스트를 포함하세요
5. **비용 계획하기**: 토큰 사용량을 모니터링하고 예산 알림을 일찍 설정하세요

### 피해야 할 일반적인 함정:

- ❌ 코드에 API 키를 하드코딩하기
- ❌ 적절한 모니터링을 설정하지 않기
- ❌ 비용 최적화를 무시하기
- ❌ 장애 시나리오를 테스트하지 않기
- ❌ 상태 확인 없이 배포하기

## AZD AI CLI 명령 및 확장

AZD에는 프로덕션 AI 워크플로를 간소화하는 AI 관련 명령과 확장이 계속 추가되고 있습니다. 이 도구들은 AI 워크로드의 로컬 개발과 프로덕션 배포 간의 격차를 줄여 줍니다.

> **Foundry GA 업데이트 (2026-11-09):** 해당 `microsoft.foundry` 번들은 **1.0 / 일반 공급** 상태에 도달했습니다: [2026년 11월 5일](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). 이 워크플로에는 **`azd >= 1.37.0`** 를 사용하세요. 이전 `azd 1.37.2`, agents beta.23 및 evaluations beta.2 검토는 현재 번들 버전이 아니라 마이그레이션 기록으로 아래에 유지됩니다. 이는 문서/소스 검토이며, 실제 배포 검증이나 모든 선택적 확장, API 또는 미리 보기 기능이 GA라는 주장은 아닙니다.

### AI용 AZD 확장

AZD는 확장 시스템을 사용해 AI 전용 기능을 추가합니다. 다음 명령으로 확장을 설치하고 관리하세요:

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

**사용 가능한 AI 확장:**

| 확장 | 용도 | 상태 |
|-----------|---------|--------|
| `microsoft.foundry` | 아래의 핵심 확장 7개를 설치하는 메타패키지이며, 자체 명령 그룹은 없습니다 | GA 번들 1.0 |
| `azure.ai.agents` | `azd ai agent`: 에이전트 설정, 로컬 실행 및 운영 | 포함됨. 독립적으로 버전 관리됨 |
| `azure.ai.connections` | `azd ai connection`: 프로젝트 연결 | 포함됨. 독립적으로 버전 관리됨 |
| `azure.ai.inspector` | `azd ai inspector`: 로컬 Agent Inspector UI | 포함됨. 독립적으로 버전 관리됨 |
| `azure.ai.projects` | `azd ai project`: 프로젝트 리소스 및 모델 배포 | 포함됨. 독립적으로 버전 관리됨 |
| `azure.ai.routines` | `azd ai routine`: 일정 및 트리거 | 포함됨. 독립적으로 버전 관리됨 |
| `azure.ai.skills` | `azd ai skill`: 재사용 가능한 동작 지침 | 포함됨. 독립적으로 버전 관리됨 |
| `azure.ai.toolboxes` | `azd ai toolbox`: 버전 관리되는 도구 모음 | 포함됨. 독립적으로 버전 관리됨 |
| `azure.ai.evaluations` | 평가 데이터 세트, 평가기, 평가 그룹 및 실행 | 별도 설치/릴리스 |
| `azure.ai.dataset` | 데이터 세트 등록 및 버전 관리 | 별도 설치/릴리스 |
| `azure.ai.finetune` | Foundry 모델 미세 조정 | 별도 설치/릴리스 |
| `azure.ai.models` | Foundry 사용자 지정 모델 | 별도 설치/릴리스 |

개별 설치 `azure.ai.agents` 도 지원되며 종속 항목도 설치됩니다. GA 워크플로에서 이 과정의 기본값은 번들입니다. 번들의 GA가 구성 요소의 선택적 기능까지 모두 출시 상태임을 보장하는 것은 아닙니다. 자세한 내용은 [확장 패키징 및 검증](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) 을 참조하고, 사용하기 전에 설치된 명령의 도움말을 확인하세요.

> 먼저 다음을 사용해 핵심 CLI를 업그레이드하세요: `azd update` 또는 적절한 [설치/업데이트 방법](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), 그런 다음 실행하세요 `azd ext upgrade microsoft.foundry`. 별도로 설치한 evaluations는 필요에 따라 `azd ext upgrade azure.ai.evaluations`로 업데이트하세요. 핵심 `azd upgrade` 명령은 없습니다. 프로덕션 자동화에서 독립적으로 버전 관리되는 확장을 기록하고 검토하세요. 업그레이드해도 이전 구성이 자동으로 마이그레이션되지는 않습니다.

### 최근 릴리스 변경 및 수정 사항

| 릴리스 | 이 과정에 적용되는 변경 사항 |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | 기본적으로 7개 확장 번들을 사용하고, 에이전트/배포 설정은 `azure.yaml`에 유지하며, Agent Inspector로 로컬 테스트를 수행하고, 원격 Foundry 빌드를 위해 코드를 업로드합니다. evaluations는 별도로 설치하고 CI 러너에도 필요한 확장을 다시 설치하세요. |
| `azd 1.37.0` | 안정적인 배포 미리 보기 API를 추가하고 확장 편집 시 관련 없는 `azure.yaml` 설정이 다시 작성되던 문제를 수정합니다. |
| `azd 1.37.1` | 확장 전반에 Ctrl+C가 전달되도록 수정하고 취소/시간 초과와 일반 오류를 구분합니다. |
| `azd 1.37.2` | 프로비저닝 검증을 개선합니다. 중요한 경고는 기본적으로 다음과 같이 설정됩니다: <strong>아니요</strong>, 비대화형 실행에서는 확인 없이 실패하며, 취소 시 프로비저닝 후크를 건너뜁니다. 또한 알파 기능이 활성화된 경우 Deployment Stacks 거부 목록에서 환경 값을 확인할 수 없던 문제도 수정합니다. |
| Agents `beta.22` | 평가를 `azd ai eval`로 마이그레이션하고, 최적화를 GA v1 API로 변경하며, 복수형을 요구합니다 `toolboxes`, 관리형 하네스, 음성 및 장기 실행 미리 보기의 옵트인을 분리합니다. 환경별 모델 선택 및 도구 상자 인증 문제를 수정합니다. |
| Agents `beta.23` | 를 노출합니다 `init --harness`. A2A 0.3 답변 출력, 잘못된 prompt-agent 경로/인프라 계층 전반의 모듈, 활성화 시간 초과 진단 및 유지되는 개발자 RBAC 경고를 수정합니다. |
| Evaluations `beta.2` | camelCase 평가 구성이 필요하며 정적/시뮬레이션 대화 작성 및 명시적 로컬 파일 소스를 추가하고, 데이터 세트 ID/버전 처리, 품질 게이트 개수 및 실패한 실행 진단을 수정합니다. |

에이전트 활성화 시간 초과만으로는 <strong>아닙니다</strong> 배포 실패를 입증하지 못합니다. 다시 시도하기 전에 시도한 버전과 해당 상태를 확인하세요. 프로비저닝이 성공해도 개발자 RBAC 경고가 남을 수 있습니다. 해당 개발자로 호출하기 전에 누락된 액세스 권한을 해결하세요.

위의 베타 행은 이전 수정 사항과 마이그레이션 경계를 설명하며, 새 프로젝트에서 해당 버전으로 고정해야 한다는 뜻은 아닙니다.

출처: [Foundry GA 발표](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD 릴리스](https://github.com/Azure/azure-dev/releases), [agents beta.23 릴리스](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 마이그레이션](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)및 [evaluations beta.2 릴리스](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**번들에 포함된 `skills` 및 `connections` 확장이란 무엇인가요?**

이들은 핵심 번들과 함께 설치되지만 용도는 서로 다릅니다:

- **`azure.ai.skills`** — <strong>스킬</strong> 은 에이전트가 재사용할 수 있는 동작 지침을 패키징합니다. 복사하는 대신 검토된 지침을 에이전트 간에 공유하세요. 스킬 자체는 도구를 구현하거나 데이터 액세스 권한을 부여하지 않습니다. 도구 실행에는 도구 상자와 애플리케이션 코드를 사용하세요.
- **`azure.ai.connections`** — <strong>연결</strong> 은 에이전트에 필요한 외부 리소스와 Foundry 프로젝트를 연결하는 관리형 링크입니다. 외부 리소스는 데이터 소스 ((예: Azure AI Search)), 도구 엔드포인트 또는 다른 서비스일 수 있습니다. 연결은 *에이전트가 데이터에 액세스하는* 위치와 <em>방식을</em> 중앙에서 관리하므로, 자격 증명과 엔드포인트가 코드 곳곳에 흩어지지 않고 관리되는 한곳에 보관됩니다.

첫 번째 에이전트를 배포할 때 번들의 모든 기능을 구성할 필요는 없습니다. 에이전트 간에 동작 지침을 공유하려면 스킬을, 외부 리소스를 공유하려면 연결을 사용하세요.

### 을 사용한 에이전트 프로젝트 초기화 `azd ai agent init`

이 `azd ai agent init` 명령은 Microsoft Foundry 에이전트 프로젝트의 기본 구조를 생성합니다. Python 3.13 이상과 최신 uv를 사용해 실행 가능한 코드 배포 예제를 만들려면 [GA 호스팅 에이전트 안내](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)를 따르세요. 아래 명령은 대신 **직접 만든** 현재 `azure.yaml` 프로젝트 템플릿을 적용하는 방법을 보여 줍니다. 여기서 언급한 로컬 템플릿은 이 과정에서 제공하지 않습니다:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**주요 플래그:**

| 플래그 | 설명 |
|------|-------------|
| `-t, --template` | 의 경로 또는 지원되는 GitHub URI `azure.yaml` 프로젝트 문서 |
| `-p, --project-id` | azd 환경에 사용할 기존 Microsoft Foundry 프로젝트 ID |
| `-s, --src` | 생성된 에이전트의 소스 디렉터리 또는 프로젝트를 적용할 대상 디렉터리 |
| `--deploy-mode code` | 로컬 컨테이너를 빌드하는 대신 원격 Foundry 빌드를 위해 소스를 업로드 |
| `--model-deployment` | 초기화 중 이름이 지정된 기존 모델 배포 재사용 |
| `--kind` | 초기화 `hosted`, `prompt`또는 미리 보기 `prompt-voice` 에이전트 |
| `--harness` | 선택적 실행 하네스 `--kind prompt`용이며 미리 보기 옵트인이 필요합니다 |
| `-e, --environment` | 사용할 azd 환경 |

`--manifest`/`-m` 은 더 이상 사용되지 않는 별칭입니다 `--template`/`-t`; 플래그 이름을 바꿔도 이전 매니페스트가 현재 프로젝트 문서로 변환되지는 않습니다. `--host containerapp` 은 현재 에이전트 초기화 플래그가 아닙니다. 일반 Container Apps 애플리케이션에는 `azd init --template` 을 사용하고, 템플릿에 다음을 선언하세요 `host: containerapp`.

기존 프로젝트에 `azure.ai.project` 서비스가 하나만 있는 경우, `azd ai agent add support-agent --file ./agents/support-agent.yaml` 은 프로비저닝이나 배포 없이 직접 에이전트 정의를 추가하거나 업데이트합니다. 런타임 명령은 기존의 암묵적 `agent.yaml`/AgentManifest 및 중첩된 서비스 `config:` 정의를 거부합니다. 이를 현재 `azure.ai.agent` 서비스로 마이그레이션하세요. init이 `cd` 다음 단계 `azd up`를 출력하면 이를 실행하세요: init은 셸의 현재 디렉터리를 변경하지 않습니다.

**프로덕션 팁**: 을 사용하면 `--project-id` 기존 Foundry 프로젝트에 직접 연결하여 처음부터 에이전트 코드와 클라우드 리소스를 연동할 수 있습니다.

#### 선택적 미리 보기 기능

관리형 하네스, 음성 및 장기 실행 호출은 각각 기본적으로 비활성화되어 있습니다. 필요한 기능의 스위치만 다음 **셸 또는/CI 프로세스 환경**, 에서 설정하세요. `azd env set`:

| 기능 | 프로세스 환경 변수 |
|---------|------------------------------|
| 관리형 하네스 (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| 음성 (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| 장기 실행 호출 | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

예를 들어 관련 명령을 실행하기 전에 Bash에서는 `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` 를, PowerShell에서는 `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` 를 사용하세요. 하나의 스위치로 다른 기능까지 활성화되지는 않습니다. 모든 미리 보기 스위치와 제한 사항은 [출시된 agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) 를 참조하세요.

### 에이전트 수명 주기 관리

번들의 `azure.ai.agents` 확장은 로컬 테스트와 배포된 에이전트 운영을 지원합니다. 품질 측정을 위해 `azure.ai.evaluations` 를 별도로 설치하세요:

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

**수명 주기 한눈에 보기:**

| 단계 | 명령 | 프로덕션 사용 |
|-------|---------|----------------|
| 로컬 테스트 | `azd ai agent run`, 그다음 `azd ai agent invoke --local "Test prompt"` | 배포 전에 요청과 응답을 검사하세요. Azure 모델 호출에는 여전히 비용이 발생합니다 |
| 배포 | `azd deploy` | 코드 모드에서는 업로드한 소스를 Foundry에서 원격으로 빌드합니다 |
| 테스트 | `azd ai agent invoke` | 릴리스 전에 응답을 검증하고 지연 시간을 측정합니다 |
| 진단 | `azd ai agent doctor`, `azd ai agent monitor --follow` | 설정/권한을 확인하고 에이전트 로그를 스트리밍합니다 |
| 검사 | `azd ai agent endpoint show` | 엔드포인트 인증/구성을 검토하고 호환성이 깨지는 변경 사항을 조기에 찾아냅니다 |
| 측정 | `azd ai eval init`, `generate`, `run start` | 반복 가능한 평가를 정의하고 배포 및 실행합니다 |
| 개선 | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 호환되는 평가를 재사용해 에이전트를 최적화합니다 |
| 복구 | `azd ai agent code download` | 감사 및/롤백을 위해 배포된 정확한 소스를 가져옵니다 |
| 폐기 | `azd ai agent delete --force` | 에이전트와 해당 버전을 깔끔하게 제거합니다 |

> 를 실행해 설치된 버전의 명령을 확인하세요. 번들은 GA이지만 독립적으로 제어되는 미리 보기 기능은 여전히 옵트인해야 합니다. 정리하기 전에 에이전트 삭제와 프로젝트 삭제를 구분하세요: `azd ai agent --help` 은 새로 만든 프로젝트의 리소스 그룹을 삭제하지만, 재사용한 프로젝트의 리소스는 그대로 둡니다. 다음 `azd down` 정리 지침 [을 따르세요.](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` 는 호스팅, 프롬프트 및 음성 에이전트를 지원하지만 엔드포인트 업데이트는 호스팅 에이전트에만 해당하며 워크플로 에이전트는 지원되지 않습니다. 위의 코드 다운로드와 호스팅 에이전트 폐기 예제는 모든 에이전트 유형에 공통으로 적용되는 작업이 아닙니다.

#### 평가 마이그레이션 및 품질 검사

agents **1.0.0-beta.22 (2026-10-23)**, 부터 기존 `azd ai agent eval` 명령은 이전 평가 워크플로 대신 마이그레이션 안내를 제공합니다. 이전 `eval generate --dataset ...` 예제는 복사하지 마세요. 평가는 이제 다음에 포함됩니다. **`azd ai eval`**.

초기화된 에이전트 프로젝트에서 다음으로 인증하고 `azd auth login`, 선택한 환경/Foundry 프로젝트를 확인한 다음 다음을 설치합니다 `azure.ai.evaluations`. 모델 기반 채점에는 심사 모델 배포가 필요하며, 생성과 대화 시뮬레이션에는 각각 별도의 모델 선택이 필요하고 추가 요금이 발생할 수 있습니다.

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

GA 발표의 예제를 사용하려면 생성 중에 **데이터 세트 및 평가기** 와 <strong>턴</strong> 을 선택한 다음, 초기화할 때 검토된 해당 자산과 심사 모델을 선택합니다. 생성된 자산이 이미 등록되어 있다고 가정하지 말고 출력된 다음 단계를 따르세요. 새 데이터를 생성하지 않고 기존에 검토된 데이터 세트/평가 기준을 대상으로 초기화할 수도 있습니다. 평가 구성은 일반적으로 `evals/azure.eval.yaml`에 있으며, `azure.ai.eval` 의 서비스가 `azure.yaml`을 통해 참조합니다. 키는 **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)이며, 이전 snake_case 구성 키는 허용되지 않습니다. 참조된 구성의 경로는 리포지토리 루트가 아닌 해당 파일을 기준으로 해석됩니다.

대화 평가에서는 에이전트를 호출하지 않고 완료된 대화 기록을 채점하려면 <strong>정적</strong> 을, 시나리오 시드에서 대화를 생성하려면 <strong>시뮬레이션</strong> 을 선택하세요. 시뮬레이션에는 에이전트 대상, 시뮬레이터 모델, 별도로 선택한 심사 모델이 필요합니다. 무인 명령에는 다음과 `azd ai eval init --help` 및 `azd ai eval generate --help`에 나열된 입력을 제공하세요. 생성 모델이 심사 모델이나 시뮬레이터이기도 하다고 가정하지 마세요.

CI에서는 다음을 사용하여 명시적인 품질 정책을 구성하고 `azd ai eval run start --help` (`--fail-on`) 호스트의 종료 코드가 0이 아니면 실패로 처리하세요. 실행이 완료되었다고 해서 품질 검사를 자동으로 통과하는 것은 아닙니다. 실패한/오류가 발생한 행과 진단 정보를 검토하세요. 결과 수가 누락되거나 일치하지 않는 것은 성공의 증거가 아닙니다. 등록된 데이터 세트는 서비스 ID/버전을 유지하며, `--max-samples` 으로는 등록된 데이터 세트의 하위 집합을 만들 수 없습니다. 더 작은 데이터 세트를 별도로 게시하거나 지원되는 로컬 파일 원본을 사용하세요.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

통과율 게이트는 통과한 테스트 사례 수를 전체 테스트 사례 수로 나누어 계산합니다. 실패, 오류, 건너뜀 등 통과하지 못한 행은 모두 통과율을 낮춥니다. 게이트를 다음과 함께 사용하지 마세요 `--no-wait`. 판정이 나오기 전에 반환되기 때문입니다.

#### 최적화 구성 마이그레이션

이제 최적화는 GA v1 API를 사용합니다. 새 워크플로에서 호환되는 **턴 수준의 데이터 세트 기반** 평가를 재사용하려면 다음과 같이 하세요.

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` 은 평가를 선택하고, `--eval-config` 은 해당 구성 파일을 선택합니다 (파일 기반 정의 포함). `--config` 은 대신 YAML 또는 JSON 형식의 **독립 실행형 최적화 API 요청** 을 받습니다. 이전 에이전트 `eval.yaml` 이나 새 `azure.eval.yaml` 을 다음에 전달하지 마세요 `--config`. 또한 다음을 `--config` 다음과 함께 사용하지 마세요 `--eval`/`--eval-config`. 대화, 추적 기반 또는 시뮬레이션 평가는 데이터 세트 기반 최적화 바로 가기와 바꿔 사용할 수 없습니다. 이러한 시나리오에는 지원되는 최적화 요청 형식을 사용하세요. 후보를 적용하거나 배포하기 전에 검토하세요.

정확한 옵션은 [검토된 릴리스의 평가 참조 문서](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) 와 [검토된 릴리스의 최적화 명령 소스](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) 를 참조하세요.

#### 읽기 전용 호스트형 에이전트 배포 미리 보기

통합된 `azure.ai.agent` 서비스가 `kind: hosted`인 기존 Foundry 연결 환경에서는 배포 전에 지원되는 구성을 비교하세요.

```bash
azd deploy <service-name> --preview --no-prompt
```

이 미리 보기는 에이전트를 배포하지 않습니다. 완전한 인프라/보안 차이 비교가 아닙니다. 프롬프트/음성/워크플로 에이전트, 레거시 구성 레이아웃 및 일부 호스트 설정은 범위 밖입니다. `unknown` 결과는 배포 승인이 아닙니다. 독립 실행형 `azd ai agent deploy` 또는 에이전트 `--dry-run` 명령은 없으므로 핵심 배포 워크플로를 사용하세요.

### 모델 컨텍스트 프로토콜 (MCP) 사용: `azd mcp`

AZD에는 기본 제공 MCP 서버 지원 (알파)이 포함되어 있어 AI 에이전트와 도구가 표준화된 프로토콜을 통해 Azure 리소스와 상호 작용할 수 있습니다.

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP 서버는 환경, 서비스, Azure 리소스 등 azd 프로젝트 컨텍스트를 AI 기반 개발 도구에 노출합니다. 이를 통해 다음이 가능합니다.

- **AI 지원 배포**: 코딩 에이전트가 프로젝트 상태를 조회하고 배포를 시작하도록 허용
- **리소스 검색**: AI 도구가 프로젝트에서 사용하는 Azure 리소스 검색
- **환경 관리**: 에이전트가 개발/스테이징/프로덕션 환경 사이를 전환

### 인프라 생성: `azd infra generate`

프로덕션 AI 워크로드에서는 자동 프로비저닝에 의존하는 대신 IaC(Infrastructure as Code)를 생성하고 사용자 지정할 수 있습니다.

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

지원 여부는 프로젝트/호스트와 설치된 공급자에 따라 다릅니다. 이는 임의의 Azure 리소스를 범용적으로 역설계하는 명령이 아니며 Bicep과 Terraform을 모두 생성한다고 보장하지도 않습니다. 다음을 실행하고 `azd infra generate --help` 생성된 형식을 확인하세요. 지원되는 경우 IaC를 디스크에 기록하면 다음을 수행할 수 있습니다.
- 배포 전에 인프라 검토 및 감사
- 사용자 지정 보안 정책 추가 (네트워크 규칙, 프라이빗 엔드포인트)
- 기존 IaC 검토 프로세스와 통합
- 애플리케이션 코드와 별도로 인프라 변경 사항 버전 관리

### 프로덕션 수명 주기 후크

AZD 후크를 사용하면 배포 수명 주기의 모든 단계에 사용자 지정 로직을 삽입할 수 있습니다. 이는 프로덕션 AI 워크플로에 중요합니다.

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

**AI 워크로드에 권장되는 프로덕션 후크:**

| 후크 | 사용 사례 |
|------|----------|
| `preprovision` | AI 모델 용량에 대한 구독 할당량 검증 |
| `postprovision` | 프라이빗 연결 및 필수 리소스 출력 확인 |
| `predeploy` | AI 안전 테스트 실행 및 프롬프트 템플릿 검증 |
| `postdeploy` | 에이전트 응답 스모크 테스트 및 모델 연결 확인 |

### CI/CD 파이프라인 구성

먼저 프로젝트를 로컬에서 검증하고 다음을 성공적으로 완료하세요 `azd up`. 그런 다음 다음을 사용하여 `azd pipeline config` 안전한 Azure 인증으로 GitHub Actions 또는 Azure Pipelines에 연결합니다.

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

이 명령은 다음을 수행합니다.
- 파이프라인 ID를 만들거나 구성합니다. 최소 권한이라고 가정하지 말고 생성된 역할 범위/권한을 검토하세요.
- 페더레이션 자격 증명을 구성합니다 (저장된 비밀 없음)
- 파이프라인 정의 파일을 생성하거나 업데이트합니다.
- CI/CD 시스템에 필수 환경 변수를 설정합니다.

#### 단계별 안내: 첫 번째 GitHub Actions 파이프라인

작동하는 azd 프로젝트에서 시작해 푸시할 때마다 자동으로 배포하기까지의 전체 과정입니다.

**1. 프로젝트가 GitHub에 있는지 확인**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. 파이프라인 구성 실행**

```bash
azd pipeline config --provider github
```

azd는 대화형으로 다음을 수행합니다.
- 대상 Azure 구독과 환경을 묻습니다.
- 파이프라인용 Entra **앱 등록 및 서비스 주체** 를 만듭니다.
- 다음을 설정합니다. **페더레이션 자격 증명 (OIDC)**—이를 통해 GitHub가 단기 토큰으로 Azure에 인증하며 **비밀은 저장되지 않습니다.**
- 필수 <strong>변수</strong> 를 GitHub 리포지토리에 푸시합니다. (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. 생성된 워크플로 이해**

지원되는 템플릿의 경우 다음을 구성/검토하세요 `.github/workflows/azure-dev.yml`. 다음 Foundry 예제는 체크아웃, OIDC 로그인 및 대상 환경 설정을 유지하고 실행기에 GA 번들과 평가 기능을 설치합니다. 앱의 도구 체인과 인프라 공급자 요구 사항을 추가하세요. Terraform의 경우 생성된 설정, 원격 상태 및 인증 단계를 유지하세요. 검토된 AZD 버전 1.37.0 이상을 선택하여 고정하세요. 이 발췌문은 발표에 명시된 최소 버전을 사용합니다.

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

평가 단계에는 커밋된 `evals/azure.eval.yaml`, `azure.yaml`의 해당 서비스 참조, 검토된 비밀이 아닌 테스트 자산, 참조된 데이터 세트와 평가기 및 모델 배포에 대한 파이프라인 액세스가 필요합니다. 이 단계를 활성화하기 전에 `quality` 평가를 구성하세요. 프로젝트에서 평가를 사용하지 않으면 해당 단계와 평가 기능 설치를 모두 생략하세요. 실행 완료만으로는 품질 게이트가 충족되지 않습니다. 이 예제에서는 전체 사례의 90% 이상이 통과해야 합니다.

각 단계에 별도의 AZD 환경과 적절한 승인을 사용하세요. 동시성 그룹은 이 워크플로만 순차적으로 실행하며, 동일한 에이전트를 업데이트하는 다른 도구나 리포지토리는 제어하지 않습니다. 파이프라인 ID에 필요한 리소스 및 Foundry 권한을 부여하고, 필요한 런타임 자격 증명은 커밋된 구성이 아닌 비밀에 저장하세요. 공급자별 요구 사항은 [전체 Foundry CI/CD 가이드](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) 를 참조하세요.

**4. 작동 확인**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

GitHub 리포지토리에서 **Actions** 탭을 열고 워크플로가 자동으로 `azd provision` 및 `azd deploy` 을 실행하는지 확인하세요.

> **페더레이션 자격 증명이 중요한 이유:** 이전 파이프라인은 클라이언트 비밀을 GitHub에 저장했습니다. OIDC 페더레이션 자격 증명은 이 비밀을 완전히 없앱니다. GitHub가 런타임에 단기 토큰을 요청하므로 더 안전하고 교체하거나 유출될 비밀도 없습니다. 이는 다음이 설정하는 기본 방식입니다. `azd pipeline config` 에서 설정합니다.

> **비밀과 변수:** 민감하지 않은 식별자 (`AZURE_CLIENT_ID`등) 는 리포지토리 <strong>변수</strong>. 에 저장합니다. 앱에 빌드 시점의 비밀이 반드시 필요하다면 GitHub <strong>비밀</strong> 로 추가하고 다음으로 참조하세요. `${{ secrets.NAME }}`다만 런타임에는 Key Vault와 관리 ID를 사용하는 것이 좋습니다 (참조 [3장](../chapter-03-configuration/authsecurity.md)).

**파이프라인 구성을 사용한 프로덕션 워크플로:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### 단계별 안내: Azure DevOps Pipelines

GitHub Actions보다 Azure DevOps를 선호하시나요? azd는 다음 공급자를 통해 이를 기본 지원합니다. `azdo` 워크플로는 거의 동일합니다. azd가 파이프라인 파일을 생성하고 서비스 연결을 만든 다음 인증을 연결합니다.

**1. Azure DevOps 프로젝트 확인**

다음에 조직과 프로젝트가 필요합니다. `https://dev.azure.com/<your-org>`. 개인 액세스 토큰을 생성하세요 (PAT) 다음 범위를 부여합니다. **Build (Read & execute)**, **Code (Read & write)**, 및 **Service Connections (Read, query & manage)** azd가 토큰을 요청합니다.

**2. 파이프라인 구성**

```bash
azd pipeline config --provider azdo
```

azd는 다음을 수행합니다.
- Azure DevOps 조직과 프로젝트를 묻습니다.
- 다음을 만들거나 (재사용) 합니다. **서비스 연결** 을 서비스 주체를 사용해 Azure에 연결합니다.
- 다음을 구성합니다. **워크로드 ID 페더레이션 (OIDC)** 이를 통해 클라이언트 비밀이 저장되지 않습니다.
- 프로젝트의 파이프라인 템플릿에서 파이프라인 정의를 구성합니다. (일반적으로 `.azdo/pipelines/azure-dev.yml`) 을 사용합니다.

**3. 생성된 파이프라인 검토**

프로젝트에서 생성된 파이프라인을 사용하고, 여기에 포함된 **Azure 서비스 연결 및 AZD 인증 단계를 유지하세요**. 공식 [Azure Pipelines 설정 가이드](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) 에는 아래 설치 프로그램 발췌문이 나와 있습니다. 이는 **설치 전용**, 이며 실행 가능한 인증된 배포 워크플로가 아닙니다.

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

조직에서 해당 작업을 사용할 수 없다면 AZD Azure DevOps 확장을 설치하세요. Foundry 작업에서는 AZD 1.37.0 이상을 확인하고 실행기에 다음을 설치하며, `microsoft.foundry` 평가가 필요한 경우 다음도 설치하세요. `azure.ai.evaluations` 인증 없이 단독으로 다음을 복사하지 마세요. `azd provision`/`azd deploy` 셸 단계만으로는 안 됩니다. 서비스 연결이 구성되어 있어도 모든 프로세스가 AZD에 자동 로그인되는 것은 아닙니다. 생성된 템플릿의 OIDC 로그인과 권한이 부여된 작업 컨텍스트를 따르고 선택한 환경/구독/위치를 제공하세요.

**4. 변수의 출처**

azd는 환경 값 (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) 을 **변수 그룹** 으로 Azure DevOps에 저장하여 파이프라인이 읽을 수 있도록 합니다. 다음에서 확인하고 편집할 수 있습니다. **Pipelines → Library**.

> **GitHub와 동일한 OIDC 이점:** 다음 `azdo` 공급자도 기본적으로 워크로드 ID 페더레이션을 구성하므로 서비스 연결에 클라이언트 비밀이 저장되지 않습니다. Azure DevOps가 런타임에 단기 토큰을 교환합니다. 다음은 `--auth-type client-credentials` 조직에서 아직 OIDC를 사용할 수 없는 경우에만 전달하세요.

**5. 실행**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps에서 **Pipelines** 를 열고 `azd provision` 및 `azd deploy` 실행을 확인하세요.

### 구성 요소 추가: `azd add`

기존 프로젝트에 Azure 서비스를 점진적으로 추가합니다.

```bash
# Add a new service component interactively
azd add
```

이는 프로덕션 AI 애플리케이션을 확장할 때 특히 유용합니다. 예를 들어 기존 배포에 벡터 검색 서비스, 새 에이전트 엔드포인트 또는 모니터링 구성 요소를 추가할 수 있습니다.

## 추가 리소스

- **Azure Well-Architected Framework**: [AI 워크로드 지침](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry 설명서**: [공식 문서](https://learn.microsoft.com/azure/ai-studio/)
- **커뮤니티 템플릿**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord 커뮤니티**: [#Azure 채널](https://discord.gg/microsoft-azure)
- **Azure용 에이전트 스킬**: [microsoft/skills.sh의 github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, 배포, 비용 최적화 및 진단을 위한 재사용 가능한 에이전트 스킬입니다. 편집기에 설치하세요.
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**챕터 탐색:**
- **📚 과정 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 8장 - 프로덕션 및 엔터프라이즈 패턴
- **⬅️ 이전 챕터**: [챕터 7: 문제 해결](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 관련 항목**: [AI 워크숍 랩](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 코스 완료**: [초보자를 위한 AZD](../../README.md)

<strong>기억하세요</strong>: 프로덕션 AI 워크로드에는 세심한 계획, 모니터링, 지속적인 최적화가 필요합니다. 이러한 패턴으로 시작하고 구체적인 요구 사항에 맞게 조정하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->