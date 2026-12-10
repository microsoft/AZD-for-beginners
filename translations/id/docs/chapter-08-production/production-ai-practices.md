# Praktik Terbaik untuk Beban Kerja AI Produksi dengan AZD

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 8 - Pola Produksi & Perusahaan
- **⬅️ Bab Sebelumnya**: [Bab 7: Pemecahan Masalah](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Juga Terkait**: [Lab Lokakarya AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 🎯 Kursus Selesai**: [AZD untuk Pemula](../../README.md)

## Ringkasan

Panduan ini menjelaskan pola desain AI produksi menggunakan Azure Developer CLI (AZD). Panduan ini merupakan referensi desain, bukan aplikasi yang dapat diterapkan atau sertifikasi produksi.

**Batasan contoh:** Kecuali dinyatakan secara eksplisit sebagai contoh lengkap, potongan Bicep mengasumsikan adanya parameter dan sumber daya yang dirujuk dari templat induk. Potongan ini tidak mencakup image host/paket, identitas, penetapan peran, DNS, output, dan integrasi wajib lainnya. Jalur layanan YAML serta skrip pengujian hook/merupakan file ilustrasi yang perlu dibuat di **aplikasi Anda sendiri**; dan tidak disediakan oleh kursus ini. Gunakan sampel AZD yang berfungsi sebagai dasar, kompilasi infrastruktur lengkap, lalu uji di lingkungan terisolasi sebelum digunakan di produksi.

## Tantangan Utama yang Ditangani

Kekhawatiran umum dalam produksi mencakup penerapan multi-layanan, pengelolaan identitas dan rahasia, penskalaan, pengendalian biaya, serta pemantauan. Tidak ada klaim mengenai prevalensi yang diukur di sini.

## Pola Arsitektur untuk AI Produksi

### Pola 1: Arsitektur AI Microservices

**Kapan digunakan**: Aplikasi AI kompleks dengan berbagai kemampuan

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

**Implementasi AZD**:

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

### Pola 2: Pemrosesan AI Berbasis Peristiwa

**Kapan digunakan**: Pemrosesan batch, analisis dokumen, alur kerja asinkron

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

Bagian ini membuat fragmen namespace, bukan hub, antrean, langganan, atau pemicu Function. Function yang dapat dijalankan juga memerlukan paket hosting, runtime/konfigurasi penyimpanan, identitas terpasang, RBAC, dan akses jaringan. Referensi Key Vault memerlukan izin untuk membaca rahasia; URL titik akhir itu sendiri bukan kredensial.

## Memahami Kesehatan Agen AI

Saat aplikasi web tradisional mengalami masalah, gejalanya sudah umum: halaman tidak dimuat, API mengembalikan kesalahan, atau penerapan gagal. Aplikasi bertenaga AI dapat mengalami semua masalah yang sama—tetapi juga dapat berperilaku keliru dengan cara yang lebih samar dan tidak menghasilkan pesan kesalahan yang jelas.

Bagian ini membantu Anda membangun model mental untuk memantau beban kerja AI agar tahu ke mana harus mencari saat ada sesuatu yang terasa tidak beres.

### Perbedaan Kesehatan Agen dengan Kesehatan Aplikasi Tradisional

Aplikasi tradisional juga dapat mengalami kegagalan kebenaran yang samar. Agen AI menambahkan kualitas respons yang nondeterministik ke persoalan ketersediaan dan kebenaran yang sudah ada. Pikirkan kesehatan agen dalam dua lapisan:

| Lapisan | Hal yang Dipantau | Lokasi Pemeriksaan |
|-------|--------------|---------------|
| **Kesehatan infrastruktur** | Apakah layanan berjalan? Apakah sumber daya sudah disediakan? Apakah titik akhir dapat dijangkau? | `azd monitor`, kesehatan sumber daya Azure Portal, log container/app |
| **Kesehatan perilaku** | Apakah agen merespons dengan akurat? Apakah respons tepat waktu? Apakah model dipanggil dengan benar? | Jejak Application Insights, metrik latensi panggilan model, log kualitas respons |

Kesehatan infrastruktur sudah familier—sama seperti untuk aplikasi azd apa pun. Kesehatan perilaku adalah lapisan baru yang diperkenalkan oleh beban kerja AI.

### Ke Mana Harus Mencari Saat Aplikasi AI Tidak Berperilaku Seperti yang Diharapkan

Jika aplikasi AI Anda tidak menghasilkan hasil yang diharapkan, berikut daftar pemeriksaan konseptual:

1. **Mulai dari hal mendasar.** Apakah aplikasi berjalan? Apakah aplikasi dapat menjangkau dependensinya? Periksa `azd monitor` dan kesehatan sumber daya seperti yang akan Anda lakukan untuk aplikasi apa pun.
2. **Periksa koneksi model.** Apakah aplikasi Anda berhasil memanggil model AI? Panggilan model yang gagal atau mengalami waktu habis adalah penyebab paling umum masalah aplikasi AI dan akan terlihat di log aplikasi Anda.
3. **Periksa input dan grounding dengan aman.** Jawaban yang keliru dapat disebabkan oleh retrieval, instruksi, keterbatasan model, atau eksekusi alat. Gunakan data diagnostik yang aksesnya dikendalikan dan telah disamarkan; jangan aktifkan pencatatan prompt/dan respons tanpa penyaringan di lingkungan produksi.
4. **Tinjau latensi respons.** Panggilan model AI lebih lambat daripada panggilan API pada umumnya. Jika aplikasi terasa lamban, periksa apakah waktu respons model meningkat—ini dapat menunjukkan pembatasan, batas kapasitas, atau kepadatan di tingkat wilayah.
5. **Perhatikan sinyal biaya.** Lonjakan penggunaan token atau panggilan API yang tidak terduga dapat menunjukkan adanya loop, prompt yang salah konfigurasi, atau percobaan ulang yang berlebihan.

Anda tidak perlu langsung menguasai alat observabilitas. Intinya, aplikasi AI memiliki lapisan perilaku tambahan yang perlu dipantau, dan pemantauan bawaan azd (`azd monitor`) memberi Anda titik awal untuk menyelidiki kedua lapisan.

---

## Praktik Terbaik Keamanan

### 1. Model Keamanan Zero Trust

**Strategi Implementasi**:
- Tidak ada komunikasi antarlayanan tanpa autentikasi
- Semua panggilan API menggunakan identitas terkelola
- Isolasi jaringan dengan titik akhir privat
- Kontrol akses dengan hak istimewa minimal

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

### 2. Pengelolaan Rahasia yang Aman

**Pola Integrasi Key Vault**:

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

Tetapkan identitas runtime `Key Vault Secrets User` pada cakupan yang sesuai dan pasang ke host; `enableRbacAuthorization` saja tidak memberikan akses apa pun. Utamakan autentikasi identitas terkelola OpenAI dengan `disableLocalAuth: true`. Rahasia kunci opsional hanya sesuai untuk akun yang memang sengaja diaktifkan dengan kunci, dan prinsipal penyediaan juga memerlukan izin untuk menulis rahasia.

### 3. Keamanan Jaringan

**Konfigurasi Titik Akhir Privat**:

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

Titik akhir privat juga memerlukan grup zona DNS privat/tautan VNet dan integrasi VNet aplikasi. Titik akhir tersebut tidak otomatis memblokir akses publik: nonaktifkan akses jaringan publik akun AI secara eksplisit setelah memvalidasi konektivitas privat dan akses penerapan.

## Performa dan Penskalaan

### 1. Strategi Penskalaan Otomatis

**Penskalaan Otomatis Container Apps**:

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

### 2. Strategi Caching

**Redis Cache untuk Respons AI**:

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

Azure Cache for Redis Basic/Standard/Premium sedang menuju [masa pensiun](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Gunakan Azure Managed Redis untuk desain baru beserta konfigurasi SKU, identitas, dan TLS yang terdokumentasi, alih-alih menyalin sumber daya lama ini ke sistem produksi baru. Baris connection string hanyalah placeholder yang tidak berfungsi, bukan kredensial. Pisahkan kunci cache berdasarkan otorisasi, model/instruksi, dan versi retrieval, serta tetapkan masa kedaluwarsa; cache bersama yang hanya menggunakan kueri dapat membocorkan data pengguna lain.

### 3. Penyeimbangan Beban dan Pengelolaan Lalu Lintas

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

Ini adalah sumber daya gateway parsial: penerapan nyata juga memerlukan subnet gateway/konfigurasi IP, IP dan port frontend, listener TLS/sertifikat, pengaturan HTTP backend/probe, aturan dan prioritas perutean, serta kebijakan WAF yang telah ditinjau. Nama host TLS/SNI dan autentikasi harus sesuai dengan backend Container App.

## 💰 Optimalisasi Biaya

### 1. Penentuan Ukuran Sumber Daya yang Tepat

**Konfigurasi Khusus Lingkungan**:

Nama-nama ini adalah **input templat kustom ilustratif**, bukan pengaturan AZD otomatis. Petakan masing-masing ke `infra/main.parameters.json`/Bicep dan konfigurasi host terlebih dahulu. Misalnya, sampel RAG menggunakan `AZURE_SEARCH_SERVICE_SKU` dan `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, bukan nama umum di bawah ini. Tetapkan memori Container Apps dengan satuan yang didukung, seperti `1Gi` pada sumber daya sebenarnya. Terapkan perubahan infrastruktur dengan `azd up` atau `azd provision`; `azd deploy` saja tidak menerapkan perubahan Bicep.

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

### 2. Pemantauan Biaya dan Anggaran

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

Ganti penerima contoh dan periksa izin/cakupan. Peringatan anggaran menggunakan data penagihan yang tertunda dan tidak memberlakukan batas pengeluaran.

### 3. Optimalisasi Penggunaan Token

**Manajemen Biaya OpenAI**:

Ini hanya heuristik berbasis karakter untuk pratinjau UI, **bukan** validator batas token model. Kode produksi harus menggunakan tokenizer yang sesuai dengan model yang diterapkan serta memperhitungkan instruksi sistem, skema alat, riwayat, dan anggaran output. Tolak pesan pengguna yang terlalu besar, alih-alih memotongnya tanpa pemberitahuan.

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

## Pemantauan dan Observabilitas

### 1. Application Insights yang Komprehensif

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

**Dasbor Kustom untuk Metrik AI**:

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

JSON ini adalah rancangan yang ditentukan aplikasi, bukan skema dasbor Azure portal yang dapat diimpor. Kueri/biaya token memerlukan aplikasi Anda untuk mengirim metrik kustom tersebut secara persis; metrik itu tidak dibuat oleh AZD. Sesuaikan filter dependensi dengan titik akhir model yang sebenarnya/nama span.

### 3. Pemeriksaan Kesehatan dan Pemantauan Uptime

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

Pengujian sebelumnya mengasumsikan adanya sumber daya App Service `webApp` dan Application Insights. Pengujian ketersediaan standar dikenai biaya dan memerlukan titik akhir yang dapat dijangkau; aplikasi khusus privat memerlukan desain pemantauan privat yang sesuai. Pengujian ping URL sudah tidak digunakan lagi; gunakan [pengujian ketersediaan standar](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Penerapan Multi-Wilayah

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

Variabel lingkungan tidak menentukan lokasi sumber daya. IaC harus menyediakan host regional yang berbeda dan mengikat setiap layanan dengan tag `resourceName` atau `azd-service-name` . Contoh Traffic Manager adalah **topologi App Service terpisah** (`primaryAppService`/`secondaryAppService`), bukan perutean untuk deklarasi Container Apps. Container Apps memerlukan titik akhir eksternal yang dikonfigurasi dengan tepat/front door, TLS/perutean domain kustom, dan probe kesehatan.

### 2. Pencadangan dan Pemulihan Data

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

Vault saja tidak mencadangkan apa pun. Konfigurasikan **kebijakan dan instans pencadangan yang didukung khusus untuk beban kerja**, izin sumber, retensi, dan pengujian pemulihan menggunakan [matriks dukungan Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix). Tidak ada kebijakan Azure Backup umum untuk penerapan model Azure OpenAI yang di-host. Simpan infrastruktur/definisi penerapan model di kontrol sumber; lindungi dokumen yang diunggah, data aplikasi, dan artefak penyempurnaan menggunakan fitur pencadangan/atau ekspor yang didukung oleh setiap layanan penyimpanan. Tentukan dan uji RPO/dan RTO secara eksplisit.

## Integrasi DevOps/dan CI/CD

### 1. Alur Kerja GitHub Actions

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

Ini adalah **bagian khusus pengujian** dari alur kerja dan mengasumsikan Anda telah membuat `requirements.txt`, `tests/`serta dua skrip keselamatan. Tambahkan pekerjaan penyediaan OIDC terautentikasi/penerapan dari [CI/Konfigurasi Pipeline CD](#cicd-pipeline-configuration), dengan `needs: test`, push tepercaya/pemicu manual, serta lingkungan GitHub yang dilindungi. Jangan menerapkan kode pull request yang tidak tepercaya dengan kredensial cloud. Runner baru tidak memiliki lingkungan AZD lokal yang dipilih; berikan input lingkungan/langganan/lokasi dan gunakan `azd auth login`, bukan hanya `azure/login`.

### 2. Validasi Infrastruktur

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

Hasil yang diharapkan: kode keluar nol dan pesan selesai hanya jika semua jenis yang diharapkan tersedia dan penerapan model bernama telah disediakan. Pemeriksaan ini memvalidasi inventaris/status penyediaan, **bukan** kesehatan sumber daya, topologi yang tepat, RBAC, keterjangkauan jaringan, atau perilaku model. Sesuaikan jenis yang diharapkan dengan arsitektur Anda, lalu lakukan pengujian kesiapan aplikasi terautentikasi secara terpisah.

## Daftar Periksa Kesiapan Produksi

### Keamanan ✅
- [ ] Semua layanan menggunakan identitas terkelola
- [ ] Rahasia disimpan di Key Vault
- [ ] Titik akhir privat dikonfigurasi
- [ ] Grup keamanan jaringan diterapkan
- [ ] RBAC dengan hak istimewa minimal
- [ ] WAF diaktifkan pada titik akhir publik

### Performa ✅
- [ ] Penskalaan otomatis dikonfigurasi
- [ ] Caching diterapkan
- [ ] Penyeimbangan beban disiapkan
- [ ] CDN untuk konten statis
- [ ] Pengumpulan koneksi database
- [ ] Optimalisasi penggunaan token

### Pemantauan ✅
- [ ] Application Insights dikonfigurasi
- [ ] Metrik kustom ditentukan
- [ ] Aturan peringatan disiapkan
- [ ] Dasbor dibuat
- [ ] Pemeriksaan kesehatan diterapkan
- [ ] Kebijakan retensi log

### Keandalan ✅
- [ ] Penerapan multi-wilayah
- [ ] Rencana pencadangan dan pemulihan
- [ ] Circuit breaker diterapkan
- [ ] Kebijakan percobaan ulang dikonfigurasi
- [ ] Degradasi yang terkendali
- [ ] Titik akhir pemeriksaan kesehatan

### Manajemen Biaya ✅
- [ ] Peringatan anggaran dikonfigurasi
- [ ] Ukuran sumber daya disesuaikan
- [ ] Diskon pengembangan/dan pengujian diterapkan
- [ ] Instans terpesan dibeli
- [ ] Dasbor pemantauan biaya
- [ ] Tinjauan biaya berkala

### Kepatuhan ✅
- [ ] Persyaratan residensi data terpenuhi
- [ ] Pencatatan audit diaktifkan
- [ ] Kebijakan kepatuhan diterapkan
- [ ] Baseline keamanan diterapkan
- [ ] Penilaian keamanan berkala
- [ ] Rencana respons insiden

## Tolok Ukur Performa

### Target Produksi Ilustratif

Ini adalah contoh SLO untuk dinegosiasikan dan diuji bebannya, bukan tolok ukur yang diukur atau jaminan. Latensi respons bergantung pada model/panjang output; pengeluaran token bulanan bergantung pada lalu lintas dan harga, bukan hanya jumlah token.

| Metrik | Target | Pemantauan |
|--------|--------|------------|
| **Waktu Respons** | < 2 detik | Application Insights |
| **Ketersediaan** | 99.9% | Pemantauan uptime |
| **Tingkat Kesalahan** | < 0.1% | Log aplikasi |
| **Pengeluaran Model** | < $500/bulan (anggaran contoh) | Manajemen biaya |
| **Pengguna Serentak** | 1000+ | 1000+ |
| **Waktu Pemulihan** | < 1 jam | Uji pemulihan bencana |

### Pengujian Beban

Berikut adalah sketsa antarmuka untuk skrip pengujian beban **Anda harus mengimplementasikannya**; repositori ini tidak menyediakan `scripts/load_test.py`Tentukan payload permintaan, autentikasi, beban kerja representatif, latensi persentil/assertion kesalahan, dan batas pengeluaran di alat pengujian beban pilihan Anda sebelum menjalankannya:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Praktik Terbaik Komunitas

Berdasarkan masukan dari komunitas Microsoft Foundry Discord:

### Rekomendasi Utama dari Komunitas:

1. **Mulai dari Skala Kecil, Tingkatkan Secara Bertahap**: Mulai dengan SKU dasar dan tingkatkan berdasarkan penggunaan aktual
2. **Pantau Semuanya**: Siapkan pemantauan menyeluruh sejak hari pertama
3. **Otomatiskan Keamanan**: Gunakan infrastruktur sebagai kode untuk keamanan yang konsisten
4. **Lakukan Pengujian Menyeluruh**: Sertakan pengujian khusus AI dalam pipeline Anda
5. **Rencanakan Biaya**: Pantau penggunaan token dan siapkan peringatan anggaran sejak dini

### Kesalahan Umum yang Harus Dihindari:

- ❌ Menyimpan kunci API secara hardcode dalam kode
- ❌ Tidak menyiapkan pemantauan yang tepat
- ❌ Mengabaikan optimalisasi biaya
- ❌ Tidak menguji skenario kegagalan
- ❌ Melakukan deployment tanpa pemeriksaan kesehatan

## Perintah dan Ekstensi AZD AI CLI

AZD menyertakan serangkaian perintah dan ekstensi khusus AI yang terus berkembang untuk menyederhanakan alur kerja AI produksi. Alat-alat ini menjembatani kesenjangan antara pengembangan lokal dan deployment produksi untuk beban kerja AI.

> **Pembaruan GA Foundry (2026-11-09):** Paket `microsoft.foundry` mencapai **1.0 / ketersediaan umum** pada [5 November 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Gunakan **`azd >= 1.37.0`** untuk alur kerja ini. Tinjauan sebelumnya tentang `azd 1.37.2`, agents beta.23, dan evaluations beta.2 disertakan di bawah sebagai riwayat migrasi, bukan versi paket saat ini. Ini adalah tinjauan/sumber dokumentasi, bukan validasi deployment langsung atau klaim bahwa setiap ekstensi opsional, API, atau fitur pratinjau telah mencapai GA.

### Ekstensi AZD untuk AI

AZD menggunakan sistem ekstensi untuk menambahkan kemampuan khusus AI. Pasang dan kelola ekstensi dengan:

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

**Ekstensi AI yang tersedia:**

| Ekstensi | Tujuan | Status |
|-----------|---------|--------|
| `microsoft.foundry` | Paket meta yang memasang tujuh ekstensi inti di bawah; tidak memiliki grup perintah sendiri | Paket GA 1.0 |
| `azure.ai.agents` | `azd ai agent`: penyiapan agen, eksekusi lokal, dan operasi | Disertakan; versinya dikelola secara terpisah |
| `azure.ai.connections` | `azd ai connection`: koneksi proyek | Disertakan; versinya dikelola secara terpisah |
| `azure.ai.inspector` | `azd ai inspector`: UI Agent Inspector lokal | Disertakan; versinya dikelola secara terpisah |
| `azure.ai.projects` | `azd ai project`: sumber daya proyek dan deployment model | Disertakan; versinya dikelola secara terpisah |
| `azure.ai.routines` | `azd ai routine`: jadwal dan pemicu | Disertakan; versinya dikelola secara terpisah |
| `azure.ai.skills` | `azd ai skill`: panduan perilaku yang dapat digunakan kembali | Disertakan; versinya dikelola secara terpisah |
| `azure.ai.toolboxes` | `azd ai toolbox`: kumpulan alat berversi | Disertakan; versinya dikelola secara terpisah |
| `azure.ai.evaluations` | Dataset evaluasi, evaluator, grup evaluasi, dan eksekusi | Pemasangan terpisah/rilis |
| `azure.ai.dataset` | Pendaftaran dan pemberian versi dataset | Pemasangan terpisah/rilis |
| `azure.ai.finetune` | Penyempurnaan model Foundry | Pemasangan terpisah/rilis |
| `azure.ai.models` | Model kustom Foundry | Pemasangan terpisah/rilis |

Memasang `azure.ai.agents` secara terpisah tetap didukung dan memasang dependensinya; paket ini menjadi pilihan default kursus untuk alur kerja GA. Status GA paket bukan jaminan status rilis secara menyeluruh untuk fitur opsional komponennya. Lihat [pengemasan dan verifikasi ekstensi](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) serta periksa bantuan perintah yang terpasang sebelum menggunakannya.

> Tingkatkan CLI inti terlebih dahulu dengan `azd update` atau metode [pemasangan/pembaruan](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), lalu jalankan `azd ext upgrade microsoft.foundry`. Perbarui evaluations yang dipasang secara terpisah sesuai kebutuhan dengan `azd ext upgrade azure.ai.evaluations`. Tidak ada perintah inti `azd upgrade` . Catat dan tinjau ekstensi yang versinya dikelola secara terpisah dalam otomatisasi produksi; peningkatan versi tidak otomatis memigrasikan konfigurasi lama.

### Perubahan dan Perbaikan Rilis Terbaru

| Rilis | Dampak perubahan bagi kursus ini |
|---------|------------------------------|
| `microsoft.foundry` GA 1.0 (2026-11-05) | Gunakan paket tujuh ekstensi sebagai default, dan simpan pengaturan deployment agent/di `azure.yaml`, uji secara lokal dengan Agent Inspector, lalu unggah kode untuk build Foundry jarak jauh. Pasang evaluations secara terpisah dan pasang kembali ekstensi yang diperlukan pada runner CI. |
| `azd 1.37.0` | Menambahkan API pratinjau deployment yang stabil dan memperbaiki perubahan ekstensi yang menulis ulang pengaturan `azure.yaml` yang tidak terkait. |
| `azd 1.37.1` | Memperbaiki penerusan Ctrl+C di seluruh ekstensi serta membedakan pembatalan/dari batas waktu umum. |
| `azd 1.37.2` | Meningkatkan validasi penyediaan: peringatan kritis secara default **Tidak**, gagal tanpa konfirmasi dalam eksekusi tanpa pengawasan, dan pembatalan melewati hook pascapenyediaan. Juga memperbaiki nilai lingkungan yang tidak terselesaikan dalam daftar penolakan Deployment Stacks saat fitur alfa tersebut diaktifkan. |
| Agents `beta.22` | Memigrasikan evaluasi ke `azd ai eval`, mengubah optimisasi ke API GA v1, mewajibkan `toolboxes`bentuk jamak, serta memisahkan opsi keikutsertaan pratinjau untuk managed-harness, voice, dan eksekusi jangka panjang. Memperbaiki pemilihan model khusus lingkungan dan autentikasi toolbox. |
| Agents `beta.23` | Mengekspos `init --harness`; memperbaiki keluaran jawaban A2A 0.3, jalur prompt-agent yang tidak valid/di seluruh lapisan infrastruktur, diagnostik batas waktu aktivasi, dan peringatan RBAC developer yang tetap muncul. |
| Evaluations `beta.2` | Mewajibkan konfigurasi evaluasi camelCase, menambahkan penulisan percakapan simulasi statis/dan sumber berkas lokal eksplisit, serta memperbaiki identitas dataset/penanganan versi, jumlah gerbang kualitas, dan diagnostik eksekusi yang gagal. |

Batas waktu aktivasi agent tidak **membuktikan** bahwa deployment gagal: periksa versi yang dicoba dan statusnya sebelum mencoba lagi. Peringatan RBAC developer mungkin tetap muncul meskipun penyediaan berhasil; atasi akses yang kurang sebelum menjalankan sebagai developer tersebut.

Baris beta di atas menjelaskan perbaikan dan batas migrasi sebelumnya, bukan persyaratan untuk mengunci proyek baru ke versi tersebut.

Sumber: [Pengumuman GA Foundry](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [Rilis AZD](https://github.com/Azure/azure-dev/releases), [rilis agents beta.23](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [migrasi agents beta.22](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), dan [rilis evaluations beta.2](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Apa itu ekstensi `skills` dan `connections` yang dipaketkan?**

Ekstensi ini dipasang bersama paket inti, tetapi memiliki tujuan yang berbeda:

- **`azure.ai.skills`** — Sebuah **skill** mengemas panduan perilaku yang dapat digunakan kembali untuk agent. Bagikan instruksi yang telah ditinjau di antara agent alih-alih menyalinnya. Skill tidak dengan sendirinya mengimplementasikan alat atau memberikan akses ke data; gunakan toolbox dan kode aplikasi untuk menjalankan alat.
- **`azure.ai.connections`** — Sebuah **koneksi** adalah tautan terkelola dari proyek Foundry Anda ke sumber daya eksternal yang diperlukan agent—sumber data (seperti Azure AI Search), endpoint alat, atau layanan lain. Koneksi memusatkan *di mana* dan *bagaimana* agent mengakses data, sehingga kredensial dan endpoint berada di satu tempat yang dikelola, bukan tersebar di dalam kode.

Anda tidak perlu mengonfigurasi setiap kemampuan dalam paket untuk men-deploy agent pertama Anda. Gunakan skill saat agent berbagi panduan perilaku, dan koneksi saat agent berbagi sumber daya eksternal.

### Menginisialisasi Proyek Agent dengan `azd ai agent init`

Perintah `azd ai agent init` membuat kerangka proyek agent Microsoft Foundry. Untuk contoh deployment kode yang dapat dijalankan dengan Python 3.13+ dan uv versi terkini, ikuti [panduan hosted-agent GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Sebaliknya, perintah di bawah ini menunjukkan cara mengadopsi **template proyek** Anda sendiri yang terkini `azure.yaml` ; template lokal yang disebutkan tidak disediakan oleh kursus ini:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Flag utama:**

| Flag | Deskripsi |
|------|-------------|
| `-t, --template` | Jalur atau URI GitHub yang didukung ke `azure.yaml` dokumen proyek |
| `-p, --project-id` | ID Proyek Microsoft Foundry yang sudah ada untuk lingkungan azd Anda |
| `-s, --src` | Direktori sumber untuk agent yang dibuat, atau direktori target saat mengadopsi proyek |
| `--deploy-mode code` | Unggah sumber untuk build Foundry jarak jauh, bukan membangun kontainer lokal |
| `--model-deployment` | Gunakan kembali deployment model bernama yang sudah ada selama inisialisasi |
| `--kind` | Inisialisasikan sebuah `hosted`, `prompt`, atau pratinjau `prompt-voice` agent |
| `--harness` | Harness eksekusi opsional untuk `--kind prompt`; memerlukan opsi keikutsertaan pratinjaunya |
| `-e, --environment` | Lingkungan azd yang akan digunakan |

`--manifest`/`-m` adalah alias usang untuk `--template`/`-t`; mengganti nama flag tidak mengubah manifes lama menjadi dokumen proyek terkini. `--host containerapp` bukan flag agent-init saat ini. Untuk aplikasi Container Apps biasa, gunakan `azd init --template` dengan template yang mendeklarasikan `host: containerapp`.

Untuk proyek yang sudah ada dengan tepat satu `azure.ai.project` layanan, `azd ai agent add support-agent --file ./agents/support-agent.yaml` menambahkan atau memperbarui definisi agent langsung tanpa melakukan penyediaan atau deployment. Perintah runtime menolak definisi AgentManifest implisit lama `agent.yaml`/dan service bertingkat; migrasikan definisi tersebut ke `config:` service terkini. Saat init mencetak langkah berikutnya `azure.ai.agent` , jalankan langkah tersebut sebelum `cd` : init tidak mengubah direktori shell Anda. `azd up`init tidak mengubah direktori shell Anda.

**Tips produksi**: Gunakan `--project-id` untuk terhubung langsung ke proyek Foundry yang sudah ada, sehingga kode agent dan sumber daya cloud Anda saling tertaut sejak awal.

#### Fitur Pratinjau Opsional

Managed harness, voice, dan pemanggilan jangka panjang dinonaktifkan secara terpisah secara default. Atur hanya sakelar untuk fitur yang Anda perlukan di lingkungan proses **shell/CI**, bukan dengan `azd env set`:

| Fitur | Variabel lingkungan proses |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Pemanggilan jangka panjang | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Misalnya, gunakan `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` di Bash atau `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` di PowerShell sebelum menjalankan perintah yang relevan. Satu sakelar tidak mengaktifkan fitur lainnya. Lihat [README agents yang dirilis](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) untuk semua sakelar pratinjau dan batasannya.

### Mengelola Siklus Hidup Agent

Ekstensi `azure.ai.agents` paket ini mendukung pengujian lokal dan operasi agent yang telah di-deploy. Pasang `azure.ai.evaluations` secara terpisah untuk mengukur kualitas:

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

**Ringkasan Siklus Hidup:**

| Tahap | Perintah | Penggunaan produksi |
|-------|---------|----------------|
| Uji lokal | `azd ai agent run`, lalu `azd ai agent invoke --local "Test prompt"` | Periksa permintaan dan respons sebelum deployment; pemanggilan model Azure tetap dikenai biaya |
| Deploy | `azd deploy` | Dalam mode kode, bangun sumber yang diunggah dari jarak jauh di Foundry |
| Uji | `azd ai agent invoke` | Validasi respons dan ukur latensi sebelum rilis |
| Diagnosis | `azd ai agent doctor`, `azd ai agent monitor --follow` | Periksa penyiapan dan/izin, lalu alirkan log agent |
| Periksa | `azd ai agent endpoint show` | tinjau autentikasi endpoint/dan konfigurasinya; temukan perubahan yang merusak lebih awal |
| Ukur | `azd ai eval init`, `generate`, `run start` | Tentukan, deploy, dan jalankan evaluasi yang dapat diulang |
| Tingkatkan | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Gunakan kembali evaluasi yang kompatibel untuk mengoptimalkan agent |
| Pulihkan | `azd ai agent code download` | Ambil kode sumber persis yang di-deploy untuk audit/dan rollback |
| Hentikan | `azd ai agent delete --force` | Hapus agent beserta versinya dengan bersih |

> Jalankan `azd ai agent --help` untuk memeriksa perintah dalam versi yang Anda pasang. Paket ini berstatus GA; fitur pratinjau yang dikendalikan secara terpisah tetap bersifat opsional. Sebelum pembersihan, bedakan penghapusan agent dari penghapusan proyek: `azd down` menghapus grup sumber daya proyek yang baru dibuat, tetapi membiarkan sumber daya proyek yang digunakan kembali tetap ada. Ikuti [panduan pembersihan](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` mendukung agent hosted, prompt, dan voice, tetapi pembaruan endpoint hanya tersedia untuk hosted; workflow agent tidak didukung. Pengunduhan kode dan contoh penghentian hosted-agent di atas bukan operasi umum untuk setiap jenis agent.

#### Migrasi Evaluasi dan Pemeriksaan Kualitas

Mulai dari agents **1.0.0-beta.22 (2026-10-23)**, perintah lama `azd ai agent eval` memberikan panduan migrasi sebagai pengganti alur kerja evaluasi sebelumnya. Jangan salin `eval generate --dataset ...` contoh lama: evaluasi kini berada di bawah **`azd ai eval`**.

Dalam proyek agen yang telah diinisialisasi, autentikasilah dengan `azd auth login`, konfirmasikan lingkungan yang dipilih/proyek Foundry, dan instal `azure.ai.evaluations`&#46;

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

Untuk contoh dalam pengumuman GA, pilih **Dataset dan evaluator** dan **Turn** selama pembuatan, lalu pilih aset tertinjau tersebut dan model juri saat inisialisasi&#46; Ikuti langkah berikutnya yang ditampilkan, jangan berasumsi aset yang dihasilkan sudah terdaftar&#46; Anda juga dapat menginisialisasi menggunakan dataset tertinjau yang sudah ada/dan rubrik tanpa menghasilkan data baru&#46; Konfigurasi evaluasi biasanya berada di `evals/azure.eval.yaml`, yang dirujuk oleh `azure.ai.eval` layanan di `azure.yaml`&#46; Kunci berupa **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); kunci konfigurasi lama snake_case ditolak&#46; Jalur dalam konfigurasi yang dirujuk ditafsirkan relatif terhadap file tersebut, bukan root repositori&#46;

Untuk evaluasi percakapan, pilih **statis** untuk menilai transkrip yang sudah selesai tanpa menjalankan agen, atau **simulasi** untuk menghasilkan percakapan dari seed skenario&#46; Simulasi memerlukan target agen, model simulator, dan pilihan model juri terpisah&#46; Untuk perintah tanpa pengawasan, berikan masukan yang tercantum di `azd ai eval init --help` dan `azd ai eval generate --help`; jangan berasumsi model pembangkit juga merupakan juri atau simulator&#46;

Untuk CI, konfigurasikan kebijakan kualitas eksplisit menggunakan `azd ai eval run start --help` (`--fail-on`) dan anggap kode keluar host bukan nol sebagai kegagalan&#46; Proses yang selesai tidak otomatis berarti lulus uji kualitas&#46; Tinjau baris yang gagal/atau mengalami kesalahan beserta diagnostiknya; jumlah hasil yang hilang atau tidak konsisten bukan bukti keberhasilan&#46; Dataset terdaftar mempertahankan identitas layanan dan/versinya; `--max-samples` tidak dapat memilih subset dari dataset terdaftar&#46; Terbitkan dataset yang lebih kecil secara sengaja, atau gunakan sumber file lokal yang didukung&#46;

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Gerbang tingkat kelulusan menghitung jumlah kasus uji yang lulus dibagi jumlah seluruh kasus uji; baris yang gagal, mengalami kesalahan, dilewati, atau tidak lulus karena alasan lain dihitung sebagai tidak lulus&#46; Jangan gabungkan gerbang dengan `--no-wait`, yang akan kembali sebelum hasil tersedia&#46;

#### Migrasi Konfigurasi Optimisasi

Optimisasi kini menggunakan API GA v1&#46; Untuk menggunakan kembali **evaluasi berbasis dataset pada tingkat giliran** dari alur kerja baru&#58;

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` memilih evaluasi; `--eval-config` memilih file konfigurasinya (termasuk definisi berbasis file). `--config` melainkan menggunakan **permintaan API optimisasi mandiri** dalam YAML atau JSON&#46; Jangan berikan agen lama `eval.yaml` atau `azure.eval.yaml` yang baru `--config`kepada `--config` , dan jangan gabungkan `--eval`/`--eval-config`dengan

&#46; Evaluasi percakapan, berbasis trace, atau simulasi tidak dapat dipertukarkan dengan pintasan optimisasi berbasis dataset; gunakan format permintaan optimisasi yang didukung untuk skenario tersebut&#46; Tinjau kandidat sebelum menerapkan atau men&#45;deploy&#45;nya&#46; [Lihat](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) referensi evaluasi untuk rilis yang telah ditinjau [dan](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) sumber perintah optimisasi untuk rilis yang telah ditinjau

#### untuk opsi yang tepat&#46;

Pratinjau Deployment Agen Hosted Hanya&#45;Baca `azure.ai.agent` Untuk lingkungan terikat Foundry yang sudah ada dengan `kind: hosted`layanan terpadu berisi

```bash
azd deploy <service-name> --preview --no-prompt
```

, bandingkan konfigurasi yang didukung sebelum men&#45;deploy&#58;/Pratinjau ini tidak men&#45;deploy agen&#46; Ini bukan perbandingan keamanan infrastruktur yang lengkap/&#58; prompt,/suara, `unknown` agen alur kerja, tata letak konfigurasi lama, dan sebagian pengaturan hosted tidak tercakup&#46; Hasil `azd ai agent deploy` bukan persetujuan untuk men&#45;deploy&#46; Tidak ada perintah mandiri `--dry-run` atau perintah agen

### ; gunakan alur kerja deployment inti&#46; (Model Context Protocol) MCP `azd mcp`

dengan (AZD menyertakan dukungan server MCP bawaan)Alpha

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

, yang memungkinkan agen AI dan alat berinteraksi dengan sumber daya Azure Anda melalui protokol standar&#58;

- **Server MCP memaparkan konteks proyek azd Anda—lingkungan, layanan, dan sumber daya Azure—kepada alat pengembangan bertenaga AI&#46; Ini memungkinkan&#58;**: Deployment berbantuan AI
- **Memungkinkan agen coding menanyakan status proyek dan memicu deployment**: Penemuan sumber daya
- **Alat AI dapat menemukan sumber daya Azure yang digunakan proyek Anda**: Pengelolaan lingkungan/Agen dapat beralih antara lingkungan dev/staging

### dan produksi `azd infra generate`

Pembuatan Infrastruktur dengan

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Untuk beban kerja AI produksi, Anda dapat menghasilkan dan menyesuaikan Infrastructure as Code alih&#45;alih mengandalkan penyediaan otomatis&#58;/Dukungan bergantung pada proyek `azd infra generate --help` dan provider yang terpasang; ini bukan perintah rekayasa balik umum untuk sumber daya Azure sembarang atau jaminan untuk menghasilkan Bicep dan Terraform sekaligus&#46; Jalankan
- dan periksa format yang dihasilkan&#46; Jika didukung, menulis IaC ke disk memungkinkan Anda untuk&#58;
- Meninjau dan mengaudit infrastruktur sebelum deployment (Menambahkan kebijakan keamanan kustom)
- aturan jaringan, endpoint privat
- Mengintegrasikannya dengan proses peninjauan IaC yang sudah ada

### Mengontrol versi perubahan infrastruktur secara terpisah dari kode aplikasi

Hook Siklus Hidup Produksi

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

**Hook AZD memungkinkan Anda menyisipkan logika kustom di setiap tahap siklus hidup deployment—penting untuk alur kerja AI produksi&#58;:**

| Hook produksi yang direkomendasikan untuk beban kerja AI | Hook |
|------|----------|
| `preprovision` | Kasus Penggunaan |
| `postprovision` | Memvalidasi kuota langganan untuk kapasitas model AI |
| `predeploy` | Memverifikasi konektivitas privat dan output sumber daya yang diperlukan |
| `postdeploy` | Menjalankan pengujian keamanan AI, memvalidasi templat prompt |

### Menguji respons agen, memverifikasi konektivitas model/Konfigurasi Pipeline

CI `azd up`CD `azd pipeline config` Pertama, validasi proyek secara lokal dan selesaikan

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

yang berhasil&#46; Lalu gunakan
- untuk menghubungkannya ke GitHub Actions atau Azure Pipelines dengan autentikasi Azure yang aman&#58;/Perintah ini&#58;
- Membuat atau mengonfigurasi identitas pipeline; tinjau cakupan peran yang dihasilkannya (dan izinnya, jangan berasumsi hak akses paling rendah)
- Mengonfigurasi kredensial federasi
- tanpa rahasia tersimpan/Menghasilkan atau memperbarui file definisi pipeline

#### Mengatur variabel lingkungan yang diperlukan di sistem CI/CD Anda

Langkah demi langkah&#58; pipeline GitHub Actions pertama Anda

**Berikut panduan lengkap dari proyek azd yang berfungsi hingga deployment otomatis pada setiap push&#46;**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**1&#46; Pastikan proyek Anda ada di GitHub**

```bash
azd pipeline config --provider github
```

2&#46; Jalankan konfigurasi pipeline
- azd akan, secara interaktif&#58;
- Menanyakan langganan dan lingkungan Azure mana yang akan dituju **Membuat pendaftaran aplikasi Entra** &#43; service principal
- untuk pipeline **Menyiapkan (kredensial federasi)**—&#40;OIDC&#41; **agar GitHub mengautentikasi ke Azure menggunakan token berumur pendek dan**
- tidak ada rahasia yang disimpan **Mendorong** variabel yang diperlukan (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**ke repo GitHub Anda**

3&#46; Pahami alur kerja yang dihasilkan/Untuk templat yang didukung, konfigurasikan `.github/workflows/azure-dev.yml`tinjau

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

&#46; Contoh Foundry berikut mempertahankan checkout, masuk OIDC, dan pengaturan lingkungan target serta memasang bundel GA ditambah evaluasi di runner&#46; Tambahkan toolchain aplikasi dan persyaratan provider infrastrukturnya; untuk Terraform, pertahankan langkah penyiapan, status jarak jauh, dan autentikasi yang dihasilkan&#46; Pilih dan kunci versi AZD yang telah ditinjau, minimal 1&#46;37&#46;0; cuplikan ini menggunakan versi minimum dalam pengumuman&#46; `evals/azure.eval.yaml`Langkah evaluasi memerlukan `azure.yaml`yang dikomit, referensi layanannya di `quality` , aset pengujian tertinjau yang bukan rahasia, serta akses pipeline ke dataset, evaluator, dan deployment model yang dirujuk&#46; Konfigurasikan evaluasi

sebelum mengaktifkan langkah ini; hilangkan langkah tersebut dan instalasi evaluasi jika proyek Anda tidak menggunakannya&#46; Proses yang selesai saja bukan gerbang kualitas&#58; contoh ini mengharuskan setidaknya 90% dari seluruh kasus lulus&#46; [Gunakan lingkungan AZD terpisah dan persetujuan yang sesuai untuk setiap tahap&#46; Grup konkurensi hanya membuat serialisasi alur kerja ini, bukan alat atau repositori lain yang memperbarui agen yang sama&#46; Berikan izin sumber daya dan Foundry yang diperlukan kepada identitas pipeline dan simpan kredensial runtime yang diperlukan dalam secrets, bukan konfigurasi yang dikomit&#46; Lihat/panduan lengkap Foundry CI](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) CD

**untuk persyaratan khusus provider&#46;**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

4&#46; Verifikasi bahwa semuanya berfungsi **Buka tab** Actions `azd provision` di repo GitHub Anda dan pantau proses alur kerja `azd deploy` dan

> **secara otomatis&#46;:** Mengapa kredensial federasi penting `azd pipeline config` pipeline lama menyimpan rahasia klien di GitHub&#46; Kredensial federasi OIDC menghapus rahasia itu sepenuhnya—GitHub meminta token berumur pendek saat runtime, yang lebih aman dan tidak perlu dirotasi atau berisiko bocor&#46; Inilah pengaturan default yang

> **disiapkan azd&#46;:** Rahasia vs&#46; variabel (`AZURE_CLIENT_ID`pengenal yang tidak sensitif) , dan sebagainya, **dimasukkan ke repo**. variabel **Jika aplikasi Anda benar&#45;benar memerlukan rahasia saat proses build, tambahkan sebagai GitHub** secret `${{ secrets.NAME }}`dan rujuk dengan (—tetapi utamakan Key Vault &#43; identitas terkelola saat runtime [&#40;lihat](../chapter-03-configuration/authsecurity.md)).

**Bab 3:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### &#41;&#46;

Alur kerja produksi dengan konfigurasi pipeline `azdo` Langkah demi langkah&#58; Azure DevOps Pipelines

**Lebih memilih Azure DevOps daripada GitHub Actions? azd mendukungnya secara native dengan**

provider&#46; Alurnya hampir sama—azd menghasilkan file pipeline, membuat koneksi layanan, dan menyiapkan autentikasi&#46; `https://dev.azure.com/<your-org>`1&#46; Pastikan Anda memiliki proyek Azure DevOps (Anda memerlukan organisasi dan proyek di) &#46; Buat Personal Access Token **&#40;PAT&#41; (dengan cakupan)**, **Build (Read &#38; execute)**, Code **Read &#38; write (serta)** Service Connections

**Read, query &#38; manage**

```bash
azd pipeline config --provider azdo
```

—azd akan meminta token tersebut&#46;
- 2&#46; Konfigurasikan pipeline
- azd akan&#58; (Meminta organisasi dan proyek Azure DevOps Anda) Membuat **atau menggunakan kembali** sebuah
- koneksi layanan **ke Azure menggunakan service principal (Mengonfigurasi)** federasi identitas beban kerja
- &#40;OIDC&#41; (sehingga tidak ada rahasia klien yang disimpan `.azdo/pipelines/azure-dev.yml`) Mengonfigurasi definisi pipeline

**biasanya**

dari templat pipeline proyek **3&#46; Tinjau pipeline yang dihasilkan**. Gunakan pipeline yang dihasilkan proyek, termasuk langkah [koneksi layanan Azure dan autentikasi AZD](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) Panduan resmi **penyiapan Azure Pipelines**, menampilkan cuplikan installer di bawah; ini hanya untuk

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

instalasi `microsoft.foundry` , bukan alur kerja deployment terautentikasi yang dapat dijalankan&#58; `azure.ai.evaluations` Instal ekstensi Azure DevOps AZD jika tugas tersebut belum tersedia di organisasi Anda&#46; Untuk pekerjaan Foundry, verifikasi AZD 1&#46;37&#46;0&#43; dan instal `azd provision`/`azd deploy` pada runner, serta/jika evaluasi diperlukan&#46; Jangan menyalin langkah shell tanpa autentikasi&#58; konfigurasi koneksi layanan tidak otomatis membuat setiap proses masuk ke AZD&#46; Ikuti login OIDC pada templat yang dihasilkan dan konteks tugas yang diotorisasi, lalu berikan lingkungan yang dipilih/dan langganan

**serta lokasi&#46;**

4&#46; Sumber variabel (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) azd menyimpan nilai lingkungan **sebagai** grup variabel **di Azure DevOps agar pipeline dapat membacanya&#46; Anda dapat melihat dan mengeditnya di**.

> **Pipelines → Library:** Manfaat OIDC yang sama seperti GitHub `azdo` provider `--auth-type client-credentials` juga mengonfigurasi federasi identitas beban kerja secara default, sehingga tidak ada rahasia klien yang disimpan dalam koneksi layanan—Azure DevOps menukar token berumur pendek saat runtime&#46; Teruskan

**hanya jika organisasi Anda belum dapat menggunakan OIDC&#46;**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

5&#46; Jalankan **Buka** Pipelines `azd provision` di Azure DevOps untuk memantau `azd deploy` dan

### menjalankannya&#46; `azd add`

Menambahkan Komponen dengan

```bash
# Add a new service component interactively
azd add
```

Tambahkan layanan Azure secara bertahap ke proyek yang sudah ada&#58;

## Ini sangat berguna untuk memperluas aplikasi AI produksi—misalnya, menambahkan layanan pencarian vektor, endpoint agen baru, atau komponen pemantauan ke deployment yang sudah ada&#46;

- **Sumber Daya Tambahan**: [Azure Well&#45;Architected Framework](https://learn.microsoft.com/azure/well-architected/ai/)
- **panduan beban kerja AI**: [Dokumentasi Microsoft Foundry](https://learn.microsoft.com/azure/ai-studio/)
- **dokumentasi resmi**: [Templat Komunitas](https://github.com/Azure-Samples)
- **Azure Samples**: [#Komunitas Discord](https://discord.gg/microsoft-azure)
- **kanal Azure**: [Agent Skills for Azure/microsoft](https://skills.sh/microsoft/github-copilot-for-azure) github&#45;copilot&#45;for&#45;azure di skills&#46;sh
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**&#45; Keterampilan agen yang dapat digunakan kembali untuk AI Azure, Foundry, deployment, optimalisasi biaya, dan diagnostik&#46; Instal di editor Anda&#58;:**
- **📚 Navigasi Bab**: [Beranda Kursus](../../README.md)
- **📖 AZD untuk Pemula**: Bab Saat Ini&#58; Bab 8 &#45; Pola Produksi &#38; Perusahaan
- **⬅️ Bab Sebelumnya**: [Bab 7: Pemecahan Masalah](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Terkait Juga**: [Lab Lokakarya AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursus Selesai**: [AZD untuk Pemula](../../README.md)

**Ingat**: Beban kerja AI produksi memerlukan perencanaan yang cermat, pemantauan, dan optimalisasi berkelanjutan. Mulailah dengan pola-pola ini dan sesuaikan dengan kebutuhan spesifik Anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->