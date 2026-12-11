# AZD ile Üretim Yapay Zekâ İş Yükleri için En İyi Uygulamalar

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar için AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 8 - Üretim ve Kurumsal Kalıplar
- **⬅️ Önceki Bölüm**: [Bölüm 7: Sorun Giderme](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Ayrıca İlgili**: [Yapay Zekâ Atölyesi Laboratuvarı](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kurs Tamamlandı**: [Yeni Başlayanlar için AZD](../../README.md)

## Genel Bakış

Bu kılavuz, Azure Developer CLI kullanarak üretim yapay zekâsı tasarım kalıplarını açıklar (AZD). Bu, dağıtılabilir bir uygulama veya üretim sertifikası değil, bir tasarım başvuru kaynağıdır.

**Örneklerin kapsamı:** Eksiksiz olduğu açıkça belirtilmediği sürece Bicep parçacıkları, bir kapsayıcı şablondan gelen parametreleri ve başvurulan kaynakları varsayar. Barındırma görüntülerini/planları, kimlikleri, rol atamalarını, DNS'yi, çıktıları ve gerekli diğer tüm entegrasyonları içermez. YAML hizmet yolları ve hook/test betikleri, oluşturmanız için örnek dosyalardır **kendi uygulamanızda**; bu kurs tarafından sağlanmazlar. Temel olarak çalışan bir AZD örneği kullanın, altyapının tamamını derleyin ve üretime almadan önce yalıtılmış bir ortamda test edin.

## Ele Alınan Temel Zorluklar

Yaygın üretim kaygıları arasında çoklu hizmet dağıtımları, kimlik ve gizli dizi yönetimi, ölçeklendirme, maliyet denetimleri ve izleme yer alır. Burada ölçülmüş bir yaygınlık iddiasında bulunulmamaktadır.

## Üretim Yapay Zekâsı için Mimari Kalıplar

### Kalıp 1: Mikro Hizmetler Yapay Zekâ Mimarisi

**Ne zaman kullanılır**: Birden çok yeteneğe sahip karmaşık yapay zekâ uygulamaları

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

**AZD Uygulaması**:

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

### Kalıp 2: Olay Tabanlı Yapay Zekâ İşleme

**Ne zaman kullanılır**: Toplu işleme, belge analizi, eşzamansız iş akışları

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

Bu, ad alanı parçacıkları oluşturur; hub, kuyruk, abonelik veya Function tetikleyicisi oluşturmaz. Çalıştırılabilir bir Function için ayrıca barındırma planı, çalışma zamanı/depolama yapılandırması, ekli bir kimlik, RBAC ve ağ erişimi gerekir. Key Vault başvurusunun gizli diziyi okuyabilmesi için izin gerekir; uç nokta URL'sinin kendisi bir kimlik bilgisi değildir.

## Yapay Zekâ Aracısı Sistem Durumunu Anlama

Geleneksel bir web uygulaması bozulduğunda belirtiler tanıdıktır: bir sayfa yüklenmez, API hata döndürür veya dağıtım başarısız olur. Yapay zekâ destekli uygulamalar da tüm bu şekillerde bozulabilir; ancak açık hata mesajları üretmeyen, daha ince sorunlar da gösterebilirler.

Bu bölüm, bir şeyler yolunda görünmediğinde nereye bakacağınızı bilmeniz için yapay zekâ iş yüklerini izlemeye yönelik zihinsel bir model oluşturmanıza yardımcı olur.

### Aracı Sistem Durumunun Geleneksel Uygulama Sistem Durumundan Farkı

Geleneksel uygulamalarda da ince doğruluk sorunları olabilir. Yapay zekâ aracısı, olağan kullanılabilirlik ve doğruluk kaygılarına yanıt kalitesinin öngörülemezliğini ekler. Aracı sistem durumunu iki katmanda düşünün:

| Katman | İzlenecekler | Bakılacak Yer |
|-------|--------------|---------------|
| **Altyapı durumu** | Hizmet çalışıyor mu? Kaynaklar sağlandı mı? Uç noktalara erişilebiliyor mu? | `azd monitor`, Azure portalında kaynak sistem durumu, kapsayıcı/uygulama günlükleri |
| **Davranış durumu** | Aracı doğru yanıt veriyor mu? Yanıtlar zamanında mı? Model doğru şekilde çağrılıyor mu? | Application Insights izleri, model çağrısı gecikme ölçümleri, yanıt kalitesi günlükleri |

Altyapı durumu tanıdıktır; tüm azd uygulamalarında aynıdır. Davranış durumu ise yapay zekâ iş yüklerinin getirdiği yeni katmandır.

### Yapay Zekâ Uygulamaları Beklendiği Gibi Davranmadığında Nereye Bakmalı?

Yapay zekâ uygulamanız beklediğiniz sonuçları üretmiyorsa, işte kavramsal bir kontrol listesi:

1. **Temel bilgilerle başlayın.** Uygulama çalışıyor mu? Bağımlılıklarına erişebiliyor mu? Herhangi bir uygulamada yapacağınız gibi `azd monitor` ve kaynak sistem durumunu kontrol edin.
2. **Model bağlantısını kontrol edin.** Uygulamanız yapay zekâ modelini başarıyla çağırıyor mu? Başarısız olan veya zaman aşımına uğrayan model çağrıları, yapay zekâ uygulaması sorunlarının en yaygın nedenidir ve uygulama günlüklerinizde görünür.
3. **Girdileri ve temellendirmeyi güvenli biçimde inceleyin.** Yanlış yanıtlar; bilgi getirme, yönergeler, model sınırlamaları veya araç yürütmesinden kaynaklanabilir. Erişimi denetlenen, hassas verileri ayıklanmış tanılama verileri kullanın; üretimde gelişigüzel istem/ve yanıt günlüklerini etkinleştirmeyin.
4. **Yanıt gecikmesini inceleyin.** Yapay zekâ model çağrıları, tipik API çağrılarından daha yavaştır. Uygulamanız yavaş yanıt veriyorsa model yanıt sürelerinin artıp artmadığını kontrol edin; bu durum kısıtlamaya, kapasite sınırlarına veya bölge düzeyinde yoğunluğa işaret edebilir.
5. **Maliyet göstergelerini izleyin.** Belirteç kullanımında veya API çağrılarında beklenmedik artışlar bir döngüye, yanlış yapılandırılmış bir isteme ya da aşırı yeniden denemelere işaret edebilir.

Gözlemlenebilirlik araçlarında hemen uzmanlaşmanız gerekmez. Önemli olan, yapay zekâ uygulamalarının izlenmesi gereken ek bir davranış katmanına sahip olduğunu ve azd'nin yerleşik izleme özelliklerinin (`azd monitor`) her iki katmanı da araştırmak için bir başlangıç noktası sunduğunu bilmektir.

---

## Güvenlik için En İyi Uygulamalar

### 1. Sıfır Güven Güvenlik Modeli

**Uygulama Stratejisi**:
- Kimlik doğrulaması olmadan hizmetler arası iletişim kurmayın
- Tüm API çağrılarında yönetilen kimlikler kullanın
- Özel uç noktalarla ağ yalıtımı sağlayın
- En az ayrıcalıklı erişim denetimleri uygulayın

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

### 2. Güvenli Gizli Dizi Yönetimi

**Key Vault Entegrasyon Kalıbı**:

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

Çalışma zamanı kimliğini atayın `Key Vault Secrets User` uygun kapsamda ve barındırma kaynağına ekleyin; `enableRbacAuthorization` tek başına erişim sağlamaz. OpenAI için yönetilen kimlik kimlik doğrulamasını tercih edin: `disableLocalAuth: true`. İsteğe bağlı anahtar gizli dizisi yalnızca bilerek anahtar etkinleştirilmiş bir hesap için anlamlıdır; ayrıca sağlama sorumlusunun da gizli dizileri yazma izni olmalıdır.

### 3. Ağ Güvenliği

**Özel Uç Nokta Yapılandırması**:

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

Özel uç noktalar ayrıca özel DNS bölgesi grupları/VNet bağlantıları ve uygulama VNet tümleştirmesi gerektirir. Bunlar genel erişimi otomatik olarak engellemez: Özel bağlantıyı ve dağıtım erişimini doğruladıktan sonra yapay zekâ hesabının genel ağ erişimini açıkça devre dışı bırakın.

## Performans ve Ölçeklendirme

### 1. Otomatik Ölçeklendirme Stratejileri

**Container Apps Otomatik Ölçeklendirmesi**:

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

### 2. Önbelleğe Alma Stratejileri

**Yapay Zekâ Yanıtları için Redis Önbelleği**:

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

Azure Cache for Redis Basic/Standard/Premium, [kullanımdan kaldırılma sürecindedir](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Yeni tasarımlarda Azure Managed Redis'i ve belgelenmiş SKU, kimlik ve TLS yapılandırmasını kullanın; bu eski kaynağı yeni bir üretim sistemine kopyalamayın. Bağlantı dizesi satırı işlevsel olmayan bir yer tutucudur, kimlik bilgisi değildir. Önbellek anahtarlarını yetkilendirme, model/yönergeleri ve bilgi getirme sürümüne göre bölümlendirin ve süre sonu belirleyin; yalnızca sorguya dayalı ortak bir önbellek başka bir kullanıcının verilerini açığa çıkarabilir.

### 3. Yük Dengeleme ve Trafik Yönetimi

**WAF ile Application Gateway**:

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

Bu, kısmi bir ağ geçidi kaynağıdır: Gerçek bir dağıtımda ayrıca ağ geçidi alt ağı/IP yapılandırması, ön uç IP'leri ve bağlantı noktaları, TLS dinleyicileri/sertifikalar, arka uç HTTP ayarları/yoklamalar, yönlendirme kuralları ve öncelikleri ile incelenmiş bir WAF ilkesi gerekir. TLS ana bilgisayar adı/SNI ve kimlik doğrulaması, Container App arka uç ayarlarıyla eşleşmelidir.

## 💰 Maliyet Optimizasyonu

### 1. Kaynakları Doğru Boyutlandırma

**Ortama Özel Yapılandırmalar**:

Bu adlar **örnek özel şablon girdileridir**, otomatik AZD ayarları değildir. Önce her birini `infra/main.parameters.json`/Bicep ve barındırma yapılandırmasına eşleyin. Örneğin RAG örneği `AZURE_SEARCH_SERVICE_SKU` ve `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`kullanır; aşağıdaki genel adları değil. Container Apps belleği için gerçek kaynakta `1Gi` gibi desteklenen bir birim kullanın. Altyapı değişikliklerini `azd up` veya `azd provision`; `azd deploy` ile uygulayın; tek başına Bicep değişikliklerini uygulamaz.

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

### 2. Maliyet İzleme ve Bütçeler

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

Örnek alıcıları değiştirin ve kapsamı kontrol edin/izinler. Bütçe uyarıları gecikmeli faturalama verilerini kullanır ve harcama üst sınırı uygulamaz.

### 3. Belirteç Kullanımını Optimize Etme

**OpenAI Maliyet Yönetimi**:

Bu, yalnızca kullanıcı arayüzü önizlemesi için karakter tabanlı bir kestirim yöntemidir, **bir** model belirteç sınırı doğrulayıcısı değildir. Üretim kodu, dağıtılan modele uygun bir belirteçleyici kullanmalı ve sistem yönergelerini, araç şemalarını, geçmişi ve çıktı bütçesini hesaba katmalıdır. Aşırı uzun bir kullanıcı mesajını sessizce kısaltmak yerine reddedin.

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

## İzleme ve Gözlemlenebilirlik

### 1. Kapsamlı Application Insights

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

### 2. Yapay Zekâya Özgü İzleme

**Yapay Zekâ Ölçümleri için Özel Panolar**:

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

Bu JSON, uygulama tarafından tanımlanmış bir taslaktır; içe aktarılabilir bir Azure portalı pano şeması değildir. Belirteç/maliyeti sorguları, uygulamanızın bu tam özel ölçümleri yayımlamasını gerektirir; bunlar AZD tarafından oluşturulmaz. Bağımlılık filtrelerini gerçek model uç noktanıza göre uyarlayın/aralık adları.

### 3. Sistem Durumu Denetimleri ve Çalışma Süresi İzleme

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

## Olağanüstü Durum Kurtarma ve Yüksek Kullanılabilirlik

Önceki test, mevcut bir App Service `webApp` ve Application Insights kaynağının bulunduğunu varsayar. Standart kullanılabilirlik testleri ücretlidir ve erişilebilir bir uç nokta gerektirir; yalnızca özel ağdan erişilebilen uygulamalar uygun bir özel izleme tasarımına ihtiyaç duyar. URL ping testleri kullanımdan kaldırılmıştır; bunun yerine [standart kullanılabilirlik testlerini](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Çok Bölgeli Dağıtım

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

Ortam değişkenleri kaynak konumlarını seçmez. IaC, ayrı bölgesel barındırma kaynakları sağlamalı ve her hizmeti `resourceName` veya `azd-service-name` etiketleriyle bağlamalıdır. Traffic Manager örneği, **ayrı bir App Service topolojisidir** (`primaryAppService`/`secondaryAppService`), Container Apps tanımları için yönlendirme sağlamaz. Container Apps için uygun şekilde yapılandırılmış bir dış uç nokta/Front Door, TLS/özel etki alanı yönlendirmesi ve sistem durumu yoklamaları gerekir.

### 2. Veri Yedekleme ve Kurtarma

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

Kasa tek başına hiçbir şeyi yedeklemez. Bir **iş yüküne özgü, desteklenen ilkeyi ve yedekleme örneğini**, kaynak izinleriyle yapılandırın; saklama süresi belirleyin ve geri yükleme testlerini [Azure Backup destek matrislerini](https://learn.microsoft.com/azure/backup/backup-support-matrix)kullanarak yapın. Barındırılan Azure OpenAI model dağıtımları için genel bir Azure Backup ilkesi yoktur. Altyapı/model dağıtım tanımlarını kaynak denetiminde tutun; karşılık gelen her hizmetin desteklenen yedekleme ve/dışa aktarma özelliklerini kullanarak yüklenen belgeleri, uygulama verilerini ve ince ayar yapılarını koruyun. RPO'yu tanımlayın ve test edin/RTO'yu açıkça belirtin.

## DevOps ve CI/CD Entegrasyonu

### 1. GitHub Actions İş Akışı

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

Bu, bir iş akışının **yalnızca test bölümüdür** ve şu öğeleri oluşturduğunuzu varsayar: `requirements.txt`, `tests/`, ve iki güvenlik betiği. Kimliği doğrulanmış OIDC sağlama/dağıtım işlerini şuradan ekleyin: [CI/CD İşlem Hattı Yapılandırması](#cicd-pipeline-configuration), ile birlikte `needs: test`, güvenilir bir push/manuel tetikleyici ve korumalı GitHub ortamları kullanın. Bulut kimlik bilgileriyle güvenilmeyen pull request kodlarını dağıtmayın. Yeni bir çalıştırıcıda seçilmiş yerel bir AZD ortamı bulunmaz; ortamı sağlayın/abonelik/konum girdilerini ve yalnızca `azd auth login`değil, kullanın `azure/login`.

### 2. Altyapı Doğrulaması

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

Beklenen sonuç: yalnızca beklenen tüm türler mevcutsa ve adı belirtilen model dağıtımı sağlanmışsa çıkış kodu sıfır olur ve tamamlanma mesajı görüntülenir. Bu, envanteri/sağlama durumunu **doğrular;** kaynak sistem durumunu, topolojinin tam olarak eşleşmesini, RBAC'yi, ağ erişilebilirliğini veya model davranışını değil. Beklenen türleri mimarinize uyarlayın ve ardından kimliği doğrulanmış ayrı bir uygulama hazırlık testi gerçekleştirin.

## Üretime Hazırlık Kontrol Listesi

### Güvenlik ✅
- [ ] Tüm hizmetler yönetilen kimlik kullanıyor
- [ ] Gizli diziler Key Vault'ta saklanıyor
- [ ] Özel uç noktalar yapılandırıldı
- [ ] Ağ güvenlik grupları uygulandı
- [ ] En az ayrıcalık ilkesiyle RBAC
- [ ] Genel uç noktalarda WAF etkin

### Performans ✅
- [ ] Otomatik ölçeklendirme yapılandırıldı
- [ ] Önbelleğe alma uygulandı
- [ ] Yük dengeleme ayarlandı
- [ ] Statik içerik için CDN
- [ ] Veritabanı bağlantı havuzu
- [ ] Belirteç kullanımı optimize edildi

### İzleme ✅
- [ ] Application Insights yapılandırıldı
- [ ] Özel ölçümler tanımlandı
- [ ] Uyarı kuralları ayarlandı
- [ ] Pano oluşturuldu
- [ ] Sistem durumu denetimleri uygulandı
- [ ] Günlük saklama ilkeleri

### Güvenilirlik ✅
- [ ] Çok bölgeli dağıtım
- [ ] Yedekleme ve kurtarma planı
- [ ] Devre kesiciler uygulandı
- [ ] Yeniden deneme ilkeleri yapılandırıldı
- [ ] Sorunsuz çalışma düşüşü
- [ ] Sistem durumu denetimi uç noktaları

### Maliyet Yönetimi ✅
- [ ] Bütçe uyarıları yapılandırıldı
- [ ] Kaynaklar doğru boyutlandırıldı
- [ ] Geliştirme ve/test indirimleri uygulandı
- [ ] Ayrılmış örnekler satın alındı
- [ ] Maliyet izleme panosu
- [ ] Düzenli maliyet incelemeleri

### Uyumluluk ✅
- [ ] Veri yerleşimi gereksinimleri karşılandı
- [ ] Denetim günlüğü etkinleştirildi
- [ ] Uyumluluk ilkeleri uygulandı
- [ ] Güvenlik temelleri uygulandı
- [ ] Düzenli güvenlik değerlendirmeleri
- [ ] Olay müdahale planı

## Performans Karşılaştırmaları

### Örnek Üretim Hedefleri

Bunlar müzakere edilip yük testine tabi tutulacak örnek SLO'lardır; ölçülmüş karşılaştırma sonuçları veya garantiler değildir. Yanıt gecikmesi modele ve/çıktı uzunluğuna bağlıdır; aylık belirteç harcaması yalnızca belirteç sayısına değil, trafiğe ve fiyatlara bağlıdır.

| Ölçüm | Hedef | İzleme |
|--------|--------|------------|
| **Yanıt Süresi** | < 2 saniye | Application Insights |
| **Kullanılabilirlik** | 99.9% | Çalışma süresi izleme |
| **Hata Oranı** | < 0.1% | Uygulama günlükleri |
| **Model Harcaması** | < $500/ay (örnek bütçe) | Maliyet yönetimi |
| **Eşzamanlı Kullanıcılar** | 1000+ | 1000+ |
| **Kurtarma Süresi** | < 1 saat | Felaket kurtarma testleri |

### Yük Testi

Aşağıda, bir yük testi betiği için arayüz taslağı verilmiştir **uygulamanız gerekir**; bu depo sağlamaz `scripts/load_test.py`. Çalıştırmadan önce seçtiğiniz yük testi aracında istek yüklerini, kimlik doğrulamayı, temsili iş yüklerini, yüzdelik dilim gecikmesini/hata iddialarını ve harcama sınırını tanımlayın:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Topluluk En İyi Uygulamaları

Microsoft Foundry Discord topluluğundan gelen geri bildirimlere dayanarak:

### Topluluktan Öne Çıkan Öneriler:

1. **Küçük Başlayın, Kademeli Olarak Ölçeklendirin**: Temel SKU'larla başlayın ve gerçek kullanıma göre ölçeği artırın
2. **Her Şeyi İzleyin**: İlk günden itibaren kapsamlı izleme kurun
3. **Güvenliği Otomatikleştirin**: Tutarlı güvenlik için altyapıyı kod olarak kullanın
4. **Kapsamlı Test Edin**: İşlem hattınıza yapay zekâya özgü testleri ekleyin
5. **Maliyetleri Planlayın**: Belirteç kullanımını izleyin ve bütçe uyarılarını erkenden ayarlayın

### Kaçınılması Gereken Yaygın Tuzaklar:

- ❌ API anahtarlarını koda sabit kodlamak
- ❌ Uygun izleme kurmamak
- ❌ Maliyet optimizasyonunu göz ardı etmek
- ❌ Hata senaryolarını test etmemek
- ❌ Sistem durumu denetimleri olmadan dağıtım yapmak

## AZD AI CLI Komutları ve Uzantıları

AZD, üretim ortamındaki yapay zekâ iş akışlarını kolaylaştıran, yapay zekâya özgü giderek büyüyen bir komut ve uzantı kümesi içerir. Bu araçlar, yapay zekâ iş yüklerinde yerel geliştirme ile üretim dağıtımı arasındaki boşluğu kapatır.

> **Foundry GA güncellemesi (2026-11-09):** Bu `microsoft.foundry` paket **1.0 / genel kullanıma sunuldu** tarihinde [5 Kasım 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Bu iş akışı için **`azd >= 1.37.0`** kullanın. Önceki `azd 1.37.2`, agents beta.23 ve evaluations beta.2 incelemesi, geçerli paket sürümü değil, geçiş geçmişi olarak aşağıda korunmuştur. Bu, bir belge/kaynaklarının incelenmesidir; canlı dağıtım doğrulaması değildir ve isteğe bağlı her uzantının, API'nin veya önizleme özelliğinin GA olduğu iddiasını taşımaz.

### Yapay Zekâ için AZD Uzantıları

AZD, yapay zekâya özgü özellikler eklemek için bir uzantı sistemi kullanır. Uzantıları şu komutla yükleyip yönetin:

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

**Kullanılabilir yapay zekâ uzantıları:**

| Uzantı | Amaç | Durum |
|-----------|---------|--------|
| `microsoft.foundry` | Aşağıdaki yedi temel uzantıyı yükleyen meta paket; kendine ait bir komut grubu yoktur | GA paketi 1.0 |
| `azure.ai.agents` | `azd ai agent`: aracı kurma, yerel yürütme ve işlemler | Dâhil; bağımsız olarak sürümlendirilir |
| `azure.ai.connections` | `azd ai connection`: proje bağlantıları | Dâhil; bağımsız olarak sürümlendirilir |
| `azure.ai.inspector` | `azd ai inspector`: yerel Agent Inspector kullanıcı arayüzü | Dâhil; bağımsız olarak sürümlendirilir |
| `azure.ai.projects` | `azd ai project`: proje kaynakları ve model dağıtımları | Dâhil; bağımsız olarak sürümlendirilir |
| `azure.ai.routines` | `azd ai routine`: zamanlamalar ve tetikleyiciler | Dâhil; bağımsız olarak sürümlendirilir |
| `azure.ai.skills` | `azd ai skill`: yeniden kullanılabilir davranış yönergeleri | Dâhil; bağımsız olarak sürümlendirilir |
| `azure.ai.toolboxes` | `azd ai toolbox`: sürümlendirilmiş araç koleksiyonları | Dâhil; bağımsız olarak sürümlendirilir |
| `azure.ai.evaluations` | Değerlendirme veri kümeleri, değerlendiriciler, değerlendirme grupları ve çalıştırmaları | Ayrı yükleme/sürümü |
| `azure.ai.dataset` | Veri kümesi kaydı ve sürümlendirme | Ayrı yükleme/sürümü |
| `azure.ai.finetune` | Foundry model ince ayarı | Ayrı yükleme/sürümü |
| `azure.ai.models` | Foundry özel modelleri | Ayrı yükleme/sürümü |

Yükleme işlemi `azure.ai.agents` tek tek hâlâ desteklenir ve bağımlılıklarını yükler; GA iş akışı için kursta varsayılan tercih pakettir. Paketin GA olması, bileşenlerinin isteğe bağlı özelliklerinin genel kullanıma sunulmuş olduğu anlamına gelmez. Bkz. [uzantı paketleme ve doğrulama](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ve kullanmadan önce yüklenmiş komutların yardım bilgilerini inceleyin.

> Önce temel CLI'yi şu komutla yükseltin: `azd update` veya uygun [yükleme/güncelleme yöntemini](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), ardından çalıştırın `azd ext upgrade microsoft.foundry`. Ayrı yüklenen evaluations uzantısını gerektiğinde şu komutla güncelleyin: `azd ext upgrade azure.ai.evaluations`. Temel bir `azd upgrade` komutu yoktur. Üretim otomasyonunda bağımsız olarak sürümlendirilen uzantıları kaydedip inceleyin; yükseltme eski yapılandırmayı otomatik olarak taşımaz.

### Son Sürüm Değişiklikleri ve Düzeltmeleri

| Sürüm | Bu kursta yapılan değişiklikler |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | Yedi uzantılı paketi varsayılan kullanın, agent/dağıtım ayarlarını `azure.yaml`içinde tutun, Agent Inspector ile yerel olarak test edin ve uzaktaki bir Foundry derlemesi için kodu yükleyin. Evaluations uzantısını ayrı yükleyin ve CI çalıştırıcılarına gerekli uzantıları yeniden yükleyin. |
| `azd 1.37.0` | Kararlı dağıtım önizleme API'leri ekler ve uzantı düzenlemelerinin ilgisiz `azure.yaml` ayarları yeniden yazması sorununu düzeltir. |
| `azd 1.37.1` | Uzantılar genelinde Ctrl+C iletiminin sorununu giderir ve iptal/zaman aşımlarını genel hatalardan ayırır. |
| `azd 1.37.2` | Hazırlama doğrulamasını iyileştirir: kritik uyarılar, katılımsız çalıştırmalarda varsayılan olarak **No**, değerine ayarlanarak onay olmadan başarısız olur ve iptal, hazırlama sonrası kancaları atlar. Ayrıca, alfa özelliği etkinleştirildiğinde Deployment Stacks izin listelerindeki çözümlenmemiş ortam değerlerini düzeltir. |
| Agents `beta.22` | Değerlendirmeyi `azd ai eval`üzerine taşır, optimizasyonu GA v1 API'sine geçirir, çoğul `toolboxes`gerektirir ve yönetilen düzenek, ses ve uzun süreli önizleme özelliklerinin etkinleştirilmesini birbirinden ayırır. Ortama özgü model seçimi ve araç kutusu kimlik doğrulaması sorunlarını düzeltir. |
| Agents `beta.23` | özelliğini kullanıma sunar; A2A 0.3 yanıt çıktısı, geçersiz prompt-agent yolları `init --harness`sorunlarını düzeltir/, altyapı katmanlarındaki modüller, etkinleştirme zaman aşımı tanılamaları ve korunan geliştirici RBAC uyarılarıyla ilgili düzeltmeler içerir. |
| Evaluations `beta.2` | camelCase değerlendirme yapılandırmasını zorunlu kılar, statik/simüle edilmiş konuşma yazımını ve açık yerel dosya kaynaklarını ekler; veri kümesi kimliği/sürüm işleme, kalite eşiği sayıları ve başarısız çalıştırma tanılamalarını düzeltir. |

Bir aracın etkinleştirme zaman aşımı **tek başına** dağıtımın başarısız olduğunu kanıtlamaz: yeniden denemeden önce denenmiş sürümü ve durumunu inceleyin. Hazırlama başarılı olsa bile geliştirici RBAC uyarıları devam edebilir; o geliştirici olarak çağırmadan önce eksik erişimi giderin.

Yukarıdaki beta satırları, önceki düzeltmeleri ve geçiş sınırlarını açıklar; yeni projelerin bu sürümlere sabitlenmesi gerektiği anlamına gelmez.

Kaynaklar: [Foundry GA duyurusu](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD sürümleri](https://github.com/Azure/azure-dev/releases), [agents beta.23 sürümü](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 geçişi](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)ve [evaluations beta.2 sürümü](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Paketle birlikte gelen `skills` ve `connections` uzantılar nelerdir?**

Bunlar temel paketle birlikte yüklenir, ancak farklı amaçlara hizmet eder:

- **`azure.ai.skills`** — Bir **beceri** aracılar için yeniden kullanılabilir davranış yönergelerini paketler. İncelenmiş talimatları kopyalamak yerine aracılar arasında paylaşın. Bir beceri kendi başına bir araç uygulamaz veya verilere erişim izni vermez; araçların yürütülmesi için araç kutularını ve uygulama kodunu kullanın.
- **`azure.ai.connections`** — Bir **bağlantı** Foundry projenizden, aracıların ihtiyaç duyduğu harici bir kaynağa (örneğin bir veri kaynağına) yönelik yönetilen bağlantıdır (Azure AI Search gibi), bir araç uç noktası veya başka bir hizmet. Bağlantılar, *aracıların verilere* nereden *ve* nasıl eriştiğini merkezileştirir; böylece kimlik bilgileri ve uç noktalar kodun içine dağılmak yerine yönetilen tek bir yerde tutulur.

İlk aracınızı dağıtmak için paketlenmiş tüm özellikleri yapılandırmanız gerekmez. Aracılar davranış yönergelerini paylaşıyorsa becerileri, harici kaynakları paylaşıyorsa bağlantıları kullanın.

### ile Agent Projelerini Başlatma `azd ai agent init`

Bu `azd ai agent init` komutu, Microsoft Foundry aracı projesi için bir iskelet oluşturur. Python 3.13+ ve güncel uv kullanan, çalıştırılabilir bir kod dağıtımı örneği için [GA barındırılan aracı kılavuzunu](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)izleyin. Aşağıdaki komutlar bunun yerine **kendi** güncel `azure.yaml` proje şablonunuzu benimsemeyi gösterir; adı geçen yerel şablon bu kursta sağlanmamaktadır:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Önemli işaretler:**

| İşaret | Açıklama |
|------|-------------|
| `-t, --template` | Bir `azure.yaml` proje belgesinin yolu veya desteklenen GitHub URI'si |
| `-p, --project-id` | azd ortamınız için mevcut Microsoft Foundry Proje Kimliği |
| `-s, --src` | Oluşturulan aracılar için kaynak dizini veya proje benimsenirken hedef dizin |
| `--deploy-mode code` | Yerel kapsayıcı derlemek yerine uzaktaki bir Foundry derlemesi için kaynak kodunu yükler |
| `--model-deployment` | Başlatma sırasında adı belirtilen mevcut model dağıtımını yeniden kullanır |
| `--kind` | Bir `hosted`, `prompt`başlatır veya önizleme `prompt-voice` aracısı |
| `--harness` | İsteğe bağlı yürütme düzeneği `--kind prompt`için; önizleme özelliğinin etkinleştirilmesi gerekir |
| `-e, --environment` | Kullanılacak azd ortamı |

`--manifest`/`-m` şunun kullanımdan kaldırılmış bir diğer adıdır: `--template`/`-t`; işaretin adını değiştirmek eski bir bildirimi güncel bir proje belgesine dönüştürmez. `--host containerapp` güncel bir agent-init işareti değildir. Sıradan bir Container Apps uygulaması için `azd init --template` bildiren bir şablonla birlikte kullanın `host: containerapp`.

Tam olarak bir `azure.ai.project` hizmeti olan mevcut bir projede, `azd ai agent add support-agent --file ./agents/support-agent.yaml` hazırlama veya dağıtım yapmadan doğrudan agent tanımını ekler ya da günceller. Çalışma zamanı komutları, eski örtük `agent.yaml`/AgentManifest ve iç içe geçmiş hizmet `config:` tanımlarını reddeder; bunları güncel bir `azure.ai.agent` hizmetine taşıyın. init bir `cd` sonraki adımı yazdırdığında, `azd up`komutundan önce çalıştırın: init, kabuğun geçerli dizinini değiştirmez.

**Üretim ipucu**: Kullanarak `--project-id` mevcut bir Foundry projesine doğrudan bağlanın; böylece aracınızın kodu ile bulut kaynakları en başından itibaren bağlantılı olur.

#### İsteğe Bağlı Önizleme Özellikleri

Yönetilen düzenek, ses ve uzun süreli çağrı varsayılan olarak birbirinden bağımsız şekilde devre dışıdır. Yalnızca ihtiyacınız olan özellik için **kabuk/CI işlemi ortamında**, şununla değil: `azd env set`:

| Özellik | İşlem ortamı değişkeni |
|---------|------------------------------|
| Yönetilen düzenek (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Ses (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Uzun süreli çağrı | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Örneğin, ilgili komutu çalıştırmadan önce Bash'te `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` veya PowerShell'de `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` kullanın. Bir anahtar diğer özellikleri etkinleştirmez. Tüm önizleme anahtarları ve sınırlamalar için [yayımlanmış agents README dosyasına](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) bakın.

### Agent Yaşam Döngüsünü Yönetme

Paketin `azure.ai.agents` uzantısı yerel testleri ve dağıtılmış aracı işlemlerini destekler. Kaliteyi ölçmek için `azure.ai.evaluations` uzantısını ayrıca yükleyin:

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

**Yaşam döngüsüne genel bakış:**

| Aşama | Komut | Üretimde kullanım |
|-------|---------|----------------|
| Yerel test | `azd ai agent run`, ardından `azd ai agent invoke --local "Test prompt"` | Dağıtımdan önce istekleri ve yanıtları inceleyin; Azure model çağrıları yine ücretlendirilir |
| Dağıt | `azd deploy` | Kod modunda, yüklenen kaynağı Foundry'de uzaktan derleyin |
| Test et | `azd ai agent invoke` | Sürümden önce yanıtları doğrulayın ve gecikmeyi ölçün |
| Tanıla | `azd ai agent doctor`, `azd ai agent monitor --follow` | Kurulumu denetleyin/izinleri ve agent günlüklerini akış yoluyla izleyin |
| İncele | `azd ai agent endpoint show` | Uç nokta kimlik doğrulamasını gözden geçirin/yapılandırmasını; bozulmaya yol açan değişiklikleri erkenden belirleyin |
| Ölç | `azd ai eval init`, `generate`, `run start` | Tekrarlanabilir değerlendirmeleri tanımlayın, dağıtın ve çalıştırın |
| İyileştir | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Aracıyı optimize etmek için uyumlu bir değerlendirmeyi yeniden kullanın |
| Kurtar | `azd ai agent code download` | Denetim için dağıtılmış kaynağın tam kopyasını alın/ve geri alın |
| Emekliye ayır | `azd ai agent delete --force` | Agent'ı ve sürümlerini düzgün biçimde kaldırın |

> Çalıştırın `azd ai agent --help` yüklediğiniz sürümdeki komutları incelemek için. Paket GA'dır; bağımsız olarak etkinleştirilen önizleme özellikleri hâlâ isteğe bağlıdır. Temizlemeden önce agent'ı silmekle projeyi silmek arasındaki farkı gözetin: `azd down` yeni oluşturulmuş bir projenin kaynak grubunu siler, ancak yeniden kullanılan projelerin kaynaklarını olduğu gibi bırakır. Şu yönergeleri izleyin: [temizleme kılavuzu](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` barındırılan, prompt ve sesli aracıları destekler; ancak uç nokta güncellemeleri yalnızca barındırılan aracılarla sınırlıdır ve iş akışı aracıları desteklenmez. Kod indirme ve yukarıdaki barındırılan aracı kullanımdan kaldırma örneği, her tür agent için genel işlemler değildir.

#### Değerlendirme Geçişi ve Kalite Denetimleri

agents **1.0.0-beta.22 (2026-10-23)**, eski `azd ai agent eval` komutları, önceki değerlendirme iş akışı yerine geçiş yönergeleri sağlar. Eski `eval generate --dataset ...` örnekleri kopyalamayın: değerlendirme artık şunun altında yer alır: **`azd ai eval`**.

Başlatılmış bir aracı projesinde şu komutla kimlik doğrulayın: `azd auth login`, seçili ortamı doğrulayın/Foundry projesi ve şu paketi yükleyin: `azure.ai.evaluations`. Model tabanlı puanlama için bir değerlendirici model dağıtımı gerekir; üretim ve konuşma simülasyonu için kendi model seçimleri gerekebilir ve ek ücretler doğabilir.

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

GA duyurusundaki örnek için **Dataset ve evaluator** ve **Turn** öğelerini üretim sırasında, ardından bu gözden geçirilmiş varlıkları ve bir değerlendirici modeli başlatma sırasında seçin. Üretilen varlıkların zaten kaydedildiğini varsaymak yerine yazdırılan sonraki adımları izleyin. Yeni veri üretmeden mevcut, gözden geçirilmiş bir veri kümesiyle de başlatabilirsiniz:/değerlendirme yapılandırması genellikle `evals/azure.eval.yaml`dosyasında bulunur; bu dosyaya `azure.ai.eval` içindeki hizmet başvurur `azure.yaml`. Anahtarlar **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)biçimindedir; eski snake_case yapılandırma anahtarları reddedilir. Başvurulan yapılandırmadaki yollar depo köküne göre değil, o dosyaya göre çözümlenir.

Konuşma değerlendirmelerinde **static** seçeneği, bir aracı çağırmadan tamamlanmış konuşma dökümlerini puanlamak için; **simulation** seçeneği ise senaryo tohumlarından konuşmalar üretmek için kullanılır. Simülasyon için bir aracı hedefi, simülatör modeli ve ayrı bir değerlendirici model seçimi gerekir. Gözetimsiz komutlarda, şu komutların istediği girdileri sağlayın: `azd ai eval init --help` ve `azd ai eval generate --help`; üretim modelinin aynı zamanda değerlendirici ya da simülatör olduğunu varsaymayın.

CI için `azd ai eval run start --help` (`--fail-on`) kullanarak açık bir kalite ilkesi yapılandırın ve sıfır olmayan ana bilgisayar çıkış kodunu başarısızlık olarak değerlendirin. Tamamlanmış bir çalıştırma otomatik olarak kaliteyi geçtiği anlamına gelmez. Başarısız/ve hatalı satırları ve tanılamaları inceleyin; eksik veya tutarsız sonuç sayıları başarı göstergesi değildir. Kaydedilmiş veri kümeleri hizmet kimliklerini/ve sürümlerini korur; `--max-samples` kayıtlı bir veri kümesinden alt küme seçemez. Daha küçük bir veri kümesini bilinçli olarak yayımlayın veya desteklenen bir yerel dosya kaynağı kullanın.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Geçme oranı eşiği, geçen test durumlarının toplam test durumu sayısına bölünmesiyle hesaplanır; başarısız, hatalı, atlanan ve başka nedenlerle geçemeyen satırlar bu oranı düşürür. Bir karar verilmeden önce dönen `--no-wait`ile eşiği birlikte kullanmayın.

#### Optimizasyon Yapılandırmasının Geçişi

Optimizasyon artık GA v1 API'sini kullanıyor. Yeni iş akışında uyumlu bir **dönüş düzeyinde, veri kümesi tabanlı** değerlendirmeyi yeniden kullanmak için:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` bir değerlendirme seçer; `--eval-config` yapılandırma dosyasını seçer (dosya tabanlı tanımlar da dahil olmak üzere). `--config` bunun yerine bir **bağımsız optimizasyon API isteği** YAML veya JSON biçiminde alır. Eski bir aracı `eval.yaml` ya da yeni `azure.eval.yaml` öğesini `--config`komutuna aktarmayın ve `--config` ile `--eval`/`--eval-config`öğelerini birlikte kullanmayın. Konuşma, iz tabanlı veya simülasyon değerlendirmeleri, veri kümesi tabanlı optimizasyon kısayolunun yerine kullanılamaz; bu senaryolarda desteklenen optimizasyon isteği biçimini kullanın. Adayları uygulamadan veya dağıtmadan önce inceleyin.

Kesin seçenekler için [gözden geçirilmiş sürümün değerlendirme başvurusuna](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) ve [gözden geçirilmiş sürümün optimizasyon komutu kaynağına](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) bakın.

#### Salt Okunur Barındırılan Aracı Dağıtım Önizlemesi

Mevcut, Foundry'ye bağlı bir ortamda birleşik bir `azure.ai.agent` hizmetiyle `kind: hosted`dağıtımdan önce desteklenen yapılandırmayı karşılaştırın:

```bash
azd deploy <service-name> --preview --no-prompt
```

Bu önizleme aracıyı dağıtmaz. Eksiksiz bir altyapı/güvenlik farkı değildir: istem/sesi/iş akışı aracıları, eski yapılandırma düzenleri ve bazı barındırılan ayarlar kapsam dışındadır. Bir `unknown` sonucu dağıtım onayı anlamına gelmez. Bağımsız bir `azd ai agent deploy` veya aracı `--dry-run` komutu yoktur; temel dağıtım iş akışını kullanın.

### Model Context Protocol (MCP) ile `azd mcp`

AZD, yerleşik MCP sunucusu desteği içerir ((Alfa))ve yapay zekâ aracılarıyla araçların standart bir protokol üzerinden Azure kaynaklarınızla etkileşim kurmasını sağlar:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP sunucusu, azd projenizin bağlamını (ortamları, hizmetleri ve Azure kaynaklarını) yapay zekâ destekli geliştirme araçlarına sunar. Bu sayede:

- **Yapay zekâ destekli dağıtım**: Kodlama aracıları proje durumunuzu sorgulayabilir ve dağıtımları başlatabilir
- **Kaynak keşfi**: Yapay zekâ araçları projenizin hangi Azure kaynaklarını kullandığını keşfedebilir
- **Ortam yönetimi**: Araçlar dev/staging/ve production ortamları arasında geçiş yapabilir

### ile Altyapı Üretimi `azd infra generate`

Üretim yapay zekâ iş yüklerinde otomatik sağlama yöntemine güvenmek yerine Kod Olarak Altyapı'yı oluşturup özelleştirebilirsiniz:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Destek, projeye/ana makinesine ve yüklü sağlayıcılara bağlıdır; bu, rastgele Azure kaynakları için genel amaçlı bir tersine mühendislik komutu değildir ve hem Bicep hem Terraform oluşturma garantisi vermez. Şunu çalıştırın: `azd infra generate --help` ve oluşturulan biçimi inceleyin. Desteklendiği durumlarda IaC'yi diske yazmak şunları yapmanızı sağlar:
- Dağıtımdan önce altyapıyı inceleyip denetleme
- Özel güvenlik ilkeleri ekleme (ağ kuralları, özel uç noktalar)
- Mevcut IaC inceleme süreçleriyle tümleştirme
- Altyapı değişikliklerini uygulama kodundan ayrı olarak sürüm denetiminde tutma

### Üretim Yaşam Döngüsü Kancaları

AZD kancaları, dağıtım yaşam döngüsünün her aşamasına özel mantık eklemenizi sağlar; bu, üretim yapay zekâ iş akışları için kritik önemdedir:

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

**Yapay zekâ iş yükleri için önerilen üretim kancaları:**

| Kanca | Kullanım Alanı |
|------|----------|
| `preprovision` | Yapay zekâ modeli kapasitesi için abonelik kotalarını doğrulama |
| `postprovision` | Özel bağlantıyı ve gerekli kaynak çıktılarını doğrulama |
| `predeploy` | Yapay zekâ güvenlik testlerini çalıştırma, istem şablonlarını doğrulama |
| `postdeploy` | Aracı yanıtlarını duman testiyle sınama, model bağlantısını doğrulama |

### CI/CD İş Akışı Yapılandırması

Önce projeyi yerel olarak doğrulayın ve başarılı bir `azd up`çalıştırmasını tamamlayın. Ardından `azd pipeline config` komutunu kullanarak güvenli Azure kimlik doğrulamasıyla GitHub Actions'a veya Azure Pipelines'a bağlayın:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Bu komut:
- Bir işlem hattı kimliği oluşturur veya yapılandırır; oluşturulan rol kapsamını/ve izinleri en az ayrıcalık varsayımıyla kabul etmek yerine inceleyin
- Birleşik kimlik bilgilerini yapılandırır (saklanan gizli dizi yok)
- İşlem hattı tanım dosyanızı oluşturur veya günceller
- CI'nizde gerekli ortam değişkenlerini ayarlar/CD sisteminizde

#### Adım adım: ilk GitHub Actions işlem hattınız

Çalışan bir azd projesinden her gönderimde otomatik dağıtımlara kadar tüm süreci burada bulabilirsiniz.

**1. Projenizin GitHub'da olduğundan emin olun**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. İşlem hattı yapılandırmasını çalıştırın**

```bash
azd pipeline config --provider github
```

azd etkileşimli olarak şunları yapar:
- Hedef Azure aboneliğini ve ortamını sorar
- Bir Entra **uygulama kaydı + hizmet sorumlusu** oluşturur
- İşlem hattı için **birleşik kimlik bilgilerini ((OIDC))**—kurar; böylece GitHub kısa ömürlü belirteçlerle Azure'da kimlik doğrulaması yapar ve **hiçbir gizli dizi saklanmaz**
- Gerekli **değişkenleri** GitHub deponuza gönderir (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Oluşturulan iş akışını anlayın**

Desteklenen bir şablon için/gözden geçirerek `.github/workflows/azure-dev.yml`yapılandırın. Aşağıdaki Foundry örneğinde checkout, OIDC ile oturum açma ve hedef ortam ayarları korunur; GA paketiyle değerlendirmeler de çalıştırıcıya yüklenir. Uygulamanızın araç zinciri ve altyapı sağlayıcısı gereksinimlerini ekleyin; Terraform için oluşturulan kurulum, uzak durum ve kimlik doğrulama adımlarını koruyun. Gözden geçirilmiş ve 1.37.0 ya da üzeri bir AZD sürümü seçip sabitleyin; bu alıntı duyurudaki asgari sürümü kullanır.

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

Değerlendirme adımı, depoya eklenmiş bir `evals/azure.eval.yaml`dosyası, `azure.yaml`içindeki hizmet başvurusu, gözden geçirilmiş ve gizli bilgi içermeyen test varlıkları ile başvurulan veri kümelerine, değerlendiricilere ve model dağıtımlarına işlem hattı erişimi gerektirir. Bu adımı etkinleştirmeden önce `quality` değerlendirmesini yapılandırın; projeniz bunu kullanmıyorsa hem bu adımı hem de değerlendirme yüklemesini çıkarın. Tek başına tamamlanmış bir çalıştırma kalite eşiği değildir: bu örnek, tüm durumların en az %90'ının geçmesini zorunlu kılar.

Her aşama için ayrı bir AZD ortamı ve uygun onaylar kullanın. Eşzamanlılık grubu yalnızca bu iş akışını sıraya koyar; aynı aracıyı güncelleyen diğer araçları veya depoları kapsamaz. İşlem hattı kimliğine gerekli kaynak ve Foundry izinlerini verin; gerekli çalışma zamanı kimlik bilgilerini depoya eklenen yapılandırmada değil, gizli dizilerde saklayın. Sağlayıcıya özgü gereksinimler için [eksiksiz Foundry CI/CD kılavuzuna](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) bakın.

**4. Çalıştığını doğrulayın**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

GitHub deponuzdaki **Actions** sekmesini açın ve iş akışının çalışmasını izleyin `azd provision` ve `azd deploy` otomatik olarak.

> **Birleşik kimlik bilgilerinin önemi:** Eski işlem hatları, istemci gizli dizisini GitHub'da saklıyordu. OIDC birleşik kimlik bilgileri bu gizli diziyi tamamen ortadan kaldırır: GitHub çalışma zamanında kısa ömürlü bir belirteç ister; bu hem daha güvenlidir hem de yenilemeniz veya sızdırmanız gereken bir şey kalmaz. Varsayılan `azd pipeline config` kurulumu bunu yapar.

> **Gizli diziler ve değişkenler:** Hassas olmayan tanımlayıcılar (`AZURE_CLIENT_ID`vb.) depo **değişkenlerine**. eklenir. Uygulamanız derleme sırasında gerçekten bir gizli diziye ihtiyaç duyuyorsa bunu GitHub'a **gizli dizisi** olarak ekleyip `${{ secrets.NAME }}`ile kullanın; ancak çalışma zamanında Key Vault + yönetilen kimliği tercih edin (bkz. [3. Bölüm](../chapter-03-configuration/authsecurity.md)).

**İşlem hattı yapılandırmasıyla üretim iş akışı:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Adım adım: Azure DevOps Pipelines

GitHub Actions yerine Azure DevOps'u mu tercih ediyorsunuz? azd bunu yerel olarak `azdo` sağlayıcısıyla destekler. Akış neredeyse aynıdır: azd işlem hattı dosyasını oluşturur, bir hizmet bağlantısı kurar ve kimlik doğrulamayı yapılandırır.

**1. Bir Azure DevOps projeniz olduğundan emin olun**

Şurada bir kuruluş ve proje gerekir: `https://dev.azure.com/<your-org>`. Kişisel Erişim Belirteci ((PAT)) şu kapsamlarla oluşturun: **Build (Read & execute)**, **Code (Read & write)**, ve **Service Connections (Read, query & manage)** — azd bu belirteci sizden ister.

**2. İşlem hattını yapılandırın**

```bash
azd pipeline config --provider azdo
```

azd şunları yapar:
- Azure DevOps kuruluşunuzu ve projenizi sorar
- Bir (hizmet bağlantısını) Azure'a bir hizmet sorumlusu kullanarak **oluşturur** veya yeniden kullanır
- İş yükü kimliği federasyonunu **(OIDC) (yapılandırır)** böylece istemci gizli dizisi saklanmaz
- Bir işlem hattı tanımını yapılandırır (genellikle `.azdo/pipelines/azure-dev.yml`) projenin işlem hattı şablonundan

**3. Oluşturulan işlem hattını inceleyin**

Projenin oluşturulan işlem hattını, şu adımlar da dahil olmak üzere kullanın: **Azure hizmet bağlantısı ve AZD kimlik doğrulama adımları**. Resmî [Azure Pipelines kurulum kılavuzu](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) aşağıdaki yükleyici parçasını gösterir; bu yalnızca **yükleme işlemidir**, kimliği doğrulanmış ve çalıştırılabilir bir dağıtım iş akışı değildir:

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

Bu görev kuruluşunuzda yoksa AZD Azure DevOps uzantısını yükleyin. Foundry işleri için AZD 1.37.0 veya üzerini doğrulayın ve çalıştırıcıya `microsoft.foundry` yükleyin; değerlendirmeler gerekiyorsa `azure.ai.evaluations` da yükleyin. Kimlik doğrulaması olmadan yalnızca çıplak `azd provision`/`azd deploy` kabuk adımlarını kopyalamayın: bir hizmet bağlantısının yapılandırılmış olması her işlemin AZD'de otomatik olarak oturum açtığı anlamına gelmez. Oluşturulan şablonun OIDC ile oturum açma ve yetkilendirilmiş görev bağlamı adımlarını izleyin; seçili ortamı, aboneliği/ve/konumunu sağlayın.

**4. Değişkenlerin kaynağı**

azd ortam değerlerini (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) Azure DevOps'ta bir **değişken grubu** olarak saklar; böylece işlem hattı bunları okuyabilir. Değerleri şu konumdan görüntüleyip düzenleyebilirsiniz: **Pipelines → Library**.

> **GitHub'dakiyle aynı OIDC avantajı:** Azure DevOps `azdo` sağlayıcısı da varsayılan olarak iş yükü kimliği federasyonunu yapılandırır; bu nedenle hizmet bağlantısında istemci gizli dizisi saklanmaz ve Azure DevOps çalışma zamanında kısa ömürlü bir belirteç kullanır. Şunu yalnızca `--auth-type client-credentials` kuruluşunuz henüz OIDC kullanamıyorsa aktarın.

**5. Çalıştırın**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps'ta **Pipelines** bölümünü açarak `azd provision` iş akışını izleyin `azd deploy` ve çalıştırın.

### ile Bileşen Ekleme `azd add`

Mevcut bir projeye Azure hizmetlerini aşamalı olarak ekleyin:

```bash
# Add a new service component interactively
azd add
```

Bu, üretim yapay zekâ uygulamalarını genişletmek için özellikle kullanışlıdır; örneğin mevcut bir dağıtıma vektör arama hizmeti, yeni bir aracı uç noktası veya izleme bileşeni ekleyebilirsiniz.

## Ek Kaynaklar

- **Azure Well-Architected Framework**: [yapay zekâ iş yükü kılavuzu](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry Belgeleri**: [resmî belgeler](https://learn.microsoft.com/azure/ai-studio/)
- **Topluluk Şablonları**: [Azure Örnekleri](https://github.com/Azure-Samples)
- **Discord Topluluğu**: [#Azure kanalı](https://discord.gg/microsoft-azure)
- **Azure için Agent Skills**: [microsoft/skills.sh üzerindeki github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure yapay zekâsı, Foundry, dağıtım, maliyet iyileştirme ve tanılama için yeniden kullanılabilir aracı becerileri. Düzenleyicinize yükleyin:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Bölüm Gezinmesi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 8 - Üretim ve Kurumsal Örüntüler
- **⬅️ Önceki Bölüm**: [Bölüm 7: Sorun Giderme](../chapter-07-troubleshooting/debugging.md)
- **⬅️ İlgili Diğer İçerikler**: [Yapay Zekâ Atölye Laboratuvarı](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kurs Tamamlandı**: [Yeni Başlayanlar İçin AZD](../../README.md)

**Unutmayın**: Üretim ortamındaki yapay zekâ iş yükleri dikkatli planlama, izleme ve sürekli optimizasyon gerektirir. Bu örüntülerle başlayın ve bunları kendi gereksinimlerinize göre uyarlayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->