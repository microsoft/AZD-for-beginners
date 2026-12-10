# Amalan Terbaik Beban Kerja AI Pengeluaran dengan AZD

**Navigasi Bab:**
- **📚 Laman Utama Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Semasa**: Bab 8 - Corak Pengeluaran & Perusahaan
- **⬅️ Bab Sebelumnya**: [Bab 7: Penyelesaian Masalah](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Turut Berkaitan**: [Makmal Bengkel AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursus Selesai**: [AZD untuk Pemula](../../README.md)

## Gambaran Keseluruhan

Panduan ini menerangkan corak reka bentuk AI pengeluaran menggunakan Azure Developer CLI (AZD). Ini ialah rujukan reka bentuk, bukannya aplikasi yang boleh digunakan atau pensijilan pengeluaran.

**Batasan contoh:** Melainkan dinyatakan secara jelas sebagai lengkap, fragmen Bicep mengandaikan parameter dan sumber yang dirujuk daripada templat yang mengandunginya. Fragmen ini tidak menyertakan imej hos/pelan, identiti, tugasan peranan, DNS, output dan penyepaduan lain yang diperlukan. Laluan perkhidmatan YAML dan skrip ujian/hook ialah fail ilustrasi untuk dicipta dalam **aplikasi anda sendiri**; semuanya tidak dibekalkan oleh kursus ini. Gunakan sampel AZD yang berfungsi sebagai asas, kompilkan infrastruktur lengkap dan uji dalam persekitaran terpencil sebelum pengeluaran.

## Cabaran Utama yang Ditangani

Kebimbangan pengeluaran yang lazim termasuk penggunaan berbilang perkhidmatan, pengurusan identiti dan rahsia, penskalaan, kawalan kos dan pemantauan. Tiada dakwaan tentang kelaziman yang diukur dibuat di sini.

## Corak Seni Bina untuk AI Pengeluaran

### Corak 1: Seni Bina AI Perkhidmatan Mikro

**Bila hendak digunakan**: Aplikasi AI kompleks dengan pelbagai keupayaan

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

**Pelaksanaan AZD**:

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

### Corak 2: Pemprosesan AI Dipacu Peristiwa

**Bila hendak digunakan**: Pemprosesan kelompok, analisis dokumen, aliran kerja tak segerak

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

Ini hanya menghasilkan fragmen ruang nama, bukannya hab, baris gilir, langganan atau pencetus Function. Function yang boleh dijalankan juga memerlukan pelan pengehosan, konfigurasi storan/runtime, identiti yang dilampirkan, RBAC dan akses rangkaian. Rujukan Key Vault memerlukan kebenaran untuk membaca rahsia; URL titik akhir itu sendiri bukan kelayakan.

## Memahami Kesihatan Ejen AI

Apabila aplikasi web tradisional rosak, gejalanya sudah biasa: halaman tidak dimuatkan, API memulangkan ralat atau penggunaan gagal. Aplikasi berkuasa AI boleh rosak dengan semua cara yang sama—tetapi ia juga boleh berkelakuan salah dengan cara yang lebih halus dan tidak menghasilkan mesej ralat yang jelas.

Bahagian ini membantu anda membina model mental untuk memantau beban kerja AI supaya anda tahu tempat untuk mencari apabila sesuatu kelihatan tidak kena.

### Perbezaan Kesihatan Ejen dengan Kesihatan Aplikasi Tradisional

Aplikasi tradisional juga boleh mengalami kegagalan ketepatan yang halus. Ejen AI menambahkan kualiti respons yang tidak deterministik kepada kebimbangan ketersediaan dan ketepatan yang lazim. Fikirkan kesihatan ejen dalam dua lapisan:

| Lapisan | Perkara yang Perlu Dipantau | Tempat untuk Diperiksa |
|-------|--------------|---------------|
| **Kesihatan infrastruktur** | Adakah perkhidmatan sedang berjalan? Adakah sumber telah diperuntukkan? Bolehkah titik akhir dicapai? | `azd monitor`, kesihatan sumber Azure Portal, log aplikasi/kontena |
| **Kesihatan tingkah laku** | Adakah ejen memberikan respons yang tepat? Adakah respons diberikan tepat pada masanya? Adakah model dipanggil dengan betul? | Jejak Application Insights, metrik kependaman panggilan model, log kualiti respons |

Kesihatan infrastruktur sudah biasa—ia sama untuk mana-mana aplikasi azd. Kesihatan tingkah laku ialah lapisan baharu yang diperkenalkan oleh beban kerja AI.

### Tempat untuk Diperiksa Apabila Aplikasi AI Tidak Berkelakuan Seperti yang Dijangka

Jika aplikasi AI anda tidak menghasilkan keputusan yang dijangka, berikut ialah senarai semak konseptual:

1. **Mulakan dengan perkara asas.** Adakah aplikasi sedang berjalan? Bolehkah aplikasi mencapai kebergantungannya? Periksa `azd monitor` dan kesihatan sumber seperti yang anda lakukan untuk mana-mana aplikasi.
2. **Periksa sambungan model.** Adakah aplikasi anda berjaya memanggil model AI? Panggilan model yang gagal atau tamat masa ialah punca paling lazim masalah aplikasi AI dan akan muncul dalam log aplikasi anda.
3. **Periksa input dan pembumian dengan selamat.** Jawapan yang salah boleh berpunca daripada pencarian semula, arahan, batasan model atau pelaksanaan alat. Gunakan data diagnostik yang aksesnya dikawal dan telah dinyahkenal pasti; jangan aktifkan pengelogan respons/secara menyeluruh dalam pengeluaran.
4. **Semak kependaman respons.** Panggilan model AI lebih perlahan berbanding panggilan API biasa. Jika aplikasi anda terasa lembap, periksa sama ada masa respons model meningkat—ini mungkin menandakan pendikitan, had kapasiti atau kesesakan peringkat rantau.
5. **Perhatikan petunjuk kos.** Lonjakan penggunaan token atau panggilan API yang tidak dijangka mungkin menandakan gelung, perintah yang salah konfigurasi atau cubaan semula yang berlebihan.

Anda tidak perlu menguasai alat pemerhatian serta-merta. Perkara utama ialah aplikasi AI mempunyai lapisan tingkah laku tambahan untuk dipantau, dan pemantauan terbina dalam azd (`azd monitor`) memberikan titik permulaan untuk menyiasat kedua-dua lapisan.

---

## Amalan Terbaik Keselamatan

### 1. Model Keselamatan Sifar Kepercayaan

**Strategi Pelaksanaan**:
- Tiada komunikasi antara perkhidmatan tanpa pengesahan
- Semua panggilan API menggunakan identiti terurus
- Pengasingan rangkaian dengan titik akhir persendirian
- Kawalan akses keistimewaan minimum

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

### 2. Pengurusan Rahsia yang Selamat

**Corak Penyepaduan Key Vault**:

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

Berikan identiti runtime `Key Vault Secrets User` pada skop yang sesuai dan lampirkannya pada hos; `enableRbacAuthorization` sahaja tidak memberikan sebarang akses. Utamakan pengesahan identiti terurus OpenAI dengan `disableLocalAuth: true`. Rahsia kunci pilihan hanya sesuai untuk akaun yang sengaja diaktifkan dengan kunci, dan prinsipal peruntukan juga memerlukan kebenaran untuk menulis rahsia.

### 3. Keselamatan Rangkaian

**Konfigurasi Titik Akhir Persendirian**:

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

Titik akhir persendirian juga memerlukan kumpulan zon DNS persendirian/pautan VNet dan penyepaduan VNet aplikasi. Titik akhir ini tidak menyekat akses awam secara automatik: lumpuhkan akses rangkaian awam akaun AI secara jelas selepas mengesahkan sambungan persendirian dan akses penggunaan.

## Prestasi dan Penskalaan

### 1. Strategi Penskalaan Automatik

**Penskalaan Automatik Container Apps**:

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

### 2. Strategi Pencachean

**Cache Redis untuk Respons AI**:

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

Azure Cache for Redis Basic/Standard/Premium sedang dalam [laluan persaraan](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Gunakan Azure Managed Redis untuk reka bentuk baharu serta SKU, identiti dan konfigurasi TLS yang didokumenkan, bukannya menyalin sumber legasi ini ke dalam sistem pengeluaran baharu. Baris rentetan sambungan ini ialah pemegang tempat yang tidak berfungsi, bukannya kelayakan. Bahagikan kunci cache mengikut kebenaran, model/arahan dan versi pencarian semula, serta tetapkan tempoh luput; cache dikongsi yang hanya menggunakan pertanyaan boleh mendedahkan data pengguna lain.

### 3. Pengimbangan Beban dan Pengurusan Trafik

**Application Gateway dengan WAF**:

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

Ini ialah sumber get laluan separa: penggunaan sebenar juga memerlukan subnet get laluan/konfigurasi IP, IP dan port bahagian hadapan, pendengar TLS/sijil, tetapan HTTP bahagian belakang/pemeriksaan, peraturan dan keutamaan penghalaan serta dasar WAF yang telah disemak. Nama hos TLS/SNI dan pengesahan mesti sepadan dengan bahagian belakang Container App.

## 💰 Pengoptimuman Kos

### 1. Saiz Sumber yang Sesuai

**Konfigurasi Khusus Persekitaran**:

Nama-nama ini ialah **input templat tersuai ilustrasi**, bukannya tetapan AZD automatik. Petakan setiap satunya ke dalam `infra/main.parameters.json`/konfigurasi Bicep dan hos terlebih dahulu. Contohnya, sampel RAG menggunakan `AZURE_SEARCH_SERVICE_SKU` dan `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, bukannya nama generik di bawah. Berikan memori Container Apps unit yang disokong seperti `1Gi` dalam sumber sebenar. Gunakan perubahan infrastruktur dengan `azd up` atau `azd provision`; `azd deploy` sahaja tidak menggunakan perubahan Bicep.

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

### 2. Pemantauan Kos dan Belanjawan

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

Gantikan penerima contoh dan semak kebenaran/skop. Amaran belanjawan menggunakan data pengebilan tertangguh dan tidak menguatkuasakan had perbelanjaan.

### 3. Pengoptimuman Penggunaan Token

**Pengurusan Kos OpenAI**:

Ini hanyalah heuristik berasaskan aksara untuk pratonton UI, **bukannya** pengesah had token model. Kod pengeluaran mesti menggunakan tokeniser yang sesuai dengan model yang digunakan dan mengambil kira arahan sistem, skema alat, sejarah dan belanjawan output. Tolak mesej pengguna yang terlalu besar dan bukannya memendekkannya secara senyap.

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

## Pemantauan dan Kebolehcerapan

### 1. Application Insights yang Menyeluruh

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

### 2. Pemantauan Khusus AI

**Papan Pemuka Tersuai untuk Metrik AI**:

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

JSON ini ialah lakaran yang ditakrifkan oleh aplikasi, bukannya skema papan pemuka portal Azure yang boleh diimport. Pertanyaan kos/token memerlukan aplikasi anda mengeluarkan metrik tersuai yang sama tepat; metrik ini tidak dicipta oleh AZD. Sesuaikan penapis kebergantungan untuk titik akhir model sebenar anda/nama span.

### 3. Pemeriksaan Kesihatan dan Pemantauan Masa Aktif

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

## Pemulihan Bencana dan Ketersediaan Tinggi

Ujian sebelumnya mengandaikan sumber App Service `webApp` dan Application Insights sedia ada. Ujian ketersediaan standard dikenakan caj dan memerlukan titik akhir yang boleh dicapai; aplikasi yang hanya menggunakan rangkaian persendirian memerlukan reka bentuk pemantauan persendirian yang sesuai. Ujian ping URL tidak lagi disokong; gunakan [ujian ketersediaan standard](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Penggunaan Berbilang Rantau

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

Pemboleh ubah persekitaran tidak menentukan lokasi sumber. IaC mesti menyediakan hos serantau yang berasingan dan mengikat setiap perkhidmatan dengan teg `resourceName` atau `azd-service-name` . Contoh Traffic Manager ialah topologi App Service yang **berasingan** (`primaryAppService`/`secondaryAppService`), bukannya penghalaan untuk pengisytiharan Container Apps. Container Apps memerlukan titik akhir luaran yang dikonfigurasi dengan sewajarnya/front door, TLS/penghalaan domain tersuai dan pemeriksaan kesihatan.

### 2. Sandaran dan Pemulihan Data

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

Vault itu sendiri tidak menyandarkan apa-apa. Konfigurasikan **dasar dan tika sandaran yang disokong khusus untuk beban kerja**, kebenaran sumber, tempoh pengekalan dan ujian pemulihan menggunakan [matriks sokongan Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix). Tiada dasar Azure Backup generik untuk penggunaan model Azure OpenAI yang dihoskan. Simpan infrastruktur/dan definisi penggunaan model dalam kawalan sumber; lindungi dokumen yang dimuat naik, data aplikasi dan artifak penalaan halus menggunakan ciri sandaran/dan eksport yang disokong oleh setiap perkhidmatan asas. Takrifkan dan uji RPO/dan RTO secara jelas.

## Penyepaduan DevOps/dan CI/CD

### 1. Aliran Kerja GitHub Actions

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

Ini ialah **bahagian aliran kerja untuk ujian sahaja** dan mengandaikan anda telah mencipta `requirements.txt`, `tests/`, serta dua skrip keselamatan. Tambahkan tugas peruntukan/dan penggunaan OIDC yang disahkan daripada [CI/Konfigurasi Saluran Paip CD](#cicd-pipeline-configuration), dengan `needs: test`, pencetus tolak yang dipercayai/dan pencetus manual, serta persekitaran GitHub yang dilindungi. Jangan gunakan kod permintaan tarik yang tidak dipercayai dengan kelayakan awan. Runner baharu tiada persekitaran AZD setempat yang dipilih; bekalkan input persekitaran/langganan/dan lokasi serta gunakan `azd auth login`, bukan hanya `azure/login`.

### 2. Pengesahan Infrastruktur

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

Jangkaan: kod keluar sifar dan mesej selesai hanya apabila semua jenis yang dijangka wujud dan penggunaan model yang dinamakan telah disediakan. Ini memeriksa inventori/keadaan peruntukan, **bukannya** kesihatan sumber, topologi tepat, RBAC, kebolehcapaian rangkaian atau tingkah laku model. Sesuaikan jenis yang dijangka dengan seni bina anda, kemudian jalankan ujian kesediaan aplikasi berasingan yang disahkan.

## Senarai Semak Kesediaan Pengeluaran

### Keselamatan ✅
- [ ] Semua perkhidmatan menggunakan identiti terurus
- [ ] Rahsia disimpan dalam Key Vault
- [ ] Titik akhir persendirian dikonfigurasikan
- [ ] Kumpulan keselamatan rangkaian dilaksanakan
- [ ] RBAC dengan keistimewaan minimum
- [ ] WAF didayakan pada titik akhir awam

### Prestasi ✅
- [ ] Penskalaan automatik dikonfigurasikan
- [ ] Pencachean dilaksanakan
- [ ] Pengimbangan beban disediakan
- [ ] CDN untuk kandungan statik
- [ ] Pengumpulan sambungan pangkalan data
- [ ] Pengoptimuman penggunaan token

### Pemantauan ✅
- [ ] Application Insights dikonfigurasikan
- [ ] Metrik tersuai ditakrifkan
- [ ] Peraturan amaran disediakan
- [ ] Papan pemuka dicipta
- [ ] Pemeriksaan kesihatan dilaksanakan
- [ ] Dasar pengekalan log

### Kebolehpercayaan ✅
- [ ] Penggunaan berbilang rantau
- [ ] Pelan sandaran dan pemulihan
- [ ] Pemutus litar dilaksanakan
- [ ] Dasar cubaan semula dikonfigurasikan
- [ ] Degradasi beransur-ansur
- [ ] Titik akhir pemeriksaan kesihatan

### Pengurusan Kos ✅
- [ ] Amaran belanjawan dikonfigurasikan
- [ ] Saiz sumber yang sesuai
- [ ] Diskaun pembangunan/dan ujian digunakan
- [ ] Instans terpelihara dibeli
- [ ] Papan pemuka pemantauan kos
- [ ] Semakan kos berkala

### Pematuhan ✅
- [ ] Keperluan penempatan data dipenuhi
- [ ] Pengelogan audit didayakan
- [ ] Dasar pematuhan digunakan
- [ ] Garis dasar keselamatan dilaksanakan
- [ ] Penilaian keselamatan berkala
- [ ] Pelan tindak balas insiden

## Penanda Aras Prestasi

### Sasaran Pengeluaran Ilustrasi

Ini ialah SLO contoh untuk dirundingkan dan diuji beban, bukannya penanda aras atau jaminan yang diukur. Kependaman respons bergantung pada model/panjang output; perbelanjaan token bulanan bergantung pada trafik dan harga, bukan bilangan token sahaja.

| Metrik | Sasaran | Pemantauan |
|--------|--------|------------|
| **Masa Respons** | < 2 saat | Application Insights |
| **Ketersediaan** | 99.9% | Pemantauan masa aktif |
| **Kadar Ralat** | < 0.1% | Log aplikasi |
| **Perbelanjaan Model** | < $500/bulan (belanjawan contoh) | Pengurusan kos |
| **Pengguna Serentak** | 1000+ | Ujian beban |
| **Masa Pemulihan** | < 1 jam | Ujian pemulihan bencana |

### Ujian Beban

Berikut ialah lakaran antara muka untuk skrip ujian beban **anda mesti melaksanakan**; repositori ini tidak menyediakan `scripts/load_test.py`. Tentukan muatan permintaan, pengesahan, beban kerja yang mewakili, latensi persentil/pengesahan ralat dan had perbelanjaan dalam alat ujian beban pilihan anda sebelum menjalankannya:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Amalan Terbaik Komuniti

Berdasarkan maklum balas komuniti Discord Microsoft Foundry:

### Cadangan Utama daripada Komuniti:

1. **Mulakan Kecil, Tingkatkan Secara Beransur-ansur**: Mulakan dengan SKU asas dan tingkatkan berdasarkan penggunaan sebenar
2. **Pantau Segala-galanya**: Sediakan pemantauan menyeluruh sejak hari pertama
3. **Automatikkan Keselamatan**: Gunakan infrastruktur sebagai kod untuk keselamatan yang konsisten
4. **Uji dengan Teliti**: Sertakan ujian khusus AI dalam saluran paip anda
5. **Rancang Kos**: Pantau penggunaan token dan sediakan amaran belanjawan lebih awal

### Perangkap Lazim yang Perlu Dielakkan:

- ❌ Menyimpan kunci API dalam kod secara terus
- ❌ Tidak menyediakan pemantauan yang betul
- ❌ Mengabaikan pengoptimuman kos
- ❌ Tidak menguji senario kegagalan
- ❌ Melaksanakan tanpa pemeriksaan kesihatan

## Perintah dan Sambungan CLI AZD AI

AZD menyertakan set perintah dan sambungan khusus AI yang semakin berkembang untuk memperkemas aliran kerja AI pengeluaran. Alat ini merapatkan jurang antara pembangunan setempat dengan pelaksanaan pengeluaran bagi beban kerja AI.

> **Kemas kini Foundry GA (2026-11-09):** Pakej `microsoft.foundry` mencapai **1.0 / ketersediaan umum** pada [5 November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gunakan **`azd >= 1.37.0`** untuk aliran kerja ini. Semakan terdahulu terhadap `azd 1.37.2`, agents beta.23 dan evaluations beta.2 dikekalkan di bawah sebagai sejarah migrasi, bukannya versi pakej semasa. Ini ialah semakan sumber dokumentasi/, bukan pengesahan pelaksanaan langsung atau dakwaan bahawa setiap sambungan pilihan, API atau ciri pratonton berstatus GA.

### Sambungan AZD untuk AI

AZD menggunakan sistem sambungan untuk menambah keupayaan khusus AI. Pasang dan urus sambungan menggunakan:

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

**Sambungan AI yang tersedia:**

| Sambungan | Tujuan | Status |
|-----------|---------|--------|
| `microsoft.foundry` | Pakej meta yang memasang tujuh sambungan teras di bawah; tiada kumpulan perintah tersendiri | Pakej GA 1.0 |
| `azure.ai.agents` | `azd ai agent`: persediaan ejen, pelaksanaan setempat dan operasi | Disertakan; versi secara berasingan |
| `azure.ai.connections` | `azd ai connection`: sambungan projek | Disertakan; versi secara berasingan |
| `azure.ai.inspector` | `azd ai inspector`: UI Agent Inspector setempat | Disertakan; versi secara berasingan |
| `azure.ai.projects` | `azd ai project`: sumber projek dan pelaksanaan model | Disertakan; versi secara berasingan |
| `azure.ai.routines` | `azd ai routine`: jadual dan pencetus | Disertakan; versi secara berasingan |
| `azure.ai.skills` | `azd ai skill`: panduan tingkah laku yang boleh digunakan semula | Disertakan; versi secara berasingan |
| `azure.ai.toolboxes` | `azd ai toolbox`: koleksi alat berversi | Disertakan; versi secara berasingan |
| `azure.ai.evaluations` | Set data penilaian, penilai, kumpulan penilaian dan larian | Pemasangan berasingan/keluaran |
| `azure.ai.dataset` | Pendaftaran dan pemversian set data | Pemasangan berasingan/keluaran |
| `azure.ai.finetune` | Penalaan halus model Foundry | Pemasangan berasingan/keluaran |
| `azure.ai.models` | Model tersuai Foundry | Pemasangan berasingan/keluaran |

Memasang `azure.ai.agents` secara berasingan masih disokong dan memasang kebergantungannya; pakej ialah pilihan lalai kursus untuk aliran kerja GA. Status GA pakej tidak menjamin status keluaran bagi semua ciri pilihan komponennya. Lihat [pemaketan dan pengesahan sambungan](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) dan semak bantuan perintah yang dipasang sebelum menggunakannya.

> Naik taraf CLI teras dahulu menggunakan `azd update` atau kaedah kemas kini pemasangan yang [sesuai/untuk pemasangan](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), kemudian jalankan `azd ext upgrade microsoft.foundry`. Kemas kini evaluations yang dipasang secara berasingan mengikut keperluan menggunakan `azd ext upgrade azure.ai.evaluations`. Tiada perintah teras `azd upgrade` . Rekod dan semak sambungan yang mempunyai versi tersendiri dalam automasi pengeluaran; naik taraf tidak memindahkan konfigurasi lama secara automatik.

### Perubahan dan Pembaikan Keluaran Terkini

| Keluaran | Perubahan untuk kursus ini |
|---------|------------------------------|
| `microsoft.foundry` GA 1.0 (2026-11-05) | Gunakan pakej tujuh sambungan secara lalai, kekalkan tetapan/pelaksanaan ejen dalam `azure.yaml`, uji secara setempat dengan Agent Inspector dan muat naik kod untuk binaan Foundry jarak jauh. Pasang evaluations secara berasingan dan pasang semula sambungan yang diperlukan pada pelaksana CI. |
| `azd 1.37.0` | Menambah API pratonton pelaksanaan yang stabil dan membaiki suntingan sambungan yang menulis semula tetapan `azure.yaml` yang tidak berkaitan. |
| `azd 1.37.1` | Membaiki penyebaran Ctrl+C merentas sambungan dan membezakan pembatalan/daripada tamat masa dalam kegagalan umum. |
| `azd 1.37.2` | Memperbaik pengesahan penyediaan: amaran kritikal secara lalai **Tidak**, menyebabkan kegagalan tanpa pengesahan dalam larian tanpa pengawasan, dan pembatalan melangkau cangkuk selepas penyediaan. Turut membaiki nilai persekitaran yang tidak diselesaikan dalam senarai penolakan Deployment Stacks apabila ciri alfa itu diaktifkan. |
| Agents `beta.22` | Memindahkan penilaian kepada `azd ai eval`, menukar pengoptimuman kepada API v1 GA, memerlukan bentuk jamak `toolboxes`, dan mengasingkan pilihan ikut serta pratonton untuk managed-harness, suara dan pelaksanaan jangka panjang. Membaiki pemilihan model khusus persekitaran dan pengesahan toolbox. |
| Agents `beta.23` | Mendedahkan `init --harness`; membaiki output jawapan A2A 0.3, laluan prompt-agent yang tidak sah/modul merentas lapisan infrastruktur, diagnostik tamat masa pengaktifan dan amaran RBAC pembangun yang dikekalkan. |
| Evaluations `beta.2` | Memerlukan konfigurasi penilaian camelCase, menambah pengarang perbualan simulasi statik/serta sumber fail setempat yang dinyatakan secara jelas, dan membaiki identiti set data/pengendalian versi, bilangan gerbang kualiti dan diagnostik larian yang gagal. |

Tamat masa pengaktifan ejen tidak **membuktikan** kegagalan pelaksanaan: periksa versi yang dicuba dan statusnya sebelum mencuba semula. Amaran RBAC pembangun mungkin kekal walaupun penyediaan berjaya; selesaikan akses yang tiada sebelum membuat seruan sebagai pembangun itu.

Baris beta di atas menerangkan pembaikan terdahulu dan sempadan migrasi, bukannya keperluan untuk mengunci projek baharu pada versi tersebut.

Sumber: [Pengumuman Foundry GA](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [Keluaran AZD](https://github.com/Azure/azure-dev/releases), [keluaran agents beta.23](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [migrasi agents beta.22](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), dan [keluaran evaluations beta.2](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Apakah sambungan `skills` dan `connections` yang digabungkan?**

Sambungan ini dipasang bersama pakej teras tetapi mempunyai tujuan yang berbeza:

- **`azure.ai.skills`** — **skill** ialah pakej panduan tingkah laku yang boleh digunakan semula oleh ejen. Kongsi arahan yang telah disemak antara ejen dan bukannya menyalinnya. Skill tidak melaksanakan alat atau memberikan akses kepada data dengan sendirinya; gunakan toolbox dan kod aplikasi untuk pelaksanaan alat.
- **`azure.ai.connections`** — **connection** ialah pautan terurus daripada projek Foundry anda kepada sumber luaran yang diperlukan oleh ejen—sumber data (seperti Azure AI Search), titik akhir alat atau perkhidmatan lain. Connections memusatkan *tempat* dan *cara* ejen mengakses data, supaya kelayakan dan titik akhir disimpan di satu tempat yang ditadbir dan bukannya tersebar dalam kod.

Anda tidak perlu mengkonfigurasi setiap keupayaan yang digabungkan untuk melaksanakan ejen pertama anda. Gunakan skills apabila ejen berkongsi panduan tingkah laku dan connections apabila ejen berkongsi sumber luaran.

### Memulakan Projek Ejen dengan `azd ai agent init`

Perintah `azd ai agent init` menjana rangka projek ejen Microsoft Foundry. Untuk contoh pelaksanaan kod yang boleh dijalankan menggunakan Python 3.13+ dan uv semasa, ikuti [panduan ejen terhos GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Perintah di bawah pula menunjukkan cara menggunakan **templat projek semasa** anda sendiri `azure.yaml` ; templat setempat yang dinamakan tidak disediakan oleh kursus ini:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Bendera utama:**

| Bendera | Penerangan |
|------|-------------|
| `-t, --template` | Laluan atau URI GitHub yang disokong kepada dokumen `azure.yaml` projek |
| `-p, --project-id` | ID Projek Microsoft Foundry sedia ada untuk persekitaran azd anda |
| `-s, --src` | Direktori sumber untuk ejen yang dijana, atau direktori sasaran apabila menggunakan projek sedia ada |
| `--deploy-mode code` | Muat naik sumber untuk binaan Foundry jarak jauh dan bukannya membina bekas setempat |
| `--model-deployment` | Gunakan semula pelaksanaan model sedia ada yang dinamakan semasa pemulaan |
| `--kind` | Mulakan `hosted`, `prompt`, atau pratonton `prompt-voice` ejen |
| `--harness` | Harness pelaksanaan pilihan untuk `--kind prompt`; memerlukan pilihan ikut serta pratonton |
| `-e, --environment` | Persekitaran azd yang hendak digunakan |

`--manifest`/`-m` ialah alias yang tidak lagi digunakan bagi `--template`/`-t`; menamakan semula bendera tidak menukar manifes lama menjadi dokumen projek semasa. `--host containerapp` bukan bendera agent-init semasa. Untuk aplikasi Container Apps biasa, gunakan `azd init --template` dengan templat yang mengisytiharkan `host: containerapp`.

Bagi projek sedia ada yang mempunyai tepat satu `azure.ai.project` perkhidmatan, `azd ai agent add support-agent --file ./agents/support-agent.yaml` menambah atau mengemas kini takrif ejen secara langsung tanpa membuat penyediaan atau pelaksanaan. Perintah runtime menolak takrif AgentManifest tersirat `agent.yaml`/lama dan perkhidmatan bersarang `config:` ; pindahkannya kepada perkhidmatan `azure.ai.agent` semasa. Apabila init memaparkan langkah seterusnya `cd` , jalankannya sebelum `azd up`: init tidak mengubah direktori shell anda.

**Petua pengeluaran**: Gunakan `--project-id` untuk menyambung terus kepada projek Foundry sedia ada, supaya kod ejen dan sumber awan anda dipautkan sejak awal.

#### Ciri Pratonton Pilihan

Managed harness, suara dan seruan jangka panjang dilumpuhkan secara berasingan secara lalai. Tetapkan hanya suis untuk ciri yang anda perlukan dalam persekitaran proses **shell/atau proses CI**, dengan `azd env set`:

| Ciri | Pemboleh ubah persekitaran proses |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Suara (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Seruan jangka panjang | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Contohnya, gunakan `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` dalam Bash atau `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` dalam PowerShell sebelum menjalankan perintah yang berkaitan. Satu suis tidak mengaktifkan ciri yang lain. Lihat [README agents yang dikeluarkan](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) untuk semua suis pratonton dan hadnya.

### Mengurus Kitar Hayat Ejen

Sambungan `azure.ai.agents` pakej ini menyokong pengujian setempat dan operasi ejen yang telah dilaksanakan. Pasang `azure.ai.evaluations` secara berasingan untuk mengukur kualiti:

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

**Gambaran ringkas kitar hayat:**

| Peringkat | Perintah | Kegunaan pengeluaran |
|-------|---------|----------------|
| Ujian setempat | `azd ai agent run`, kemudian `azd ai agent invoke --local "Test prompt"` | Periksa permintaan dan respons sebelum pelaksanaan; panggilan model Azure masih dikenakan caj |
| Laksanakan | `azd deploy` | Dalam mod kod, bina sumber yang dimuat naik dari jauh dalam Foundry |
| Uji | `azd ai agent invoke` | Sahkan respons dan ukur latensi sebelum keluaran |
| Diagnosis | `azd ai agent doctor`, `azd ai agent monitor --follow` | Semak persediaan/kebenaran dan strim log ejen |
| Periksa | `azd ai agent endpoint show` | Semak pengesahan titik akhir/konfigurasi; kesan perubahan yang merosakkan lebih awal |
| Ukur | `azd ai eval init`, `generate`, `run start` | Takrifkan, laksanakan dan jalankan penilaian yang boleh diulang |
| Perbaik | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Gunakan semula penilaian yang serasi untuk mengoptimumkan ejen |
| Pulihkan | `azd ai agent code download` | Dapatkan semula sumber tepat yang telah dilaksanakan untuk audit/dan undur kembali |
| Tamatkan | `azd ai agent delete --force` | Runtuhkan ejen dan versinya dengan bersih |

> Jalankan `azd ai agent --help` untuk memeriksa perintah dalam versi yang dipasang. Pakej ini berstatus GA; ciri pratonton yang dikawal secara berasingan masih perlu diaktifkan secara pilihan. Sebelum pembersihan, bezakan pemadaman ejen daripada pemadaman projek: `azd down` memadamkan kumpulan sumber projek yang baru dibuat, tetapi membiarkan sumber projek yang digunakan semula kekal. Ikuti [panduan pembersihan](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` menyokong ejen terhos, prompt dan suara, tetapi kemas kini titik akhir hanya tersedia untuk ejen terhos; ejen aliran kerja tidak disokong. Muat turun kod dan contoh penamatan ejen terhos di atas bukan operasi umum untuk setiap jenis ejen.

#### Migrasi Penilaian dan Pemeriksaan Kualiti

Bermula dengan agents **1.0.0-beta.22 (2026-10-23)**, perintah `azd ai agent eval` warisan memberikan panduan migrasi dan bukannya aliran kerja penilaian terdahulu. Jangan salin `eval generate --dataset ...` contoh lama: penilaian kini berada di bawah **`azd ai eval`**.

Dalam projek ejen yang telah dimulakan, sahkan pengesahan dengan `azd auth login`, sahkan persekitaran yang dipilih/projek Foundry, dan pasang `azure.ai.evaluations`. Model hakim perlu digunakan untuk pemarkahan berasaskan model; penjanaan dan simulasi perbualan mungkin memerlukan pilihan model tersendiri dan dikenakan caj tambahan.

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

Untuk contoh dalam pengumuman GA, pilih **Set data dan penilai** dan **Turn** semasa penjanaan, kemudian pilih aset yang telah disemak dan model hakim semasa pemulaan. Ikuti langkah seterusnya yang dipaparkan dan jangan anggap aset yang dijana telah didaftarkan. Anda juga boleh memulakan menggunakan set data sedia ada yang telah disemak/rubrik tanpa menjana data baharu. Konfigurasi penilaian biasanya disimpan dalam `evals/azure.eval.yaml`, dirujuk oleh `azure.ai.eval` perkhidmatan dalam `azure.yaml`. Kekunci menggunakan **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); kekunci konfigurasi snake_case lama ditolak. Laluan dalam konfigurasi yang dirujuk ditentukan secara relatif kepada fail itu, bukan akar repositori.

Untuk penilaian perbualan, pilih **statik** untuk menilai transkrip yang telah lengkap tanpa memanggil ejen, atau **simulasi** untuk menjana perbualan daripada benih senario. Simulasi memerlukan sasaran ejen, model simulator dan pilihan model hakim yang berasingan. Untuk arahan tanpa pengawasan, berikan input yang disenaraikan oleh `azd ai eval init --help` dan `azd ai eval generate --help`; jangan anggap model penjanaan turut digunakan sebagai hakim atau simulator.

Untuk CI, konfigurasikan dasar kualiti yang jelas menggunakan `azd ai eval run start --help` (`--fail-on`) dan anggap kod keluar hos bukan sifar sebagai kegagalan. Larian yang selesai tidak semestinya lulus penilaian kualiti. Semak baris yang gagal/ralat serta diagnostik; bilangan hasil yang hilang atau tidak konsisten bukan bukti kejayaan. Set data berdaftar mengekalkan identiti perkhidmatannya/versi; `--max-samples` tidak boleh memilih subset daripada set data berdaftar. Terbitkan set data yang lebih kecil dengan sengaja, atau gunakan sumber fail setempat yang disokong.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Gerbang kadar lulus menggunakan bilangan kes ujian yang lulus dibahagikan dengan jumlah kes ujian; baris yang gagal, mengalami ralat, dilangkau dan yang tidak lulus atas apa-apa sebab dikira sebagai tidak lulus. Jangan gabungkan gerbang dengan `--no-wait`, yang kembali sebelum keputusan tersedia.

#### Penghijrahan Konfigurasi Pengoptimuman

Pengoptimuman kini menggunakan API GA v1. Untuk menggunakan semula penilaian yang serasi **berasaskan set data pada peringkat giliran** daripada aliran kerja baharu:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` memilih penilaian; `--eval-config` memilih fail konfigurasinya (termasuk definisi berasaskan fail). `--config` sebaliknya menggunakan **permintaan API pengoptimuman kendiri** dalam YAML atau JSON. Jangan berikan ejen lama `eval.yaml` atau yang baharu `azure.eval.yaml` kepada `--config`, dan jangan gabungkan `--config` dengan `--eval`/`--eval-config`. Penilaian perbualan, berasaskan jejak atau simulasi tidak boleh saling menggantikan dengan pintasan pengoptimuman berasaskan set data; gunakan format permintaan pengoptimuman yang disokong untuk senario tersebut. Semak calon sebelum menggunakannya atau membuat deployment.

Lihat [rujukan penilaian bagi keluaran yang telah disemak](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) dan [sumber arahan pengoptimuman bagi keluaran yang telah disemak](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) untuk pilihan yang tepat.

#### Pratonton Deployment Ejen Terhos Baca Sahaja

Untuk persekitaran sedia ada yang terikat dengan Foundry dan mempunyai `azure.ai.agent` perkhidmatan bersatu sebanyak `kind: hosted`, bandingkan konfigurasi yang disokong sebelum membuat deployment:

```bash
azd deploy <service-name> --preview --no-prompt
```

Pratonton ini tidak membuat deployment ejen. Ia bukan perbezaan infrastruktur dan/keselamatan yang menyeluruh: ejen aliran kerja prompt/suara/konfigurasi lama dan sesetengah tetapan terhos tidak termasuk dalam skopnya. Hasil `unknown` bukan kelulusan untuk membuat deployment. Tiada arahan kendiri `azd ai agent deploy` atau arahan ejen `--dry-run` ; gunakan aliran kerja deployment teras.

### Model Context Protocol (MCP) dengan `azd mcp`

AZD menyertakan sokongan terbina dalam untuk pelayan MCP (Alpha), yang membolehkan ejen dan alatan AI berinteraksi dengan sumber Azure anda melalui protokol piawai:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

Pelayan MCP mendedahkan konteks projek azd anda—persekitaran, perkhidmatan dan sumber Azure—kepada alatan pembangunan berkuasa AI. Ini membolehkan:

- **Deployment berbantukan AI**: Membolehkan ejen pengekodan membuat pertanyaan tentang keadaan projek anda dan mencetuskan deployment
- **Penemuan sumber**: Alatan AI boleh menemui sumber Azure yang digunakan oleh projek anda
- **Pengurusan persekitaran**: Ejen boleh bertukar antara persekitaran dev/staging/dan production

### Penjanaan Infrastruktur dengan `azd infra generate`

Untuk beban kerja AI produksi, anda boleh menjana dan menyesuaikan Infrastruktur sebagai Kod dan bukannya bergantung pada peruntukan automatik:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Sokongan bergantung pada projek/hos dan penyedia yang dipasang; ini bukan arahan kejuruteraan songsang umum untuk sumber Azure sewenang-wenangnya atau jaminan bahawa Bicep dan Terraform kedua-duanya akan dijana. Jalankan `azd infra generate --help` dan periksa format yang dijana. Jika disokong, menulis IaC ke cakera membolehkan anda:
- Menyemak dan mengaudit infrastruktur sebelum deployment
- Menambah dasar keselamatan tersuai (peraturan rangkaian, titik akhir persendirian)
- Mengintegrasikan dengan proses semakan IaC sedia ada
- Mengawal versi perubahan infrastruktur secara berasingan daripada kod aplikasi

### Cangkuk Kitar Hayat Produksi

Cangkuk AZD membolehkan anda menyuntik logik tersuai pada setiap peringkat kitar hayat deployment—penting untuk aliran kerja AI produksi:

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

**Cangkuk produksi yang disyorkan untuk beban kerja AI:**

| Cangkuk | Kegunaan |
|------|----------|
| `preprovision` | Mengesahkan kuota langganan bagi kapasiti model AI |
| `postprovision` | Mengesahkan sambungan persendirian dan output sumber yang diperlukan |
| `predeploy` | Menjalankan ujian keselamatan AI, mengesahkan templat prompt |
| `postdeploy` | Menguji respons ejen dan mengesahkan sambungan model |

### Konfigurasi Aliran Kerja/CI/CD

Mula-mula sahkan projek secara setempat dan lengkapkan `azd up`yang berjaya. Kemudian gunakan `azd pipeline config` untuk menyambungkannya kepada GitHub Actions atau Azure Pipelines dengan pengesahan Azure yang selamat:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Arahan ini:
- Mencipta atau mengkonfigurasi identiti saluran paip; semak skop peranan yang dijana dan/keizinannya, dan jangan anggap ia mematuhi keistimewaan minimum
- Mengkonfigurasi kelayakan bersekutu (tanpa rahsia tersimpan)
- Menjana atau mengemas kini fail definisi saluran paip anda
- Menetapkan pemboleh ubah persekitaran yang diperlukan dalam sistem/CI/CD anda

#### Langkah demi langkah: aliran kerja GitHub Actions pertama anda

Berikut ialah panduan lengkap daripada projek azd yang berfungsi hingga deployment automatik pada setiap tolakan.

**1. Pastikan projek anda berada di GitHub**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Jalankan konfigurasi saluran paip**

```bash
azd pipeline config --provider github
```

azd akan, secara interaktif:
- Bertanya langganan dan persekitaran Azure yang hendak digunakan
- Mencipta pendaftaran **aplikasi Entra + prinsipal perkhidmatan** untuk saluran paip
- Menyediakan **kelayakan bersekutu (OIDC)**—supaya GitHub mengesahkan identiti kepada Azure menggunakan token berjangka pendek dan **tiada rahsia disimpan**
- Menolak **pemboleh ubah** yang diperlukan ke repositori GitHub anda (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Fahami aliran kerja yang dijana**

Untuk templat yang disokong, konfigurasikan/dan semak `.github/workflows/azure-dev.yml`. Contoh Foundry berikut mengekalkan checkout, log masuk OIDC dan tetapan persekitaran sasaran serta memasang himpunan GA bersama penilaian pada pelaksana. Tambahkan rantaian alat aplikasi dan keperluan penyedia infrastrukturnya; untuk Terraform, kekalkan langkah persediaan, keadaan jauh dan pengesahan yang dijana. Pilih dan tetapkan versi AZD yang telah disemak, sekurang-kurangnya 1.37.0; petikan ini menggunakan versi minimum dalam pengumuman.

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

Langkah penilaian memerlukan `evals/azure.eval.yaml`yang telah dikomitkan, rujukan perkhidmatannya dalam `azure.yaml`, aset ujian bukan rahsia yang telah disemak serta akses saluran paip kepada set data, penilai dan deployment model yang dirujuk. Konfigurasikan penilaian `quality` sebelum mendayakan langkah ini; keluarkan kedua-dua langkah dan pemasangan penilaian jika projek anda tidak menggunakannya. Larian yang selesai sahaja bukan gerbang kualiti: contoh ini mensyaratkan sekurang-kurangnya 90% daripada semua kes lulus.

Gunakan persekitaran AZD yang berasingan dan kelulusan yang sesuai bagi setiap peringkat. Kumpulan konkurensi hanya menyusun aliran kerja ini, bukan alatan atau repositori lain yang mengemas kini ejen yang sama. Berikan keizinan sumber dan Foundry yang diperlukan kepada identiti saluran paip, dan simpan sebarang kelayakan masa jalan yang diperlukan dalam rahsia, bukan dalam konfigurasi yang dikomitkan. Lihat [Foundry CI yang lengkap/panduan CD](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) untuk keperluan khusus penyedia.

**4. Sahkan ia berfungsi**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Buka tab **Actions** dalam repositori GitHub anda dan perhatikan aliran kerja berjalan `azd provision` dan `azd deploy` secara automatik.

> **Sebab kelayakan bersekutu penting:** saluran paip lama menyimpan rahsia klien dalam GitHub. Kelayakan bersekutu OIDC menghapuskan rahsia itu sepenuhnya—GitHub meminta token berjangka pendek semasa masa jalan, yang lebih selamat serta tidak perlu diputar atau berisiko bocor. Ini ialah tetapan lalai yang `azd pipeline config` disediakan oleh.

> **Rahsia berbanding pemboleh ubah:** pengecam yang tidak sensitif (`AZURE_CLIENT_ID`, dll.) diletakkan dalam **pemboleh ubah**. Jika aplikasi anda benar-benar memerlukan rahsia semasa binaan, tambahkannya sebagai **rahsia** GitHub dan rujuknya menggunakan `${{ secrets.NAME }}`—tetapi utamakan Key Vault + identiti terurus semasa masa jalan (lihat [Bab 3](../chapter-03-configuration/authsecurity.md)).

**Aliran kerja produksi dengan konfigurasi saluran paip:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Langkah demi langkah: Azure DevOps Pipelines

Lebih suka Azure DevOps berbanding GitHub Actions? azd menyokongnya secara natif dengan `azdo` penyedia. Alirannya hampir sama—azd menjana fail saluran paip, mencipta sambungan perkhidmatan dan menyediakan pengesahan.

**1. Pastikan anda mempunyai projek Azure DevOps**

Anda memerlukan organisasi dan projek di `https://dev.azure.com/<your-org>`. Jana Token Akses Peribadi (PAT) dengan skop **Build (Read & execute)**, **Code (Read & write)**, serta **Service Connections (Read, query & manage)** —azd akan meminta token itu daripada anda.

**2. Konfigurasikan saluran paip**

```bash
azd pipeline config --provider azdo
```

azd akan:
- Meminta organisasi dan projek Azure DevOps anda
- Mencipta (atau menggunakan semula) satu **sambungan perkhidmatan** ke Azure menggunakan prinsipal perkhidmatan
- Mengkonfigurasikan **federasi identiti beban kerja (OIDC)** supaya tiada rahsia klien disimpan
- Mengkonfigurasikan definisi saluran paip (biasanya `.azdo/pipelines/azure-dev.yml`) daripada templat saluran paip projek

**3. Semak saluran paip yang dijana**

Gunakan saluran paip yang dijana untuk projek itu, termasuk langkah **sambungan perkhidmatan Azure dan pengesahan AZD**. Panduan rasmi [persediaan Azure Pipelines](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) menunjukkan petikan pemasang di bawah; ini hanya **pemasangan**, dan bukannya aliran kerja deployment yang disahkan dan boleh dijalankan:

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

Pasang sambungan Azure DevOps AZD jika tugas itu tidak tersedia dalam organisasi anda. Untuk kerja Foundry, sahkan AZD 1.37.0+ dan pasang `microsoft.foundry` pada pelaksana, serta `azure.ai.evaluations` apabila penilaian diperlukan. Jangan salin langkah `azd provision`/`azd deploy` shell tanpa pengesahan: konfigurasi sambungan perkhidmatan tidak melog masuk setiap proses ke AZD secara automatik. Ikuti log masuk OIDC dan konteks tugas yang dibenarkan daripada templat yang dijana, serta berikan persekitaran/langganan/lokasi yang dipilih.

**4. Dari mana datangnya pemboleh ubah**

azd menyimpan nilai persekitaran (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) sebagai **kumpulan pemboleh ubah** dalam Azure DevOps supaya saluran paip boleh membacanya. Anda boleh melihat dan mengeditnya di bawah **Pipelines → Library**.

> **Manfaat OIDC yang sama seperti GitHub:** penyedia `azdo` juga mengkonfigurasikan federasi identiti beban kerja secara lalai, jadi tiada rahsia klien disimpan dalam sambungan perkhidmatan—Azure DevOps menukar token berjangka pendek semasa masa jalan. Berikan `--auth-type client-credentials` hanya jika organisasi anda belum boleh menggunakan OIDC.

**5. Jalankannya**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Buka **Pipelines** dalam Azure DevOps untuk melihat `azd provision` dan `azd deploy` larian.

### Menambah Komponen dengan `azd add`

Tambah perkhidmatan Azure secara berperingkat kepada projek sedia ada:

```bash
# Add a new service component interactively
azd add
```

Ini amat berguna untuk mengembangkan aplikasi AI produksi—contohnya, menambah perkhidmatan carian vektor, titik akhir ejen baharu atau komponen pemantauan kepada deployment sedia ada.

## Sumber Tambahan

- **Rangka Kerja Azure Well-Architected**: [Panduan beban kerja AI](https://learn.microsoft.com/azure/well-architected/ai/)
- **Dokumentasi Microsoft Foundry**: [Dokumentasi rasmi](https://learn.microsoft.com/azure/ai-studio/)
- **Templat Komuniti**: [Azure Samples](https://github.com/Azure-Samples)
- **Komuniti Discord**: [#Saluran Azure](https://discord.gg/microsoft-azure)
- **Kemahiran Ejen untuk Azure**: [microsoft/github-copilot-for-azure di skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - Kemahiran ejen boleh guna semula untuk Azure AI, Foundry, deployment, pengoptimuman kos dan diagnostik. Pasang dalam editor anda:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Navigasi Bab:**
- **📚 Laman Utama Kursus**: [AZD For Beginners](../../README.md)
- **📖 Bab Semasa**: Bab 8 - Corak Produksi & Perusahaan
- **⬅️ Bab Sebelumnya**: [Bab 7: Penyelesaian Masalah](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Juga Berkaitan**: [Makmal Bengkel AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursus Selesai**: [AZD untuk Pemula](../../README.md)

**Ingat**: Beban kerja AI produksi memerlukan perancangan, pemantauan dan pengoptimuman berterusan yang teliti. Mulakan dengan corak ini dan sesuaikannya dengan keperluan khusus anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->