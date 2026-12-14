# Çalışma Rehberi - Kapsamlı Öğrenme Hedefleri

**Öğrenme Yolunda Gezinme**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../README.md)
- **📖 Öğrenmeye Başlayın**: [Bölüm 1: Temeller ve Hızlı Başlangıç](../README.md#-chapter-1-foundation--quick-start)
- **🎯 İlerleme Takibi**: [Kursu Tamamlama](../README.md#-course-completion--certification)

## Giriş

Bu kapsamlı çalışma rehberi, Azure Developer CLI'da uzmanlaşmanıza yardımcı olmak için yapılandırılmış öğrenme hedefleri, temel kavramlar, alıştırmalar ve değerlendirme materyalleri sunar (azd). İlerlemenizi takip etmek ve tüm temel konuları ele aldığınızdan emin olmak için bu rehberi kullanın.

## Öğrenme Hedefleri

Bu çalışma rehberini tamamlayarak şunları yapabileceksiniz:
- Azure Developer CLI'ın tüm temel ve ileri düzey kavramlarında uzmanlaşmak
- Azure uygulamalarını dağıtma ve yönetme konusunda pratik beceriler geliştirmek
- Dağıtımlardaki sorunları giderme ve dağıtımları iyileştirme konusunda güven kazanmak
- Üretime hazır dağıtım uygulamalarını ve güvenlik hususlarını anlamak

## Öğrenme Kazanımları

Bu çalışma rehberinin tüm bölümlerini tamamladıktan sonra şunları yapabileceksiniz:
- azd kullanarak eksiksiz uygulama mimarileri tasarlamak, dağıtmak ve yönetmek
- Kapsamlı izleme, güvenlik ve maliyet iyileştirme stratejileri uygulamak
- Karmaşık dağıtım sorunlarını bağımsız olarak gidermek
- Özel şablonlar oluşturmak ve azd topluluğuna katkıda bulunmak

## 8 Bölümlük Öğrenme Yapısı

Yanında [tarihli örnek doğrulama kaydını](../examples/VALIDATION.md) kullanın
bu rehberi. Aralık ayı temel sürümü **azd 1.40.2**; Foundry paketinin
**1.37.0 minimum sürümüdür** ve en son sürüm olduğu iddiası değildir. Duman testi, sağlık yanıtı gibi gerçek ve çalışan bir hizmet üzerinde yapılan
küçük bir kontroldür. Derlemenin başarılı olması
tek başına hizmetin dağıtıldığını veya çalıştığını kanıtlamaz.

Şununla başlayın: [yerel uygulama öğrenme yolu](../examples/README.md#recommended-learning-path).
Kaydedilmiş API anahtarları veya gerçek müşteri verileri yerine oluşturulmuş girdiler ve Microsoft Entra kimlik doğrulaması kullanın.
Perakende iskeleti ile harici projelerin uygulama, paket ağı ve dağıtım sınırlamaları
birbirinden ayrıdır; her örneğin değişiklik yapılmadan çalışmaya
hazır olduğunu varsaymak yerine, bir alıştırma seçmek için kaydedilmiş kanıtları
kullanın.

### Bölüm 1: Temeller ve Hızlı Başlangıç (1. Hafta)
**Süre**: İlk dağıtım dâhil 75-120 dakika | **Karmaşıklık**: ⭐

#### Öğrenme Hedefleri
- Azure Developer CLI'ın temel kavramlarını ve terminolojisini anlamak
- AZD'yi geliştirme platformunuza başarıyla yüklemek ve yapılandırmak
- Mevcut bir şablon kullanarak ilk uygulamanızı dağıtmak
- AZD komut satırı arabiriminde etkin şekilde gezinmek

#### Ustalaşılması Gereken Temel Kavramlar
- AZD proje yapısı ve bileşenleri (azure.yaml, infra/, src/)
- Şablon tabanlı dağıtım iş akışları
- Ortam yapılandırmasının temelleri
- Kaynak grubu ve abonelik yönetimi

#### Pratik Alıştırmalar
1. **Kurulum Doğrulaması**: AZD'yi yükleyin ve şu komutla doğrulayın: `azd version`
2. **İlk Dağıtım**: Dağıtın: [yerel Flask API'sini](../../../examples/container-app/simple-flask-api) ve sağlık durumunu ve CRUD yanıtlarını doğrulayın; arşivlenmiş todo şablonlarından başlamayın
3. **Ortam Kurulumu**: İlk ortam değişkenlerinizi yapılandırın
4. **Kaynakları Keşfetme**: Azure Portal'da dağıtılan kaynaklarda gezinin
5. **Geliştirme Ortamı**: Şunu kontrol edin: `azd version` içindeki [dev container](../docs/chapter-01-foundation/dev-containers.md); görüntü derlemesinin başarılı olmasıyla oluşturma sonrası kurulumu ve etkileşimli başlatmayı birbirinden ayırın
6. **Temizliği Doğrulama**: Şunu inceleyin: `azd down` seçtiğiniz ortam için ve kaynaklarının silindiğini doğrulayın; yeniden kullanılan projeleri otomatik olarak temizlemeyin veya silmeyin

#### Değerlendirme Soruları
- Bir AZD projesinin temel bileşenleri nelerdir?
- Bir şablondan yeni bir projeyi nasıl başlatırsınız?
- Arasındaki fark nedir: `azd up` ve `azd deploy`?
- AZD ile birden çok ortamı nasıl yönetirsiniz?

---

### Bölüm 2: Yapay Zekâ Öncelikli Geliştirme (2. Hafta)
**Süre**: Atölye dâhil 4-5 saat | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- Microsoft Foundry hizmetlerini AZD iş akışlarıyla tümleştirmek
- GA sürümündeki `microsoft.foundry` paketini, barındırılan aracı geliştirme için AZD 1.37.0+ ile kullanmak
- Yapay zekâ destekli uygulamaları dağıtmak ve yapılandırmak
- RAG'ı anlamak (Artırılmış Getirimli Üretim) uygulama kalıplarını
- Yapay zekâ modeli dağıtımlarını ve ölçeklendirmeyi yönetmek

#### Ustalaşılması Gereken Temel Kavramlar
- Microsoft Foundry Models hizmeti tümleştirmesi ve API yönetimi
- AI Search yapılandırması ve vektör dizinleme
- Model dağıtım stratejileri ve kapasite planlaması
- Yapay zekâ uygulamalarında izleme ve performans iyileştirme
- Yerel Agent Inspector ile bulut izleri arasındaki fark; kaynak kodu dağıtımı ve sürüm denetimindeki değerlendirme varlıkları

#### Pratik Alıştırmalar
1. **Parolasız Sohbet**: Şu yönergeleri izleyin: [yerel sohbet CLI'ı](../../../examples/azure-openai-chat) özel kaynaklarını sağlamak ve sentetik bir yanıtı ve konuşma geçmişini doğrulamak için
2. **İsteğe Bağlı RAG Projesi**: Şunu inceleyin: [Search + OpenAI dağıtım planını](../examples/VALIDATION.md#external-deployment-plan-search--openai-demo) oluşturulmuş belgeleri dizinlemeden önce; arka uç görüntüsünün derlenmesi uygulamanın tamamını doğrulamaz
3. **Model Yapılandırması**: Farklı amaçlar için birden çok yapay zekâ modeli kurun
4. **Yapay Zekâ İzleme**: Yapay zekâ iş yükleri için Application Insights'ı uygulayın
5. **GA Barındırılan Aracı**: Şu yönergeleri izleyin: [barındırılan aracı kılavuzunu](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); yerel ve bulut yanıtlarını karşılaştırın, bir değerlendirme sonucunu inceleyin ve temizleme sorumluluğunu doğrulayın

#### Değerlendirme Soruları
- Microsoft Foundry Models hizmetlerini bir AZD şablonunda nasıl yapılandırırsınız?
- RAG mimarisinin temel bileşenleri nelerdir?
- Yapay zekâ modeli kapasitesini ve ölçeklendirmeyi nasıl yönetirsiniz?
- Yapay zekâ uygulamaları için hangi izleme ölçümleri önemlidir?
- Hangi uzantılar şunlara dâhildir: `microsoft.foundry`ve değerlendirmeler neden ayrı yüklenir?
- Yerel aracı testleri neden yine de Azure model ücretlerine neden olur?
- Şunu yeniden kullandığınızda `azd down` geride ne bırakır?
- Çalışan bir yerel sohbet CLI'ı, barındırılan aracının veya RAG uygulamasının dağıtıldığını neden kanıtlamaz?

---

### Bölüm 3: Yapılandırma ve Kimlik Doğrulama (3. Hafta)
**Süre**: Tümleştirme alıştırması dâhil 90-150 dakika | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- Ortam yapılandırma ve yönetim stratejilerinde ustalaşmak
- Güvenli kimlik doğrulama kalıpları ve yönetilen kimlik uygulamak
- Kaynakları uygun adlandırma kurallarıyla düzenlemek
- Çoklu ortam dağıtımlarını yapılandırmak (dev, staging, prod)

#### Ustalaşılması Gereken Temel Kavramlar
- Ortam hiyerarşisi ve yapılandırma önceliği
- Yönetilen kimlik ve hizmet sorumlusu kimlik doğrulaması
- Gizli dizileri yönetmek için Key Vault tümleştirmesi
- Ortama özgü parametre yönetimi

#### Pratik Alıştırmalar
1. **Çoklu Ortam Kurulumu**: dev, staging ve prod ortamlarını yapılandırın
2. **Güvenlik Yapılandırması**: Yönetilen kimlik doğrulamasını uygulayın
3. **Gizli Dizi Yönetimi**: Hassas veriler için Azure Key Vault'u tümleştirin
4. **Parametre Yönetimi**: Ortama özgü yapılandırmalar oluşturun

#### Değerlendirme Soruları
- AZD ile farklı ortamları nasıl yapılandırırsınız?
- Hizmet sorumluları yerine yönetilen kimlik kullanmanın avantajları nelerdir?
- Uygulama gizli dizilerini güvenli biçimde nasıl yönetirsiniz?
- AZD'deki yapılandırma hiyerarşisi nedir?

---

### Bölüm 4: Kod Olarak Altyapı ve Dağıtım (4-5. Haftalar)
**Süre**: Okuma için 2-3 saat; dağıtım için ek süre ayırın | **Karmaşıklık**: ⭐⭐⭐

#### Öğrenme Hedefleri
- Bicep altyapı şablonları oluşturmak ve özelleştirmek
- İleri düzey dağıtım kalıpları ve iş akışları uygulamak
- Kaynak sağlama stratejilerini anlamak
- Ölçeklenebilir, çok hizmetli mimariler tasarlamak

- Azure Container Apps ve AZD kullanarak kapsayıcılaştırılmış uygulamalar dağıtmak


#### Ustalaşılması Gereken Temel Kavramlar
- Bicep şablon yapısı ve en iyi uygulamalar
- Kaynak bağımlılıkları ve dağıtım sıralaması
- Parametre dosyaları ve şablon modülerliği
- Özel kancalar ve dağıtım otomasyonu
- Container Apps dağıtım kalıpları (hızlı başlangıç, üretim, mikro hizmetler)

#### Pratik Alıştırmalar
1. **Özel Şablon Oluşturma**: Çok hizmetli bir uygulama şablonu oluşturun
2. **Bicep'te Uzmanlaşma**: Modüler, yeniden kullanılabilir altyapı bileşenleri oluşturun
3. **Dağıtım Otomasyonu**: Dağıtım öncesi/ve sonrası kancaları uygulayın
4. **Mimari Tasarımı**: Karmaşık mikro hizmet mimarisi dağıtın
5. **Container Apps Dağıtımı**: Şunu dağıtın: [Simple Flask API](../../../examples/container-app/simple-flask-api) ve [Microservices Architecture](../../../examples/container-app/microservices) örneklerini AZD kullanarak

#### Değerlendirme Soruları
- AZD için özel Bicep şablonlarını nasıl oluşturursunuz?
- Altyapı kodunu düzenlemek için en iyi uygulamalar nelerdir?
- Şablonlardaki kaynak bağımlılıklarını nasıl ele alırsınız?
- Hangi dağıtım kalıpları sıfır kesintili güncellemeleri destekler?

---

### Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri (6-7. Haftalar)
**Süre**: 2-3 saat | **Karmaşıklık**: ⭐⭐⭐⭐

#### Öğrenme Hedefleri
- Çoklu aracılı yapay zekâ mimarileri tasarlamak ve uygulamak
- Aracı koordinasyonunu ve iletişimini düzenlemek
- Üretim öncesinde gereken uygulama ve izleme çalışmalarını belirlemek
- Aracı uzmanlaşmasını ve iş akışı kalıplarını anlamak
- Çoklu aracılı çözümlerin bir parçası olarak kapsayıcılaştırılmış mikro hizmetleri tümleştirmek

#### Ustalaşılması Gereken Temel Kavramlar
- Çoklu aracı mimari kalıpları ve tasarım ilkeleri
- Aracı iletişim protokolleri ve veri akışı
- Yapay zekâ aracıları için yük dengeleme ve ölçeklendirme stratejileri
- Çoklu aracı sistemleri için üretim izleme
- Kapsayıcılaştırılmış ortamlarda hizmetler arası iletişim

#### Pratik Alıştırmalar
1. **Perakende Mimarisi İncelemesi**: Perakende planını çözümleyin ve dağıtımdan önce hangi uygulama bileşenlerinin uygulanması gerektiğini belirleyin
2. **Aracı Tasarımı**: Customer ve Inventory aracılarının davranışını uygulama işi olarak tanımlayın; perakende kapsayıcılarında aracı kodu bulunmuyor
3. **Mimariyi Ölçeklendirme**: Sağlandıklarını varsaymak yerine yük dengeleme ve yük devretme testleri taslağı hazırlayın
4. **Üretim İzleme**: İzleme ve uyarı gereksinimlerini tanımlayın; Application Insights sağlamak bir uygulamayı izlenebilir hâle getirmez
5. **Mikro Hizmet Tümleştirmesi**: Şunu genişletin: [Microservices Architecture](../../../examples/container-app/microservices) örneğini aracı tabanlı iş akışlarını destekleyecek şekilde
6. **İsteğe Bağlı Model Duman Testi**: Perakende [sentetik çıkarım denetleyicisini](../examples/retail-multiagent-arm-template/README.md#verify-provisioning) ayrı olarak onaylanmış kaynak sağlama işleminden sonra inceleyin; dört dağıtımın tümü gereklidir ve model çıkarımı, uçtan uca aracı testi değildir

#### Değerlendirme Soruları
- Etkili çoklu aracı iletişim kalıplarını nasıl tasarlarsınız?
- Yapay zekâ aracı iş yüklerini ölçeklendirirken dikkate alınması gereken temel noktalar nelerdir?
- Çoklu aracı yapay zekâ sistemlerini nasıl izler ve hata ayıklarsınız?
- Yapay zekâ aracıları için güvenilirliği hangi üretim kalıpları sağlar?

---

### Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama (8. Hafta)
**Süre**: Okuma için 2-4 saat; uyarlanmış laboratuvar çalışması için ek süre ayırın | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- Kapsamlı kapasite planlaması ve kaynak doğrulaması yapmak
- Maliyet etkinliği için en uygun Azure SKU'larını seçmek
- Otomatik dağıtım öncesi kontroller ve doğrulama uygulamak
- Maliyet iyileştirme stratejileriyle dağıtımları planlamak

#### Ustalaşılması Gereken Temel Kavramlar
- Azure kaynak kotaları ve kapasite sınırlamaları
- SKU seçim ölçütleri ve maliyet iyileştirme
- Otomatik doğrulama betikleri ve testler
- Dağıtım planlaması ve risk değerlendirmesi

#### Pratik Alıştırmalar
1. **Kapasite Analizi**: Uygulamalarınızın kaynak gereksinimlerini çözümleyin
2. **SKU İyileştirme**: Uygun maliyetli hizmet katmanlarını karşılaştırıp seçin
3. **Doğrulama Otomasyonu**: Dağıtım öncesi kontrol betikleri uygulayın
4. **Maliyet Planlaması**: Dağıtım maliyeti tahminleri ve bütçeleri oluşturun

#### Değerlendirme Soruları
- Dağıtımdan önce Azure kapasitesini nasıl doğrularsınız?
- SKU seçimi kararlarını hangi etkenler belirler?
- Dağıtım öncesi doğrulamayı nasıl otomatikleştirirsiniz?
- Dağıtım maliyetlerini iyileştirmeye hangi stratejiler yardımcı olur?
- ARM doğrulaması ve kullanılabilir model kotası başarılı olsa bile hizmet neden kaynak sağlamayı reddedebilir?
- Azure kapasite yetersizliği yerine hesap düzeyinde bir kaynak sağlama kısıtlaması bildirdiğinde ne yapmalısınız?

---

### Bölüm 7: Sorun Giderme ve Hata Ayıklama (9. Hafta)
**Süre**: 1-1,5 saat | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- AZD dağıtımları için sistematik hata ayıklama yaklaşımları geliştirmek
- Yaygın dağıtım ve yapılandırma sorunlarını çözmek
- Yapay zekâya özgü sorunlarda ve performans sorunlarında hata ayıklamak
- Sorunları proaktif biçimde saptamak için izleme ve uyarı uygulamak

#### Ustalaşılması Gereken Temel Kavramlar
- Tanılama teknikleri ve günlük kaydı stratejileri
- Yaygın hata kalıpları ve çözümleri
- Performans izleme ve iyileştirme
- Olaylara müdahale ve kurtarma prosedürleri

#### Pratik Alıştırmalar
1. **Tanılama Becerileri**: Bilerek bozulmuş dağıtımlarla alıştırma yapın
2. **Günlük Analizi**: Azure Monitor ve Application Insights'ı etkin biçimde kullanın
3. **Performans Ayarı**: Yavaş çalışan uygulamaları iyileştirin
4. **Kurtarma Prosedürleri**: Yedekleme ve olağanüstü durum kurtarma uygulayın
5. **Güvenli Hata Yönetimi**: Özel tanılama bilgilerini sansürleyin; hizmet tarafındaki kaynak sağlama kısıtlamasını aşmak için kimlikleri, bölgeleri veya API'leri değiştirmek yerine işlemi durdurup Azure desteğine başvurun

#### Değerlendirme Soruları
- En yaygın AZD dağıtım hataları nelerdir?
- Kimlik doğrulama ve izin sorunlarında nasıl hata ayıklarsınız?
- Üretim sorunlarını önlemeye hangi izleme stratejileri yardımcı olur?
- Azure'daki uygulama performansını nasıl iyileştirirsiniz?

---

### Bölüm 8: Üretim ve Kurumsal Kalıplar (10-11. Haftalar)
**Süre**: 2-3 saat | **Karmaşıklık**: ⭐⭐⭐⭐

#### Öğrenme Hedefleri
- Kurumsal düzeyde dağıtım stratejileri uygulamak
- Güvenlik kalıpları ve uyumluluk çerçeveleri tasarlamak
- İzleme, idare ve maliyet yönetimini oluşturmak
- Ölçeklenebilir CI/ve AZD tümleştirmeli CD işlem hatları oluşturmak
- Üretim ortamındaki Container Apps dağıtımları için en iyi uygulamaları uygulamak (güvenlik, izleme, maliyet, CI/CD)

#### Ustalaşılması Gereken Temel Kavramlar
- Kurumsal güvenlik ve uyumluluk gereksinimleri
- İdare çerçeveleri ve ilke uygulaması
- İleri düzey izleme ve maliyet yönetimi
- CI/CD tümleştirmesi ve otomatik dağıtım işlem hatları
- Kapsayıcılaştırılmış iş yükleri için mavi-yeşil ve kanarya dağıtım stratejileri

#### Pratik Alıştırmalar
1. **Kurumsal Güvenlik**: Kapsamlı güvenlik kalıpları uygulayın
2. **İdare Çerçevesi**: Azure Policy'yi ve kaynak yönetimini ayarlayın
3. **İleri Düzey İzleme**: Panolar ve otomatik uyarılar oluşturun
4. **CI/CD Tümleştirmesi**: Otomatik dağıtım işlem hatları oluşturun
5. **Production Container Apps**: Güvenlik, izleme ve maliyet optimizasyonunu uygulayın: [Mikro Hizmet Mimarisi](../../../examples/container-app/microservices) örneği

#### Değerlendirme Soruları
- AZD dağıtımlarında kurumsal güvenliği nasıl uygularsınız?
- Uyumluluk ve maliyet kontrolünü hangi yönetişim kalıpları sağlar?
- Üretim sistemleri için ölçeklenebilir izlemeyi nasıl tasarlarsınız?
- Hangi CI/CD kalıpları AZD iş akışlarıyla en iyi şekilde çalışır?

#### Öğrenme Hedefleri
- Azure Developer CLI temellerini ve temel kavramları anlayın
- azd'yi geliştirme ortamınıza başarıyla yükleyip yapılandırın
- Mevcut bir şablonu kullanarak ilk dağıtımınızı tamamlayın
- azd proje yapısında gezinin ve temel bileşenleri anlayın

#### Öğrenilmesi Gereken Temel Kavramlar
- Şablonlar, ortamlar ve hizmetler
- azure.yaml yapılandırma yapısı
- Temel azd komutları (init, up, down, deploy)
- Kod Olarak Altyapı ilkeleri
- Azure kimlik doğrulaması ve yetkilendirmesi

#### Alıştırmalar

**Alıştırma 1.1: Yükleme ve Kurulum**
```text
# Complete these tasks:
1. Install azd using your preferred method
2. Install Azure CLI only for exercises or template hooks that explicitly use `az`; authenticate AZD independently
3. Verify installation with: azd version
4. Test connectivity with: azd auth login
5. Explore available templates: azd template list
```

**Alıştırma 1.2: İlk Dağıtım**
```text
# Use the maintained local Flask sample:
1. From the repository root: cd examples/container-app/simple-flask-api
2. Review project structure and configuration files
3. Authenticate with azd auth login, select an isolated environment, and review azd up
4. Verify /health and the documented CRUD responses using generated data
5. Review azd down, then verify removal of only that environment's resources
```

**Alıştırma 1.3: Proje Yapısının Analizi**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Kendi Kendini Değerlendirme Soruları
1. azd mimarisinin üç temel kavramı nelerdir?
2. azure.yaml dosyasının amacı nedir?
3. Ortamlar farklı dağıtım hedeflerini yönetmeye nasıl yardımcı olur?
4. azd ile hangi kimlik doğrulama yöntemleri kullanılabilir?
5. İlk kez çalıştırdığınızda ne olur? `azd up` komutu

---

## İlerleme İzleme ve Değerlendirme Çerçevesi
```text
# Create and configure multiple environments:
1. Create development environment: azd env new development
2. Create staging environment: azd env new staging
3. Create production environment: azd env new production
4. Configure different settings for each environment
5. Deploy the same application to different environments
```

**Alıştırma 2.2: Gelişmiş Yapılandırma**
```text
# Modify azure.yaml to include:
1. Multiple services with different configurations
2. Pre and post deployment hooks
3. Environment-specific parameters
4. Custom resource naming patterns
```

**Alıştırma 2.3: Güvenlik Yapılandırması**
```text
# Implement security best practices:
1. Configure managed identity for service authentication
2. Set up Azure Key Vault for secrets management
3. Implement least-privilege access controls
4. Enable HTTPS and secure communication protocols
```

#### Kendi Kendini Değerlendirme Soruları
1. azd ortam değişkenlerinin öncelik sırasını nasıl ele alır?
2. Dağıtım kancaları nelerdir ve bunları ne zaman kullanmalısınız?
3. Farklı ortamlar için farklı SKU'ları nasıl yapılandırırsınız?
4. Farklı kimlik doğrulama yöntemlerinin güvenlikle ilgili sonuçları nelerdir?
5. Gizli dizileri ve hassas yapılandırma verilerini nasıl yönetirsiniz?

### Modül 3: Dağıtım ve Kaynak Sağlama (4. Hafta)

#### Öğrenme Hedefleri
- Dağıtım iş akışlarında ve en iyi uygulamalarda uzmanlaşın
- Bicep şablonlarıyla Kod Olarak Altyapı'yı anlayın
- Karmaşık çok hizmetli mimariler uygulayın
- Dağıtım performansını ve güvenilirliğini iyileştirin

#### Öğrenilmesi Gereken Temel Kavramlar
- Bicep şablon yapısı ve modüller
- Kaynak bağımlılıkları ve sıralama
- Dağıtım stratejileri (blue-green, aşamalı güncellemeler)
- Çok bölgeli dağıtımlar
- Veritabanı geçişleri ve veri yönetimi

#### Alıştırmalar

**Alıştırma 3.1: Özel Altyapı**
```text
// Create custom Bicep templates for:
1. Web application with custom domain and SSL
2. Database with backup and high availability
3. Storage account with access policies
4. Monitoring and logging configuration
5. Network security groups and virtual networks
```

**Alıştırma 3.2: Çok Hizmetli Uygulama**
```text
# Deploy a microservices architecture:
1. Frontend web application
2. Backend API service
3. Database service
4. Message queue service
5. Background worker service
```

**Alıştırma 3.3: Veritabanı Entegrasyonu**
```text
# Implement database deployment patterns:
1. Deploy PostgreSQL with connection pooling
2. Implement schema migrations
3. Configure backup and recovery procedures
4. Set up read replicas for performance
5. Implement data seeding for different environments
```

#### Kendi Kendini Değerlendirme Soruları
1. ARM şablonları yerine Bicep kullanmanın avantajları nelerdir?
2. azd dağıtımlarında veritabanı geçişlerini nasıl ele alırsınız?
3. Sıfır kesintili dağıtımlar için hangi stratejiler vardır?
4. Hizmetler arasındaki bağımlılıkları nasıl yönetirsiniz?
5. Çok bölgeli dağıtımlarda nelere dikkat edilmelidir?

### Modül 4: Dağıtım Öncesi Doğrulama (5. Hafta)

#### Öğrenme Hedefleri
- Kapsamlı dağıtım öncesi kontroller uygulayın
- Kapasite planlama ve kaynak doğrulamada uzmanlaşın
- SKU seçimini ve maliyet optimizasyonunu anlayın
- Otomatik doğrulama işlem hatları oluşturun

#### Öğrenilmesi Gereken Temel Kavramlar
- Azure kaynak kotaları ve sınırları
- SKU seçim ölçütleri ve maliyet etkileri
- Otomatik doğrulama betikleri ve araçları
- Kapasite planlama yöntemleri
- Performans testi ve optimizasyon

#### Alıştırmalar

**Alıştırma 4.1: Kapasite Planlama**
```text
# Implement capacity validation:
1. Create scripts to check Azure quotas
2. Validate service availability in target regions
3. Estimate resource costs for different SKUs
4. Plan for scaling and growth requirements
5. Document capacity requirements for each environment
```

**Alıştırma 4.2: Dağıtım Öncesi Kontrol**
```text
# Build comprehensive validation pipeline:
1. Authentication and permissions validation
2. Template syntax and parameter validation
3. Resource naming and availability checks
4. Network connectivity and security validation
5. Cost estimation and budget verification
```

**Alıştırma 4.3: SKU Optimizasyonu**
```text
# Optimize service configurations:
1. Compare performance characteristics of different SKUs
2. Implement cost-effective development configurations
3. Design high-performance production configurations
4. Create monitoring dashboards for resource utilization
5. Set up auto-scaling policies
```

#### Kendi Kendini Değerlendirme Soruları
1. SKU seçim kararlarını hangi etkenler belirlemelidir?
2. Dağıtımdan önce Azure kaynaklarının kullanılabilirliğini nasıl doğrularsınız?
3. Dağıtım öncesi kontrol sisteminin temel bileşenleri nelerdir?
4. Dağıtım maliyetlerini nasıl tahmin eder ve kontrol edersiniz?
5. Kapasite planlaması için hangi izleme gereklidir?

### Modül 5: Sorun Giderme ve Hata Ayıklama (6. Hafta)

#### Öğrenme Hedefleri
- Sistematik sorun giderme yöntemlerinde uzmanlaşın
- Karmaşık dağıtım sorunlarında hata ayıklama uzmanlığı geliştirin
- Kapsamlı izleme ve uyarı sistemleri uygulayın
- Olay müdahalesi ve kurtarma prosedürleri oluşturun

#### Öğrenilmesi Gereken Temel Kavramlar
- Yaygın dağıtım hatası kalıpları
- Günlük analizi ve ilişkilendirme teknikleri
- Performans izleme ve optimizasyon
- Güvenlik olaylarının tespiti ve müdahalesi
- Olağanüstü durum kurtarma ve iş sürekliliği

#### Alıştırmalar

**Alıştırma 5.1: Sorun Giderme Senaryoları**
```text
# Practice resolving common issues:
1. Authentication and authorization failures
2. Resource provisioning conflicts
3. Application startup and runtime errors
4. Network connectivity problems
5. Performance and scaling issues
```

**Alıştırma 5.2: İzleme Uygulaması**
```text
# Set up comprehensive monitoring:
1. Application performance monitoring with Application Insights
2. Infrastructure monitoring with Azure Monitor
3. Custom dashboards and alerting rules
4. Log aggregation and analysis
5. Health check endpoints and automated testing
```

**Alıştırma 5.3: Olay Müdahalesi**
```text
# Build incident response procedures:
1. Create runbooks for common problems
2. Implement automated recovery procedures
3. Set up notification and escalation workflows
4. Practice disaster recovery scenarios
5. Document lessons learned and improvements
```

#### Kendi Kendini Değerlendirme Soruları
1. azd dağıtımlarında sorun gidermenin sistematik yaklaşımı nedir?
2. Birden fazla hizmet ve kaynak genelindeki günlükleri nasıl ilişkilendirirsiniz?
3. Sorunları erken tespit etmek için en kritik izleme ölçümleri hangileridir?
4. Etkili olağanüstü durum kurtarma prosedürlerini nasıl uygularsınız?
5. Olay müdahale planının temel bileşenleri nelerdir?

### Modül 6: İleri Konular ve En İyi Uygulamalar (7-8. Haftalar)

#### Öğrenme Hedefleri
- Kurumsal düzeyde dağıtım kalıpları uygulayın
- CI/CD entegrasyonu ve otomasyonunda uzmanlaşın
- Özel şablonlar geliştirin ve topluluğa katkıda bulunun
- Gelişmiş güvenlik ve uyumluluk gereksinimlerini anlayın

#### Öğrenilmesi Gereken Temel Kavramlar
- CI/CD işlem hattı entegrasyon kalıpları
- Özel şablon geliştirme ve dağıtımı
- Kurumsal yönetişim ve uyumluluk
- Gelişmiş ağ ve güvenlik yapılandırmaları
- Performans optimizasyonu ve maliyet yönetimi

#### Alıştırmalar

**Alıştırma 6.1: CI/CD Entegrasyonu**
```text
# Implement automated deployment pipelines:
1. GitHub Actions workflow for azd deployments
2. Azure DevOps pipeline integration
3. Multi-stage deployment with approvals
4. Automated testing and quality gates
5. Security scanning and compliance checks
```

**Alıştırma 6.2: Özel Şablon Geliştirme**
```text
# Create and publish custom templates:
1. Design template for your organization's architecture
2. Implement parameterization and customization options
3. Add comprehensive documentation and examples
4. Test template across different environments
5. Publish and maintain template in template gallery
```

**Alıştırma 6.3: Kurumsal Uygulama**
```text
# Implement enterprise-grade features:
1. Multi-tenant architecture with proper isolation
2. Centralized logging and monitoring
3. Compliance and governance controls
4. Cost allocation and chargeback mechanisms
5. Disaster recovery and business continuity
```

#### Kendi Kendini Değerlendirme Soruları
1. azd'yi mevcut CI/CD iş akışlarına nasıl entegre edersiniz?
2. Özel şablon geliştirirken göz önünde bulundurulması gereken temel noktalar nelerdir?
3. azd dağıtımlarında yönetişim ve uyumluluğu nasıl uygularsınız?
4. Kurumsal ölçekte dağıtımlar için en iyi uygulamalar nelerdir?
5. azd topluluğuna nasıl etkili biçimde katkıda bulunabilirsiniz?

## Uygulamalı Projeler

### Proje 1: Kişisel Portföy Web Sitesi
**Karmaşıklık**: Başlangıç  
**Süre**: 1-2 hafta

Şunları kullanarak kişisel bir portföy web sitesi oluşturun ve dağıtın:
- Azure Storage üzerinde statik web sitesi barındırma
- Özel etki alanı yapılandırması
- Genel performans için CDN entegrasyonu
- Otomatik dağıtım işlem hattı

**Teslim Edilecekler**:
- Azure'a dağıtılmış çalışan web sitesi
- Portföy dağıtımları için özel azd şablonu
- Dağıtım sürecinin belgeleri
- Maliyet analizi ve optimizasyon önerileri

### Proje 2: Görev Yönetimi Uygulaması
**Karmaşıklık**: Orta  
**Süre**: 2-3 hafta

Şunları içeren tam yığınlı bir görev yönetimi uygulaması oluşturun:
- App Service'e dağıtılmış React ön ucu
- Kimlik doğrulamalı Node.js API arka ucu
- Geçişlerle PostgreSQL veritabanı
- Application Insights izleme

**Teslim Edilecekler**:
- Kullanıcı kimlik doğrulaması içeren eksiksiz uygulama
- Veritabanı şeması ve geçiş betikleri
- İzleme panoları ve uyarı kuralları
- Çoklu ortam dağıtım yapılandırması

### Proje 3: Mikro Hizmetlerden Oluşan E-Ticaret Platformu
**Karmaşıklık**: İleri  
**Süre**: 4-6 hafta

Mikro hizmet tabanlı bir e-ticaret platformu tasarlayın ve uygulayın:
- Birden fazla API hizmeti (katalog, siparişler, ödemeler, kullanıcılar)
- Service Bus ile ileti kuyruğu entegrasyonu
- Performans optimizasyonu için Redis önbelleği
- Kapsamlı günlük kaydı ve izleme

**Başvuru Örneği**: İki hizmetli bir öğrenme örneği ve dağıtım kılavuzu için [Mikro Hizmet Mimarisi](../../../examples/container-app/microservices) bölümüne bakın. Kuyruklar, kalıcılık, kimlik doğrulama, ödeme işleme ve üretim ortamına hazırlama ayrı proje çalışmalarıdır.

**Teslim Edilecekler**:
- Eksiksiz mikro hizmet mimarisi
- Hizmetler arası iletişim kalıpları
- Performans testi ve optimizasyon
- Üretime hazır güvenlik uygulaması

## Değerlendirme ve Sertifikasyon

### Bilgi Kontrolleri

Her modülden sonra bu değerlendirmeleri tamamlayın:

**Modül 1 Değerlendirmesi**: Temel kavramlar ve yükleme
- Temel kavramlar hakkında çoktan seçmeli sorular
- Uygulamalı yükleme ve yapılandırma görevleri
- Basit dağıtım alıştırması

**Modül 2 Değerlendirmesi**: Yapılandırma ve ortamlar
- Ortam yönetimi senaryoları
- Yapılandırma sorunlarını giderme alıştırmaları
- Güvenlik yapılandırmasını uygulama

**Modül 3 Değerlendirmesi**: Dağıtım ve kaynak sağlama
- Altyapı tasarımı zorlukları
- Çok hizmetli dağıtım senaryoları
- Performans optimizasyonu alıştırmaları

**Modül 4 Değerlendirmesi**: Dağıtım öncesi doğrulama
- Kapasite planlama vaka çalışmaları
- Maliyet optimizasyonu senaryoları
- Doğrulama işlem hattı uygulaması

**Modül 5 Değerlendirmesi**: Sorun giderme ve hata ayıklama
- Sorun tanılama alıştırmaları
- İzleme uygulama görevleri
- Olay müdahalesi simülasyonları

**Modül 6 Değerlendirmesi**: İleri konular
- CI/CD işlem hattı tasarımı
- Özel şablon geliştirme
- Kurumsal mimari senaryoları

### Bitirme Projesi

Tüm kavramlara hâkim olduğunuzu gösteren eksiksiz bir çözüm tasarlayın ve uygulayın:

**Gereksinimler**:
- Çok katmanlı uygulama mimarisi
- Birden fazla dağıtım ortamı
- Kapsamlı izleme ve uyarılar
- Güvenlik ve uyumluluk uygulaması
- Maliyet optimizasyonu ve performans ayarı
- Eksiksiz belgeler ve çalıştırma kılavuzları

**Değerlendirme Ölçütleri**:
- Teknik uygulama kalitesi
- Belgelerin eksiksizliği
- Güvenlik ve en iyi uygulamalara uyum
- Performans ve maliyet optimizasyonu
- Sorun giderme ve izlemenin etkinliği

## Çalışma Kaynakları ve Başvuru Kaynakları

### Resmî Belgeler
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep Belgeleri](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Topluluk Kaynakları
- [AZD Şablon Galerisi](https://azure.github.io/awesome-azd/)
- [Azure-Samples GitHub Kuruluşu](https://github.com/Azure-Samples)
- [Azure Developer CLI GitHub Deposu](https://github.com/Azure/azure-dev)

### Alıştırma Ortamları
- [Azure Ücretsiz Hesabı](https://azure.microsoft.com/free/)
- [Azure DevOps Ücretsiz Katmanı](https://azure.microsoft.com/services/devops/)
- [GitHub Actions](https://github.com/features/actions)

### Ek Araçlar
- [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Azure Tools Extension Pack](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Çalışma Takvimi Önerileri

### Tam Zamanlı Çalışma (8 hafta)
- **1-2. Haftalar**: 1-2. Modüller (Başlangıç, Yapılandırma)
- **3-4. Haftalar**: 3-4. Modüller (Dağıtım, Dağıtım Öncesi)
- **5-6. Haftalar**: 5-6. Modüller (Sorun Giderme, İleri Konular)
- **7-8. Haftalar**: Uygulamalı Projeler ve Final Değerlendirmesi

### Yarı Zamanlı Çalışma (16 hafta)
- **1-4. Haftalar**: 1. Modül (Başlangıç)
- **5-7. Haftalar**: 2. Modül (Yapılandırma ve Ortamlar)
- **8-10. Haftalar**: 3. Modül (Dağıtım ve Kaynak Sağlama)
- **11-12. Haftalar**: 4. Modül (Dağıtım Öncesi Doğrulama)
- **13-14. Haftalar**: 5. Modül (Sorun Giderme ve Hata Ayıklama)
- **15-16. Haftalar**: 6. Modül (İleri Konular ve Değerlendirme)

---

## İlerleme İzleme ve Değerlendirme Çerçevesi

### Bölüm Tamamlama Kontrol Listesi

Bu ölçülebilir sonuçlarla her bölümdeki ilerlemenizi takip edin:

#### 📚 Bölüm 1: Temeller ve Hızlı Başlangıç
- [ ] **Yükleme Tamamlandı**: AZD platformunuza yüklendi ve doğrulandı
- [ ] **İlk Dağıtım**: todo-nodejs-mongo şablonu başarıyla dağıtıldı
- [ ] **Ortam Kurulumu**: İlk ortam değişkenleri yapılandırıldı
- [ ] **Kaynaklarda Gezinme**: Azure Portal'da dağıtılan kaynaklar incelendi
- [ ] **Komutlara Hâkimiyet**: Temel AZD komutlarını rahatça kullanabilme

#### 🤖 Bölüm 2: Yapay Zekâ Öncelikli Geliştirme  
- [ ] **Yapay Zekâ Şablonunun Dağıtımı**: azure-search-openai-demo başarıyla dağıtıldı
- [ ] **RAG Uygulaması**: Belge dizinleme ve erişimi yapılandırıldı
- [ ] **Model Yapılandırması**: Farklı amaçlara yönelik birden fazla yapay zekâ modeli kuruldu
- [ ] **Yapay Zekâ İzleme**: Yapay zekâ iş yükleri için Application Insights uygulandı
- [ ] **Performans Optimizasyonu**: Yapay zekâ uygulamasının performansı iyileştirildi

#### ⚙️ Bölüm 3: Yapılandırma ve Kimlik Doğrulama
- [ ] **Çoklu Ortam Kurulumu**: dev, staging ve prod ortamları yapılandırıldı
- [ ] **Güvenlik Uygulaması**: Yönetilen kimlik kimlik doğrulaması kuruldu
- [ ] **Gizli Dizi Yönetimi**: Hassas veriler için Azure Key Vault entegre edildi
- [ ] **Parametre Yönetimi**: Ortama özel yapılandırmalar oluşturuldu
- [ ] **Kimlik Doğrulama Ustalığı**: Güvenli erişim kalıpları uygulandı

#### 🏗️ Bölüm 4: Kod Olarak Altyapı ve Dağıtım
- [ ] **Özel Şablon Oluşturma**: Çok hizmetli bir uygulama şablonu oluşturuldu
- [ ] **Bicep Ustalığı**: Modüler, yeniden kullanılabilir altyapı bileşenleri oluşturuldu
- [ ] **Dağıtım Otomasyonu**: Dağıtım öncesi/dağıtım sonrası kancalar uygulandı
- [ ] **Mimari Tasarımı**: Karmaşık mikro hizmet mimarisi dağıtıldı
- [ ] **Şablon Optimizasyonu**: Şablonlar performans ve maliyet için optimize edildi

#### 🎯 Bölüm 5: Çok Etmenli Yapay Zekâ Çözümleri
- [ ] **Perakende Mimarisi İncelemesi**: Eksik uygulama bileşenleri belirlendi, uygulama ve doğrulama planları hazırlandı
- [ ] **Etmen Özelleştirme**: Customer ve Inventory etmenlerinin davranışları değiştirildi
- [ ] **Mimariyi Ölçeklendirme**: Yük dengeleme ve otomatik ölçeklendirme uygulandı
- [ ] **Üretim İzleme**: Kapsamlı izleme ve uyarılar kuruldu
- [ ] **Performans Ayarı**: Çok etmenli sistemin performansı iyileştirildi

#### 🔍 Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama
- [ ] **Kapasite Analizi**: Uygulamaların kaynak gereksinimleri analiz edildi
- [ ] **SKU Optimizasyonu**: Uygun maliyetli hizmet katmanları seçildi
- [ ] **Doğrulama Otomasyonu**: Dağıtım öncesi kontrol betikleri uygulandı
- [ ] **Maliyet Planlaması**: Dağıtım maliyet tahminleri ve bütçeleri oluşturuldu
- [ ] **Risk Değerlendirmesi**: Dağıtım riskleri belirlendi ve azaltıldı

#### 🚨 Bölüm 7: Sorun Giderme ve Hata Ayıklama
- [ ] **Tanılama Becerileri**: Bilerek bozulan dağıtımların hataları başarıyla ayıklandı
- [ ] **Günlük Analizi**: Azure Monitor ve Application Insights etkili biçimde kullanıldı
- [ ] **Performans Ayarı**: Yavaş çalışan uygulamalar iyileştirildi
- [ ] **Kurtarma Prosedürleri**: Yedekleme ve olağanüstü durum kurtarma uygulandı
- [ ] **İzleme Kurulumu**: Proaktif izleme ve uyarılar oluşturuldu

#### 🏢 Bölüm 8: Üretim ve Kurumsal Örüntüler
- [ ] **Kurumsal Güvenlik**: Kapsamlı güvenlik örüntüleri uygulandı
- [ ] **Yönetişim Çerçevesi**: Azure Policy ve kaynak yönetimi yapılandırıldı
- [ ] **Gelişmiş İzleme**: Panolar ve otomatik uyarılar oluşturuldu
- [ ] **CI/CD Entegrasyonu**: Otomatik dağıtım işlem hatları oluşturuldu
- [ ] **Uyumluluk Uygulaması**: Kurumsal uyumluluk gereksinimleri karşılandı

### Öğrenme Takvimi ve Kilometre Taşları

#### 1-2. Hafta: Temel Oluşturma
- **Kilometre Taşı**: AZD kullanarak ilk yapay zekâ uygulamasını dağıtma
- **Doğrulama**: Genel URL üzerinden erişilebilen çalışan uygulama
- **Beceriler**: Temel AZD iş akışları ve yapay zekâ hizmeti entegrasyonu

#### 3-4. Hafta: Yapılandırma Ustalığı
- **Kilometre Taşı**: Güvenli kimlik doğrulamayla çoklu ortam dağıtımı
- **Doğrulama**: Aynı uygulama geliştirme ortamına dağıtıldı/hazırlık ortamına/üretim ortamına
- **Beceriler**: Ortam yönetimi ve güvenlik uygulaması

#### 5-6. Hafta: Altyapı Uzmanlığı
- **Kilometre Taşı**: Karmaşık, çok hizmetli bir uygulama için özel şablon
- **Doğrulama**: Yeniden kullanılabilir şablon başka bir ekip üyesi tarafından dağıtıldı
- **Beceriler**: Bicep uzmanlığı ve altyapı otomasyonu

#### 7-8. Hafta: Gelişmiş Yapay Zekâ Uygulaması
- **Kilometre Taşı**: Üretime hazır çok aracılı yapay zekâ çözümü
- **Doğrulama**: Gerçek dünya yükünü izlemeyle birlikte işleyen sistem
- **Beceriler**: Çok aracılı düzenleme ve performans optimizasyonu

#### 9-10. Hafta: Üretime Hazırlık
- **Kilometre Taşı**: Tam uyumluluk sağlayan kurumsal düzeyde dağıtım
- **Doğrulama**: Güvenlik incelemesini ve maliyet optimizasyonu denetimini geçer
- **Beceriler**: Yönetişim, izleme ve CI/CD entegrasyonu

### Değerlendirme ve Sertifikasyon

#### Bilgi Doğrulama Yöntemleri
1. **Uygulamalı Dağıtımlar**: Her bölüm için çalışan uygulamalar
2. **Kod İncelemeleri**: Şablon ve yapılandırma kalitesi değerlendirmesi
3. **Problem Çözme**: Sorun giderme senaryoları ve çözümleri
4. **Akranlara Öğretme**: Kavramları diğer öğrencilere açıklama
5. **Topluluğa Katkı**: Şablonları veya iyileştirmeleri paylaşma

#### Mesleki Gelişim Kazanımları
- **Portföy Projeleri**: Öğrenme amaçlı dağıtımlar ve mimari alıştırmalar; üretime hazır olma durumu için ayrı uygulama ve inceleme gerekir
- **Teknik Beceriler**: Sektör standardında AZD ve yapay zekâ dağıtım uzmanlığı
- **Problem Çözme Becerileri**: Bağımsız sorun giderme ve optimizasyon
- **Toplulukta Tanınma**: Azure geliştirici topluluğuna aktif katılım
- **Kariyer İlerlemesi**: Beceriler bulut ve yapay zekâ rollerinde doğrudan kullanılabilir

#### Başarı Ölçütleri
- **Dağıtım Başarı Oranı**: >Dağıtımların %95'i başarıyla tamamlanır
- **Sorun Giderme Süresi**: <Yaygın sorunlar için 30 dakika
- **Performans Optimizasyonu**: Maliyet ve performansta gözle görülür iyileştirmeler
- **Güvenlik İncelemesi**: Kuruluşunuzun gereksinimlerine göre kontrolleri ve kalan eksiklikleri belgeleyin; kursu tamamlamak uyumluluk sertifikası sağlamaz
- **Bilgi Aktarımı**: Diğer geliştiricilere mentorluk yapabilme

### Sürekli Öğrenme ve Topluluk Katılımı

#### Güncel Kalın
- **Azure Güncellemeleri**: Azure Developer CLI sürüm notlarını takip edin
- **Topluluk Etkinlikleri**: Azure ve yapay zekâ geliştirici etkinliklerine katılın
- **Belgeler**: Topluluk belgelerine ve örneklerine katkıda bulunun
- **Geri Bildirim Döngüsü**: Kurs içeriği ve Azure hizmetleri hakkında geri bildirim verin

#### Kariyer Gelişimi
- **Profesyonel Ağ**: Azure ve yapay zekâ uzmanlarıyla bağlantı kurun
- **Konuşma Fırsatları**: Öğrendiklerinizi konferanslarda veya buluşmalarda sunun
- **Açık Kaynak Katkısı**: AZD şablonlarına ve araçlarına katkıda bulunun
- **Mentorluk**: Diğer geliştiricilere AZD öğrenme yolculuklarında rehberlik edin

---

**Bölüm Gezinme:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../README.md)
- **📖 Öğrenmeye Başlayın**: [Bölüm 1: Temeller ve Hızlı Başlangıç](../README.md#-chapter-1-foundation--quick-start)
- **🎯 İlerleme Takibi**: 8 bölümlük kapsamlı öğrenme sistemi boyunca ilerlemenizi takip edin
- **🤝 Topluluk**: [Azure Discord](https://discord.gg/microsoft-azure) destek ve sohbet için

**Çalışma İlerlemesini Takip Etme**: Ölçülebilir sonuçlar ve mesleki gelişim kazanımlarıyla, aşamalı ve uygulamalı öğrenme yoluyla Azure Developer CLI'da uzmanlaşmak için bu yapılandırılmış kılavuzu kullanın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->