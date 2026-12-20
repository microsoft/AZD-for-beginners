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
[Arapça](../ar/README.md) | [Bengalce](../bn/README.md) | [Bulgarca](../bg/README.md) | [Burmaca (Myanmar)](../my/README.md) | [Çince (Basitleştirilmiş)](../zh-CN/README.md) | [Çince (Geleneksel, Hong Kong)](../zh-HK/README.md) | [Çince (Geleneksel, Makao)](../zh-MO/README.md) | [Çince (Geleneksel, Tayvan)](../zh-TW/README.md) | [Hırvatça](../hr/README.md) | [Çekçe](../cs/README.md) | [Danca](../da/README.md) | [Felemenkçe](../nl/README.md) | [Estonca](../et/README.md) | [Fince](../fi/README.md) | [Fransızca](../fr/README.md) | [Almanca](../de/README.md) | [Yunanca](../el/README.md) | [İbranice](../he/README.md) | [Hintçe](../hi/README.md) | [Macarca](../hu/README.md) | [Endonezce](../id/README.md) | [İtalyanca](../it/README.md) | [Japonca](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerce](../km/README.md) | [Korece](../ko/README.md) | [Litvanca](../lt/README.md) | [Malayca](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalce](../ne/README.md) | [Nijerya Pidgin İngilizcesi](../pcm/README.md) | [Norveççe](../no/README.md) | [Farsça (Farsi)](../fa/README.md) | [Lehçe](../pl/README.md) | [Portekizce (Brezilya)](../pt-BR/README.md) | [Portekizce (Portekiz)](../pt-PT/README.md) | [Pencapça (Gurmukhi)](../pa/README.md) | [Rumence](../ro/README.md) | [Rusça](../ru/README.md) | [Sırpça (Kiril)](../sr/README.md) | [Slovakça](../sk/README.md) | [Slovence](../sl/README.md) | [İspanyolca](../es/README.md) | [Svahili](../sw/README.md) | [İsveççe](../sv/README.md) | [Tagalogca (Filipince)](../tl/README.md) | [Tamilce](../ta/README.md) | [Teluguca](../te/README.md) | [Tayca](../th/README.md) | [Türkçe](./README.md) | [Ukraynaca](../uk/README.md) | [Urduca](../ur/README.md) | [Vietnamca](../vi/README.md)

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
> Böylece kursu tamamlamak için gereken her şeyi çok daha hızlı indirebilirsiniz.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 azd'de Bugün Neler Yeni

> **Örnek doğrulama temel durumu (2026-12-10):** En son kararlı çekirdek sürümü:
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Bu sürüm, ortam değişkeni değiştirme işlemini tırnak işaretlerini, ters eğik çizgileri
> ve Bicep/Terraform parametrelerindeki yeni satırları koruyacak şekilde değiştirir. Mevcut işlem hatlarında yeniden çalıştırılması gereken komut:
> `azd pipeline config` ve oluşturulan değişiklikleri gözden geçirin. Yeni
> `azd infra generate` uzantı sağlayıcısı desteği hâlâ **önizleme aşamasındadır**.
> Gerçekte nelerin kontrol edildiğini görmek için [örnek doğrulama kaydına](examples/VALIDATION.md) bakın;
> bir sürüm incelemesi, buluta dağıtımın başarılı olduğunun kanıtı değildir.

### Aralık ayı örnek kontrolleri öğreniminiz açısından ne anlama geliyor?

Şunlarla başlayın: [dört yerel uygulama örneği](examples/README.md). Bu örneklerin
tarihli, Azure destekli doğrulama kanıtları vardır. Perakende envanteri ve embedding çağrıları
da başarılı oldu, ancak çok bölgeli perakende dağıtımının tamamı hâlâ engelleniyor;
kapsayıcıları çalışan bir çok aracılı uygulama değil, yer tutuculardır.

Bookworm tabanlı tam [dev-container imajı](docs/chapter-01-foundation/dev-containers.md)
derleniyor. Varsayılan oluşturma sonrası işlem, doğrulama ağında herkese açık PyPI TLS hatalarıyla karşılaştı;
açıkça belirtilen, sertifikası doğrulanmış bir yansı sunucu kurulumu tamamladı. Sabitlenmiş on
harici depoda 20 bileşen derleme/test kontrolünden 11'i tamamlandı ve dokuzu
hâlâ engelleniyor. Bu sonuçlar, harici Azure dağıtımlarını doğrulamaz.
Alıştırma yolu için [çalışma kılavuzunu](resources/study-guide.md) ve kesin kanıtlar ile sınırlamalar için
[doğrulama kaydını](examples/VALIDATION.md) kullanın.

