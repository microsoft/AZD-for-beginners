# Yapılandırma Kılavuzu

**Bölüm Navigasyonu:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar için AZD](../../README.md)
- **📖 Mevcut Bölüm**: Bölüm 3 - Yapılandırma ve Kimlik Doğrulama
- **⬅️ Önceki**: [İlk Projeniz](../chapter-01-foundation/first-project.md)
- **➡️ Sonraki**: [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 Sonraki Bölüm**: [Bölüm 4: Kod Olarak Altyapı](../chapter-04-infrastructure/deployment-guide.md)

## Giriş

> `azd 1.37.2` ile karşılaştırıldı (Kasım 2026). Bash komutları başlatılmış bir azd projesi varsayar. Tam bir dosya olarak açıkça belirtilmedikçe, YAML/Bicep parçacıkları eşleşen proje dosyalarına birleştirilecek parçalar olup, bağımsız çalıştırılabilir projeler değildir.

Bu kapsamlı rehber, Azure Developer CLI'nin optimal geliştirme ve dağıtım iş akışları için yapılandırılmasının tüm yönlerini kapsar. Yapılandırma hiyerarşisi, ortam yönetimi, kimlik doğrulama yöntemleri ve verimli ve güvenli Azure dağıtımlarını sağlayan gelişmiş yapılandırma desenleri hakkında bilgi edineceksiniz.

## Öğrenme Hedefleri

Bu dersin sonunda:
- azd yapılandırma hiyerarşisini ustalaşacak ve ayarların nasıl önceliklendirildiğini anlayacaksınız
- Küresel ve proje özel ayarları etkili şekilde yapılandıracaksınız
- Farklı yapılandırmalara sahip birden fazla ortam yöneteceksiniz
- Güvenli kimlik doğrulama ve yetkilendirme desenlerini uygulayacaksınız
- Karmaşık senaryolar için gelişmiş yapılandırma desenlerini anlayacaksınız

## Öğrenme Çıktıları

Bu dersi tamamladıktan sonra, şunları yapabileceksiniz:
- Optimal geliştirme iş akışları için azd yapılandırmak
- Birden çok dağıtım ortamını kurmak ve yönetmek
- Güvenli yapılandırma yönetimi uygulamalarını hayata geçirmek
- Yapılandırma ile ilgili sorunları gidermek
- Özel organizasyonel gereksinimler için azd davranışını kişiselleştirmek

Bu kapsamlı rehber, Azure Developer CLI'nin optimal geliştirme ve dağıtım iş akışları için yapılandırılmasının tüm yönlerini kapsar.

## Bir azd Projesinde AI Ajanlarını Anlamak

AI ajanlarına yeniyseniz, işte azd dünyasında onları düşünmenin basit bir yolu.

### Ajan Nedir?

Bir ajan, isteği alabilen, üzerinde düşünebilen ve genellikle bir AI modelini çağırarak, veri arayarak veya diğer servisleri kullanarak eyleme geçebilen bir yazılım parçasıdır. Bir azd projesinde, bir ajan web frontendinizin veya API backendinizin yanında sadece başka bir **servistir**.

### Ajanların azd Proje Yapısına Nasıl Uyduğu

Bir azd projesi üç katmandan oluşur: **altyapı**, **kod** ve **yapılandırma**. Ajanlar bu katmanlara diğer hizmetlerin yaptığı gibi bağlanır:

| Katman | Geleneksel Bir Uygulama İçin Yaptığı | Bir Ajan İçin Yaptığı |
|-------|-------------------------------------|---------------------------|
| **Altyapı** (`infra/`) | Bir web uygulaması ve veritabanı sağlar | Bir yapay zeka modeli uç noktası, arama dizini veya ajan barındırıcısı sağlar |
| **Kod** (`src/`) | Ön uç ve API kaynak kodunuzu içerir | Ajan mantığınız ve komut tanımlarınızı içerir |
| **Yapılandırma** (`azure.yaml`) | Hizmetlerinizi ve barındırma hedeflerini listeler | Ajanınızı bir hizmet olarak listeler ve koduna ile barındırıcısına işaret eder |

### `azure.yaml`'ın Rolü

Sözdizimini şu anda ezberlemenize gerek yok. Kavramsal olarak, `azure.yaml`, azd'ye şu bilgiyi verdiğiniz dosyadır: *"İşte uygulamamı oluşturan hizmetler ve bunların kodlarını nerede bulacağınız."*

Projeniz bir AI ajanı içerdiğinde, `azure.yaml` bu ajanı hizmetlerden biri olarak listeler. azd, o zaman doğru altyapıyı (örneğin Microsoft Foundry Models uç noktası veya ajanı barındırmak için bir Container App gibi) sağlamak ve ajan kodunuzu dağıtmak gerektiğini bilir—tıpkı bir web uygulaması veya API için yapacağı gibi.

Bu, öğrenilecek temelde yeni bir şey olmadığı anlamına gelir. Eğer azd'nin bir web servisini nasıl yönettiğini anlıyorsanız, zaten bir ajanı nasıl yönettiğini de anlarsınız.

## Konfigürasyon Hiyerarşisi

azd'nin tek bir evrensel katman değil, ayrı konfigürasyon yüzeyleri vardır:
- **Küresel kullanıcı tercihleri**: `~/.azd/config.json`, `azd config` tarafından yönetilir.
- **Proje tanımı**: `azure.yaml` hizmetleri, altyapıyı ve hook'ları belirtir.
- **Yerel ortam seçimi**: `.azure/config.json`.
- **Ortam başına değerler**: `.azure/<name>/.env`, `azd env` tarafından yönetilir; ek ayarlar ilgili ortamın `config.json` içinde bulunur.
- **Bayraklar ve işlem değişkenleri**: yalnızca belirli bir komut/sağlayıcı tarafından desteklenen ayarları geçersiz kılar.

Rastgele bir `azd env set` değeri otomatik olarak altyapı parametresi veya dağıtılan uygulama ayarı olmaz. Bunu parametre dosyasında, desteklenen hizmet yapılandırmasında veya bir hook içinde açıkça referans verin.

## Genel Yapılandırma

### Genel Varsayılanları Ayarlama
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### Yaygın Genel Ayarlar
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ Proje Yapılandırması

### azure.yaml Yapısı
`azure.yaml` dosyası azd projenizin kalbidir:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

Bu, verilen bir başlangıç örneği değil, **proje tanımı örneğidir**. Çalıştırmadan önce referans verilen kaynak dizinlerini, hook betiklerini, paket betiklerini ve eşleşen `infra/main.bicep`/`main.parameters.json` oluşturun. Veritabanları altyapıya aittir; `postgres` yerleşik bir hizmet barındırıcısı değildir. Altyapı parametreleri sağlayıcının parametre dosyasına gider, `infra.parameters`'a değil.

### Hizmet Yapılandırma Seçenekleri

#### Barındırıcı Türleri
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### Dil Özelinde Derleme Hook'ları

Aşağıdaki hizmet parçaları hook'ları göstermek içindir; her hizmetin gerçek `project` ve `host` ile birleştirin. `buildCommand` ve `startCommand` genel azd hizmet özellikleri değildir. Başlatmayı uygulamada, Dockerfile'da veya ana bilgisayar altyapısında yapılandırın.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 Ortam Yönetimi

### Ortam Oluşturma
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### Ortam Yapılandırması
Çekirdek ortam değerleri `.azure/<env-name>/.env` içinde bulunur; bunlara `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID` ve `AZURE_LOCATION` dahildir. Ek ortam JSON ayarları için `azd env config get/set` kullanın. Aşağıdaki JSON **kavramsal uygulama durumu**dur, azd yapılandırma şeması değildir; bunu azd dosyalarına kopyalamayın:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### Ortam Değişkenleri

**Yalnızca düz metin gösterimidir.** Normal `azd env set` değerleri `.azure/<name>/.env` yazılır ve okuma komutlarıyla yazdırılabilir. Örnek API anahtarını gerçek bir kimlik bilgisi olarak kullanmayın. Gizlilik için `azd env set-secret` ve açık çalışma zamanı bağlantısı kullanın.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### Ortam Şablonları
Tutarlı kurulum için proje kökünde **gizli olmayan, elle bakılan** `.env.example` oluşturun. azd, `env.template` adlı dosyayı otomatik yüklemez:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### Takım içinde Ortamların Paylaşılması

Bir projede birden fazla kişi çalıştığında, **deponuzla neyin taşındığı ve neyin yerel kaldığı** üzerine anlaşmanız gerekir. azd, her ortamı `.azure/` klasörü altında tutar ve tamamı taahhüt edilmemelidir.

**`.azure/` içinde neler var:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**Ne gitignore yapılır.** azd'nin varsayılan `.gitignore` zaten `.azure/` dışlar. Böyle bırakın—`.env` dosyaları sırlar içerebilir ve kaynak kimlikleri bunları sağlayan kişiye özeldir. Her ekip üyesi **kendi** ortamını yerel olarak oluşturur:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**Ortamlar arasında geçiş yapmak.** Birden fazla ortam yöneten geliştirici, komutları çalıştırmadan önce aktif olanı seçer:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**Takıma gizli olmayan varsayılanlar sağlamak.** `.env.example` dosyasını ignored `.azure/` dizininin dışında taahhüt edin. Yeni ekip arkadaşları bunu yerel olarak ignored bir dosyaya kopyalar, değerleri doldurur ve `azd env set --file <local-file>` ile açıkça içe aktarır. Çalışan bir ortamın üzerine boş yer tutucular asla içe aktarılmamalıdır.

**CI/CD ortamları.** Pipeline'lar yerel `.azure/` klasörünüzü okumaz. Bunun yerine, ortam değerlerini pipeline değişkenleri/gizlileri olarak sağlayın ve azd bunları süreç ortamından okur:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **Pratik kural:** altyapı kodu (`infra/`, `azure.yaml`) Git'te paylaşılır; ortam *durumu ve sırlar* (`.azure/`) geliştiriciye ve pipeline'a özeldir. `azd pipeline config` pipeline değişkenlerini sizin için otomatik olarak ayarlar.

## 🔐 Kimlik Doğrulama Yapılandırması

### Azure CLI Entegrasyonu
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Servis Prensibi Kimlik Doğrulaması
CI/CD pipeline'ları için:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### Yönetilen Kimlik
Azure barındırılan ortamlar için:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ Altyapı Yapılandırması

### Bicep Parametreleri
Altyapı parametrelerini `infra/main.parameters.json` içinde yapılandırın:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Terraform Yapılandırması
Terraform projeleri için, azd `infra/main.tfvars.json` içindeki yer tutucuları yerine koyar. Bu adlar bildirilen Terraform giriş değişkenleriyle eşleşmelidir:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 Dağıtım Yapılandırması

### Derleme Yapılandırması
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Docker Yapılandırması
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
Yollar servis projesine göredir. Dockerfile kullandığı herhangi bir `ARG` değerini bildirmelidir. Çok aşamalı yapılar için, dağıtılabilir aşamayı sona koyun veya özel bir paketleme iş akışı kullanın; `docker.target` inceleme yapılan şemada desteklenen bir özellik değildir.

## 🔧 İleri Düzey Yapılandırma

### Özel Kaynak İsimlendirme
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Gerçek kaynak adlarını Bicep/Terraform'da tanımlayın ve kaynak grubu oluşturmayı bu ayarla tutarlı tutun. Genel `naming.storageAccount` veya `naming.keyVault` yapılandırma anahtarı yoktur.

### Ağ Yapılandırması
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

Bu **örnek parametre girdilerini** `infra/main.parameters.json` altında `parameters` dosyasına ekleyin ve eşleşen parametreleri Bicep'de bildirin ve kullanın. Bunlar kendi başlarına bir şey yapmazlar.

### İzleme Yapılandırması
Application Insights ve Log Analytics'i Bicep/Terraform'da sağlayın ve uygulama telemetrisi SDK'nızda yapılandırın. Bu kaynakları oluşturan genel bir üst düzey `monitoring` bloğu `azure.yaml` içinde yoktur. [izleme altyapısına](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability) bakın.

## 🎯 Ortama Özgü Yapılandırmalar

### Geliştirme Ortamı
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### Hazırlık Ortamı
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### Üretim Ortamı
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 Yapılandırma Doğrulaması

### Yapılandırmayı Doğrula
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### Yapılandırma Betikleri
`scripts/` içinde doğrulama betikleri oluşturun:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 En İyi Uygulamalar

### 1. Ortam Değişkenlerini Kullanın
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

Hassas değerleri sabitlemekten kaçının (örnek yapılandırmayı ayırın, aynı dosyada ikinci bir `database` anahtarı değil):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. Yapılandırma Dosyalarını Düzenleyin
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. Sürüm Kontrolü Dikkatleri
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. Yapılandırma Dokümantasyonu
Yapılandırmanızı `CONFIG.md` içinde belgeleyin:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 Uygulamalı Pratik Alıştırmalar

### Alıştırma 1: Çok Ortamlı Yapılandırma (15 dakika)

**Amaç**: Farklı değerlere sahip üç yerel ortam oluşturup yapılandırın. Başlangıçta başlatılmış bir projede başlayın; bu ortamlar zaten varsa kullanılmayan adları kullanın. Bu uygulamaya özgü değerler, şablonunuz onları tüketene kadar telemetri/çalışma zamanı ayarlarını değiştirmez.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**Başarı Kriterleri:**
- [ ] Üç ortam başarıyla oluşturuldu
- [ ] Her ortam benzersiz yapılandırmaya sahip
- [ ] Ortamlar arasında hatasız geçiş yapılabiliyor
- [ ] `azd env list` üç ortamın tamamını gösteriyor

### Alıştırma 2: Anahtar Kasası Gizli Referansları (10-20 dakika)

**Amaç**: Düz metin yerine bir Anahtar Kasası referansı saklayın. **Başlangıç noktası:** başlatılmış bir ortam, Azure oturumu açma ve anahtar kasasında sahte bir gizli oluşturma/okuma izinlerine sahip olmak. Kasa işlemleri ücretlendirmeye tabi olabilir.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**Başarı Kriterleri:**
- [ ] Etkileşimli komut seçilen kasa ve gizli referansını bildiriyor
- [ ] Yerel `.env` sahte gizli yerine referans içeriyor
- [ ] Çalışma zamanı kimliği/RBAC ve kullanımının hala yapılandırılması gerektiği açıklanabiliyor

**Yaygın sorunlar:** 403 hatası doğru kasa veri düzlemi rolü ve yayılma süresi gerektirir; `azd env set ... --secret` geçerli bir komut değildir. Olağan `get-values`/`get-value` çıktısının sansürlü olduğu varsayılmamalıdır. Eğitim referansını `azd env unset TRAINING_API_KEY` ile kaldırın; bu kasa gizlisini silmez, oluşturduysanız bunu ayrı temizlemelisiniz.

## Sonraki Adımlar

- [İlk Projeniz](../chapter-01-foundation/first-project.md) - Yapılandırmayı pratikte uygulayın
- [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md) - Dağıtım için yapılandırma kullanımı
- [Kaynak Sağlama](../chapter-04-infrastructure/provisioning.md) - Üretim hazır yapılandırmalar

## Kaynaklar

- [azd Yapılandırma Referansı](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml Şeması](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [Ortam Değişkenleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**Bölüm Navigasyonu:**
- **📚 Kurs Ana Sayfa**: [Yeni Başlayanlar için AZD](../../README.md)
- **📖 Mevcut Bölüm**: Bölüm 3 - Yapılandırma & Kimlik Doğrulama
- **⬅️ Önceki**: [İlk Projeniz](../chapter-01-foundation/first-project.md)
- **➡️ Sonraki Bölüm**: [Bölüm 4: Kod Olarak Altyapı](../chapter-04-infrastructure/deployment-guide.md)
- **Sonraki Ders**: [Kimlik Doğrulama & Güvenlik](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->