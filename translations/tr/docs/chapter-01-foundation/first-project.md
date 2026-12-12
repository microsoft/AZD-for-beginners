# İlk Projeniz - Uygulamalı Öğretici

**Bölüm Navigasyonu:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Mevcut Bölüm**: Bölüm 1 - Temeller ve Hızlı Başlangıç
- **⬅️ Önceki**: [Kurulum ve Yapılandırma](installation.md)
- **➡️ Sonraki**: [Kendi Uygulamanızı Getirin](bring-your-own-app.md)
- **🚀 Sonraki Bölüm**: [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Giriş

İlk Azure Developer CLI projenize hoş geldiniz! React ön uç, Node.js API'si ve Azure Cosmos DB içeren bir yapılacaklar uygulaması dağıtacaksınız. Şablon, geçmişteki adını `todo-nodejs-mongo`koruyor; güncel altyapısı NoSQL için Cosmos DB kullanıyor. Bu nedenle indirilen README dosyasını ve `infra/` veritabanı API'sini adından çıkarsamak yerine onu inceleyin.

> Şu kaynaklarla karşılaştırılarak incelendi: `azd 1.37.2` ve Kasım 2026'da herkese açık olan şablon. Aşağıdaki örneklerde Bash kullanılır; JSON verilerini çıkarmak için ayrıca `jq`gerekir. Azure dağıtımları ücretlendirilir ve bu inceleme sırasında çalıştırılmamıştır.

> **Arşivlenmiş şablon bildirimi (2026-12-10):** Bu geçmişe dönük anlatımda kullanılan harici `todo-*` depolar
> artık arşivlenmiştir. Bu depoların bağımlılık/çalışma zamanı
> uyumluluğu, bu kursun mevcut örnek testleriyle doğrulanmamıştır. Bakımı sürdürülen bir ilk dağıtım için
> şu adımları izleyin:
> [yerel Flask API anlatımı](../../examples/container-app/simple-flask-api/README.md).
> Aşağıdaki eski şablon komutlarını şu anda önerilen yöntem olarak değerlendirmeyin.

## Öğrenme Hedefleri

Bu öğreticiyi tamamladığınızda şunları yapabileceksiniz:
- Şablonları kullanarak azd proje başlatma iş akışında ustalaşmak
- Azure Developer CLI proje yapısını ve yapılandırma dosyalarını anlamak
- Altyapı hazırlığıyla birlikte uygulamanın Azure'a dağıtımını gerçekleştirmek
- Uygulama güncelleme ve yeniden dağıtım stratejilerini uygulamak
- Geliştirme ve hazırlık için birden fazla ortamı yönetmek
- Kaynak temizleme ve maliyet yönetimi uygulamalarını kullanmak

## Öğrenme Çıktıları

Bu kursu tamamladığınızda şunları yapabileceksiniz:
- Şablonlardan bağımsız olarak azd projelerini başlatmak ve yapılandırmak
- azd proje yapılarında etkili biçimde gezinmek ve değişiklik yapmak
- Tek komutlarla tam yığın uygulamaları Azure'a dağıtmak
- Yaygın dağıtım sorunlarını ve kimlik doğrulama problemlerini gidermek
- Dağıtımın farklı aşamaları için birden fazla Azure ortamını yönetmek
- Uygulama güncellemeleri için sürekli dağıtım iş akışları uygulamak

## Başlarken

### Ön Koşullar Kontrol Listesi
- ✅ Azure Developer CLI yüklü ([Kurulum Kılavuzu](installation.md))
- ✅ AZD kimlik doğrulaması tamamlandı: `azd auth login`
- ✅ Sisteminizde Git yüklü
- ✅ Node.js 22 LTS (veya indirilen şablonun gerektirdiği desteklenen bir sürüm)
- ✅ Visual Studio Code (önerilir)

Devam etmeden önce depo kök dizininden kurulum doğrulayıcısını çalıştırın:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Kurulumunuzu Doğrulayın
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### İsteğe bağlı Azure CLI kimlik doğrulamasını doğrulayın

```bash
az account show
```

### Node.js sürümünü kontrol edin
```bash
node --version
```

## 1. Adım: Bir Şablon Seçin ve Başlatın

React ön ucu ve Node.js API arka ucu içeren popüler bir yapılacaklar uygulaması şablonuyla başlayalım.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Az Önce Ne Oldu?
- Şablon kodu yerel dizininize indirildi
- Hizmet tanımlarını içeren bir `azure.yaml` dosyası oluşturuldu
- Altyapı kodu şu dizinde ayarlandı: `infra/` dizini
- Bir ortam yapılandırması oluşturuldu

## 2. Adım: Proje Yapısını İnceleyin

azd'nin bizim için oluşturduklarına bakalım:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Şunları görmelisiniz:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Anlaşılması Gereken Temel Dosyalar

**azure.yaml** - azd projenizin kalbi:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Altyapı tanımı:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 3. Adım: Projenizi Özelleştirin (İsteğe bağlı)

Dağıtımdan önce uygulamayı özelleştirebilirsiniz:

### Ön Ucu Değiştirin
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Basit bir değişiklik yapın:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Ortam Değişkenlerini Yapılandırın
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Bu iki özel değer yalnızca yerel depolamayı gösterir. Standart şablon bunları kullanmaz: `WEBSITE_TITLE` ya da `API_VERSION`. Dolayısıyla bunlar uygulamayı değiştirmez. Yukarıdaki açık kaynak kodu düzenlemesi, görüntülenen başlığı değiştirir.

## 4. Adım: Azure'a Dağıtın

Şimdi heyecan verici kısma geldik: her şeyi Azure'a dağıtın!!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Dağıtım Sırasında Neler Oluyor?

İş akışı altyapıyı hazırlar ve/kodu paketleyip dağıtır. Tam sıralama şu dosya üzerinden özelleştirilebilir: `workflows.up` içinde `azure.yaml`; bu şablon önce sağlama, ardından dağıtım adımlarını belirtir. Her şablon için geçerli tek bir aşama sırası olduğunu varsaymayın.

### Beklenen Çıktı
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 5. Adım: Uygulamanızı Test Edin

### Uygulamanıza Erişin
Dağıtım çıktısında verilen URL'ye tıklayın veya istediğiniz zaman şu komutla alın:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Yapılacaklar Uygulamasını Test Edin
1. **Bir yapılacak iş ekleyin** - "Add Todo" düğmesine tıklayın ve bir görev girin
2. **Tamamlandı olarak işaretleyin** - Tamamlanan görevleri işaretleyin
3. **Öğeleri silin** - Artık ihtiyaç duymadığınız yapılacak işleri kaldırın

### Uygulamanızı İzleyin
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Dağıtımınızı Doğrulayın

Devam etmeden önce her şeyin gerçekten çalıştığını doğrulamak için bu kısa kontrol listesini uygulayın; "dağıtım başarılı oldu" demek "uygulama çalışıyor" demek değildir:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Dağıtımın doğrulandığını gösterenler::**
- ✅ `azd show` erişilebilir bir uç nokta URL'si listeliyor
- ✅ URL, tarayıcınızda hata vermeden açılıyor
- ✅ Temel özellikler çalışıyor: (ekleme/tamamlama/bir yapılacak işi silme)
- ✅ `azd monitor --logs` beklenmeyen hata olmadan isteklerin geldiğini gösteriyor

Kontrollerden biri başarısız olursa şu bölüme geçin: [Bölüm 7: Sorun Giderme](../chapter-07-troubleshooting/README.md).

## 6. Adım: Değişiklik Yapın ve Yeniden Dağıtın

Bir değişiklik yapalım ve güncellemenin ne kadar kolay olduğunu görelim:

### API'yi Değiştirin
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Özel bir yanıt başlığı ekleyin:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Yalnızca Kod Değişikliklerini Dağıtın
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 7. Adım: Birden Fazla Ortamı Yönetin

Değişiklikleri üretim ortamından önce test etmek için bir hazırlık ortamı oluşturun:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Ortamları Karşılaştırma
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 8. Adım: Kaynakları Temizleyin

Denemelerinizi bitirdiğinizde devam eden ücretlerden kaçınmak için kaynakları temizleyin:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klasik Uygulama ve Yapay Zekâ Destekli Uygulama: Aynı İş Akışı

Az önce geleneksel bir web uygulaması dağıttınız. Peki bunun yerine Microsoft Foundry Models ile desteklenen bir sohbet uygulaması gibi yapay zekâ destekli bir uygulama dağıtmak isteseydiniz?

Güzel haber şu: **iş akışı tamamen aynı.**

| Adım | Klasik Yapılacaklar Uygulaması | Yapay Zekâ Sohbet Uygulaması |
|------|-----------------|-------------|
| Başlatma (boş dizin) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Kimlik doğrulama | `azd auth login` | `azd auth login` |
| Dağıtma | `azd up` | `azd up` |
| İzleme | `azd monitor` | `azd monitor` |
| Temizleme | `azd down --force --purge` | `azd down --force --purge` |

Yaşam döngüsü komutları aynıdır ancak ön koşullar farklıdır. Bir yapay zekâ şablonu model erişimi, bölgesel kota, veri alımı ve ek yapılandırma gerektirebilir. Dağıtımdan önce README dosyasını okuyun; `azd up` eksik izinleri veya kotayı sağlayamaz.

azd'nin temel ilkesi şudur: **tek iş akışı, her tür iş yükü.** Bu öğreticide uyguladığınız başlatma, dağıtma, izleme, yeniden dağıtma ve temizleme becerileri yapay zekâ uygulamaları ve aracıları için de geçerlidir.

---

## Öğrendikleriniz

Tebrikler! Başarıyla şunları yaptınız:
- ✅ Bir şablondan azd projesi başlattınız
- ✅ Proje yapısını ve temel dosyaları incelediniz
- ✅ Azure'a tam yığın bir uygulama dağıttınız
- ✅ Kod değişiklikleri yaptınız ve yeniden dağıttınız
- ✅ Birden fazla ortamı yönettiniz
- ✅ Kaynakları temizlediniz

## 🎯 Beceri Doğrulama Alıştırmaları

### Alıştırma 1: Farklı Bir Şablon Dağıtın (15 dakika)
**Hedef**: azd init ve dağıtım iş akışındaki yetkinliğinizi gösterin

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Başarı Ölçütleri:**
- [ ] Uygulama hatasız dağıtılır
- [ ] Uygulama URL'sine tarayıcıdan erişilebilir
- [ ] Uygulama düzgün çalışır (ekleme/yapılacak işleri kaldırma)
- [ ] Tüm kaynaklar başarıyla temizlenir

### Alıştırma 2: Yapılandırmayı Özelleştirin (20 dakika)
**Hedef**: Yerel ortam değerlerini depolamayı, bunu çalışma zamanı yapılandırmasıyla karıştırmadan uygulayın

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Başarı Ölçütleri:**
- [ ] Özel ortam başarıyla oluşturulur
- [ ] Ortam değişkenleri ayarlanabilir ve alınabilir
- [ ] `azd env get-value APP_TITLE` çıktısını verir `My Custom Todo App`
- [ ] Kod veya altyapı bu değerleri kullanmadığı sürece standart uygulamayı neden değiştirmediklerini açıklayabilme/bunları kullanmıyor

### Alıştırma 3: Çoklu Ortam İş Akışı (25 dakika)
**Hedef**: Ortam yönetimi ve dağıtım stratejilerinde ustalaşın

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Başarı Ölçütleri:**
- [ ] Farklı yapılandırmalara sahip iki ortam oluşturulur
- [ ] Her iki ortam da başarıyla dağıtılır
- [ ] Ortamlar arasında geçiş yapmak için şunu kullanabilme: `azd env select`
- [ ] Ortam değişkenleri ortamlar arasında farklıdır
- [ ] Her iki ortam da başarıyla temizlenir

## 📊 İlerlemeniz

**Harcanan Süre**: ~60-90 dakika  
**Edinilen Beceriler**:
- ✅ Şablon tabanlı proje başlatma
- ✅ Azure kaynaklarını sağlama
- ✅ Uygulama dağıtım iş akışları
- ✅ Ortam yönetimi
- ✅ Yapılandırma yönetimi
- ✅ Kaynakları temizleme ve maliyet yönetimi

**Bir Sonraki Seviye**: Şunlar için hazırsınız: [Yapılandırma Kılavuzu](../chapter-03-configuration/configuration.md) gelişmiş yapılandırma kalıplarını öğrenmek!

## Yaygın Sorunları Giderme

### Kimlik Doğrulama Hataları
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Dağıtım Hataları
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Kaynak Adı Çakışmaları
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Bağlantı Noktası/Ağ Sorunları
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Sonraki Adımlar

İlk projenizi tamamladığınıza göre şu gelişmiş konuları inceleyin:

### 1. Altyapıyı Özelleştirin
- [Kod Olarak Altyapı](../chapter-04-infrastructure/provisioning.md)
- [Veritabanı altyapısı ekleyin](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI Kurun/CD
- [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md) - Eksiksiz CI/CD iş akışları
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - İşlem hattı yapılandırması

### 3. Üretim İçin En İyi Uygulamalar
- [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md) - Güvenlik, performans ve izleme

### 4. Daha Fazla Şablon Keşfedin
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Ek Kaynaklar

### Öğrenme Materyalleri
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Topluluk ve Destek
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer Topluluğu](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Şablonlar ve Örnekler
- [Resmî Şablon Galerisi](https://azure.github.io/awesome-azd/)
- [Topluluk Şablon Katkıları](https://github.com/Azure/awesome-azd)
- [Yapılacaklar Şablonu Kaynağı](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**İlk azd projenizi tamamladığınız için tebrikler!** Artık Azure'da harika uygulamaları güvenle oluşturup dağıtmaya hazırsınız.

---

**Bölüm Navigasyonu:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Mevcut Bölüm**: Bölüm 1 - Temeller ve Hızlı Başlangıç
- **⬅️ Önceki**: [Kurulum ve Yapılandırma](installation.md)
- **➡️ Sonraki**: [Kendi Uygulamanızı Getirin](bring-your-own-app.md)
- **🚀 Sonraki Bölüm**: [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->