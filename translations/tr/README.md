# Yeni Başlayanlar için AZD: Yapılandırılmış Bir Öğrenme Yolculuğu

![AZD-for-beginners](../../translated_images/tr/azdbeginners.5527441dd9f74068.webp) 

[![GitHub izleyicileri](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub çatalları](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub yıldızları](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Otomatik Çeviriler (Her Zaman Güncel)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapça](../ar/README.md) | [Bengalce](../bn/README.md) | [Bulgarca](../bg/README.md) | [Birmanca (Myanmar)](../my/README.md) | [Çince (Basitleştirilmiş)](../zh-CN/README.md) | [Çince (Geleneksel, Hong Kong)](../zh-HK/README.md) | [Çince (Geleneksel, Makao)](../zh-MO/README.md) | [Çince (Geleneksel, Tayvan)](../zh-TW/README.md) | [Hırvatça](../hr/README.md) | [Çekçe](../cs/README.md) | [Danca](../da/README.md) | [Felemenkçe](../nl/README.md) | [Estonca](../et/README.md) | [Fince](../fi/README.md) | [Fransızca](../fr/README.md) | [Almanca](../de/README.md) | [Yunanca](../el/README.md) | [İbranice](../he/README.md) | [Hintçe](../hi/README.md) | [Macarca](../hu/README.md) | [Endonezce](../id/README.md) | [İtalyanca](../it/README.md) | [Japonca](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerce](../km/README.md) | [Korece](../ko/README.md) | [Litvanca](../lt/README.md) | [Malayca](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalce](../ne/README.md) | [Nijerya Pidgin İngilizcesi](../pcm/README.md) | [Norveççe](../no/README.md) | [Farsça (Farsi)](../fa/README.md) | [Lehçe](../pl/README.md) | [Portekizce (Brezilya)](../pt-BR/README.md) | [Portekizce (Portekiz)](../pt-PT/README.md) | [Pencapça (Gurmukhi)](../pa/README.md) | [Rumence](../ro/README.md) | [Rusça](../ru/README.md) | [Sırpça (Kiril)](../sr/README.md) | [Slovakça](../sk/README.md) | [Slovence](../sl/README.md) | [İspanyolca](../es/README.md) | [Svahili](../sw/README.md) | [İsveççe](../sv/README.md) | [Tagalog (Filipince)](../tl/README.md) | [Tamilce](../ta/README.md) | [Teluguca](../te/README.md) | [Tayca](../th/README.md) | [Türkçe](./README.md) | [Ukraynaca](../uk/README.md) | [Urduca](../ur/README.md) | [Vietnamca](../vi/README.md)

> **Yerel Olarak Klonlamayı mı Tercih Ediyorsunuz?**
>
> Bu depo, indirme boyutunu önemli ölçüde artıran 50'den fazla dilde çeviri içerir. Çeviriler olmadan klonlamak için sparse checkout kullanın:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Böylece kursu tamamlamak için ihtiyacınız olan her şeyi çok daha hızlı indirirsiniz.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Bugün azd'de Neler Yeni

> 📌 **Foundry genel kullanıma sunulma güncellemesi (2026-11-09):** Şu paket: **`microsoft.foundry` 1.0 paketi genel kullanıma sunuldu**, duyuru tarihi: [5 Kasım 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Şunu kullanın: **`azd >= 1.37.0`** ve yüklemek için şu komutu çalıştırın: `azd ext install microsoft.foundry`. Kurulum, yerel test ve dağıtım için şu kılavuzu izleyin: [barındırılan aracı adım adım kılavuzu](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) . Bu güncelleme canlı bir Azure dağıtımına değil, yayımlanmış rehberliğe dayanmaktadır; paketin genel kullanıma sunulması, her isteğe bağlı özelliğin, uzantının veya SDK'nın da genel kullanıma sunulduğu anlamına gelmez.

Azure Developer CLI, desteklenen barındırma ortamları, şablonlar ve uzantılar aracılığıyla web uygulamaları, API'ler ve yapay zekâ aracıları da dahil olmak üzere birçok uygulama türünü destekler.

Bunun sizin için anlamı şu:

- **Foundry geliştirmesi için genel kullanıma sunulmuş bir paket.** `microsoft.foundry` aracılar, projeler ve Agent Inspector dahil yedi temel uzantıyı yükler. Aracı kodu ve dağıtım ayarları şu konumda birlikte tutulur: `azure.yaml`.
- **Önce yerel olarak test edin, ardından kodunuzu dağıtın.** Yerel istekleri ve yanıtları incelemek için şunları kullanın: `azd ai agent init --deploy-mode code`, `azd provision`ve `azd ai agent run` . Ardından yerel kapsayıcı derlemesi yapmadan Foundry'de uzaktan derleme için şunu kullanın: `azd deploy` .
- **Kaliteyi ayrı olarak ölçün.** Şunu yükleyin: **`azure.ai.evaluations`** şunlar için: `azd ai eval generate`, `init`ve `run start`; bu pakete dahil değildir. İncelenmiş veri kümelerini ve değerlendirme ölçütlerini kodunuzla birlikte tutun. Eski projeler için şu kılavuzu izleyin: [değerlendirme ve optimizasyon geçiş kılavuzu](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Yapılandırmayı CI/CD'de yeniden kullanın.** Başarılı bir `azd up`işleminden sonra şu komutla bir işlem hattı yapılandırın: `azd pipeline config`. Paketi çalıştırıcıya yükleyin ve oluşturulan kimlik doğrulama ve ortam ayarlarını koruyun.
- **Daha sorunsuz günlük işlemler.** Son sürümler şunu: `azd init` idempotent (yeniden çalıştırılması güvenli)hale getirdi; ayrıca şunun: `azd auth login` eski belirteçleri otomatik olarak temizlemesini sağladı ve anlaşılır bir `azd tool` ilk çalıştırma kurulum istemi ekledi.
- **Temel iş akışı değişmedi.** İster bir yapılacaklar uygulaması, ister bir mikro hizmet veya çok aracılı bir yapay zekâ çözümü dağıtın, komutlar aynıdır.

> **Aspire kullanıcıları için not:** Microsoft artık ürünü yalnızca şu adla anıyor: **Aspire** (eski adıyla ".NET Aspire"). azd'nin Aspire desteği değişmedi; yalnızca adı güncellendi.

Daha önce azd kullandıysanız yapay zekâ desteği ayrı bir araç veya ileri düzey bir öğrenme yolu değil, doğal bir genişletmedir. Sıfırdan başlıyorsanız her şey için geçerli tek bir iş akışı öğreneceksiniz.

---

## 🚀 Azure Developer CLI Nedir (azd)?

**Azure Developer CLI (azd)** , uygulamaları Azure'a dağıtmayı kolaylaştıran, geliştirici dostu bir komut satırı aracıdır. Onlarca Azure kaynağını elle oluşturup bağlamak yerine tüm uygulamaları tek bir komutla dağıtabilirsiniz.

### Şunun Sihri: `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Şablon, uygulama ve altyapı yapılandırmasını sağlar. Başarılı bir dağıtım için yine de desteklenen hizmetler/modeller, yeterli kota ve izinler, doğru girdiler ve dağıtılan uygulamanın doğrulanması gerekir. `azd up` bir şablonu otomatik olarak güvenli, uyumlu veya üretime hazır hale getirmez.

---

## ❓ Azure Developer CLI ve Azure CLI: Aralarındaki Fark Nedir?

Bu, yeni başlayanların en sık sorduğu sorudur. Basit yanıtı şöyle:

| Özellik | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Amaç** | Tek tek Azure kaynaklarını yönetmek | Uygulamaların tamamını dağıtmak |
| **Yaklaşım** | Altyapı odaklı | Uygulama odaklı |
| **Örnek** | `az webapp create --name myapp...` | `azd up` |
| **Öğrenme Eğrisi** | Azure hizmetlerini bilmek gerekir | Uygulamanızı bilmeniz yeterlidir |
| **En Uygun Kullanım** | DevOps, Altyapı | Geliştiriciler, Prototipleme |

### Basit Bir Benzetme

- **Azure CLI** bir ev inşa etmek için gereken tüm araçlara sahip olmak gibidir: çekiçler, testereler, çiviler. Her şeyi inşa edebilirsiniz, ancak inşaattan anlamanız gerekir.
- **Azure Developer CLI** bir yüklenici tutmak gibidir: ne istediğinizi anlatırsınız, inşaatı o üstlenir.

### Hangisi Ne Zaman Kullanılmalı

| Senaryo | Bunu Kullanın |
|----------|----------|
| "Web uygulamamı hızlıca dağıtmak istiyorum" | `azd up` |
| "Yalnızca bir depolama hesabı oluşturmam gerekiyor" | `az storage account create` |
| "Eksiksiz bir yapay zekâ uygulaması geliştiriyorum" | `azd init --template azure-search-openai-demo` |
| "Belirli bir Azure kaynağında hata ayıklamam gerekiyor" | `az resource show` |
| "Yapılandırdığım üretim ortamına dağıtım yapmak istiyorum" | Önce yapılandırmayı, erişimi, maliyeti ve operasyonel kontrol aşamalarını gözden geçirin: `azd up --environment production` |

### Birlikte Çalışırlar!

AZD ve Azure CLI ayrı kimlik doğrulama ve yapılandırma kullanır. AZD için şunu kullanın: `azd auth login` ve bir kanca veya tanılama komutu açıkça Azure CLI gerektirdiğinde şunu kullanın: `az login` . İkisini de kullanabilirsiniz:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD'de Şablonlar Bulun

Sıfırdan başlamayın! **Awesome AZD** , dağıtıma hazır şablonlardan oluşan topluluk koleksiyonudur:

| Kaynak | Açıklama |
|----------|-------------|
| 🔗 [**Awesome AZD Galerisi**](https://azure.github.io/awesome-azd/) | Tek tıkla dağıtılabilen 200'den fazla şablona göz atın |
| 🔗 [**Şablon Gönderin**](https://github.com/Azure/awesome-azd/issues) | Kendi şablonunuzu topluluğa kazandırın |
| 🔗 [**GitHub Deposu**](https://github.com/Azure/awesome-azd) | Kaynağı yıldızlayın ve inceleyin |

### Awesome AZD'den Popüler Yapay Zekâ Şablonları

Her biri için ayrı ve boş bir dizinde bir şablon seçin; aşağıdaki komutlar birbirinin alternatifidir. Sondaki `.` bu dizini başlatır.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3 Adımda Başlayın

Başlamadan önce bilgisayarınızın dağıtmak istediğiniz şablon için hazır olduğundan emin olun:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Gerekli kontrollerden herhangi biri başarısız olursa önce sorunu giderin, ardından hızlı başlangıca devam edin.

### 1. Adım: AZD'yi Yükleyin (2 dakika)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### 2. Adım: AZD için Kimlik Doğrulaması Yapın

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Hangisine ihtiyacınız olduğundan emin değilseniz eksiksiz kurulum akışını burada izleyin: [Yükleme ve Kurulum](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. Adım: İlk Uygulamanızı Dağıtın

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 Hepsi bu kadar!** Uygulamanız artık Azure'da yayında.

### Temizlik (Unutmayın!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 Bu Kurs Nasıl Kullanılır

Bu kurs **aşamalı öğrenme** için tasarlanmıştır: kendinizi rahat hissettiğiniz yerden başlayın ve adım adım ilerleyin:

| Deneyiminiz | Buradan Başlayın |
|-----------------|------------|
| **Azure'da tamamen yeniyim** | [1. Bölüm: Temeller](#-chapter-1-foundation--quick-start) |
| **Azure'u biliyorum, AZD'de yeniyim** | [1. Bölüm: Temeller](#-chapter-1-foundation--quick-start) |
| **Yapay zekâ uygulamaları dağıtmak istiyorum** | [2. Bölüm: Yapay Zekâ Öncelikli Geliştirme](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Uygulamalı pratik yapmak istiyorum** | [🎓 Etkileşimli Atölye](workshop/README.md) - 3-4 saatlik rehberli laboratuvar |
| **Üretim kalıplarına ihtiyacım var** | [8. Bölüm: Üretim ve Kurumsal Kullanım](#-chapter-8-production--enterprise-patterns) |

### Hızlı Kurulum

1. **Bu Depoyu Çatallayın**: [![GitHub çatalları](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonlayın**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Yardım Alın**: [Azure Discord Topluluğu](https://discord.com/invite/ByRwuEEgH4)

> **Yerel Olarak Klonlamayı mı Tercih Ediyorsunuz?**

> Bu depo, indirme boyutunu önemli ölçüde artıran 50&#39;den fazla dil çevirisi içerir&#46; Çeviriler olmadan klonlamak için sparse checkout kullanın&#58;
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Bu sayede kursu tamamlamak için gereken her şeye çok daha hızlı bir indirmeyle sahip olursunuz&#46;


## Kursa Genel Bakış

Azure Developer CLI&#39;da Ustalaşın (azd) ilerleyerek öğrenmek üzere tasarlanmış yapılandırılmış bölümler aracılığıyla&#46; **Microsoft Foundry entegrasyonuyla yapay zekâ uygulamalarının dağıtımına özel odak.**

### Bu Kurs Modern Geliştiriciler İçin Neden Önemli?

Yapay zekâ iş yüklerini dağıtan geliştiriciler genellikle şu konularda rehberliğe ihtiyaç duyar&#58;
- Karmaşık çok hizmetli yapay zekâ mimarileri
- Üretim ortamında yapay zekâ dağıtımı için en iyi uygulamalar  
- Azure AI hizmeti entegrasyonu ve yapılandırması
- Yapay zekâ iş yükleri için maliyet optimizasyonu
- Yapay zekâya özgü dağıtım sorunlarını giderme

### Öğrenme Hedefleri

Bu yapılandırılmış kursu tamamlayarak şunları yapabileceksiniz&#58;
- **AZD Temellerinde Ustalaşın**: Temel kavramlar, yükleme ve yapılandırma
- **Yapay Zekâ Uygulamaları Dağıtın**: AZD&#39;yi Microsoft Foundry hizmetleriyle kullanın
- **Kod Olarak Altyapı Uygulayın**: Azure kaynaklarını Bicep şablonlarıyla yönetin
- **Dağıtım Sorunlarını Giderin**: Yaygın sorunları çözün ve hataları ayıklayın
- **Üretim İçin Optimize Edin**: Güvenlik, ölçeklendirme, izleme ve maliyet yönetimi
- **Çoklu Aracı Çözümleri Oluşturun**: Karmaşık yapay zekâ mimarilerini dağıtın

## Başlamadan Önce&#58; Hesaplar, Erişim ve Varsayımlar

1&#46; Bölüme başlamadan önce aşağıdakilerin hazır olduğundan emin olun&#46; Bu kılavuzdaki sonraki yükleme adımları, bu temel gereksinimlerin zaten karşılandığını varsayar&#46;

- **Bir Azure aboneliği**: İş yerinizdeki mevcut bir aboneliği veya kendi hesabınızı kullanabilir ya da başlamak için bir [ücretsiz deneme](https://aka.ms/azurefreetrial) oluşturabilirsiniz&#46;
- **Azure kaynakları oluşturma izni**: Alıştırmaların çoğu için hedef abonelikte veya kaynak grubunda en azından **Katkıda Bulunan** erişiminiz olmalıdır&#46; Bazı bölümlerde kaynak grupları, yönetilen kimlikler ve RBAC atamaları oluşturabileceğiniz de varsayılabilir&#46;
- [**Bir GitHub hesabı**](https://github.com)&#58; Bu hesap depoyu çatallamak, kendi değişikliklerinizi takip etmek ve atölyede GitHub Codespaces kullanmak için yararlıdır&#46;
- **Şablon çalışma zamanı önkoşulları**: Bazı şablonlar Node&#46;js, Python, Java veya Docker gibi yerel araçlara ihtiyaç duyar&#46; Eksik araçları erkenden belirlemek için başlamadan önce kurulum doğrulayıcısını çalıştırın&#46;
- **Temel terminal bilgisi**: Uzman olmanız gerekmez ancak şu tür komutları çalıştırmaya aşina olmalısınız&#58; `git clone`, `azd auth login`ve `azd up`.

> **Kurumsal Abonelikte Çalışma?**
> Azure ortamınız bir yönetici tarafından yönetiliyorsa, kullanmayı planladığınız abonelikte veya kaynak grubunda kaynak dağıtabildiğinizi önceden doğrulayın&#46; Dağıtamıyorsanız başlamadan önce bir korumalı alan aboneliği veya Katkıda Bulunan erişimi isteyin&#46;

> **Azure&#39;da Yeni misiniz??**
> Alıştırmaları baştan sona, kiracı düzeyindeki onayları beklemeden tamamlayabilmek için kendi Azure deneme veya kullandıkça öde aboneliğinizle başlayın&#58; https://aka.ms/azurefreetrial böylece alıştırmaları kiracı düzeyindeki onayları beklemeden baştan sona tamamlayabilirsiniz&#46;

## 🗺️ Kurs Haritası&#58; Bölümlere Göre Hızlı Gezinme

Her bölümde öğrenme hedefleri, hızlı başlangıçlar ve alıştırmalar içeren özel bir README bulunur&#58;

| Bölüm | Konu | Dersler | Süre | Karmaşıklık |
|---------|-------|---------|----------|------------|
| **[Bölüm 1&#58; Temel Bilgiler](docs/chapter-01-foundation/README.md)** | Başlarken | [AZD Temelleri](docs/chapter-01-foundation/azd-basics.md) &#124; [Yükleme](docs/chapter-01-foundation/installation.md) &#124; [İlk Proje](docs/chapter-01-foundation/first-project.md) | 30&#45;45 dakika | ⭐ |
| **[Bölüm 2&#58; Yapay Zekâ Geliştirme](docs/chapter-02-ai-development/README.md)** | Yapay Zekâ Öncelikli Uygulamalar | [Foundry Entegrasyonu](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Yapay Zekâ Aracıları](docs/chapter-02-ai-development/agents.md) &#124; [Model Dağıtımı](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Atölye](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1&#45;2 saat | ⭐⭐ |
| **[Bölüm 3&#58; Yapılandırma](docs/chapter-03-configuration/README.md)** | Kimlik Doğrulama ve Güvenlik | [Yapılandırma](docs/chapter-03-configuration/configuration.md) &#124; [Kimlik Doğrulama ve Güvenlik](docs/chapter-03-configuration/authsecurity.md) | 45&#45;60 dakika | ⭐⭐ |
| **[Bölüm 4&#58; Altyapı](docs/chapter-04-infrastructure/README.md)** | IaC ve Dağıtım | [Dağıtım Kılavuzu](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Sağlama](docs/chapter-04-infrastructure/provisioning.md) | 1&#45;1,5 saat | ⭐⭐⭐ |
| **[Bölüm 5&#58; Çoklu Aracı](docs/chapter-05-multi-agent/README.md)** | Yapay Zekâ Aracısı Çözümleri | [Perakende Senaryosu](examples/retail-scenario.md) &#124; [Koordinasyon Kalıpları](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2&#45;3 saat | ⭐⭐⭐⭐ |
| **[Bölüm 6&#58; Dağıtım Öncesi](docs/chapter-06-pre-deployment/README.md)** | Planlama ve Doğrulama | [Ön Kontroller](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapasite Planlaması](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU Seçimi](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 saat | ⭐⭐ |
| **[Bölüm 7&#58; Sorun Giderme](docs/chapter-07-troubleshooting/README.md)** | Hata Ayıklama ve Düzeltme | [Yaygın Sorunlar](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Hata Ayıklama](docs/chapter-07-troubleshooting/debugging.md) &#124; [Yapay Zekâ Sorunları](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1&#45;1,5 saat | ⭐⭐ |
| **[Bölüm 8&#58; Üretim](docs/chapter-08-production/README.md)** | Kurumsal Kalıplar | [Üretim Uygulamaları](docs/chapter-08-production/production-ai-practices.md) | 2&#45;3 saat | ⭐⭐⭐⭐ |
| **[🎓 Atölye](workshop/README.md)** | Uygulamalı Laboratuvar | [Giriş](workshop/docs/instructions/0-Introduction.md) &#124; [Seçim](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Doğrulama](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Yapıbozumu](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Yapılandırma](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Özelleştirme](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Kaynakları Kaldırma](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Kapanış](workshop/docs/instructions/7-Wrap-up.md) | 3&#45;4 saat | ⭐⭐ |

**Toplam Kurs Süresi:** ~10&#45;14 saat | **Beceri Gelişimi:** Başlangıç → Üretime Hazır

---

## 📚 Öğrenme Bölümleri

*Deneyim düzeyinize ve hedeflerinize göre öğrenme yolunuzu seçin*

### 🚀 Bölüm 1&#58; Temel Bilgiler ve Hızlı Başlangıç
**Önkoşullar**: Azure aboneliği, temel komut satırı bilgisi  
**Süre**: 30&#45;45 dakika  
**Karmaşıklık**: ⭐

#### Öğrenecekleriniz
- Azure Developer CLI temel bilgilerini anlama
- Platformunuza AZD yükleme
- İlk başarılı dağıtımınız

#### Öğrenme Kaynakları
- **🎯 Buradan Başlayın**: [Azure Developer CLI nedir?](#-what-is-azure-developer-cli-azd)
- **📖 Teori**: [AZD Temelleri](docs/chapter-01-foundation/azd-basics.md) &#45; Temel kavramlar ve terminoloji
- **⚙Kurulum**: [Yükleme ve Kurulum](docs/chapter-01-foundation/installation.md) &#45; Platforma özgü kılavuzlar
- **🛠Uygulamalı**: [İlk Projeniz](docs/chapter-01-foundation/first-project.md) &#45; Adım adım eğitim
- **📋 Hızlı Başvuru**: [Komut Hile Sayfası](resources/cheat-sheet.md)

#### Uygulamalı Alıştırmalar
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 Bölümün Kazanımı**: AZD kullanarak Azure&#39;a basit bir web uygulamasını başarıyla dağıtma

**✅ Başarı Doğrulaması:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 Zaman Yatırımı:** 30&#45;45 dakika  
**📈 Bölüm Sonrası Beceri Düzeyi:** Temel uygulamaları bağımsız olarak dağıtabilir

---

### 🤖 Bölüm 2&#58; Yapay Zekâ Öncelikli Geliştirme (Yapay Zekâ Geliştiricileri İçin Önerilir)
**Önkoşullar**: 1&#46; Bölüm tamamlanmış olmalı  
**Süre**: 1&#45;2 saat  
**Karmaşıklık**: ⭐⭐

#### Öğrenecekleriniz
- Microsoft Foundry&#39;nin AZD ile entegrasyonu
- Yapay zekâ destekli uygulamaları dağıtma
- Yapay zekâ hizmeti yapılandırmalarını anlama

#### Öğrenme Kaynakları
- **🎯 Buradan Başlayın**: [Microsoft Foundry Entegrasyonu](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Yapay Zekâ Aracıları**: [Yapay Zekâ Aracıları Kılavuzu](docs/chapter-02-ai-development/agents.md) &#45; AZD ile akıllı aracılar dağıtma
- **📖 Kalıplar**: [Yapay Zekâ Modeli Dağıtımı](docs/chapter-02-ai-development/ai-model-deployment.md) &#45; Yapay zekâ modellerini dağıtma ve yönetme
- **🛠Atölye**: [Yapay Zekâ Atölyesi Laboratuvarı](docs/chapter-02-ai-development/ai-workshop-lab.md) &#45; Yapay zekâ çözümlerinizi AZD&#39;ye hazır hâle getirme
- **🎥 Etkileşimli Kılavuz**: [Atölye Materyalleri](workshop/README.md) &#45; MkDocs ile tarayıcı tabanlı öğrenme * DevContainer Ortamı
- **📋 Şablonlar**: [Microsoft Foundry Şablonları](#featured-microsoft-foundry-templates)
- **📝 Örnekler**: [AZD Dağıtım Örnekleri](examples/README.md)

#### Uygulamalı Alıştırmalar
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Bölümün Kazanımı**: RAG özelliklerine sahip yapay zekâ destekli bir sohbet uygulamasını dağıtma ve yapılandırma

**✅ Başarı Doğrulaması:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Zaman Yatırımı:** 1&#45;2 saat  
**📈 Bölüm Sonrası Beceri Düzeyi:** Yapay zekâ öğrenme uygulamalarını dağıtabilir ve üretime hazır hâle getirmek için gereken ek gereksinimleri belirleyebilir
**💰 Maliyet Bilinci:** Anlayın $80-150/aylık geliştirme maliyetlerini, $300-3500/aylık üretim maliyetlerini

#### 💰 Yapay Zekâ Dağıtımları İçin Maliyet Hususları

**Geliştirme Ortamı (Tahmini $80-150/aylık):**
- Microsoft Foundry Modelleri (Kullandıkça öde): $0-50/aylık (belirteç kullanımına bağlı olarak)
- AI Search (Temel katman): $75/aylık
- Container Apps (Tüketime dayalı): $0-20/aylık
- Depolama (Standart): $1-5/aylık

**Üretim Ortamı (Tahmini $300-3,500+/aylık):**
- Microsoft Foundry Modelleri (Tutarlı performans için PTU): $3,000+/aylık VEYA yüksek hacimde kullandıkça öde
- AI Search (Standart katman): $250/aylık
- Container Apps (Ayrılmış): $50-100/aylık
- Application Insights: $5-50/aylık
- Depolama (Premium): $10-50/aylık

**💡 Maliyet Optimizasyonu İpuçları:**
- Model çıkarım fiyatlarını ve hesabınıza özel kredileri kontrol edin; Azure OpenAI, herkes için geçerli aylık 50&#46;000 belirteçlik ücretsiz kullanım hakkı sunmaz
- Artık ihtiyaç duyulmadığında kaynakları silmek için `azd down` komutunu, seçili ortamı inceledikten sonra çalıştırın
- Tüketime dayalı faturalandırmayla başlayın, PTU&#39;ya yalnızca üretim ortamı için yükseltin
- Kullanım `azd provision --preview` komutunu kullanarak planlanan altyapıyı inceleyin, ardından ortaya çıkan kaynakların fiyatını Azure Fiyatlandırma Hesaplayıcısı ile belirleyin
- Otomatik ölçeklendirmeyi etkinleştirin&#58; yalnızca gerçek kullanıma göre ödeme yapın

**Maliyet İzleme:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Bölüm 3&#58; Yapılandırma ve Kimlik Doğrulama
**Önkoşullar**: 1&#46; Bölüm tamamlanmış olmalı  
**Süre**: 45&#45;60 dakika  
**Karmaşıklık**: ⭐⭐

#### Öğrenecekleriniz
- Ortam yapılandırması ve yönetimi
- Kimlik doğrulama ve güvenlik için en iyi uygulamalar
- Kaynakları adlandırma ve düzenleme

#### Öğrenme Kaynakları
- **📖 Yapılandırma**: [Yapılandırma Kılavuzu](docs/chapter-03-configuration/configuration.md) &#45; Ortam kurulumu
- **🔐 Güvenlik**: [Kimlik doğrulama kalıpları ve yönetilen kimlik](docs/chapter-03-configuration/authsecurity.md) &#45; Kimlik doğrulama kalıpları
- **📝 Örnekler**: [Veritabanı Uygulaması Örneği](examples/database-app/README.md) &#45; AZD Veritabanı Örnekleri

#### Uygulamalı Alıştırmalar
- Birden fazla ortam yapılandırma (geliştirme, hazırlık, üretim)
- Yönetilen kimlik ile kimlik doğrulamayı ayarlama
- Ortama özgü yapılandırmalar uygulama

**💡 Bölümün Kazanımı**: Birden fazla ortamı uygun kimlik doğrulama ve güvenlikle yönetme

---

### 🏗️ Bölüm 4&#58; Kod Olarak Altyapı ve Dağıtım
**Önkoşullar**: 1&#45;3&#46; bölümler tamamlanmış olmalı  
**Süre**: 1&#45;1,5 saat  
**Karmaşıklık**: ⭐⭐⭐

#### Öğrenecekleriniz
- Gelişmiş dağıtım kalıpları
- Bicep ile Kod Olarak Altyapı
- Kaynak sağlama stratejileri

#### Öğrenme Kaynakları
- **📖 Dağıtım**: [Dağıtım Kılavuzu](docs/chapter-04-infrastructure/deployment-guide.md) &#45; Baştan sona iş akışları
- **🏗Sağlama**: [Kaynak Sağlama](docs/chapter-04-infrastructure/provisioning.md) &#45; Azure kaynak yönetimi
- **📝 Örnekler**: [Container App Örneği](../../examples/container-app) &#45; Kapsayıcılı dağıtımlar

#### Uygulamalı Alıştırmalar
- Özel Bicep şablonları oluşturma
- Çok hizmetli uygulamalar dağıtma
- Blue&#45;green dağıtım stratejileri uygulama

**💡 Bölümün Kazanımı**: Özel altyapı şablonlarını kullanarak karmaşık, çok hizmetli uygulamalar dağıtma

---

### 🎯 Bölüm 5&#58; Çoklu Aracı Yapay Zekâ Çözümleri (İleri Düzey)
**Önkoşullar**: 1&#45;2&#46; bölümler tamamlanmış olmalı  
**Süre**: 2&#45;3 saat  
**Karmaşıklık**: ⭐⭐⭐⭐

#### Öğrenecekleriniz
- Çoklu aracı mimari kalıpları
- Aracı düzenleme ve koordinasyon
- Üretime hazır yapay zekâ dağıtımları

#### Öğrenme Kaynakları
- **🤖 Öne Çıkan Tasarım**: [Retail Multi-Agent Solution](examples/retail-scenario.md) - Mimari taslağı; eksiksiz bir uygulama değildir
- **🛠ARM Şablonları**: [ARM Şablon Paketi](../../examples/retail-multiagent-arm-template) - Altyapı iskeleti; ön koşulları ve eksik uygulama bileşenlerini gözden geçirin
- **📖 Mimari**: [Çok aracılı koordinasyon kalıpları](docs/chapter-06-pre-deployment/coordination-patterns.md) - Kalıplar

#### Uygulamalı Alıştırmalar
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Bölümün Kazanımı**: Çok aracılı tasarımı anlayın ve altyapı iskeletinin ötesinde gereken uygulama, doğrulama ve operasyon çalışmalarını belirleyin

---

### 🔍 Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama
**Ön koşullar**: 4. bölüm tamamlandı  
**Süre**: 1 saat  
**Karmaşıklık**: ⭐⭐

#### Neler Öğreneceksiniz
- Kapasite planlaması ve kaynak doğrulama
- SKU seçme stratejileri
- Dağıtım öncesi kontroller ve otomasyon

#### Öğrenme Kaynakları
- **📊 Planlama**: [Kapasite Planlaması](docs/chapter-06-pre-deployment/capacity-planning.md) - Kaynak doğrulama
- **💰 Seçim**: [SKU Seçimi](docs/chapter-06-pre-deployment/sku-selection.md) - Uygun maliyetli tercihler
- **✅ Doğrulama**: [Dağıtım Öncesi Kontroller](docs/chapter-06-pre-deployment/preflight-checks.md) - Otomatikleştirilmiş betikler

#### Uygulamalı Alıştırmalar
- Kapasite doğrulama betiklerini çalıştırın
- Maliyet için SKU seçimlerini iyileştirin
- Otomatik dağıtım öncesi kontroller uygulayın

**💡 Bölümün Kazanımı**: Yürütmeden önce dağıtımları doğrulayın ve iyileştirin

---

### 🚨 Bölüm 7: Sorun Giderme ve Hata Ayıklama
**Ön koşullar**: Tamamlanmış herhangi bir dağıtım bölümü  
**Süre**: 1-1,5 saat  
**Karmaşıklık**: ⭐⭐

#### Neler Öğreneceksiniz
- Sistematik hata ayıklama yaklaşımları
- Yaygın sorunlar ve çözümleri
- Yapay zekâya özgü sorun giderme

#### Öğrenme Kaynakları
- **🔧 Yaygın Sorunlar**: [Yaygın Sorunlar](docs/chapter-07-troubleshooting/common-issues.md) - SSS ve çözümler
- **🕵Hata Ayıklama**: [Hata Ayıklama Kılavuzu](docs/chapter-07-troubleshooting/debugging.md) - Adım adım stratejiler
- **🤖 Yapay Zekâ Sorunları**: [Yapay Zekâya Özgü Sorun Giderme](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Yapay zekâ hizmeti sorunları

#### Uygulamalı Alıştırmalar
- Dağıtım hatalarını teşhis edin
- Kimlik doğrulama sorunlarını çözün
- Yapay zekâ hizmeti bağlantı sorunlarını ayıklayın

**💡 Bölümün Kazanımı**: Yaygın dağıtım sorunlarını bağımsız olarak teşhis edip çözün

---

### 🏢 Bölüm 8: Üretim ve Kurumsal Kalıplar
**Ön koşullar**: 1-4. bölümler tamamlandı  
**Süre**: 2-3 saat  
**Karmaşıklık**: ⭐⭐⭐⭐

#### Neler Öğreneceksiniz
- Üretim dağıtım stratejileri
- Kurumsal güvenlik kalıpları
- İzleme ve maliyet optimizasyonu

#### Öğrenme Kaynakları
- **🏭 Üretim**: [Üretimde Yapay Zekâ için En İyi Uygulamalar](docs/chapter-08-production/production-ai-practices.md) - Kurumsal kalıplar
- **📝 Örnekler**: [Mikro hizmetler örneği](../../examples/microservices) - Karmaşık mimariler
- **📊 İzleme**: [Application Insights entegrasyonu](docs/chapter-06-pre-deployment/application-insights.md) - İzleme

#### Uygulamalı Alıştırmalar
- Kurumsal güvenlik kalıplarını uygulayın
- Kapsamlı izlemeyi yapılandırın
- Uygun yönetişimle üretime dağıtım yapın

**💡 Bölümün Kazanımı**: Üretim için tüm yeteneklere sahip, kurumsal kullanıma hazır uygulamalar dağıtın

---

## 🎓 Atölye Genel Bakışı: Uygulamalı Öğrenme Deneyimi

> **⚠ATÖLYE DURUMU: Geliştirme Sürüyor**  
> Atölye materyalleri şu anda geliştiriliyor ve iyileştiriliyor. Temel modüller işlevsel, ancak bazı ileri düzey bölümler tamamlanmamış durumda. Tüm içeriği tamamlamak için etkin biçimde çalışıyoruz. [İlerlemeyi takip et →](workshop/README.md)

### Etkileşimli Atölye Materyalleri
**Tarayıcı tabanlı araçlar ve rehberli alıştırmalarla kapsamlı uygulamalı öğrenme**

Atölye materyallerimiz, yukarıdaki bölüm tabanlı müfredatı tamamlayan yapılandırılmış ve etkileşimli bir öğrenme deneyimi sunar. Atölye hem kişinin kendi hızında öğrenmesi hem de eğitmen eşliğindeki oturumlar için tasarlanmıştır.

#### 🛠️ Atölye Özellikleri
- **Tarayıcı Tabanlı Arayüz**: Arama, kopyalama ve tema özelliklerine sahip, MkDocs destekli eksiksiz atölye
- **GitHub Codespaces Entegrasyonu**: Tek tıklamayla geliştirme ortamı kurulumu
- **Yapılandırılmış Öğrenme Yolu**: 8 modüllü rehberli alıştırmalar (Toplam 3-4 saat)
- **Aşamalı Yöntem**: Giriş → Seçim → Doğrulama → Yapıyı Anlama → Yapılandırma → Özelleştirme → Kaynakları Kaldırma → Kapanış
- **Etkileşimli DevContainer Ortamı**: Önceden yapılandırılmış araçlar ve bağımlılıklar

#### 📚 Atölye Modüllerinin Yapısı
Atölye, sizi keşiften dağıtımda ustalığa taşıyan **8 modüllü aşamalı bir yöntem** izler:

| Modül | Konu | Yapacaklarınız | Süre |
|--------|-------|----------------|----------|
| **0. Giriş** | Atölyeye Genel Bakış | Öğrenme hedeflerini, ön koşulları ve atölye yapısını anlayın | 15 dk |
| **1. Seçim** | Şablon Keşfi | AZD şablonlarını inceleyin ve senaryonuza uygun yapay zekâ şablonunu seçin | 20 dk |
| **2. Doğrulama** | Dağıtım ve Doğrulama | Şablonu şu araçla dağıtın: `azd up` ve altyapının çalıştığını doğrulayın | 30 dk |
| **3. Yapıyı Anlama** | Yapıyı Anlayın | Şablon mimarisini, Bicep dosyalarını ve kod organizasyonunu incelemek için GitHub Copilot'u kullanın | 30 dk |
| **4. Yapılandırma** | azure.yaml'e Derinlemesine Bakış | Şunlarda uzmanlaşın: `azure.yaml` yapılandırma, yaşam döngüsü kancaları ve ortam değişkenleri | 30 dk |
| **5. Özelleştirme** | Kendinize Göre Uyarlayın | Yapay zekâ aramasını, izlemeyi ve değerlendirmeyi etkinleştirin; senaryonuza göre özelleştirin | 45 dk |
| **6. Kaynakları Kaldırma** | Temizleme | Kaynakları güvenli biçimde sağlamadan kaldırın: `azd down --purge` | 15 dk |
| **7. Kapanış** | Sonraki Adımlar | Tamamladıklarınızı ve temel kavramları gözden geçirin, öğrenme yolculuğunuza devam edin | 15 dk |

**Atölye Akışı:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Atölyeye Başlarken
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Atölye Öğrenme Kazanımları
Atölyeyi tamamlayan katılımcılar:
- **Üretime Hazır Yapay Zekâ Uygulamaları Dağıtma**: AZD'yi Microsoft Foundry hizmetleriyle kullanma
- **Çok Aracılı Mimarilerde Uzmanlaşma**: Koordineli yapay zekâ aracı çözümlerini uygulama
- **Güvenlik En İyi Uygulamalarını Uygulama**: Kimlik doğrulama ve erişim denetimini yapılandırma
- **Ölçek için İyileştirme**: Uygun maliyetli ve yüksek performanslı dağıtımlar tasarlama
- **Dağıtımlarda Sorun Giderme**: Yaygın sorunları bağımsız olarak çözme

#### 📖 Atölye Kaynakları
- **🎥 Etkileşimli Kılavuz**: [Atölye Materyalleri](workshop/README.md) - Tarayıcı tabanlı öğrenme ortamı
- **📋 Modül Modül Talimatlar**:
  - [0. Giriş](workshop/docs/instructions/0-Introduction.md) - Atölyeye genel bakış ve hedefler
  - [1. Seçim](workshop/docs/instructions/1-Select-AI-Template.md) - Yapay zekâ şablonlarını bulma ve seçme
  - [2. Doğrulama](workshop/docs/instructions/2-Validate-AI-Template.md) - Şablonları dağıtma ve doğrulama
  - [3. Yapıyı Anlama](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Şablon mimarisini inceleme
  - [4. Yapılandırma](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml'de uzmanlaşma
  - [5. Özelleştirme](workshop/docs/instructions/5-Customize-AI-Template.md) - Senaryonuza göre özelleştirme
  - [6. Kaynakları Kaldırma](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Kaynakları temizleme
  - [7. Kapanış](workshop/docs/instructions/7-Wrap-up.md) - Gözden geçirme ve sonraki adımlar
- **🛠Yapay Zekâ Atölyesi Laboratuvarı**: [Yapay Zekâ Atölyesi Laboratuvarı](docs/chapter-02-ai-development/ai-workshop-lab.md) - Yapay zekâ odaklı alıştırmalar
- **💡 Hızlı Başlangıç**: [Atölye Kurulum Kılavuzu](workshop/README.md#browser-based-guide) - Ortam yapılandırması

**Şunlar için idealdir:**: Kurumsal eğitimler, üniversite dersleri, kişinin kendi hızında öğrenmesi ve geliştirici hızlandırma programları.

---

## 📖 Ayrıntılı İnceleme: AZD'nin Yetenekleri

Temel özelliklerin ötesinde AZD, üretim dağıtımları için güçlü özellikler sunar:

- **Şablon tabanlı dağıtımlar** - Yaygın uygulama kalıpları için önceden oluşturulmuş şablonları kullanın
- **Kod Olarak Altyapı** - Azure kaynaklarını Bicep veya Terraform kullanarak yönetin  
- **Entegre iş akışları** - Uygulamaları sorunsuzca sağlayın, dağıtın ve izleyin
- **Geliştirici dostu** - Geliştirici üretkenliği ve deneyimi için iyileştirilmiştir

### **AZD + Microsoft Foundry: Yapay Zekâ Dağıtımları için İdeal**

**Yapay Zekâ Çözümlerinde Neden AZD??** AZD, yapay zekâ geliştiricilerinin karşılaştığı başlıca zorlukları ele alır:

- **Yapay Zekâya Hazır Şablonlar** - Microsoft Foundry Modelleri, Azure AI Hizmetleri ve makine öğrenimi iş yükleri için önceden yapılandırılmış şablonlar
- **Güvenli Yapay Zekâ Dağıtımları** - Yapay zekâ hizmetleri, API anahtarları ve model uç noktaları için yerleşik güvenlik kalıpları  
- **Üretim Yapay Zekâsı Kalıpları** - Ölçeklenebilir ve uygun maliyetli yapay zekâ uygulaması dağıtımları için en iyi uygulamalar
- **Uçtan Uca Yapay Zekâ İş Akışları** - Model geliştirmeden, uygun izlemeyle üretime dağıtıma kadar
- **Maliyet Optimizasyonu** - Yapay zekâ iş yükleri için akıllı kaynak ayırma ve ölçeklendirme stratejileri
- **Microsoft Foundry Entegrasyonu** - Microsoft Foundry model kataloğuna ve uç noktalarına sorunsuz bağlantı

---

## 🎯 Şablon ve Örnek Kitaplığı

### Öne Çıkanlar: Microsoft Foundry Şablonları
**Yapay zekâ uygulamaları dağıtıyorsanız buradan başlayın!**

> **Not:** Bu şablonlar çeşitli yapay zekâ kalıplarını gösterir. Bazıları harici Azure Samples, diğerleri yerel uygulamalardır.

| Şablon | Bölüm | Karmaşıklık | Hizmetler | Tür |
|----------|---------|------------|----------|------|
| [**Yapay zekâ sohbetiyle başlama**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Bölüm 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Harici |
| [**Yapay zekâ aracılarıyla başlama**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bölüm 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Harici |
| [**Azure Search + OpenAI Demosu**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bölüm 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (varsayılan) + Storage | Harici |
| [**OpenAI Sohbet Uygulaması Hızlı Başlangıç**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bölüm 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Harici |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bölüm 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Harici |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Bölüm 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Harici |
| [**Retail Multi-Agent Solution**](examples/retail-scenario.md) | Bölüm 5 | ⭐⭐⭐⭐ | Önerilen mimari ve altyapı iskeleti; uygulamanın hayata geçirilmesi gerekir | **Yerel taslak** |

### Öne Çıkanlar: Eksiksiz Öğrenme Senaryoları
**Öğrenme bölümleriyle eşleştirilmiş, üretime hazır uygulama şablonları**

| Şablon | Öğrenme Bölümü | Karmaşıklık | Temel Öğrenme Konusu |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bölüm 2 | ⭐ | Temel yapay zekâ dağıtım kalıpları |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bölüm 2 | ⭐⭐ | Azure AI Search ile RAG uygulaması |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bölüm 2 | ⭐⭐ | Aracı destekli sohbet ve örneğe özgü değerlendirme testleri |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bölüm 5 | ⭐⭐⭐ | Aracı çerçevesi ve işlev çağırma |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Bölüm 8 | ⭐⭐⭐ | Kurumsal yapay zekâ orkestrasyonu |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Bölüm 5 | ⭐⭐⭐⭐ | Customer ve Inventory aracılarını içeren çok aracılı mimari |

### Örnek Türüne Göre Öğrenme

> **📌 Yerel ve Harici Örnekler:**  
> **Yerel Örnekler** (bu depoda) = Uygulama durumunu ve ön koşulları incelemek için örneğin README dosyasını kontrol edin
> **Harici Örnekler** (Azure Samples) = Bağlantısı verilen depoları klonlayın

#### Yerel Örnekler (Kullanıma Hazır)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - ARM altyapı iskeleti içeren mimari taslağı
  - Önerilen Customer ve Inventory aracı rolleri
  - İzleme, değerlendirme ve uygulama kodu uygulanmalı ve doğrulanmalıdır
  - Yalnızca kaynakları sağlamak, çalışan bir perakende uygulaması oluşturmaz

#### Yerel Örnekler - Container Uygulamaları (2-5. bölümler)
**Bu depodaki kapsamlı container dağıtım örnekleri:**
- [**Container App Örnekleri**](examples/container-app/README.md) - Container tabanlı dağıtımlar için eksiksiz kılavuz
  - [Basit Flask API](../../examples/container-app/simple-flask-api) - Sıfıra ölçeklendirme özellikli temel REST API
  - [Mikro hizmetler Mimarisi](../../examples/container-app/microservices) - İki hizmetli öğrenme örneği; üretim için sağlamlaştırma ayrıca yapılmalıdır
  - Hızlı Başlangıç, Üretim ve İleri Düzey dağıtım kalıpları
  - İzleme, güvenlik ve maliyet optimizasyonu kılavuzu

#### Harici Örnekler - Basit Uygulamalar (1-2. bölümler)
**Başlamak için bu Azure Samples depolarını klonlayın:**
- [Basit Web Uygulaması - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Temel dağıtım kalıpları
- [Statik Web Sitesi - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Statik içerik dağıtımı
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API dağıtımı

#### Harici Örnekler - Veritabanı Entegrasyonu (3-4. Bölümler)  
- [Veritabanı Uygulaması - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Veritabanı bağlantı kalıpları
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Sunucusuz veri iş akışı

#### Harici Örnekler - İleri Düzey Kalıplar (4-8. Bölümler)
- [Java Mikro Hizmetleri](https://github.com/Azure-Samples/java-microservices-aca-lab) - Çok hizmetli mimariler
- [Container Apps İşleri](https://github.com/Azure-Samples/container-apps-jobs) - Arka plan işlemleri  
- [Kurumsal ML İşlem Hattı](https://github.com/Azure/mlops-v2) - MLOps başvuru kalıpları; doğrudan kullanılabilir bir AZD şablonu değildir

### Harici Şablon Koleksiyonları
- [**Resmî AZD Şablon Galerisi**](https://azure.github.io/awesome-azd/) - Resmî ve topluluk şablonlarından seçilmiş koleksiyon
- [**Azure Developer CLI Şablonları**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn şablon belgeleri
- [**Örnekler Dizini**](examples/README.md) - Ayrıntılı açıklamalar içeren yerel öğrenme örnekleri

---

## 📚 Öğrenme Kaynakları ve Başvuru Materyalleri

### Hızlı Başvuru
- [**Komut Kopya Kağıdı**](resources/cheat-sheet.md) - Bölümlere göre düzenlenmiş temel azd komutları
- [**Sözlük**](resources/glossary.md) - Azure ve azd terminolojisi  
- [**SSS**](resources/faq.md) - Öğrenme bölümlerine göre düzenlenmiş sık sorulan sorular
- [**Çalışma Kılavuzu**](resources/study-guide.md) - Kapsamlı alıştırmalar

### Uygulamalı Atölyeler
- [**AI Atölye Laboratuvarı**](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI çözümlerinizi AZD ile dağıtılabilir hâle getirin (2-3 saat)
- [**Etkileşimli Atölye**](workshop/README.md) - MkDocs ve GitHub Codespaces ile 8 modüllü rehberli alıştırmalar
  - Şu sırayı izler: Giriş → Seçim → Doğrulama → Yapıyı Çözümleme → Yapılandırma → Özelleştirme → Kaynakları Kaldırma → Kapanış

### Harici Öğrenme Kaynakları
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Mimari Merkezi](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Fiyatlandırma Hesaplayıcısı](https://azure.microsoft.com/pricing/calculator/)
- [Azure Durumu](https://status.azure.com/)

### Düzenleyiciniz için AI Aracı Becerileri
- [**skills.sh üzerinde Microsoft Azure Becerileri**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, dağıtım, tanılama, maliyet optimizasyonu ve daha fazlası için 37 açık aracı becerisi. Bunları GitHub Copilot, Cursor, Claude Code veya desteklenen herhangi bir aracıya yükleyin:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Hızlı Sorun Giderme Kılavuzu

**Yeni başlayanların sık karşılaştığı sorunlar ve anında çözümleri:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" veya "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" veya "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" işlemi yarıda kalıyor</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" veya "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" veya ad çakışmaları</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Şablon dağıtımı çok uzun sürüyor</strong></summary>

**Normal bekleme süreleri:**
- Basit web uygulaması: 5-10 dakika
- Veritabanlı uygulama: 10-15 dakika
- AI uygulamaları: 15-25 dakika (OpenAI'nin sağlanması yavaş)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" veya "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Dağıtılan uygulamanın URL'si bulunamıyor</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Kapsamlı Sorun Giderme Kaynakları

- **Sık Karşılaşılan Sorunlar Kılavuzu:** [Ayrıntılı Çözümler](docs/chapter-07-troubleshooting/common-issues.md)
- **AI'ye Özgü Sorunlar:** [AI Sorun Giderme](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Hata Ayıklama Kılavuzu:** [Adım adım hata ayıklama](docs/chapter-07-troubleshooting/debugging.md)
- **Yardım Alın:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kursu Tamamlama ve Sertifikasyon

### İlerleme Takibi
Her bölümdeki öğrenme ilerlemenizi takip edin:

- [ ] **1. Bölüm**: Temeller ve Hızlı Başlangıç ✅
- [ ] **2. Bölüm**: AI Öncelikli Geliştirme ✅  
- [ ] **3. Bölüm**: Yapılandırma ve Kimlik Doğrulama ✅
- [ ] **4. Bölüm**: Kod Olarak Altyapı ve Dağıtım ✅
- [ ] **5. Bölüm**: Çok Aracılı AI Çözümleri ✅
- [ ] **6. Bölüm**: Dağıtım Öncesi Doğrulama ve Planlama ✅
- [ ] **7. Bölüm**: Sorun Giderme ve Hata Ayıklama ✅
- [ ] **8. Bölüm**: Üretim ve Kurumsal Kalıplar ✅

### Öğrenme Doğrulaması
Her bölümü tamamladıktan sonra bilginizi şu yollarla doğrulayın:
1. **Uygulamalı Alıştırma**: Bölümün uygulamalı dağıtımını tamamlayın
2. **Bilgi Kontrolü**: Bölümünüzün SSS kısmını gözden geçirin
3. **Topluluk Tartışması**: Deneyiminizi Azure Discord'da paylaşın
4. **Sonraki Bölüm**: Bir sonraki karmaşıklık düzeyine geçin

### Kursu Tamamlamanın Faydaları
Tüm bölümleri tamamladığınızda şunları kazanmış olacaksınız:
- **Üretim Deneyimi**: Gerçek AI uygulamalarını Azure'a dağıtmış olacaksınız
- **Profesyonel Beceriler**: Kurumsal kullanıma hazır dağıtım yetenekleri  
- **Toplulukta Tanınma**: Azure geliştirici topluluğunun etkin bir üyesi olacaksınız
- **Kariyer Gelişimi**: Talep gören AZD ve AI dağıtım uzmanlığı

---

## 🤝 Topluluk ve Destek

### Yardım ve Destek Alın
- **Teknik Sorunlar**: [Hataları bildirin ve özellik isteğinde bulunun](https://github.com/microsoft/azd-for-beginners/issues)
- **Öğrenmeyle İlgili Sorular**: [Microsoft Azure Discord Topluluğu](https://discord.gg/microsoft-azure) ve [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI'ye Özel Yardım**: Şu topluluğa katılın: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Belgeler**: [Resmî Azure Developer CLI belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord Topluluğundan Görüşler

**Topluluğun tartıştığı konular:**
- Çok hizmetli dağıtımlar, kimlik bilgisi yönetimi ve üretime hazırlık
- AI'ye özel şablonlar, sorun giderme kılavuzları ve en iyi uygulamalar

**Topluluğumuza katılarak şunları yapabilirsiniz::**
- AZD + AI deneyimlerinizi paylaşın ve yardım alın
- Yeni AI şablonlarının erken önizlemelerine erişin
- AI dağıtımıyla ilgili en iyi uygulamalara katkıda bulunun
- Gelecekteki AI + AZD özelliklerinin geliştirilmesini etkileyin

### Kursa Katkıda Bulunma
Katkılarınızı bekliyoruz! Lütfen ayrıntılar için [Katkıda Bulunma Kılavuzumuzu](CONTRIBUTING.md) okuyun:
- **İçerik İyileştirmeleri**: Mevcut bölümleri ve örnekleri geliştirin
- **Yeni Örnekler**: Gerçek dünya senaryoları ve şablonlar ekleyin  
- **Çeviri**: Çok dilli desteğin sürdürülmesine yardımcı olun
- **Hata Bildirimleri**: Doğruluğu ve açıklığı artırın
- **Topluluk Standartları**: Kapsayıcı topluluk yönergelerimize uyun

---

## 📄 Kurs Bilgileri

### Lisans
Bu proje MIT Lisansı altında lisanslanmıştır. Ayrıntılar için [LICENSE](../../LICENSE) dosyasına bakın.

### İlgili Microsoft Öğrenme Kaynakları

Ekibimiz başka kapsamlı öğrenme kursları da hazırlıyor:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![Yeni Başlayanlar için LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![Yeni Başlayanlar için LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![Yeni Başlayanlar için LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Aracılar
[![Yeni Başlayanlar için AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için AI Aracıları](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Üretken AI Serisi
[![Yeni Başlayanlar için Üretken AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Üretken AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Üretken AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Üretken AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Temel Öğrenme
[![Yeni Başlayanlar için ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Veri Bilimi](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Siber Güvenlik](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Yeni Başlayanlar için Web Geliştirme](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için XR Geliştirme](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot Serisi
[![AI Eşli Programlama için Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C için Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Macerası](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kurs Gezintisi

**🚀 Öğrenmeye Başlamaya Hazır mısınız?**

**Yeni Başlayanlar**: Şununla başlayın: [1. Bölüm: Temeller ve Hızlı Başlangıç](#-chapter-1-foundation--quick-start)  
**AI Geliştiricileri**: Şuraya geçin: [2. Bölüm: AI Öncelikli Geliştirme](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Deneyimli Geliştiriciler**: Şununla başlayın: [3. Bölüm: Yapılandırma ve Kimlik Doğrulama](#️-chapter-3-configuration--authentication)

**Sonraki Adımlar**: [1. Bölüme Başlayın - AZD Temelleri](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->