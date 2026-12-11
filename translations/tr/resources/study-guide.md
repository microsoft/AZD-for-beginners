# Çalışma Kılavuzu - Kapsamlı Öğrenme Hedefleri

**Öğrenme Yolu Gezintisi**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar için AZD](../README.md)
- **📖 Öğrenmeye Başla**: [Bölüm 1: Temeller ve Hızlı Başlangıç](../README.md#-chapter-1-foundation--quick-start)
- **🎯 İlerleme Takibi**: [Kursu Tamamlama](../README.md#-course-completion--certification)

## Giriş

Bu kapsamlı çalışma kılavuzu, Azure Developer CLI'da uzmanlaşmanıza yardımcı olmak için yapılandırılmış öğrenme hedefleri, temel kavramlar, alıştırmalar ve değerlendirme materyalleri sunar (azd). İlerlemenizi takip etmek ve tüm temel konuları ele aldığınızdan emin olmak için bu kılavuzu kullanın.

## Öğrenme Hedefleri

Bu çalışma kılavuzunu tamamlayarak şunları yapabileceksiniz:
- Azure Developer CLI'ın tüm temel ve ileri düzey kavramlarında uzmanlaşmak
- Azure uygulamalarını dağıtma ve yönetme konusunda pratik beceriler geliştirmek
- Dağıtımlardaki sorunları giderme ve dağıtımları iyileştirme konusunda güven kazanmak
- Üretime hazır dağıtım uygulamalarını ve güvenlik konularını anlamak

## Öğrenme Çıktıları

Bu çalışma kılavuzunun tüm bölümlerini tamamladıktan sonra şunları yapabileceksiniz:
- azd kullanarak eksiksiz uygulama mimarileri tasarlamak, dağıtmak ve yönetmek
- Kapsamlı izleme, güvenlik ve maliyet optimizasyonu stratejileri uygulamak
- Karmaşık dağıtım sorunlarını bağımsız olarak gidermek
- Özel şablonlar oluşturmak ve azd topluluğuna katkıda bulunmak

## 8 Bölümlü Öğrenme Yapısı

### Bölüm 1: Temeller ve Hızlı Başlangıç (1. Hafta)
**Süre**: 30-45 dakika | **Karmaşıklık**: ⭐

#### Öğrenme Hedefleri
- Azure Developer CLI'ın temel kavramlarını ve terminolojisini anlamak
- AZD'yi geliştirme platformunuza başarıyla yüklemek ve yapılandırmak
- Mevcut bir şablon kullanarak ilk uygulamanızı dağıtmak
- AZD komut satırı arayüzünde etkili biçimde gezinmek

#### Uzmanlaşılması Gereken Temel Kavramlar
- AZD proje yapısı ve bileşenleri (azure.yaml, infra/, src/)
- Şablon tabanlı dağıtım iş akışları
- Ortam yapılandırmasının temelleri
- Kaynak grubu ve abonelik yönetimi

#### Pratik Alıştırmalar
1. **Kurulum Doğrulaması**: AZD'yi yükleyin ve şu komutla doğrulayın `azd version`
2. **İlk Dağıtım**: todo-nodejs-mongo şablonunu başarıyla dağıtın
3. **Ortamı Ayarlama**: İlk ortam değişkenlerinizi yapılandırın
4. **Kaynakları Keşfetme**: Azure Portal'da dağıtılan kaynaklarda gezinin

#### Değerlendirme Soruları
- AZD projesinin temel bileşenleri nelerdir?
- Bir şablondan yeni bir projeyi nasıl başlatırsınız?
- Arasındaki fark nedir `azd up` ve `azd deploy`?
- AZD ile birden fazla ortamı nasıl yönetirsiniz?

---

### Bölüm 2: Yapay Zekâ Öncelikli Geliştirme (2. Hafta)
**Süre**: Atölye çalışması dâhil 4-5 saat | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- Microsoft Foundry hizmetlerini AZD iş akışlarıyla tümleştirmek
- GA'yı kullanmak `microsoft.foundry` barındırılan aracı geliştirme için AZD 1.37.0+ ile birlikte paket
- Yapay zekâ destekli uygulamaları dağıtmak ve yapılandırmak
- RAG'yi anlamak (Getirim Destekli Üretim) uygulama kalıpları
- Yapay zekâ modeli dağıtımlarını ve ölçeklendirmeyi yönetmek

#### Uzmanlaşılması Gereken Temel Kavramlar
- Microsoft Foundry Models hizmeti tümleştirmesi ve API yönetimi
- AI Search yapılandırması ve vektör dizinleme
- Model dağıtım stratejileri ve kapasite planlaması
- Yapay zekâ uygulamalarında izleme ve performans optimizasyonu
- Yerel Agent Inspector ile bulut izleri, kaynak kodu dağıtımı ve sürüm kontrolündeki değerlendirme varlıkları

#### Pratik Alıştırmalar
1. **Yapay Zekâ Sohbeti Dağıtımı**: azure-search-openai-demo şablonunu dağıtın
2. **RAG Uygulaması**: Belge dizinlemeyi ve bilgi getirimini yapılandırın
3. **Model Yapılandırması**: Farklı amaçlar için birden fazla yapay zekâ modeli ayarlayın
4. **Yapay Zekâ İzleme**: Yapay zekâ iş yükleri için Application Insights uygulayın
5. **GA Barındırılan Aracı**: Şu kılavuzu izleyin [barındırılan aracı adım adım kılavuzu](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga); yerel ve bulut yanıtlarını karşılaştırın, bir değerlendirme sonucunu inceleyin ve temizleme sorumluluğunu doğrulayın

#### Değerlendirme Soruları
- Microsoft Foundry Models hizmetlerini bir AZD şablonunda nasıl yapılandırırsınız?
- RAG mimarisinin temel bileşenleri nelerdir?
- Yapay zekâ modeli kapasitesini ve ölçeklendirmeyi nasıl yönetirsiniz?
- Yapay zekâ uygulamaları için hangi izleme ölçümleri önemlidir?
- Hangi uzantılar şunlara dâhildir `microsoft.foundry`, değerlendirmeler neden ayrı olarak yüklenir?
- Yerel aracı testleri neden Azure model ücretlerine yol açmaya devam eder?
- Yeniden kullandığınızda geride ne bırakır `azd down` mevcut bir Foundry projesini?

---

### Bölüm 3: Yapılandırma ve Kimlik Doğrulama (3. Hafta)
**Süre**: 45-60 dakika | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- Ortam yapılandırma ve yönetim stratejilerinde uzmanlaşmak
- Güvenli kimlik doğrulama kalıpları ve yönetilen kimlik uygulamak
- Kaynakları uygun adlandırma kurallarıyla düzenlemek
- Çoklu ortam dağıtımlarını yapılandırmak (dev, staging, prod)

#### Uzmanlaşılması Gereken Temel Kavramlar
- Ortam hiyerarşisi ve yapılandırma önceliği
- Yönetilen kimlik ve hizmet sorumlusu kimlik doğrulaması
- Gizli bilgileri yönetmek için Key Vault tümleştirmesi
- Ortama özgü parametre yönetimi

#### Pratik Alıştırmalar
1. **Çoklu Ortam Kurulumu**: dev, staging ve prod ortamlarını yapılandırın
2. **Güvenlik Yapılandırması**: Yönetilen kimlik doğrulamasını uygulayın
3. **Gizli Bilgileri Yönetme**: Hassas veriler için Azure Key Vault'u tümleştirin
4. **Parametre Yönetimi**: Ortama özgü yapılandırmalar oluşturun

#### Değerlendirme Soruları
- AZD ile farklı ortamları nasıl yapılandırırsınız?
- Hizmet sorumluları yerine yönetilen kimlik kullanmanın yararları nelerdir?
- Uygulama gizli bilgilerini güvenli şekilde nasıl yönetirsiniz?
- AZD'deki yapılandırma hiyerarşisi nedir?

---

### Bölüm 4: Kod Olarak Altyapı ve Dağıtım (4-5. Haftalar)
**Süre**: 1-1,5 saat | **Karmaşıklık**: ⭐⭐⭐

#### Öğrenme Hedefleri
- Bicep altyapı şablonları oluşturmak ve özelleştirmek
- Gelişmiş dağıtım kalıpları ve iş akışları uygulamak
- Kaynak sağlama stratejilerini anlamak
- Ölçeklenebilir, çok hizmetli mimariler tasarlamak

- Azure Container Apps ve AZD kullanarak kapsayıcılı uygulamalar dağıtmak


#### Uzmanlaşılması Gereken Temel Kavramlar
- Bicep şablon yapısı ve en iyi uygulamalar
- Kaynak bağımlılıkları ve dağıtım sıralaması
- Parametre dosyaları ve şablon modülerliği
- Özel kancalar ve dağıtım otomasyonu
- Container App dağıtım kalıpları (hızlı başlangıç, üretim, mikro hizmetler)

#### Pratik Alıştırmalar
1. **Özel Şablon Oluşturma**: Çok hizmetli bir uygulama şablonu oluşturun
2. **Bicep'te Uzmanlaşma**: Modüler, yeniden kullanılabilir altyapı bileşenleri oluşturun
3. **Dağıtım Otomasyonu**: Dağıtım öncesi kancaları uygulayın/dağıtım sonrası kancalar
4. **Mimari Tasarımı**: Karmaşık bir mikro hizmet mimarisi dağıtın
5. **Container App Dağıtımı**: Şunu dağıtın: [Basit Flask API'si](../../../examples/container-app/simple-flask-api) ve [Mikro Hizmet Mimarisi](../../../examples/container-app/microservices) örneklerini AZD kullanarak

#### Değerlendirme Soruları
- AZD için özel Bicep şablonlarını nasıl oluşturursunuz?
- Altyapı kodunu düzenlemenin en iyi uygulamaları nelerdir?
- Şablonlardaki kaynak bağımlılıklarını nasıl ele alırsınız?
- Sıfır kesinti süreli güncellemeleri hangi dağıtım kalıpları destekler?

---

### Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri (6-7. Haftalar)
**Süre**: 2-3 saat | **Karmaşıklık**: ⭐⭐⭐⭐

#### Öğrenme Hedefleri
- Çoklu aracılı yapay zekâ mimarileri tasarlamak ve uygulamak
- Aracı koordinasyonu ve iletişimini düzenlemek
- İzleme ile üretime hazır yapay zekâ çözümleri dağıtmak
- Aracı uzmanlaşmasını ve iş akışı kalıplarını anlamak
- Çoklu aracılı çözümlerin parçası olarak kapsayıcılı mikro hizmetleri tümleştirmek

#### Uzmanlaşılması Gereken Temel Kavramlar
- Çoklu aracı mimari kalıpları ve tasarım ilkeleri
- Aracı iletişim protokolleri ve veri akışı
- Yapay zekâ aracıları için yük dengeleme ve ölçeklendirme stratejileri
- Çoklu aracı sistemleri için üretim izleme
- Kapsayıcılı ortamlarda hizmetler arası iletişim

#### Pratik Alıştırmalar
1. **Perakende Mimarisi İncelemesi**: Perakende planını inceleyin ve dağıtımdan önce uygulanması gereken uygulama bileşenlerini belirleyin
2. **Aracı Özelleştirme**: Customer ve Inventory aracılarının davranışlarını değiştirin
3. **Mimariyi Ölçeklendirme**: Yük dengeleme ve otomatik ölçeklendirme uygulayın
4. **Üretim İzleme**: Kapsamlı izleme ve uyarı ayarlayın
5. **Mikro Hizmet Tümleştirmesi**: Şunu genişletin: [Mikro Hizmet Mimarisi](../../../examples/container-app/microservices) aracı tabanlı iş akışlarını destekleyecek örnek

#### Değerlendirme Soruları
- Etkili çoklu aracı iletişim kalıplarını nasıl tasarlarsınız?
- Yapay zekâ aracı iş yüklerini ölçeklendirirken dikkate alınması gereken temel noktalar nelerdir?
- Çoklu aracı yapay zekâ sistemlerini nasıl izler ve hata ayıklarsınız?
- Yapay zekâ aracıları için hangi üretim kalıpları güvenilirlik sağlar?

---

### Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama (8. Hafta)
**Süre**: 1 saat | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- Kapsamlı kapasite planlaması ve kaynak doğrulaması yapmak
- Maliyet etkinliği için en uygun Azure SKU'larını seçmek
- Otomatik ön kontroller ve doğrulama uygulamak
- Maliyet optimizasyonu stratejileriyle dağıtımları planlamak

#### Uzmanlaşılması Gereken Temel Kavramlar
- Azure kaynak kotaları ve kapasite sınırlamaları
- SKU seçim ölçütleri ve maliyet optimizasyonu
- Otomatik doğrulama betikleri ve testler
- Dağıtım planlaması ve risk değerlendirmesi

#### Pratik Alıştırmalar
1. **Kapasite Analizi**: Uygulamalarınızın kaynak gereksinimlerini analiz edin
2. **SKU Optimizasyonu**: Uygun maliyetli hizmet katmanlarını karşılaştırıp seçin
3. **Doğrulama Otomasyonu**: Dağıtım öncesi denetim betikleri uygulayın
4. **Maliyet Planlaması**: Dağıtım maliyeti tahminleri ve bütçeleri oluşturun

#### Değerlendirme Soruları
- Dağıtımdan önce Azure kapasitesini nasıl doğrularsınız?
- SKU seçim kararlarını hangi etkenler belirler?
- Dağıtım öncesi doğrulamayı nasıl otomatikleştirirsiniz?
- Dağıtım maliyetlerini optimize etmeye hangi stratejiler yardımcı olur?

---

### Bölüm 7: Sorun Giderme ve Hata Ayıklama (9. Hafta)
**Süre**: 1-1,5 saat | **Karmaşıklık**: ⭐⭐

#### Öğrenme Hedefleri
- AZD dağıtımları için sistematik hata ayıklama yaklaşımları geliştirmek
- Yaygın dağıtım ve yapılandırma sorunlarını çözmek
- Yapay zekâya özgü sorunlarda ve performans sorunlarında hata ayıklamak
- Sorunları proaktif olarak algılamak için izleme ve uyarı uygulamak

#### Uzmanlaşılması Gereken Temel Kavramlar
- Tanılama teknikleri ve günlük kaydı stratejileri
- Yaygın hata kalıpları ve çözümleri
- Performans izleme ve optimizasyon
- Olay müdahale ve kurtarma prosedürleri

#### Pratik Alıştırmalar
1. **Tanılama Becerileri**: Kasıtlı olarak bozulmuş dağıtımlarla pratik yapın
2. **Günlük Analizi**: Azure Monitor ve Application Insights'ı etkili şekilde kullanın
3. **Performans Ayarı**: Yavaş çalışan uygulamaları iyileştirin
4. **Kurtarma Prosedürleri**: Yedekleme ve olağanüstü durum kurtarma uygulayın

#### Değerlendirme Soruları
- En yaygın AZD dağıtım hataları nelerdir?
- Kimlik doğrulama ve izin sorunlarında nasıl hata ayıklarsınız?
- Üretim sorunlarını önlemeye hangi izleme stratejileri yardımcı olur?
- Azure'da uygulama performansını nasıl iyileştirirsiniz?

---

### Bölüm 8: Üretim ve Kurumsal Kalıplar (10-11. Haftalar)
**Süre**: 2-3 saat | **Karmaşıklık**: ⭐⭐⭐⭐

#### Öğrenme Hedefleri
- Kurumsal düzeyde dağıtım stratejileri uygulamak
- Güvenlik kalıpları ve uyumluluk çerçeveleri tasarlamak
- İzleme, yönetişim ve maliyet yönetimini oluşturmak
- Ölçeklenebilir CI/AZD tümleştirmeli CD işlem hatları oluşturmak
- Üretim container app dağıtımları için en iyi uygulamaları hayata geçirmek (güvenlik, izleme, maliyet, CI/CD)

#### Uzmanlaşılması Gereken Temel Kavramlar
- Kurumsal güvenlik ve uyumluluk gereksinimleri
- Yönetişim çerçeveleri ve ilke uygulaması
- Gelişmiş izleme ve maliyet yönetimi
- CI/CD tümleştirmesi ve otomatik dağıtım işlem hatları
- Kapsayıcılı iş yükleri için mavi-yeşil ve kademeli dağıtım stratejileri

#### Pratik Alıştırmalar
1. **Kurumsal Güvenlik**: Kapsamlı güvenlik kalıpları uygulayın
2. **Yönetişim Çerçevesi**: Azure İlkesi ve kaynak yönetimini ayarlayın
3. **Gelişmiş İzleme**: Panolar ve otomatik uyarılar oluşturun
4. **CI/CD Tümleştirmesi**: Otomatik dağıtım işlem hatları oluşturun
5. **Üretim Container Apps**: Güvenlik, izleme ve maliyet optimizasyonunu şu öğeye uygulayın: [Mikro Hizmet Mimarisi](../../../examples/container-app/microservices) örneği

#### Değerlendirme Soruları
- AZD dağıtımlarında kurumsal güvenliği nasıl uygularsınız?
- Hangi yönetişim kalıpları uyumluluğu ve maliyet denetimini sağlar?
- Üretim sistemleri için ölçeklenebilir izlemeyi nasıl tasarlarsınız?
- Hangi CI/CD kalıpları AZD iş akışlarıyla en iyi şekilde çalışır?

#### Öğrenme Hedefleri
- Azure Developer CLI'ın temellerini ve temel kavramlarını anlamak
- azd'yi geliştirme ortamınıza başarıyla yüklemek ve yapılandırmak
- Mevcut bir şablon kullanarak ilk dağıtımınızı tamamlamak
- azd proje yapısında gezinmek ve temel bileşenleri anlamak

#### Uzmanlaşılması Gereken Temel Kavramlar
- Şablonlar, ortamlar ve hizmetler
- azure.yaml yapılandırma yapısı
- Temel azd komutları (init, up, down, deploy)
- Kod Olarak Altyapı ilkeleri
- Azure kimlik doğrulaması ve yetkilendirmesi

#### Alıştırmalar

**Alıştırma 1.1: Kurulum ve Ayarlama**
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
# Deploy a simple web application:
1. Initialize project in an empty directory: azd init --template todo-nodejs-mongo .
2. Review project structure and configuration files
3. Deploy to Azure: azd up
4. Test the deployed application
5. Clean up resources: azd down
```

**Alıştırma 1.3: Proje Yapısı Analizi**
```
Analyze the following components:
1. azure.yaml - service definitions and hooks
2. infra/ directory - Bicep templates and modules
3. src/ directory - application source code
4. .azure/ directory - environment configurations
```

#### Öz Değerlendirme Soruları
1. azd mimarisinin üç temel kavramı nelerdir?
2. azure.yaml dosyasının amacı nedir?
3. Ortamlar farklı dağıtım hedeflerini yönetmeye nasıl yardımcı olur?
4. azd ile hangi kimlik doğrulama yöntemleri kullanılabilir?
5. İlk kez çalıştırdığınızda ne olur `azd up` ?

---

## İlerleme Takibi ve Değerlendirme Çerçevesi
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

#### Öz Değerlendirme Soruları
1. azd ortam değişkeni önceliğini nasıl ele alır?
2. Dağıtım kancaları nedir ve ne zaman kullanılmalıdır?
3. Farklı ortamlar için farklı SKU'ları nasıl yapılandırırsınız?
4. Farklı kimlik doğrulama yöntemlerinin güvenlik açısından sonuçları nelerdir?
5. Gizli bilgileri ve hassas yapılandırma verilerini nasıl yönetirsiniz?

### Modül 3: Dağıtım ve Kaynak Sağlama (4. Hafta)

#### Öğrenme Hedefleri
- Dağıtım iş akışlarında ve en iyi uygulamalarda uzmanlaşmak
- Bicep şablonlarıyla Kod Olarak Altyapı'yı anlamak
- Karmaşık, çok hizmetli mimariler uygulamak
- Dağıtım performansını ve güvenilirliğini iyileştirmek

#### Uzmanlaşılması Gereken Temel Kavramlar
- Bicep şablon yapısı ve modüller
- Kaynak bağımlılıkları ve sıralama
- Dağıtım stratejileri (mavi-yeşil, aşamalı güncellemeler)
- Çok bölgeli dağıtımlar
- Veritabanı geçişleri ve veri yönetimi

#### Pratik Alıştırmalar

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

#### Öz Değerlendirme Soruları
1. ARM şablonları yerine Bicep kullanmanın avantajları nelerdir?
2. azd dağıtımlarında veritabanı geçişlerini nasıl yönetirsiniz?
3. Sıfır kesintiyle dağıtım için hangi stratejiler vardır?
4. Hizmetler arasındaki bağımlılıkları nasıl yönetirsiniz?
5. Çok bölgeli dağıtımlarda nelere dikkat edilmelidir?

### Modül 4: Dağıtım Öncesi Doğrulama (5. Hafta)

#### Öğrenme Hedefleri
- Dağıtım öncesi kapsamlı denetimleri uygulamak
- Kapasite planlama ve kaynak doğrulama konusunda uzmanlaşmak
- SKU seçimini ve maliyet optimizasyonunu anlamak
- Otomatik doğrulama işlem hatları oluşturmak

#### Uzmanlaşılması Gereken Temel Kavramlar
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

#### Öz Değerlendirme Soruları
1. SKU seçim kararlarını hangi faktörler etkilemelidir?
2. Dağıtımdan önce Azure kaynaklarının kullanılabilirliğini nasıl doğrularsınız?
3. Dağıtım öncesi kontrol sisteminin temel bileşenleri nelerdir?
4. Dağıtım maliyetlerini nasıl tahmin eder ve denetlersiniz?
5. Kapasite planlaması için hangi izleme işlemleri gereklidir?

### Modül 5: Sorun Giderme ve Hata Ayıklama (6. Hafta)

#### Öğrenme Hedefleri
- Sistematik sorun giderme yöntemlerinde uzmanlaşmak
- Karmaşık dağıtım sorunlarında hata ayıklama uzmanlığı geliştirmek
- Kapsamlı izleme ve uyarı sistemlerini uygulamak
- Olay müdahalesi ve kurtarma prosedürleri oluşturmak

#### Uzmanlaşılması Gereken Temel Kavramlar
- Yaygın dağıtım başarısızlığı örüntüleri
- Günlük analizi ve ilişkilendirme teknikleri
- Performans izleme ve optimizasyon
- Güvenlik olaylarını algılama ve bunlara müdahale etme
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

#### Öz Değerlendirme Soruları
1. azd dağıtımlarında sorun gidermeye yönelik sistematik yaklaşım nedir?
2. Birden çok hizmet ve kaynağın günlüklerini nasıl ilişkilendirirsiniz?
3. Sorunları erken tespit etmek için en kritik izleme ölçümleri hangileridir?
4. Etkili olağanüstü durum kurtarma prosedürlerini nasıl uygularsınız?
5. Olay müdahale planının temel bileşenleri nelerdir?

### Modül 6: İleri Düzey Konular ve En İyi Uygulamalar (7-8. Hafta)

#### Öğrenme Hedefleri
- Kurumsal düzeyde dağıtım kalıplarını uygulamak
- CI/CD entegrasyonu ve otomasyonunda uzmanlaşmak
- Özel şablonlar geliştirmek ve topluluğa katkıda bulunmak
- İleri düzey güvenlik ve uyumluluk gereksinimlerini anlamak

#### Uzmanlaşılması Gereken Temel Kavramlar
- CI/CD işlem hattı entegrasyon kalıpları
- Özel şablon geliştirme ve dağıtımı
- Kurumsal yönetişim ve uyumluluk
- İleri düzey ağ ve güvenlik yapılandırmaları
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

#### Öz Değerlendirme Soruları
1. azd'yi mevcut CI/CD iş akışlarına nasıl entegre edersiniz?
2. Özel şablon geliştirmede dikkat edilmesi gereken temel noktalar nelerdir?
3. azd dağıtımlarında yönetişim ve uyumluluğu nasıl uygularsınız?
4. Kurumsal ölçekte dağıtım için en iyi uygulamalar nelerdir?
5. azd topluluğuna etkili biçimde nasıl katkıda bulunabilirsiniz?

## Uygulamalı Projeler

### Proje 1: Kişisel Portföy Web Sitesi
**Karmaşıklık**: Başlangıç  
**Süre**: 1-2 hafta

Aşağıdakileri kullanarak kişisel bir portföy web sitesi oluşturun ve dağıtın:
- Azure Storage üzerinde statik web sitesi barındırma
- Özel etki alanı yapılandırması
- Küresel performans için CDN entegrasyonu
- Otomatik dağıtım işlem hattı

**Teslim Edilecekler**:
- Azure üzerinde dağıtılmış çalışan web sitesi
- Portföy dağıtımları için özel azd şablonu
- Dağıtım sürecine ilişkin belgeler
- Maliyet analizi ve optimizasyon önerileri

### Proje 2: Görev Yönetimi Uygulaması
**Karmaşıklık**: Orta  
**Süre**: 2-3 hafta

Aşağıdaki özelliklere sahip tam yığınlı bir görev yönetimi uygulaması oluşturun:
- App Service'e dağıtılmış React ön ucu
- Kimlik doğrulamalı Node.js API arka ucu
- Geçişleri olan PostgreSQL veritabanı
- Application Insights izleme

**Teslim Edilecekler**:
- Kullanıcı kimlik doğrulamalı eksiksiz uygulama
- Veritabanı şeması ve geçiş betikleri
- İzleme panoları ve uyarı kuralları
- Çoklu ortam dağıtım yapılandırması

### Proje 3: Mikro Hizmetler E-ticaret Platformu
**Karmaşıklık**: İleri  
**Süre**: 4-6 hafta

Mikro hizmet tabanlı bir e-ticaret platformu tasarlayın ve uygulayın:
- Birden çok API hizmeti (katalog, siparişler, ödemeler, kullanıcılar)
- Service Bus ile ileti kuyruğu entegrasyonu
- Performans optimizasyonu için Redis önbelleği
- Kapsamlı günlük kaydı ve izleme

**Başvuru Örneği**: İki hizmetli bir öğrenme örneği ve dağıtım kılavuzu için bkz. [Mikro Hizmetler Mimarisi](../../../examples/container-app/microservices) Kuyruklar, kalıcılık, kimlik doğrulama, ödeme işleme ve üretim ortamına hazırlık ayrı proje çalışmalarıdır.

**Teslim Edilecekler**:
- Eksiksiz mikro hizmetler mimarisi
- Hizmetler arası iletişim kalıpları
- Performans testi ve optimizasyon
- Üretime hazır güvenlik uygulaması

## Değerlendirme ve Sertifikasyon

### Bilgi Kontrolleri

Her modülden sonra bu değerlendirmeleri tamamlayın:

**Modül 1 Değerlendirmesi**: Temel kavramlar ve kurulum
- Temel kavramlarla ilgili çoktan seçmeli sorular
- Uygulamalı kurulum ve yapılandırma görevleri
- Basit dağıtım alıştırması

**Modül 2 Değerlendirmesi**: Yapılandırma ve ortamlar
- Ortam yönetimi senaryoları
- Yapılandırma sorunlarını giderme alıştırmaları
- Güvenlik yapılandırmasını uygulama

**Modül 3 Değerlendirmesi**: Dağıtım ve sağlama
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

**Modül 6 Değerlendirmesi**: İleri düzey konular
- CI/CD işlem hattı tasarımı
- Özel şablon geliştirme
- Kurumsal mimari senaryoları

### Bitirme Projesi

Tüm kavramlara hâkim olduğunuzu gösteren eksiksiz bir çözüm tasarlayın ve uygulayın:

**Gereksinimler**:
- Çok katmanlı uygulama mimarisi
- Birden çok dağıtım ortamı
- Kapsamlı izleme ve uyarı
- Güvenlik ve uyumluluk uygulaması
- Maliyet optimizasyonu ve performans ayarı
- Eksiksiz belgeler ve işletim kılavuzları

**Değerlendirme Ölçütleri**:
- Teknik uygulama kalitesi
- Belgelerin eksiksizliği
- Güvenlik ve en iyi uygulamalara uyum
- Performans ve maliyet optimizasyonu
- Sorun giderme ve izleme etkinliği

## Çalışma Kaynakları ve Başvuru Materyalleri

### Resmî Belgeler
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Bicep Belgeleri](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Mimari Merkezi](https://learn.microsoft.com/en-us/azure/architecture/)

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
- [Azure Tools Uzantı Paketi](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-node-azure-pack)

## Çalışma Programı Önerileri

### Tam Zamanlı Çalışma (8 hafta)
- **1-2. Haftalar**: Modüller 1-2 (Başlangıç, Yapılandırma)
- **3-4. Haftalar**: Modüller 3-4 (Dağıtım, Dağıtım Öncesi)
- **5-6. Haftalar**: Modüller 5-6 (Sorun Giderme, İleri Düzey Konular)
- **7-8. Haftalar**: Uygulamalı Projeler ve Bitirme Değerlendirmesi

### Yarı Zamanlı Çalışma (16 hafta)
- **1-4. Haftalar**: Modül 1 (Başlangıç)
- **5-7. Haftalar**: Modül 2 (Yapılandırma ve Ortamlar)
- **8-10. Haftalar**: Modül 3 (Dağıtım ve Sağlama)
- **11-12. Haftalar**: Modül 4 (Dağıtım Öncesi Doğrulama)
- **13-14. Haftalar**: Modül 5 (Sorun Giderme ve Hata Ayıklama)
- **15-16. Haftalar**: Modül 6 (İleri Düzey Konular ve Değerlendirme)

---

## İlerleme Takibi ve Değerlendirme Çerçevesi

### Bölüm Tamamlama Kontrol Listesi

Ölçülebilir çıktılarla her bölümdeki ilerlemenizi takip edin:

#### 📚 Bölüm 1: Temeller ve Hızlı Başlangıç
- [ ] **Kurulum Tamamlandı**: AZD platformunuza kuruldu ve doğrulandı
- [ ] **İlk Dağıtım**: todo-nodejs-mongo şablonu başarıyla dağıtıldı
- [ ] **Ortam Kurulumu**: İlk ortam değişkenleri yapılandırıldı
- [ ] **Kaynaklarda Gezinme**: Azure Portal'da dağıtılan kaynaklar incelendi
- [ ] **Komutlara Hâkimiyet**: Temel AZD komutları rahatlıkla kullanılabiliyor

#### 🤖 Bölüm 2: Yapay Zekâ Öncelikli Geliştirme  
- [ ] **Yapay Zekâ Şablonu Dağıtımı**: azure-search-openai-demo başarıyla dağıtıldı
- [ ] **RAG Uygulaması**: Belge dizinleme ve alma yapılandırıldı
- [ ] **Model Yapılandırması**: Farklı amaçlar için birden çok yapay zekâ modeli kuruldu
- [ ] **Yapay Zekâ İzleme**: Yapay zekâ iş yükleri için Application Insights uygulandı
- [ ] **Performans Optimizasyonu**: Yapay zekâ uygulamasının performansı iyileştirildi

#### ⚙️ Bölüm 3: Yapılandırma ve Kimlik Doğrulama
- [ ] **Çoklu Ortam Kurulumu**: dev, staging ve prod ortamları yapılandırıldı
- [ ] **Güvenlik Uygulaması**: Yönetilen kimlikle kimlik doğrulama kuruldu
- [ ] **Gizli Bilgi Yönetimi**: Hassas veriler için Azure Key Vault entegre edildi
- [ ] **Parametre Yönetimi**: Ortama özgü yapılandırmalar oluşturuldu
- [ ] **Kimlik Doğrulamaya Hâkimiyet**: Güvenli erişim kalıpları uygulandı

#### 🏗️ Bölüm 4: Kod Olarak Altyapı ve Dağıtım
- [ ] **Özel Şablon Oluşturma**: Çok hizmetli bir uygulama şablonu oluşturuldu
- [ ] **Bicep'e Hâkimiyet**: Modüler, yeniden kullanılabilir altyapı bileşenleri oluşturuldu
- [ ] **Dağıtım Otomasyonu**: Dağıtım öncesi/dağıtım sonrası kancalar uygulandı
- [ ] **Mimari Tasarımı**: Karmaşık mikro hizmetler mimarisi dağıtıldı
- [ ] **Şablon Optimizasyonu**: Şablonlar performans ve maliyet açısından optimize edildi

#### 🎯 Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri
- [ ] **Perakende Mimarisi İncelemesi**: Eksik uygulama bileşenleri belirlendi ve bunların uygulanması ile doğrulanması planlandı
- [ ] **Aracı Özelleştirme**: Customer ve Inventory aracı davranışları değiştirildi
- [ ] **Mimariyi Ölçeklendirme**: Yük dengeleme ve otomatik ölçeklendirme uygulandı
- [ ] **Üretim İzleme**: Kapsamlı izleme ve uyarı kuruldu
- [ ] **Performans Ayarı**: Çoklu aracılı sistemin performansı iyileştirildi

#### 🔍 Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama
- [ ] **Kapasite Analizi**: Uygulamalar için kaynak gereksinimleri analiz edildi
- [ ] **SKU Optimizasyonu**: Uygun maliyetli hizmet katmanları seçildi
- [ ] **Doğrulama Otomasyonu**: Dağıtım öncesi denetim betikleri uygulandı
- [ ] **Maliyet Planlaması**: Dağıtım maliyeti tahminleri ve bütçeleri oluşturuldu
- [ ] **Risk Değerlendirmesi**: Dağıtım riskleri belirlendi ve azaltıldı

#### 🚨 Bölüm 7: Sorun Giderme ve Hata Ayıklama
- [ ] **Tanılama Becerileri**: Bilerek bozulmuş dağıtımların hataları başarıyla ayıklandı
- [ ] **Günlük Analizi**: Azure Monitor ve Application Insights etkili biçimde kullanıldı
- [ ] **Performans Ayarı**: Yavaş çalışan uygulamalar optimize edildi
- [ ] **Kurtarma Prosedürleri**: Yedekleme ve olağanüstü durum kurtarma uygulandı
- [ ] **İzleme Kurulumu**: Proaktif izleme ve uyarılar oluşturuldu

#### 🏢 Bölüm 8: Üretim ve Kurumsal Kalıplar
- [ ] **Kurumsal Güvenlik**: Kapsamlı güvenlik kalıpları uygulandı
- [ ] **Yönetişim Çerçevesi**: Azure Policy ve kaynak yönetimi kuruldu
- [ ] **İleri Düzey İzleme**: Panolar ve otomatik uyarılar oluşturuldu
- [ ] **CI/CD Entegrasyonu**: Otomatik dağıtım işlem hatları oluşturuldu
- [ ] **Uyumluluk Uygulaması**: Kurumsal uyumluluk gereksinimleri karşılandı

### Öğrenme Takvimi ve Kilometre Taşları

#### 1-2. Hafta: Temelleri Oluşturma
- **Kilometre Taşı**: AZD kullanarak ilk yapay zekâ uygulamasını dağıtma
- **Doğrulama**: Genel URL üzerinden erişilebilen çalışan uygulama
- **Beceriler**: Temel AZD iş akışları ve yapay zekâ hizmeti entegrasyonu

#### 3-4. Hafta: Yapılandırmada Uzmanlaşma
- **Kilometre Taşı**: Güvenli kimlik doğrulamayla çoklu ortam dağıtımı
- **Doğrulama**: Aynı uygulamanın dev ortamına dağıtılması/staging ortamına/prod ortamına
- **Beceriler**: Ortam yönetimi ve güvenlik uygulaması

#### 5-6. Hafta: Altyapı Uzmanlığı
- **Kilometre Taşı**: Karmaşık, çok hizmetli bir uygulama için özel şablon
- **Doğrulama**: Başka bir ekip üyesi tarafından dağıtılan yeniden kullanılabilir şablon
- **Beceriler**: Bicep uzmanlığı ve altyapı otomasyonu

#### 7-8. Hafta: İleri Düzey Yapay Zekâ Uygulaması
- **Kilometre Taşı**: Üretime hazır çoklu aracılı yapay zekâ çözümü
- **Doğrulama**: İzlemeyle birlikte gerçek dünya yükünü işleyen sistem
- **Beceriler**: Çoklu aracı düzenleme ve performans optimizasyonu

#### 9-10. Hafta: Üretime Hazırlık
- **Kilometre Taşı**: Tam uyumlulukla kurumsal düzeyde dağıtım
- **Doğrulama**: Güvenlik incelemesini ve maliyet optimizasyonu denetimini geçer
- **Beceriler**: Yönetişim, izleme ve CI/CD entegrasyonu

### Değerlendirme ve Sertifikasyon

#### Bilgiyi Doğrulama Yöntemleri
1. **Uygulamalı Dağıtımlar**: Her bölüm için çalışan uygulamalar
2. **Kod İncelemeleri**: Şablon ve yapılandırma kalitesi değerlendirmesi
3. **Problem Çözme**: Sorun giderme senaryoları ve çözümleri
4. **Akranlara Öğretme**: Kavramları diğer öğrenenlere açıklayın
5. **Topluluğa Katkı**: Şablonları veya iyileştirmeleri paylaşın

#### Mesleki Gelişim Kazanımları
- **Portföy Projeleri**: Öğrenme amaçlı dağıtımlar ve mimari alıştırmaları; üretime hazır olması için ayrıca uygulama ve inceleme gerekir
- **Teknik Beceriler**: Sektör standardında AZD ve yapay zekâ dağıtım uzmanlığı
- **Problem Çözme Becerileri**: Bağımsız sorun giderme ve optimizasyon
- **Toplulukta Tanınma**: Azure geliştirici topluluğuna etkin katılım
- **Kariyer İlerlemesi**: Bulut ve yapay zekâ rollerinde doğrudan kullanılabilir beceriler

#### Başarı Ölçütleri
- **Dağıtım Başarı Oranı**: >Dağıtımların %95'i başarılı
- **Sorun Giderme Süresi**: <Yaygın sorunlar için 30 dakika
- **Performans Optimizasyonu**: Maliyet ve performansta gözle görülür iyileştirmeler
- **Güvenlik İncelemesi**: Denetimleri ve kalan eksiklikleri kuruluşunuzun gereksinimlerine göre belgelendirin; kursu tamamlamak uyumluluk sertifikası sağlamaz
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

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../README.md)
- **📖 Öğrenmeye Başlayın**: [Bölüm 1: Temeller ve Hızlı Başlangıç](../README.md#-chapter-1-foundation--quick-start)
- **🎯 İlerleme Takibi**: Kapsamlı 8 bölümlük öğrenme sistemi boyunca ilerlemenizi takip edin
- **🤝 Topluluk**: [Azure Discord](https://discord.gg/microsoft-azure) destek ve tartışma için

**Çalışma İlerlemesinin Takibi**: Ölçülebilir sonuçlar ve mesleki gelişim kazanımları sunan bu yapılandırılmış rehberle, aşamalı ve uygulamalı öğrenme yoluyla Azure Developer CLI'da ustalaşın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->