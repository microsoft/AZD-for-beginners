# AZD کے ساتھ پروڈکشن AI ورک لوڈز کے بہترین طریقے

**بابوں کی فہرست:**
- **📚 کورس کا صفحۂ آغاز**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 8 - پروڈکشن اور انٹرپرائز پیٹرنز
- **⬅️ پچھلا باب**: [باب 7: مسائل کا ازالہ](../chapter-07-troubleshooting/debugging.md)
- **⬅️ متعلقہ بھی**: [AI ورکشاپ لیب](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 کورس مکمل**: [ابتدائی افراد کے لیے AZD](../../README.md)

## جائزہ

یہ گائیڈ Azure Developer CLI کے ذریعے پروڈکشن AI ڈیزائن پیٹرنز کی وضاحت کرتی ہے (AZD)۔ یہ ڈیزائن کا حوالہ ہے، قابلِ تعیناتی ایپلیکیشن یا پروڈکشن سرٹیفکیشن نہیں۔

**مثال کی حدود:** جب تک واضح طور پر مکمل نہ بتایا گیا ہو، Bicep کے ٹکڑوں میں یہ فرض کیا گیا ہے کہ پیرامیٹرز اور حوالہ شدہ وسائل ایک پیرنٹ ٹیمپلیٹ سے فراہم کیے جائیں گے۔ ان میں ہوسٹ امیجز/پلانز، شناختیں، رول اسائنمنٹس، DNS، آؤٹ پٹس، اور دیگر ضروری انضمام شامل نہیں۔ YAML سروس پاتھز اور ہُک/ٹیسٹ اسکرپٹس محض مثالیں ہیں، جنہیں **اپنی ایپلیکیشن**; میں بنانا ہوگا۔ یہ اس کورس میں فراہم نہیں کی گئیں۔ کام کرنے والے AZD نمونے کو بنیاد بنائیں، مکمل انفراسٹرکچر کمپائل کریں، اور پروڈکشن سے پہلے اسے الگ تھلگ ماحول میں آزمائیں۔

## حل کیے جانے والے اہم چیلنجز

پروڈکشن کے عام خدشات میں متعدد سروسز کی تعیناتی، شناخت اور رازوں کا انتظام، اسکیلنگ، لاگت پر قابو، اور نگرانی شامل ہیں۔ یہاں ان کے پھیلاؤ سے متعلق کوئی پیمائشی دعویٰ نہیں کیا گیا۔

## پروڈکشن AI کے لیے آرکیٹیکچر پیٹرنز

### پیٹرن 1: مائیکروسروسز AI آرکیٹیکچر

**استعمال کب کریں**: متعدد صلاحیتوں والی پیچیدہ AI ایپلیکیشنز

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

**AZD کا نفاذ**:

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

### پیٹرن 2: ایونٹ پر مبنی AI پروسیسنگ

**استعمال کب کریں**: بیچ پروسیسنگ، دستاویز کا تجزیہ، غیر ہم وقتی ورک فلو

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

یہ صرف نام کی جگہوں کے ٹکڑے بناتا ہے، ہَبز، قطاریں، سبسکرپشنز یا Function ٹرگرز نہیں۔ قابلِ عمل Function کے لیے ہوسٹنگ پلان، رن ٹائم/اسٹوریج کی ترتیب، منسلک شناخت، RBAC، اور نیٹ ورک تک رسائی بھی درکار ہیں۔ Key Vault کے حوالے کو راز پڑھنے کی اجازت درکار ہے؛ خود اینڈپوائنٹ URL کوئی سند نہیں ہے۔

## AI ایجنٹ کی صحت کو سمجھنا

جب روایتی ویب ایپ خراب ہوتی ہے تو علامات جانی پہچانی ہوتی ہیں: صفحہ لوڈ نہیں ہوتا، API خرابی واپس کرتی ہے، یا تعیناتی ناکام ہو جاتی ہے۔ AI سے چلنے والی ایپلیکیشنز میں بھی یہ سب مسائل ہو سکتے ہیں—لیکن وہ زیادہ باریک طریقے سے بھی غلط کام کر سکتی ہیں، جس سے واضح خرابی کے پیغامات سامنے نہیں آتے۔

یہ حصہ AI ورک لوڈز کی نگرانی کے لیے ذہنی خاکہ بنانے میں مدد دیتا ہے، تاکہ جب چیزیں درست نہ لگیں تو آپ جان سکیں کہ کہاں دیکھنا ہے۔

### ایجنٹ کی صحت روایتی ایپ کی صحت سے کیسے مختلف ہے

روایتی ایپس میں بھی درستگی کی باریک خامیاں ہو سکتی ہیں۔ AI ایجنٹ معمول کی دستیابی اور درستگی کے خدشات کے ساتھ جواب کے معیار میں غیر متعین تغیر بھی شامل کرتا ہے۔ ایجنٹ کی صحت کو دو تہوں میں دیکھیں:

| تہہ | کیا دیکھنا ہے | کہاں دیکھنا ہے |
|-------|--------------|---------------|
| **انفراسٹرکچر کی صحت** | کیا سروس چل رہی ہے؟ کیا وسائل فراہم کیے گئے ہیں؟ کیا اینڈپوائنٹس قابلِ رسائی ہیں؟ | `azd monitor`, Azure Portal میں وسائل کی صحت، کنٹینر/ایپ کے لاگز |
| **رویے کی صحت** | کیا ایجنٹ درست جواب دے رہا ہے؟ کیا جوابات بروقت ہیں؟ کیا ماڈل کو درست طریقے سے کال کیا جا رہا ہے؟ | Application Insights ٹریسز، ماڈل کال کی تاخیر کے میٹرکس، جواب کے معیار کے لاگز |

انفراسٹرکچر کی صحت مانوس ہے—یہ کسی بھی azd ایپ جیسی ہے۔ رویے کی صحت وہ نئی تہہ ہے جو AI ورک لوڈز متعارف کراتے ہیں۔

### جب AI ایپس توقع کے مطابق کام نہ کریں تو کہاں دیکھیں

اگر آپ کی AI ایپلیکیشن متوقع نتائج نہیں دے رہی، تو یہ ایک تصوری جانچ فہرست ہے:

1. **بنیادی چیزوں سے شروع کریں.** کیا ایپ چل رہی ہے؟ کیا اسے اپنے انحصار کردہ وسائل تک رسائی حاصل ہے؟ `azd monitor` اور وسائل کی صحت اسی طرح دیکھیں جیسے کسی بھی ایپ کے لیے دیکھتے ہیں۔
2. **ماڈل کنکشن چیک کریں.** کیا آپ کی ایپلیکیشن کامیابی سے AI ماڈل کو کال کر رہی ہے؟ ناکام یا وقت ختم ہونے والی ماڈل کالز، AI ایپ کے مسائل کی سب سے عام وجہ ہیں اور آپ کے ایپلیکیشن لاگز میں دکھائی دیں گی۔
3. **ان پٹ اور گراؤنڈنگ کا محفوظ طریقے سے جائزہ لیں.** غلط جوابات کی وجہ بازیافت، ہدایات، ماڈل کی حدود، یا ٹول کا اجرا ہو سکتا ہے۔ رسائی کے کنٹرول اور حذفِ شناخت کے ساتھ تشخیصی ڈیٹا استعمال کریں؛ پروڈکشن میں بلاامتیاز پرامپٹ/اور جواب کے لاگنگ کو فعال نہ کریں۔
4. **جواب کی تاخیر کا جائزہ لیں.** AI ماڈل کالز عام API کالز سے زیادہ سست ہوتی ہیں۔ اگر آپ کی ایپ سست محسوس ہو تو دیکھیں کہ ماڈل کے جوابات کا وقت بڑھا تو نہیں—یہ تھروٹلنگ، گنجائش کی حدود، یا ریجن کی سطح پر بھیڑ کی نشاندہی کر سکتا ہے۔
5. **لاگت کے اشاروں پر نظر رکھیں.** ٹوکن کے استعمال یا API کالز میں غیر متوقع اضافے کسی لوپ، غلط ترتیب والے پرامپٹ، یا حد سے زیادہ دوبارہ کوششوں کی نشاندہی کر سکتے ہیں۔

آپ کو ابھی نگرانی کے ٹولز میں مہارت حاصل کرنے کی ضرورت نہیں۔ اہم بات یہ ہے کہ AI ایپلیکیشنز میں رویے کی نگرانی کے لیے ایک اضافی تہہ ہوتی ہے، اور azd کی اندرونی نگرانی (`azd monitor`) دونوں تہوں کی جانچ شروع کرنے کا موقع دیتی ہے۔

---

## سیکیورٹی کے بہترین طریقے

### 1. زیرو ٹرسٹ سیکیورٹی ماڈل

**نفاذ کی حکمتِ عملی**:
- تصدیق کے بغیر سروس سے سروس تک کوئی رابطہ نہیں
- تمام API کالز میں منظم شناختیں استعمال کریں
- نجی اینڈپوائنٹس کے ذریعے نیٹ ورک کو الگ تھلگ رکھیں
- کم سے کم مراعات پر مبنی رسائی کنٹرول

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

### 2. رازوں کا محفوظ انتظام

**Key Vault انضمام کا پیٹرن**:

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

رن ٹائم شناخت کو مقرر کریں `Key Vault Secrets User` مناسب دائرۂ کار پر اور اسے ہوسٹ کے ساتھ منسلک کریں؛ `enableRbacAuthorization` اکیلا کسی رسائی کی اجازت نہیں دیتا۔ ترجیحاً OpenAI کی منظم شناخت کے ذریعے توثیق استعمال کریں، ساتھ `disableLocalAuth: true`۔ اختیاری کلید کا راز صرف اس اکاؤنٹ کے لیے موزوں ہے جس میں جان بوجھ کر کلید فعال کی گئی ہو، اور راز لکھنے کے لیے فراہم کنندہ کی شناخت کو بھی اجازت درکار ہے۔

### 3. نیٹ ورک سیکیورٹی

**نجی اینڈپوائنٹ کی ترتیب**:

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

نجی اینڈپوائنٹس کے لیے نجی DNS زون گروپس بھی درکار ہیں/VNet لنکس اور ایپلیکیشن VNet انضمام۔ یہ عوامی رسائی کو خودکار طور پر مسدود نہیں کرتے: نجی کنیکٹیویٹی اور تعیناتی کی رسائی کی توثیق کے بعد AI اکاؤنٹ کی عوامی نیٹ ورک رسائی واضح طور پر بند کریں۔

## کارکردگی اور اسکیلنگ

### 1. خودکار اسکیلنگ کی حکمتِ عملیاں

**Container Apps کی خودکار اسکیلنگ**:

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

### 2. کیشنگ کی حکمتِ عملیاں

**AI جوابات کے لیے Redis کیش**:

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

Azure Cache for Redis Basic/Standard/Premium اب [ریٹائرمنٹ کے مرحلے میں ہے](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)۔ نئے ڈیزائنز کے لیے Azure Managed Redis استعمال کریں اور اس کے دستاویزی SKU، شناخت، اور TLS کی ترتیب اپنائیں؛ اس پرانے وسیلے کو نئے پروڈکشن سسٹم میں نقل نہ کریں۔ کنکشن سٹرنگ کی سطر محض ایک غیر فعال پلیس ہولڈر ہے، سند نہیں۔ کیش کیز کو اجازتوں، ماڈل/ہدایات، اور بازیافت کے ورژن کے مطابق الگ رکھیں اور میعاد مقرر کریں؛ صرف سوال پر مبنی مشترکہ کیش دوسرے صارف کا ڈیٹا ظاہر کر سکتا ہے۔

### 3. لوڈ بیلنسنگ اور ٹریفک کا انتظام

**WAF کے ساتھ Application Gateway**:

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

یہ گیٹ وے وسیلے کا نامکمل خاکہ ہے: حقیقی تعیناتی کے لیے گیٹ وے سب نیٹ/IP کی ترتیب، فرنٹ اینڈ IPs اور پورٹس، TLS لسنرز/سرٹیفکیٹس، بیک اینڈ HTTP ترتیبات/پروبز، روٹنگ رولز اور ترجیحات، نیز نظرثانی شدہ WAF پالیسی بھی درکار ہیں۔ TLS ہوسٹ نیم/SNI اور توثیق کا Container App بیک اینڈ سے مطابقت رکھنا ضروری ہے۔

## 💰 لاگت کی اصلاح

### 1. وسائل کا درست حجم مقرر کرنا

**ماحول کے مطابق ترتیبات**:

یہ نام **مثالی کسٹم ٹیمپلیٹ اِن پٹس**, ہیں، خودکار AZD ترتیبات نہیں۔ پہلے ہر ایک کو `infra/main.parameters.json`/Bicep اور ہوسٹ کی ترتیب میں نقشہ بند کریں۔ مثال کے طور پر، RAG نمونہ استعمال کرتا ہے `AZURE_SEARCH_SERVICE_SKU` اور `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`، نیچے دیے گئے عمومی نام نہیں۔ Container Apps کی میموری کو حقیقی وسیلے میں معاونت یافتہ اکائی، مثلاً `1Gi` کے ساتھ مقرر کریں۔ انفراسٹرکچر کی تبدیلیاں ان کے ذریعے نافذ کریں: `azd up` یا `azd provision`; `azd deploy` اکیلا Bicep کی تبدیلیاں نافذ نہیں کرتا۔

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

### 2. لاگت کی نگرانی اور بجٹس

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

مثالی وصول کنندگان تبدیل کریں اور دائرۂ کار کی/اجازتیں چیک کریں۔ بجٹ کے انتباہات میں بلنگ کا تاخیر سے آنے والا ڈیٹا استعمال ہوتا ہے اور یہ اخراجات کی حد نافذ نہیں کرتے۔

### 3. ٹوکن کے استعمال کی اصلاح

**OpenAI کی لاگت کا انتظام**:

یہ صرف یوزر انٹرفیس کے پیش منظر کے لیے حروف پر مبنی ایک تخمینی طریقہ ہے، **نہ کہ** ماڈل کے ٹوکن کی حد کی توثیق کرنے والا۔ پروڈکشن کوڈ میں تعینات ماڈل کے لیے موزوں ٹوکنائزر استعمال کریں اور سسٹم ہدایات، ٹول اسکیما، ہسٹری، اور آؤٹ پٹ بجٹ کو مدِنظر رکھیں۔ حد سے بڑے صارف پیغام کو خاموشی سے مختصر کرنے کے بجائے مسترد کریں۔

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

## نگرانی اور مشاہدہ پذیری

### 1. جامع Application Insights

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

### 2. AI کے لیے مخصوص نگرانی

**AI میٹرکس کے لیے کسٹم ڈیش بورڈز**:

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

یہ JSON ایپلیکیشن کے اندر متعین خاکہ ہے، درآمد کے قابل Azure پورٹل ڈیش بورڈ اسکیما نہیں۔ ٹوکن/کی لاگت سے متعلق کوئریز کے لیے ضروری ہے کہ آپ کی ایپ یہی کسٹم میٹرکس بھیجے؛ یہ AZD سے خود نہیں بنتے۔ ماڈل اینڈپوائنٹ کے اصل/اسپین ناموں کے مطابق ڈھالیں۔

### 3. صحت کی جانچ اور اپ ٹائم کی نگرانی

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

## ڈیزاسٹر ریکوری اور اعلیٰ دستیابی

پچھلا ٹیسٹ فرض کرتا ہے کہ App Service `webApp` اور Application Insights کا وسیلہ پہلے سے موجود ہے۔ معیاری دستیابی ٹیسٹس کے لیے بل لیا جاتا ہے اور قابلِ رسائی اینڈپوائنٹ درکار ہوتا ہے؛ صرف نجی ایپس کے لیے موزوں نجی نگرانی کا ڈیزائن ضروری ہے۔ URL ping ٹیسٹس متروک ہیں؛ استعمال کریں [معیاری دستیابی ٹیسٹس](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. متعدد ریجنز میں تعیناتی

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

ماحولیاتی متغیرات وسائل کے مقامات منتخب نہیں کرتے۔ IaC کے ذریعے الگ الگ علاقائی ہوسٹس فراہم کریں اور ہر سروس کو ان کے ساتھ منسلک کریں `resourceName` یا `azd-service-name` ٹیگز۔ Traffic Manager کی مثال ایک **الگ App Service ٹوپولوجی** (`primaryAppService`/`secondaryAppService`)ہے، Container Apps کی وضاحتوں کے لیے روٹنگ نہیں۔ Container Apps کے لیے موزوں طور پر ترتیب دیا ہوا بیرونی اینڈپوائنٹ درکار ہے/فرنٹ ڈور، TLS/کسٹم ڈومین روٹنگ، اور صحت کے پروبز۔

### 2. ڈیٹا کا بیک اپ اور ریکوری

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

صرف والٹ ہونے سے کسی چیز کا بیک اپ نہیں بنتا۔ ترتیب دیں **ورک لوڈ کے لیے مخصوص، معاونت یافتہ پالیسی اور بیک اپ انسٹنس**, ماخذ کی اجازتیں، برقرار رکھنے کی مدت، اور بحالی کے ٹیسٹس کے ساتھ، اور استعمال کریں [Azure Backup کے معاونت کے میٹرکس](https://learn.microsoft.com/azure/backup/backup-support-matrix)۔ ہوسٹ کیے گئے Azure OpenAI ماڈل ڈیپلائمنٹس کے لیے کوئی عمومی Azure Backup پالیسی نہیں ہے۔ انفراسٹرکچر اور/ماڈل ڈیپلائمنٹ کی تعریفیں سورس کنٹرول میں رکھیں؛ اپ لوڈ کردہ دستاویزات، ایپلیکیشن ڈیٹا، اور فائن ٹیوننگ کے نمونوں کو ہر متعلقہ بیکنگ سروس کی معاونت یافتہ بیک اپ/اور ایکسپورٹ خصوصیات کے ذریعے محفوظ کریں۔ RPO کی تعریف کریں اور آزمائیں/اور RTO کو واضح طور پر متعین کریں۔

## DevOps اور CI/CD انضمام

### 1. GitHub Actions ورک فلو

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

یہ ورک فلو کا **صرف ٹیسٹنگ والا حصہ** ہے اور فرض کرتا ہے کہ آپ نے `requirements.txt`, `tests/`اور دونوں حفاظتی اسکرپٹس بنا لی ہیں۔ توثیق شدہ OIDC فراہم کنندہ کے/ڈیپلائمنٹ جابز، [CI/CD پائپ لائن کی ترتیب،](#cicd-pipeline-configuration)کے ساتھ شامل کریں `needs: test`، ایک قابلِ اعتماد پش/اور دستی ٹرگر، نیز محفوظ GitHub ماحولیات۔ غیر معتبر pull request کے کوڈ کو کلاؤڈ اسناد کے ساتھ تعینات نہ کریں۔ نئے رنر میں کوئی مقامی AZD ماحول منتخب نہیں ہوتا؛ ماحول کا/سبسکرپشن/اور مقام کے اِن پٹس فراہم کریں اور استعمال کریں `azd auth login`، صرف `azure/login`.

### نہیں۔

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

متوقع نتیجہ: صفر ایگزٹ کوڈ اور تکمیل کا پیغام صرف اس وقت آئے جب تمام متوقع اقسام موجود ہوں اور نامزد ماڈل ڈیپلائمنٹ فراہم کی گئی ہو۔ یہ انوینٹری اور/فراہم کیے جانے کی حالت کو چیک کرتا ہے، **نہ کہ** وسائل کی صحت، عین ٹوپولوجی، RBAC، نیٹ ورک تک رسائی، یا ماڈل کے رویے کو۔ متوقع اقسام کو اپنے آرکیٹیکچر کے مطابق ڈھالیں، پھر الگ سے توثیق شدہ ایپلیکیشن ریڈینس ٹیسٹ کریں۔

## پروڈکشن کے لیے تیاری کی جانچ فہرست

### سیکیورٹی ✅
- [ ] تمام سروسز منظم شناختیں استعمال کریں
- [ ] راز Key Vault میں محفوظ ہوں
- [ ] نجی اینڈپوائنٹس ترتیب دیے گئے ہوں
- [ ] نیٹ ورک سیکیورٹی گروپس نافذ ہوں
- [ ] کم سے کم مراعات کے ساتھ RBAC
- [ ] عوامی اینڈپوائنٹس پر WAF فعال ہو

### کارکردگی ✅
- [ ] خودکار اسکیلنگ ترتیب دی گئی ہو
- [ ] کیشنگ نافذ کی گئی ہو
- [ ] لوڈ بیلنسنگ ترتیب دی گئی ہو
- [ ] جامد مواد کے لیے CDN
- [ ] ڈیٹابیس کنکشن پولنگ
- [ ] ٹوکن کے استعمال کی اصلاح

### نگرانی ✅
- [ ] Application Insights ترتیب دیا گیا ہو
- [ ] کسٹم میٹرکس متعین ہوں
- [ ] انتباہی قواعد ترتیب دیے گئے ہوں
- [ ] ڈیش بورڈ بنایا گیا ہو
- [ ] صحت کی جانچ نافذ کی گئی ہو
- [ ] لاگز برقرار رکھنے کی پالیسیاں

### قابلِ اعتماد ہونا ✅
- [ ] متعدد ریجنز میں تعیناتی
- [ ] بیک اپ اور بحالی کا منصوبہ
- [ ] سرکٹ بریکرز نافذ ہوں
- [ ] دوبارہ کوشش کی پالیسیاں ترتیب دی گئی ہوں
- [ ] خرابی کی صورت میں بتدریج محدود فعالیت
- [ ] صحت کی جانچ کے اینڈپوائنٹس

### لاگت کا انتظام ✅
- [ ] بجٹ کے انتباہات ترتیب دیے گئے ہوں
- [ ] وسائل کا درست حجم مقرر کیا گیا ہو
- [ ] Dev/اور ٹیسٹ کی رعایتیں لاگو کی گئی ہوں
- [ ] ریزروڈ انسٹنسز خریدے گئے ہوں
- [ ] لاگت کی نگرانی کا ڈیش بورڈ
- [ ] لاگت کا باقاعدہ جائزہ

### تعمیل ✅
- [ ] ڈیٹا کی رہائش کے تقاضے پورے ہوں
- [ ] آڈٹ لاگنگ فعال ہو
- [ ] تعمیل کی پالیسیاں لاگو ہوں
- [ ] سیکیورٹی کے بنیادی معیارات نافذ ہوں
- [ ] سیکیورٹی کے باقاعدہ جائزے
- [ ] حادثات سے نمٹنے کا منصوبہ

## کارکردگی کے بینچ مارکس

### مثالی پروڈکشن اہداف

یہ گفت و شنید اور لوڈ ٹیسٹنگ کے لیے مثالی SLOs ہیں، پیمائش شدہ بینچ مارکس یا ضمانتیں نہیں۔ جوابی تاخیر کا انحصار ماڈل کے/آؤٹ پٹ کی طوالت پر ہے؛ ماہانہ ٹوکن خرچ کا انحصار ٹریفک اور قیمتوں پر ہے، صرف ٹوکن کی تعداد پر نہیں۔

| میٹرک | ہدف | نگرانی |
|--------|--------|------------|
| **جواب کا وقت** | < 2 سیکنڈ | Application Insights |
| **دستیابی** | 99.9% | اپ ٹائم کی نگرانی |
| **خرابی کی شرح** | < 0.1% | ایپلیکیشن لاگز |
| **ماڈل کا خرچ** | < $500/مہینہ (مثالی بجٹ) | لاگت کا انتظام |
| **بیک وقت صارفین** | 1000+ | 1000+ |
| **بحالی کا وقت** | < 1 گھنٹہ | ڈیزاسٹر ریکوری ٹیسٹ |

### لوڈ ٹیسٹنگ

ذیل میں لوڈ ٹیسٹ اسکرپٹ کے لیے انٹرفیس کا خاکہ دیا گیا ہے **آپ کو نافذ کرنا ہوگا**; یہ ریپوزٹری فراہم نہیں کرتی `scripts/load_test.py`۔ اسے چلانے سے پہلے اپنے منتخب کردہ لوڈ ٹیسٹ ٹول میں درخواست کے پے لوڈ، توثیق، نمائندہ ورک لوڈز، پرسنٹائل لیٹنسی/خرابیوں کی جانچ، اور اخراجات کی حد متعین کریں:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 کمیونٹی کے بہترین طریقے

Microsoft Foundry Discord کمیونٹی کے تاثرات کی بنیاد پر:

### کمیونٹی کی اہم ترین سفارشات:

1. **چھوٹے پیمانے سے شروع کریں، بتدریج بڑھائیں**: بنیادی SKUs سے آغاز کریں اور حقیقی استعمال کی بنیاد پر پیمانہ بڑھائیں
2. **ہر چیز کی نگرانی کریں**: پہلے ہی دن سے جامع نگرانی ترتیب دیں
3. **سیکیورٹی خودکار بنائیں**: یکساں سیکیورٹی کے لیے انفراسٹرکچر کوڈ کے طور پر استعمال کریں
4. **مکمل جانچ کریں**: اپنی پائپ لائن میں AI سے متعلق مخصوص ٹیسٹنگ شامل کریں
5. **اخراجات کی منصوبہ بندی کریں**: ٹوکن کے استعمال کی نگرانی کریں اور بجٹ کے انتباہات جلد ترتیب دیں

### عام غلطیاں جن سے بچنا چاہیے:

- ❌ کوڈ میں API کیز ہارڈ کوڈ کرنا
- ❌ مناسب نگرانی ترتیب نہ دینا
- ❌ اخراجات کو بہتر بنانے کو نظرانداز کرنا
- ❌ ناکامی کے حالات کی جانچ نہ کرنا
- ❌ ہیلتھ چیکس کے بغیر تعینات کرنا

## AZD AI CLI کمانڈز اور ایکسٹینشنز

AZD میں AI سے متعلق مخصوص کمانڈز اور ایکسٹینشنز کا بڑھتا ہوا مجموعہ شامل ہے، جو پروڈکشن AI ورک فلو کو آسان بناتا ہے۔ یہ ٹولز AI ورک لوڈز کے لیے مقامی ترقی اور پروڈکشن تعیناتی کے درمیان خلا پُر کرتے ہیں۔

> **Foundry کی GA اپ ڈیٹ (2026-11-09):** یہ `microsoft.foundry` بنڈل اس تاریخ کو **1.0 / عمومی دستیابی** میں پہنچا [5 نومبر 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)۔ اس ورک فلو کے لیے **`azd >= 1.37.0`** استعمال کریں۔ پہلے والا `azd 1.37.2`، agents beta.23، اور evaluations beta.2 کا جائزہ ذیل میں منتقلی کی تاریخ کے طور پر برقرار ہے، موجودہ بنڈل ورژن کے طور پر نہیں۔ یہ دستاویزات کا/ماخذی جائزہ ہے، براہِ راست تعیناتی کی توثیق نہیں، اور نہ ہی یہ دعویٰ ہے کہ ہر اختیاری ایکسٹینشن، API یا پیش نظارہ فیچر GA ہے۔

### AI کے لیے AZD ایکسٹینشنز

AI سے متعلق مخصوص صلاحیتیں شامل کرنے کے لیے AZD ایکسٹینشن سسٹم استعمال کرتا ہے۔ ایکسٹینشنز انسٹال اور ان کا نظم اس طرح کریں:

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

**دستیاب AI ایکسٹینشنز:**

| ایکسٹینشن | مقصد | حیثیت |
|-----------|---------|--------|
| `microsoft.foundry` | میٹا پیکیج جو ذیل کی سات بنیادی ایکسٹینشنز انسٹال کرتا ہے؛ اس کا اپنا کوئی کمانڈ گروپ نہیں | GA بنڈل 1.0 |
| `azure.ai.agents` | `azd ai agent`: ایجنٹ سیٹ اپ، مقامی عمل درآمد، اور آپریشنز | شامل؛ الگ سے ورژن بندی ہوتی ہے |
| `azure.ai.connections` | `azd ai connection`: پروجیکٹ کنکشنز | شامل؛ الگ سے ورژن بندی ہوتی ہے |
| `azure.ai.inspector` | `azd ai inspector`: مقامی Agent Inspector UI | شامل؛ الگ سے ورژن بندی ہوتی ہے |
| `azure.ai.projects` | `azd ai project`: پروجیکٹ کے وسائل اور ماڈل تعیناتیاں | شامل؛ الگ سے ورژن بندی ہوتی ہے |
| `azure.ai.routines` | `azd ai routine`: شیڈولز اور ٹرگرز | شامل؛ الگ سے ورژن بندی ہوتی ہے |
| `azure.ai.skills` | `azd ai skill`: دوبارہ قابلِ استعمال رویہ جاتی رہنما اصول | شامل؛ الگ سے ورژن بندی ہوتی ہے |
| `azure.ai.toolboxes` | `azd ai toolbox`: ورژن شدہ ٹول کلیکشنز | شامل؛ الگ سے ورژن بندی ہوتی ہے |
| `azure.ai.evaluations` | تشخیصی ڈیٹاسیٹس، ایویلیوایٹرز، ایوال گروپس، اور رنز | الگ سے انسٹال کریں/ریلیز |
| `azure.ai.dataset` | ڈیٹاسیٹ کی رجسٹریشن اور ورژن بندی | الگ سے انسٹال کریں/ریلیز |
| `azure.ai.finetune` | Foundry ماڈل کی فائن ٹیوننگ | الگ سے انسٹال کریں/ریلیز |
| `azure.ai.models` | Foundry کے کسٹم ماڈلز | الگ سے انسٹال کریں/ریلیز |

انسٹال کرنا `azure.ai.agents` انفرادی طور پر اب بھی معاون ہے اور اس کے انحصارات بھی انسٹال کرتا ہے؛ GA ورک فلو کے لیے اس کورس کا طے شدہ انتخاب بنڈل ہے۔ بنڈل کا GA ہونا اس کے اجزا کے اختیاری فیچرز کی ریلیز حیثیت کی عمومی ضمانت نہیں۔ دیکھیں [ایکسٹینشن کی پیکیجنگ اور توثیق](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) اور استعمال سے پہلے انسٹال شدہ کمانڈز کی مدد کی معلومات دیکھیں۔

> پہلے بنیادی CLI کو اس کے ذریعے اپ گریڈ کریں `azd update` یا مناسب [انسٹالیشن/اپ ڈیٹ کا طریقہ](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)، پھر چلائیں `azd ext upgrade microsoft.foundry`۔ ضرورت کے مطابق الگ سے انسٹال کردہ evaluations کو اس کے ذریعے اپ ڈیٹ کریں `azd ext upgrade azure.ai.evaluations`۔ بنیادی CLI میں کوئی `azd upgrade` کمانڈ نہیں ہے۔ پروڈکشن آٹومیشن میں الگ ورژن شدہ ایکسٹینشنز کا ریکارڈ رکھیں اور ان کا جائزہ لیں؛ اپ گریڈ خودبخود پرانی کنفیگریشن کو منتقل نہیں کرتا۔

### حالیہ ریلیز کی تبدیلیاں اور اصلاحات

| ریلیز | اس کورس کے لیے تبدیلیاں |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | سات ایکسٹینشن والے بنڈل کو طے شدہ انتخاب بنائیں، اور ایجنٹ کی/تعیناتی کی ترتیبات `azure.yaml`میں رکھیں، Agent Inspector کے ذریعے مقامی طور پر ٹیسٹ کریں، اور دور دراز Foundry بلڈ کے لیے کوڈ اپ لوڈ کریں۔ evaluations الگ سے انسٹال کریں اور CI رنرز پر مطلوبہ ایکسٹینشنز دوبارہ انسٹال کریں۔ |
| `azd 1.37.0` | مستحکم deployment-preview APIs شامل کرتا ہے اور ایکسٹینشن میں ترمیم سے غیر متعلقہ `azure.yaml` ترتیبات دوبارہ لکھے جانے کی خرابی درست کرتا ہے۔ |
| `azd 1.37.1` | ایکسٹینشنز میں Ctrl+C کا اثر درست کرتا ہے اور منسوخی کے/ٹائم آؤٹس کو عمومی ناکامیوں سے الگ کرتا ہے۔ |
| `azd 1.37.2` | پروویژننگ کی توثیق بہتر بناتا ہے: اہم انتباہات بطورِ طے شدہ **نہیں**, کی صورت میں مقرر ہوتے ہیں، تاکہ غیر نگرانی شدہ رنز میں تصدیق کے بغیر ناکامی ہو، اور منسوخی کے بعد پروویژننگ ہُکس نہیں چلتے۔ Deployment Stacks کی deny فہرستوں میں غیر حل شدہ ماحول کی قدروں کی خرابی بھی درست کرتا ہے، جب یہ الفا فیچر فعال ہو۔ |
| ایجنٹس `beta.22` | ایویلیوایشن کو `azd ai eval`میں منتقل کرتا ہے، آپٹیمائزیشن کو GA v1 API میں تبدیل کرتا ہے، جمع `toolboxes`لازمی قرار دیتا ہے، اور managed-harness، voice، اور طویل دورانیے کے پیش نظارہ آپٹ اِنز کو الگ کرتا ہے۔ ماحول کے لحاظ سے ماڈل کے انتخاب اور toolbox کی توثیق کی خرابیاں درست کرتا ہے۔ |
| ایجنٹس `beta.23` | دستیاب کرتا ہے `init --harness`؛ A2A 0.3 کے جواب کے آؤٹ پٹ، prompt-agent کے غلط راستوں/انفراسٹرکچر کی تہوں میں موجود ماڈیولز، ایکٹیویشن ٹائم آؤٹ کی تشخیص، اور برقرار رہنے والی developer RBAC انتباہات کی خرابیاں درست کرتا ہے۔ |
| ایویلیوایشنز `beta.2` | camelCase ایویلیوایشن کنفیگریشن لازمی کرتا ہے، جامد/مصنوعی گفتگو کی تصنیف اور مقامی فائل کے واضح ماخذ شامل کرتا ہے، اور ڈیٹاسیٹ کی شناخت/کے ورژن ہینڈلنگ، کوالٹی گیٹ کی گنتی، اور ناکام رن کی تشخیصی معلومات کی خرابیاں درست کرتا ہے۔ |

ایجنٹ ایکٹیویشن کا ٹائم آؤٹ **نہیں** تعیناتی کی ناکامی ثابت کرتا: دوبارہ کوشش کرنے سے پہلے آزمائے گئے ورژن اور اس کی حالت دیکھیں۔ پروویژننگ کامیاب ہونے کے باوجود developer RBAC انتباہات برقرار رہ سکتی ہیں؛ اس developer کے طور پر عمل کرنے سے پہلے مطلوبہ رسائی کا مسئلہ حل کریں۔

اوپر دی گئی بیٹا ریلیز کی سطریں پہلے کی اصلاحات اور منتقلی کی حدود بیان کرتی ہیں، نئے پروجیکٹس کو ان ورژنز پر پن کرنے کی ضرورت نہیں۔

ماخذ: [Foundry GA کا اعلان](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD ریلیزز](https://github.com/Azure/azure-dev/releases), [agents beta.23 ریلیز](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 کی منتقلی](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)، اور [evaluations beta.2 ریلیز](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**بنڈل شدہ `skills` اور `connections` ایکسٹینشنز کیا ہیں؟?**

یہ بنیادی بنڈل کے ساتھ انسٹال ہوتی ہیں، لیکن ان کے مقاصد مختلف ہیں:

- **`azure.ai.skills`** — ایک **اسکل** ایجنٹس کے لیے دوبارہ قابلِ استعمال رویہ جاتی رہنما اصولوں کا پیکیج ہے۔ نقل کرنے کے بجائے نظرثانی شدہ ہدایات ایجنٹس کے درمیان شیئر کریں۔ اسکل خود کوئی ٹول نافذ نہیں کرتی اور نہ ہی ڈیٹا تک رسائی دیتی ہے؛ ٹول چلانے کے لیے toolboxes اور ایپلیکیشن کوڈ استعمال کریں۔
- **`azure.ai.connections`** — ایک **کنکشن** آپ کے Foundry پروجیکٹ اور کسی ایسے بیرونی وسیلے کے درمیان منظم ربط ہے جس کی آپ کے ایجنٹس کو ضرورت ہو—مثلاً ڈیٹا کا کوئی ماخذ (جیسے Azure AI Search)، کوئی ٹول اینڈ پوائنٹ، یا کوئی دوسری سروس۔ کنکشنز مرکزی طور پر یہ طے کرتے ہیں *کہاں* اور *کیسے* ایجنٹس ڈیٹا تک رسائی حاصل کرتے ہیں، اس لیے اسناد اور اینڈ پوائنٹس کوڈ میں بکھرے ہونے کے بجائے ایک زیرِ انتظام جگہ پر رہتے ہیں۔

اپنا پہلا ایجنٹ تعینات کرنے کے لیے آپ کو بنڈل کی ہر صلاحیت کنفیگر کرنے کی ضرورت نہیں۔ جب ایجنٹس رویہ جاتی رہنما اصول مشترک رکھتے ہوں تو اسکلز، اور جب بیرونی وسائل مشترک ہوں تو کنکشنز استعمال کریں۔

### کے ذریعے ایجنٹ پروجیکٹس شروع کرنا `azd ai agent init`

یہ `azd ai agent init` کمانڈ Microsoft Foundry ایجنٹ پروجیکٹ کا ابتدائی ڈھانچا تیار کرتی ہے۔ Python 3.13+ اور موجودہ uv کے ساتھ قابلِ عمل کوڈ تعیناتی کی مثال کے لیے [GA hosted-agent رہنمائی](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)دیکھیں۔ ذیل کی کمانڈز اس کے بجائے یہ دکھاتی ہیں کہ **اپنے** موجودہ `azure.yaml` پروجیکٹ ٹیمپلیٹ کو کیسے اپنائیں؛ اس کورس میں مذکور مقامی ٹیمپلیٹ فراہم نہیں کیا گیا:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**اہم فلیگز:**

| فلیگ | تفصیل |
|------|-------------|
| `-t, --template` | کسی `azure.yaml` پروجیکٹ دستاویز کا راستہ یا معاون GitHub URI |
| `-p, --project-id` | آپ کے azd ماحول کے لیے موجودہ Microsoft Foundry Project ID |
| `-s, --src` | تیار کردہ ایجنٹس کے لیے ماخذ ڈائریکٹری، یا پروجیکٹ اپنانے کی صورت میں منزل ڈائریکٹری |
| `--deploy-mode code` | مقامی کنٹینر بنانے کے بجائے دور دراز Foundry بلڈ کے لیے ماخذ اپ لوڈ کریں |
| `--model-deployment` | ابتدائی عمل کے دوران نامزد موجودہ ماڈل تعیناتی دوبارہ استعمال کریں |
| `--kind` | ایک `hosted`, `prompt`، یا پیش نظارہ `prompt-voice` ایجنٹ |
| `--harness` | کے لیے اختیاری عمل درآمد ہارنس `--kind prompt`؛ اس کے لیے پیش نظارہ آپٹ اِن ضروری ہے |
| `-e, --environment` | استعمال کرنے کے لیے azd ماحول |

`--manifest`/`-m` ایک متروک عرف ہے `--template`/`-t`؛ فلیگ کا نام بدلنے سے پرانا مینی فیسٹ موجودہ پروجیکٹ دستاویز میں تبدیل نہیں ہوتا۔ `--host containerapp` موجودہ agent-init فلیگ نہیں ہے۔ ایک عام Container Apps ایپلیکیشن کے لیے `azd init --template` استعمال کریں، جس کے ٹیمپلیٹ میں `host: containerapp`.

اعلان کردہ بالکل ایک `azure.ai.project` سروس ہو، `azd ai agent add support-agent --file ./agents/support-agent.yaml` بغیر پروویژننگ یا تعیناتی کے براہِ راست ایجنٹ کی تعریف شامل یا اپ ڈیٹ کرتا ہے۔ رن ٹائم کمانڈز پرانی ضمنی `agent.yaml`/AgentManifest اور نیسٹڈ سروس `config:` تعریفوں کو قبول نہیں کرتیں؛ انہیں موجودہ `azure.ai.agent` سروس میں منتقل کریں۔ جب init اگلا مرحلہ `cd` دکھائے تو اسے `azd up`سے پہلے چلائیں: init آپ کے شیل کی ڈائریکٹری تبدیل نہیں کرتا۔

**پروڈکشن مشورہ**: استعمال کریں `--project-id` تاکہ موجودہ Foundry پروجیکٹ سے براہِ راست منسلک ہوں اور اپنے ایجنٹ کوڈ اور کلاؤڈ وسائل کو ابتدا ہی سے مربوط رکھیں۔

#### اختیاری پیش نظارہ فیچرز

Managed harness، voice، اور طویل دورانیے کی انوکیشن بطورِ طے شدہ الگ الگ غیر فعال ہوتے ہیں۔ صرف اسی فیچر کا سوئچ سیٹ کریں جس کی آپ کو ضرورت ہو، **شیل/CI کے پروسیس ماحول**, میں، نہ کہ `azd env set`:

| فیچر | پروسیس ماحول کا متغیر |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| طویل دورانیے کی انوکیشن | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

مثال کے طور پر، متعلقہ کمانڈ چلانے سے پہلے Bash میں `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` یا PowerShell میں `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` استعمال کریں۔ ایک سوئچ دوسرے فیچرز کو فعال نہیں کرتا۔ تمام پیش نظارہ سوئچز اور حدود کے لیے [جاری کردہ agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) دیکھیں۔

### ایجنٹ کے لائف سائیکل کا نظم

بنڈل کی `azure.ai.agents` ایکسٹینشن مقامی ٹیسٹنگ اور تعینات شدہ ایجنٹس کے آپریشنز کی معاونت کرتی ہے۔ معیار ناپنے کے لیے `azure.ai.evaluations` الگ سے انسٹال کریں:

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

**لائف سائیکل ایک نظر میں:**

| مرحلہ | کمانڈ | پروڈکشن میں استعمال |
|-------|---------|----------------|
| مقامی ٹیسٹ | `azd ai agent run`، پھر `azd ai agent invoke --local "Test prompt"` | تعیناتی سے پہلے درخواستوں اور جوابات کا معائنہ کریں؛ Azure ماڈل کالز پر پھر بھی لاگت آتی ہے |
| تعینات کریں | `azd deploy` | کوڈ موڈ میں، اپ لوڈ کردہ ماخذ کا بلڈ Foundry میں دور سے بنائیں |
| ٹیسٹ کریں | `azd ai agent invoke` | ریلیز سے پہلے جوابات کی توثیق کریں اور لیٹنسی ناپیں |
| تشخیص کریں | `azd ai agent doctor`, `azd ai agent monitor --follow` | سیٹ اپ کی/اجازتیں دیکھیں اور ایجنٹ لاگز اسٹریم کریں |
| معائنہ کریں | `azd ai agent endpoint show` | اینڈ پوائنٹ کی توثیق کی/کنفیگریشن کا جائزہ لیں؛ توڑنے والی تبدیلیوں کو جلد پہچانیں |
| پیمائش کریں | `azd ai eval init`, `generate`, `run start` | دہرائی جا سکنے والی ایویلیوایشنز متعین، تعینات، اور اجرا کریں |
| بہتر بنائیں | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ایجنٹ کو بہتر بنانے کے لیے ہم آہنگ ایویلیوایشن دوبارہ استعمال کریں |
| بحال کریں | `azd ai agent code download` | آڈٹ کے لیے بالکل وہی تعینات شدہ ماخذ حاصل کریں/رول بیک |
| ریٹائر کریں | `azd ai agent delete --force` | ایجنٹ اور اس کے ورژنز کو صاف طور پر ختم کریں |

> چلائیں `azd ai agent --help` اپنے انسٹال شدہ ورژن میں کمانڈز دیکھنے کے لیے۔ بنڈل GA ہے؛ الگ سے کنٹرول کیے جانے والے پیش نظارہ فیچرز اب بھی اختیاری ہیں۔ صفائی سے پہلے ایجنٹ کو حذف کرنے اور پروجیکٹ کو حذف کرنے میں فرق سمجھیں: `azd down` نئے بنائے گئے پروجیکٹ کا resource group حذف کرتا ہے، لیکن دوبارہ استعمال کیے گئے پروجیکٹ کے وسائل برقرار رہتے ہیں۔ اس پر عمل کریں [صفائی کی رہنمائی](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hosted، prompt، اور voice ایجنٹس کی معاونت کرتا ہے، لیکن اینڈ پوائنٹ کی تازہ کاری صرف hosted ایجنٹس کے لیے ہے؛ workflow ایجنٹس معاون نہیں ہیں۔ کوڈ ڈاؤن لوڈ اور اوپر دی گئی hosted-agent کی ریٹائرمنٹ مثال ہر قسم کے ایجنٹ کے لیے عمومی کارروائیاں نہیں ہیں۔

#### ایویلیوایشن کی منتقلی اور معیار کی جانچ

agents **1.0.0-beta.22 (2026-10-23)**, پرانے `azd ai agent eval` کمانڈز سابقہ ایویلیوایشن ورک فلو کے بجائے منتقلی کی رہنمائی فراہم کرتی ہیں۔ پرانی `eval generate --dataset ...` مثالیں نقل نہ کریں: ایویلیوایشن اب یہاں موجود ہے **`azd ai eval`**.

ابتدائی کنفیگر کیے گئے ایجنٹ پروجیکٹ میں، تصدیق کریں `azd auth login`اور منتخب ماحول کی توثیق کریں/Foundry پروجیکٹ، اور انسٹال کریں `azure.ai.evaluations`۔ ماڈل پر مبنی اسکورنگ کے لیے جج ماڈل کی ڈیپلائمنٹ درکار ہے؛ جنریشن اور گفتگو کی سمولیشن کے لیے الگ ماڈل منتخب کرنے پڑ سکتے ہیں اور اضافی اخراجات بھی ہو سکتے ہیں۔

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

GA کے اعلان میں دی گئی مثال کے لیے، منتخب کریں **ڈیٹاسیٹ اور ایویلیویٹر** اور **ٹرن** جنریشن کے دوران، پھر ان زیرِ جائزہ اثاثوں اور جج ماڈل کو ابتدا کے وقت منتخب کریں۔ چھپے ہوئے اگلے مراحل پر عمل کریں؛ یہ فرض نہ کریں کہ تیار کردہ اثاثے پہلے ہی رجسٹرڈ ہیں۔ آپ نیا ڈیٹا بنائے بغیر موجودہ زیرِ جائزہ ڈیٹاسیٹ/اور روبریک کے ساتھ بھی ابتدا کر سکتے ہیں۔ ایویلیویشن کی کنفیگریشن عام طور پر `evals/azure.eval.yaml`میں ہوتی ہے، جس کا حوالہ `azure.ai.eval` سروس `azure.yaml`میں دیتی ہے۔ کلیدیں **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)میں ہوتی ہیں؛ پرانی snake_case کنفیگریشن کلیدیں مسترد کر دی جاتی ہیں۔ حوالہ دی گئی کنفیگریشن کے اندر راستے اس فائل کے لحاظ سے حل ہوتے ہیں، ریپوزٹری کی جڑ کے لحاظ سے نہیں۔

گفتگو کی ایویلیویشن کے لیے منتخب کریں **static** مکمل ٹرانسکرپٹس کو ایجنٹ چلائے بغیر اسکور کرنے کے لیے، یا **simulation** سیناریو سیڈز سے گفتگو تیار کرنے کے لیے۔ سمولیشن کے لیے ایجنٹ کا ہدف، سمیولیٹر ماڈل، اور الگ جج ماڈل منتخب کرنا ضروری ہے۔ غیر زیرِ نگرانی کمانڈز کے لیے، ان پٹس فراہم کریں جن کی فہرست `azd ai eval init --help` اور `azd ai eval generate --help`میں ہے؛ یہ فرض نہ کریں کہ جنریشن ماڈل ہی جج یا سمیولیٹر بھی ہے۔

CI کے لیے، ایک واضح کوالٹی پالیسی ترتیب دیں، `azd ai eval run start --help` (`--fail-on`) اور نان زیرو ہوسٹ ایگزٹ کو ناکامی سمجھیں۔ رن مکمل ہونے کا مطلب خودکار طور پر کوالٹی پاس ہونا نہیں ہے۔ ناکام/اور خرابی والی قطاروں اور تشخیصی معلومات کا جائزہ لیں؛ نتائج کی گنتی غائب یا غیر یکساں ہونا کامیابی کا ثبوت نہیں۔ رجسٹرڈ ڈیٹاسیٹس اپنی سروس شناخت/اور ورژن برقرار رکھتے ہیں؛ `--max-samples` رجسٹرڈ ڈیٹاسیٹ کا ذیلی مجموعہ منتخب نہیں کر سکتا۔ جان بوجھ کر ایک چھوٹا ڈیٹاسیٹ شائع کریں، یا معاونت یافتہ مقامی فائل سورس استعمال کریں۔

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

پاس ریٹ گیٹ میں پاس ہونے والے ٹیسٹ کیسز کو کُل ٹیسٹ کیسز پر تقسیم کیا جاتا ہے؛ ناکام، خرابی والی، چھوڑ دی گئی اور دوسری صورتوں میں پاس نہ ہونے والی قطاریں اس کے خلاف شمار ہوتی ہیں۔ گیٹ کو `--no-wait`کے ساتھ نہ ملائیں، کیونکہ یہ نتیجہ دستیاب ہونے سے پہلے واپس آ جاتا ہے۔

#### آپٹیمائزیشن کنفیگریشن کی منتقلی

آپٹیمائزیشن اب GA v1 API استعمال کرتی ہے۔ کسی موافق **ٹرن لیول، ڈیٹاسیٹ پر مبنی** ایویلیویشن کو نئے ورک فلو سے دوبارہ استعمال کرنے کے لیے:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` ایک ایویلیویشن منتخب کرتا ہے؛ `--eval-config` اس کی کنفیگریشن فائل منتخب کرتا ہے (جس میں فائل پر مبنی تعریفیں بھی شامل ہیں). `--config` اس کے بجائے ایک **اسٹینڈ الون آپٹیمائزیشن API درخواست** YAML یا JSON میں لیتا ہے۔ پرانا ایجنٹ `eval.yaml` یا نیا `azure.eval.yaml` یہاں `--config`کو نہ دیں، اور `--config` کو `--eval`/`--eval-config`کے ساتھ نہ ملائیں۔ گفتگو، ٹریس پر مبنی یا سمولیشن ایویلیویشنز، ڈیٹاسیٹ پر مبنی آپٹیمائزیشن شارٹ کٹ کے متبادل نہیں ہیں؛ ان صورتوں کے لیے معاونت یافتہ آپٹیمائزیشن درخواست کا فارمیٹ استعمال کریں۔ امیدواروں کو لاگو یا ڈیپلائے کرنے سے پہلے ان کا جائزہ لیں۔

دیکھیں [زیرِ جائزہ ریلیز کے لیے ایویلیویشنز کا حوالہ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) اور [زیرِ جائزہ ریلیز کے لیے آپٹیمائزیشن کمانڈ کا ماخذ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) میں عین اختیارات کے لیے۔

#### صرف مطالعے کے لیے ہوسٹڈ ایجنٹ ڈیپلائمنٹ کا پیش منظر

موجودہ Foundry سے منسلک ماحول کے لیے، جس میں متحد `azure.ai.agent` سروس `kind: hosted`موجود ہو، ڈیپلائمنٹ سے پہلے معاونت یافتہ کنفیگریشن کا موازنہ کریں:

```bash
azd deploy <service-name> --preview --no-prompt
```

یہ پیش منظر ایجنٹ کو ڈیپلائے نہیں کرتا۔ یہ مکمل انفراسٹرکچر/یا سیکیورٹی کا فرق نہیں دکھاتا: پرامپٹ/آواز/ورک فلو ایجنٹس، پرانی کنفیگریشن لے آؤٹس اور کچھ ہوسٹڈ ترتیبات اس کے دائرۂ کار سے باہر ہیں۔ ایک `unknown` نتیجہ ڈیپلائمنٹ کی منظوری نہیں ہے۔ کوئی الگ `azd ai agent deploy` یا ایجنٹ `--dry-run` کمانڈ نہیں ہے؛ بنیادی ڈیپلائمنٹ ورک فلو استعمال کریں۔

### ماڈل کانٹیکسٹ پروٹوکول (MCP) کے ساتھ `azd mcp`

AZD میں MCP سرور کی بلٹ اِن معاونت شامل ہے (الفا)، جس سے AI ایجنٹس اور ٹولز ایک معیاری پروٹوکول کے ذریعے آپ کے Azure وسائل کے ساتھ تعامل کر سکتے ہیں:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP سرور آپ کے azd پروجیکٹ کا سیاق و سباق—ماحول، سروسز اور Azure وسائل—AI سے چلنے والے ڈیولپمنٹ ٹولز کو فراہم کرتا ہے۔ اس سے یہ ممکن ہوتا ہے:

- **AI کی مدد سے ڈیپلائمنٹ**: کوڈنگ ایجنٹس کو اپنے پروجیکٹ کی حالت معلوم کرنے اور ڈیپلائمنٹس شروع کرنے دیں
- **وسائل کی دریافت**: AI ٹولز معلوم کر سکتے ہیں کہ آپ کا پروجیکٹ کون سے Azure وسائل استعمال کرتا ہے
- **ماحول کا انتظام**: ایجنٹس dev/staging/اور production ماحول کے درمیان سوئچ کر سکتے ہیں

### انفراسٹرکچر تیار کرنا `azd infra generate`

پروڈکشن AI ورک لوڈز کے لیے، خودکار پروویژننگ پر انحصار کرنے کے بجائے آپ Infrastructure as Code تیار اور حسبِ ضرورت تبدیل کر سکتے ہیں:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

معاونت کا انحصار پروجیکٹ کے/ہوسٹ اور انسٹال شدہ فراہم کنندگان پر ہے؛ یہ من مانے Azure وسائل کے لیے عام ریورس انجینئرنگ کمانڈ نہیں، نہ ہی Bicep اور Terraform دونوں تیار کرنے کا وعدہ ہے۔ چلائیں `azd infra generate --help` اور تیار کردہ فارمیٹ کا معائنہ کریں۔ جہاں معاونت موجود ہو، IaC کو ڈسک پر لکھنے سے آپ یہ کر سکتے ہیں:
- ڈیپلائمنٹ سے پہلے انفراسٹرکچر کا جائزہ اور آڈٹ کریں
- حسبِ ضرورت سیکیورٹی پالیسیاں شامل کریں (نیٹ ورک کے قواعد، نجی اینڈ پوائنٹس)
- موجودہ IaC جائزہ عمل کے ساتھ انضمام کریں
- انفراسٹرکچر کی تبدیلیوں کو ایپلیکیشن کوڈ سے الگ ورژن کنٹرول میں رکھیں

### پروڈکشن لائف سائیکل ہُکس

AZD ہُکس آپ کو ڈیپلائمنٹ لائف سائیکل کے ہر مرحلے پر حسبِ ضرورت منطق شامل کرنے دیتے ہیں—پروڈکشن AI ورک فلو کے لیے یہ نہایت اہم ہے:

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

**AI ورک لوڈز کے لیے تجویز کردہ پروڈکشن ہُکس:**

| ہُک | استعمال |
|------|----------|
| `preprovision` | AI ماڈل کی گنجائش کے لیے سبسکرپشن کوٹے کی توثیق کریں |
| `postprovision` | نجی کنیکٹیویٹی اور مطلوبہ وسائل کے آؤٹ پٹس کی تصدیق کریں |
| `predeploy` | AI سیفٹی ٹیسٹ چلائیں، پرامپٹ ٹیمپلیٹس کی توثیق کریں |
| `postdeploy` | ایجنٹ کے جوابات کا اسموک ٹیسٹ کریں، ماڈل کنیکٹیویٹی کی تصدیق کریں |

### CI/CD پائپ لائن کی کنفیگریشن

پہلے پروجیکٹ کی مقامی طور پر توثیق کریں اور ایک کامیاب `azd up`مکمل کریں۔ پھر `azd pipeline config` استعمال کرکے محفوظ Azure توثیق کے ساتھ اسے GitHub Actions یا Azure Pipelines سے منسلک کریں:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

یہ کمانڈ:
- پائپ لائن کی شناخت بناتی یا کنفیگر کرتی ہے؛ اس کے تیار کردہ رول کے دائرے کا جائزہ لیں/اور اجازتوں کو کم سے کم اختیار والا فرض نہ کریں
- فیڈریٹڈ اسناد کنفیگر کرتی ہے (کوئی محفوظ شدہ سیکرٹس نہیں)
- آپ کی پائپ لائن کی تعریف والی فائل تیار یا اپ ڈیٹ کرتی ہے
- آپ کے CI میں مطلوبہ ماحول کے متغیرات سیٹ کرتی ہے/اور CD سسٹم میں

#### مرحلہ وار: آپ کی پہلی GitHub Actions پائپ لائن

یہاں کام کرنے والے azd پروجیکٹ سے لے کر ہر پُش پر خودکار ڈیپلائمنٹ تک کا مکمل طریقۂ کار ہے۔

**1. یقینی بنائیں کہ آپ کا پروجیکٹ GitHub پر ہے**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. پائپ لائن کنفیگریشن چلائیں**

```bash
azd pipeline config --provider github
```

azd تعاملی طور پر:
- پوچھے گا کہ کون سی Azure سبسکرپشن اور ماحول ہدف بنانا ہے
- ایک Entra **ایپ رجسٹریشن اور سروس پرنسپل** پائپ لائن کے لیے بنائے گا
- ترتیب دے گا **فیڈریٹڈ اسناد (OIDC)**—تاکہ GitHub مختصر مدت کے ٹوکنز کے ذریعے Azure سے توثیق کرے اور **کوئی سیکرٹ محفوظ نہ ہو**
- ضروری **متغیرات** آپ کے GitHub ریپو میں پُش کرے گا (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. تیار کردہ ورک فلو کو سمجھیں**

معاونت یافتہ ٹیمپلیٹ کے لیے، ترتیب دیں/اور جائزہ لیں `.github/workflows/azure-dev.yml`. درج ذیل Foundry مثال میں checkout، OIDC سائن اِن اور ہدفی ماحول کی ترتیبات برقرار ہیں، اور رنر پر GA بنڈل کے ساتھ ایویلیویشنز انسٹال ہوتی ہیں۔ اپنی ایپ کی ٹول چین اور انفراسٹرکچر فراہم کنندہ کی ضروریات شامل کریں؛ Terraform کے لیے اس کے تیار کردہ سیٹ اپ، ریموٹ اسٹیٹ اور توثیق کے مراحل برقرار رکھیں۔ 1.37.0 یا اس سے نیا، زیرِ جائزہ AZD ورژن منتخب کرکے پن کریں؛ اس اقتباس میں اعلان کا کم از کم ورژن استعمال کیا گیا ہے۔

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

ایویلیویشن کے مرحلے کے لیے ایک کمٹ شدہ `evals/azure.eval.yaml`، `azure.yaml`میں اس کے سروس ریفرنس، زیرِ جائزہ غیر خفیہ ٹیسٹ اثاثوں، اور حوالہ شدہ ڈیٹاسیٹس، ایویلیویٹرز اور ماڈل ڈیپلائمنٹس تک پائپ لائن کی رسائی درکار ہے۔ یہ مرحلہ فعال کرنے سے پہلے `quality` ایویلیویشن کنفیگر کریں؛ اگر آپ کا پروجیکٹ اسے استعمال نہیں کرتا تو یہ مرحلہ اور ایویلیویشنز کی انسٹالیشن دونوں نکال دیں۔ صرف رن مکمل ہونا کوالٹی گیٹ نہیں: اس مثال میں تمام کیسز میں سے کم از کم 90% کا پاس ہونا ضروری ہے۔

ہر مرحلے کے لیے الگ AZD ماحول اور مناسب منظوریوں کا استعمال کریں۔ کنکرنسی گروپ صرف اسی ورک فلو کو سلسلہ وار چلاتا ہے، ان دوسرے ٹولز یا ریپوزٹریز کو نہیں جو اسی ایجنٹ کو اپ ڈیٹ کر رہے ہوں۔ پائپ لائن کی شناخت کو مطلوبہ وسائل اور Foundry اجازتیں دیں، اور جو بھی رن ٹائم اسناد درکار ہوں انہیں کمٹ شدہ کنفیگریشن کے بجائے سیکرٹس میں محفوظ کریں۔ دیکھیں [مکمل Foundry CI/اور CD گائیڈ](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) فراہم کنندہ سے متعلق تقاضوں کے لیے۔

**4. تصدیق کریں کہ یہ کام کرتا ہے**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

اپنے GitHub ریپو میں **Actions** ٹیب کھولیں اور ورک فلو کو چلتے ہوئے دیکھیں `azd provision` اور `azd deploy` خودکار طور پر۔

> **فیڈریٹڈ اسناد کیوں اہم ہیں:** پرانے پائپ لائنز میں کلائنٹ سیکرٹ GitHub پر محفوظ ہوتا تھا۔ OIDC فیڈریٹڈ اسناد اس سیکرٹ کو مکمل طور پر ختم کر دیتی ہیں—GitHub رن ٹائم پر مختصر مدت کا ٹوکن طلب کرتا ہے، جو زیادہ محفوظ بھی ہے اور جسے نہ گھمانے کی ضرورت ہے نہ لیک ہونے کا خطرہ۔ یہی ڈیفالٹ `azd pipeline config` ترتیب دیتا ہے۔

> **سیکرٹس بمقابلہ متغیرات:** غیر حساس شناختی معلومات (`AZURE_CLIENT_ID`وغیرہ) ریپو کی **متغیرات**. میں رکھی جاتی ہیں۔ اگر آپ کی ایپ کو واقعی بلڈ کے وقت کسی سیکرٹ کی ضرورت ہو، تو اسے GitHub کے **سیکرٹ** کے طور پر شامل کریں اور اسے `${{ secrets.NAME }}`کے ذریعے حوالہ دیں—لیکن رن ٹائم پر Key Vault اور managed identity کو ترجیح دیں (دیکھیں [باب 3](../chapter-03-configuration/authsecurity.md)).

**پائپ لائن کنفیگریشن کے ساتھ پروڈکشن ورک فلو:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### مرحلہ وار: Azure DevOps Pipelines

GitHub Actions کے بجائے Azure DevOps کو ترجیح دیتے ہیں؟ azd اسے مقامی طور پر معاونت دیتا ہے، `azdo` فراہم کنندہ کے ذریعے۔ طریقۂ کار تقریباً ایک جیسا ہے—azd پائپ لائن فائل تیار کرتا ہے، سروس کنکشن بناتا ہے اور توثیق ترتیب دیتا ہے۔

**1. یقینی بنائیں کہ آپ کے پاس Azure DevOps پروجیکٹ ہے**

آپ کو ایک تنظیم اور یہاں ایک پروجیکٹ درکار ہے `https://dev.azure.com/<your-org>`. ایک Personal Access Token تیار کریں (PAT) ان اجازتوں کے ساتھ: **Build (Read & execute)**, **Code (Read & write)**, اور **Service Connections (Read, query & manage)** —azd آپ سے یہ مانگے گا۔

**2. پائپ لائن کنفیگر کریں**

```bash
azd pipeline config --provider azdo
```

azd یہ کرے گا:
- آپ کی Azure DevOps تنظیم اور پروجیکٹ پوچھے گا
- بنائے گا (یا دوبارہ استعمال کرے گا) ایک **سروس کنکشن** سروس پرنسپل کے ذریعے Azure سے
- ترتیب دے گا **ورک لوڈ شناخت کی فیڈریشن (OIDC)** تاکہ کلائنٹ سیکرٹ محفوظ نہ ہو
- پائپ لائن کی تعریف کنفیگر کرے گا (عموماً `.azdo/pipelines/azure-dev.yml`) پروجیکٹ کے پائپ لائن ٹیمپلیٹ سے

**3. تیار کردہ پائپ لائن کا جائزہ لیں**

پروجیکٹ کی تیار کردہ پائپ لائن استعمال کریں، جس میں اس کے **Azure سروس کنکشن اور AZD توثیق کے مراحل شامل ہوں**. سرکاری [Azure Pipelines سیٹ اپ گائیڈ](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) نیچے انسٹالر کا حصہ دکھاتی ہے؛ یہ صرف **انسٹالیشن ہے**, چلانے کے قابل، توثیق شدہ ڈیپلائمنٹ ورک فلو نہیں:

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

اگر آپ کی تنظیم میں یہ ٹاسک دستیاب نہ ہو تو AZD Azure DevOps ایکسٹینشن انسٹال کریں۔ Foundry جابز کے لیے AZD 1.37.0 یا جدید تر ہونے کی تصدیق کریں اور رنر پر `microsoft.foundry` انسٹال کریں، نیز `azure.ai.evaluations` جب ایویلیویشنز درکار ہوں۔ توثیق کے بغیر صرف سادہ `azd provision`/`azd deploy` شیل مراحل نقل نہ کریں: سروس کنکشن کنفیگر ہونے سے ہر پراسیس خودکار طور پر AZD میں لاگ اِن نہیں ہوتا۔ تیار کردہ ٹیمپلیٹ کے OIDC لاگ اِن اور مجاز ٹاسک سیاق و سباق پر عمل کریں، اور منتخب ماحول/سبسکرپشن/اور مقام فراہم کریں۔

**4. متغیرات کہاں سے آتے ہیں**

azd ماحول کی قدریں (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) کو **Azure DevOps میں متغیر گروپ** کے طور پر محفوظ کرتا ہے تاکہ پائپ لائن انہیں پڑھ سکے۔ آپ انہیں یہاں دیکھ اور ترمیم کر سکتے ہیں: **Pipelines → Library**.

> **GitHub جیسا ہی OIDC فائدہ:** یہ `azdo` فراہم کنندہ بھی ڈیفالٹ کے طور پر ورک لوڈ شناخت کی فیڈریشن کنفیگر کرتا ہے، اس لیے سروس کنکشن میں کوئی کلائنٹ سیکرٹ محفوظ نہیں ہوتا—Azure DevOps رن ٹائم پر مختصر مدت کے ٹوکن کا تبادلہ کرتا ہے۔ `--auth-type client-credentials` صرف اسی صورت میں دیں اگر آپ کی تنظیم ابھی OIDC استعمال نہیں کر سکتی۔

**5. اسے چلائیں**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps میں **Pipelines** کھولیں اور `azd provision` کو `azd deploy` چلتے ہوئے دیکھیں۔

### اجزا شامل کرنا `azd add`

موجودہ پروجیکٹ میں بتدریج Azure سروسز شامل کریں:

```bash
# Add a new service component interactively
azd add
```

یہ پروڈکشن AI ایپلیکیشنز کو وسعت دینے میں خاص طور پر مفید ہے—مثلاً کسی موجودہ ڈیپلائمنٹ میں ویکٹر سرچ سروس، نیا ایجنٹ اینڈ پوائنٹ یا مانیٹرنگ جز شامل کرنا۔

## اضافی وسائل

- **Azure Well-Architected Framework**: [AI ورک لوڈ کی رہنمائی](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry دستاویزات**: [سرکاری دستاویزات](https://learn.microsoft.com/azure/ai-studio/)
- **کمیونٹی ٹیمپلیٹس**: [Azure نمونے](https://github.com/Azure-Samples)
- **Discord کمیونٹی**: [#Azure چینل](https://discord.gg/microsoft-azure)
- **Azure کے لیے ایجنٹ اسکلز**: [microsoft/skills.sh پر github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI، Foundry، ڈیپلائمنٹ، لاگت کی بہتری اور تشخیص کے لیے دوبارہ قابلِ استعمال ایجنٹ اسکلز۔ اپنے ایڈیٹر میں انسٹال کریں:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**باب کی رہنمائی:**
- **📚 کورس کا صفحۂ آغاز**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 8 - پروڈکشن اور انٹرپرائز پیٹرنز
- **⬅️ پچھلا باب**: [باب 7: مسائل کا حل](../chapter-07-troubleshooting/debugging.md)
- **⬅️ یہ بھی متعلقہ ہے**: [AI ورکشاپ لیب](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 کورس مکمل**: [ابتدائی افراد کے لیے AZD](../../README.md)

**یاد رکھیں**: پروڈکشن AI ورک لوڈز کے لیے محتاط منصوبہ بندی، نگرانی اور مسلسل بہتری ضروری ہے۔ ان طریقوں سے آغاز کریں اور انہیں اپنی مخصوص ضروریات کے مطابق ڈھالیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->