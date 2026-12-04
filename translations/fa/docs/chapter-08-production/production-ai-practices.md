# بهترین شیوه‌ها برای بارکاری هوش مصنوعی در تولید با AZD

**ناوبری فصل:**
- **📚 صفحه اصلی دوره**: [مقدماتی AZD](../../README.md)
- **📖 فصل فعلی**: فصل ۸ - الگوهای تولید و سازمانی
- **⬅️ فصل قبلی**: [فصل ۷: عیب‌یابی](../chapter-07-troubleshooting/debugging.md)
- **⬅️ مرتبط نیز**: [کارگاه آزمایشگاه هوش مصنوعی](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 پایان دوره**: [مقدماتی AZD](../../README.md)

## مرور کلی

این راهنما الگوهای طراحی هوش مصنوعی در تولید را با استفاده از Azure Developer CLI (AZD) توضیح می‌دهد. این مرجع طراحی است، نه یک برنامه قابل استقرار یا گواهی تولید.

**محدوده مثال‌ها:** مگر اینکه صراحتاً کامل توصیف شده باشند، قطعات Bicep فرض می‌کنند پارامترها و منابع ارجاع شده از یک تمپلیت داخلی هستند. آن‌ها تصاویر/طرح‌های میزبان، هویت‌ها، تخصیص نقش‌ها، DNS، خروجی‌ها و یکپارچه‌سازی‌های مورد نیاز دیگر را حذف می‌کنند. مسیرهای سرویس YAML و اسکریپت‌های هوک/تست فایل‌های نمونه برای ایجاد در **برنامه خود شما** هستند؛ آنها توسط این دوره ارائه نمی‌شوند. از یک نمونه کارکردی AZD به عنوان پایه استفاده کنید، زیرساخت کامل را کامپایل کنید و در یک محیط ایزوله قبل از تولید آزمایش نمایید.

## چالش‌های کلیدی مطرح شده

نگرانی‌های رایج تولید شامل استقرارهای چندسرویسی، مدیریت هویت و اسرار، مقیاس‌پذیری، کنترل هزینه‌ها و پایش است. هیچ آمار رایجی در اینجا ادعا نمی‌شود.

## الگوهای معماری برای هوش مصنوعی تولیدی

### الگو ۱: معماری هوش مصنوعی میکروسرویسی

**زمان استفاده**: برنامه‌های هوش مصنوعی پیچیده با قابلیت‌های متعدد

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

### الگو ۲: پردازش هوش مصنوعی رویداد-محور

**زمان استفاده**: پردازش دسته‌ای، تحلیل اسناد، جریان‌های کاری ناهمزمان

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

این قطعات فضایی نام ایجاد می‌کنند، نه هاب‌ها، صف‌ها، اشتراک‌ها یا تریگرهای Function. یک Function قابل اجرا نیز به یک طرح میزبانی، پیکربندی زمان اجرا/ذخیره‌سازی، هویت متصل، RBAC و دسترسی شبکه نیاز دارد. مرجع Key Vault به اجازه خواندن راز نیاز دارد؛ خود URL نقطه پایانی مجوز نیست.

## تفکر در مورد سلامت عامل هوش مصنوعی

وقتی یک برنامه وب سنتی خراب می‌شود، علائم آن آشنا است: صفحه‌ای بارگذاری نمی‌شود، API خطا می‌دهد یا استقرار ناموفق است. برنامه‌های دارای هوش مصنوعی می‌توانند به همان روش‌ها خراب شوند—اما همچنین ممکن است به روش‌های ظریف‌تری که پیام خطای واضحی تولید نمی‌کنند، دچار خطا شوند.

این بخش به شما کمک می‌کند تا مدل ذهنی برای پایش بارکاری‌های هوش مصنوعی بسازید تا بدانید وقتی اوضاع درست به نظر نمی‌رسد، کجا باید نگاه کنید.

### چگونه سلامت عامل با سلامت برنامه سنتی متفاوت است

برنامه‌های سنتی نیز می‌توانند خطاهای صحت ظریف داشته باشند. یک عامل هوش مصنوعی کیفیت پاسخ غیرقطعی را به نگرانی‌های دستیابی و صحت معمول اضافه می‌کند. سلامت عامل را در دو لایه در نظر بگیرید:

| لایه | چه چیزی را پایش کنیم | کجا نگاه کنیم |
|-------|--------------|---------------|
| **سلامت زیرساخت** | آیا سرویس در حال اجراست؟ آیا منابع تأمین شده‌اند؟ آیا نقطه‌های پایانی در دسترس‌اند؟ | `azd monitor`، سلامت منابع در پورتال Azure، لاگ‌های کانتینر/برنامه |
| **سلامت رفتار** | آیا عامل به درستی پاسخ می‌دهد؟ آیا پاسخ‌ها به موقع هستند؟ آیا مدل به درستی فراخوانی می‌شود؟ | ردگیری‌های Application Insights، معیارهای تأخیر فراخوانی مدل، لاگ‌های کیفیت پاسخ |

سلامت زیرساخت آشناست—برای هر برنامه azd یکسان است. سلامت رفتار لایه جدیدی است که بارکاری‌های هوش مصنوعی معرفی می‌کنند.

### کجا نگاه کنیم وقتی برنامه‌های هوش مصنوعی طبق انتظار رفتار نمی‌کنند

اگر برنامه هوش مصنوعی شما نتایجی که انتظار دارید تولید نمی‌کند، این چک‌لیست مفهومی را دنبال کنید:

۱. **با اصول اولیه شروع کنید.** آیا برنامه در حال اجراست؟ آیا می‌تواند به وابستگی‌هایش دسترسی داشته باشد؟ وضعیت `azd monitor` و سلامت منابع را هم مثل هر برنامه‌ای بررسی کنید.
۲. **اتصال به مدل را بررسی کنید.** آیا برنامه شما با موفقیت مدل هوش مصنوعی را صدا می‌زند؟ شکست‌ خوردن یا تایم‌اوت تماس‌های مدل شایع‌ترین دلیل مشکلات برنامه‌های هوش مصنوعی است و در لاگ‌های برنامه ظاهر می‌شود.
۳. **ورودی و مبنا را با ایمنی بررسی کنید.** پاسخ‌های نادرست می‌توانند ناشی از بازیابی، دستورالعمل‌ها، محدودیت‌های مدل یا اجرای ابزارها باشند. از داده‌های تشخیصی کنترل‌شده و حذف شده استفاده کنید؛ در محیط تولید ثبت کلی پرسش و پاسخ را فعال نکنید.
۴. **تاخیر پاسخ را مرور کنید.** فراخوانی‌های مدل هوش مصنوعی کندتر از تماس‌های معمول API هستند. اگر برنامه کند به نظر می‌رسد، بررسی کنید آیا زمان پاسخ مدل افزایش یافته است—این می‌تواند نشان‌دهنده محدودیت‌ها، ظرفیت پایین یا ازدحام منطقه‌ای باشد.
۵. **نشانه‌های هزینه را زیر نظر بگیرید.** افزایش‌های غیرمنتظره در استفاده از توکن یا تماس‌های API می‌تواند نشان‌دهنده حلقه، پرسش پیکربندی اشتباه یا تلاش‌های بیش از حد باشد.

نیازی نیست فوراً در ابزارهای مشاهده‌پذیری استاد شوید. نکته کلیدی این است که برنامه‌های هوش مصنوعی یک لایه اضافی رفتار برای پایش دارند و پایش داخلی azd (`azd monitor`) نقطه شروعی برای بررسی هر دو لایه فراهم می‌کند.

---

## بهترین شیوه‌های امنیتی

### ۱. مدل امنیت صفر-اعتماد

**استراتژی پیاده‌سازی**:
- بدون ارتباط سرویس به سرویس بدون احراز هویت
- همه تماس‌های API از هویت‌های مدیریت شده استفاده می‌کنند
- ایزولاسیون شبکه با نقاط پایانی خصوصی
- کنترل‌های دسترسی با کمترین امتیاز لازم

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

**الگوی ادغام Key Vault**:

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

هویت زمان اجرا `Key Vault Secrets User` را در دامنه مناسب اختصاص داده و به میزبان متصل کنید؛ فقط `enableRbacAuthorization` به تنهایی دسترسی نمی‌دهد. ترجیحاً از احراز هویت هویت مدیریت شده OpenAI با `disableLocalAuth: true` استفاده کنید. راز کلید اختیاری فقط برای حساب‌ کلید فعال‌شده منطقی است و نقش راه‌اندازی نیز نیاز به اجازه نوشتن راز دارد.

### ۳. امنیت شبکه

**پیکربندی نقطه پایان خصوصی**:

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

نقاط پایانی خصوصی همچنین به گروه‌های منطقه DNS خصوصی/لینک‌های VNet و ادغام برنامه با VNet نیاز دارند. آنها به طور خودکار دسترسی عمومی را مسدود نمی‌کنند: پس از تایید اتصال خصوصی و دسترسی استقرار، به طور صریح دسترسی شبکه عمومی حساب AI را غیرفعال کنید.

## عملکرد و مقیاس‌پذیری

### ۱. استراتژی‌های مقیاس‌پذیری خودکار

**مقیاس‌پذیری خودکار برنامه‌های کانتینری**:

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

### ۲. استراتژی‌های کشینگ

**کش Redis برای پاسخ‌های هوش مصنوعی**:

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

Azure Cache for Redis Basic/Standard/Premium در مسیر [بازنشستگی](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq) است. برای طراحی‌های جدید از Azure Managed Redis و پیکربندی مستند SKU، هویت و TLS آن استفاده کنید، و از کپی این منبع قدیمی به سیستم تولید جدید خودداری کنید. خط رشته اتصال فقط یک نگهدارنده غیرعملیاتی است و نه یک اعتبارنامه. کلیدهای کش را بر اساس مجوز، مدل/دستورالعمل‌ها و نسخه بازیابی با انقضا بخش‌بندی کنید؛ کش فقط پرس‌وجو مشترک می‌تواند داده‌های کاربر دیگری را افشاء کند.

### ۳. مدیریت بار و ترافیک

**دروازه برنامه با WAF**:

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

این یک منبع دروازه جزئی است: استقرار واقعی به زیرشبکه/پیکربندی IP دروازه، IPها و پورت‌های جلویی، شنونده‌ها/گواهینامه‌های TLS، تنظیمات HTTP/پروب‌های پشتیبان، قوانین مسیریابی و اولویت‌ها و سیاست WAF بررسی شده نیاز دارد. نام میزبان/SNI و احراز هویت TLS باید با پشتیبان برنامه کانتینری مطابقت داشته باشد.

## 💰 بهینه‌سازی هزینه

### ۱. اندازه‌گیری مناسب منابع

**پیکربندی‌های مخصوص محیط**:

این نام‌ها **ورودی‌های مثال الگوهای سفارشی** هستند، نه تنظیمات خودکار AZD. ابتدا هرکدام را به `infra/main.parameters.json`/Bicep و پیکربندی میزبان نگاشت کنید. به عنوان مثال، نمونه RAG از `AZURE_SEARCH_SERVICE_SKU` و `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` استفاده می‌کند، نه نام‌های عمومی زیر. حافظه برنامه کانتینری را به واحد پشتیبانی شده مثل `1Gi` در منبع واقعی بدهید. تغییرات زیرساخت را با `azd up` یا `azd provision` اعمال کنید؛ فقط `azd deploy` تغییرات Bicep را اعمال نمی‌کند.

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

گیرندگان نمونه را جایگزین کنید و دامنه/مجوزها را بررسی نمایید. هشدارهای بودجه از داده‌های صورتحساب تأخیری استفاده می‌کنند و سقف هزینه را تحمیل نمی‌کنند.

### ۳. بهینه‌سازی استفاده از توکن

**مدیریت هزینه OpenAI**:

این فقط یک قاعده سرانگشتی مبتنی بر کاراکتر برای پیش‌نمایش UI است، **نه** اعتبارسنج محدودیت توکن مدل. کد تولیدی باید از توکنیزه کننده مناسب مدل مستقر شده استفاده کند و دستورالعمل‌های سیستم، ساختارهای ابزار، تاریخچه و بودجه خروجی را در نظر بگیرد. پیام کاربر بیش‌ازاندازه را رد کنید نه اینکه ناخواسته کوتاه کنید.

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

### ۲. پایش مخصوص هوش مصنوعی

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

این JSON یک طرح تعریف شده توسط برنامه است، نه یک ساختار داشبورد وارداتی پورتال Azure. پرس‌وجوهای توکن/هزینه نیازمند این هستند که برنامه شما دقیقاً آن معیارهای سفارشی را تولید کند؛ آنها توسط AZD ایجاد نشده‌اند. فیلترهای وابستگی را برای نقطه پایانی مدل/نام بازه واقعی خود تطبیق دهید.

### ۳. بررسی وضعیت سلامت و پایش زمان کارکرد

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

## بازیابی از فاجعه و دسترسی بالا

آزمون قبل فرض می‌کند App Service `webApp` و منبع Application Insights موجود است. آزمون‌های استاندارد دسترسی هزینه‌دار هستند و به نقطه پایانی قابل دسترس نیاز دارند؛ برنامه‌های فقط خصوصی به طراحی پایش خصوصی مناسب نیاز دارند. آزمون‌های پینگ URL منسوخ شده‌اند؛ از [آزمون‌های دسترسی استاندارد](https://learn.microsoft.com/azure/azure-monitor/app/availability) استفاده کنید.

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

متغیرهای محیطی موقعیت منابع را انتخاب نمی‌کنند. IaC باید میزبان‌های منطقه‌ای جداگانه را تامین و هر سرویس را با تگ‌های `resourceName` یا `azd-service-name` پیوند دهد. مثال Traffic Manager یک **توپولوژی App Service جداگانه** (`primaryAppService`/`secondaryAppService`) است، نه مسیریابی برای بیانیه‌های Container Apps. Container Apps به نقطه پایانی/دروازه خارجی مناسب، مسیریابی TLS/دامنه سفارشی و پروب‌های سلامت نیاز دارد.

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

خود Vault هیچ پشتیبانی نمی‌گیرد. یک **سیاست و نمونه پشتیبان‌گیری مخصوص بارکاری پشتیبانی شده**، مجوزهای منبع، نگهداری و آزمون‌های بازیابی را با استفاده از [ماتریس‌های پشتیبانی Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix) پیکربندی کنید. سیاست عمومی Azure Backup برای استقرار مدل‌های میزبانی شده Azure OpenAI وجود ندارد. تعاریف زیرساخت/استقرار مدل را در کنترل نسخه نگه دارید؛ اسناد آپلود شده، داده‌های برنامه و مصنوعات تنظیم دقیق را با ویژگی‌های پشتیبانی‌شده هر سرویس پشتیبان/صادرات محافظت کنید. RPO/RTO را صراحتاً تعریف و آزمایش کنید.

## ادغام DevOps و CI/CD

### ۱. گردش کار GitHub Actions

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

این **فقط بخش تست** یک گردش کار است و فرض می‌کند شما `requirements.txt`، `tests/` و دو اسکریپت ایمنی را ایجاد کرده‌اید. وظایف تامین هویت/استقرار احراز هویت شده OIDC را از [پیکربندی خط لوله CI/CD](#cicd-pipeline-configuration) اضافه کنید؛ با `needs: test`، یک تریگر معتبر فشاری/دستی و محیط‌های محافظت‌شده GitHub. کد درخواست کشش غیرمطمئن را با اعتبارنامه‌های ابری مستقر نکنید. یک رانر تازه محیط محلی AZD انتخاب شده ندارد؛ ورودی‌های محیط/اشتراک/موقعیت را تأمین و از `azd auth login` استفاده کنید، نه فقط `azure/login`.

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

منتظر: خروجی صفر و پیام تکمیل فقط وقتی همه نوع‌های مورد انتظار وجود دارند و استقرار مدل نام‌گذاری شده تامین شده است. این موجودی/وضعیت تامین را بررسی می‌کند، **نه** سلامت منابع، توپولوژی دقیق، RBAC، دسترسی شبکه یا رفتار مدل. نوع‌های مورد انتظار را برای معماری خود تنظیم کنید، سپس تست آمادگی برنامه احراز هویت شده جداگانه انجام دهید.

## فهرست بررسی آمادگی تولید

### امنیت ✅
- [ ] همه سرویس‌ها از هویت‌های مدیریت شده استفاده می‌کنند
- [ ] اسرار در Key Vault ذخیره شده‌اند
- [ ] نقاط پایانی خصوصی پیکربندی شده‌اند
- [ ] گروه‌های امنیت شبکه اجرا شده‌اند
- [ ] RBAC با کمترین امتیاز
- [ ] WAF روی نقاط پایانی عمومی فعال است

### عملکرد ✅
- [ ] مقیاس‌پذیری خودکار پیکربندی شده
- [ ] کشینگ اجرا شده
- [ ] تعادل بار راه‌اندازی شده
- [ ] CDN برای محتوای استاتیک
- [ ] اتصال پایگاه داده دسته‌ای
- [ ] بهینه‌سازی استفاده از توکن

### پایش ✅
- [ ] Application Insights پیکربندی شده
- [ ] معیارهای سفارشی تعریف شده
- [ ] قوانین هشدارمند راه‌اندازی شده
- [ ] داشبورد ساخته شده
- [ ] بررسی‌های سلامت اجرا شده
- [ ] سیاست‌های نگهداری لاگ‌ها

### قابلیت اطمینان ✅
- [ ] استقرار چندمنطقه‌ای
- [ ] برنامه پشتیبان‌گیری و بازیابی
- [ ] مدارشکن‌ها اجرا شده‌اند
- [ ] سیاست‌های تلاش مجدد پیکربندی شده
- [ ] کاهش تدریجی به شیوه مطلوب
- [ ] نقاط پایانی بررسی سلامت

### مدیریت هزینه ✅
- [ ] هشدارهای بودجه پیکربندی شده
- [ ] اندازه‌گیری مناسب منابع
- [ ] تخفیف‌های توسعه/تست اعمال شده
- [ ] نمونه‌های رزرو شده خریداری شده
- [ ] داشبورد پایش هزینه
- [ ] بررسی‌های منظم هزینه‌ها

### رعایت قوانین ✅
- [ ] الزامات محل داده رعایت شده
- [ ] ثبت لاگ حسابرسی فعال شده
- [ ] سیاست‌های رعایت قوانین اعمال شده
- [ ] پایه‌های امنیتی اجرا شده
- [ ] ارزیابی‌های امنیتی دوره‌ای
- [ ] برنامه پاسخ به حادثه

## معیارهای عملکرد

### اهداف نمونه تولیدی

این‌ها نمونه SLO برای مذاکره و آزمون بار هستند، نه بنچمارک‌های اندازه‌گیری شده یا ضمانت‌ها. تأخیر پاسخ بستگی به طول مدل/خروجی دارد؛ هزینه ماهانه توکن بستگی به ترافیک و قیمت‌ها دارد، نه فقط تعداد توکن.

| معیار | هدف | پایش |
|--------|--------|------------|
| **زمان پاسخ** | کمتر از ۲ ثانیه | Application Insights |
| **دسترس‌پذیری** | ۹۹.۹٪ | پایش زمان کارکرد |
| **نرخ خطا** | کمتر از ۰.۱٪ | لاگ‌های برنامه |
| **هزینه مدل** | کمتر از ۵۰۰ دلار در ماه (بودجه نمونه) | مدیریت هزینه |
| **کاربران همزمان** | هزار و بیش‌تر | تست بار |
| **زمان بازیابی** | کمتر از ۱ ساعت | تست‌های بازیابی از فاجعه |

### تست بار

در ادامه یک طرح رابط برای اسکریپت تست بار آورده شده است که **باید آن را پیاده‌سازی کنید**؛ این مخزن `scripts/load_test.py` را ارائه نمی‌دهد. پیش از اجرای آن، بارهای کاری نماینده، اعتبارسنجی، بارهای درخواست، اظهارنظرهای تخصیص درصدی تأخیر/خطا و سقف هزینه را در ابزار تست بار انتخابی خود تعریف کنید:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 بهترین شیوه‌های جامعه

بر اساس بازخورد جامعه Discord مایکروسافت Foundry:

### برترین توصیه‌ها از جانب جامعه:

1. **از کوچک شروع کنید، به تدریج مقیاس دهید**: با SKUهای پایه شروع کنید و بر اساس مصرف واقعی مقیاس را افزایش دهید
2. **همه چیز را زیر نظر داشته باشید**: از روز اول نظارت جامع راه‌اندازی کنید
3. **امنیت را خودکار کنید**: از زیرساخت به عنوان کد برای امنیت یکسان استفاده کنید
4. **به دقت تست کنید**: تست‌های مخصوص هوش مصنوعی را در خط لوله خود بگنجانید
5. **برای هزینه‌ها برنامه‌ریزی کنید**: مصرف توکن را زیر نظر بگیرید و زود هشدارهای بودجه را تعیین کنید

### اشتباهات رایج برای اجتناب:

- ❌ کلیدهای API را به صورت سخت‌کد در کد قرار دادن
- ❌ راه‌اندازی نکردن نظارت صحیح
- ❌ نادیده گرفتن بهینه‌سازی هزینه
- ❌ تست نکردن سناریوهای شکست
- ❌ استقرار بدون بررسی‌های سلامت

## دستورات و افزونه‌های AZD AI CLI

AZD شامل مجموعه‌ای رو به رشد از دستورات و افزونه‌های مخصوص هوش مصنوعی است که جریان‌های کاری هوش مصنوعی در تولید را ساده می‌کنند. این ابزارها فاصله بین توسعه محلی و استقرار در تولید برای بارهای کاری هوش مصنوعی را پر می‌کنند.

> **به‌روزرسانی Foundry GA (۲۰۲۶-۱۱-۰۹):** بسته `microsoft.foundry` به **نسخه ۱.۰ / در دسترس عموم** در [۵ نوامبر ۲۰۲۶](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) رسید. برای این روند کاری از **`azd >= 1.37.0`** استفاده کنید. بازبینی قبلی `azd 1.37.2`، agents beta.23 و evaluations beta.2 در زیر به عنوان تاریخچه مهاجرت نگهداری شده است، نه نسخه فعلی بسته. این یک بازبینی مستندات/منبع است، نه اعتبارسنجی استقرار زنده یا ادعایی مبنی بر اینکه هر افزودنی اختیاری، API یا ویژگی پیش‌نمایش GA است.

### افزودنی‌های AZD برای هوش مصنوعی

AZD از یک سیستم افزودنی برای افزودن قابلیت‌های اختصاصی هوش مصنوعی استفاده می‌کند. افزودنی‌ها را با استفاده از دستور زیر نصب و مدیریت کنید:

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

**افزودنی‌های هوش مصنوعی موجود:**

| افزودنی | هدف | وضعیت |
|-----------|---------|--------|
| `microsoft.foundry` | بسته متا که هفت افزودنی اصلی زیر را نصب می‌کند؛ خودش گروه دستوری ندارد | بسته GA نسخه ۱.۰ |
| `azure.ai.agents` | `azd ai agent`: راه‌اندازی نماینده، اجرای محلی و عملیات | شامل شده؛ نسخه‌بندی مستقل |
| `azure.ai.connections` | `azd ai connection`: اتصال پروژه‌ها | شامل شده؛ نسخه‌بندی مستقل |
| `azure.ai.inspector` | `azd ai inspector`: رابط کاربری بازرس محلی نماینده | شامل شده؛ نسخه‌بندی مستقل |
| `azure.ai.projects` | `azd ai project`: منابع پروژه و استقرار مدل‌ها | شامل شده؛ نسخه‌بندی مستقل |
| `azure.ai.routines` | `azd ai routine`: زمان‌بندی‌ها و محرک‌ها | شامل شده؛ نسخه‌بندی مستقل |
| `azure.ai.skills` | `azd ai skill`: دستورالعمل‌های رفتاری قابل استفاده مجدد | شامل شده؛ نسخه‌بندی مستقل |
| `azure.ai.toolboxes` | `azd ai toolbox`: مجموعه‌های ابزار نسخه‌بندی شده | شامل شده؛ نسخه‌بندی مستقل |
| `azure.ai.evaluations` | مجموعه‌های داده ارزیابی، ارزیاب‌ها، گروه‌های ارزیابی و اجراها | نصب/انتشار جداگانه |
| `azure.ai.dataset` | ثبت و نسخه‌بندی مجموعه داده‌ها | نصب/انتشار جداگانه |
| `azure.ai.finetune` | آموزش دقیق مدل‌های Foundry | نصب/انتشار جداگانه |
| `azure.ai.models` | مدل‌های سفارشی Foundry | نصب/انتشار جداگانه |

نصب جداگانه `azure.ai.agents` همچنان پشتیبانی می‌شود و وابستگی‌های آن را نصب می‌کند؛ باندل به عنوان پیش‌فرض دوره برای روند کاری GA است. باندل GA تضمین وضعیت انتشار کلی برای ویژگی‌های اختیاری اجزای آن نیست. برای اطلاعات بیشتر به [بسته‌بندی و تائید افزونه](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) مراجعه کنید و قبل از استفاده، راهنمای فرمان نصب شده را بررسی نمایید.

> ابتدا CLI هسته را با `azd update` یا [روش نصب/به‌روزرسانی](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) مناسب به‌روزرسانی کنید، سپس `azd ext upgrade microsoft.foundry` را اجرا کنید. ارزیابی‌هایی که به صورت جداگانه نصب شده‌اند را در صورت نیاز با `azd ext upgrade azure.ai.evaluations` به‌روزرسانی کنید. فرمان `azd upgrade` هسته‌ای وجود ندارد. افزونه‌هایی که به صورت مستقل نسخه‌بندی شده‌اند را در خودکارسازی تولید ثبت و مرور کنید؛ یک به‌روزرسانی به‌طور خودکار پیکربندی قدیمی را منتقل نمی‌کند.

### تغییرات و اصلاحات اخیر انتشار

| انتشار | تغییرات این دوره |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (۲۰۲۶-۱۱-۰۵) | پیش‌فرض آن به مجموعه هفت افزونه است، تنظیمات عامل/استقرار را در `azure.yaml` نگه می‌دارد، به صورت محلی با Agent Inspector آزمایش می‌کند و کد را برای ساخت فاندری از راه دور آپلود می‌کند. ارزیابی‌ها را جداگانه نصب کنید و افزونه‌های مورد نیاز را مجدداً روی اجرای CI نصب کنید. |
| `azd 1.37.0` | APIهای پایدار پیش‌نمایش استقرار را اضافه می‌کند و ویرایش‌های افزونه را که تنظیمات نامرتبط `azure.yaml` را بازنویسی می‌کرد، اصلاح می‌کند. |
| `azd 1.37.1` | انتقال Ctrl+C در بین افزونه‌ها را اصلاح می‌کند و لغو/تایم‌اوت‌ها را از شکست‌های کلی تمایز می‌دهد. |
| `azd 1.37.2` | اعتبارسنجی فراهم‌آوری را بهبود می‌بخشد: هشدارهای حیاتی به طور پیش‌فرض روی **خیر** قرار می‌گیرند، در اجرای بدون نظارت بدون تایید شکست می‌دهند و لغو، هوک‌های پس از فراهم‌آوری را رد می‌کند. همچنین مقادیر محیطی حل‌نشده در فهرست‌های رد Deployment Stacks را هنگامی که آن ویژگی آلفا فعال است، اصلاح می‌کند. |
| Agents `beta.22` | ارزیابی را به `azd ai eval` منتقل می‌کند، بهینه‌سازی را به API GA v1 تغییر می‌دهد، `toolboxes` کثیر را الزامی می‌کند و ثبت‌نام‌های managed-harness، voice، و پیش‌نمایش بلندمدت را جدا می‌کند. انتخاب مدل خاص محیط و احراز هویت جعبه‌ابزار را اصلاح می‌کند. |
| Agents `beta.23` | `init --harness` را آشکار می‌کند؛ خروجی پاسخ A2A 0.3، مسیرها/ماژول‌های نامعتبر prompt-agent در لایه‌های زیرساخت، تشخیص تایم‌اوت فعال‌سازی و هشدارهای نگهداری RBAC توسعه‌دهنده را اصلاح می‌کند. |
| Evaluations `beta.2` | پیکربندی ارزیابی camelCase را الزامی می‌کند، نویسندگی مکالمه استاتیک/شبیه‌سازی‌شده و منابع فایل محلی صریح را اضافه می‌کند، و مدیریت هویت/نسخه داده‌ها، شمارش گیت کیفیت، و تشخیص اجرای ناموفق را اصلاح می‌کند. |

تایم‌اوت فعال‌سازی عامل به معنای شکست استقرار **نیست**: نسخه و وضعیت تلاش شده را قبل از تلاش مجدد بررسی کنید. هشدارهای RBAC توسعه‌دهنده حتی زمانی که فراهم‌آوری موفق است ممکن است باقی بماند؛ قبل از فراخوانی به عنوان آن توسعه‌دهنده، دسترسی گمشده را رفع کنید.

ردیف‌های بتا بالا اصلاحات قبلی و مرزهای مهاجرت را توصیف می‌کنند، نه الزام به قفل کردن پروژه‌های جدید به آن نسخه‌ها.

منابع: [اعلامیه GA فاندری](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)، [انتشارهای AZD](https://github.com/Azure/azure-dev/releases)، [انتشار agents beta.23](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23)، [مهاجرت agents beta.22](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)، و [انتشار evaluations beta.2](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**افزونه‌های بسته‌بندی شده `skills` و `connections` چیستند؟**

این‌ها با بسته اصلی نصب می‌شوند اما اهداف متفاوتی دارند:

- **`azure.ai.skills`** — یک **مهارت** دستورالعمل‌های رفتاری قابل استفاده مجدد برای عوامل را بسته‌بندی می‌کند. دستورالعمل‌های بررسی شده را بین عوامل به اشتراک بگذارید به جای کپی کردن آن‌ها. یک مهارت خود ابزار را پیاده‌سازی نمی‌کند یا دسترسی به داده‌ها را نمی‌دهد؛ برای اجرای ابزار از جعبه‌ابزار‌ها و کد برنامه استفاده کنید.
- **`azure.ai.connections`** — یک **اتصال** پیوند مدیریت‌شده‌ای است از پروژه Foundry شما به منابع خارجی که عامل‌های شما به آن نیاز دارند—یک منبع داده (مانند Azure AI Search)، یک نقطه انتهایی ابزار، یا سرویس دیگری. اتصالات مرکزی می‌کنند *کجا* و *چگونه* عامل‌ها به داده‌ها دسترسی دارند، بنابراین مدارک و نقاط انتهایی در یک مکان مدیریت شده قرار دارند به جای پراکنده بودن در کد.

نیازی نیست هر قابلیت بسته‌بندی‌شده را برای استقرار اولین عامل خود پیکربندی کنید. وقتی عامل‌ها دستورالعمل‌های رفتاری را به اشتراک می‌گذارند به سراغ مهارت‌ها بروید و وقتی منابع خارجی را به اشتراک می‌گذارند به سراغ اتصالات.

### راه‌اندازی پروژه‌های عامل با `azd ai agent init`

دستور `azd ai agent init` پروژه‌ای از نوع Microsoft Foundry agent را ایجاد می‌کند. برای مشاهده یک مثال قابل اجرا از استقرار کد با Python 3.13+ و uv فعلی، آموزش [GA hosted-agent walkthrough](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) را دنبال کنید. دستورات زیر به جای آن، نحوه پذیرش **قالب پروژه فعلی خودتان** را با استفاده از `azure.yaml` نشان می‌دهند؛ قالب محلی نام‌گذاری شده توسط این دوره ارائه نمی‌شود:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**کلیدهای مهم:**

| کلید | توضیحات |
|------|-------------|
| `-t, --template` | مسیر یا URI GitHub پشتیبانی‌شده به یک سند پروژه `azure.yaml` |
| `-p, --project-id` | شناسه پروژه Microsoft Foundry موجود برای محیط azd شما |
| `-s, --src` | مسیر منبع برای ایجنت‌های تولید شده، یا مسیر هدف هنگام پذیرش یک پروژه |
| `--deploy-mode code` | آپلود منبع برای ساخت دوردست Foundry به جای ساخت یک کانتینر محلی |
| `--model-deployment` | استفاده مجدد از استقرار مدل موجود با نام در طی مقداردهی اولیه |
| `--kind` | مقداردهی اولیه یک ایجنت `hosted`، `prompt`، یا پیش‌نمایش `prompt-voice` |
| `--harness` | چارچوب اجرای اختیاری برای `--kind prompt`؛ نیازمند فعال‌سازی پیش‌نمایش آن است |
| `-e, --environment` | محیط azd مورد استفاده |

`--manifest`/`-m` یک نام مستعار منسوخ برای `--template`/`-t` است؛ تغییر نام کلید، یک مانیفست قدیمی را به سند پروژه فعلی تبدیل نمی‌کند. `--host containerapp` کلید فعلی برای init ایجنت نیست. برای یک برنامه معمولی Container Apps، از `azd init --template` به همراه قالبی که `host: containerapp` را اعلام کرده استفاده کنید.

برای پروژه‌ای که دقیقاً یک سرویس `azure.ai.project` دارد، دستور `azd ai agent add support-agent --file ./agents/support-agent.yaml` تعریف مستقیم ایجنت را اضافه یا به‌روزرسانی می‌کند بدون راه‌اندازی یا استقرار. دستورات زمان اجرا مانیفست‌های ضمنی قدیمی `agent.yaml`/AgentManifest و تعریف‌های تو در تو سرویس `config:` را رد می‌کنند؛ آن‌ها را به یک سرویس `azure.ai.agent` فعلی منتقل کنید. وقتی init یک مرحله بعدی `cd` را چاپ می‌کند، قبل از `azd up` آن را اجرا کنید: init دایرکتوری شل شما را تغییر نمی‌دهد.

**نکته تولید**: از `--project-id` استفاده کنید تا مستقیماً به پروژه Foundry موجود متصل شوید و از ابتدا کد ایجنت و منابع فضای ابری شما پیوند شده بمانند.

#### ویژگی‌های پیش‌نمایش اختیاری

چارچوب مدیریت‌شده، صدا، و فراخوانی طولانی به طور پیش‌فرض به طور مستقل غیرفعال هستند. فقط سویچی که برای ویژگی مورد نیازتان لازم است را در **محیط فرآیند شل/CI** تنظیم کنید، نه با استفاده از `azd env set`:

| ویژگی | متغیر محیط فرآیند |
|---------|------------------------------|
| چارچوب مدیریت‌شده (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| صدا (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| فراخوانی طولانی | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

برای مثال، قبل از اجرای دستور مربوطه از `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` در Bash یا `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` در PowerShell استفاده کنید. یک سویچ، دیگری را فعال نمی‌کند. برای مشاهده تمام سویچ‌های پیش‌نمایش و محدودیت‌ها به [README ایجنت‌های منتشر شده](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) مراجعه کنید.

### مدیریت چرخه عمر ایجنت

افزونه‌ی `azure.ai.agents` بسته، از آزمایش محلی و عملیات عامل مستقر شده پشتیبانی می‌کند. برای اندازه‌گیری کیفیت، `azure.ai.evaluations` را به‌طور جداگانه نصب کنید:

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

**نگاهی اجمالی به چرخه عمر:**

| مرحله | فرمان | استفاده در تولید |
|-------|---------|----------------|
| آزمایش محلی | `azd ai agent run`، سپس `azd ai agent invoke --local "Test prompt"` | بررسی درخواست‌ها و پاسخ‌ها پیش از استقرار؛ تماس‌های مدل Azure همچنان هزینه دارند |
| استقرار | `azd deploy` | در حالت کد، سورس آپلود شده را به صورت راه دور در Foundry بسازید |
| آزمایش | `azd ai agent invoke` | اعتبارسنجی پاسخ‌ها و اندازه‌گیری تأخیر پیش از انتشار |
| عیب‌یابی | `azd ai agent doctor`، `azd ai agent monitor --follow` | بررسی تنظیمات/مجوزها و مشاهده لاگ‌های عامل جریان داده |
| بررسی | `azd ai agent endpoint show` | بازبینی احراز هویت/پیکربندی نقطه‌پایانی؛ شناسایی زودهنگام تغییرات شکسته‌کننده |
| اندازه‌گیری | `azd ai eval init`، `generate`، `run start` | تعریف، استقرار و اجرای ارزیابی‌های قابل تکرار |
| بهبود | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | استفاده مجدد از یک ارزیابی سازگار برای بهینه‌سازی عامل |
| بازیابی | `azd ai agent code download` | بازیابی سورس دقیق مستقر شده برای حسابرسی/بازگشت به عقب |
| بازنشستگی | `azd ai agent delete --force` | پاک‌سازی کامل یک عامل و نسخه‌های آن |

> برای بررسی دستورات در نسخه نصب شده خود، `azd ai agent --help` را اجرا کنید. بسته منتشر شده در وضعیت GA است؛ قابلیت‌های پیش‌نمایش مستقل هنوز به صورت اختیاری هستند. قبل از پاک‌سازی، حذف عامل را از حذف پروژه تفکیک کنید: `azd down` گروه منابع پروژه تازه ایجاد شده را حذف می‌کند، اما منابع پروژه استفاده شده را بر جا می‌گذارد. راهنمای [پاک‌سازی](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) را دنبال کنید.

`endpoint show` از عوامل میزبان، پرامپت، و صوتی پشتیبانی می‌کند، اما به‌روزرسانی نقطه‌پایانی فقط برای میزبانی شده‌هاست؛ عوامل گردش کار پشتیبانی نمی‌شوند. دانلود کد و نمونه بازنشستگی عامل میزبانی شده که بالاتر آمد، عملیات عمومی برای همه گونه‌های عامل نیست.

#### مهاجرت ارزیابی و بررسی کیفیت

از عوامل **1.0.0-beta.22 (2026-10-23)** به بعد، دستورات قدیمی `azd ai agent eval` راهنمایی برای مهاجرت ارائه می‌کنند به جای جریان کار ارزیابی قبلی. نمونه‌های قدیمی `eval generate --dataset ...` را کپی نکنید: ارزیابی اکنون زیر **`azd ai eval`** زندگی می‌کند.

در یک پروژه عامل مقداردهی اولیه شده، با `azd auth login` تأیید هویت کنید، محیط/پروژه فاندری انتخاب‌شده را تأیید کنید و `azure.ai.evaluations` را نصب کنید. برای امتیاز‌دهی مبتنی بر مدل، استقرار مدل قاضی لازم است؛ تولید و شبیه‌سازی گفتگو ممکن است نیاز به انتخاب مدل‌های خاص خود داشته باشد و هزینه‌های اضافی به دنبال داشته باشد.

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

برای مثال اعلان GA، در هنگام تولید، گزینه‌های **Dataset and evaluator** و **Turn** را انتخاب کنید، سپس آن دارایی‌های مورد بررسی قرار گرفته و یک مدل قضاوت در زمان مقداردهی اولیه انتخاب کنید. به جای فرض اینکه دارایی‌های تولید شده قبلاً ثبت شده‌اند، مراحل چاپ شده بعدی را دنبال کنید. همچنین می‌توانید بدون تولید داده جدید، مقداردهی اولیه را بر اساس یک مجموعه داده/معیار بررسی شده موجود انجام دهید. پیکربندی ارزیابی معمولاً در `evals/azure.eval.yaml` قرار دارد که توسط سرویس `azure.ai.eval` در `azure.yaml` ارجاع داده می‌شود. کلیدها به صورت **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`) هستند؛ کلیدهای پیکربندی قدیمی snake_case رد می‌شوند. مسیرها در داخل یک پیکربندی ارجاع شده نسبت به همان فایل حل می‌شوند، نه ریشه مخزن.

برای ارزیابی مکالمات، **static** را انتخاب کنید تا رونوشت‌های کامل شده را بدون فراخوانی عامل امتیازدهی کنید، یا **simulation** را برای تولید مکالمات از دانه‌های سناریو انتخاب کنید. شبیه‌سازی به یک هدف عامل، یک مدل شبیه‌ساز، و انتخاب جداگانه مدل داور نیاز دارد. برای فرمان‌های بدون نظارت، ورودی‌های فهرست شده در `azd ai eval init --help` و `azd ai eval generate --help` را فراهم کنید؛ فرض نکنید مدل تولید همچنین داور یا شبیه‌ساز است.

برای CI، یک سیاست کیفیت صریح با استفاده از `azd ai eval run start --help` (`--fail-on`) پیکربندی کنید و خروجی میزبان غیر صفر را به عنوان شکست در نظر بگیرید. یک اجرای کامل به طور خودکار گذر کیفیت نیست. ردیف‌های ناموفق/خطادار و تشخیص‌ها را بازبینی کنید؛ شمارش نتایج ناقص یا ناسازگار نشانه موفقیت نیست. مجموعه داده‌های ثبت شده هویت/نسخه سرویس خود را حفظ می‌کنند؛ `--max-samples` نمی‌تواند یک زیرمجموعه از مجموعه داده ثبت شده بسازد. مجموعه داده کوچکتر را عمداً منتشر کنید، یا از منبع فایل محلی پشتیبانی شده استفاده کنید.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

دروازه نرخ موفقیت از موارد آزمایش گذشته تقسیم بر کل موارد آزمایش استفاده می‌کند؛ ردیف‌های شکست‌خورده، خطادار، ردشده و به طور کلی نگذشته علیه آن محسوب می‌شوند. دروازه را با `--no-wait` که قبل از تعیین نتیجه بازمی‌گردد ترکیب نکنید.

#### مهاجرت پیکربندی بهینه‌سازی

بهینه‌سازی اکنون از API نسخه 1 GA استفاده می‌کند. برای استفاده مجدد از ارزیابی سازگار **سطح نوبت، پشتیبانی شده توسط دیتاست** از جریان کاری جدید:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` یک ارزیابی را انتخاب می‌کند؛ `--eval-config` فایل پیکربندی آن (شامل تعاریف مبتنی بر فایل) را انتخاب می‌کند. در عوض `--config` یک **درخواست API بهینه‌سازی مستقل** به صورت YAML یا JSON می‌گیرد. عامل قدیمی `eval.yaml` یا عامل جدید `azure.eval.yaml` را به `--config` منتقل نکنید و `--config` را با `--eval`/`--eval-config` ترکیب نکنید. ارزیابی‌های مکالمه‌ای، پشتیبانی شده توسط تراس، یا شبیه‌سازی با راه میانبر بهینه‌سازی مبتنی بر دیتاست قابل تعویض نیستند؛ برای این سناریوها از فرمت درخواست بهینه‌سازی پشتیبانی‌شده استفاده کنید. قبل از به‌کارگیری یا استقرار آن‌ها را بازبینی کنید.

گزینه‌های دقیق را در [مراجعه ارزیابی برای نسخه بازبینی شده](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) و [کد فرمان بهینه‌سازی برای نسخه بازبینی شده](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ببینید.

#### پیش‌نمایش استقرار عامل میزبانی فقط‌خواندنی

برای یک محیط موجود متصل به Foundry با سرویس تجمیعی `azure.ai.agent` از `kind: hosted`، پیکربندی پشتیبانی‌شده را قبل از استقرار مقایسه کنید:

```bash
azd deploy <service-name> --preview --no-prompt
```

این پیش‌نمایش عامل را مستقر نمی‌کند. این یک تفاوت کامل زیرساخت/امنیتی نیست: نمایندگان اعلان/صدا/جریان‌های کاری، چیدمان‌های پیکربندی قدیمی و برخی تنظیمات میزبانی‌شده خارج از دامنه آن هستند. یک نتیجه `unknown` به معنای تأیید برای استقرار نیست. هیچ دستور مستقل `azd ai agent deploy` یا عامل `--dry-run` وجود ندارد؛ از جریان کاری اصلی استقرار استفاده کنید.

### پروتکل زمینه مدل (MCP) با `azd mcp`

AZD شامل پشتیبانی سرور MCP داخلی (آلفا) است که به عوامل و ابزارهای هوش مصنوعی اجازه می‌دهد از طریق یک پروتکل استاندارد با منابع Azure شما تعامل داشته باشند:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

سرور MCP زمینه پروژه azd شما - محیط‌ها، خدمات و منابع Azure - را به ابزارهای توسعه مبتنی بر هوش مصنوعی ارائه می‌دهد. این امکان را فراهم می‌کند:

- **استقرار با کمک هوش مصنوعی**: اجازه دهید عوامل کدنویسی وضعیت پروژه شما را پرس‌وجو کنند و استقرارها را فعال کنند
- **کشف منابع**: ابزارهای هوش مصنوعی می‌توانند منابع Azure مورد استفاده پروژه شما را کشف کنند
- **مدیریت محیط**: عوامل می‌توانند بین محیط‌های توسعه/آزمایشی/تولید جابجا شوند

### تولید زیرساخت با `azd infra generate`

برای بارهای کاری هوش مصنوعی تولیدی، می‌توانید زیرساخت به عنوان کد را تولید و سفارشی کنید به جای اینکه به تأمین خودکار وابسته باشید:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

پشتیبانی به پروژه/میزبان و ارائه‌دهندگان نصب‌شده بستگی دارد؛ این دستور مهندسی معکوس کلی برای منابع Azure دلخواه یا وعده تولید هر دو بایسک و Terraform نیست. `azd infra generate --help` را اجرا کرده و فرمت تولیدشده را بررسی کنید. در صورت پشتیبانی، نوشتن IaC به دیسک به شما اجازه می‌دهد:
- زیرساخت را قبل از استقرار بررسی و ممیزی کنید
- سیاست‌های امنیتی سفارشی (قوانین شبکه، نقاط انتهایی خصوصی) اضافه کنید
- با فرآیندهای بررسی IaC موجود ادغام شوید
- تغییرات زیرساخت را جدا از کد برنامه نسخه‌بندی کنید

### قلاب‌های چرخه عمر تولید

قلاب‌های AZD به شما اجازه می‌دهند منطق سفارشی را در هر مرحله از چرخه عمر استقرار تزریق کنید—ضروری برای جریان‌های کاری هوش مصنوعی تولیدی:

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

**قلاب‌های پیشنهادی تولیدی برای بارهای کاری هوش مصنوعی:**

| قلاب | مورد استفاده |
|------|----------|
| `preprovision` | اعتبارسنجی سهمیه‌های اشتراک برای ظرفیت مدل هوش مصنوعی |
| `postprovision` | تأیید اتصال خصوصی و خروجی‌های منبع مورد نیاز |
| `predeploy` | اجرای تست‌های ایمنی هوش مصنوعی، اعتبارسنجی قالب‌های اعلان |
| `postdeploy` | تست سریع پاسخ‌های عامل، تأیید اتصال مدل |

### پیکربندی خط لوله CI/CD

ابتدا پروژه را به صورت محلی اعتبارسنجی کرده و یک `azd up` موفق کامل کنید. سپس از `azd pipeline config` برای اتصال آن به GitHub Actions یا Azure Pipelines با احراز هویت ایمن Azure استفاده کنید:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

این دستور:
- هویت خط لوله را ایجاد یا پیکربندی می‌کند؛ حوزه/مجوزهای نقش تولیدشده آن را مرور کنید به جای اینکه کمترین امتیاز را فرض کنید
- اعتبارنامه‌های فدرال را پیکربندی می‌کند (هیچ راز ذخیره‌شده‌ای وجود ندارد)
- فایل تعریف خط لوله شما را تولید یا به‌روزرسانی می‌کند
- متغیرهای محیطی مورد نیاز را در سیستم CI/CD شما تنظیم می‌کند

#### مرحله به مرحله: اولین خط لوله GitHub Actions شما

در اینجا راهنمای کامل از یک پروژه azd کاری تا استقرارهای خودکار در هر push آمده است.

**1. مطمئن شوید پروژه شما روی GitHub است**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. اجرای پیکربندی خط لوله**

```bash
azd pipeline config --provider github
```

azd به صورت تعاملی:
- می‌پرسد کدام اشتراک Azure و محیط هدف است
- یک **ثبت برنامه + اصلی سرویس** Entra برای خط لوله ایجاد می‌کند
- تنظیم **اعتبارسنجی فدرال (OIDC)** — به‌طوری‌که گیت‌هاب با توکن‌های کوتاه‌مدت به آژور احراز هویت کند و **هیچ راز یا رمز عبوری ذخیره نشود**
- متغیرهای **لازم** را به مخزن GitHub خود push کنید (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. درک گردش کار تولید شده**

برای یک قالب پشتیبانی‌شده، `.github/workflows/azure-dev.yml` را پیکربندی/بازبینی کنید. مثال Foundry زیر چک‌اوت، ورود OIDC و تنظیمات محیط هدف را حفظ می‌کند و بسته GA به علاوه ارزیابی‌ها را روی رانر نصب می‌کند. ابزارهای زنجیره‌ای برنامه و نیازهای ارائه‌دهنده زیرساخت خود را اضافه کنید؛ برای Terraform، تنظیمات تولیدشده، وضعیت راه دور و مراحل احراز هویت آن را حفظ کنید. نسخه بازبینی شده AZD را در یا بالاتر از 1.37.0 انتخاب و ثابت کنید؛ این نمونه حداقل نسخه اعلام‌شده را استفاده می‌کند.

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

مرحله ارزیابی نیازمند یک `evals/azure.eval.yaml` کامیت شده، مرجع سرویس آن در `azure.yaml`، دارایی‌های تست غیرمحرمانه بازبینی‌شده و دسترسی خط لوله به مجموعه داده‌ها، ارزیاب‌ها و استقرار مدل‌های ارجاع شده است. قبل از فعال کردن این مرحله، ارزیابی `quality` را پیکربندی کنید؛ اگر پروژه شما از آن استفاده نمی‌کند، هم مرحله و هم نصب ارزیابی‌ها را حذف کنید. فقط اجرای کامل به تنهایی دروازه کیفیت نیست: این نمونه حداقل نیازمند عبور ۹۰٪ از تمام موارد است.

برای هر مرحله، از یک محیط AZD جداگانه و تأییدهای مناسب استفاده کنید. گروه همزمانی تنها این گردش کار را سریالی می‌کند، نه ابزارها یا مخازن دیگر که همان عامل را به‌روزرسانی می‌کنند. مجوزهای منابع لازم و Foundry را به شناسه خط لوله بدهید و هر گونه اعتبارنامه زمان اجرا را در اسرار ذخیره کنید، نه در پیکربندی کامیت‌شده. برای الزامات خاص ارائه‌دهنده، به [راهنمای کامل CI/CD فاوندری](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) مراجعه کنید.

**4. تأیید کنید که کار می‌کند**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

در تب **Actions** در مخزن GitHub خود را باز کنید و اجرای گردش کار را به‌طور خودکار در `azd provision` و `azd deploy` ببینید.

> **چرا اعتبارنامه‌های فدرال اهمیت دارند:** خطوط لوله قدیمی‌تر یک راز مشتری را در GitHub ذخیره می‌کردند. اعتبارنامه‌های فدرال OIDC آن راز را کاملاً حذف می‌کنند—GitHub در زمان اجرا یک توکن کوتاه‌مدت درخواست می‌کند که هم امن‌تر است و هم لازم نیست چرخش یا لو رفتن داشته باشد. این تنظیم پیش‌فرض `azd pipeline config` است.

> **رمزها در مقابل متغیرها:** شناسه‌های غیرحساس (`AZURE_CLIENT_ID` و غیره) در **متغیرهای** مخزن قرار می‌گیرند. اگر به‌طور واقعی برنامه شما هنگام ساخت به یک رمز نیاز دارد، آن را به عنوان یک **رمز** در GitHub اضافه کنید و با `${{ secrets.NAME }}` به آن ارجاع دهید—اما اولویت را به Key Vault + شناسه مدیریت‌شده در زمان اجرا بدهید (ببینید [فصل ۳](../chapter-03-configuration/authsecurity.md)).

**گردش کار تولید با پیکربندی خط لوله:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### گام به گام: خطوط لوله Azure DevOps

ترجیح می‌دهید از Azure DevOps به جای GitHub Actions استفاده کنید؟ azd به طور بومی از طریق ارائه‌دهنده `azdo` از آن پشتیبانی می‌کند. روند تقریباً یکسان است — azd فایل خط لوله را تولید می‌کند، اتصال سرویس می‌سازد و احراز هویت را تنظیم می‌کند.

**1. اطمینان حاصل کنید که یک پروژه Azure DevOps دارید**

شما به یک سازمان و یک پروژه در `https://dev.azure.com/<your-org>` نیاز دارید. یک توکن دسترسی شخصی (PAT) با مجوزهای **Build (خواندن و اجرا)**، **Code (خواندن و نوشتن)** و **Service Connections (خواندن، پرس‌وجو و مدیریت)** ایجاد کنید—azd از شما برای آن درخواست خواهد کرد.

**۲. تنظیم خط لوله**

```bash
azd pipeline config --provider azdo
```

azd موارد زیر را انجام خواهد داد:
- درخواست سازمان و پروژه Azure DevOps شما
- ایجاد (یا استفاده مجدد از) یک **ارتباط سرویس** به Azure با استفاده از یک سرویس پرینسیپل
- پیکربندی **فدراسیون هویت بار کاری (OIDC)** به طوری که هیچ کلید مخفی مشتری ذخیره نشود
- پیکربندی تعریف خط لوله (معمولاً `.azdo/pipelines/azure-dev.yml`) از قالب خط لوله پروژه

**۳. مرور خط لوله تولید شده**

از خط لوله تولید شده پروژه، شامل **ارتباط سرویس Azure و مراحل احراز هویت AZD** استفاده کنید. راهنمای رسمی [راه‌اندازی Azure Pipelines](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) قطعه نصب زیر را نشان می‌دهد؛ این فقط **برای نصب است**، نه یک گردش کاری اجرا شده با احراز هویت:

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

اگر این وظیفه در سازمان شما در دسترس نیست، افزودنی AZD Azure DevOps را نصب کنید. برای کارهای Foundry، نسخه AZD 1.37.0+ را تأیید و `microsoft.foundry` را روی رانر نصب کنید، به علاوه `azure.ai.evaluations` وقتی ارزیابی‌ها لازم است. مراحل شِل خالص `azd provision`/`azd deploy` را بدون احراز هویت کپی نکنید: داشتن یک ارتباط سرویس پیکربندی شده به طور خودکار همه فرآیندها را وارد AZD نمی‌کند. از ورود OIDC قالب تولید شده و زمینه مجاز وظیفه پیروی کنید و محیط/اشتراک/مکان انتخاب شده را تأمین نمایید.

**۴. متغیرها از کجا می‌آیند**

azd مقادیر محیط (`AZURE_ENV_NAME`، `AZURE_LOCATION`، `AZURE_SUBSCRIPTION_ID`) را به صورت یک **گروه متغیر** در Azure DevOps ذخیره می‌کند تا خط لوله بتواند آن‌ها را بخواند. می‌توانید آن‌ها را زیر **Pipelines → Library** مشاهده و ویرایش کنید.

> **همان مزیت OIDC مثل GitHub:** ارائه‌دهنده `azdo` به طور پیش‌فرض فدراسیون هویت بار کاری را پیکربندی می‌کند، بنابراین هیچ کلید مخفی مشتری در ارتباط سرویس ذخیره نمی‌شود—Azure DevOps در زمان اجرا یک توکن کوتاه‌مدت مبادله می‌کند. تنها اگر سازمان شما هنوز نمی‌تواند از OIDC استفاده کند، `--auth-type client-credentials` را ارسال کنید.

**۵. اجرا کنید**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

به **Pipelines** در Azure DevOps بروید تا `azd provision` و `azd deploy` را در حال اجرا مشاهده کنید.

### افزودن مؤلفه‌ها با `azd add`

به صورت تدریجی خدمات Azure را به پروژه موجود اضافه کنید:

```bash
# Add a new service component interactively
azd add
```

این موضوع به ویژه برای گسترش برنامه‌های هوش مصنوعی تولیدی مفید است—مثلاً افزودن یک سرویس جستجوی برداری، یک نقطه انتهایی عامل جدید، یا یک مؤلفه نظارتی به استقرار موجود.

## منابع اضافی

- **چارچوب Azure Well-Architected**: [راهنمای بار کاری AI](https://learn.microsoft.com/azure/well-architected/ai/)
- **مستندات Microsoft Foundry**: [مستندات رسمی](https://learn.microsoft.com/azure/ai-studio/)
- **قالب‌های جامعه**: [نمونه‌های Azure](https://github.com/Azure-Samples)
- **جامعه Discord**: [کانال #Azure](https://discord.gg/microsoft-azure)
- **مهارت‌های عامل برای آزور**: [microsoft/github-copilot-for-azure on skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - مهارت‌های عامل قابل استفاده مجدد برای آزور AI، فاندری، استقرار، بهینه‌سازی هزینه و تشخیص. در ویرایشگر خود نصب کنید:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**ناوبری فصل:**
- **📚 صفحه اصلی دوره**: [AZD For Beginners](../../README.md)
- **📖 فصل جاری**: فصل ۸ - الگوهای تولید و سازمانی
- **⬅️ فصل قبلی**: [فصل ۷: رفع اشکال](../chapter-07-troubleshooting/debugging.md)
- **⬅️ همچنین مرتبط**: [آزمایشگاه کارگاه هوش مصنوعی](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 دوره کامل شده**: [AZD برای مبتدیان](../../README.md)

**به یاد داشته باشید**: بارهای کاری هوش مصنوعی در محیط تولید نیازمند برنامه‌ریزی دقیق، نظارت و بهینه‌سازی مداوم هستند. با این الگوها شروع کنید و آن‌ها را متناسب با نیازهای خاص خود تطبیق دهید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->