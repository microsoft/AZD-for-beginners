# AZD Temelleri - Temel Kavramlar ve İlkeler

**Bölüm Gezinme:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Mevcut Bölüm**: Bölüm 1 - Temeller ve Hızlı Başlangıç
- **⬅️ Önceki**: [Kursa Genel Bakış](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ Sonraki**: [Kurulum ve Yapılandırma](installation.md)
- **🚀 Sonraki Bölüm**: [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Giriş

> Şu tarihte gözden geçirilmiştir: `azd 1.37.2` (Kasım 2026). Bash komutlarında, değiştirmeniz gereken tırnak içine alınmış yer tutucular kullanılır. Şablon iş akışları, geçerli dizini başlatmak için `.` kullanır; dizin bağımsız değişkeni olmadan şablon başlatma bir alt dizin oluşturur ve kabuğun geçerli çalışma dizinini değiştirmez. Gelişmiş kod parçacıkları örnek niteliğindedir, eksiksiz projeler değildir.

Bu derste sizi Azure Developer CLI (azd)ile tanıştırıyoruz. Bu güçlü komut satırı aracı, yerel geliştirmeden Azure dağıtımına geçişinizi hızlandırır. Temel kavramları ve özellikleri öğrenecek, azd'nin bulut yerel uygulama dağıtımını nasıl basitleştirdiğini anlayacaksınız.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:
- Azure Developer CLI'ın ne olduğunu ve temel amacını anlamak
- Şablonlar, ortamlar ve hizmetlere ilişkin temel kavramları öğrenmek
- Şablon tabanlı geliştirme ve Kod Olarak Altyapı dâhil temel özellikleri keşfetmek
- azd proje yapısını ve iş akışını anlamak
- Geliştirme ortamınız için azd'yi yüklemeye ve yapılandırmaya hazır olmak

## Öğrenme Çıktıları

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:
- Modern bulut geliştirme iş akışlarında azd'nin rolünü açıklamak
- azd proje yapısının bileşenlerini belirlemek
- Şablonların, ortamların ve hizmetlerin birlikte nasıl çalıştığını açıklamak
- azd ile Kod Olarak Altyapı'nın avantajlarını anlamak
- Farklı azd komutlarını ve amaçlarını tanımak

## Azure Developer CLI nedir (azd)?

Azure Developer CLI (azd) yerel geliştirmeden Azure dağıtımına geçişinizi hızlandırmak için tasarlanmış bir komut satırı aracıdır. Azure'da bulut yerel uygulamaları oluşturma, dağıtma ve yönetme sürecini basitleştirir.

### azd ile Neler Dağıtabilirsiniz?

azd çok çeşitli iş yüklerini destekler ve liste büyümeye devam ediyor. Bugün azd'yi şunları dağıtmak için kullanabilirsiniz:

| İş Yükü Türü | Örnekler | Aynı İş Akışı mı? |
|---------------|----------|----------------|
| **Geleneksel uygulamalar** | Web uygulamaları, REST API'leri, statik siteler | ✅ `azd up` |
| **Hizmetler ve mikro hizmetler** | Container Apps, Function Apps, çok hizmetli arka uçlar | ✅ `azd up` |
| **Yapay zekâ destekli uygulamalar** | Microsoft Foundry Models kullanan sohbet uygulamaları, AI Search kullanan RAG çözümleri | ✅ `azd up` |
| **Akıllı aracılar** | Foundry'de barındırılan aracılar, çok aracılı orkestrasyonlar | ✅ `azd up` |

Temel nokta şu: **ne dağıttığınızdan bağımsız olarak azd yaşam döngüsü aynı kalır**. Bir projeyi başlatır, altyapıyı hazırlar, kodunuzu dağıtır, uygulamanızı izler ve kaynakları temizlersiniz; ister basit bir web sitesi, ister gelişmiş bir yapay zekâ aracısı olsun.

Bu süreklilik tasarım gereğidir. azd, yapay zekâ özelliklerini uygulamanızın kullanabileceği başka bir hizmet türü olarak ele alır; temelden farklı bir şey olarak değil. Microsoft Foundry Models tarafından desteklenen bir sohbet uç noktası, azd açısından yapılandırılıp dağıtılacak başka bir hizmetten ibarettir.

### 🎯 Neden AZD Kullanmalı? Gerçek Dünyadan Bir Karşılaştırma

Veritabanı içeren basit bir web uygulamasını dağıtmayı karşılaştıralım:

#### ❌ AZD OLMADAN: Azure'a Elle Dağıtım (30+ dakika)

**Çalıştırılabilir bir uygulama başlangıç projesi değil, açıklayıcı Bash karşılaştırması.** Bu senaryo mevcut uygulama kodunun, benzersiz kaynak adlarının, Azure CLI kimlik doğrulamasının ve gerekli olabilecek CLI uzantılarının bulunduğunu varsayar. Uçtan uca desteklenen yol için aşağıdaki şablon alıştırmasını kullanın.

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**Sorunlar:**
- ❌ Sırayla hatırlanıp çalıştırılması gereken 15'ten fazla komut
- ❌ 30-45 dakika elle çalışma
- ❌ Hata yapmak kolay (yazım hataları, yanlış parametreler)
- ❌ Kimlik bilgilerinin açıkça ele alınması gerekir; hata ayıklama günlükleri ve kabuk izleme bunları açığa çıkarabilir
- ❌ Bir şeyler ters giderse otomatik geri alma yok
- ❌ Ekip üyeleri için çoğaltması zor
- ❌ Her seferinde farklı (yeniden üretilebilir değil)

#### ✅ AZD İLE: Otomatik Dağıtım (5 komut, 10-15 dakika)

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**Avantajlar:**
- ✅ **5 komut** 15'ten fazla elle yapılan adıma karşılık
- ✅ **10-15 dakika** toplam süre (çoğunlukla Azure beklenirken)
- ✅ **Daha az elle yapılan hata** - tutarlı, şablon tabanlı iş akışı
- ✅ **Güvenli gizli bilgi işleme** - birçok şablon Azure tarafından yönetilen gizli bilgi depolamasını kullanır
- ✅ **Tekrarlanabilir dağıtımlar** - her seferinde aynı iş akışı
- ✅ **Tekrarlanabilir altyapı tanımları** - kotalara, bölge kullanılabilirliğine ve şablon sürümlerine bağlıdır
- ✅ **Ekip kullanımına hazır** - herkes aynı komutlarla dağıtım yapabilir
- ✅ **Kod Olarak Altyapı** - sürüm denetimindeki Bicep şablonları
- ✅ **Şablonla tanımlanan izleme** - şablona dâhil olduğunda Application Insights

### Süre ve Güvenilirlik

Yukarıdaki süreler tahmindir, kıyaslama sonuçları değildir. azd, eşgüdüm sağlamanız gereken komut sayısını azaltır ancak dağıtım süresini garanti etmez, hataları ortadan kaldırmaz veya uygulama/veritabanı geri alması sağlamaz. Çalışan sürümleri kaynak denetiminde tutun ve kurtarma prosedürlerini sınayın.

## Temel Kavramlar

### Şablonlar
Şablonlar azd'nin temelini oluşturur. Şunları içerir:
- **Uygulama kodu** - Kaynak kodunuz ve bağımlılıklarınız
- **Altyapı tanımları** - Bicep veya Terraform ile tanımlanmış Azure kaynakları
- **Yapılandırma dosyaları** - Ayarlar ve ortam değişkenleri
- **Dağıtım betikleri** - Otomatik dağıtım iş akışları

### Ortamlar
Ortamlar farklı dağıtım hedeflerini temsil eder:
- **Geliştirme** - Test ve geliştirme için
- **Hazırlık** - Üretim öncesi ortam
- **Üretim** - Canlı üretim ortamı

Her ortam kendine ait şunları bulundurur:
- Ortam adı ve değerleri; kaynak yalıtımı altyapı şablonuna bağlıdır
- Yapılandırma ayarları
- Dağıtım durumu

### Hizmetler
Hizmetler `azure.yaml` içinde dağıtılabilir uygulama bileşenlerini tanımlar:
- **Ön uç** - Web uygulamaları, SPA'lar
- **Arka uç** - API'ler, mikro hizmetler

Veritabanları ve depolama genellikle altyapı kaynakları olarak hazırlanır; `host: postgres`.

## Temel Özellikler

### 1. Şablon Tabanlı Geliştirme
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. Kod Olarak Altyapı
- **Bicep** - Azure'a özgü etki alanı dili
- **Terraform** - Çoklu bulut altyapı aracı
- Bicep, ARM şablonlarına derlenir; ham ARM JSON yerleşik ayrı bir seçenek değildir `infra.provider`.

### 3. Tümleşik İş Akışları
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ Önizleme ile Güvenli Altyapı Planlaması
komutu `azd provision --preview` güvenli dağıtımlar için oyunun kurallarını değiştirir:
- **Kuru çalıştırma analizi** - Nelerin oluşturulacağını, değiştirileceğini veya silineceğini gösterir
- **Altyapı değişikliklerini uygulamaz** - Sağlayıcı değişikliklerini gözden geçirir; kancalar yan etkilere yol açabilecek komutlar çalıştırabileceğinden önce proje kancalarını inceleyin
- **Ekip iş birliği** - Dağıtımdan önce önizleme sonuçlarını paylaşın
- **Maliyet planlamasına girdi** - Önerilen SKU'ları inceleyin, ardından Azure Fiyatlandırma Hesaplayıcısı ile fiyatlandırın; önizleme fiyat hesaplamaz

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 Görsel: AZD Geliştirme İş Akışı

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**İş Akışının Açıklaması:**
1. **Init** - Şablonla veya yeni bir projeyle başlayın
2. **Auth** - Azure'da kimlik doğrulaması yapın
3. **Environment** - Yalıtılmış dağıtım ortamı oluşturun
4. **Preview** - 🆕 Altyapı değişikliklerini önce mutlaka önizleyin (güvenli uygulama)
5. **Provision** - Azure kaynaklarını oluşturun/güncelleyin
6. **Deploy** - Uygulama kodunuzu gönderin
7. **Monitor** - Uygulama performansını gözlemleyin
8. **Iterate** - Değişiklik yapıp kodu yeniden dağıtın
9. **Cleanup** - İşiniz bittiğinde kaynakları kaldırın

### 4. Ortam Yönetimi
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. Uzantılar ve Yapay Zekâ Komutları

azd, temel CLI'ın ötesinde özellikler eklemek için bir uzantı sistemi kullanır. Bu, özellikle yapay zekâ iş yükleri için yararlıdır:

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**Aracı yaşam döngüsü, baştan sona.** GA `microsoft.foundry` paketi şunları içerir: `azure.ai.agents` ve diğer altı temel uzantı. Değerlendirme için ayrıca yükleyin: `azure.ai.evaluations` . Bu iş akışı için `azd >= 1.37.0` kullanın. Bunların tümüne ilk günden ihtiyacınız yok:

| Aşama | Komut | Ne işe yarar |
|-------|---------|--------------|
| **İskelet oluşturma** | `azd ai agent init --template <path-to-azure.yaml>` | Güncel bir aracı proje şablonunu benimseyin |
| **Yerel olarak çalıştırma** | `azd ai agent run`, ardından `azd ai agent invoke --local "Test prompt"` başka bir terminalde | Agent Inspector'da yerel etkinliği inceleyin; model çağrıları yine Azure'ı kullanır |
| **Dağıtma** | `azd deploy` | Kod kipindeki barındırılan aracılar için, uzak Foundry derlemesi amacıyla kaynak kodunu yükleyin |
| **Test etme** | `azd ai agent invoke` | Aracıyı çağırın ve yanıt sürelerini görüntüleyin |
| **Ölçme** | `azd ai eval init`, `generate`, `run start` | Ayrı uzantıyı kullanarak değerlendirmeleri yapılandırın, dağıtın ve çalıştırın |
| **İyileştirme** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Aracıyı iyileştirmek için uyumlu bir değerlendirmeyi yeniden kullanın |
| **İnceleme** | `azd ai agent endpoint show` | Canlı uç nokta yapılandırmasını görüntüleyin |
| **Temizleme** | `azd ai agent delete` | Barındırılan aracıyı ve tüm sürümlerini silin |

> Şununla başlayın: [GA barındırılan aracı adım adım kılavuzu](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); bu kılavuz ön koşulları, kaynak hazırlamayı ve güvenli temizlemeyi ele alır. Uzantılar, [AZD AI CLI Komutları](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) başvuru belgesinde daha ayrıntılı ele alınır.

## 📁 Proje Yapısı

Tipik bir azd proje yapısı:
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 Yapılandırma Dosyaları

### azure.yaml
Ana proje yapılandırma dosyası:
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
Varsayılan ortamın proje yerelinde seçilmesi (örnek niteliğindedir; azd tarafından yönetilir):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 Uygulamalı Alıştırmalarla Yaygın İş Akışları

> **💡 Öğrenme İpucu:** AZD becerilerinizi adım adım geliştirmek için bu alıştırmaları sırasıyla yapın.

### 🎯 Alıştırma 1: İlk Projenizi Başlatın

**Amaç:** Bir AZD projesi oluşturup yapısını keşfetmek

**Adımlar:**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ Başarı Ölçütü:** azure.yaml, infra/ve src/ dizinlerine sahip olmanız

---

### 🎯 Alıştırma 2: Azure'a Dağıtın

**Amaç:** Uçtan uca dağıtımı tamamlamak

**Adımlar:**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**Beklenen Süre:** 10-15 dakika  
**✅ Başarı Ölçütü:** Uygulama URL'sinin tarayıcıda açılması

---

### 🎯 Alıştırma 3: Birden Fazla Ortam

**Amaç:** dev ve staging ortamlarına dağıtmak

**Adımlar:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ Başarı Ölçütü:** Azure Portal'da iki ayrı kaynak grubunun bulunması

**Temizleme:** Alıştırma 3, faturalandırılabilir ikinci bir dağıtım oluşturur. İşiniz bittiğinde ikisini de silin:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ Yıkıcı Temizleme: `azd down --force --purge`

Seçili ortamın Azure kaynaklarını bilerek silmek istediğinizde:

```bash
azd down --force --purge
```

**Ne yapar:**
- `--force`: Onay istemi göstermez
- `--purge`: Desteklenen, geçici olarak silinmiş kaynakları da kalıcı olarak siler (örneğin Key Vault'ları), temizleme korumasının izin verdiği durumlarda. Yerel `.azure/` dizini silmez.

**Ne zaman kullanılır:** geçici bir ortamla işiniz bittiğinde. Kimlik doğrulama, kota veya yapılandırma hatalarına ilk yanıt olarak yıkıcı temizlemeyi kullanmayın.

---

## 🎪 Özgün İş Akışı Başvurusu

### Yeni Projeye Başlama
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### Geliştirme Döngüsü
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## Anlama `azd down --force --purge`
komutu, azd ortamınızı ve ilişkili tüm kaynakları tamamen kaldırmanın güçlü bir yoludur. Her bayrağın işlevi şöyledir: `azd down --force --purge` ne işe yaradığının özeti:
```
--force
```
- Onay istemlerini atlar.
- Elle girişin mümkün olmadığı otomasyon veya betiklerde kullanışlıdır.
- İzinleri, temizleme korumasını veya silme hatalarını aşmaz.

```
--purge
```
Desteklenen, geçici olarak silinmiş Azure kaynaklarını ek onay almadan kalıcı olarak siler. Temizleme koruması ve izinler geçerliliğini korur. Şunları **silmez:** yerel ortamları veya `.azure/` klasörünü.


### Neden ikisi birden kullanılır?
İkisini yalnızca seçili ortamın Azure kaynaklarını silmek ve kurtarılabilir kaynakları temizlemek istediğinizde kullanın. Bu, yıkıcı bir temizlemedir; genel bir onarım veya yerel durum sıfırlama yöntemi değildir.

Azure portalında kaynakları elle sildikten sonra ya da şablonlar, ortamlar veya kaynak grubu adlandırma kuralları arasında geçiş yaparken özellikle kullanışlıdır.


### Birden Fazla Ortamı Yönetme
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 Kimlik Doğrulama ve Kimlik Bilgileri

Dağıtım kimlik doğrulamasını (`azd auth login`) uygulama SDK'sı kimlik doğrulamasından ayırın (`DefaultAzureCredential`). Bunlar birbirinden ayrıdır. azd, varsayılan olarak Azure CLI kimlik bilgilerini kullanmaz.

### Azure CLI Kimlik Doğrulaması (`az login`)

azd için `azd auth login` komutunu çalıştırın. Aşağıdaki Azure CLI komutları isteğe bağlıdır ve `az` komutlarının kimliğini ayrı ayrı doğrular:

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### Kimlik Doğrulama Akışı
1. **Etkileşimli Oturum Açma**: Kimlik doğrulaması için varsayılan tarayıcınızı açar
2. **Cihaz Kodu Akışı**: Tarayıcı erişimi olmayan ortamlar için
3. **Hizmet Sorumlusu**: Otomasyon ve CI/CD senaryoları için
4. **Yönetilen Kimlik**: Azure'da barındırılan uygulamalar için

### DefaultAzureCredential Zinciri

`DefaultAzureCredential` belirli bir sırayla birden fazla kimlik bilgisi kaynağını otomatik olarak deneyerek kimlik doğrulama deneyimini basitleştiren bir kimlik bilgisi türüdür:

#### Uygulama SDK'sı Kimlik Bilgisi Zinciri

Zincirin tam yapısı Azure Identity SDK'sının diline, sürümüne, yüklenen eklentilere ve seçeneklere bağlıdır. Bu şema kavramsaldır; sabit bir azd kimlik doğrulama sırası değildir. Güncel SDK'lar Azure Developer CLI kimlik bilgilerini de içerebilir.
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### 1. Ortam Değişkenleri
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. İş Yükü Kimliği (Kubernetes/GitHub Actions)
Aşağıdakilerde otomatik olarak kullanılır:
- Azure Kubernetes Service (AKS) ve İş Yükü Kimliği
- OIDC federasyonu kullanan GitHub Actions
- Diğer federasyonlu kimlik senaryoları

#### 3. Yönetilen Kimlik
Şu tür Azure kaynakları için:
- Sanal Makineler
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. Geliştirici Araçları Entegrasyonu
- **Visual Studio**: Oturum açılmış hesabı otomatik olarak kullanır
- **VS Code**: Destek, SDK'ya ve desteklenen aracı bileşene/eklenti kurulumuna bağlıdır
- **Azure CLI**: Şunları kullanır: `az login` kimlik bilgileri (yerel geliştirmede en yaygın olanı)

### AZD Kimlik Doğrulama Kurulumu

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### Kimlik Doğrulama En İyi Uygulamaları

#### Yerel Geliştirme İçin
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI İçin/CD İş Hatları
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### Üretim Ortamları İçin
- Kullanın: **Yönetilen Kimlik'i** Azure kaynaklarında çalışırken
- Kullanın: **Hizmet Sorumlusu'nu** otomasyon senaryolarında
- Kimlik bilgilerini kodda veya yapılandırma dosyalarında saklamaktan kaçının
- Kullanın: **Azure Key Vault'u** hassas yapılandırmalar için

### Yaygın Kimlik Doğrulama Sorunları ve Çözümleri

#### Sorun: "Abonelik bulunamadı"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### Sorun: "Yetersiz izinler"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### Sorun: "Belirtecin süresi doldu"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### Farklı Senaryolarda Kimlik Doğrulama

#### Yerel Geliştirme
```bash
# Personal development account
az login
azd auth login
```

#### Ekip Geliştirme
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### Çok Kiracılı Senaryolar
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### Güvenlik Konuları

1. **Kimlik Bilgilerinin Saklanması**: Kimlik bilgilerini asla kaynak kodunda saklamayın
2. **Kapsam Sınırlaması**: Hizmet sorumluları için en az ayrıcalık ilkesini uygulayın
3. **Belirteç Döndürme**: Hizmet sorumlusu gizli bilgilerini düzenli olarak değiştirin
4. **Denetim İzi**: Kimlik doğrulama ve dağıtım etkinliklerini izleyin
5. **Ağ Güvenliği**: Mümkün olduğunda özel uç noktalar kullanın

### Kimlik Doğrulama Sorunlarını Giderme

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## Komutları Keşfetme

### Keşif
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### Proje Yönetimi
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### İzleme
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## En İyi Uygulamalar

### 1. Anlamlı Adlar Kullanın
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. Şablonlardan Yararlanın
- Mevcut şablonlarla başlayın
- İhtiyaçlarınıza göre özelleştirin
- Kuruluşunuz için yeniden kullanılabilir şablonlar oluşturun

### 3. Ortamları Yalıtın
- Geliştirme için ayrı ortamlar kullanın/hazırlık/üretim
- Yerel makineden doğrudan üretime dağıtım yapmayın
- Üretim dağıtımları için CI/CD iş hatlarını kullanın

### 4. Yapılandırma Yönetimi
- Gizli bilgiler için yönetilen kimlik ve Key Vault kullanın; sıradan `azd env set` değerler yerel ortamda düz metin olarak saklanır
- Yapılandırmayı sürüm denetiminde tutun
- Ortama özgü ayarları belgeleyin

## Öğrenme Süreci

### Başlangıç (1-2. Hafta)
1. azd'yi yükleyip kimlik doğrulaması yapın
2. Basit bir şablon dağıtın
3. Proje yapısını anlayın
4. Temel komutları öğrenin (up, down, deploy)

### Orta Düzey (3-4. Hafta)
1. Şablonları özelleştirin
2. Birden fazla ortamı yönetin
3. Altyapı kodunu anlayın
4. CI kurun/CD iş hatları

### İleri Düzey (5. hafta ve sonrası)
1. Özel şablonlar oluşturun
2. İleri düzey altyapı kalıpları
3. Çok bölgeli dağıtımlar
4. Kurumsal düzeyde yapılandırmalar

## Sonraki Adımlar

**📖 1. Bölümü Öğrenmeye Devam Edin:**
- [Yükleme ve Kurulum](installation.md) - azd'yi yükleyip yapılandırın
- [İlk Projeniz](first-project.md) - Uygulamalı öğreticiyi tamamlayın
- [Yapılandırma Kılavuzu](../chapter-03-configuration/configuration.md) - İleri düzey yapılandırma seçenekleri

**🎯 Sonraki Bölüme Hazır mısınız??**
- [2. Bölüm: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md) - Yapay zekâ uygulamaları oluşturmaya başlayın

## Ek Kaynaklar

- [Azure Developer CLI'ya Genel Bakış](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Şablon Galerisi](https://azure.github.io/awesome-azd/)
- [Topluluk Örnekleri](https://github.com/Azure-Samples)

---

## 🙋 Sık Sorulan Sorular

### Genel Sorular

**S: AZD ile Azure CLI arasındaki fark nedir?**

C: Azure CLI (`az`) tek tek Azure kaynaklarını yönetmek içindir. AZD (`azd`) uygulamaların tamamını yönetmek içindir:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**Şöyle düşünebilirsiniz::**
- `az` = Tek tek Lego parçalarıyla çalışmak
- `azd` = Bir araya getirilmiş Lego setleriyle çalışmak

---

**S: AZD'yi kullanmak için Bicep veya Terraform bilmem gerekir mi?**

C: Hayır! Şablonlarla başlayın:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

Altyapıyı özelleştirmek için Bicep'i daha sonra öğrenebilirsiniz. Şablonlar, öğrenmek için kullanabileceğiniz çalışan örnekler sunar.

---

**S: AZD şablonlarını çalıştırmanın maliyeti nedir?**

C: Maliyetler bölgeye, SKU'ya, çalışma süresine, veritabanı moduna ve model kullanımına göre değişir. Geliştirme ortamı, boşta kaldığında bile önemli aylık ücretlere yol açabilir; her yerde geçerli tek bir $50-150 aralığı olduğunu varsaymayın:

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**İpucu:** Kullanılabildiği yerlerde ücretsiz katmanlardan yararlanın:
- App Service: F1 (Ücretsiz) katman
- Azure OpenAI: genel olarak garanti edilmiş aylık ücretsiz belirteç kotası yoktur; güncel model ve teklif fiyatlarını kontrol edin
- Cosmos DB: uygun, sağlanan aktarım hızına sahip hesaplar ücretsiz katmanı seçebilir; sunucusuz şablonlar otomatik olarak bu kapsama girmez

---

**S: AZD'yi mevcut Azure kaynaklarıyla kullanabilir miyim?**

C: Evet, ancak sıfırdan başlamak daha kolaydır. AZD, tüm yaşam döngüsünü yönettiğinde en iyi şekilde çalışır. Mevcut kaynaklar için:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**S: Projemi ekip arkadaşlarımla nasıl paylaşabilirim?**

C: AZD projesini Git'e kaydedin (ancak .azure klasörünü KAYDETMİYİN):

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

Herkes aynı şablonlardan aynı altyapıyı elde eder.

---

### Sorun Giderme Soruları

**S: "azd up" işlemi yarıda başarısız oldu. Ne yapmalıyım?**

C: Hatayı kontrol edip düzeltin, ardından yeniden deneyin:

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

**En yaygın sorun:** Yanlış Azure aboneliğinin seçilmesi
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**S: Yeniden kaynak sağlamadan yalnızca kod değişikliklerini nasıl dağıtabilirim?**

C: Şunu kullanın: `azd deploy` şunun yerine: `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

Hız karşılaştırması:
- `azd up`: 10-15 dakika (altyapı sağlar)
- `azd deploy`: 2-5 dakika (yalnızca kod)

---

**S: Altyapı şablonlarını özelleştirebilir miyim?**

C: Evet! Bicep dosyalarını şurada düzenleyin: `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**İpucu:** Küçük değişikliklerle başlayın; önce SKU'ları değiştirin:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**S: AZD'nin oluşturduğu her şeyi nasıl silebilirim?**

C: Tek bir komut tüm kaynakları kaldırır:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**Şu durumlarda bunu mutlaka çalıştırın::**
- Bir şablonu test etmeyi bitirdiğinizde
- Başka bir projeye geçtiğinizde
- Temiz bir başlangıç yapmak istediğinizde

**Maliyet kontrolü:** Silme işlemini Azure'da onaylayın ve saklanan/paylaşılan kaynakları kontrol edin. Daha önce oluşmuş ücretler geçerliliğini korur.

---

**S: Azure Portal'daki kaynakları yanlışlıkla sildiysem ne olur?**

C: AZD durumu eşitlemesini kaybedebilir. Temiz başlangıç için:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### İleri Düzey Sorular

**S: AZD'yi CI/CD iş hatlarında kullanabilir miyim?**

C: Evet! GitHub Actions örneği:

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**S: Gizli bilgileri ve hassas verileri nasıl yönetebilirim?**

C: Key Vault'u açıkça kullanın. `azd env set` normal değerleri yerel ortam dosyasına yazar; otomatik olarak bir kasa oluşturmaz, rol atamaz veya gizli bilgileri uygulamanıza eklemez.

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

Uygun kasa izinlerine sahip olmanız gerekir. Altyapınız/uygulamanın da gizli bilgiyi kullanacak bileşene bağlaması ve çalışma zamanı kimliğine erişim vermesi gerekir. Çözümlenmiş gizli bilgi değerlerini günlüklerde yazdırmayın.

**Asla kaydetmeyin:**
- `.azure/` klasörü (ortam verilerini içerir)
- `.env` dosyalar (yerel gizli bilgiler)
- Bağlantı dizeleri

---

**S: Birden çok bölgeye dağıtım yapabilir miyim?**

C: Evet, her bölge için bir ortam oluşturun:

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

Gerçek çok bölgeli uygulamalar için Bicep şablonlarını, aynı anda birden çok bölgeye dağıtım yapacak şekilde özelleştirin.

---

**S: Takılırsam nereden yardım alabilirim?**

1. **AZD Belgeleri:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub Sorunları:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli kanalı
4. **Stack Overflow:** Etiket `azure-developer-cli`
5. **Bu Kurs:** [Sorun Giderme Kılavuzu](../chapter-07-troubleshooting/common-issues.md)

**İpucu:** Soru sormadan önce şunu çalıştırın:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
Daha hızlı yardım almak için sorunuza bu bilgileri ekleyin.

---

## 🎓 Sırada Ne Var?

Artık AZD'nin temel bilgilerini biliyorsunuz. Size uygun yolu seçin:

### 🎯 Yeni Başlayanlar İçin:
1. **Sonraki adım:** [Yükleme ve Kurulum](installation.md) - AZD'yi makinenize yükleyin
2. **Ardından:** [İlk Projeniz](first-project.md) - İlk uygulamanızı dağıtın
3. **Alıştırma:** Bu dersteki 3 alıştırmanın tamamını bitirin

### 🚀 Yapay Zekâ Geliştiricileri İçin:
1. **Şuraya geçin::** [2. Bölüm: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **Dağıtın:** Boş bir proje dizininde şununla başlayın: `azd init --template get-started-with-ai-chat .`
3. **Öğrenin:** Dağıtırken geliştirin

### 🏗️ Deneyimli Geliştiriciler İçin:
1. **Gözden geçirin:** [Yapılandırma Kılavuzu](../chapter-03-configuration/configuration.md) - İleri düzey ayarlar
2. **Keşfedin:** [Kod Olarak Altyapı](../chapter-04-infrastructure/provisioning.md) - Bicep'i derinlemesine inceleyin
3. **Oluşturun:** Teknoloji yığınınız için özel şablonlar oluşturun

---

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Mevcut Bölüm**: 1. Bölüm - Temeller ve Hızlı Başlangıç  
- **⬅️ Önceki**: [Kursa Genel Bakış](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ Sonraki**: [Yükleme ve Kurulum](installation.md)
- **🚀 Sonraki Bölüm**: [2. Bölüm: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->