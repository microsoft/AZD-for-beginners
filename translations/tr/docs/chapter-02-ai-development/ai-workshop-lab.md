# Yapay Zekâ Atölyesi Laboratuvarı: Yapay Zekâ Çözümlerinizi AZD ile Dağıtılabilir Hale Getirme

**Bölüm Gezinme:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar için AZD](../../README.md)
- **📖 Mevcut Bölüm**: Bölüm 2 - Yapay Zekâ Öncelikli Geliştirme
- **⬅️ Önceki**: [Yapay Zekâ Modeli Dağıtımı](ai-model-deployment.md)
- **➡️ Sonraki**: [Üretim Ortamları için Yapay Zekâ En İyi Uygulamaları](../chapter-08-production/production-ai-practices.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

## Atölye Çalışmasına Genel Bakış

Bu uygulamalı laboratuvar, geliştiricilere mevcut bir yapay zekâ şablonunu alıp Azure Developer CLI kullanarak dağıtma sürecinde rehberlik eder (AZD). Microsoft Foundry hizmetlerini kullanarak üretim ortamındaki yapay zekâ dağıtımları için temel kalıpları öğreneceksiniz.

> **Sürüm incelemesi (2026-11-04):** AZD komutlarına ilişkin yönergeler ve örnek yapılandırma adları, `azd` `1.37.2` sürümü ve bağlantısı verilen örneğin güncel yapılandırması temel alınarak denetlendi. Bu, belge incelemesidir; canlı dağıtım doğrulaması değildir. RAG laboratuvarı aracı uzantısını gerektirmez; aracı değerlendirmeleri için eski aracı değerlendirme komutları yerine ayrı `azure.ai.evaluations` uzantıyı ve [güncel değerlendirme iş akışını](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)kullanın.

**Süre:** 2-3 saat  
**Seviye:** Orta  
**Ön koşullar:** Temel Azure bilgisi, yapay zekâya aşinalık/ML kavramları

## 🎓 Öğrenme Hedefleri

Bu atölye çalışmasının sonunda şunları yapabileceksiniz:
- ✅ Mevcut bir yapay zekâ AZD şablonunu inceleyip kendi uygulamanızı dönüştürmeyi planlamak
- ✅ Microsoft Foundry hizmetlerini AZD ile yapılandırmak
- ✅ Yapay zekâ hizmetleri için güvenli kimlik bilgisi yönetimi uygulamak
- ✅ İzleme özellikli bir yapay zekâ referans uygulaması dağıtmak
- ✅ Yaygın yapay zekâ dağıtım sorunlarını gidermek

## Ön Koşullar

### Gerekli Araçlar
- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) yüklü olmalı
- [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli) yüklü olmalı
- [Git](https://git-scm.com/) yüklü olmalı
- Kod düzenleyici (VS Code önerilir)

Bu komut bloklarında Bash söz dizimi kullanılır (satır devamları ve `grep`)dahil. Windows'ta Git Bash/veya WSL kullanın ya da komutları PowerShell'e uyarlayın. Ayrıca, [örneğin yerel ortam kurulumunda](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment).

### listelenen dil, paket yöneticisi ve kapsayıcı araçlarını da yükleyin
- Azure Kaynakları (Kaynak sağlama ve rol atama izinlerine sahip bir Azure aboneliği)
- Katkıda Bulunan rolü tek başına RBAC atamaları oluşturamaz; yetkili bir rol yöneticisi veya örnekte belgelenen eşdeğer bir rol kullanın (Microsoft Foundry Models hizmetlerine erişim)
- veya erişim isteğinde bulunabilme

### Kaynak grubu oluşturma izinleri
- Ön Koşul Bilgileri
- Azure hizmetlerine ilişkin temel anlayış
- Komut satırı arabirimlerine aşinalık/Temel yapay zekâ (ML kavramları; API'ler, modeller, istemler)

## Laboratuvar Kurulumu

### 1. Adım: Ortamı Hazırlama

1. **Araç kurulumlarını doğrulayın:**
```bash
# Check AZD installation
azd version

# Check Azure CLI
az --version

# Login to Azure for AZD workflows
azd auth login

# Login to Azure CLI only if you plan to run az commands during diagnostics
az login
```

Birden fazla kiracıda çalışıyorsanız veya aboneliğiniz otomatik olarak algılanmıyorsa, komutu yeniden deneyin `azd auth login --tenant-id <tenant-id>`.

2. **Atölye çalışması deposunu klonlayın:**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## Modül 1: Yapay Zekâ Uygulamaları için AZD Yapısını Anlama

### Yapay Zekâ AZD Şablonunun Yapısı

Yapay zekâya hazır bir AZD şablonundaki temel dosyaları inceleyin:

```
azure-search-openai-demo/
├── azure.yaml              # AZD configuration
├── infra/                   # Infrastructure as Code
│   ├── main.bicep          # Main infrastructure template
│   ├── main.parameters.json # Environment parameters
│   ├── core/               # Shared infrastructure modules
│   └── app/                # Application-specific infrastructure
├── app/                    # Backend, frontend, and optional ingestion functions
├── scripts/               # Deployment scripts
└── .azure/               # AZD environment files
```

Denetlenmiş örnek değişebilir; `.azure/` ortam başlatıldıktan sonra görünür, yeni klonda görünmesi şart değildir. Bu şemaya uydurmak için eksik dizinler oluşturmak yerine, mevcut çalışma kopyasını inceleyin.

### **Laboratuvar Alıştırması 1.1: Yapılandırmayı İnceleme**

1. **azure.yaml dosyasını inceleyin:**
```bash
cat azure.yaml
```

**Dikkat edilmesi gerekenler:**
- Yapay zekâ bileşenlerine yönelik hizmet tanımları
- Ortam değişkeni eşlemeleri
- Ana bilgisayar yapılandırmaları

2. **main.bicep altyapısını inceleyin:**
```bash
cat infra/main.bicep
```

**Belirlenmesi gereken temel yapay zekâ kalıpları:**
- Microsoft Foundry Models hizmetinin sağlanması
- Azure AI Search tümleştirmesi
- Güvenli anahtar yönetimi
- Ağ güvenliği yapılandırmaları

### **Tartışma Konusu::** Bu Kalıplar Yapay Zekâ için Neden Önemli?

- **Hizmet Bağımlılıkları**: Yapay zekâ uygulamaları çoğu zaman eşgüdümlü çalışan birden fazla hizmet gerektirir
- **Güvenlik**: API anahtarları ve uç noktalar güvenli biçimde yönetilmelidir
- **Ölçeklenebilirlik**: Yapay zekâ iş yüklerinin kendine özgü ölçeklendirme gereksinimleri vardır
- **Maliyet Yönetimi**: Yapay zekâ hizmetleri doğru yapılandırılmazsa pahalı olabilir

## Modül 2: İlk Yapay Zekâ Uygulamanızı Dağıtma

### 2.1. Adım: Ortamı Başlatma

1. **Yeni bir AZD ortamı oluşturun:**
```bash
azd env new myai-workshop
```

2. **Gerekli parametreleri ayarlayın:**
```bash
# Set your preferred Azure region
azd env set AZURE_LOCATION eastus

# Optional: select a chat model supported by your region and quota
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
```

### 2.2. Adım: Altyapıyı ve Uygulamayı Dağıtma

1. **AZD ile dağıtın:**
```bash
azd up
```

**Şu işlem sırasında neler olur? `azd up`:**
- ✅ Microsoft Foundry Models hizmetini sağlar
- ✅ Azure AI Search hizmetini oluşturur
- ✅ Arka uç ve birlikte sunulan ön uç için Azure Container Apps'i kurar (geçerli örnek varsayılanında)
- ✅ Ağ ve güvenliği yapılandırır
- ✅ Uygulama kodunu dağıtır
- ✅ İzleme ve günlük kaydını kurar

2. **Dağıtımın ilerleyişini izleyin** ve oluşturulan kaynakları not edin.

### 2.3. Adım: Dağıtımınızı Doğrulama

1. **Dağıtılan kaynakları denetleyin:**
```bash
azd show
```

2. **Dağıtılan uygulamayı açın:**
```bash
azd show
```

şurada gösterilen web uç noktasını açın: `azd show` çıktı.

3. **Yapay zekâ işlevselliğini test edin:**
   - Web uygulamasına gidin
   - Örnek sorguları deneyin
   - Yapay zekâ yanıtlarının çalıştığını doğrulayın

### **Laboratuvar Alıştırması 2.1: Sorun Giderme Alıştırması**

**Senaryo**: Dağıtımınız başarılı oldu ancak yapay zekâ yanıt vermiyor.

**Denetlenecek yaygın sorunlar:**
1. **Kimlik Doğrulama**: Yönetilen kimliği ve rol atamalarını doğrulayın; API anahtarlarını yalnızca anahtar tabanlı kimlik doğrulamayı bilerek etkinleştirdiyseniz denetleyin
2. **Model kullanılabilirliği**: Bölgenizin modeli destekleyip desteklemediğini denetleyin
3. **Ağ bağlantısı**: Hizmetlerin birbiriyle iletişim kurabildiğinden emin olun
4. **RBAC izinleri**: Uygulamanın OpenAI'ye erişebildiğini doğrulayın

**Hata ayıklama komutları:**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## Modül 3: Yapay Zekâ Uygulamalarını İhtiyaçlarınıza Göre Özelleştirme

### 3.1. Adım: Yapay Zekâ Yapılandırmasını Değiştirme

1. **OpenAI modelini güncelleyin:**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

2. **Ek yapay zekâ hizmetleri ekleyin:**

Document Intelligence eklemek için `infra/main.bicep` dosyasını düzenleyin:

Aşağıdaki parça, eksiksiz bir şablon değil, açıklama amaçlı bir örnektir. Örnek zaten belge işleme hizmetleri sağlıyor olabilir: yinelenen kaynaklar eklemeden önce mevcut altyapısını inceleyin. Özel eklemeler için çıktıların, kimliklerin ve uygulama yapılandırmasının bağlanması gerekir.

```bicep
// Add to main.bicep
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: 'doc-intel-${uniqueString(resourceGroup().id)}'
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'F0'  // Free tier for workshop
  }
  properties: {
    customSubDomainName: 'doc-intel-${uniqueString(resourceGroup().id)}'
  }
}
```

### 3.2. Adım: Ortama Özel Yapılandırmalar

**En İyi Uygulama**: Geliştirme ve üretim ortamları için farklı yapılandırmalar kullanın.

1. **Üretim ortamı oluşturun:**
```bash
azd env new myai-production
```

2. **Üretime özel parametreleri ayarlayın:**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

Bu adlar örneğin [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json). `azd env set` dosyasından alınmıştır. Bir değer depolamak, rastgele bir değişkeni etkinleştirmez: şablonun bu değeri kullanması gerekir. Genel erişimi devre dışı bırakmadan önce örneğin [ağ yalıtımı kılavuzunu](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md) inceleyin ve altyapı değişikliklerini uygulamak için `azd up` kullanın. OpenAI SKU'su `S0` tek başına model aktarım hızını belirlemez; model dağıtım türü ve kapasitesi de önemlidir.

### **Laboratuvar Alıştırması 3.1: Maliyet Optimizasyonu**

**Görev**: Şablonu maliyet açısından verimli geliştirme için yapılandırın.

**Yapılacaklar:**
1. Atılabilir atölye ortamını seçin: `azd env select myai-workshop`.
2. Geçerli Search SKU'sunu ve model kapasitesini şuradan kaydedin: `infra/main.parameters.json` ve seçili ortamı.
3. Modeli doğruladıktan sonra aşağıdaki desteklenen girdileri kullanın/bölge kotasını:
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
4. Search SKU'sunu ve dağıtım kapasitesini portalda doğrulayın ve fiyatlandırma hesaplayıcısıyla farkı tahmin edin. Faturalama verilerinin hemen güncellenmesini beklemeyin.

**Başarı ölçütleri:** Search Basic kullanır, sohbet dağıtımı istenen desteklenen kapasiteye sahiptir ve uygulama hâlâ örnek bir soruyu yanıtlar. Kapasite `10` bir hız sınırı tahsisidir, belirteç fiyatı indirimi değildir. Search katmanı değişiklikleri kısıtlanabilir veya kaynağın yeniden oluşturulmasını gerektirebilir; üretim kaynaklarında deneme yapmayın. F0 hizmete özeldir ve Azure OpenAI model SKU'su değildir.

## Modül 4: Güvenlik ve Üretim Ortamları için En İyi Uygulamalar

### 4.1. Adım: Güvenli Kimlik Bilgisi Yönetimi

**Mevcut sorun**: Birçok yapay zekâ uygulaması API anahtarlarını koda sabitler veya güvenli olmayan depolama kullanır.

**AZD Çözümü**: Yönetilen Kimlik + Key Vault tümleştirmesi.

1. **Şablonunuzdaki güvenlik yapılandırmasını inceleyin:**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **Yönetilen Kimliğin çalıştığını doğrulayın:**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### 4.2. Adım: Ağ Güvenliği

1. **Özel uç noktaları etkinleştirin** örneğin desteklenen ağ yapılandırmasını kullanarak (henüz yapılandırılmamışsa).

Kendi şablonunuz için bu açıklama amaçlı parça, OpenAI uç noktası bağlantısını gösterir. Ayrıca bir VNet, özel DNS yapılandırması ve uygulama bağlantısı gerekir; zaten özel uç nokta modülleri içeren örneğe bunu değiştirmeden yapıştırmayın:
```bicep
// Private endpoint for OpenAI
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: 'pe-openai-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    subnet: {
      id: vnet.properties.subnets[0].id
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

### 4.3. Adım: İzleme ve Gözlemlenebilirlik

1. **Application Insights'ı yapılandırın:**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **Örneğin Application Insights tümleştirmesini etkinleştirin:**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

Örneğin izleme araçları telemetri üretir; rastgele bir `OPENAI_MONITOR_ENABLED` ayar yapay zekâ ölçümlerini etkinleştirmez. Model çağrıları, gecikme, hatalar ve belirteç kullanımı için izleri inceleyin; hassas istemleri veya yanıtları kaydetmekten kaçının.

### **Laboratuvar Alıştırması 4.1: Güvenlik Denetimi**

**Görev**: Dağıtımınızı güvenlik en iyi uygulamaları açısından inceleyin.

**Denetim Listesi:**
- [ ] Kodda veya yapılandırmada sabit kodlanmış gizli bilgi yok
- [ ] Hizmetler arası kimlik doğrulamada Yönetilen Kimlik kullanılıyor
- [ ] Key Vault hassas yapılandırmaları depoluyor
- [ ] Ağ erişimi uygun biçimde kısıtlanmış
- [ ] İzleme ve günlük kaydı etkin

## Modül 5: Kendi Yapay Zekâ Uygulamanızı Dönüştürme

### 5.1. Adım: Değerlendirme Çalışma Sayfası

**Uygulamanızı dönüştürmeden önce**, şu soruları yanıtlayın:

1. **Uygulama Mimarisi:**
   - Uygulamanız hangi yapay zekâ hizmetlerini kullanıyor?
   - Hangi işlem kaynaklarına ihtiyaç duyuyor?
   - Bir veritabanı gerekiyor mu?
   - Hizmetler arasındaki bağımlılıklar neler?

2. **Güvenlik Gereksinimleri:**
   - Uygulamanız hangi hassas verileri işliyor?
   - Hangi uyumluluk gereksinimleriniz var?
   - Özel ağ bağlantısına ihtiyacınız var mı?

3. **Ölçeklendirme Gereksinimleri:**
   - Beklenen yükünüz nedir?
   - Otomatik ölçeklendirmeye ihtiyacınız var mı?
   - Bölgeyle ilgili gereksinimler var mı?

### 5.2. Adım: AZD Şablonunuzu Oluşturma

**Uygulamanızı dönüştürmek için bu kalıbı izleyin:**

**Yalnızca iskelet oluşturma:** Bu bölümde API,/web uygulaması kaynak kodu, ana bilgisayar altyapısı, model dağıtımları, kimlik/RBAC veya tamamlanmış bir `main.parameters.json`sunulmamaktadır. Kaynak grubu kapsamındaki Bicep, modül bileşimini gösterir; tipik bir AZD abonelik kapsamlı giriş noktası kaynak grubu oluşturmalı ve modülü bu kapsamda çağırmalıdır. Yalnızca bu parçaları kopyaladıktan sonra `azd up` uygulamanın tamamını dağıtmasını beklemeyin. Çalıştırılabilir bir başlangıç noktası için Modül 1'deki RAG şablonunu kullanmaya devam edin.

1. **Temel yapıyı oluşturun:**
```bash
mkdir my-ai-app-azd
cd my-ai-app-azd

# Initialize AZD template
azd init --template minimal .
```

2. **azure.yaml dosyasını oluşturun:**
```yaml
# Metadata
name: my-ai-app
metadata:
  template: my-ai-app-template@0.0.1-beta

# Services definition
services:
  api:
    project: ./api
    host: containerapp
  web:
    project: ./web
    host: staticwebapp
    
# Hooks for custom deployment logic  
hooks:
  predeploy:
    shell: sh
    run: echo "Preparing AI models..."
```

3. **Altyapı şablonlarını oluşturun:**

**infra/main.bicep** - Ana şablon:
```bicep
@description('Primary location for all resources')
param location string = resourceGroup().location

@description('Name of the OpenAI service')
param openAIServiceName string = 'openai-${uniqueString(resourceGroup().id)}'

// Your AI services here
module openAI 'modules/openai.bicep' = {
  name: 'openai'
  params: {
    name: openAIServiceName
    location: location
  }
}
```

**infra/modules/openai.bicep** - OpenAI modülü:
```bicep
@description('Name of the OpenAI service')
param name string

@description('Location for the OpenAI service')
param location string

resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: name
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: name
    disableLocalAuth: true
  }
}

