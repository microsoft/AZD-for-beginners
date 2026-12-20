# بهترین شیوه‌ها برای بارهای کاری هوش مصنوعی در محیط عملیاتی با AZD

**پیمایش فصل‌ها:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل جاری**: فصل ۸ - الگوهای محیط عملیاتی و سازمانی
- **⬅فصل قبلی**: [فصل ۷: عیب‌یابی](../chapter-07-troubleshooting/debugging.md)
- **⬅همچنین مرتبط با**: [کارگاه عملی هوش مصنوعی](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 پایان دوره**: [AZD برای مبتدیان](../../README.md)

## نمای کلی

این راهنما الگوهای طراحی هوش مصنوعی در محیط عملیاتی را با استفاده از Azure Developer CLI توضیح می‌دهد (AZD). این راهنما مرجعی برای طراحی است، نه برنامه‌ای قابل استقرار یا گواهی‌نامه‌ای برای محیط عملیاتی.

**محدودهٔ مثال‌ها:** مگر آنکه صراحتاً کامل توصیف شده باشند، قطعه‌کدهای Bicep پارامترها و منابع ارجاع‌شده از یک الگوی محاط‌کننده را فرض می‌کنند. آن‌ها تصاویر میزبان/طرح‌ها، هویت‌ها، انتساب نقش‌ها، DNS، خروجی‌ها و دیگر موارد لازم برای یکپارچه‌سازی را شامل نمی‌شوند. مسیرهای سرویس در YAML و هوک/اسکریپت‌های آزمایشی، فایل‌هایی نمونه هستند که باید در **برنامهٔ خودتان**; ایجاد کنید؛ این فایل‌ها در این دوره ارائه نمی‌شوند. برای پایه از نمونهٔ کاری AZD استفاده کنید، زیرساخت کامل را کامپایل کنید و پیش از استقرار عملیاتی آن را در محیطی ایزوله بیازمایید.

## چالش‌های اصلی مورد بررسی

ملاحظات رایج محیط عملیاتی شامل استقرارهای چندسرویسی، مدیریت هویت و اسرار، مقیاس‌پذیری، کنترل هزینه و پایش است. در اینجا ادعایی دربارهٔ فراوانی اندازه‌گیری‌شده مطرح نمی‌شود.

## الگوهای معماری برای هوش مصنوعی در محیط عملیاتی

### الگوی ۱: معماری هوش مصنوعی مبتنی بر ریزخدمت‌ها

**مناسب برای**: برنامه‌های پیچیدهٔ هوش مصنوعی با قابلیت‌های متعدد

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

**پیاده‌سازی AZD**:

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

### الگوی ۲: پردازش رویدادمحور هوش مصنوعی

**مناسب برای**: پردازش دسته‌ای، تحلیل اسناد و گردش‌کارهای ناهمگام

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

این کار فقط قطعه‌های فضای نام ایجاد می‌کند، نه هاب‌ها، صف‌ها، اشتراک‌ها یا محرک‌های Function. یک Function قابل اجرا همچنین به طرح میزبانی، زمان اجرا و/پیکربندی ذخیره‌سازی، هویت متصل، RBAC و دسترسی شبکه نیاز دارد. ارجاع به Key Vault برای خواندن راز به مجوز نیاز دارد؛ خودِ نشانی اینترنتی نقطهٔ پایانی اطلاعات احراز هویت نیست.

## بررسی سلامت عامل هوش مصنوعی

وقتی یک برنامهٔ وب سنتی از کار می‌افتد، نشانه‌ها آشنا هستند: صفحه بارگیری نمی‌شود، یک API خطا برمی‌گرداند یا استقرار ناموفق می‌ماند. برنامه‌های مبتنی بر هوش مصنوعی هم می‌توانند به همین شکل از کار بیفتند، اما ممکن است به شکل‌های ظریف‌تری هم رفتار نامناسب داشته باشند که پیام خطای آشکاری ایجاد نمی‌کند.

این بخش به شما کمک می‌کند برای پایش بارهای کاری هوش مصنوعی یک الگوی ذهنی بسازید تا بدانید وقتی چیزی درست به نظر نمی‌رسد، کجا را بررسی کنید.

### تفاوت سلامت عامل با سلامت برنامهٔ سنتی

برنامه‌های سنتی هم می‌توانند دچار خطاهای ظریف در صحت عملکرد شوند. عامل هوش مصنوعی علاوه بر نگرانی‌های معمول دربارهٔ دسترس‌پذیری و صحت، کیفیت پاسخ غیرقطعی را نیز به همراه دارد. سلامت عامل را در دو لایه در نظر بگیرید:

| لایه | چه چیزی را پایش کنیم | کجا را بررسی کنیم |
|-------|--------------|---------------|
| **سلامت زیرساخت** | آیا سرویس در حال اجراست؟ آیا منابع فراهم شده‌اند؟ آیا نقاط پایانی در دسترس‌اند؟ | `azd monitor`، سلامت منابع در Azure Portal و گزارش‌های/برنامهٔ کانتینری |
| **سلامت رفتاری** | آیا عامل دقیق پاسخ می‌دهد؟ آیا پاسخ‌ها به‌موقع هستند؟ آیا مدل به‌درستی فراخوانی می‌شود؟ | ردیابی‌های Application Insights، معیارهای تأخیر فراخوانی مدل و گزارش‌های کیفیت پاسخ |

سلامت زیرساخت آشناست؛ در هر برنامهٔ azd یکسان است. سلامت رفتاری لایهٔ جدیدی است که بارهای کاری هوش مصنوعی اضافه می‌کنند.

### وقتی برنامه‌های هوش مصنوعی آن‌طور که انتظار می‌رود رفتار نمی‌کنند، کجا را بررسی کنیم

اگر برنامهٔ هوش مصنوعی شما نتایج مورد انتظارتان را تولید نمی‌کند، این فهرست مفهومی را بررسی کنید:

1. **از موارد پایه شروع کنید.** آیا برنامه در حال اجراست؟ آیا می‌تواند به وابستگی‌هایش دسترسی پیدا کند؟ همان‌طور که برای هر برنامه‌ای انجام می‌دهید، `azd monitor` و سلامت منابع را بررسی کنید.
2. **اتصال به مدل را بررسی کنید.** آیا برنامهٔ شما با موفقیت مدل هوش مصنوعی را فراخوانی می‌کند؟ فراخوانی‌های ناموفق یا دارای وقفهٔ زمانی، رایج‌ترین علت مشکلات برنامه‌های هوش مصنوعی هستند و در گزارش‌های برنامه دیده می‌شوند.
3. **ورودی و داده‌های پایه را با رعایت ایمنی بررسی کنید.** پاسخ‌های نادرست ممکن است ناشی از بازیابی، دستورالعمل‌ها، محدودیت‌های مدل یا اجرای ابزار باشند. از داده‌های تشخیصیِ پالایش‌شده و دارای کنترل دسترسی استفاده کنید؛ ثبت بی‌تمایز ورودی‌ها و/پاسخ‌ها را در محیط عملیاتی فعال نکنید.
4. **تأخیر پاسخ را بررسی کنید.** فراخوانی مدل‌های هوش مصنوعی از فراخوانی‌های معمول API کندتر است. اگر برنامهٔ شما کند به نظر می‌رسد، بررسی کنید که آیا زمان پاسخ مدل افزایش یافته است؛ این امر می‌تواند نشانهٔ محدودسازی نرخ، محدودیت ظرفیت یا ازدحام در سطح منطقه باشد.
5. **نشانه‌های هزینه را زیر نظر داشته باشید.** افزایش غیرمنتظرهٔ مصرف توکن یا فراخوانی‌های API می‌تواند نشانهٔ حلقه، دستورالعمل پیکربندی‌نشده یا تلاش‌های مجدد بیش‌ازحد باشد.

لازم نیست فوراً بر ابزارهای مشاهده‌پذیری مسلط شوید. نکتهٔ اصلی این است که برنامه‌های هوش مصنوعی یک لایهٔ رفتاری اضافه برای پایش دارند و ابزار پایش داخلی azd (`azd monitor`) نقطهٔ شروعی برای بررسی هر دو لایه فراهم می‌کند.

---

## بهترین شیوه‌های امنیتی

### ۱. مدل امنیتی اعتماد صفر

**راهبرد پیاده‌سازی**:
- ارتباط بین سرویس‌ها بدون احراز هویت مجاز نیست
- همهٔ فراخوانی‌های API از هویت‌های مدیریت‌شده استفاده می‌کنند
- ایزوله‌سازی شبکه با نقاط پایانی خصوصی
- کنترل دسترسی با حداقل سطح دسترسی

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

### ۲. مدیریت امن اسرار

**الگوی یکپارچه‌سازی Key Vault**:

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

هویت زمان اجرا را `Key Vault Secrets User` در محدودهٔ مناسب اختصاص دهید و آن را به میزبان متصل کنید؛ `enableRbacAuthorization` به‌تنهایی هیچ دسترسی‌ای ایجاد نمی‌کند. احراز هویت با هویت مدیریت‌شدهٔ OpenAI را به همراه `disableLocalAuth: true`ترجیح دهید. رازِ کلید اختیاری فقط برای حسابی مناسب است که عمداً با کلید فعال شده باشد و اصلی که منابع را فراهم می‌کند نیز باید مجوز نوشتن رازها را داشته باشد.

### ۳. امنیت شبکه

**پیکربندی نقطهٔ پایانی خصوصی**:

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

نقاط پایانی خصوصی به گروه‌های ناحیهٔ DNS خصوصی،/پیوندهای VNet و یکپارچه‌سازی VNet برنامه نیز نیاز دارند. آن‌ها به‌طور خودکار دسترسی عمومی را مسدود نمی‌کنند: پس از تأیید اتصال خصوصی و دسترسی استقرار، دسترسی شبکهٔ عمومی حساب هوش مصنوعی را صراحتاً غیرفعال کنید.

## کارایی و مقیاس‌پذیری

### ۱. راهبردهای مقیاس‌پذیری خودکار

**مقیاس‌پذیری خودکار Container Apps**:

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

### ۲. راهبردهای ذخیره‌سازی نهانی

**حافظهٔ نهان Redis برای پاسخ‌های هوش مصنوعی**:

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

Azure Cache for Redis Basic/Standard/Premium در مسیر [بازنشستگی](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)قرار دارد. برای طراحی‌های جدید از Azure Managed Redis و پیکربندی مستند SKU، هویت و TLS آن استفاده کنید، نه اینکه این منبع قدیمی را در سامانهٔ عملیاتی جدید کپی کنید. خط اتصال نمونه‌ای غیرفعال است، نه اطلاعات احراز هویت. کلیدهای حافظهٔ نهانی را بر اساس مجوزدهی، مدل،/دستورالعمل‌ها و نسخهٔ بازیابی تفکیک کنید و برای آن‌ها زمان انقضا تعیین کنید؛ حافظهٔ نهانی مشترکی که فقط بر اساس پرس‌وجو کلیدگذاری شده باشد، می‌تواند داده‌های کاربر دیگری را افشا کند.

### ۳. متعادل‌سازی بار و مدیریت ترافیک

**Application Gateway همراه با WAF**:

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

این یک منبع درگاه جزئی است: استقرار واقعی همچنین به زیرشبکهٔ درگاه،/پیکربندی IP، IPها و درگاه‌های پیشانی، شنونده‌های TLS،/گواهی‌ها، تنظیمات HTTP پشتیبان،/کاوشگرها، قوانین مسیریابی و اولویت‌ها و یک خط‌مشی WAF بازبینی‌شده نیاز دارد. نام میزبان TLS،/SNI و احراز هویت باید با پشتیبان Container App مطابقت داشته باشند.

## 💰 بهینه‌سازی هزینه

### ۱. تعیین اندازهٔ مناسب منابع

**پیکربندی‌های ویژهٔ محیط**:

این نام‌ها **ورودی‌های نمونه برای الگوی سفارشی**, هستند، نه تنظیمات خودکار AZD. ابتدا هرکدام را به `infra/main.parameters.json`/پیکربندی Bicep و میزبان نگاشت کنید. برای مثال، نمونهٔ RAG از `AZURE_SEARCH_SERVICE_SKU` و `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`استفاده می‌کند، نه از نام‌های عمومی زیر. حافظهٔ Container Apps را با واحد پشتیبانی‌شده‌ای مانند `1Gi` در منبع واقعی مشخص کنید. تغییرات زیرساخت را با `azd up` یا `azd provision`; `azd deploy` اعمال کنید؛ به‌تنهایی تغییرات Bicep را اعمال نمی‌کند.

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

### ۲. پایش هزینه و بودجه‌ها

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

گیرندگان نمونه را جایگزین کنید و مجوزهای/محدوده را بررسی کنید. هشدارهای بودجه از داده‌های صورتحساب با تأخیر استفاده می‌کنند و سقف هزینه را اعمال نمی‌کنند.

### ۳. بهینه‌سازی مصرف توکن

**مدیریت هزینهٔ OpenAI**:

این فقط یک روش تقریبی مبتنی بر تعداد نویسه‌ها برای پیش‌نمایش رابط کاربری است، **نه** اعتبارسنجی‌کننده‌ای برای محدودیت توکن مدل. کد محیط عملیاتی باید از توکن‌ساز متناسب با مدل مستقرشده استفاده کند و دستورالعمل‌های سیستمی، طرح‌واره‌های ابزار، سابقه و بودجهٔ خروجی را در نظر بگیرد. اگر پیام کاربر بیش‌ازحد بزرگ است، آن را رد کنید و بی‌سروصدا کوتاه نکنید.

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

## پایش و مشاهده‌پذیری

### ۱. Application Insights جامع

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

### ۲. پایش ویژهٔ هوش مصنوعی

**داشبوردهای سفارشی برای معیارهای هوش مصنوعی**:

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

این JSON طرحی تعریف‌شده توسط برنامه است، نه طرح‌وارهٔ داشبورد پرتال Azure که قابل واردکردن باشد. پرس‌وجوهای هزینهٔ/توکن مستلزم آن است که برنامهٔ شما دقیقاً همان معیارهای سفارشی را منتشر کند؛ AZD آن‌ها را ایجاد نمی‌کند. فیلترهای وابستگی را با نقطهٔ پایانی واقعی مدل خود،/نام‌های span، تطبیق دهید.

### ۳. بررسی سلامت و پایش زمان فعال‌بودن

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

## بازیابی از بحران و دسترس‌پذیری بالا

آزمون پیشین وجود منبع App Service `webApp` و Application Insights را فرض می‌کند. آزمون‌های استاندارد دسترس‌پذیری هزینه‌دار هستند و به نقطهٔ پایانی قابل‌دسترسی نیاز دارند؛ برنامه‌های فقط‌خصوصی به طراحی پایش خصوصی مناسب نیاز دارند. آزمون‌های پینگ URL منسوخ شده‌اند؛ از [آزمون‌های استاندارد دسترس‌پذیری](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### ۱. استقرار چندمنطقه‌ای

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

متغیرهای محیطی محل منابع را تعیین نمی‌کنند. IaC باید میزبان‌های مجزا در مناطق مختلف فراهم کند و هر سرویس را با `resourceName` یا `azd-service-name` برچسب‌ها متصل کند. نمونهٔ Traffic Manager یک توپولوژی **مجزای App Service** (`primaryAppService`/`secondaryAppService`)است، نه مسیریابی برای تعریف‌های Container Apps. Container Apps به نقطهٔ پایانی خارجیِ پیکربندی‌شدهٔ مناسب،/درگاه ورودی، TLS،/مسیریابی دامنهٔ سفارشی و کاوشگرهای سلامت نیاز دارد.

### ۲. پشتیبان‌گیری و بازیابی داده‌ها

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

خزانه به‌تنهایی از هیچ‌چیزی پشتیبان‌گیری نمی‌کند. یک **سیاست پشتیبانی‌شده و نمونهٔ پشتیبان‌گیری ویژهٔ بار کاری**, با مجوزهای منبع، دورهٔ نگهداری و آزمون‌های بازیابی را با استفاده از [ماتریس‌های پشتیبانی Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix)پیکربندی کنید. برای استقرارهای میزبانی‌شدهٔ مدل Azure OpenAI، سیاست عمومی Azure Backup وجود ندارد. زیرساخت و/تعریف‌های استقرار مدل را در کنترل کد منبع نگه دارید؛ از اسناد بارگذاری‌شده، داده‌های برنامه و مصنوعات تنظیم دقیق با استفاده از قابلیت‌های پشتیبان‌گیری و/خروجی‌گیری پشتیبانی‌شدهٔ هر سرویس پشتیبان محافظت کنید. اهداف RPO و/RTO را صراحتاً تعریف و آزمایش کنید.

## یکپارچه‌سازی DevOps و/CI/CD

### ۱. گردش‌کار GitHub Actions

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

این بخش **فقط مربوط به آزمون** یک گردش‌کار است و فرض می‌کند که ایجاد کرده‌اید `requirements.txt`, `tests/`و دو اسکریپت ایمنی. کارهای فراهم‌سازی و/استقرارِ احراز هویت‌شده با OIDC را از [CI/پیکربندی خط لولهٔ CD](#cicd-pipeline-configuration)اضافه کنید، همراه با `needs: test`، یک محرک push مورداعتماد،/محرک دستی و محیط‌های محافظت‌شدهٔ GitHub. کد درخواست ادغامِ غیرقابل‌اعتماد را با اعتبارنامه‌های ابری مستقر نکنید. یک اجراکنندهٔ تازه هیچ محیط AZD محلی انتخاب‌شده‌ای ندارد؛ ورودی‌های محیط،/اشتراک/و مکان را فراهم کنید و از `azd auth login`استفاده کنید، نه فقط از `azure/login`.

### ۲. اعتبارسنجی زیرساخت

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

انتظار می‌رود: کد خروج صفر و پیام تکمیل فقط زمانی نمایش داده شود که همهٔ انواع مورد انتظار وجود داشته باشند و استقرار مدلِ نام‌برده فراهم شده باشد. این کار فهرست/وضعیت فراهم‌سازی را بررسی می‌کند، **نه** سلامت منابع، توپولوژی دقیق، RBAC، دسترس‌پذیری شبکه یا رفتار مدل را. انواع مورد انتظار را با معماری خود تطبیق دهید و سپس یک آزمون آمادگی برنامهٔ جداگانه و احراز هویت‌شده انجام دهید.

## فهرست بررسی آمادگی برای محیط عملیاتی

### امنیت ✅
- [ ] همهٔ سرویس‌ها از هویت‌های مدیریت‌شده استفاده می‌کنند
- [ ] اسرار در Key Vault ذخیره شده‌اند
- [ ] نقاط پایانی خصوصی پیکربندی شده‌اند
- [ ] گروه‌های امنیت شبکه پیاده‌سازی شده‌اند
- [ ] RBAC با حداقل سطح دسترسی
- [ ] WAF روی نقاط پایانی عمومی فعال است

### کارایی ✅
- [ ] مقیاس‌پذیری خودکار پیکربندی شده است
- [ ] ذخیره‌سازی نهانی پیاده‌سازی شده است
- [ ] متعادل‌سازی بار راه‌اندازی شده است
- [ ] CDN برای محتوای ایستا
- [ ] تجمیع اتصال‌های پایگاه داده
- [ ] بهینه‌سازی مصرف توکن

### پایش ✅
- [ ] Application Insights پیکربندی شده است
- [ ] معیارهای سفارشی تعریف شده‌اند
- [ ] قواعد هشداردهی راه‌اندازی شده‌اند
- [ ] داشبورد ایجاد شده است
- [ ] بررسی‌های سلامت پیاده‌سازی شده‌اند
- [ ] خط‌مشی‌های نگهداری گزارش‌ها

### قابلیت اطمینان ✅
- [ ] استقرار چندمنطقه‌ای
- [ ] طرح پشتیبان‌گیری و بازیابی
- [ ] قطع‌کننده‌های مدار پیاده‌سازی شده‌اند
- [ ] خط‌مشی‌های تلاش مجدد پیکربندی شده‌اند
- [ ] کاهش تدریجی قابلیت‌ها
- [ ] نقاط پایانی بررسی سلامت

### مدیریت هزینه ✅
- [ ] هشدارهای بودجه پیکربندی شده‌اند
- [ ] تعیین اندازهٔ مناسب منابع
- [ ] توسعه و/آزمایش؛ تخفیف‌ها اعمال شده‌اند
- [ ] نمونه‌های رزروشده خریداری شده‌اند
- [ ] داشبورد پایش هزینه
- [ ] بازبینی منظم هزینه‌ها

### انطباق ✅
- [ ] الزامات اقامت داده رعایت شده‌اند
- [ ] ثبت ممیزی فعال است
- [ ] خط‌مشی‌های انطباق اعمال شده‌اند
- [ ] خطوط مبنای امنیتی پیاده‌سازی شده‌اند
- [ ] ارزیابی‌های امنیتی منظم
- [ ] طرح واکنش به رخداد

## معیارهای کارایی

### اهداف نمونه برای محیط عملیاتی

این‌ها SLOهای نمونه‌ای هستند که باید درباره‌شان توافق و آزمون بار انجام شود؛ معیارهای اندازه‌گیری‌شده یا تضمین‌شده نیستند. تأخیر پاسخ به مدل و/طول خروجی بستگی دارد؛ هزینهٔ ماهانهٔ توکن به ترافیک و قیمت‌ها بستگی دارد، نه فقط به تعداد توکن.

| معیار | هدف | پایش |
|--------|--------|------------|
| **زمان پاسخ** | < ۲ ثانیه | Application Insights |
| **دسترس‌پذیری** | 99.9% | پایش زمان فعال‌بودن |
| **نرخ خطا** | < 0.1% | گزارش‌های برنامه |
| **هزینهٔ مدل** | < $500/ماه (بودجهٔ نمونه) | مدیریت هزینه |
| **کاربران هم‌زمان** | 1000+ | بیش از ۱۰۰۰ |
| **زمان بازیابی** | < ۱ ساعت | آزمون‌های بازیابی پس از بحران |

### آزمون بار

موارد زیر طرحی کلی از رابط یک اسکریپت آزمون بار است **باید پیاده‌سازی کنید**; این مخزن ارائه نمی‌کند `scripts/load_test.py`تأخیر صدکی/ادعاهای خطا، و سقف هزینه را در ابزار آزمون بار دلخواهتان تعریف کنید و سپس آن را اجرا کنید:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 بهترین شیوه‌های جامعه

بر پایهٔ بازخورد جامعهٔ Microsoft Foundry Discord:

### توصیه‌های برتر جامعه:

1. **کوچک شروع کنید و به‌تدریج مقیاس دهید**: با SKUهای پایه شروع کنید و بر اساس میزان استفادهٔ واقعی مقیاس را افزایش دهید
2. **همه‌چیز را پایش کنید**: از همان روز اول پایش جامع را راه‌اندازی کنید
3. **امنیت را خودکار کنید**: برای امنیت یکپارچه از زیرساخت به‌عنوان کد استفاده کنید
4. **آزمون‌های کامل انجام دهید**: آزمون‌های ویژهٔ هوش مصنوعی را در خط لولهٔ خود بگنجانید
5. **هزینه‌ها را برنامه‌ریزی کنید**: میزان استفاده از توکن را پایش کنید و از همان ابتدا هشدارهای بودجه را تنظیم کنید

### اشتباهات رایج که باید از آن‌ها پرهیز کرد:

- ❌ قراردادن کلیدهای API به‌صورت ثابت در کد
- ❌ راه‌اندازی نکردن پایش مناسب
- ❌ نادیده‌گرفتن بهینه‌سازی هزینه
- ❌ آزمون نکردن سناریوهای خرابی
- ❌ استقرار بدون بررسی‌های سلامت

## فرمان‌ها و افزونه‌های AZD AI CLI

AZD مجموعه‌ای رو‌به‌رشد از فرمان‌ها و افزونه‌های ویژهٔ هوش مصنوعی دارد که گردش‌کارهای هوش مصنوعی در محیط تولید را ساده‌تر می‌کنند. این ابزارها شکاف میان توسعهٔ محلی و استقرار در محیط تولید برای بارهای کاری هوش مصنوعی را پُر می‌کنند.

> **به‌روزرسانی Foundry GA (2026-11-09):** این `microsoft.foundry` بسته به **1.0 / دسترسی عمومی** در تاریخ [۵ نوامبر ۲۰۲۶](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)رسید. برای این گردش‌کار از **`azd >= 1.37.0`** استفاده کنید. بررسی پیشین `azd 1.37.2`، agents beta.23 و evaluations beta.2 در ادامه به‌عنوان سابقهٔ مهاجرت نگه داشته شده است، نه نسخهٔ فعلی بسته. این یک بررسی/منبع مستندات است، نه اعتبارسنجی استقرار زنده و نه ادعایی مبنی بر GA بودن همهٔ افزونه‌های اختیاری، APIها یا قابلیت‌های پیش‌نمایش.

### افزونه‌های AZD برای هوش مصنوعی

AZD برای افزودن قابلیت‌های ویژهٔ هوش مصنوعی از سامانهٔ افزونه‌ها استفاده می‌کند. افزونه‌ها را با فرمان زیر نصب و مدیریت کنید:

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

**افزونه‌های هوش مصنوعی موجود:**

| افزونه | کاربرد | وضعیت |
|-----------|---------|--------|
| `microsoft.foundry` | بستهٔ فرامتایی که هفت افزونهٔ اصلی زیر را نصب می‌کند؛ گروه فرمان جداگانه‌ای ندارد | بستهٔ GA نسخهٔ ۱٫۰ |
| `azure.ai.agents` | `azd ai agent`: راه‌اندازی عامل، اجرای محلی و عملیات | گنجانده شده؛ نسخه‌بندی مستقل دارد |
| `azure.ai.connections` | `azd ai connection`: اتصالات پروژه | گنجانده شده؛ نسخه‌بندی مستقل دارد |
| `azure.ai.inspector` | `azd ai inspector`: رابط کاربری محلی Agent Inspector | گنجانده شده؛ نسخه‌بندی مستقل دارد |
| `azure.ai.projects` | `azd ai project`: منابع پروژه و استقرار مدل | گنجانده شده؛ نسخه‌بندی مستقل دارد |
| `azure.ai.routines` | `azd ai routine`: زمان‌بندی‌ها و محرک‌ها | گنجانده شده؛ نسخه‌بندی مستقل دارد |
| `azure.ai.skills` | `azd ai skill`: دستورالعمل‌های رفتاری قابل استفادهٔ مجدد | گنجانده شده؛ نسخه‌بندی مستقل دارد |
| `azure.ai.toolboxes` | `azd ai toolbox`: مجموعه‌ابزارهای نسخه‌بندی‌شده | گنجانده شده؛ نسخه‌بندی مستقل دارد |
| `azure.ai.evaluations` | مجموعه‌داده‌های ارزیابی، ارزیاب‌ها، گروه‌های ارزیابی و اجراها | نصب جداگانه/انتشار |
| `azure.ai.dataset` | ثبت و نسخه‌بندی مجموعه‌داده‌ها | نصب جداگانه/انتشار |
| `azure.ai.finetune` | تنظیم دقیق مدل Foundry | نصب جداگانه/انتشار |
| `azure.ai.models` | مدل‌های سفارشی Foundry | نصب جداگانه/انتشار |

نصب `azure.ai.agents` جداگانه همچنان پشتیبانی می‌شود و وابستگی‌های آن را نیز نصب می‌کند؛ بسته، گزینهٔ پیش‌فرض دوره برای گردش‌کار GA است. GA بودن بسته تضمینی کلی برای وضعیت انتشار قابلیت‌های اختیاری اجزای آن نیست. برای جزئیات به [بسته‌بندی و تأیید افزونه‌ها](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) مراجعه کنید و پیش از استفاده، راهنمای فرمان‌های نصب‌شده را بررسی کنید.

> ابتدا با فرمان زیر CLI اصلی را ارتقا دهید `azd update` یا از روش به‌روزرسانی [نصب/مناسب استفاده کنید](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)و سپس اجرا کنید `azd ext upgrade microsoft.foundry`. در صورت نیاز، ارزیابی‌هایی را که جداگانه نصب شده‌اند با `azd ext upgrade azure.ai.evaluations`به‌روزرسانی کنید. فرمان اصلی `azd upgrade` وجود ندارد. افزونه‌های مستقلاً نسخه‌بندی‌شده را در خودکارسازی محیط تولید ثبت و بازبینی کنید؛ ارتقا پیکربندی قدیمی را خودکار منتقل نمی‌کند.

### تغییرات و اصلاحات انتشار اخیر

| انتشار | تغییرات مربوط به این دوره |
|---------|------------------------------|
| `microsoft.foundry` نسخهٔ ۱٫۰ GA (2026-11-05) | به‌طور پیش‌فرض از بستهٔ هفت‌افزونه‌ای استفاده کنید و تنظیمات استقرار عامل را در/نگه دارید `azure.yaml`، با Agent Inspector به‌صورت محلی آزمایش کنید و کد را برای ساخت راه‌دور Foundry بارگذاری کنید. ارزیابی‌ها را جداگانه نصب کنید و افزونه‌های لازم را دوباره روی اجراکننده‌های CI نصب کنید. |
| `azd 1.37.0` | APIهای پایدار پیش‌نمایش استقرار را اضافه می‌کند و اصلاحات افزونه را طوری انجام می‌دهد که تنظیمات نامرتبط `azure.yaml` بازنویسی نشوند. |
| `azd 1.37.1` | انتقال Ctrl+C را در میان افزونه‌ها اصلاح می‌کند و لغو را از وقفهٔ زمانی/و خطاهای عمومی متمایز می‌کند. |
| `azd 1.37.2` | اعتبارسنجی فراهم‌سازی را بهبود می‌دهد: هشدارهای بحرانی به‌طور پیش‌فرض روی **خیر**, تنظیم می‌شوند تا در اجراهای بدون نظارت، بدون تأیید ناموفق باشند؛ همچنین هنگام لغو، قلاب‌های پس از فراهم‌سازی اجرا نمی‌شوند. افزون بر این، مقادیر محیطی حل‌نشده در فهرست‌های منع Deployment Stacks را هنگام فعال‌بودن این قابلیت آلفا اصلاح می‌کند. |
| عامل‌ها `beta.22` | ارزیابی را به `azd ai eval`منتقل می‌کند، بهینه‌سازی را به API نسخهٔ GA v1 تغییر می‌دهد، به `toolboxes`جمع نیاز دارد و گزینه‌های فعال‌سازی پیش‌نمایش برای managed-harness، صدا و اجراهای طولانی را از هم جدا می‌کند. انتخاب مدل ویژهٔ محیط و احراز هویت toolbox را اصلاح می‌کند. |
| عامل‌ها `beta.23` | را در دسترس قرار می‌دهد؛ خروجی پاسخ A2A 0.3، مسیرهای نامعتبر prompt-agent `init --harness`و خطاهای مربوط به ماژول‌ها در لایه‌های زیرساخت، عیب‌یابی وقفهٔ زمانی هنگام فعال‌سازی و هشدارهای حفظ‌شدهٔ RBAC توسعه‌دهنده را اصلاح می‌کند./ماژول‌ها در لایه‌های زیرساخت، عیب‌یابی وقفهٔ زمانی هنگام فعال‌سازی و هشدارهای حفظ‌شدهٔ RBAC توسعه‌دهنده را اصلاح می‌کند. |
| ارزیابی‌ها `beta.2` | پیکربندی ارزیابی camelCase را الزامی می‌کند، نوشتن ایستای/گفت‌وگوی شبیه‌سازی‌شده و منابع صریح فایل محلی را اضافه می‌کند و هویت مجموعه‌داده،/مدیریت نسخه، شمارش دروازهٔ کیفیت و عیب‌یابی اجرای ناموفق را اصلاح می‌کند. |

وقفهٔ زمانی فعال‌سازی عامل **نمی‌تواند** نشان دهد که استقرار شکست خورده است: پیش از تلاش دوباره، نسخهٔ موردنظر و وضعیت آن را بررسی کنید. هشدارهای RBAC توسعه‌دهنده ممکن است حتی پس از موفقیت فراهم‌سازی هم باقی بمانند؛ پیش از اجرا با دسترسی همان توسعه‌دهنده، دسترسیِ ازدست‌رفته را برطرف کنید.

ردیف‌های نسخهٔ بتای بالا به اصلاحات و مرزهای مهاجرت پیشین اشاره دارند و به معنای الزام به تثبیت پروژه‌های جدید روی آن نسخه‌ها نیستند.

منابع: [اعلامیهٔ GA مربوط به Foundry](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [انتشارهای AZD](https://github.com/Azure/azure-dev/releases), [انتشار agents beta.23](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [مهاجرت agents beta.22](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)، و [انتشار evaluations beta.2](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**افزونه‌های همراه بستهٔ `skills` و `connections` چه هستند؟?**

این افزونه‌ها همراه با بستهٔ اصلی نصب می‌شوند، اما کاربردهای متفاوتی دارند:

- **`azure.ai.skills`** — یک **مهارت** دستورالعمل‌های رفتاری قابل استفادهٔ مجدد را برای عامل‌ها بسته‌بندی می‌کند. دستورالعمل‌های بازبینی‌شده را میان عامل‌ها به اشتراک بگذارید، نه اینکه آن‌ها را کپی کنید. مهارت به‌خودی‌خود ابزاری را پیاده‌سازی نمی‌کند و دسترسی به داده را اعطا نمی‌کند؛ برای اجرای ابزار از toolboxها و کد برنامه استفاده کنید.
- **`azure.ai.connections`** — یک **اتصال** پیوندی مدیریت‌شده از پروژهٔ Foundry شما به منبعی خارجی است که عامل‌هایتان به آن نیاز دارند؛ مثلاً منبع داده‌ای (مانند Azure AI Search)، نقطهٔ پایانی ابزار یا سرویس دیگری. اتصال‌ها *محل* و *نحوهٔ* دسترسی عامل‌ها به داده را متمرکز می‌کنند تا اعتبارنامه‌ها و نقطه‌های پایانی به‌جای پراکندگی در کد، در یک مکان تحت حاکمیت نگهداری شوند.

برای استقرار نخستین عامل خود نیازی نیست همهٔ قابلیت‌های همراه بسته را پیکربندی کنید. وقتی عامل‌ها دستورالعمل‌های رفتاری مشترک دارند از مهارت‌ها استفاده کنید و وقتی منابع خارجی مشترک دارند سراغ اتصال‌ها بروید.

### آماده‌سازی پروژه‌های عامل با `azd ai agent init`

فرمان `azd ai agent init` یک پروژهٔ عامل Microsoft Foundry ایجاد می‌کند. برای نمونه‌ای از استقرار کد قابل اجرا با Python 3.13+ و نسخهٔ فعلی uv، راهنمای [عامل میزبانی‌شدهٔ GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)را دنبال کنید. در عوض، فرمان‌های زیر نحوهٔ به‌کارگیری **قالب پروژهٔ** فعلی `azure.yaml` خودتان را نشان می‌دهند؛ قالب محلیِ نام‌برده‌شده در این دوره ارائه نشده است:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**پرچم‌های کلیدی:**

| پرچم | توضیحات |
|------|-------------|
| `-t, --template` | مسیر یا نشانی GitHub پشتیبانی‌شده برای `azure.yaml` سند پروژه |
| `-p, --project-id` | شناسهٔ پروژهٔ Microsoft Foundry موجود برای محیط azd شما |
| `-s, --src` | پوشهٔ مبدأ عامل‌های تولیدشده، یا پوشهٔ مقصد هنگام به‌کارگیری یک پروژه |
| `--deploy-mode code` | بارگذاری کد مبدأ برای ساخت راه‌دور در Foundry، به‌جای ساخت محفظهٔ محلی |
| `--model-deployment` | استفادهٔ مجدد از استقرار مدلِ موجود و نام‌گذاری‌شده هنگام آماده‌سازی |
| `--kind` | آماده‌سازی یک `hosted`, `prompt`، یا پیش‌نمایش یک `prompt-voice` عامل |
| `--harness` | محیط اجرای اختیاری برای `--kind prompt`؛ به فعال‌سازی پیش‌نمایش آن نیاز دارد |
| `-e, --environment` | محیط azd مورد استفاده |

`--manifest`/`-m` نام مستعار منسوخ‌شده‌ای برای `--template`/`-t`است؛ تغییر نام پرچم، مانیفست قدیمی را به سند پروژهٔ فعلی تبدیل نمی‌کند. `--host containerapp` پرچم فعلیِ agent-init نیست. برای یک برنامهٔ معمولی Container Apps از `azd init --template` با قالبی که تعریف‌کنندهٔ `host: containerapp`.

برای پروژه‌ای موجود با دقیقاً یک `azure.ai.project` سرویس، `azd ai agent add support-agent --file ./agents/support-agent.yaml` یک تعریف مستقیم عامل اضافه یا به‌روزرسانی می‌کند، بدون اینکه فراهم‌سازی یا استقرار انجام دهد. فرمان‌های زمان اجرا، تعریف‌های ضمنی قدیمیِ `agent.yaml`/AgentManifest و سرویس‌های تو‌در‌تو `config:` را نمی‌پذیرند؛ آن‌ها را به یک سرویس `azure.ai.agent` فعلی منتقل کنید. وقتی init یک گام بعدی `cd` چاپ می‌کند، پیش از `azd up`آن را اجرا کنید: init پوشهٔ جاری پوسته را تغییر نمی‌دهد.

**نکتهٔ محیط تولید**: از `--project-id` برای اتصال مستقیم به پروژهٔ موجود Foundry استفاده کنید تا کد عامل و منابع ابری‌تان از همان ابتدا به هم پیوند داشته باشند.

#### قابلیت‌های پیش‌نمایش اختیاری

محیط اجرای مدیریت‌شده، صدا و فراخوانی طولانی‌مدت هرکدام به‌طور مستقل غیرفعال‌اند. در **پوسته/یا محیط فرایند CI**, ، نه با `azd env set`:

| قابلیت | متغیر محیطی فرایند |
|---------|------------------------------|
| محیط اجرای مدیریت‌شده (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| صدا (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| فراخوانی طولانی‌مدت | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

برای نمونه، از `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` در Bash یا `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` در PowerShell پیش از اجرای فرمان مربوطه استفاده کنید. یک کلید، قابلیت‌های دیگر را فعال نمی‌کند. برای مشاهدهٔ همهٔ کلیدهای پیش‌نمایش و محدودیت‌ها به [README منتشرشدهٔ agents](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) مراجعه کنید.

### مدیریت چرخهٔ عمر عامل

افزونهٔ `azure.ai.agents` بسته، آزمون محلی و عملیات عامل مستقرشده را پشتیبانی می‌کند. برای سنجش کیفیت، `azure.ai.evaluations` را جداگانه نصب کنید:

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

**مروری سریع بر چرخهٔ عمر:**

| مرحله | فرمان | کاربرد در محیط تولید |
|-------|---------|----------------|
| آزمون محلی | `azd ai agent run`، سپس `azd ai agent invoke --local "Test prompt"` | پیش از استقرار، درخواست‌ها و پاسخ‌ها را بررسی کنید؛ فراخوانی‌های مدل Azure همچنان هزینه دارند |
| استقرار | `azd deploy` | در حالت کد، کد مبدأ بارگذاری‌شده را از راه دور در Foundry بسازید |
| آزمون | `azd ai agent invoke` | پاسخ‌ها را اعتبارسنجی کنید و پیش از انتشار تأخیر را بسنجید |
| عیب‌یابی | `azd ai agent doctor`, `azd ai agent monitor --follow` | تنظیمات/دسترسی‌ها را بررسی کنید و گزارش‌های عامل را به‌صورت جریانی دریافت کنید |
| بازبینی | `azd ai agent endpoint show` | احراز هویت نقطهٔ پایانی را بررسی کنید/پیکربندی؛ تغییرات ناسازگار را زود شناسایی کنید |
| اندازه‌گیری | `azd ai eval init`, `generate`, `run start` | ارزیابی‌های تکرارپذیر را تعریف، مستقر و اجرا کنید |
| بهبود | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | برای بهینه‌سازی عامل، از ارزیابی سازگار دوباره استفاده کنید |
| بازیابی | `azd ai agent code download` | کد مبدأ دقیقِ مستقرشده را برای ممیزی بازیابی کنید/بازگردانی |
| بازنشستگی | `azd ai agent delete --force` | عامل و نسخه‌های آن را به‌درستی از رده خارج کنید |

> فرمان `azd ai agent --help` را اجرا کنید تا فرمان‌های موجود در نسخهٔ نصب‌شده‌تان را بررسی کنید. بسته GA است، اما قابلیت‌های پیش‌نمایشی که مستقل کنترل می‌شوند همچنان باید جداگانه فعال شوند. پیش از پاک‌سازی، حذف عامل را از حذف پروژه متمایز کنید: `azd down` گروه منابع پروژهٔ تازه‌ای را حذف می‌کند، اما منابع پروژهٔ استفاده‌شدهٔ مجدد را دست‌نخورده می‌گذارد. از [راهنمای پاک‌سازی](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` عامل‌های میزبانی‌شده، prompt و صوتی را پشتیبانی می‌کند، اما به‌روزرسانی نقطهٔ پایانی فقط برای عامل‌های میزبانی‌شده امکان‌پذیر است؛ عامل‌های گردش‌کار پشتیبانی نمی‌شوند. دانلود کد و نمونهٔ بازنشسته‌سازی عامل میزبانی‌شدهٔ بالا، عملیات عمومی برای همهٔ انواع عامل نیستند.

#### مهاجرت ارزیابی و بررسی‌های کیفیت

از نسخهٔ agents **1.0.0-beta.22 (2026-10-23)**, قدیمی `azd ai agent eval` فرمان‌ها به‌جای گردش‌کار ارزیابی پیشین، راهنمای مهاجرت ارائه می‌کنند. نمونه‌های `eval generate --dataset ...` قدیمی را کپی نکنید: ارزیابی اکنون در بخش **`azd ai eval`**.

در یک پروژهٔ عامل مقداردهی‌شده، با `azd auth login`محیط انتخاب‌شده را تأیید کنید/پروژهٔ Foundry، و نصب کنید `azure.ai.evaluations`برای امتیازدهی مبتنی بر مدل، به استقرار یک مدل داور نیاز است؛ تولید و شبیه‌سازی گفتگو ممکن است به انتخاب مدل‌های جداگانه نیاز داشته باشد و هزینه‌های اضافی در پی داشته باشد.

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

برای نمونهٔ اعلامیهٔ GA، انتخاب کنید **مجموعه‌داده و ارزیاب** و **نوبت** را هنگام تولید انتخاب کنید، سپس هنگام مقداردهی اولیه، آن دارایی‌های بازبینی‌شده و یک مدل داور را انتخاب کنید. به‌جای فرض اینکه دارایی‌های تولیدشده از قبل ثبت شده‌اند، مراحل بعدی چاپ‌شده را دنبال کنید. همچنین می‌توانید بدون تولید دادهٔ جدید، با یک مجموعه‌دادهٔ بازبینی‌شدهٔ موجود مقداردهی اولیه کنید/مجموعه‌داده و معیار ارزیابی. پیکربندی ارزیابی معمولاً در `evals/azure.eval.yaml`قرار دارد که سرویس در `azure.ai.eval` به آن ارجاع می‌دهد `azure.yaml`. کلیدها به‌صورت **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)هستند؛ کلیدهای پیکربندی قدیمی snake_case رد می‌شوند. مسیرهای داخل یک پیکربندی ارجاع‌شده نسبت به همان فایل تفسیر می‌شوند، نه نسبت به ریشهٔ مخزن.

برای ارزیابی‌های گفتگو، انتخاب کنید **ایستا** تا رونوشت‌های تکمیل‌شده را بدون فراخوانی عامل امتیازدهی کنید، یا **شبیه‌سازی** تا گفتگوهایی را از بذرهای سناریو تولید کنید. شبیه‌سازی به یک هدف عامل، یک مدل شبیه‌ساز و انتخاب جداگانهٔ مدل داور نیاز دارد. برای فرمان‌های بدون نظارت، ورودی‌های فهرست‌شده در `azd ai eval init --help` و `azd ai eval generate --help`را ارائه کنید؛ فرض نکنید مدل تولید، همان مدل داور یا شبیه‌ساز است.

برای CI، با استفاده از `azd ai eval run start --help` (`--fail-on`) یک سیاست کیفیت صریح پیکربندی کنید و خروج غیرصفر میزبان را به‌عنوان شکست در نظر بگیرید. تکمیل اجرا به‌خودی‌خود به معنی قبولی از نظر کیفیت نیست. ردیف‌های ناموفق/ردیف‌های دارای خطا و عیب‌یابی‌ها را بررسی کنید؛ شمارش‌های گمشده یا ناسازگارِ نتایج، نشانهٔ موفقیت نیستند. مجموعه‌داده‌های ثبت‌شده، هویت سرویس خود را حفظ می‌کنند/و نسخهٔ خود را؛ `--max-samples` نمی‌تواند زیرمجموعه‌ای از یک مجموعه‌دادهٔ ثبت‌شده انتخاب کند. یک مجموعه‌دادهٔ کوچک‌تر را عمداً منتشر کنید یا از منبع فایل محلیِ پشتیبانی‌شده استفاده کنید.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

دروازهٔ نرخ قبولی، تعداد موارد آزمون قبول‌شده را بر کل موارد آزمون تقسیم می‌کند؛ ردیف‌های ناموفق، دارای خطا، ردشده و هر ردیف دیگری که قبول نشده باشد، در محاسبه علیه شما منظور می‌شوند. دروازه را با `--no-wait`ترکیب نکنید؛ این گزینه پیش از در دسترس قرارگرفتن نتیجه برمی‌گردد.

#### مهاجرت پیکربندی بهینه‌سازی

بهینه‌سازی اکنون از API نسخهٔ GA v1 استفاده می‌کند. برای استفادهٔ مجدد از یک ارزیابی سازگارِ **مبتنی بر مجموعه‌داده و در سطح نوبت** در گردش‌کار جدید:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` یک ارزیابی را انتخاب می‌کند؛ `--eval-config` فایل پیکربندی آن را انتخاب می‌کند (از جمله تعریف‌های مبتنی بر فایل). `--config` در عوض، یک درخواست API بهینه‌سازی **مستقل** به‌صورت YAML یا JSON می‌پذیرد. عامل قدیمی را `eval.yaml` یا گزینهٔ جدید `azure.eval.yaml` به `--config`ندهید و `--config` را با `--eval`/`--eval-config`ترکیب نکنید. ارزیابی‌های گفتگو، مبتنی بر ردگیری یا مبتنی بر شبیه‌سازی با میان‌بر بهینه‌سازی مبتنی بر مجموعه‌داده قابل‌جایگزینی نیستند؛ برای این سناریوها از قالب درخواست بهینه‌سازی پشتیبانی‌شده استفاده کنید. پیش از اعمال یا استقرار، نامزدها را بررسی کنید.

برای مشاهدهٔ [مرجع ارزیابی‌های نسخهٔ بازبینی‌شده](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) و [منبع فرمان بهینه‌سازی نسخهٔ بازبینی‌شده](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) و گزینه‌های دقیق، به این منابع مراجعه کنید.

#### پیش‌نمایش استقرار عامل میزبانی‌شدهٔ فقط‌خواندنی

برای محیط موجودی که به Foundry متصل است و دارای یک سرویس یکپارچهٔ `azure.ai.agent` از `kind: hosted`است، پیش از استقرار پیکربندی پشتیبانی‌شده را مقایسه کنید:

```bash
azd deploy <service-name> --preview --no-prompt
```

این پیش‌نمایش عامل را مستقر نمی‌کند. همچنین یک مقایسهٔ کامل زیرساختی/یا امنیتی نیست: عامل‌های مبتنی بر prompt/صدا/گردش‌کار، طرح‌بندی‌های پیکربندی قدیمی و برخی تنظیمات میزبانی‌شده خارج از دامنهٔ آن هستند. یک نتیجهٔ `unknown` به معنی تأیید استقرار نیست. فرمان مستقل `azd ai agent deploy` یا فرمان عامل `--dry-run` وجود ندارد؛ از گردش‌کار اصلی استقرار استفاده کنید.

### پروتکل زمینهٔ مدل (MCP) با `azd mcp`

AZD از پشتیبانی داخلی سرور MCP برخوردار است (آلفا)و به عامل‌ها و ابزارهای هوش مصنوعی امکان می‌دهد از طریق پروتکلی استاندارد با منابع Azure شما تعامل داشته باشند:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

سرور MCP زمینهٔ پروژهٔ azd شما—محیط‌ها، سرویس‌ها و منابع Azure—را در اختیار ابزارهای توسعهٔ مبتنی بر هوش مصنوعی قرار می‌دهد. این قابلیت امکان‌های زیر را فراهم می‌کند:

- **استقرار با کمک هوش مصنوعی**: به عامل‌های کدنویسی امکان دهید وضعیت پروژه را بررسی و استقرارها را آغاز کنند
- **کشف منابع**: ابزارهای هوش مصنوعی می‌توانند منابع Azure مورداستفادهٔ پروژهٔ شما را کشف کنند
- **مدیریت محیط**: عامل‌ها می‌توانند بین محیط‌های توسعه/آزمایشی/و تولید جابه‌جا شوند

### تولید زیرساخت با `azd infra generate`

برای بارهای کاری هوش مصنوعیِ تولیدی، می‌توانید به‌جای تکیه بر تأمین خودکار، کد زیرساخت را تولید و سفارشی‌سازی کنید:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

پشتیبانی به پروژه/میزبان و ارائه‌دهنده‌های نصب‌شده بستگی دارد؛ این یک فرمان عمومی برای مهندسی معکوس منابع دلخواه Azure نیست و تضمینی برای تولید هم‌زمان Bicep و Terraform نمی‌دهد. اجرا کنید `azd infra generate --help` و قالب تولیدشده را بررسی کنید. در موارد پشتیبانی‌شده، نوشتن IaC روی دیسک به شما امکان می‌دهد:
- زیرساخت را پیش از استقرار بررسی و ممیزی کنید
- سیاست‌های امنیتی سفارشی اضافه کنید (قوانین شبکه، نقاط پایانی خصوصی)
- آن را با فرایندهای بازبینی IaC موجود یکپارچه کنید
- تغییرات زیرساخت را جدا از کد برنامه، تحت کنترل نسخه قرار دهید

### قلاب‌های چرخهٔ عمر تولید

قلاب‌های AZD به شما امکان می‌دهند در هر مرحله از چرخهٔ عمر استقرار، منطق سفارشی وارد کنید؛ قابلیتی حیاتی برای گردش‌کارهای هوش مصنوعیِ تولیدی:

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

**قلاب‌های پیشنهادی تولید برای بارهای کاری هوش مصنوعی:**

| قلاب | مورد استفاده |
|------|----------|
| `preprovision` | سهمیه‌های اشتراک را برای ظرفیت مدل هوش مصنوعی اعتبارسنجی کنید |
| `postprovision` | اتصال خصوصی و خروجی‌های منابع موردنیاز را تأیید کنید |
| `predeploy` | آزمون‌های ایمنی هوش مصنوعی را اجرا و الگوهای prompt را اعتبارسنجی کنید |
| `postdeploy` | پاسخ‌های عامل را با آزمون دود بررسی و اتصال مدل را تأیید کنید |

### پیکربندی خط لولهٔ/CI/CD

ابتدا پروژه را به‌صورت محلی اعتبارسنجی و یک اجرای موفق را تکمیل کنید `azd up`. سپس از `azd pipeline config` برای اتصال آن به GitHub Actions یا Azure Pipelines با احراز هویت امن Azure استفاده کنید:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

این فرمان:
- یک هویت خط لوله ایجاد یا پیکربندی می‌کند؛ دامنهٔ نقش تولیدشده و/مجوزهای آن را بررسی کنید و فرض نکنید که حداقل سطح دسترسی رعایت شده است
- اعتبارنامه‌های فدرال را پیکربندی می‌کند (بدون اسرار ذخیره‌شده)
- فایل تعریف خط لولهٔ شما را ایجاد یا به‌روزرسانی می‌کند
- متغیرهای محیطی موردنیاز را در سیستم/CI/CD شما تنظیم می‌کند

#### گام‌به‌گام: نخستین خط لولهٔ GitHub Actions شما

در اینجا، کل مراحل از یک پروژهٔ آمادهٔ azd تا استقرارهای خودکار با هر بار push را مرور می‌کنیم.

**۱. مطمئن شوید پروژه‌تان در GitHub قرار دارد**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**۲. پیکربندی خط لوله را اجرا کنید**

```bash
azd pipeline config --provider github
```

azd به‌صورت تعاملی:
- می‌پرسد کدام اشتراک و محیط Azure را هدف قرار دهید
- یک ثبت برنامهٔ Entra **و یک سرویس اصلی ایجاد می‌کند** برای خط لوله
- اعتبارنامه‌های فدرال **را راه‌اندازی می‌کند (OIDC)**—تا GitHub با توکن‌های کوتاه‌مدت به Azure احراز هویت کند و **هیچ اسراری ذخیره نشود**
- متغیرهای موردنیاز را **در مخزن GitHub شما** قرار می‌دهد (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**۳. گردش‌کار تولیدشده را درک کنید**

برای یک قالب پشتیبانی‌شده،/را پیکربندی و بازبینی کنید `.github/workflows/azure-dev.yml`. نمونهٔ Foundry زیر، مراحل checkout، ورود با OIDC و تنظیمات محیط هدف را حفظ می‌کند و بستهٔ GA به‌علاوهٔ ارزیابی‌ها را روی runner نصب می‌کند. ابزارهای زنجیرهٔ ساخت برنامه و نیازمندی‌های ارائه‌دهندهٔ زیرساخت را اضافه کنید؛ برای Terraform، مراحل راه‌اندازی، وضعیت راه‌دور و احراز هویت تولیدشدهٔ آن را حفظ کنید. نسخهٔ بازبینی‌شدهٔ AZD را انتخاب و روی نسخه‌ای برابر یا بالاتر از 1.37.0 ثابت کنید؛ این قطعه از حداقل نسخهٔ اعلامیه استفاده می‌کند.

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

مرحلهٔ ارزیابی به یک `evals/azure.eval.yaml`نیاز دارد که در `azure.yaml`به آن ارجاع شده باشد، همچنین به دارایی‌های آزمون بازبینی‌شده و غیرمحرمانه و دسترسی خط لوله به مجموعه‌داده‌ها، ارزیاب‌ها و استقرارهای مدلِ ارجاع‌شده نیاز دارد. پیش از فعال‌کردن این مرحله، ارزیابی `quality` را پیکربندی کنید؛ اگر پروژهٔ شما از آن استفاده نمی‌کند، هم این مرحله و هم نصب ارزیابی‌ها را حذف کنید. صرفاً تکمیل اجرا، دروازهٔ کیفیت محسوب نمی‌شود: این نمونه مستلزم قبولی دست‌کم ۹۰٪ از کل موارد است.

برای هر مرحله از محیط AZD جداگانه و تأییدهای مناسب استفاده کنید. گروه هم‌زمانی فقط اجرای این گردش‌کار را سریالی می‌کند، نه ابزارها یا مخازن دیگری را که همان عامل را به‌روزرسانی می‌کنند. مجوزهای لازم برای منابع و Foundry را به هویت خط لوله اعطا کنید و هرگونه اعتبارنامهٔ زمان اجرا را در اسرار ذخیره کنید، نه در پیکربندی ثبت‌شده. برای نیازمندی‌های ویژهٔ ارائه‌دهنده، به راهنمای [کامل CI/و CD برای Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) مراجعه کنید.

**۴. عملکرد آن را تأیید کنید**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

زبانهٔ **Actions** را در مخزن GitHub خود باز کنید و اجرای گردش‌کار را تماشا کنید `azd provision` و `azd deploy` به‌طور خودکار.

> **چرا اعتبارنامه‌های فدرال مهم هستند:** در خط لوله‌های قدیمی، یک client secret در GitHub ذخیره می‌شد. اعتبارنامه‌های فدرال OIDC این راز را به‌کلی حذف می‌کنند؛ GitHub هنگام اجرا یک توکن کوتاه‌مدت درخواست می‌کند که هم امن‌تر است و هم نیازی به چرخش یا نگرانی از افشای آن نیست. این گزینه به‌طور پیش‌فرض در `azd pipeline config` راه‌اندازی می‌شود.

> **اسرار در برابر متغیرها:** شناسه‌های غیرحساس (`AZURE_CLIENT_ID`و موارد مشابه،) در متغیرهای مخزن **قرار می‌گیرند**. اگر برنامهٔ شما واقعاً هنگام ساخت به یک راز نیاز دارد، آن را به‌عنوان یک راز GitHub اضافه کنید **و** با این گزینه به آن ارجاع دهید `${{ secrets.NAME }}`اما در زمان اجرا، Key Vault و هویت مدیریت‌شده را ترجیح دهید (به [فصل ۳](../chapter-03-configuration/authsecurity.md)).

**برای گردش‌کار تولید با پیکربندی خط لوله مراجعه کنید:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### گام‌به‌گام: Azure DevOps Pipelines

Azure DevOps را به‌جای GitHub Actions ترجیح می‌دهید؟ azd به‌طور بومی از آن پشتیبانی می‌کند و از `azdo` ارائه‌دهنده استفاده می‌کند. روند کار تقریباً یکسان است؛ azd فایل خط لوله را تولید می‌کند، یک اتصال سرویس ایجاد می‌کند و احراز هویت را پیکربندی می‌کند.

**۱. مطمئن شوید یک پروژهٔ Azure DevOps دارید**

به یک سازمان و یک پروژه در `https://dev.azure.com/<your-org>`نیاز دارید. یک توکن دسترسی شخصی تولید کنید (PAT) با دامنه‌های **Build (Read & execute)**, **Code (Read & write)**, و **Service Connections (Read, query & manage)** ؛ azd آن را از شما درخواست می‌کند.

**۲. خط لوله را پیکربندی کنید**

```bash
azd pipeline config --provider azdo
```

azd این کارها را انجام می‌دهد:
- سازمان و پروژهٔ Azure DevOps شما را می‌پرسد
- یک اتصال سرویس (ایجاد می‌کند یا از اتصال موجود استفاده می‌کند) برای اتصال **به Azure** با استفاده از یک سرویس اصلی
- اتحاد هویت بار کاری **را پیکربندی می‌کند (OIDC)** تا هیچ client secretای ذخیره نشود
- یک تعریف خط لوله پیکربندی می‌کند (معمولاً `.azdo/pipelines/azure-dev.yml`) بر اساس الگوی خط لولهٔ پروژه

**۳. خط لولهٔ تولیدشده را بررسی کنید**

از خط لولهٔ تولیدشدهٔ پروژه، از جمله مراحل **اتصال سرویس Azure و احراز هویت AZD آن**. راهنمای رسمی [راه‌اندازی Azure Pipelines](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) قطعهٔ نصب زیر را نشان می‌دهد؛ این فقط **نصب است**, و یک گردش‌کار استقرارِ احراز هویت‌شده و قابل‌اجرا نیست:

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

اگر آن وظیفه در سازمان شما در دسترس نیست، افزونهٔ Azure DevOps مربوط به AZD را نصب کنید. برای کارهای Foundry، نسخهٔ AZD 1.37.0 یا بالاتر را بررسی و روی runner نصب کنید `microsoft.foundry` و همچنین `azure.ai.evaluations` را در صورت نیاز به ارزیابی‌ها. مراحل سادهٔ `azd provision`/`azd deploy` پوسته را بدون احراز هویت کپی نکنید: پیکربندی اتصال سرویس به‌تنهایی به معنی ورود خودکار هر فرایندی به AZD نیست. از ورود OIDC و زمینهٔ وظیفهٔ مجازِ الگوی تولیدشده پیروی کنید و محیط انتخاب‌شده، اشتراک/و/مکان را ارائه دهید.

**۴. متغیرها از کجا می‌آیند**

azd مقادیر محیط را (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) به‌صورت یک **گروه متغیر** در Azure DevOps ذخیره می‌کند تا خط لوله بتواند آن‌ها را بخواند. می‌توانید آن‌ها را در **Pipelines → Library**.

> **همان مزیت OIDC در GitHub:** ارائه‌دهندهٔ `azdo` نیز به‌طور پیش‌فرض اتحاد هویت بار کاری را پیکربندی می‌کند؛ بنابراین هیچ client secretای در اتصال سرویس ذخیره نمی‌شود و Azure DevOps هنگام اجرا یک توکن کوتاه‌مدت مبادله می‌کند. فقط در صورتی `--auth-type client-credentials` را ارائه دهید که سازمان شما هنوز نمی‌تواند از OIDC استفاده کند.

**۵. آن را اجرا کنید**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

بخش **Pipelines** را در Azure DevOps باز کنید و اجرای `azd provision` را تماشا کنید `azd deploy` و اجرا کنید.

### افزودن مؤلفه‌ها با `azd add`

سرویس‌های Azure را به‌تدریج به یک پروژهٔ موجود اضافه کنید:

```bash
# Add a new service component interactively
azd add
```

این کار به‌ویژه برای گسترش برنامه‌های هوش مصنوعیِ تولیدی مفید است؛ برای مثال، افزودن یک سرویس جست‌وجوی برداری، یک نقطهٔ پایانی عامل جدید یا یک مؤلفهٔ پایش به استقراری موجود.

## منابع بیشتر

- **چارچوب معماری خوش‌ساخت Azure**: [راهنمای بارهای کاری هوش مصنوعی](https://learn.microsoft.com/azure/well-architected/ai/)
- **مستندات Microsoft Foundry**: [مستندات رسمی](https://learn.microsoft.com/azure/ai-studio/)
- **قالب‌های جامعه**: [نمونه‌های Azure](https://github.com/Azure-Samples)
- **جامعهٔ Discord**: [#کانال Azure](https://discord.gg/microsoft-azure)
- **مهارت‌های عامل برای Azure**: [microsoft/github-copilot-for-azure در skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - مهارت‌های عاملِ قابل‌استفادهٔ مجدد برای هوش مصنوعی Azure، Foundry، استقرار، بهینه‌سازی هزینه و عیب‌یابی. آن‌ها را در ویرایشگر خود نصب کنید:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**پیمایش فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل کنونی**: فصل ۸ - الگوهای تولید و سازمانی
- **⬅️ فصل قبل**: [فصل ۷: عیب‌یابی](../chapter-07-troubleshooting/debugging.md)
- **⬅️ همچنین مرتبط**: [کارگاه آزمایشگاهی هوش مصنوعی](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 دوره به پایان رسید**: [AZD برای مبتدیان](../../README.md)

**به خاطر داشته باشید**: بارهای کاری هوش مصنوعی در محیط عملیاتی به برنامه‌ریزی دقیق، پایش و بهینه‌سازی مداوم نیاز دارند. با این الگوها شروع کنید و آن‌ها را با نیازهای خاص خود سازگار کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->