> 📌 **Foundry GA güncellemesi (2026-11-09):** Şu paketin **`microsoft.foundry` 1.0 sürümü genel kullanıma sunuldu**, duyuru tarihi: [5 Kasım 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Şunu kullanın: **`azd >= 1.37.0`** ve şu komutla yükleyin: `azd ext install microsoft.foundry`. Kurulum, yerel test ve dağıtım için [barındırılan aracı izlenecek yolunu](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) izleyin. Bu güncelleme, canlı bir Azure dağıtımına değil, yayımlanmış rehberliğe dayanmaktadır; paketin genel kullanıma sunulması, tüm isteğe bağlı özelliklerin, uzantıların veya SDK'ların genel kullanıma sunulduğu anlamına gelmez.

Azure Developer CLI, desteklenen barındırma ortamları, şablonlar ve uzantılar aracılığıyla web uygulamaları, API'ler ve yapay zekâ aracıları dâhil birçok uygulama türünü destekler.

Bunun sizin için anlamı:

- **Foundry geliştirme için genel kullanıma sunulmuş bir paket.** `microsoft.foundry` agents, projects ve Agent Inspector dâhil yedi temel uzantıyı yükler. Aracı kodu ve dağıtım ayarları şu dosyada bir arada kalır: `azure.yaml`.
- **Yerel olarak test edin, ardından kodunuzu dağıtın.** Yerel istekleri ve yanıtları incelemek için şunları kullanın: `azd ai agent init --deploy-mode code`, `azd provision`ve `azd ai agent run` . Ardından şu komutu kullanın: `azd deploy` . Böylece yerel bir kapsayıcı derlemesi yapmadan Foundry'de uzaktan derleme yapabilirsiniz.
- **Kaliteyi ayrı olarak ölçün.** Şunu yükleyin: **`azure.ai.evaluations`** . Bu uzantı şu işlemler içindir: `azd ai eval generate`, `init`ve `run start`; pakete dâhil değildir. İncelenmiş veri kümelerini ve değerlendirme ölçütlerini kodunuzla birlikte tutun. Eski projelerde şu kılavuz izlenmelidir: [değerlendirme ve optimizasyon geçiş kılavuzu](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Yapılandırmayı CI/CD'de yeniden kullanın.** Başarılı bir `azd up`işleminden sonra şu komutla bir işlem hattı yapılandırın: `azd pipeline config`. Paketi çalıştırıcıya yükleyin ve oluşturulan kimlik doğrulama ve ortam ayarlarını koruyun.
- **Günlük temel işlemlerde daha fazla kolaylık.** Son sürümlerde `azd init` idempotent hâle getirildi (yeniden çalıştırılması güvenli), şu komutun `azd auth login` eski belirteçleri otomatik olarak temizlemesi sağlandı ve kullanıcı dostu bir `azd tool` ilk çalıştırma kurulum istemi eklendi.
- **Temel iş akışı değişmedi.** Yapılacaklar uygulaması, mikro hizmet veya çok aracılı bir yapay zekâ çözümü dağıtıyor olsanız da komutlar aynıdır.

> **Aspire kullanıcıları için not:** Microsoft artık üründen yalnızca şu adla bahsediyor: **Aspire** (önceden ".NET Aspire"). azd'nin Aspire desteği değişmedi; yalnızca adı güncellendi.

Daha önce azd kullandıysanız yapay zekâ desteği ayrı bir araç veya ileri düzey bir yol değil, doğal bir uzantıdır. Sıfırdan başlıyorsanız her şey için çalışan tek bir iş akışı öğreneceksiniz.

---

## 🚀 Azure Developer CLI nedir (azd)?

**Azure Developer CLI (azd)** uygulamaları Azure'a dağıtmayı kolaylaştıran, geliştirici dostu bir komut satırı aracıdır. Onlarca Azure kaynağını elle oluşturup birbirine bağlamak yerine, uygulamaların tamamını tek bir komutla dağıtabilirsiniz.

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

Şablon, uygulama ve altyapı yapılandırmasını sağlar. Başarılı bir dağıtım için yine de desteklenen hizmetler/modeller, yeterli kota ve izinler, doğru girdiler ve dağıtılan uygulamanın doğrulanması gerekir. `azd up` bir şablonu otomatik olarak güvenli, uyumlu veya üretime hazır hâle getirmez.

---

## ❓ Azure Developer CLI ve Azure CLI: Aralarındaki Fark Nedir?

Bu, yeni başlayanların en sık sorduğu sorudur. İşte basit yanıtı:

| Özellik | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Amaç** | Tek tek Azure kaynaklarını yönetmek | Uygulamaların tamamını dağıtmak |
| **Yaklaşım** | Altyapı odaklı | Uygulama odaklı |
| **Örnek** | `az webapp create --name myapp...` | `azd up` |
| **Öğrenme Eğrisi** | Azure hizmetlerini bilmek gerekir | Uygulamanızı bilmeniz yeterlidir |
| **En Uygun Kullanım** | DevOps, altyapı | Geliştiriciler, prototip oluşturma |

### Basit Bir Benzetme

- **Azure CLI** bir ev inşa etmek için gereken tüm araçlara sahip olmak gibidir: çekiçler, testereler, çiviler. Her şeyi inşa edebilirsiniz, ancak inşaattan anlamanız gerekir.
- **Azure Developer CLI** bir müteahhit tutmak gibidir: Ne istediğinizi anlatırsınız, inşaatı o halleder.

### Hangisi Ne Zaman Kullanılır?

| Senaryo | Bunu Kullanın |
|----------|----------|
| "Web uygulamamı hızlıca dağıtmak istiyorum" | `azd up` |
| "Yalnızca bir depolama hesabı oluşturmam gerekiyor" | `az storage account create` |
| "Eksiksiz bir yapay zekâ uygulaması geliştiriyorum" | `azd init --template azure-search-openai-demo` |
| "Belirli bir Azure kaynağında hata ayıklamam gerekiyor" | `az resource show` |
| "Yapılandırdığım üretim ortamına dağıtım yapmak istiyorum" | Şu komuttan önce yapılandırmayı, erişimi, maliyeti ve operasyonel kontrol noktalarını gözden geçirin: `azd up --environment production` |

### Birlikte Çalışırlar!

AZD ve Azure CLI ayrı kimlik doğrulama ve yapılandırma kullanır. AZD için şunu kullanın: `azd auth login` . Bir kanca veya tanılama komutu açıkça Azure CLI gerektirdiğinde ise şunu kullanın: `az login` . İkisini de kullanabilirsiniz:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD'de Şablonlar Bulun

Sıfırdan başlamayın! **Awesome AZD** dağıtıma hazır şablonlardan oluşan topluluk koleksiyonudur:

| Kaynak | Açıklama |
|----------|-------------|
| 🔗 [**Awesome AZD Galerisi**](https://azure.github.io/awesome-azd/) | Tek tıkla dağıtılabilen 200'den fazla şablona göz atın |
| 🔗 [**Şablon Gönderin**](https://github.com/Azure/awesome-azd/issues) | Kendi şablonunuzu toplulukla paylaşın |
| 🔗 [**GitHub Deposu**](https://github.com/Azure/awesome-azd) | Yıldız verin ve kaynak kodunu inceleyin |

### Awesome AZD'deki Popüler Yapay Zekâ Şablonları

Her şablonu kendine ait boş bir dizinde seçin; aşağıdaki komutlar alternatiflerdir. Sondaki `.` bu dizini başlatır.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3 Adımda Başlangıç

Başlamadan önce, makinenizin dağıtmak istediğiniz şablon için hazır olduğundan emin olun:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Gerekli kontrollerden herhangi biri başarısız olursa önce sorunu giderin, ardından hızlı başlangıca devam edin.

### 1. Adım: AZD'yi yükleyin (2 dakika)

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

### 2. Adım: AZD için kimlik doğrulaması yapın

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Hangisine ihtiyacınız olduğundan emin değilseniz şu bölümdeki eksiksiz kurulum akışını izleyin: [Yükleme ve Kurulum](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3&#46; Adım&#58; İlk Uygulamanızı Dağıtın

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Beklenen&#58; HTTP 200 ve `"status": "healthy"`&#46; Dağıtımın tamamlandığını belirten bir ileti
tek başına uygulamanın çalıştığını kanıtlamaz&#46; Eski `todo-nodejs-mongo`
şablon arşivlendi; bu hızlı başlangıç için bakımı sürdürülen yerel örneği kullanın&#46;

### Temizleme (Unutmayın!)

```bash
# Review the resources before confirming their removal
azd down
```

Temizleme işlemini seçilen örnek dizininden çalıştırın ve onaylamadan önce ortamı
ve kaynak grubunu dikkatlice inceleyin&#46; Azure&#39;da kaldırma işlemini doğrulayın; gönderilmiş bir
silme isteği, silme işleminin tamamlandığı anlamına gelmez&#46; Yeniden kullanılan Foundry kaynakları ve perakende ARM
dağıtımları için ayrıca [temizleme incelemesi](examples/README.md#cleanup).
Kimlik bilgilerini, özel hesap/kaynak tanımlayıcılarını ve ortam dökümlerini
commit&#39;lere, sorun bildirimlerine ve çekme isteklerine eklemeyin&#46;

---

## 📚 Bu Kursu Kullanma

Bu kurs, **aşamalı öğrenme** için tasarlanmıştır; kendinizi rahat hissettiğiniz yerden başlayıp ilerleyin&#58;

| Deneyiminiz | Buradan Başlayın |
|-----------------|------------|
| **Azure&#39;da tamamen yeniyim** | [Bölüm 1&#58; Temel Bilgiler](#-chapter-1-foundation--quick-start) |
| **Azure&#39;ı biliyorum, AZD&#39;yi yeni öğreniyorum** | [Bölüm 1&#58; Temel Bilgiler](#-chapter-1-foundation--quick-start) |
| **Yapay zekâ uygulamaları dağıtmak istiyorum** | [Bölüm 2&#58; Yapay Zekâ Odaklı Geliştirme](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Uygulamalı çalışma istiyorum** | [🎓 Etkileşimli Atölye](workshop/README.md) &#45; 3&#45;4 saatlik rehberli laboratuvar |
| **Üretim ortamı kalıplarına ihtiyacım var** | [Bölüm 8&#58; Üretim ve Kurumsal Kullanım](#-chapter-8-production--enterprise-patterns) |

### Hızlı Kurulum

1. **Bu Depoyu Fork Edin**: [![GitHub çatalları](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klonlayın**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Yardım Alın**: [Azure Discord Topluluğu](https://discord.com/invite/ByRwuEEgH4)

> **Yerel Olarak Klonlamayı Tercih Ediyorsanız?**

> Bu depoda indirme boyutunu önemli ölçüde artıran 50&#39;den fazla dil çevirisi bulunur&#46; Çeviriler olmadan klonlamak için seyrek ödeme alma özelliğini kullanın&#58;
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Böylece kursu tamamlamak için gereken her şeyi çok daha hızlı bir indirmeyle elde edersiniz&#46;


## Kursa Genel Bakış

Azure Developer CLI&#39;ı öğrenin (azd) aşamalı öğrenme için tasarlanmış bölümler aracılığıyla&#46; **Microsoft Foundry tümleştirmesiyle yapay zekâ uygulamalarının dağıtımına özel odak.**

### Bu Kurs Modern Geliştiriciler İçin Neden Önemli?

Yapay zekâ iş yükleri dağıtan geliştiriciler genellikle şu konularda rehberliğe ihtiyaç duyar&#58;
- Karmaşık, birden çok hizmet içeren yapay zekâ mimarileri
- Üretim ortamında yapay zekâ dağıtımı için en iyi uygulamalar  
- Azure AI hizmetlerinin tümleştirilmesi ve yapılandırılması
- Yapay zekâ iş yükleri için maliyet iyileştirmesi
- Yapay zekâya özgü dağıtım sorunlarını giderme

### Öğrenme Hedefleri

Bu yapılandırılmış kursu tamamlayarak şunları yapabileceksiniz&#58;
- **AZD Temellerinde Uzmanlaşın**: Temel kavramlar, yükleme ve yapılandırma
- **Yapay Zekâ Uygulamaları Dağıtın**: AZD&#39;yi Microsoft Foundry hizmetleriyle kullanın
- **Kod Olarak Altyapı Uygulayın**: Bicep şablonlarıyla Azure kaynaklarını yönetin
- **Dağıtım Sorunlarını Giderin**: Yaygın sorunları çözün ve hataları ayıklayın
- **Üretim İçin İyileştirin**: Güvenlik, ölçeklendirme, izleme ve maliyet yönetimi
- **Çok Aracılı Çözümler Oluşturun**: Karmaşık yapay zekâ mimarilerini dağıtın

## Başlamadan Önce&#58; Hesaplar, Erişim ve Varsayımlar

1&#46; Bölüme başlamadan önce aşağıdakilerin hazır olduğundan emin olun&#46; Bu kılavuzun ilerleyen bölümlerindeki yükleme adımlarında bu temel hazırlıkların tamamlandığı varsayılır&#46;

- **Bir Azure aboneliği**: İş yerinizdeki mevcut bir aboneliği veya kendi hesabınızı kullanabilir ya da başlamak için bir [ücretsiz deneme](https://aka.ms/azurefreetrial) oluşturabilirsiniz&#46;
- **Azure kaynakları oluşturma izni**: Çoğu alıştırma için hedef abonelik veya kaynak grubu üzerinde en azından **Katkıda Bulunan** erişimine sahip olmanız gerekir&#46; Bazı bölümlerde kaynak grupları, yönetilen kimlikler ve RBAC atamaları oluşturabileceğiniz de varsayılabilir&#46;
- [**Bir GitHub hesabı**](https://github.com)&#58; Bu hesap depoyu çatallamak, kendi değişikliklerinizi izlemek ve atölye için GitHub Codespaces kullanmak açısından faydalıdır&#46;
- **Şablon çalışma zamanı önkoşulları**: Bazı şablonlar Node&#46;js, Python, Java veya Docker gibi yerel araçlar gerektirir&#46; Eksik araçları önceden belirlemek için başlamadan önce kurulum doğrulayıcısını çalıştırın&#46;
- **Temel terminal bilgisi**: Uzman olmanız gerekmez, ancak aşağıdaki gibi komutları çalıştırma konusunda rahat olmalısınız&#58; `git clone`, `azd auth login`, ve `azd up`.

> **Kurumsal abonelikte çalışma?**
> Azure ortamınız bir yönetici tarafından yönetiliyorsa kullanmayı planladığınız abonelikte veya kaynak grubunda kaynak dağıtabildiğinizi önceden doğrulayın&#46; Dağıtamıyorsanız başlamadan önce bir korumalı alan aboneliği veya Katkıda Bulunan erişimi isteyin&#46;

> **Azure&#39;da Yeniyseniz?**
> Alıştırmaları kiracı düzeyindeki onayları beklemeden baştan sona tamamlayabilmek için kendi Azure deneme veya kullandıkça öde aboneliğinizle https://aka.ms/azurefreetrial başlayın&#46;

## 🗺️ Kurs Haritası&#58; Bölümlere Göre Hızlı Gezinme

Her bölümde öğrenme hedefleri, hızlı başlangıçlar ve alıştırmalar içeren özel bir README bulunur&#58;

| Bölüm | Konu | Dersler | Süre | Karmaşıklık |
|---------|-------|---------|----------|------------|
| **[Bölüm 1&#58; Temel Bilgiler](docs/chapter-01-foundation/README.md)** | Başlarken | [AZD Temelleri](docs/chapter-01-foundation/azd-basics.md) &#124; [Yükleme](docs/chapter-01-foundation/installation.md) &#124; [İlk Proje](docs/chapter-01-foundation/first-project.md) | 30&#45;45 dk | ⭐ |
| **[Bölüm 2&#58; Yapay Zekâ Geliştirme](docs/chapter-02-ai-development/README.md)** | Yapay Zekâ Öncelikli Uygulamalar | [Foundry Tümleştirmesi](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Yapay Zekâ Aracıları](docs/chapter-02-ai-development/agents.md) &#124; [Model Dağıtımı](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Atölye](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1&#45;2 saat | ⭐⭐ |
| **[Bölüm 3&#58; Yapılandırma](docs/chapter-03-configuration/README.md)** | Kimlik Doğrulama ve Güvenlik | [Yapılandırma](docs/chapter-03-configuration/configuration.md) &#124; [Kimlik Doğrulama ve Güvenlik](docs/chapter-03-configuration/authsecurity.md) | 45&#45;60 dk | ⭐⭐ |
| **[Bölüm 4&#58; Altyapı](docs/chapter-04-infrastructure/README.md)** | IaC ve Dağıtım | [Dağıtım Kılavuzu](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Sağlama](docs/chapter-04-infrastructure/provisioning.md) | 1&#45;1,5 saat | ⭐⭐⭐ |
| **[Bölüm 5&#58; Çoklu Aracı](docs/chapter-05-multi-agent/README.md)** | Yapay Zekâ Aracısı Çözümleri | [Perakende Senaryosu](examples/retail-scenario.md) &#124; [Koordinasyon Kalıpları](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2&#45;3 saat | ⭐⭐⭐⭐ |
| **[Bölüm 6&#58; Dağıtım Öncesi](docs/chapter-06-pre-deployment/README.md)** | Planlama ve Doğrulama | [Ön Kontroller](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapasite Planlaması](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU Seçimi](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 saat | ⭐⭐ |
| **[Bölüm 7&#58; Sorun Giderme](docs/chapter-07-troubleshooting/README.md)** | Hata Ayıklama ve Düzeltme | [Yaygın Sorunlar](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Hata Ayıklama](docs/chapter-07-troubleshooting/debugging.md) &#124; [Yapay Zekâ Sorunları](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1&#45;1,5 saat | ⭐⭐ |
| **[Bölüm 8&#58; Üretim](docs/chapter-08-production/README.md)** | Kurumsal Kalıplar | [Üretim Uygulamaları](docs/chapter-08-production/production-ai-practices.md) | 2&#45;3 saat | ⭐⭐⭐⭐ |
| **[🎓 Atölye](workshop/README.md)** | Uygulamalı Laboratuvar | [Giriş](workshop/docs/instructions/0-Introduction.md) &#124; [Seçim](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Doğrulama](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Yapılandırmayı Çözümleme](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Yapılandırma](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Özelleştirme](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Kaynakları Kaldırma](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Kapanış](workshop/docs/instructions/7-Wrap-up.md) | 3&#45;4 saat | ⭐⭐ |

**Kursun Toplam Süresi:** ~10&#45;14 saat | **Beceri İlerlemesi:** Başlangıç → Üretime Hazır

---

## 📚 Öğrenme Bölümleri

*Deneyim düzeyinize ve hedeflerinize göre öğrenme yolunuzu seçin*

### 🚀 Bölüm 1&#58; Temel Bilgiler ve Hızlı Başlangıç
**Önkoşullar**: Azure aboneliği, temel komut satırı bilgisi  
**Süre**: 30&#45;45 dakika  
**Karmaşıklık**: ⭐

#### Öğrenecekleriniz
- Azure Developer CLI&#39;ın temel bilgilerini anlama
- AZD&#39;yi platformunuza yükleme
- İlk başarılı dağıtımınız

#### Öğrenme Kaynakları
- **🎯 Buradan Başlayın**: [Azure Developer CLI nedir?](#-what-is-azure-developer-cli-azd)
- **📖 Kuram**: [AZD Temelleri](docs/chapter-01-foundation/azd-basics.md) &#45; Temel kavramlar ve terminoloji
- **⚙️ Kurulum**: [Yükleme ve Kurulum](docs/chapter-01-foundation/installation.md) &#45; Platforma özgü kılavuzlar
- **🛠️ Uygulamalı**: [İlk Projeniz](docs/chapter-01-foundation/first-project.md) &#45; Adım adım öğretici
- **📋 Hızlı Başvuru**: [Komut Kısa Başvuru Kılavuzu](resources/cheat-sheet.md)

#### Uygulamalı Alıştırmalar
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Bölümün Kazanımı**: AZD&#39;yi kullanarak Azure&#39;a basit bir web uygulamasını başarıyla dağıtma

**✅ Başarı Doğrulaması:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Harcanacak Süre:** 30&#45;45 dakika  
**📈 Bölüm Sonundaki Beceri Düzeyi:** Temel uygulamaları bağımsız olarak dağıtabilir

---

### 🤖 Bölüm 2&#58; Yapay Zekâ Odaklı Geliştirme (Yapay Zekâ Geliştiricileri İçin Önerilir)
**Önkoşullar**: Bölüm 1 tamamlanmış olmalı  
**Süre**: 1&#45;2 saat  
**Karmaşıklık**: ⭐⭐

#### Öğrenecekleriniz
- Microsoft Foundry&#39;nin AZD ile tümleştirilmesi
- Yapay zekâ destekli uygulamaların dağıtılması
- Yapay zekâ hizmeti yapılandırmalarının anlaşılması

#### Öğrenme Kaynakları
- **🎯 Buradan Başlayın**: [Microsoft Foundry Tümleştirmesi](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Yapay Zekâ Aracıları**: [Yapay Zekâ Aracıları Kılavuzu](docs/chapter-02-ai-development/agents.md) &#45; AZD ile akıllı aracılar dağıtma
- **📖 Kalıplar**: [Yapay Zekâ Modeli Dağıtımı](docs/chapter-02-ai-development/ai-model-deployment.md) &#45; Yapay zekâ modellerini dağıtma ve yönetme
- **🛠️ Atölye**: [Yapay Zekâ Atölyesi Laboratuvarı](docs/chapter-02-ai-development/ai-workshop-lab.md) &#45; Yapay zekâ çözümlerinizi AZD&#39;ye hazır hâle getirme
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

**📊 Harcanacak Süre:** 1&#45;2 saat  
**📈 Bölüm Sonundaki Beceri Düzeyi:** Yapay zekâ öğrenme uygulamalarını dağıtabilir ve üretime hazır hâle getirmek için gereken ek gereksinimleri belirleyebilir
**💰 Maliyet Farkındalığı:** Anlayın $80-150/aylık geliştirme maliyetini, $300-3500/aylık üretim maliyetini

#### 💰 Yapay Zekâ Dağıtımlarının Maliyetini Değerlendirme

**Geliştirme Ortamı (Tahmini $80-150/ay):**
- Microsoft Foundry Modelleri (Kullandıkça öde): $0-50/ay (belirteç kullanımına göre)
- AI Search (Temel katman): $75/ay
- Container Apps (Tüketim): $0-20/ay
- Depolama (Standart): $1-5/ay

**Üretim Ortamı (Tahmini $300-3,500+/ay):**
- Microsoft Foundry Modelleri (Tutarlı performans için PTU): $3,000+/ay VEYA yüksek hacimde kullandıkça öde
- AI Search (Standart katman): $250/ay
- Container Apps (Özel): $50-100/ay
- Application Insights: $5-50/ay
- Depolama (Premium): $10-50/ay

**💡 Maliyet İyileştirme İpuçları:**
- Model çıkarım fiyatlarını ve hesaba özgü kredileri kontrol edin; Azure OpenAI tüm kullanıcılar için geçerli aylık 50&#46;000 belirteçlik ücretsiz kullanım hakkı sunmaz
- Artık gerekmediğinde kaynakları silmek için `azd down` komutunu çalıştırın; önce seçili ortamı gözden geçirin
- Tüketime dayalı faturalandırmayla başlayın, PTU&#39;ya yalnızca üretim için yükseltin
- Planlanan altyapıyı incelemek için `azd provision --preview` komutunu kullanın, ardından oluşacak kaynakların fiyatını Azure Fiyatlandırma Hesaplayıcısı&#39;nda hesaplayın
- Otomatik ölçeklendirmeyi etkinleştirin&#58; yalnızca gerçek kullanım için ödeme yapın

**Maliyet İzleme:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Bölüm 3&#58; Yapılandırma ve Kimlik Doğrulama
**Önkoşullar**: Bölüm 1 tamamlanmış olmalı  
**Süre**: 45&#45;60 dakika  
**Karmaşıklık**: ⭐⭐

#### Öğrenecekleriniz
- Ortam yapılandırması ve yönetimi
- Kimlik doğrulama ve güvenlik için en iyi uygulamalar
- Kaynakları adlandırma ve düzenleme

#### Öğrenme Kaynakları
- **📖 Yapılandırma**: [Yapılandırma Kılavuzu](docs/chapter-03-configuration/configuration.md) - Ortam kurulumu
- **🔐 Güvenlik**: [Kimlik doğrulama yöntemleri ve yönetilen kimlik](docs/chapter-03-configuration/authsecurity.md) - Kimlik doğrulama yöntemleri
- **📝 Örnekler**: [Veritabanı Uygulaması Örneği](examples/database-app/README.md) - AZD veritabanı örnekleri

#### Uygulamalı Alıştırmalar
- Birden çok ortam yapılandırma (dev, staging, prod)
- Yönetilen kimlik doğrulamayı ayarlama
- Ortama özel yapılandırmalar uygulama

**💡 Bölümün Kazanımı**: Uygun kimlik doğrulama ve güvenlikle birden çok ortamı yönetme

---

### 🏗️ Bölüm 4: Altyapı Kodu ve Dağıtım
**Ön koşullar**: 1-3. bölümler tamamlanmış olmalı  
**Süre**: 1-1,5 saat  
**Karmaşıklık**: ⭐⭐⭐

#### Öğrenecekleriniz
- Gelişmiş dağıtım yöntemleri
- Bicep ile Altyapı Kodu
- Kaynak sağlama stratejileri

#### Öğrenme Kaynakları
- **📖 Dağıtım**: [Dağıtım Kılavuzu](docs/chapter-04-infrastructure/deployment-guide.md) - Eksiksiz iş akışları
- **🏗️ Kaynak Sağlama**: [Kaynakları Sağlama](docs/chapter-04-infrastructure/provisioning.md) - Azure kaynak yönetimi
- **📝 Örnekler**: [Container App Örneği](../../examples/container-app) - Konteyner tabanlı dağıtımlar

#### Uygulamalı Alıştırmalar
- Özel Bicep şablonları oluşturma
- Birden çok hizmet içeren uygulamalar dağıtma
- Mavi-yeşil dağıtım stratejileri uygulama

**💡 Bölümün Kazanımı**: Özel altyapı şablonları kullanarak karmaşık, çok hizmetli uygulamalar dağıtma

---

### 🎯 Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri (İleri Düzey)
**Ön koşullar**: 1-2. bölümler tamamlanmış olmalı  
**Süre**: 2-3 saat  
**Karmaşıklık**: ⭐⭐⭐⭐

#### Öğrenecekleriniz
- Çoklu aracı mimarisi yöntemleri
- Aracı düzenleme ve koordinasyon
- Üretime hazır yapay zekâ dağıtımları

#### Öğrenme Kaynakları
- **🤖 Öne Çıkan Tasarım**: [Perakende Çoklu Aracı Çözümü](examples/retail-scenario.md) - Mimari taslağıdır, eksiksiz bir uygulama değildir
- **🛠️ ARM Şablonları**: [ARM Şablon Paketi](../../examples/retail-multiagent-arm-template) - Altyapı iskeleti; ön koşulları ve eksik uygulama bileşenlerini gözden geçirin
- **📖 Mimari**: [Çoklu aracı koordinasyon yöntemleri](docs/chapter-06-pre-deployment/coordination-patterns.md) - Yöntemler

#### Uygulamalı Alıştırmalar
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Bölümün Kazanımı**: Çoklu aracı tasarımını anlamak ve altyapı iskeletinin ötesinde gereken uygulama, doğrulama ve operasyon çalışmalarını belirlemek

---

### 🔍 Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama
**Ön koşullar**: 4. bölüm tamamlanmış olmalı  
**Süre**: 1 saat  
**Karmaşıklık**: ⭐⭐

#### Öğrenecekleriniz
- Kapasite planlaması ve kaynak doğrulaması
- SKU seçme stratejileri
- Ön kontroller ve otomasyon

#### Öğrenme Kaynakları
- **📊 Planlama**: [Kapasite Planlaması](docs/chapter-06-pre-deployment/capacity-planning.md) - Kaynak doğrulaması
- **💰 Seçim**: [SKU Seçimi](docs/chapter-06-pre-deployment/sku-selection.md) - Uygun maliyetli seçenekler
- **✅ Doğrulama**: [Ön Kontroller](docs/chapter-06-pre-deployment/preflight-checks.md) - Otomatikleştirilmiş betikler

#### Uygulamalı Alıştırmalar
- Kapasite doğrulama betiklerini çalıştırma
- Maliyet için SKU seçimlerini iyileştirme
- Dağıtım öncesi otomatik kontroller uygulama

**💡 Bölümün Kazanımı**: Dağıtımları yürütmeden önce doğrulama ve iyileştirme

---

### 🚨 Bölüm 7: Sorun Giderme ve Hata Ayıklama
**Ön koşullar**: Herhangi bir dağıtım bölümü tamamlanmış olmalı  
**Süre**: 1-1,5 saat  
**Karmaşıklık**: ⭐⭐

#### Öğrenecekleriniz
- Sistematik hata ayıklama yaklaşımları
- Yaygın sorunlar ve çözümleri
- Yapay zekâya özgü sorun giderme

#### Öğrenme Kaynakları
- **🔧 Yaygın Sorunlar**: [Yaygın Sorunlar](docs/chapter-07-troubleshooting/common-issues.md) - SSS ve çözümler
- **🕵️ Hata Ayıklama**: [Hata Ayıklama Kılavuzu](docs/chapter-07-troubleshooting/debugging.md) - Adım adım stratejiler
- **🤖 Yapay Zekâ Sorunları**: [Yapay Zekâya Özgü Sorun Giderme](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Yapay zekâ hizmeti sorunları

#### Uygulamalı Alıştırmalar
- Dağıtım hatalarını teşhis etme
- Kimlik doğrulama sorunlarını çözme
- Yapay zekâ hizmeti bağlantısını hata ayıklama

**💡 Bölümün Kazanımı**: Yaygın dağıtım sorunlarını bağımsız olarak teşhis edip çözme

---

### 🏢 Bölüm 8: Üretim ve Kurumsal Yöntemler
**Ön koşullar**: 1-4. bölümler tamamlanmış olmalı  
**Süre**: 2-3 saat  
**Karmaşıklık**: ⭐⭐⭐⭐

#### Öğrenecekleriniz
- Üretim dağıtım stratejileri
- Kurumsal güvenlik yöntemleri
- İzleme ve maliyet iyileştirme

#### Öğrenme Kaynakları
- **🏭 Üretim**: [Üretim Yapay Zekâsı için En İyi Uygulamalar](docs/chapter-08-production/production-ai-practices.md) - Kurumsal yöntemler
- **📝 Örnekler**: [Mikro hizmetler örneği](../../examples/microservices) - Karmaşık mimariler
- **📊 İzleme**: [Application Insights tümleştirmesi](docs/chapter-06-pre-deployment/application-insights.md) - İzleme

#### Uygulamalı Alıştırmalar
- Kurumsal güvenlik yöntemleri uygulama
- Kapsamlı izleme ayarlama
- Uygun yönetişimle üretime dağıtma

**💡 Bölümün Kazanımı**: Tüm üretim özelliklerine sahip, kurumsal kullanıma hazır uygulamalar dağıtma

---

## 🎓 Atölye Genel Bakışı: Uygulamalı Öğrenme Deneyimi

> **⚠️ ATÖLYE DURUMU: Geliştirme Aşamasında**  
> Atölye materyalleri şu anda geliştiriliyor ve iyileştiriliyor. Temel modüller işlevsel, ancak bazı gelişmiş bölümler henüz tamamlanmadı. Tüm içeriği tamamlamak için aktif olarak çalışıyoruz. [İlerlemeyi takip et →](workshop/README.md)

### Etkileşimli Atölye Materyalleri
**Tarayıcı tabanlı araçlar ve yönlendirmeli alıştırmalarla kapsamlı uygulamalı öğrenme**

Atölye materyallerimiz, yukarıdaki bölümlere dayalı müfredatı tamamlayan yapılandırılmış ve etkileşimli bir öğrenme deneyimi sunar. Atölye hem bireysel öğrenme hem de eğitmen eşliğinde oturumlar için tasarlanmıştır.

#### 🛠️ Atölye Özellikleri
- **Tarayıcı Tabanlı Arayüz**: Arama, kopyalama ve tema özelliklerine sahip, MkDocs destekli eksiksiz atölye
- **GitHub Codespaces Tümleştirmesi**: Tek tıklamayla geliştirme ortamı kurulumu
- **Yapılandırılmış Öğrenme Yolu**: 8 modüllü yönlendirmeli alıştırmalar (Toplam 3-4 saat)
- **Aşamalı Yöntem**: Tanıtım → Seçim → Doğrulama → Yapıyı Çözümleme → Yapılandırma → Özelleştirme → Kaynakları Kaldırma → Kapanış
- **Etkileşimli DevContainer Ortamı**: Önceden yapılandırılmış araçlar ve bağımlılıklar

#### 📚 Atölye Modüllerinin Yapısı
Atölye, sizi keşiften dağıtım uzmanlığına götüren **8 modüllü aşamalı bir yöntem** izler:

| Modül | Konu | Yapacaklarınız | Süre |
|--------|-------|----------------|----------|
| **0. Tanıtım** | Atölye Genel Bakışı | Öğrenme hedeflerini, ön koşulları ve atölyenin yapısını anlama | 15 dk |
| **1. Seçim** | Şablon Keşfi | AZD şablonlarını inceleyip senaryonuza uygun yapay zekâ şablonunu seçme | 20 dk |
| **2. Doğrulama** | Dağıtma ve Doğrulama | Şablonu şu bileşenle dağıtma: `azd up` ve altyapının çalıştığını doğrulama | 30 dk |
| **3. Yapıyı Çözümleme** | Yapıyı Anlama | Şablon mimarisini, Bicep dosyalarını ve kod düzenini incelemek için GitHub Copilot kullanma | 30 dk |
| **4. Yapılandırma** | azure.yaml Ayrıntılı İnceleme | Yapılandırmada `azure.yaml` uzmanlaşma, yaşam döngüsü kancaları ve ortam değişkenleri | 30 dk |
| **5. Özelleştirme** | Kendinize Göre Uyarlayın | Yapay zekâ aramasını, izlemeyi ve değerlendirmeyi etkinleştirme; senaryonuza göre özelleştirme | 45 dk |
| **6. Kaynakları Kaldırma** | Temizleme | Kaynakları güvenle şu araçla sağlamadan kaldırma: `azd down --purge` | 15 dk |
| **7. Kapanış** | Sonraki Adımlar | Kazanımları ve temel kavramları gözden geçirme, öğrenme yolculuğuna devam etme | 15 dk |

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
Atölyeyi tamamlayan katılımcılar şunları yapabilecek:
- **Üretim Yapay Zekâsı Uygulamaları Dağıtma**: Microsoft Foundry hizmetleriyle AZD kullanma
- **Çoklu Aracı Mimarilerinde Uzmanlaşma**: Koordineli yapay zekâ aracı çözümleri uygulama
- **En İyi Güvenlik Uygulamalarını Hayata Geçirme**: Kimlik doğrulama ve erişim denetimini yapılandırma
- **Ölçek için İyileştirme**: Uygun maliyetli ve yüksek performanslı dağıtımlar tasarlama
- **Dağıtımlarda Sorun Giderme**: Yaygın sorunları bağımsız olarak çözme

#### 📖 Atölye Kaynakları
- **🎥 Etkileşimli Kılavuz**: [Atölye Materyalleri](workshop/README.md) - Tarayıcı tabanlı öğrenme ortamı
- **📋 Modül Modül Talimatlar**:
  - [0. Tanıtım](workshop/docs/instructions/0-Introduction.md) - Atölyeye genel bakış ve hedefler
  - [1. Seçim](workshop/docs/instructions/1-Select-AI-Template.md) - Yapay zekâ şablonlarını bulma ve seçme
  - [2. Doğrulama](workshop/docs/instructions/2-Validate-AI-Template.md) - Şablonları dağıtma ve doğrulama
  - [3. Yapıyı Çözümleme](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Şablon mimarisini inceleme
  - [4. Yapılandırma](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml üzerinde uzmanlaşma
  - [5. Özelleştirme](workshop/docs/instructions/5-Customize-AI-Template.md) - Senaryonuza göre özelleştirme
  - [6. Kaynakları Kaldırma](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Kaynakları temizleme
  - [7. Kapanış](workshop/docs/instructions/7-Wrap-up.md) - Gözden geçirme ve sonraki adımlar
- **🛠️ Yapay Zekâ Atölyesi Laboratuvarı**: [Yapay Zekâ Atölyesi Laboratuvarı](docs/chapter-02-ai-development/ai-workshop-lab.md) - Yapay zekâ odaklı alıştırmalar
- **💡 Hızlı Başlangıç**: [Atölye Kurulum Kılavuzu](workshop/README.md#browser-based-guide) - Ortam yapılandırması

**Şunlar için idealdir:**: Kurumsal eğitimler, üniversite dersleri, bireysel öğrenme ve geliştirici hızlandırma programları.

---

## 📖 Ayrıntılı İnceleme: AZD Yetenekleri

AZD, temel özelliklerin ötesinde üretim dağıtımları için güçlü özellikler sunar:

- **Şablon tabanlı dağıtımlar** - Yaygın uygulama modelleri için önceden oluşturulmuş şablonları kullanma
- **Altyapı Kodu** - Azure kaynaklarını Bicep veya Terraform kullanarak yönetme  
- **Tümleşik iş akışları** - Uygulamaları sorunsuz biçimde sağlama, dağıtma ve izleme
- **Geliştirici dostu** - Geliştirici verimliliği ve deneyimi için iyileştirilmiştir

### **AZD + Microsoft Foundry: Yapay Zekâ Dağıtımları için İdeal**

**Yapay Zekâ Çözümlerinde Neden AZD??** AZD, yapay zekâ geliştiricilerinin karşılaştığı en önemli zorlukları ele alır:

- **Yapay Zekâya Hazır Şablonlar** - Microsoft Foundry Modelleri, Azure AI Services ve ML iş yükleri için önceden yapılandırılmış şablonlar
- **Güvenli Yapay Zekâ Dağıtımları** - Yapay zekâ hizmetleri, API anahtarları ve model uç noktaları için yerleşik güvenlik yöntemleri  
- **Üretim Yapay Zekâsı Yöntemleri** - Ölçeklenebilir ve uygun maliyetli yapay zekâ uygulaması dağıtımları için en iyi uygulamalar
- **Uçtan Uca Yapay Zekâ İş Akışları** - Model geliştirmeden, uygun izlemeyle üretime dağıtıma kadar
- **Maliyet İyileştirme** - Yapay zekâ iş yükleri için akıllı kaynak tahsisi ve ölçeklendirme stratejileri
- **Microsoft Foundry Tümleştirmesi** - Microsoft Foundry model kataloğuna ve uç noktalarına sorunsuz bağlantı

---

## 🎯 Şablonlar ve Örnekler Kitaplığı

### Öne Çıkanlar: Microsoft Foundry Şablonları
**Yapay zekâ uygulamaları dağıtıyorsanız buradan başlayın!**

> **Not:** Bu şablonlar çeşitli yapay zekâ modellerini gösterir. Bazıları harici Azure Samples örnekleri, diğerleri ise yerel uygulamalardır.

| Şablon | Bölüm | Karmaşıklık | Hizmetler | Tür |
|----------|---------|------------|----------|------|
| [**Yapay zekâ sohbetiyle başlayın**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Bölüm 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Harici |
| [**Yapay zekâ aracılarıyla başlayın**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bölüm 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Harici |
| [**Azure Search + OpenAI Demosu**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bölüm 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (varsayılan) + Storage | Harici |
| [**OpenAI Sohbet Uygulaması Hızlı Başlangıcı**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bölüm 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Harici |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bölüm 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Harici |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Bölüm 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Harici |
| [**Perakende Çoklu Aracı Çözümü**](examples/retail-scenario.md) | Bölüm 5 | ⭐⭐⭐⭐ | Önerilen mimari ve altyapı iskeleti; uygulamanın hayata geçirilmesi gerekir | **Yerel taslak** |

### Öne Çıkanlar: Eksiksiz Öğrenme Senaryoları
**Bölümlere eşlenmiş öğrenme şablonları; her bir yukarı akış projesinin durumunu doğrulayın**

Şu `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, ve `contoso-chat` depoları **arşivlendi**
10 Aralık 2026 tarihinde kontrol edildiğinde. Aşağıdaki bağlantılar geçmişe yönelik referanslardır,
bakımı yapılan dağıtım önerileri değildir. Şunu kullanın:
[yerel uygulamaları](examples/README.md) veya ön koşullarını
incelediğiniz etkin bir şablonu. Burada hiçbir harici şablonun üretime hazır olduğu onaylanmamıştır.

| Şablon | Öğrenme Bölümü | Karmaşıklık | Temel Öğrenme |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Bölüm 2 | ⭐ | Temel yapay zekâ dağıtım kalıpları |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Bölüm 2 | ⭐⭐ | Azure AI Search ile RAG uygulaması |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Bölüm 2 | ⭐⭐ | Aracı destekli sohbet ve örneğe özgü değerlendirme testleri |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Bölüm 5 | ⭐⭐⭐ | Aracı çerçevesi ve işlev çağırma |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Bölüm 8 | ⭐⭐⭐ | Kurumsal yapay zekâ orkestrasyonu |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Bölüm 5 | ⭐⭐⭐⭐ | Müşteri ve Envanter aracılarıyla çok aracılı mimari |

### Örnek Türüne Göre Öğrenme

> **📌 Yerel ve Harici Örnekler:**  
> **Yerel Örnekler** (bu depoda) = Uygulama durumu ve önkoşullar için örneğin README dosyasını inceleyin
> **Harici Örnekler** (Azure Örnekleri) = Bağlantısı verilen depoları klonlayın

#### Yerel Örnekler (Kullanıma Hazır)
- [**Perakende Çoklu Aracı Çözümü**](examples/retail-scenario.md) - ARM altyapı iskeleti içeren mimari planı
  - Önerilen Müşteri ve Envanter aracısı rolleri
  - İzleme, değerlendirme ve uygulama kodu uygulanmalı ve doğrulanmalıdır
  - Yalnızca kaynakları sağlamak, çalışan bir perakende uygulaması oluşturmaz

#### Yerel Örnekler - Container Uygulamaları (Bölüm 2-5)
**Bu depodaki kapsamlı container dağıtım örnekleri:**
- [**Container App Örnekleri**](examples/container-app/README.md) - Container dağıtımları için eksiksiz kılavuz
  - [Basit Flask API'si](../../examples/container-app/simple-flask-api) - Sıfıra ölçeklendirme özellikli temel REST API
  - [Mikro hizmet mimarisi](../../examples/container-app/microservices) - İki hizmetli öğrenme örneği; üretim ortamına hazır hâle getirmek için ek çalışma gerekir
  - Hızlı Başlangıç, Üretim ve Gelişmiş dağıtım kalıpları
  - İzleme, güvenlik ve maliyet iyileştirme yönergeleri

#### Harici Örnekler - Basit Uygulamalar (Bölüm 1-2)
**Geçmiş referanslar ve etkin bir container örneği (Kullanmadan önce durumunu kontrol edin):**
- [Basit Web Uygulaması - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Temel dağıtım kalıpları
- [Statik Web Sitesi - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Statik içerik dağıtımı
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API dağıtımı

#### Harici Örnekler - Veritabanı Tümleştirmesi (Bölüm 3-4)  
- [Veritabanı Uygulaması - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Veritabanı bağlantısı kalıpları
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Sunucusuz veri iş akışı

#### Harici Örnekler - Gelişmiş Kalıplar (Bölüm 4-8)
- [Java Mikro hizmetleri](https://github.com/Azure-Samples/java-microservices-aca-lab) - Çok hizmetli mimariler
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Arka plan işleme  
- [Kurumsal ML İşlem Hattı](https://github.com/Azure/mlops-v2) - MLOps referans kalıpları; doğrudan kullanılabilecek bir AZD şablonu değildir

### Harici Şablon Koleksiyonları
- [**Resmî AZD Şablon Galerisi**](https://azure.github.io/awesome-azd/) - Seçilmiş resmî ve topluluk şablonları koleksiyonu
- [**Azure Developer CLI Şablonları**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn şablon belgeleri
- [**Örnekler Dizini**](examples/README.md) - Ayrıntılı açıklamalar içeren yerel öğrenme örnekleri

---

## 📚 Öğrenme Kaynakları ve Başvuru Kaynakları

### Hızlı Başvuru Kaynakları
- [**Komut Kopya Kağıdı**](resources/cheat-sheet.md) - Bölümlere göre düzenlenmiş temel azd komutları
- [**Sözlük**](resources/glossary.md) - Azure ve azd terminolojisi  
- [**SSS**](resources/faq.md) - Öğrenme bölümlerine göre düzenlenmiş sık sorulan sorular
- [**Çalışma Rehberi**](resources/study-guide.md) - Kapsamlı alıştırmalar

### Uygulamalı Atölyeler
- [**Yapay Zekâ Atölyesi Laboratuvarı**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Yapay zekâ çözümlerinizi AZD ile dağıtılabilir hâle getirin (2-3 saat)
- [**Etkileşimli Atölye**](workshop/README.md) - MkDocs ve GitHub Codespaces ile 8 modüllü rehberli alıştırmalar
  - Şu sırayı izler: Giriş → Seçim → Doğrulama → Yapıyı Çözümleme → Yapılandırma → Özelleştirme → Kaynakları Kaldırma → Kapanış

### Harici Öğrenme Kaynakları
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Mimari Merkezi](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Fiyatlandırma Hesaplayıcısı](https://azure.microsoft.com/pricing/calculator/)
- [Azure Durumu](https://status.azure.com/)

### Düzenleyiciniz için Yapay Zekâ Aracısı Becerileri
- [**skills.sh üzerindeki Microsoft Azure Becerileri**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, dağıtım, tanılama, maliyet iyileştirme ve daha fazlası için 37 açık aracı becerisi. Bunları GitHub Copilot, Cursor, Claude Code veya desteklenen herhangi bir aracıda yükleyin:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Hızlı Sorun Giderme Kılavuzu

**Yeni başlayanların karşılaştığı yaygın sorunlar ve anında çözümler:**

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
<summary><strong>❌ "azd up" işlemi yarıda başarısız oluyor</strong></summary>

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
- Yapay zekâ uygulamaları: 15-25 dakika (OpenAI sağlama işlemi yavaş)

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

### 📚 Sorun Giderme Kaynaklarının Tamamı

- **Yaygın Sorunlar Kılavuzu:** [Ayrıntılı Çözümler](docs/chapter-07-troubleshooting/common-issues.md)
- **Yapay Zekâya Özgü Sorunlar:** [Yapay Zekâ Sorunlarını Giderme](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Hata Ayıklama Kılavuzu:** [Adım Adım Hata Ayıklama](docs/chapter-07-troubleshooting/debugging.md)
- **Yardım Alın:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Kursu Tamamlama ve Sertifikasyon

### İlerleme Takibi
Her bölüm boyunca öğrenme ilerlemenizi takip edin:

- [ ] **Bölüm 1**: Temeller ve Hızlı Başlangıç ✅
- [ ] **Bölüm 2**: Yapay Zekâ Odaklı Geliştirme ✅  
- [ ] **Bölüm 3**: Yapılandırma ve Kimlik Doğrulama ✅
- [ ] **Bölüm 4**: Kod Olarak Altyapı ve Dağıtım ✅
- [ ] **Bölüm 5**: Çok Aracılı Yapay Zekâ Çözümleri ✅
- [ ] **Bölüm 6**: Dağıtım Öncesi Doğrulama ve Planlama ✅
- [ ] **Bölüm 7**: Sorun Giderme ve Hata Ayıklama ✅
- [ ] **Bölüm 8**: Üretim ve Kurumsal Kalıplar ✅

### Öğrenme Doğrulaması
Her bölümü tamamladıktan sonra bilginizi şu yollarla doğrulayın:
1. **Uygulamalı Alıştırma**: Bölümün uygulamalı dağıtımını tamamlayın
2. **Bilgi Kontrolü**: Bölümünüzün SSS kısmını gözden geçirin
3. **Topluluk Tartışması**: Deneyiminizi Azure Discord'da paylaşın
4. **Sonraki Bölüm**: Bir sonraki karmaşıklık düzeyine geçin

### Kursu Tamamlamanın Avantajları
Tüm bölümleri tamamladığınızda şunlara sahip olacaksınız:
- **Üretim Deneyimi**: Gerçek yapay zekâ uygulamalarını Azure'a dağıtmış olacaksınız
- **Profesyonel Beceriler**: Kurumsal kullanıma hazır dağıtım yetenekleri  
- **Toplulukta Tanınma**: Azure geliştirici topluluğunun etkin bir üyesi olacaksınız
- **Kariyer İlerlemesi**: Talep gören AZD ve yapay zekâ dağıtım uzmanlığı

---

## 🤝 Topluluk ve Destek

### Yardım ve Destek Alın
- **Teknik Sorunlar**: [Hataları bildirin ve özellik isteğinde bulunun](https://github.com/microsoft/azd-for-beginners/issues)
- **Öğrenme Soruları**: [Microsoft Azure Discord Topluluğu](https://discord.gg/microsoft-azure) ve [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Yapay Zekâya Özgü Yardım**: Katılın: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Belgeler**: [Azure Developer CLI'nin resmî belgeleri](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord Topluluğundan Görüşler

**Topluluğun tartıştığı konular:**
- Çok hizmetli dağıtımlar, kimlik bilgisi yönetimi ve üretime hazırlık
- Yapay zekâya özgü şablonlar, sorun giderme kılavuzları ve en iyi uygulamalar

**Topluluğumuza katılarak:**
- AZD + yapay zekâ deneyimlerinizi paylaşın ve yardım alın
- Yeni yapay zekâ şablonlarının önizlemelerine erken erişin
- Yapay zekâ dağıtımıyla ilgili en iyi uygulamalara katkıda bulunun
- Gelecekteki yapay zekâ + AZD özelliklerinin geliştirilmesini etkileyin

### Kursa Katkıda Bulunma
Katkılarınızı memnuniyetle karşılıyoruz! Lütfen ayrıntılar için [Katkıda Bulunma Kılavuzumuzu](CONTRIBUTING.md) okuyun:
- **İçerik İyileştirmeleri**: Mevcut bölümleri ve örnekleri geliştirin
- **Yeni Örnekler**: Gerçek dünyadan senaryolar ve şablonlar ekleyin  
- **Çeviri**: Çok dilli desteğin sürdürülmesine yardımcı olun
- **Hata Raporları**: Doğruluğu ve anlaşılırlığı artırın
- **Topluluk Standartları**: Kapsayıcı topluluk yönergelerimize uyun

---

## 📄 Kurs Bilgileri

### Lisans
Bu proje MIT Lisansı kapsamında lisanslanmıştır. Ayrıntılar için [LICENSE](../../LICENSE) dosyasına bakın.

### İlgili Microsoft Öğrenme Kaynakları

Ekibimiz kapsamlı başka öğrenme kursları da hazırlıyor:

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
[![Yeni Başlayanlar için Yapay Zekâ Aracıları](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Üretken Yapay Zekâ Serisi
[![Yeni Başlayanlar için Üretken Yapay Zekâ](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Üretken Yapay Zekâ (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Üretken Yapay Zekâ (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Üretken Yapay Zekâ (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Temel Öğrenme
[![Yeni Başlayanlar için ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Veri Bilimi](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Yapay Zekâ](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için Siber Güvenlik](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Yeni Başlayanlar için Web Geliştirme](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Yeni Başlayanlar için XR Geliştirme](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot Serisi
[![Yapay Zekâ Destekli Eşli Programlama için Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C için Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Macerası](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kurs Navigasyonu

**🚀 Öğrenmeye Başlamaya Hazır mısınız?**

**Yeni Başlayanlar**: Şununla başlayın [Bölüm 1: Temeller ve Hızlı Başlangıç](#-chapter-1-foundation--quick-start)  
**Yapay Zekâ Geliştiricileri**: Şuraya geçin [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Deneyimli Geliştiriciler**: Şununla başlayın [Bölüm 3: Yapılandırma ve Kimlik Doğrulama](#️-chapter-3-configuration--authentication)

**Sonraki Adımlar**: [Bölüm 1'e Başlayın - AZD Temelleri](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->