output endpoint string = openAIAccount.properties.endpoint
output name string = openAIAccount.name
```

### **Laboratuvar Alıştırması 5.1: Şablon Oluşturma Görevi**

**Görev**: Belge işleyen bir yapay zekâ uygulaması için AZD şablonu oluşturun.

**Gereksinimler:**
- İçerik analizi için Microsoft Foundry Models
- OCR için Document Intelligence
- Belge yüklemeleri için Storage Account
- İşleme mantığı için Function App
- Kullanıcı arayüzü için web uygulaması

**Ek puanlar:**
- Uygun hata işleme ekleyin
- Maliyet tahmini ekleyin
- İzleme panoları kurun

## Modül 6: Yaygın Sorunları Giderme

### Yaygın Dağıtım Sorunları

#### Sorun 1: OpenAI Hizmet Kotası Aşıldı
**Belirtiler:** Dağıtım kota hatasıyla başarısız oluyor
**Çözümler:**
```bash
# Check current quotas
az cognitiveservices usage list --location eastus

# Request quota increase, OR try a new disposable environment in another region.
# Azure resources cannot be relocated merely by changing AZURE_LOCATION.
azd env new myai-quota-test
azd env set AZURE_LOCATION westus2
azd up
```

#### Sorun 2: Model Bölgede Kullanılamıyor
**Belirtiler:** Yapay zekâ yanıtları başarısız oluyor veya model dağıtım hataları oluşuyor
**Çözümler:**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### Sorun 3: İzin Sorunları
**Belirtiler:** Yapay zekâ hizmetleri çağrılırken 403 Forbidden hataları oluşuyor
**Çözümler:**
```bash
# Check role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Add missing roles
az role assignment create \
  --assignee YOUR_PRINCIPAL_ID \
  --role "Cognitive Services OpenAI User" \
  --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG
