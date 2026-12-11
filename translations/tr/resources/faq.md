# Sıkça Sorulan Sorular (SSS)

**Bölümlere Göre Yardım Alın**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../README.md)
- **🚆 Kurulum Sorunları**: [Bölüm 1: Kurulum ve Yapılandırma](../docs/chapter-01-foundation/installation.md)
- **🤖 Yapay Zekâ Soruları**: [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 Sorun Giderme**: [Bölüm 7: Sorun Giderme ve Hata Ayıklama](../docs/chapter-07-troubleshooting/common-issues.md)

## Giriş

Bu kapsamlı SSS, Azure Developer CLI (azd) ve Azure dağıtımlarıyla ilgili en sık sorulan soruların yanıtlarını sunar. Yaygın sorunlara hızlı çözümler bulun, en iyi uygulamaları öğrenin ve azd kavramlarıyla iş akışları hakkında açıklama edinin.

## Öğrenme Hedefleri

Bu SSS'yi gözden geçirerek şunları yapabileceksiniz:
- Azure Developer CLI ile ilgili yaygın sorulara ve sorunlara hızlı yanıtlar bulmak
- Uygulamaya dönük soru-cevap biçimiyle temel kavramları ve terminolojiyi anlamak
- Sık karşılaşılan sorunlar ve hata senaryoları için sorun giderme çözümlerine erişmek
- Optimizasyonla ilgili sık sorulan sorular aracılığıyla en iyi uygulamaları öğrenmek
- Uzman düzeyindeki sorular aracılığıyla gelişmiş özellikleri ve yetenekleri keşfetmek
- Maliyet, güvenlik ve dağıtım stratejisiyle ilgili önerilere verimli biçimde başvurmak

## Öğrenme Çıktıları

Bu SSS'ye düzenli olarak başvurduğunuzda şunları yapabileceksiniz:
- Sunulan çözümleri kullanarak yaygın Azure Developer CLI sorunlarını bağımsız olarak gidermek
- Dağıtım stratejileri ve yapılandırmaları hakkında bilinçli kararlar vermek
- azd ile diğer Azure araçları ve hizmetleri arasındaki ilişkiyi anlamak
- Topluluk deneyimine ve uzman önerilerine dayalı en iyi uygulamaları uygulamak
- Kimlik doğrulama, dağıtım ve yapılandırma sorunlarını etkili biçimde gidermek
- SSS'deki bilgiler ve önerilerle maliyetleri ve performansı iyileştirmek

## İçindekiler

- [Başlarken](#getting-started)
- [Kimlik Doğrulama ve Erişim](#authentication--access)
- [Şablonlar ve Projeler](#templates--projects)
- [Dağıtım ve Altyapı](#deployment--infrastructure)
- [Yapılandırma ve Ortamlar](#configuration--environments)
- [Sorun Giderme](#troubleshooting)
- [Maliyet ve Faturalandırma](#cost--billing)
- [En İyi Uygulamalar](#best-practices)
- [İleri Düzey Konular](#advanced-topics)

---

## Başlarken

### S: Azure Developer CLI (azd)?
**Y**: Azure Developer CLI (azd) uygulamanızı yerel geliştirme ortamınızdan Azure'a taşıma sürecini hızlandıran, geliştirici odaklı bir komut satırı aracıdır. Şablonlar aracılığıyla en iyi uygulamaları sunar ve tüm dağıtım yaşam döngüsüne yardımcı olur.

### S: azd, Azure CLI'dan nasıl farklıdır?
**Y**: 
- **Azure CLI**: Azure kaynaklarını yönetmeye yönelik genel amaçlı araç
- **azd**: Uygulama dağıtım iş akışlarına odaklanan geliştirici aracı
- azd'nin kendine özgü bir kimlik doğrulama ve dağıtım iş akışı vardır; Azure CLI ise ayrı ve tamamlayıcı bir araçtır
- azd; şablonlar, ortam yönetimi ve dağıtım otomasyonu içerir

### S: azd'yi kullanmak için Azure CLI'ı yüklemem gerekir mi?
**Y**: Temel AZD iş akışı için gerekmez. Şununla kimlik doğrulayın: `azd auth login`. Bir şablon kancası veya alıştırma açıkça `az` komutlarını çalıştırıyorsa Azure CLI'ı ayrıca yükleyin.

### S: azd hangi programlama dillerini destekler?
**Y**: azd dilden bağımsızdır. Şunlarla çalışır:
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- Statik web siteleri
- Kapsayıcılaştırılmış uygulamalar

### S: azd'yi mevcut projelerle kullanabilir miyim?
**Y**: Evet! Şunlardan birini yapabilirsiniz:
1. Mevcut projelere azd yapılandırması eklemek için `azd init` kullanın
2. Mevcut projeleri azd şablon yapısına uyarlayın
3. Mevcut mimarinizi temel alarak özel şablonlar oluşturun

### S: Foundry uzantısının genel kullanıma sunulmasıyla neler değişti?
**Y**: Foundry uzantı `microsoft.foundry` paketi 5 Kasım 2026'da 1.0 sürümüne ve genel kullanılabilirlik aşamasına ulaştı. AZD 1.37.0+ ile aracıları, bağlantıları, denetleyiciyi, projeleri, rutinleri, becerileri ve araç kutularını kapsayan yedi temel uzantıyı yüklemek için `azd ext install microsoft.foundry` kullanın. Bu yeni bir komut ad alanı değildir ve bileşenlerinin sürümleri birbirinden bağımsızdır. Değerlendirmeler, veri kümeleri, ince ayar ve özel modeller ayrı olarak yüklenir; isteğe bağlı önizleme özellikleri, paket genel kullanıma sunuldu diye genel kullanılabilirliğe geçmez.

barındırılan aracı [adım adım kılavuzu](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13+ ve güncel uv kullanır. `azd ai agent run` Agent Inspector'ı yerel olarak açar; ancak model çağrıları Azure'ı kullanmaya devam eder ve ücretlendirilir. Kod modu `azd deploy` yerel bir kapsayıcı derlemesi gerektirmeden kaynak kodunu uzaktaki bir derleme için yükler.

### S: `azd down` mevcut bir Foundry projesinden barındırılan bir aracıyı kaldırır mı?
**Y**: Barındırılan aracı hızlı başlangıcında açıklanan mevcut projeyi yeniden kullanma senaryosunda hayır: proje, barındırılan aracı ve diğer kaynaklar olduğu gibi kalır. İstenmeyen kaynakları, paylaşılan kaynakları silmeden ayrıca kaldırın. Ortam yeni bir Foundry projesi oluşturduysa, `azd down` bu projenin kaynak grubunu ve içindeki her şeyi siler. Onaylamadan önce [temizleme yönergelerini](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) ve silme istemlerini inceleyin.

---

## Kimlik Doğrulama ve Erişim

### S: azd ile Azure'da nasıl kimlik doğrularım?
**Y**: Kullanın: `azd auth login` Azure kimlik doğrulaması için bir tarayıcı penceresi açılır. CI/CD senaryolarında hizmet sorumluları veya yönetilen kimlikler kullanın.

### S: azd'yi birden fazla Azure aboneliğiyle kullanabilir miyim?
**Y**: Evet. Her ortam için hangi aboneliğin kullanılacağını belirtmek üzere `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` kullanın.

### S: azd ile dağıtım yapmak için hangi izinlere ihtiyacım var?
**Y**: Genellikle şunlara ihtiyacınız olur:
- **Contributor** kaynak grubu veya abonelik üzerinde rolü
- **User Access Administrator** rol atamaları gerektiren kaynakları dağıtıyorsanız
- Gerekli belirli izinler, şablona ve dağıtılan kaynaklara göre değişir

### S: azd'yi CI/CD işlem hatlarında kullanabilir miyim?
**Y**: Kesinlikle! azd, CI/CD tümleştirmesi için tasarlanmıştır. Kimlik doğrulama için hizmet sorumluları kullanın ve yapılandırma için ortam değişkenlerini ayarlayın.

### S: GitHub Actions'ta kimlik doğrulamayı nasıl yönetirim?
**Y**: İş yükü kimliği federasyonunu (OIDC)tercih edin ve bunu `azd pipeline config`ile yapılandırın. Oluşturulan iş akışı AZD'yi yükler ve federasyonlu bir kimlikle doğrudan AZD'de kimlik doğrulaması yapar. Tek başına bir `azure/login` adımı AZD oturumu açmaz. Mevcut bir iş içindeki oturum açma adımı şöyledir:
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

Oturum açtıktan sonra, amaçlanan AZD ortamı, abonelik ve konum yapılandırılmış durumdayken kaynakları sağlayın veya dağıtın. Kimliğin federasyonlu kimlik bilgisi, iş akışının deposuna/başvurusuna veya GitHub ortamına güvenmeli ve Azure rolleri istenen işlemlere izin vermelidir.

---

## Şablonlar ve Projeler

### S: azd şablonlarını nerede bulabilirim?
**Y**: 
- Resmî ve topluluk şablonları: [Awesome AZD](https://azure.github.io/awesome-azd/)
- Topluluk şablonları: GitHub'da "azd-template" araması yapın
- Mevcut şablonlara göz atmak için `azd template list` kullanın

### S: Özel bir şablonu nasıl oluşturabilirim?
**Y**: 
1. Mevcut bir şablon yapısıyla başlayın
2. Değiştirin: `azure.yaml`, altyapı dosyalarını ve uygulama kodunu
3. kullanarak kapsamlı biçimde test edin `azd up`
4. Uygun etiketlerle GitHub'da yayımlayın

### S: azd'yi şablon olmadan kullanabilir miyim?
**Y**: Evet, gerekli yapılandırma dosyalarını oluşturmak için mevcut bir projede `azd init` kullanın. Şunları ve altyapı dosyalarını `azure.yaml` elle yapılandırmanız gerekir.

### S: Resmî ve topluluk şablonları arasındaki fark nedir?
**Y**: 
- **Resmî şablonlar**: Microsoft tarafından bakımı yapılır, düzenli olarak güncellenir ve kapsamlı belgeler sunar
- **Topluluk şablonları**: Geliştiriciler tarafından oluşturulur; özel kullanım alanları olabilir ve kalite ile bakım düzeyi değişebilir

### S: Projemdeki bir şablonu nasıl güncellerim?
**Y**: Şablonlar otomatik olarak güncellenmez. Şunları yapabilirsiniz:
1. Kaynak şablondaki değişiklikleri elle karşılaştırıp birleştirmek
2. Güncellenmiş şablonu kullanarak `azd init` sıfırdan başlamak
3. Güncellenmiş şablonlardaki belirli iyileştirmeleri seçerek almak

---

## Dağıtım ve Altyapı

### S: azd hangi Azure hizmetlerini dağıtabilir?
**Y**: azd, Bicep/ve ARM şablonları aracılığıyla tüm Azure hizmetlerini dağıtabilir. Bunlar arasında şunlar bulunur:
- App Services, Container Apps, Functions
- Veritabanları (SQL, PostgreSQL, Cosmos DB)
- Storage, Key Vault, Application Insights
- Ağ, güvenlik ve izleme kaynakları

### S: Birden fazla bölgeye dağıtım yapabilir miyim?
**Y**: Evet, Bicep şablonlarınızda birden fazla bölge yapılandırın ve her ortam için konum parametresini uygun şekilde ayarlayın.

### S: Veritabanı şeması geçişlerini nasıl yönetirim?
**Y**: Dağıtım kancalarını `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### S: Uygulamaları dağıtmadan yalnızca altyapıyı dağıtabilir miyim?
**Y**: Evet, şablonlarınızda tanımlanan yalnızca altyapı bileşenlerini dağıtmak için `azd provision` kullanın.

### S: Mevcut Azure kaynaklarına nasıl dağıtım yaparım?
**Y**: Evet, şablon destekliyorsa. Bicep'in `existing` bildirimlerini veya şablonda belgelenen mevcut kaynak parametrelerini kullanarak mevcut kaynaklara başvurun ve uygulama hizmetlerini amaçlanan hedeflerle eşleyin. Bu işlem sahipliği içe aktarmaz veya eksik izinleri otomatik olarak oluşturmaz. Dağıtımdan önce şablonu inceleyin.

### S: Bicep yerine Terraform kullanabilir miyim?
**Y**: Evet. AZD, Bicep'in yanı sıra Terraform'u da destekler. Terraform tabanlı bir şablon seçin veya `infra.provider: terraform` içinde `azure.yaml`, uygun Terraform dosyaları ve durum/arka uç yapılandırmasıyla ayarlayın. Bkz. [Terraform iş akışı](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## Yapılandırma ve Ortamlar

### S: Farklı ortamları nasıl yönetirim (geliştirme, hazırlık, üretim)?
**Y**: ile ayrı ortamlar oluşturun ve her biri için farklı ayarlar yapılandırın: `azd env new <environment-name>` kullanın
```bash
azd env new development
azd env new staging  
azd env new production
```

### S: Ortam yapılandırmaları nerede depolanır?
**Y**: Proje dizininizdeki `.azure` klasöründe. Her ortamın yapılandırma dosyalarını içeren kendi klasörü vardır.

### S: Ortama özgü yapılandırmayı nasıl ayarlarım?
**Y**: Ortam değişkenlerini yapılandırmak için `azd env set` kullanın:
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### S: Ortam yapılandırmalarını ekip üyeleri arasında paylaşabilir miyim?
**Y**: klasörü hassas bilgiler içerir ve sürüm denetimine kaydedilmemelidir. Bunun yerine: `.azure` Gerekli ortam değişkenlerini belgeleyin
1. Ortamları ayarlamak için dağıtım betiklerini kullanın
2. Hassas yapılandırmalar için Azure Key Vault kullanın
3. kullanın

### S: Şablon varsayılanlarını nasıl geçersiz kılarım?
**Y**: Şablon parametrelerine karşılık gelen ortam değişkenlerini ayarlayın:
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

Dağıtımı yalnızca şablonun kullandığı değişkenler etkiler. `SKU_NAME` yukarıdaki, evrensel bir AZD ayarı değil, özel bir girdi örneğidir.

---

## Sorun Giderme

### S: `azd up` neden başarısız oluyor?
**Y**: Yaygın nedenler:
1. **Kimlik doğrulama sorunları**: Çalıştırın: `azd auth login`
2. **Yetersiz izinler**: Azure rol atamalarınızı kontrol edin
3. **Kaynak adlandırma çakışmaları**: Çakışan kaynağı ve şablonun adlandırma girdilerini inceleyin; yalıtım gerektiğinde `azd env new` ile ayrı bir ortam oluşturun
4. **Kota/ve kapasite sorunları**: Bölgesel kullanılabilirliği kontrol edin
5. **Şablon hataları**: Bicep şablonlarını doğrulayın

### S: Dağıtım hatalarında nasıl hata ayıklayabilirim?
**Y**: 
1. Ayrıntılı çıktı için `azd deploy --debug` kullanın
2. Azure portalındaki dağıtım geçmişini kontrol edin
3. Azure portalındaki Etkinlik Günlüğü'nü inceleyin
4. Mevcut ortam durumunu görüntülemek için `azd show` kullanın

### S: Ortam değişkenlerim neden çalışmıyor?
**Y**: Şunları kontrol edin:
1. Değişken adları şablon parametreleriyle tam olarak eşleşiyor
2. Boşluk içeren değerler doğru biçimde tırnak içine alınmış
3. Ortam seçili: `azd env select <environment>`
4. Değişkenler doğru ortamda ayarlanmış

### S: Başarısız dağıtımları nasıl temizlerim?
**Y**: 
```bash
azd down
```
Önce seçili ortamı ve silme onayını gözden geçirin. Bu işlem, yerel `.azure` ortam yapılandırmasını değil, sağlanan Azure kaynaklarını siler. `--purge` ayrıca desteklenen ve geçici olarak silinmiş kaynakların kalıcı olarak silinmesini ister; saklama/temizleme koruması bu işlemi engelleyebilir. Bu, olağan bir kurtarma adımı değildir.

### S: Dağıtımdan sonra uygulamama neden erişemiyorum?
**Y**: Şunları kontrol edin:
1. Dağıtım başarıyla tamamlandı
2. Uygulama çalışıyor (Azure portalındaki günlükleri kontrol edin)
3. Ağ güvenlik grupları trafiğe izin veriyor
4. DNS ve/özel etki alanları doğru yapılandırılmış

---

## Maliyet ve Faturalandırma

### S: azd dağıtımlarının maliyeti ne kadar olur?
**Y**: Maliyetler şunlara bağlıdır:
- Dağıtılan Azure hizmetleri
- Hizmet katmanları/Seçilen SKU'lar
- Bölgesel fiyat farklılıkları
- Kullanım alışkanlıkları

Tahminler için [Azure Fiyatlandırma Hesaplayıcısı'nı](https://azure.microsoft.com/pricing/calculator/) kullanın.

### S: azd dağıtımlarındaki maliyetleri nasıl denetleyebilirim?
**Y**: 
1. Geliştirme ortamları için daha düşük katmanlı SKU'lar kullanın
2. Azure bütçeleri ve uyarıları ayarlayın
3. Gerekmeyen kaynakları kaldırmak için `azd down` kullanın
4. Uygun bölgeleri seçin (maliyetler konuma göre değişir)
5. Azure Cost Management araçlarını kullanın

### S: azd şablonları için ücretsiz katman seçenekleri var mı?
**C**: Bazı hizmetlerde uygunluk, barındırma planı, bölge ve abonelik sınırlarına bağlı olarak ücretsiz SKU'lar veya aylık kullanım hakları bulunur. Bunlar şablonun tamamını ücretsiz hale getirmez: veritabanları, arama, ağ, kayıt defteri, telemetri ve model çıkarımı ayrı ayrı ücretlendirilir. Dağıtımdan önce her kaynak için [Azure ücretsiz hizmetler listesi](https://azure.microsoft.com/free/) ve güncel fiyatlandırmayı kontrol edin.

### S: Dağıtımdan önce maliyetleri nasıl tahmin edebilirim?
**C**: 
1. Oluşturulan kaynakları görmek için şablonun `main.bicep` içeriğini inceleyin
2. Belirli SKU'larla Azure Fiyatlandırma Hesaplayıcısı'nı kullanın
3. Gerçek maliyetleri izlemek için önce bir geliştirme ortamına dağıtım yapın
4. Ayrıntılı maliyet analizi için Azure Cost Management'ı kullanın

---

## En İyi Uygulamalar

### S: azd proje yapısı için en iyi uygulamalar nelerdir?
**C**: 
1. Uygulama kodunu altyapıdan ayrı tutun
2. Anlamlı hizmet adları kullanın: `azure.yaml`
3. Derleme betiklerinde uygun hata işlemeyi uygulayın
4. Ortama özgü yapılandırma kullanın
5. Kapsamlı belgeler ekleyin

### S: azd'de birden çok hizmeti nasıl düzenlemeliyim?
**C**: Önerilen yapıyı kullanın:
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### Sürüm denetimine `.azure` klasörünü eklemeli miyim?
**C**: **Hayır!** Bu `.azure` klasör hassas bilgiler içerir. Bunu `.gitignore`:
```gitignore
.azure/
```

### S: Gizli bilgileri ve hassas yapılandırmayı nasıl yönetebilirim?
**C**: 
1. Gizli bilgiler için Azure Key Vault'u kullanın
2. Uygulama yapılandırmasında Key Vault gizli bilgilerine başvurun
3. Gizli bilgileri asla sürüm denetimine eklemeyin
4. Hizmetler arası kimlik doğrulama için yönetilen kimlikleri kullanın

### S: azd ile CI/CD için önerilen yaklaşım nedir?
**C**: 
1. Her aşama için ayrı ortamlar kullanın (geliştirme/hazırlık/üretim)
2. Dağıtımdan önce otomatik testleri uygulayın
3. Kimlik doğrulaması için hizmet sorumlularını kullanın
4. Hassas yapılandırmayı işlem hattı gizli bilgileri/değişkenlerinde saklayın
5. Üretim dağıtımları için onay aşamaları uygulayın

---

## İleri Düzey Konular

### S: azd'yi özel işlevlerle genişletebilir miyim?
**C**: Evet, dağıtım kancaları aracılığıyla `azure.yaml`:
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### S: azd'yi mevcut DevOps süreçleriyle nasıl tümleştirebilirim?
**C**: 
1. Mevcut işlem hattı betiklerinde azd komutlarını kullanın
2. Ekipler genelinde azd şablonlarında standartlaşın
3. Mevcut izleme ve uyarı sistemleriyle tümleştirin
4. İşlem hattı tümleştirmesi için azd'nin JSON çıktısını kullanın

### S: azd'yi Azure DevOps ile kullanabilir miyim?
**C**: Evet, azd tüm CI/CD sistemleriyle çalışır. azd komutlarını kullanan Azure DevOps işlem hatları oluşturun.

### S: azd'ye nasıl katkıda bulunabilir veya topluluk şablonları oluşturabilirim?
**C**: 
1. **azd aracı**: Katkıda bulunun: [Azure/azure-dev](https://github.com/Azure/azure-dev)
2. **Şablonlar**: Şu kaynaktaki katkıda bulunma yönergelerini izleyin: [Awesome AZD galerisinin katkı yönergeleri](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. **Belgeler**: Belgelerde katkıda bulunun: [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs)

### S: azd yol haritasında neler var?
**C**: Planlanan özellikler ve iyileştirmeler için [resmî yol haritasına](https://github.com/Azure/azure-dev/projects) bakın.

### S: Diğer dağıtım araçlarından azd'ye nasıl geçiş yapabilirim?
**C**: 
1. Mevcut dağıtım mimarisini analiz edin
2. Eşdeğer Bicep şablonları oluşturun
3. Yapılandırmayı `azure.yaml` mevcut hizmetlerle eşleşecek şekilde ayarlayın
4. Geliştirme ortamında kapsamlı testler yapın
5. Ortamları kademeli olarak taşıyın

---

## Hâlâ Sorularınız mı Var?

### **Önce Arayın**
- Benzer sorunlar için [resmî belgelere](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- göz atın [GitHub sorunlarında](https://github.com/Azure/azure-dev/issues) arama yapın

### **Yardım Alın**
- [GitHub Tartışmaları](https://github.com/Azure/azure-dev/discussions) - Topluluk desteği
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - Teknik sorular
- [Azure Discord](https://discord.gg/azure) - Gerçek zamanlı topluluk sohbeti

### **Sorun Bildirin**
- [GitHub Sorunları](https://github.com/Azure/azure-dev/issues/new) - Hata raporları ve özellik istekleri
- İlgili günlükleri, hata iletilerini ve sorunu yeniden oluşturma adımlarını ekleyin

### **Daha Fazla Bilgi Edinin**
- [Azure Developer CLI belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Mimari Merkezi](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure İyi Mimari Çerçevesi](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*Teknik rehberlik inceleme tarihi: 4 Kasım 2026. Bulut kullanılabilirliği ve fiyatlandırması aboneliğiniz ve bölgeniz için kontrol edilmelidir.*

---

**Gezinme**
- **Önceki Ders**: [Sözlük](glossary.md)
- **Sonraki Ders**: [Çalışma Kılavuzu](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->