```

### Performans Sorunları

#### Sorun 4: Yapay Zekâ Yanıtları Yavaş
**İnceleme adımları:**
1. Performans ölçümleri için Application Insights'ı denetleyin
2. Azure portalında OpenAI hizmeti ölçümlerini inceleyin
3. Ağ bağlantısını ve gecikmeyi doğrulayın

**Çözümler:**
- Sık kullanılan sorgular için önbelleğe alma uygulayın
- Kullanım senaryonuza uygun OpenAI modelini kullanın
- Uygulama çoğaltmalarını yalnızca modelin RPM/ve TPM sınırlarını denetledikten sonra ölçeklendirin; Azure OpenAI dağıtımları, veritabanlarındaki gibi genel bir "salt okunur çoğaltma" ayarı sunmaz

### **Laboratuvar Alıştırması 6.1: Hata Ayıklama Görevi**

**Senaryo**: Dağıtımınız başarılı oldu ancak uygulama 500 hataları döndürüyor.

**Hata ayıklama görevleri:**
1. Uygulama günlüklerini denetleyin
2. Hizmet bağlantısını doğrulayın
3. Kimlik doğrulamayı test edin
4. Yapılandırmayı gözden geçirin

**Kullanılacak araçlar:**
- `azd show` dağıtım genel görünümü için
- Ayrıntılı hizmet günlükleri için Azure portalı
- Uygulama telemetrisi için Application Insights

## Modül 7: İzleme ve Optimizasyon

### Adım 7.1: Kapsamlı İzlemeyi Ayarlama

1. **Özel panolar oluşturun:**

Azure portalına gidin ve aşağıdakileri içeren bir pano oluşturun:
- OpenAI istek sayısı ve gecikme süresi
- Uygulama hata oranları
- Kaynak kullanımı
- Maliyet takibi

2. **Uyarıları ayarlayın:**
```bash
# Failed-request count on the Application Insights component (not a percentage)
az monitor metrics alert create \
  --name "AI-App-Failed-Requests" \
  --resource-group YOUR_RG \
  --scopes YOUR_APPLICATION_INSIGHTS_RESOURCE_ID \
  --condition "count requests/failed > 10" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "More than 10 failed requests in five minutes"
```

Bileşenin istek telemetrisi oluşturduğunu doğrulayın ve bildirim gerekiyorsa bir eylem grubu ekleyin. Metrik bir sayıdır, hata yüzdesi değildir; oran uyarısı için uygun bir sorgu ve payda gerekir.

### Adım 7.2: Maliyet Optimizasyonu

1. **Mevcut maliyetleri analiz edin:**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

Tarih yer tutucularını değiştirin. Tüketim API'sinin desteği faturalandırma anlaşmasına göre değişir; kullanım ayrıntıları mevcut değilse portalda Cost Management'ı kullanın. Maliyet verileri gecikmeli gelir; gerçek zamanlı bir test ölçütü değildir.

2. **Maliyet denetimlerini uygulayın:**
- Bütçe uyarılarını ayarlayın
- Otomatik ölçeklendirme ilkelerini kullanın
- İstek önbelleğe alma işlemini uygulayın
- OpenAI için belirteç kullanımını izleyin

### **Laboratuvar Çalışması 7.1: Performans Optimizasyonu**

**Görev**: Yapay zekâ uygulamanızı hem performans hem de maliyet açısından optimize edin.

**İyileştirilecek ölçütler:**
- Ortalama yanıt süresini %20 azaltın
- Aylık maliyetleri %15 azaltın
- %99,9 kullanılabilirlik SLO'su ve ölçüm aralığı belirleyin (Kısa bir laboratuvar çalışması, aylık çalışma süresini kanıtlayamaz)

**Deneyebileceğiniz stratejiler:**
- Yanıt önbelleğe alma işlemini uygulayın
- İstemleri belirteç kullanımını verimli kılacak şekilde optimize edin
- Uygun işlem SKU'larını kullanın
- Uygun otomatik ölçeklendirmeyi ayarlayın

## Son Görev: Baştan Sona Uygulama

### Görev Senaryosu

Bu, **isteğe bağlı bir mimari/tasarım görevidir;**, sağlanan, çalıştırılabilir bir alıştırma veya üretim sertifikasyonu değildir. Yapay zekâ destekli bir müşteri hizmetleri sohbet robotu önerin ve hangi gereksinimlerin daha fazla uygulama ve kanıt gerektirdiğini belgeleyin:

**İşlevsel Gereksinimler:**
- Müşteri etkileşimleri için web arayüzü
- Yanıtlar için Microsoft Foundry Models ile tümleştirme
- Azure AI Search kullanarak belge arama özelliği
- Mevcut müşteri veritabanıyla tümleştirme
- Çok dilli destek

**İşlevsel Olmayan Gereksinimler:**
- Eşzamanlı 1000 kullanıcıyı destekleme
- %99,9 çalışma süresi SLA'sı
- SOC 2 uyumluluğu
- Maliyet üst sınırı $500/ay
- Birden çok ortama dağıtım (geliştirme, hazırlık, üretim)

Bunlar, aynı anda garanti edilmeyen varsayımsal paydaş kısıtlarıdır. Maliyetleri tahmin etmeden önce istek hızını, istem/çıktı boyutlarını ve oturum süresini belirleyin; eşzamanlı 1.000 kullanıcı, iş yükünü belirlemez veya $500 dolarlık bir bütçenin uygulanabilir olduğunu kanıtlamaz. SOC 2, AZD şablonuyla etkinleştirilen bir ayar değil, kurumsal denetim sonucudur. Ödünleşimleri belirleyin ve uygulanamaz kısıtları kanıtlarla reddedin.

### Uygulama Adımları

1. **Mimarinin tasarımını yapın**
2. **AZD şablonunu oluşturun**
3. **Güvenlik önlemlerini uygulayın**
4. **İzleme ve uyarıları ayarlayın**
5. **Dağıtım işlem hatları oluşturun**
6. **Çözümü belgeleyin**

### Değerlendirme Ölçütleri

- ✅ **İşlevsellik**: Uygulanan özellikler gösteriliyor ve kalan eksiklikler açıkça belirtiliyor mu?
- ✅ **Güvenlik**: En iyi uygulamalar hayata geçiriliyor mu?
- ✅ **Ölçeklenebilirlik**: İş yükünü kaldırabilir mi?
- ✅ **Bakım yapılabilirlik**: Kod ve altyapı iyi düzenlenmiş mi?
- ✅ **Maliyet**: Bütçe sınırları içinde kalıyor mu?

## Ek Kaynaklar

### Microsoft Belgeleri
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Microsoft Foundry Models Hizmeti Belgeleri](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [Microsoft Foundry Belgeleri](https://learn.microsoft.com/azure/ai-studio/)

### Örnek Şablonlar
- [Microsoft Foundry Models Sohbet Uygulaması](https://github.com/Azure-Samples/azure-search-openai-demo)
- [OpenAI Sohbet Uygulaması Hızlı Başlangıç](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso Sohbeti](https://github.com/Azure-Samples/contoso-chat)

### Topluluk Kaynakları
- [Microsoft Foundry Discord](https://discord.gg/microsoft-azure)
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Harika AZD Şablonları](https://azure.github.io/awesome-azd/)

## 🎓 Tamamlama Kontrol Noktası

Tebrikler! Yapay Zekâ Atölyesi Laboratuvarını tamamladınız. Artık şunları yapabiliyor olmalısınız:

- ✅ Mevcut bir yapay zekâ uygulamasını AZD şablonuna uyarlamayı açıklamak
- ✅ Bir yapay zekâ referans uygulamasını dağıtmak ve test etmek
- ✅ Yapay zekâ iş yükleri için en iyi güvenlik uygulamalarını hayata geçirmek
- ✅ Yapay zekâ uygulaması performansını izlemek ve optimize etmek
- ✅ Yaygın dağıtım sorunlarını gidermek

**Temizleme:** Çalıştırın `azd env list`, bu laboratuvar çalışmasında oluşturulan, silinebilecek her ortamı seçin (`myai-workshop`, dağıtılmışsa `myai-production`/`myai-quota-test`)komutunu çalıştırın `azd down` her birinde. Silme planını gözden geçirin; yalnızca bir ortamın yerel yapılandırmasını silmek Azure kaynaklarını silmez. Anlamadığınız sürece `--purge` işlemini kullanmayın; bu, geri alınamayan ve geçici silinmiş kaynakların kaldırılmasına neden olur.

### Sonraki Adımlar
1. Bu kalıpları kendi yapay zekâ projelerinize uygulayın
2. Şablonları topluluğa katkı olarak sunun
3. Devam eden destek için Microsoft Foundry Discord'a katılın
4. Çok bölgeli dağıtımlar gibi ileri konuları keşfedin

---

**Atölye Geri Bildirimi**: Deneyiminizi paylaşarak bu atölyeyi geliştirmemize yardımcı olun: [Microsoft Foundry Discord #Azure kanalı](https://discord.gg/microsoft-azure).

---

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Odaklı Geliştirme
- **⬅️ Önceki**: [Yapay Zekâ Modeli Dağıtımı](ai-model-deployment.md)
- **➡️ Sonraki**: [Üretim İçin Yapay Zekâ En İyi Uygulamaları](../chapter-08-production/production-ai-practices.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

**Yardıma mı ihtiyacınız var?** AZD ve yapay zekâ dağıtımları hakkında destek ve tartışmalar için topluluğumuza katılın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->