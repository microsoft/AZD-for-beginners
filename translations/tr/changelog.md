# Değişiklik Günlüğü - AZD For Beginners

## Giriş

Bu değişiklik günlüğü, AZD For Beginners deposundaki tüm önemli değişiklikleri, güncellemeleri ve iyileştirmeleri belgeler. Anlamsal sürüm oluşturma ilkelerini izliyor ve kullanıcıların sürümler arasında nelerin değiştiğini anlamalarına yardımcı olmak için bu günlüğü tutuyoruz.

## Öğrenme Hedefleri

Bu değişiklik günlüğünü inceleyerek:
- Yeni özelliklerden ve eklenen içeriklerden haberdar olursunuz
- Mevcut belgelerde yapılan iyileştirmeleri anlarsınız
- Doğruluğu sağlamak için hata düzeltmelerini ve düzeltmeleri takip edersiniz
- Öğrenme materyallerinin zaman içindeki gelişimini izlersiniz

## Öğrenme Kazanımları

Değişiklik günlüğü girdilerini inceledikten sonra şunları yapabileceksiniz:
- Öğrenmek için sunulan yeni içerikleri ve kaynakları belirlemek
- Hangi bölümlerin güncellendiğini veya iyileştirildiğini anlamak
- En güncel materyallere göre öğrenme yolunuzu planlamak
- Gelecekteki iyileştirmeler için geri bildirim ve öneriler sunmak

## Sürüm Geçmişi

### [Unreleased] - 2026-12-10

#### Örneklerin modernizasyonu ve doğrulanması
- azd sürümünü kaydettik **1.40.2**, güncel yerel uygulama bağımlılıklarını ve mevcut temel sürüm ile Foundry paketinin asgari sürümü arasındaki farkı belgeledik.
- Dört yerel uygulamayı modernleştirdik ve belgelenen Azure destekli davranışlarını doğruladık: Flask CRUD, ağ geçidi/ürün istekleri ve ilişkilendirilmiş telemetri, doğru yönetilen kimlikle SQL kalıcılığı ve konuşma geçmişi olan parolasız sohbet.
- Perakende modelinin/sürümünü/SKU varsayılanlarını düzelttik ve tamamlanmış yanıt, tam yanıt, gömme şekli, yönlendirme ve özel hata korumalarına sahip sentetik Entra tabanlı bir çıkarım denetleyicisi ekledik. Belgeler CI sürecinde on bir perakende regresyon testi Azure kimlik bilgileri olmadan çalıştırılır.
- Eksiksiz Bookworm dev-container özellikleri imajını oluşturduk ve Docker özelliği, isteğe bağlı Node paketi kurulumu ve Azure CLI paketlemesiyle ilgili sorunları düzelttik.
- On harici depoyu sabitledik ve 20 bileşenin tüm sonuçlarını belgeledik: dört imaj, iki C# API derlemesi ve beş Java modülü derlemesi/test denetimi tamamlandı; dokuz birim engellenmiş durumda.

#### Belgeler ve öğrenme yolu
- Bağlantı verdik [örnek doğrulama kaydına](examples/VALIDATION.md) kurs ve bölüm giriş noktalarından; geçmiş bölüm incelemelerini yeni yürütülen örnek denetimlerinden ayrı tuttuk.
- Güncelledik [çalışma kılavuzunu](resources/study-guide.md) ve başlangıç kılavuzlarını, arşivlenmiş todo şablonları yerine bakımı sürdürülen Flask örneğini kullanacak şekilde düzenledik.
- Çalıştırılabilir yerel uygulamaları, perakende yer tutucularını, harici kaynak derlemelerini, model çıkarımını ve üretime hazır olma çalışmalarını birbirinden ayırdık.
- Beş ayrı harici dağıtım planını, yalnızca sentetik girdileri, parolasız kimlik doğrulamayı ve açıkça belirlenmiş temizleme sorumluluğunu belgeledik.

#### Sınırlar ve gizlilik
- Hizmet kapasitesi ve hizmet tarafındaki bir sağlama kısıtlaması nedeniyle tam çok bölgeli perakende sağlama işlemi hâlâ engellenmiş durumda. Başarılı envanter/gömme çıkarımı, perakende uygulamasının tamamını doğrulamaz.
- Varsayılan dev-container oluşturma sonrası adımı genel PyPI TLS hatalarıyla karşılaştı; sertifikayı açıkça doğrulayan yansıtma yolu başarıyla tamamlandı. Ayrıcalıklı Docker-in-Docker çalışma zamanı ve etkileşimli Codespaces başlangıcı test edilmedi.
- Harici derleme denetimlerinde temiz genel kaynak kullanıldı; alternatif genel paket taşıma yolları açıkça belirtildi. Harici bulut dağıtımları, özel veriler, saklanan API anahtarları veya parolalar kullanılmadı.
- Genel kayıtlar özel hesap/kaynak tanımlayıcılarını, uç nokta değerlerini, ortam dökümlerini, belirteçleri, model çıktılarını ve vektörleri içermez. Arşivlenmiş başvurular ve eski değişiklik günlüğü girdileri geçmişe aittir; güncel dağıtım önerileri değildir.
- Ayrı olarak onaylanan perakende kaynaklarını temizleme işlemi tamamlandı ve kaynak grubunun bulunmadığı açıkça doğrulandı. Sohbete özel Foundry grubu mevcut ve tutuluyor; özgün geçici gruplar ile kullanılmayan yedek grup mevcut değil. Silme işlemi yeniden gönderilmedi; ilgisiz kaynaklar silinmedi ve geçici silme temizliği yapılmadı.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry uzantısı 1.0 artık genel kullanıma sunuldu

Bu `microsoft.foundry` 1.0 paketi **etkin ve genel kullanıma açık**, olarak [5 Kasım 2026'da](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)duyuruldu. Kurs artık yakında çıkacak bir sürüm yerine yayımlanmış GA iş akışını öğretiyor. AZD ile başlayın **1.37.0 veya üzeri** ve `azd ext install microsoft.foundry`.

#### Bu kurs güncellemesinde sunulanlar
- İngilizce kılavuz, varsayılan kurulum yolu olarak GA paketini kullanıyor ve bağımsız olarak sürümlendirilen yedi temel uzantıyı açıklıyor.
- Bir [barındırılan aracı adım adım tanıtan kılavuz](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) üst kaynaktaki Python Agent Framework Responses API örneğini, güncel uv sürümünü, Python 3.13+ sürümünü, yeni/ve mevcut proje seçimini, modelin yeniden kullanımını ve incelemesini ele alıyor `azure.yaml`.
- Yerelden buluta iş akışı; Agent Inspector ile test etmeyi, Azure destekli model çağrısı maliyetlerini, uzak kod derlemelerini, dağıtılan uygulamayı çağırmayı, bulut izlemeyi, dağıtım önizlemesini, günlükleri ve tanılamayı kapsıyor.
- Ayrı değerlendirme kılavuzu; veri kümeleri oluşturmayı ve incelemeyi/ölçütleri, adlandırılmış bir değerlendirme yapılandırmayı, varlıkları kaydetmeyi ve sonuçları incelemeyi kapsıyor. Eski değerlendirme/iyileştirme yönergeleri mevcut sürüm temeli değil, geçiş geçmişidir.
- Foundry CI/CD kılavuzu; çalıştırıcıya uzantı yüklemeyi, kimliği doğrulanmış dağıtımı, değerlendirme varlıklarına/erişimi ve açık bir kalite eşiğini kapsıyor.
- Temizleme kılavuzu, yeni oluşturulan Foundry projeleri ile yeniden kullanılanları birbirinden ayırıyor. Atölye, örneğe özgü testlerin yerine geçmeden ayrı GA alıştırmasına bağlantı veriyor.
- Kurs gezintisi, öğrenme hedefleri, kurulum önkoşulları, kopya kâğıdı, SSS ve çalışma kılavuzu GA iş akışını yansıtıyor. Oluşturulan çeviriler elle düzenlenmiyor.

#### İnceleme kapsamı
- GA duyurusuna, bağlantı verilen Microsoft Learn kılavuzuna ve üst kaynak örnek yapılandırmasına dayanmaktadır. Canlı Azure sağlama, dağıtım, model çağrısı veya değerlendirme yapılmadı.
- Paketin GA olması; tüm isteğe bağlı özelliklerin, bağımsız uzantıların veya SDK'ların GA olduğu anlamına gelmez ve örneklerin üretim için uygunluğunu belgelemez.

### [v3.24.0]- 2026-11-04

#### Düzeltildi
- İngilizce kurs gezintisini, taşınan sayfaların yollarını, eksik bağlantı hedeflerini ve güncelliğini yitirmiş harici başvuruları düzelttik; bunlara Bölüm 2'deki üretim AI kılavuzu bağlantısı da dahildir.
- Güncel kılavuzu yayımlanmış AZD 1.37.2, agents 1.0.0-beta.23 ve evaluations 1.0.0-beta.2 sürümleriyle karşılaştırdık. Ayrı `azd ai eval` iş akışını ve iyileştirme yapılandırması geçişini belgeledik.
- Desteklenmeyen CLI bayraklarını, kimlik doğrulama sınırlarını, düz metin ortam/gizli bilgisi kılavuzunu, altyapı güncellemelerini, model yapılandırmasını ve yıkıcı kurtarma örneklerini düzelttik.
- Atölyeyi, gerçek kancalar, yapılandırma girdileri, değerlendirme testleri, kırmızı takım testlerine giriş noktaları ve gözlemlenebilirlik de dahil olmak üzere güncel AI Agents örneğine göre yeniledik.
- Örnek uygulama iddialarını düzelttik ve ilgili uygulama/altyapısı/yapılandırma sorunlarını giderdik. Perakende mimarisi materyalinin eksiksiz ve çalışan bir uygulama olmadığı açıkça belirtiliyor.
- CodeQL dil matrisini geri yükledik, dev-container için desteklenen Node.js 24 sürümünü seçtik ve kurulum doğrulayıcılarının başarısız sürüm komutlarını bildirmesini sağladık.

#### Ekledik
- Yalnızca İngilizce olan çevrimdışı bağlantı/denetleyicisini, regresyon testlerini ve atölyeyi katı kipte de derleyen bir belgeler iş akışını ekledik. Oluşturulan çeviriler ve çevrilmiş görseller kapsam dışında bırakıldı.

#### Doğrulama kapsamı
- Kaynak, sözdizimi, yapılandırma, yerel davranış ve ağ bağlantısı denetimleri; canlı Azure dağıtılabilirliğini, kotayı, RBAC'yi, bölgesel model kullanılabilirliğini, faturalandırmayı, güvenlik uyumluluğunu veya üretime hazır olma durumunu kanıtlamaz.
- Aşağıdaki eski girdiler geçmiş kayıtlardır; güncel komut veya sürüm yönergeleri değildir.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 Yenilemesi: Sürüm Güncelliği Güncellemesi
**Bu sürüm, kursu şu sürüme göre yeniden doğruluyor: `azd` `1.27.1` (Temmuz 2026'daki en son kararlı sürüm) ve mevcut önizleme AI agent uzantısı `azure.ai.agents` `1.0.0-beta.5`; böylece 1.26.0, 1.27.0 ve 1.27.1 sürümlerinin ardından tüm "şuna göre doğrulandı" başlıkları güncelleniyor.**

#### Değişiklikler
- **✅ Doğrulama temeli güncellendi** şu tarihten `azd 1.25.6` (Haziran 2026) şu tarihe `azd 1.27.1` (Temmuz 2026) kök README'de, tüm bölüm README'lerinde, Bölüm 1 dev-container dersinde (sabitlenmiş sürüm örnekleri de dahil olmak üzere)Bölüm 4 özel şablonlar dersinde, Bölüm 5 çok aracılı sistemler dersinde ve atölye belgelerinde
- **🤖 Bölüm 2 temeli yenilendi** şu tarihten `azd 1.23.12` (Mart 2026) şu tarihe `azd 1.27.1` şu genelinde `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`ve `microsoft-foundry-integration.md`; doğrulama notlarının tarihleri 2026-07-13 olarak güncellendi
- **🧩 AI agent uzantısı yükseltildi** şu sürümden `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` mevcut sürüme `1.0.0-beta.5` Bölüm 2 README'sinde ve `agents.md`
- **🧪 Atölye doğrulama örneği** (`azd version` çıktısı) şu sürüme güncellendi: `1.27.1`

#### İlgili azd sürümleri hakkında notlar (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption üzerinde Azure Functions için Go desteği, `azd config sub-filter` kiracı başına abonelik filtreleri, bağımsız uzantı paketleri (`azd x pack --bundle`)ve `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry projelerini modelleme/aracıları doğrudan `azure.yaml` (Bicep kullanmadan/Terraform kullanmadan başlatma)App Service için kapsayıcı dağıtımı desteği (`host: appservice` + `language: docker`)doğrudan `-s/--source` komutları için `azd extension` komutları ve `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` bayrağı için `azd extension install`, kullanımdan kaldırılmış modeller katalogdan çıkarıldı/varsayılan olarak kota istemlerinden ve çeşitli hata düzeltmelerinden

#### Güncellenen Dosyalar
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Başlangıç Düzeyindeki Eksik Konuların Tamamlanması #2: Şablon Yazma, Dev Container'lar, Pulumi, Azure DevOps, Hizmet Sorumluları ve Daha Fazlası
**Bu sürüm, azd-coverage analizinde ortaya çıkan ve henüz ele alınmamış orta düzey konuları tamamlıyor: kendi şablonunuzu nasıl yazıp yayımlayacağınız, tekrarlanabilir dev-container/Codespaces ortamları, Pulumi altyapı sağlayıcısı, Azure DevOps CI/CD adım adım kılavuzu, hizmet sorumlusu kimlik doğrulaması ve ana bilgisayar seçimi kılavuzu (AKS/Spring Apps), `azd restore`/`azd package` açıklamaları, kanca hata işleme ve ekip/paylaşılan ortam uygulamaları.**

#### Eklendi
- **🧱 Yeni Bölüm 4 dersi** `docs/chapter-04-infrastructure/custom-templates.md` — kendi azd şablonunuzu yazma: gerekli yapı (`azure.yaml`, `infra/`, `src/`), `metadata.template` alanı, altyapıyı şu öğeyle parametreleştirme: `uniqueString()` kaynak belirteci ve `azd-env-name` etiketi, yerel olarak test etme: `azd init --template <local-path>`, GitHub'da yayımlama ve Awesome AZD galerisine gönderme
- **📦 Yeni Bölüm 1 dersi** `docs/chapter-01-foundation/dev-containers.md` — Dev Container'lar ve GitHub Codespaces ile tekrarlanabilir azd ortamları: asgari düzeyde bir `.devcontainer/devcontainer.json` resmî özelliği kullanarak `ghcr.io/azure/azure-dev/azd` dile özgü özellikler, `docker-in-docker` kapsayıcı ana bilgisayarları için ve `azd auth login --use-device-code` uzaktan oturum açma için
- **🧩 Pulumi ve azd** bölümü `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi klasör düzeni, azd ortamlarına eşlenen yığınlar, gerekli çıktılar/etiketleme ve aynı `azd up` / `azd down` iş akışı
- **🎯 Ana bilgisayar seçimi kılavuzu** şurada `docs/chapter-04-infrastructure/provisioning.md` — başlangıç düzeyine uygun bir karşılaştırma: `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ve `springapp`, AKS veya Azure Spring Apps'in ne zaman seçileceğine ilişkin kılavuzla birlikte
- **🛠️ Azure DevOps CI/CD adım adım kılavuzu** şurada `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, iş yükü kimliği federasyonu kullanan hizmet bağlantısı (OIDC), oluşturulan `azure-dev.yml`ve değişken grubu kurulumu
- **🔑 Hizmet Sorumluları (Desen 4)** şuraya eklendi: `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, etkileşimsiz `azd auth login` istemci gizli anahtarı veya federasyon kullanarak/OIDC kimlik bilgileri; ne zaman kullanılacağı ve kimlik bilgilerinin güvenli biçimde saklanması
- **🪝 Kanca hata işleme** alt bölümü `docs/chapter-04-infrastructure/deployment-guide.md` — çıkış kodları ve `set -e`, `continueOnError`, kancaları şu yöntemle yalıtılmış biçimde test etme: `azd hooks run`, işletim sistemine özgü kabuklar ve `--debug`
- **👥 Ekip / paylaşılan ortamlar** bölümü `docs/chapter-03-configuration/configuration.md` — nelerin `.azure/`içinde tutulduğu, gitignore'a nelerin ekleneceği, geliştirici başına ortamlar, `azd env list`/`select`ve CI/CD'de ortam değerlerinin sağlanması
- **🧰 `azd restore` ve genişletilmiş `azd package`** açıklamalar `resources/cheat-sheet.md` — dağıtım yapmadan bağımlılıkları geri yükleyip dağıtılabilir bir yapıt oluşturma

#### Değiştirildi
- **🧭 Bölüm 4 ders tablosu** yeni "Kendi Şablonunuzu Oluşturma" dersini içerecek şekilde güncellendi (Ders 3)
- **🧭 Bölüm 1 ders tablosu** yeni "Dev Containers ve Codespaces" dersini içerecek şekilde güncellendi (Ders 5); gezinme altbilgileri şu bölümler arasında bağlandı: `bring-your-own-app.md` ve `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Yeni Başlayanlara Yönelik Eksikleri Tamamlama: Uygulamalı Çoklu Aracı Dersi, "Kendi Uygulamanızı Getirin", Terraform ve CI/CD Rehberi
**Bu sürüm, yeni başlayanlara yönelik eksiksiz bir kılavuzdaki en büyük eksikleri kapatmak için iki yeni uygulamalı ders ekliyor (dağıtılabilir çoklu aracı rehberi ve mevcut bir uygulamaya azd ekleme), yeni başlayanlara uygun bir hooks tanıtımı, azd ile Terraform bölümü, adım adım GitHub Actions işlem hattı rehberi, yeni önizleme uzantıları hakkında açıklayıcı bir bölüm ve dağıtım doğrulama kontrol listesi.**

#### Eklendi
- **🤝 Yeni Bölüm 5 dersi** `docs/chapter-05-multi-agent/multi-agent-basics.md` — tamamen uygulamalı, dağıtılabilir iki aracılı bir rehber (orkestratör + uzmanlar) gerçek bir şablon kullanarak (`contoso-creative-writer`), çoklu aracının ne zaman kullanılacağını, `azd up` iş akışını, dağıtılan kaynakları anlamayı, aracılar arası izlemeyi, özelleştirmeyi ve temizlemeyi kapsıyor
- **📦 Yeni Bölüm 1 dersi** `docs/chapter-01-foundation/bring-your-own-app.md` — azd'nin mevcut bir projeye nasıl ekleneceği `azd init` ("geçerli dizindeki kodu kullan")anlama `azure.yaml` ve `infra/`, `azd infra generate`, barındırma algılama ve şu komutla dağıtım yapma: `azd up`
- **🌐 azd ile Terraform** bölümü şuraya eklendi: `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` yapılandırma, `.tf` klasör düzeni, gerekli `AZURE_*` çıktılar ve `azd-env-name` etiketleme ve aynı `azd up` / `azd down` iş akışı (Terraform desteğinin olduğu iddia edilmesine karşın yalnızca Bicep'in gösterildiği eksikliği gideriyor)
- **⚙️ Adım adım GitHub Actions rehberi** — `docs/chapter-08-production/production-ai-practices.md` GitHub deposundan otomatik dağıtımlara: `azd pipeline config`, OIDC federasyon kimlik bilgileri (saklanan gizli bilgi olmadan)oluşturulan `azure-dev.yml`ve gizli bilgiler ile değişkenlere ilişkin yönergeler
- **🪝 Yeni başlayanlara yönelik "Hooks'a yeni mi başladınız?" tanıtımı** — `docs/chapter-04-infrastructure/deployment-guide.md` hook'un ne olduğu, hook aşamalarını gösteren bir tablo, ilk hook için basit bir örnek ve hook'ları elle çalıştırma: `azd hooks run`
- **✅ "Dağıtımınızı Doğrulayın" kontrol listesi** Adım 5'e eklendi: `docs/chapter-01-foundation/first-project.md` hızlı test, sağlık uç noktası denetimi ve açık başarı ölçütleri
- **🧩 Yeni önizleme uzantıları hakkında açıklayıcı bölüm** `azure.ai.skills` ve `azure.ai.connections` (bunların ne olduğu ve ne zaman kullanılacağı) bölümünde `docs/chapter-08-production/production-ai-practices.md`

#### Değiştirildi
- **🧭 Bölüm 5 ders tablosu** düzeltildi: `multi-agent-basics.md` artık 1. Ders (tamamen uygulamalı tek ders)olarak gösteriliyor; 2. Ders'in 6. Bölüm'de yer aldığı ve Retail senaryosunun tek komutlu bir şablon değil, mimari taslağı olduğu açıkça belirtiliyor
- **🧭 Bölüm 1 ders tablosu** artık yeni "Kendi Uygulamanızı Getirin" dersini içeriyor (Ders 4)
- **🔗 Gezinme altbilgileri** güncellendi: `first-project.md` artık ileri bağlantısı veriyor: `bring-your-own-app.md`

#### Düzeltildi
- **🧱 "iddia edildi ama eksikti" Terraform açığı kapatıldı** — kursta daha önce Terraform desteğinden söz ediliyor, ancak bu destek gösterilmiyordu
- **🔀 Yanıltıcı Bölüm 5 çapraz bağlantıları düzeltildi** yalnızca bir mimari taslak varken eksiksiz bir çoklu aracı uygulamasının mevcut olduğu izlenimini veriyordu

#### Güncellenen Dosyalar
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(yeni)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(yeni)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 Yenilemesi, Tam Aracı Yaşam Döngüsü Komutları ve Aspire Markasının Yenilenmesi
**Bu sürüm, kursu yeniden doğruluyor: `azd` `1.25.6` (Haziran 2026) ve `azure.ai.agents` `0.1.40-preview` uzantısına göre güncelliyor; yapay zekâ yönergelerini "bir aracı iskeleti oluştur" aşamasından tam aracı yaşam döngüsüne genişletiyor (test et → değerlendir → iyileştir → incele → sil), yeni `azure.ai.skills` ve `azure.ai.connections` önizleme uzantılarını öne çıkarıyor ve ".NET Aspire" ürün adının "Aspire" olarak yenilendiğini belirtiyor.**

#### Eklendi
- **🔁 Tam aracı yaşam döngüsü kapsamı** belgeler genelinde yeni başlayanlar ve yapay zekâ mühendisleri için:
  - `docs/chapter-01-foundation/azd-basics.md` — Yaşam döngüsü tablosu (iskelet oluştur → test et → ölç → iyileştir → incele → temizle) Uzantılar ve Yapay Zekâ Komutları bölümüne eklendi
  - `docs/chapter-08-production/production-ai-practices.md` — Şunları kapsayan yeni "Aracı Yaşam Döngüsünü Yönetme" bölümü: `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ve `delete --force`
  - `resources/cheat-sheet.md` — Yapay Zekâ Aracı Komutları şu komutlarla genişletildi: `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ve `delete --force`
- **🧩 Yeni önizleme uzantıları** belgelendi: `azure.ai.skills` (yeniden kullanılabilir aracı becerileri) ve `azure.ai.connections` (Foundry bağlantıları) uzantılar tablosuna ve kısa başvuru kılavuzuna eklendi
- **⏱️ Yanıt süresi yönergeleri** — `azd ai agent invoke` örneklerde artık toplam gecikmeyi ve ilk bayta kadar geçen süreyi yazdırdığı belirtiliyor
- **📌 Sürüm başlığı** kök README dosyasına eklendi; öğrenciler şuraya yönlendiriliyor: `azd version` ve `azd upgrade`

#### Değiştirildi
- **✅ Doğrulama temel sürümü güncellendi** şuradan `azd 1.23.12` (Mart 2026) şuraya `azd 1.25.6` (Haziran 2026) tüm bölüm README dosyalarında ve atölye belgelerinde
- **🤖 Bölüm 2 uzantı notu** şuradan güncellendi: `azure.ai.agents` `0.1.18-preview` şuraya `0.1.40-preview`
- **🧪 Atölye doğrulama örneğinin** (`azd version` çıktısı) şu şekilde güncellendi: `1.25.6`
- **🧭 README'deki "Bugün azd'deki Yenilikler" bölümü"** uçtan uca aracı yaşam döngüsünü, yeni yapay zekâ uzantılarını ve son kullanılabilirlik iyileştirmelerini öne çıkaracak şekilde yenilendi (`azd init` idempotentlik, `azd auth login` eski belirteçlerin temizlenmesi, `azd tool` ilk çalıştırma istemi)
- **📖 Bölüm 2 agents.md dosyasındaki (4. Seçenek)** artık öğrencileri yalnızca şurada durdurmak yerine dağıtım sonrası yaşam döngüsü komutlarına yönlendiriyor: `azd up`

#### Düzeltildi
- **🏷️ Ürün adlandırması** — Aspire markasının yenilendiğine dair bir not eklendi (".NET Aspire" artık yalnızca "Aspire" olarak adlandırılıyor); azd'nin Aspire desteği değişmedi
- **🔎 Canlı sürüm doğrulaması** Azure Developer CLI sürüm akışına göre doğrulandı: kararlı CLI sürümü `1.25.6` (2026-06-12) ve `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Güncellenen Dosyalar
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Yeni Başlayanların İlk Kullanım Açıklamaları, Kurulum Doğrulaması ve AZD Komutlarının Son Düzenlemesi
**Bu sürüm, AZD 1.23 doğrulama taramasını yeni başlayanlara odaklı bir belge güncellemesiyle sürdürüyor: AZD öncelikli kimlik doğrulama yönergelerini açıklığa kavuşturuyor, yerel kurulum doğrulama betikleri ekliyor, önemli komutları canlı AZD CLI üzerinden doğruluyor ve değişiklik günlüğü dışındaki eski İngilizce kaynak komut başvurularını kaldırıyor.**

#### Eklendi
- **🧪 Yeni başlayanlara yönelik kurulum doğrulama betikleri** ile `validate-setup.ps1` ve `validate-setup.sh` öğrencilerin 1. Bölüm'e başlamadan önce gerekli araçları doğrulayabilmesi için
- **✅ Kurulum doğrulama adımları** kök README dosyasına ve Bölüm 1 README dosyasına eklendi; böylece eksik önkoşullar, şu işlemlerden önce belirleniyor: `azd up`

#### Değiştirildi
- **🔐 Yeni başlayanlara yönelik kimlik doğrulama yönergeleri** artık tutarlı biçimde şunu ele alıyor: `azd auth login` AZD iş akışları için birincil yöntem olarak; `az login` Azure CLI komutları doğrudan kullanılmadıkça isteğe bağlı olduğu belirtiliyor
- **📚 Bölüm 1'e başlama akışı** artık öğrencileri kurulum, kimlik doğrulama ve ilk dağıtım adımlarından önce yerel kurulumlarını doğrulamaya yönlendiriyor
- **🛠️ Doğrulayıcı mesajları** AZD'yi tek başına kullanan yeni başlayanlar için engelleyici gereksinimleri isteğe bağlı Azure CLI uyarılarından açıkça ayırıyor
- **📖 Yapılandırma, sorun giderme ve örnek belgeleri** daha önce bağlam olmadan birlikte sunuldukları yerlerde gerekli AZD kimlik doğrulaması ile isteğe bağlı Azure CLI oturum açma işlemini artık birbirinden ayırıyor

#### Düzeltildi
- **📋 İngilizce kaynak komutlarına kalan başvurular** güncel AZD biçimlerine göre güncellendi; bunlara şunlar dahildir: `azd config show` kısa başvuru kılavuzunda `azd monitor --overview` Azure Portal genel bakış yönergelerinin amaçlandığı yerde
- **🧭 Bölüm 1'deki yeni başlayanlara yönelik iddialar** tüm şablonlarda ve Azure kaynaklarında sıfır hata veya geri alma davranışının garanti edildiği izlenimini vermemek için yumuşatıldı
- **🔎 Canlı CLI doğrulaması** şunların güncel desteğini doğruladı: `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, ve `azd down --force --purge`

#### Güncellenen Dosyalar
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 Doğrulaması, Atölye Ortamının Genişletilmesi ve Yapay Zekâ Modeli Yenilemesi
**Bu sürüm, belgeleri şu sürüme göre doğruluyor: `azd` `1.23.12`, güncelliğini yitirmiş AZD komut örneklerini güncelliyor, yapay zekâ modeli yönergelerini güncel varsayılanlara göre yeniliyor ve atölye talimatlarını GitHub Codespaces'in ötesine genişleterek dev container'ları ve yerel klonları da destekliyor.**

#### Eklendi
- **✅ Temel bölümlerde ve atölye belgelerinde doğrulama notları** daha yeni veya eski CLI derlemelerini kullanan öğrenciler için test edilen AZD temel sürümünü açıkça belirtmek üzere
- **⏱️ Dağıtım zaman aşımı yönergeleri** şu komutu kullanan uzun süreli yapay zekâ uygulaması dağıtımları için: `azd deploy --timeout 1800`
- **🔎 Uzantı inceleme adımları** şunlarla `azd extension show azure.ai.agents` yapay zekâ iş akışı belgelerinde
- **🌐 Daha geniş atölye ortamı yönergeleri** GitHub Codespaces, dev container'lar ve MkDocs kullanan yerel klonları kapsıyor

#### Değiştirildi
- **📚 Bölüm giriş README dosyaları** artık tutarlı biçimde şu sürüme göre doğrulandığını belirtiyor: `azd 1.23.12` temel bilgiler, yapılandırma, altyapı, çoklu aracı, dağıtım öncesi, sorun giderme ve üretim bölümlerinde
- **🛠️ AZD komut başvuruları** belgeler genelinde güncel biçimlere göre güncellendi:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` veya `azd env get-value(s)` bağlama göre
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights genel bakışının amaçlandığı yerde
- **🧪 Önizleme sağlama örnekleri** şu an desteklenen kullanımlara göre basitleştirildi: `azd provision --preview` ve `azd provision --preview -e production`
- **🧭 Atölye akışı** öğrencilerin yalnızca Codespaces'te çalışabileceklerini varsaymak yerine laboratuvarları Codespaces, bir dev container veya yerel klon üzerinden tamamlayabilmeleri için güncellendi
- **🔐 Kimlik doğrulama yönergeleri** artık AZD iş akışları için öncelikle şunu öneriyor: `azd auth login` Azure CLI komutları doğrudan kullanıldığında isteğe bağlı olarak sunuluyor `az login` olarak konumlandırılıyor

#### Düzeltildi
- **🪟 Windows kurulum komutları** güncel biçimde standartlaştırıldı: `winget` kurulum kılavuzundaki paket adlandırması
- **🐧 Linux kurulum yönergeleri** desteklenmeyen dağıtıma özgü paket yöneticisi talimatlarından kaçınılacak şekilde düzeltildi `azd` ve bunun yerine uygun durumlarda sürüm dosyalarına yönlendiriyor
- **📦 AI model örnekleri** gibi eski varsayılanlardan güncellendi: `gpt-35-turbo` ve `text-embedding-ada-002` gibi güncel örneklere `gpt-4.1-mini`, `gpt-4.1`, ve `text-embedding-3-large`
- **📋 Dağıtım ve tanılama kod parçacıkları** günlüklerde, betiklerde ve sorun giderme adımlarında güncel ortam ve durum komutlarını kullanacak şekilde düzeltildi
- **⚙GitHub Actions yönergeleri** şundan `Azure/setup-azd@v1.0.0` şuna güncellendi `Azure/setup-azd@v2`
- **🤖 MCP/Copilot izin yönergeleri** şundan `azd mcp consent` şuna güncellendi `azd copilot consent list`

#### İyileştirmeler
- **🧠 AI bölümü yönergeleri** artık önizlemeye duyarlı davranışı `azd ai` daha iyi açıklıyor; kiracıya özel oturum açma, güncel uzantı kullanımı ve model dağıtımı önerileri de güncellendi
- **🧪 Atölye talimatları** artık uygulamalı laboratuvarlar için daha gerçekçi sürüm örnekleri ve daha anlaşılır ortam kurulum dili kullanıyor
- **📈 Üretim ve sorun giderme belgeleri** artık güncel izleme, yedek model ve maliyet katmanı örnekleriyle daha uyumlu

#### Güncellenen Dosyalar
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI Komutları, İçerik Doğrulama ve Şablon Genişletme
**Bu sürüm şunları ekliyor: `azd ai`, `azd extension`, ayrıca `azd mcp` AI ile ilgili tüm bölümlerde komut kapsamını genişletiyor, agents.md içindeki bozuk bağlantıları ve kullanımdan kaldırılmış kodu düzeltiyor, kopya kağıdını güncelliyor ve Örnek Şablonlar bölümünü doğrulanmış açıklamalar ve yeni Azure AI AZD şablonlarıyla baştan düzenliyor.**

#### Eklendi
- **🤖 AZD AI CLI kapsamı** 7 dosyada (daha önce yalnızca 8. Bölümdeydi):
  - `docs/chapter-01-foundation/azd-basics.md` — Şunları tanıtan yeni "Uzantılar ve AI Komutları" bölümü: `azd extension`, `azd ai agent init`ve `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 4. seçenek: `azd ai agent init` karşılaştırma tablosuyla birlikte (şablon ve bildirim yaklaşımı)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry için AZD Uzantıları" ve "Önce Aracı Dağıtımı" alt bölümleri
  - `docs/chapter-05-multi-agent/README.md` — Hızlı Başlangıç artık hem şablon hem de bildirim tabanlı dağıtım yollarını gösteriyor
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Dağıtım bölümü artık şunu içeriyor: `azd ai agent init` seçeneği
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "Tanılama için AZD AI Uzantısı Komutları" alt bölümü
  - `resources/cheat-sheet.md` — Şunları içeren yeni "AI ve Uzantı Komutları" bölümü: `azd extension`, `azd ai agent init`, `azd mcp`ve `azd infra generate`
- **📦 Yeni AZD AI örnek şablonları** içinde `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel ve sesli sohbet desteği içeren .NET RAG sohbet uygulaması
  - **azure-search-openai-demo-java** — ACA ile Langchain4J kullanan Java RAG sohbet uygulaması/AKS dağıtım seçenekleri
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding ve Prompty kullanan çok aracılı yaratıcı yazarlık uygulaması
  - **serverless-chat-langchainjs** — Yerel geliştirme için Ollama desteğiyle Azure Functions + LangChain.js + Cosmos DB kullanan sunucusuz RAG
  - **chat-with-your-data-solution-accelerator** — Yönetim portalı, Teams entegrasyonu ve PostgreSQL içeren kurumsal RAG hızlandırıcısı/Cosmos DB seçenekleri
  - **azure-ai-travel-agents** — .NET, Python, Java ve TypeScript sunucularına sahip çok aracılı MCP orkestrasyon referans uygulaması
  - **azd-ai-starter** — Minimal Azure AI altyapısı için Bicep başlangıç şablonu
  - **🔗 Awesome AZD AI Galerisi bağlantısı** — Şuna referans: [awesome-azd AI galerisi](https://azure.github.io/awesome-azd/?tags=ai) (80'den fazla şablon)

#### Düzeltildi
- **🔗 agents.md gezinme bağlantıları**: Önceki/ve Sonraki bağlantıları artık 2. Bölüm README ders sırasıyla eşleşiyor (Microsoft Foundry Entegrasyonu → Aracılar → AI Model Dağıtımı)
- **🔗 agents.md bozuk bağlantıları**: `production-ai-practices.md` şuna göre düzeltildi: `../chapter-08-production/production-ai-practices.md` (3 kullanım)
- **📦 agents.md kullanımdan kaldırılmış kod**: Şununla değiştirildi: `opencensus` yerine `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md geçersiz API**: Şuradan taşındı: `max_tokens` şuradan: `create_agent()` şuraya: `create_run()` olarak `max_completion_tokens`
- **🔢 agents.md belirteç sayımı**: Kabaca yapılan `len//4` tahmini şununla değiştirildi: `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Hizmetler "Cognitive Search + App Service" yerine "Azure AI Search + Azure Container Apps" olarak düzeltildi (varsayılan ana bilgisayar Ekim 2024'te değiştirildi)
- **contoso-chat**: Açıklama, deponun gerçek başlığı ve teknoloji yığınıyla eşleşmesi için Azure AI Foundry + Prompty'ye atıfta bulunacak şekilde güncellendi

#### Kaldırıldı
- **ai-document-processing**: İşlevsel olmayan şablon referansı kaldırıldı (depo, AZD şablonu olarak herkese açık değil)

#### İyileştirildi
- **📝 agents.md alıştırmaları**: 1. Alıştırmada artık beklenen çıktı ve `azd monitor` adımı gösteriliyor; 2. Alıştırmada tam `FunctionTool` kayıt kodu yer alıyor; 3. Alıştırmada belirsiz yönergeler somut `prepdocs.py` komutlarla değiştirildi
- **📚 agents.md kaynakları**: Belgelerin bağlantıları güncel Azure AI Agent Service belgelerine ve hızlı başlangıç kılavuzuna göre güncellendi
- **📋 agents.md Sonraki Adımlar tablosu**: Bölümün tamamını kapsaması için AI Workshop Lab bağlantısı eklendi

#### Güncellenen Dosyalar
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Kurs Gezinme İyileştirmesi
**Bu sürüm, geliştirilmiş tablo biçimiyle README.md bölüm gezinmesini iyileştiriyor.**

#### Değiştirildi
- **Kurs Haritası Tablosu**: Doğrudan ders bağlantıları, süre tahminleri ve karmaşıklık derecelendirmeleriyle geliştirildi
- **Klasör Temizliği**: Gereksiz eski klasörler kaldırıldı (dağıtım/, başlangıç/, dağıtım öncesi/, sorun giderme/)
- **Bağlantı Doğrulaması**: Kurs Haritası tablosundaki 21'den fazla iç bağlantının tümü doğrulandı

### [v3.16.0] - 2026-02-05

#### Ürün Adı Güncellemeleri
**Bu sürüm, ürün adlandırmalarını güncel Microsoft markasına göre güncelliyor.**

#### Değiştirildi
- **Microsoft Foundry → Microsoft Foundry**: Çeviri dışındaki dosyalardaki tüm referanslar güncellendi
- **Azure AI Agent Service → Foundry Agents**: Hizmet adı, güncel markayı yansıtacak şekilde güncellendi

#### Güncellenen Dosyalar
- `README.md` - Ana kurs giriş sayfası
- `changelog.md` - Sürüm geçmişi
- `course-outline.md` - Kurs yapısı
- `docs/chapter-02-ai-development/agents.md` - AI aracısı kılavuzu
- `examples/README.md` - Örnekler belgeleri
- `workshop/README.md` - Atölye giriş sayfası
- `workshop/docs/index.md` - Atölye dizini
- `workshop/docs/instructions/*.md` - Tüm atölye talimat dosyaları

---

### [v3.15.0] - 2026-02-05

#### Depoda Büyük Yeniden Yapılandırma: Bölüm Tabanlı Klasör Adları
**Bu sürüm, daha kolay gezinme için belgeleri özel bölüm klasörleri halinde yeniden düzenliyor.**

#### Klasör Adlarını Değiştirme
Eski klasörlerin yerini bölüm numaralı klasörler aldı:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Yeni eklenen: `docs/chapter-05-multi-agent/`

#### Dosya Taşıma İşlemleri
| Dosya | Kaynak | Hedef |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Tüm dağıtım öncesi dosyalar | pre-deployment/ | chapter-06-pre-deployment/ |
| Tüm sorun giderme dosyaları | troubleshooting/ | chapter-07-troubleshooting/ |

#### Eklendi
- **📚 Bölüm README dosyaları**: Her bölüm klasöründe şu içeriklerle README.md oluşturuldu:
  - Öğrenme hedefleri ve süre
  - Açıklamalarıyla ders tablosu
  - Hızlı başlangıç komutları
  - Diğer bölümlere gezinme bağlantıları

#### Değiştirildi
- **🔗 Tüm iç bağlantılar güncellendi**: Tüm belge dosyalarında 78'den fazla yol güncellendi
- **🗺Ana README.md**: Bölüm yapısı yenilenerek Kurs Haritası güncellendi
- **📝 örnekler/README.md**: Bölüm klasörlerine yönelik çapraz başvurular güncellendi

#### Kaldırıldı
- Eski klasör yapısı (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Depoyu Yeniden Yapılandırma: Bölümlerde Gezinme
**Bu sürümde bölümlerde gezinmek için README dosyaları eklendi (v3.15.0 sürümüyle geçersiz kılındı).**

---

### [v3.13.0] - 2026-02-05

#### Yeni AI Aracıları Kılavuzu
**Bu sürümde, Azure Developer CLI ile AI aracıları dağıtımına yönelik kapsamlı bir kılavuz eklendi.**

#### Eklendi
- **🤖 docs/microsoft-foundry/agents.md**: Şunları kapsayan eksiksiz kılavuz:
  - AI aracıları nedir ve sohbet robotlarından farkları nelerdir?
  - Üç hızlı başlangıç aracısı şablonu (Foundry Agents, Prompty, RAG)
  - Aracı mimarisi kalıpları (tek aracı, RAG, çok aracılı)
  - Araç yapılandırması ve özelleştirme
  - İzleme ve ölçüm takibi
  - Maliyetle ilgili hususlar ve optimizasyon
  - Yaygın sorun giderme senaryoları
  - Başarı ölçütleriyle üç uygulamalı alıştırma

#### İçerik Yapısı
- **Giriş**: Yeni başlayanlar için aracı kavramları
- **Hızlı Başlangıç**: Aracıları şununla dağıtma: `azd init --template get-started-with-ai-agents`
- **Mimari Kalıpları**: Aracı kalıplarının görsel diyagramları
- **Yapılandırma**: Araç kurulumu ve ortam değişkenleri
- **İzleme**: Application Insights entegrasyonu
- **Alıştırmalar**: Aşamalı uygulamalı öğrenme (Her biri 20-45 dakika)

---

### [v3.12.0] - 2026-02-05

#### DevContainer Ortamı Güncellemesi
**Bu sürüm, AZD öğrenme deneyimi için geliştirme kapsayıcısı yapılandırmasını güncel araçlar ve daha iyi varsayılan ayarlarla yeniliyor.**

#### Değiştirildi
- **🐳 Temel Görüntü**: Şundan güncellendi: `python:3.12-bullseye` şuna: `python:3.12-bookworm` (en güncel Debian kararlı sürümü)
- **📛 Kapsayıcı Adı**: Açıklık sağlamak için "Python 3" yerine "AZD for Beginners" adı kullanıldı

#### Eklendi
- **🔧 Yeni Dev Container Özellikleri**:
  - `azure-cli` Bicep desteği etkinleştirilmiş olarak
  - `node:20` (AZD şablonları için LTS sürümü)
  - `github-cli` şablon yönetimi için
  - `docker-in-docker` kapsayıcı uygulaması dağıtımları için

- **🔌 Bağlantı Noktası Yönlendirme**: Yaygın geliştirme çalışmaları için önceden yapılandırılmış bağlantı noktaları:
  - 8000 (MkDocs önizlemesi)
  - 3000 (Web uygulamaları)
  - 5000 (Python Flask)
  - 8080 (API'ler)

- **🧩 Yeni VS Code Uzantıları**:
  - `ms-python.vscode-pylance` - Gelişmiş Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions desteği
  - `ms-azuretools.vscode-docker` - Docker desteği
  - `ms-azuretools.vscode-bicep` - Bicep dili desteği
  - `ms-azure-devtools.azure-resource-groups` - Azure kaynak yönetimi
  - `yzhang.markdown-all-in-one` - Markdown düzenleme
  - `DavidAnson.vscode-markdownlint` - Markdown lint denetimi
  - `bierner.markdown-mermaid` - Mermaid diyagramı desteği
  - `redhat.vscode-yaml` - YAML desteği (azure.yaml için)
  - `eamodio.gitlens` - Git görselleştirme
  - `mhutchie.git-graph` - Git geçmişi

- **⚙️ VS Code Ayarları**: Python yorumlayıcısı, kaydederken biçimlendirme ve boşlukları kırpma için varsayılan ayarlar eklendi

- **📦 requirements-dev.txt güncellendi**:
  - MkDocs minify eklentisi eklendi
  - Kod kalitesi için pre-commit eklendi
  - Azure SDK paketleri eklendi (azure-identity, azure-mgmt-resource)

#### Düzeltildi
- **Oluşturma Sonrası Komut**: Artık kapsayıcı başlangıcında AZD ve Azure CLI kurulumunu doğruluyor

---

### [v3.11.0] - 2026-02-05

#### Yeni Başlayanlara Uygun README Yenilemesi
**Bu sürüm, README.md dosyasını yeni başlayanlar için daha erişilebilir hâle getiriyor ve yapay zekâ geliştiricileri için temel kaynaklar ekliyor.**

#### Eklendi
- **🆚 Azure CLI ve AZD Karşılaştırması**: Pratik örneklerle her aracın ne zaman kullanılacağına dair net açıklama
- **🌟 Harika AZD Bağlantıları**: Topluluk şablon galerisine ve katkı kaynaklarına doğrudan bağlantılar:
  - [Harika AZD Galerisi](https://azure.github.io/awesome-azd/) - Dağıtıma hazır 200'den fazla şablon
  - [Şablon Gönder](https://github.com/Azure/awesome-azd/issues) - Topluluk katkısı
- **🎯 Hızlı Başlangıç Kılavuzu**: Basitleştirilmiş 3 adımlı başlangıç bölümü (Yükle → Oturum Aç → Dağıt)
- **📊 Deneyime Göre Gezinme Tablosu**: Geliştirici deneyimine göre nereden başlanacağına dair net yönlendirme

#### Değiştirildi
- **README Yapısı**: Aşamalı bilgi sunumu için yeniden düzenlendi; temel bilgiler öne alındı
- **Giriş Bölümü**: Yeni başlayanlara "The Magic of" kavramını açıklayacak şekilde yeniden yazıldı `azd up`" kavramını
- **Yinelenen İçerik Kaldırıldı**: Yinelenen sorun giderme bölümü kaldırıldı
- **Sorun Giderme Komutları**: Düzeltildi `azd logs` geçerli kullanacak şekilde `azd monitor --logs`

#### Düzeltildi
- **🔐 Kimlik Doğrulama Komutları**: eklendi `azd auth login` ve `azd auth logout` cheat-sheet.md dosyasına
- **Geçersiz Komut Referansları**: README sorun giderme bölümünde kalan `azd logs` kullanımları kaldırıldı

#### Notlar
- **Kapsam**: Değişiklikler ana README.md dosyasına ve kaynaklara uygulandı/cheat-sheet.md
- **Hedef Kitle**: İyileştirmeler özellikle AZD'yi yeni kullanmaya başlayan geliştiricileri hedefliyor

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI Komut Doğruluğu Güncellemesi
**Bu sürüm, belgelerdeki mevcut olmayan AZD komutlarını düzelterek tüm kod örneklerinin geçerli Azure Developer CLI söz dizimini kullanmasını sağlar.**

#### Düzeltildi
- **🔧 Mevcut Olmayan AZD Komutları Kaldırıldı**: Geçersiz komutların kapsamlı denetimi ve düzeltmesi:
  - `azd logs` (mevcut değil) → yerine şunlar kullanıldı: `azd monitor --logs` veya Azure CLI alternatifleri
  - `azd service` alt komutlar (mevcut değil) → yerine şunlar kullanıldı: `azd show` ve Azure CLI
  - `azd infra import/export/validate` (mevcut değil) → kaldırıldı veya geçerli alternatiflerle değiştirildi
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` bayraklar (mevcut değil) → kaldırıldı
  - `azd provision --what-if/--rollback` bayraklar (mevcut değil) → kullanılacak şekilde güncellendi: `--preview`
  - `azd config validate` (mevcut değil) → yerine şunlar kullanıldı: `azd config list`
  - `azd info`, `azd history`, `azd metrics` (mevcut değil) → kaldırıldı

- **📚 Komut Düzeltmeleriyle Güncellenen Dosyalar**:
  - `resources/cheat-sheet.md`: Komut başvurusu kapsamlı biçimde yenilendi
  - `docs/deployment/deployment-guide.md`: Geri alma ve dağıtım stratejileri düzeltildi
  - `docs/troubleshooting/debugging.md`: Günlük analizi bölümleri düzeltildi
  - `docs/troubleshooting/common-issues.md`: Sorun giderme komutları güncellendi
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD hata ayıklama bölümü düzeltildi
  - `docs/getting-started/azd-basics.md`: İzleme komutları düzeltildi
  - `docs/getting-started/first-project.md`: İzleme ve hata ayıklama örnekleri güncellendi
  - `docs/getting-started/installation.md`: Yardım ve sürüm örnekleri düzeltildi
  - `docs/pre-deployment/application-insights.md`: Günlük görüntüleme komutları düzeltildi
  - `docs/pre-deployment/coordination-patterns.md`: Aracı hata ayıklama komutları düzeltildi

- **📝 Sürüm Başvurusu Güncellendi**: 
  - `docs/getting-started/installation.md`: Sabit kodlanmış `1.5.0` sürümü genel bir sürümle değiştirildi: `1.x.x` sürümleri bağlantısıyla

#### Değiştirildi
- **Geri Alma Stratejileri**: Belgeler Git tabanlı geri alma kullanacak şekilde güncellendi (AZD'de yerel geri alma özelliği yoktur)
- **Günlük Görüntüleme**: Başvurular `azd logs` ile değiştirildi: `azd monitor --logs`, `azd monitor --live`ve Azure CLI komutları
- **Performans Bölümü**: Mevcut olmayan paralel/ve artımlı dağıtım bayrakları kaldırıldı, geçerli alternatifler sunuldu

#### Teknik Ayrıntılar
- **Geçerli AZD Komutları**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Geçerli azd monitor Bayrakları**: `--live`, `--logs`, `--overview`
- **Kaldırılan Özellikler**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Notlar
- **Doğrulama**: Komutlar Azure Developer CLI v1.23.x'e göre doğrulandı

---

### [v3.9.0] - 2026-02-05

#### Atölye Çalışmasının Tamamlanması ve Belge Kalitesi Güncellemesi
**Bu sürüm, etkileşimli atölye modüllerini tamamlar, bozuk belge bağlantılarını düzeltir ve Microsoft AZD kullanan yapay zekâ geliştiricileri için genel içerik kalitesini artırır.**

#### Eklendi
- **📝 CONTRIBUTING.md**: Yeni katkı yönergeleri belgesi şunları içeriyor:
  - Sorunları bildirme ve değişiklik önerme konusunda net talimatlar
  - Yeni içerikler için belge standartları
  - Kod örneği yönergeleri ve commit mesajı kuralları
  - Topluluk etkileşimi bilgileri

#### Tamamlandı
- **🎯 Atölye Modülü 7 (Kapanış)**: Tamamlanan kapanış modülü şunları içeriyor:
  - Atölye çalışmalarındaki kazanımların kapsamlı özeti
  - AZD, şablonlar ve Microsoft Foundry'yi kapsayan öğrenilmiş temel kavramlar bölümü
  - Öğrenme yolculuğunu sürdürmeye yönelik öneriler
  - Zorluk dereceleri belirtilmiş atölye alıştırmaları
  - Topluluk geri bildirimi ve destek bağlantıları

- **📚 Atölye Modülü 3 (Yapısını Çözümleme)**: Güncellenen öğrenme hedefleri şunları içeriyor:
  - MCP sunucularıyla GitHub Copilot'ı etkinleştirme yönergeleri
  - AZD şablon klasör yapısını anlama
  - Kod olarak altyapı (Bicep) düzenleme kalıpları
  - Uygulamalı laboratuvar talimatları

- **🔧 Atölye Modülü 6 (Kaynakları Kaldırma)**: Şunlarla tamamlandı:
  - Kaynak temizleme ve maliyet yönetimi hedefleri
  - `azd down` altyapıyı güvenli şekilde hizmetten kaldırma için kullanım
  - Yumuşak silinen bilişsel hizmetleri kurtarma yönergeleri
  - GitHub Copilot ve Azure Portal için bonus keşif önerileri

#### Düzeltildi
- **🔗 Bozuk Bağlantı Düzeltmeleri**: 15'ten fazla bozuk belge içi bağlantı düzeltildi:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md dosyasının yolları düzeltildi
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md ve production-ai-practices.md yolları düzeltildi
  - `docs/getting-started/first-project.md`: Mevcut olmayan cicd-integration.md, deployment-guide.md ile değiştirildi
  - `examples/retail-scenario.md`: SSS ve sorun giderme kılavuzu yolları düzeltildi
  - `examples/container-app/microservices/README.md`: Kurs ana sayfası ve dağıtım kılavuzu yolları düzeltildi
  - `resources/faq.md` ve `resources/glossary.md`: Yapay zekâ bölümü başvuruları güncellendi
  - `course-outline.md`: Eğitmen kılavuzu ve yapay zekâ atölyesi laboratuvarı başvuruları düzeltildi

- **📅 Atölye Durum Bandı**: "Yapım Aşamasında" ifadesi, Şubat 2026 tarihli etkin atölye durumuyla değiştirildi

- **🔗 Atölye Gezinmesi**: Atölye README.md dosyasındaki, mevcut olmayan lab-1-azd-basics klasörüne işaret eden bozuk gezinme bağlantıları düzeltildi

#### Değiştirildi
- **Atölye Sunumu**: "Yapım aşamasında" uyarısı kaldırıldı; atölye artık tamamlandı ve kullanıma hazır
- **Gezinme Tutarlılığı**: Tüm atölye modüllerinin modüller arası uygun gezinme bağlantılarına sahip olması sağlandı
- **Öğrenme Yolu Başvuruları**: Bölümler arası başvurular doğru microsoft-foundry yollarını kullanacak şekilde güncellendi

#### Doğrulandı
- ✅ Tüm İngilizce Markdown dosyalarında geçerli belge içi bağlantılar var
- ✅ 0-7 arasındaki atölye modülleri öğrenme hedefleriyle birlikte tamamlandı
- ✅ Bölümler ve modüller arasındaki gezinme düzgün çalışıyor
- ✅ İçerik, Microsoft AZD kullanan yapay zekâ geliştiricileri için uygun
- ✅ Yeni başlayanlara uygun dil ve yapı baştan sona korundu
- ✅ CONTRIBUTING.md, topluluk katkıcıları için net yönergeler sunuyor

#### Teknik Uygulama
- **Bağlantı Doğrulaması**: Otomatik PowerShell betiği tüm .md belge içi bağlantıları doğruladı
- **İçerik Denetimi**: Atölye çalışmasının bütünlüğü ve yeni başlayanlara uygunluğu elle incelendi
- **Gezinme Sistemi**: Tutarlı bölüm ve modül gezinme kalıpları uygulandı

#### Notlar
- **Kapsam**: Değişiklikler yalnızca İngilizce belgelere uygulandı
- **Çeviriler**: Bu sürümde çeviri klasörleri güncellenmedi (otomatik çeviri daha sonra eşitlenecek)
- **Atölye Süresi**: Tamamlanan atölye çalışması artık 3-4 saatlik uygulamalı öğrenme sunuyor

---

### [v3.8.0] - 2025-11-19

#### İleri Düzey Belgeler: İzleme, Güvenlik ve Çoklu Aracı Kalıpları
**Bu sürüm, üretim dağıtımları için Application Insights tümleştirmesi, kimlik doğrulama kalıpları ve çoklu aracı koordinasyonu hakkında kapsamlı A notu düzeyinde dersler ekliyor.**

#### Eklendi
- **📊 Application Insights Tümleştirme Dersi**: içinde `docs/pre-deployment/application-insights.md`:
  - otomatik kaynak sağlama ile AZD odaklı dağıtım
  - Application Insights + Log Analytics için eksiksiz Bicep şablonları
  - Özel telemetriye sahip, çalışan Python uygulamaları (1.200'den fazla satır)
  - Yapay zekâ/LLM izleme kalıpları (Microsoft Foundry Modelleri belirteç/maliyet takibi)
  - 6 Mermaid diyagramı (mimari, dağıtık izleme, telemetri akışı)
  - 3 uygulamalı alıştırma (uyarılar, panolar, yapay zekâ izleme)
  - Kusto sorgu örnekleri ve maliyet optimizasyonu stratejileri
  - Canlı ölçüm akışı ve gerçek zamanlı hata ayıklama
  - Üretime hazır kalıplarla 40-50 dakikalık öğrenme süresi

- **🔐 Kimlik Doğrulama ve Güvenlik Kalıpları Dersi**: içinde `docs/getting-started/authsecurity.md`:
  - 3 kimlik doğrulama kalıbı (bağlantı dizeleri, Key Vault, yönetilen kimlik)
  - Güvenli dağıtımlar için eksiksiz Bicep altyapı şablonları
  - Azure SDK tümleştirmeli Node.js uygulama kodu
  - 3 eksiksiz alıştırma (yönetilen kimliği, kullanıcı tarafından atanan kimliği etkinleştirme, Key Vault döndürme)
  - Güvenlik en iyi uygulamaları ve RBAC yapılandırmaları
  - Sorun giderme kılavuzu ve maliyet analizi
  - Üretime hazır, parolasız kimlik doğrulama kalıpları

- **🤖 Çoklu Aracı Koordinasyon Kalıpları Dersi**: içinde `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordinasyon kalıbı (sıralı, paralel, hiyerarşik, olay odaklı, uzlaşma)
  - Eksiksiz düzenleyici hizmeti uygulaması (Python/Flask, 1.500'den fazla satır)
  - 3 uzmanlaşmış aracı uygulaması (Araştırmacı, Yazar, Editör)
  - İleti kuyruğa alma için Service Bus tümleştirmesi
  - Dağıtık sistemler için Cosmos DB durum yönetimi
  - Aracı etkileşimlerini gösteren 6 Mermaid diyagramı
  - 3 ileri düzey alıştırma (zaman aşımı işleme, yeniden deneme mantığı, devre kesici)
  - Maliyet dökümü ($240-565/ay) optimizasyon stratejileriyle birlikte
  - İzleme için Application Insights tümleştirmesi

#### Geliştirildi
- **Dağıtım Öncesi Bölümü**: Artık kapsamlı izleme ve koordinasyon kalıpları içeriyor
- **Başlangıç Bölümü**: Profesyonel kimlik doğrulama kalıplarıyla geliştirildi
- **Üretime Hazırlık**: Güvenlikten gözlemlenebilirliğe kadar eksiksiz kapsam
- **Kurs Taslağı**: 3. ve 6. bölümlerdeki yeni derslere başvuracak şekilde güncellendi

#### Değiştirildi
- **Öğrenme Sıralaması**: Kurs boyunca güvenlik ve izleme daha iyi bütünleştirildi
- **Belge Kalitesi**: Tutarlı A notu standartları (95-97%) yeni derslerde
- **Üretim Kalıpları**: Kurumsal dağıtımlar için uçtan uca eksiksiz kapsam

#### İyileştirildi
- **Geliştirici Deneyimi**: Geliştirmeden üretim izlemeye net bir yol
- **Güvenlik Standartları**: Kimlik doğrulama ve gizli bilgileri yönetme için profesyonel kalıplar
- **Gözlemlenebilirlik**: AZD ile eksiksiz Application Insights tümleştirmesi
- **Yapay Zekâ İş Yükleri**: Microsoft Foundry Modelleri ve çoklu aracı sistemleri için özelleştirilmiş izleme

#### Doğrulandı
- ✅ Tüm derslerde eksiksiz ve çalışan kod bulunuyor (kod parçacıkları değil)
- ✅ Görsel öğrenme için Mermaid diyagramları (3 derste toplam 19 adet)
- ✅ Doğrulama adımları içeren uygulamalı alıştırmalar (toplam 9 adet)
- ✅ Üretime hazır Bicep şablonları şu komutla dağıtılabilir: `azd up`
- ✅ Maliyet analizi ve optimizasyon stratejileri
- ✅ Sorun giderme kılavuzları ve en iyi uygulamalar
- ✅ Doğrulama komutları içeren bilgi kontrol noktaları

#### Belge Notlandırma Sonuçları
- **docs/pre-deployment/application-insights.md**: - Kapsamlı izleme kılavuzu
- **docs/getting-started/authsecurity.md**: - Profesyonel güvenlik kalıpları
- **docs/pre-deployment/coordination-patterns.md**: - İleri düzey çoklu aracı mimarileri
- **Genel Yeni İçerik**: - Tutarlı, yüksek kaliteli standartlar

#### Teknik Uygulama
- **Application Insights**: Log Analytics + özel telemetri + dağıtık izleme
- **Kimlik Doğrulama**: Yönetilen Kimlik + Key Vault + RBAC kalıpları
- **Çoklu Aracı**: Service Bus + Cosmos DB + Container Apps + orkestrasyon
- **İzleme**: Canlı ölçümler + Kusto sorguları + uyarılar + panolar
- **Maliyet Yönetimi**: Örnekleme stratejileri, saklama ilkeleri, bütçe denetimleri

### [v3.7.0] - 2025-11-19

#### Belgelendirme Kalitesinde İyileştirmeler ve Yeni Microsoft Foundry Modelleri Örneği
**Bu sürüm, depo genelinde belgelendirme kalitesini artırıyor ve gpt-4.1 sohbet arayüzüyle eksiksiz bir Microsoft Foundry Models dağıtım örneği ekliyor.**

#### Eklendi
- **🤖 Microsoft Foundry Models Sohbet Örneği**: Çalışır durumdaki uygulamasıyla eksiksiz gpt-4.1 dağıtımı `examples/azure-openai-chat/`:
  - Eksiksiz Microsoft Foundry Models altyapısı (gpt-4.1 model dağıtımı)
  - Konuşma geçmişi içeren Python komut satırı sohbet arayüzü
  - Güvenli API anahtarı depolaması için Key Vault entegrasyonu
  - Belirteç kullanımını izleme ve maliyet tahmini
  - Hız sınırlama ve hata işleme
  - 35-45 dakikalık dağıtım kılavuzunu içeren kapsamlı README
  - Üretime hazır 11 dosya (Bicep şablonları, Python uygulaması, yapılandırma)
- **📚 Belgelendirme Alıştırmaları**: Yapılandırma kılavuzuna uygulamalı alıştırmalar eklendi:
  - Alıştırma 1: Çoklu ortam yapılandırması (15 dakika)
  - Alıştırma 2: Gizli bilgi yönetimi uygulaması (10 dakika)
  - Açık başarı ölçütleri ve doğrulama adımları
- **✅ Dağıtım Doğrulaması**: Dağıtım kılavuzuna doğrulama bölümü eklendi:
  - Durum denetimi yordamları
  - Başarı ölçütleri kontrol listesi
  - Tüm dağıtım komutları için beklenen çıktılar
  - Hızlı sorun giderme başvuru kaynağı

#### Geliştirildi
- **örnekler/README.md**: A düzeyi kaliteye güncellendi (93%):
  - azure-openai-chat tüm ilgili bölümlere eklendi
  - Yerel örnek sayısı 3'ten 4'e güncellendi
  - Yapay Zekâ Uygulaması Örnekleri tablosuna eklendi
  - Orta Düzey Kullanıcılar için Hızlı Başlangıç bölümüne entegre edildi
  - Microsoft Foundry Şablonları bölümüne eklendi
  - Karşılaştırma Matrisi ve teknoloji bulguları bölümleri güncellendi
- **Belgelendirme Kalitesi**: B+ iyileştirilerek (87%) → A- düzeyine (92%) docs klasöründe:
  - Kritik komut örneklerine beklenen çıktılar eklendi
  - Yapılandırma değişiklikleri için doğrulama adımları eklendi
  - Uygulamalı alıştırmalarla deneyimsel öğrenme geliştirildi

#### Değiştirildi
- **Öğrenme Sıralaması**: Orta düzey öğrenenler için yapay zekâ örneklerinin entegrasyonu iyileştirildi
- **Belgelendirme Yapısı**: Açık sonuçları olan, daha eyleme dönük alıştırmalar
- **Doğrulama Süreci**: Temel iş akışlarına açık başarı ölçütleri eklendi

#### Geliştirildi
- **Geliştirici Deneyimi**: Microsoft Foundry Models dağıtımı artık 35-45 dakika sürüyor (karmaşık alternatiflerdeki 60-90 dakikaya kıyasla)
- **Maliyet Şeffaflığı**: Açık maliyet tahminleri ($50-200/ay) Microsoft Foundry Models örneği için
- **Öğrenme Yolu**: Yapay zekâ geliştiricileri azure-openai-chat ile açık bir başlangıç noktasına sahip
- **Belgelendirme Standartları**: Tutarlı beklenen çıktılar ve doğrulama adımları

#### Doğrulandı
- ✅ Microsoft Foundry Models örneği tamamen işlevsel `azd up`
- ✅ 11 uygulama dosyasının tümü sözdizimi açısından doğru
- ✅ README talimatları gerçek dağıtım deneyimiyle eşleşiyor
- ✅ Belgelendirme bağlantıları 8'den fazla konumda güncellendi
- ✅ Örnekler dizini 4 yerel örneği doğru biçimde gösteriyor
- ✅ Tablolarda yinelenen harici bağlantı yok
- ✅ Tüm gezinme başvuruları doğru

#### Teknik Uygulama
- **Microsoft Foundry Models Mimarisi**: gpt-4.1 + Key Vault + Container Apps kalıbı
- **Güvenlik**: Yönetilen Kimlik kullanıma hazır, gizli bilgiler Key Vault'ta
- **İzleme**: Application Insights entegrasyonu
- **Maliyet Yönetimi**: Belirteç izleme ve kullanım optimizasyonu
- **Dağıtım**: Tek bir `azd up` komutla eksiksiz kurulum

### [v3.6.0] - 2025-11-19

#### Büyük Güncelleme: Container App Dağıtım Örnekleri
**Bu sürüm, Azure Developer CLI kullanılarak kapsamlı ve üretime hazır container uygulaması dağıtım örnekleri sunuyor (AZD)ile; eksiksiz belgelendirme ve öğrenme yoluna entegrasyon da içeriyor.**

#### Eklendi
- **🚀 Container App Örnekleri**: Yeni yerel örnekler: `examples/container-app/`:
  - [Ana Kılavuz](examples/container-app/README.md): Container dağıtımlarına, hızlı başlangıca, üretim ve gelişmiş kalıplara ilişkin eksiksiz genel bakış
  - [Basit Flask API'si](../../examples/container-app/simple-flask-api): Sıfıra ölçeklendirme, durum yoklamaları, izleme ve sorun giderme özelliklerine sahip, yeni başlayanlara uygun REST API
  - [Mikro hizmetler Mimarisi](../../examples/container-app/microservices): Üretime hazır çok hizmetli dağıtım (API Gateway, Product, Order, User, Notification), eşzamansız mesajlaşma, Service Bus, Cosmos DB, Azure SQL, dağıtık izleme, mavi-yeşil/kademeli dağıtım
- **En İyi Uygulamalar**: Güvenlik, izleme, maliyet optimizasyonu ve CI/container iş yükleri için CD kılavuzu
- **Kod Örnekleri**: Eksiksiz `azure.yaml`, Bicep şablonları ve çok dilli hizmet uygulamaları (Python, Node.js, C#, Go)
- **Test ve Sorun Giderme**: Uçtan uca test senaryoları, izleme komutları, sorun giderme kılavuzu

#### Değiştirildi
- **README.md**: "Local Examples - Container Applications" bölümünde yeni container app örneklerini öne çıkaracak ve bağlantı verecek şekilde güncellendi
- **örnekler/README.md**: Container app örneklerini öne çıkaracak, karşılaştırma matrisi girişleri ekleyecek ve teknoloji/mimarisi başvurularını güncelleyecek şekilde yenilendi
- **Ders Planı ve Çalışma Kılavuzu**: İlgili bölümlerde yeni container app örneklerine ve dağıtım kalıplarına atıfta bulunacak şekilde güncellendi

#### Doğrulandı
- ✅ Tüm yeni örnekler dağıtılabilir ve `azd up` ile en iyi uygulamaları izliyor
- ✅ Belgelendirme içi bağlantılar ve gezinme güncellendi
- ✅ Örnekler, üretim mikro hizmetleri dâhil, başlangıçtan ileri düzeye senaryoları kapsıyor

#### Notlar
- **Kapsam**: Yalnızca İngilizce belgelendirme ve örnekler
- **Sonraki Adımlar**: Gelecek sürümlerde ek gelişmiş container kalıpları ve CI/CD otomasyonu ile genişletilecek

### [v3.5.0] - 2025-11-19

#### Ürün Yeniden Markalaması: Microsoft Foundry
**Bu sürüm, Microsoft'un resmî yeniden markalamasını yansıtmak üzere tüm İngilizce belgelendirmede "Microsoft Foundry" adından "Microsoft Foundry" adına kapsamlı bir ürün adı değişikliği uyguluyor.**

#### Değiştirildi
- **🔄 Ürün Adı Güncellemesi**: "Microsoft Foundry" adından "Microsoft Foundry" adına eksiksiz yeniden markalama
  - İngilizce belgelendirmedeki tüm başvurular güncellendi: `docs/` klasör
  - Klasör yeniden adlandırıldı: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Dosya yeniden adlandırıldı: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 7 belgelendirme dosyasında toplam 23 içerik başvurusu güncellendi

- **📁 Klasör Yapısı Değişiklikleri**:
  - `docs/ai-foundry/` şu adla değiştirildi: `docs/microsoft-foundry/`
  - Yeni klasör yapısını yansıtmak için tüm çapraz başvurular güncellendi
  - Tüm belgelendirmedeki gezinme bağlantıları doğrulandı

- **📄 Dosya Yeniden Adlandırmaları**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Yeni dosya adına başvuracak şekilde tüm iç bağlantılar güncellendi

#### Güncellenen Dosyalar
- **Bölüm Belgelendirmesi** (7 dosya):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 gezinme bağlantısı güncellemesi
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 ürün adı başvurusu güncellendi
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Önceki güncellemelerden itibaren zaten Microsoft Foundry adını kullanıyor (önceki güncellemelerden)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 başvuru güncellendi (genel bakış, topluluk geri bildirimi, belgelendirme)
  - `docs/getting-started/azd-basics.md` - 4 çapraz başvuru bağlantısı güncellendi
  - `docs/getting-started/first-project.md` - 2 bölüm gezinme bağlantısı güncellendi
  - `docs/getting-started/installation.md` - 2 sonraki bölüm bağlantısı güncellendi
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 başvuru güncellendi (gezinme, Discord topluluğu)
  - `docs/troubleshooting/common-issues.md` - 1 gezinme bağlantısı güncellendi
  - `docs/troubleshooting/debugging.md` - 1 gezinme bağlantısı güncellendi

- **Ders Yapısı Dosyaları** (2 dosya):
  - `README.md` - 17 başvuru güncellendi (ders genel bakışı, bölüm başlıkları, şablonlar bölümü, topluluk değerlendirmeleri)
  - `course-outline.md` - 14 başvuru güncellendi (genel bakış, öğrenme hedefleri, bölüm kaynakları)

#### Doğrulandı
- ✅ İngilizce belgelerde "ai-foundry" klasör yolu başvurusu kalmadı
- ✅ İngilizce belgelerde "Microsoft Foundry" ürün adı başvurusu kalmadı
- ✅ Yeni klasör yapısıyla tüm gezinme bağlantıları çalışıyor
- ✅ Dosya ve klasör yeniden adlandırmaları başarıyla tamamlandı
- ✅ Bölümler arasındaki çapraz başvurular doğrulandı

#### Notlar
- **Kapsam**: Değişiklikler yalnızca İngilizce belgelendirmede uygulandı: `docs/` klasör
- **Çeviriler**: Çeviri klasörleri (`translations/`) bu sürümde güncellenmedi
- **Atölye**: Atölye materyalleri (`workshop/`) bu sürümde güncellenmedi
- **Örnekler**: Örnek dosyaları eski adlandırmalara hâlâ başvuruyor olabilir (gelecek bir güncellemede ele alınacak)
- **Harici Bağlantılar**: Harici URL'ler ve GitHub deposu başvuruları değiştirilmedi

#### Katkıda Bulunanlar için Geçiş Kılavuzu
Yerel dallarınızda veya belgelendirmenizde eski yapıya başvurular varsa:
1. Klasör başvurularını güncelleyin: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Dosya başvurularını güncelleyin: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Ürün adını değiştirin: "Microsoft Foundry" → "Microsoft Foundry"
4. Tüm dahili belgelendirme bağlantılarının çalışmaya devam ettiğini doğrulayın

---

### [v3.4.0] - 2025-10-24

#### Altyapı Önizleme ve Doğrulama İyileştirmeleri
**Bu sürüm, yeni Azure Developer CLI önizleme özelliği için kapsamlı destek sunuyor ve atölye kullanıcı deneyimini geliştiriyor.**

#### Eklendi
- **🧪 azd provision --preview Özellik Belgelendirmesi**: Yeni altyapı önizleme özelliğinin kapsamlı açıklaması
  - Kopya kâğıdında komut başvurusu ve kullanım örnekleri
  - Kullanım senaryoları ve avantajlarıyla sağlama kılavuzunda ayrıntılı entegrasyon
  - Daha güvenli dağıtım doğrulaması için dağıtım öncesi kontrol entegrasyonu
  - Önce güvenlik yaklaşımına dayalı dağıtım uygulamalarıyla başlangıç kılavuzu güncellemeleri
- **🚧 Atölye Durum Bandı**: Atölye geliştirme durumunu gösteren profesyonel HTML bandı
  - Kullanıcılarla açık iletişim için inşaat göstergeleri içeren degrade tasarım
  - Şeffaflık için son güncelleme zaman damgası
  - Tüm cihaz türlerine uyumlu mobil tasarım

#### Geliştirildi
- **Altyapı Güvenliği**: Önizleme işlevi dağıtım belgelendirmesinin tamamına entegre edildi
- **Dağıtım Öncesi Doğrulama**: Otomatikleştirilmiş betikler artık altyapı önizleme testlerini içeriyor
- **Geliştirici İş Akışı**: En iyi uygulama olarak önizlemeyi içerecek şekilde komut dizileri güncellendi
- **Atölye Deneyimi**: İçerik geliştirme durumuyla ilgili kullanıcı beklentileri açıkça belirlendi

#### Değiştirildi
- **Dağıtım En İyi Uygulamaları**: Önce önizleme iş akışı artık önerilen yaklaşım
- **Belgelendirme Akışı**: Altyapı doğrulaması öğrenme sürecinin daha erken aşamasına alındı
- **Atölye Sunumu**: Açık geliştirme zaman çizelgesiyle profesyonel durum iletişimi

#### İyileştirildi
- **Önce Güvenlik Yaklaşımı**: Altyapı değişiklikleri artık dağıtımdan önce doğrulanabiliyor
- **Ekip İş Birliği**: Önizleme sonuçları inceleme ve onay için paylaşılabiliyor
- **Maliyet Farkındalığı**: Sağlama öncesinde kaynak maliyetlerinin daha iyi anlaşılması
- **Risk Azaltma**: Önceden doğrulama sayesinde daha az dağıtım hatası

#### Teknik Uygulama
- **Çoklu Belge Entegrasyonu**: Önizleme özelliği 4 temel dosyada belgelendi
- **Komut Kalıpları**: Belgelendirmenin tamamında tutarlı sözdizimi ve örnekler
- **En İyi Uygulama Entegrasyonu**: Önizleme, doğrulama iş akışlarına ve betiklere eklendi
- **Görsel Göstergeler**: Kolayca fark edilebilmesi için belirgin YENİ özellik işaretleri

#### Atölye Altyapısı
- **Durum İletişimi**: Degrade biçemli profesyonel HTML bandı
- **Kullanıcı Deneyimi**: Açık geliştirme durumu kafa karışıklığını önlüyor
- **Profesyonel Sunum**: Beklentileri belirlerken deponun güvenilirliğini koruyor
- **Zaman Çizelgesi Şeffaflığı**: Hesap verebilirlik için Ekim 2025 son güncelleme zaman damgası

### [v3.3.0] - 2025-09-24

#### Geliştirilmiş Atölye Materyalleri ve Etkileşimli Öğrenme Deneyimi
**Bu sürüm, tarayıcı tabanlı etkileşimli kılavuzlar ve yapılandırılmış öğrenme yolları içeren kapsamlı atölye materyalleri sunuyor.**

#### Eklendi
- **🎥 Etkileşimli Atölye Kılavuzu**: MkDocs önizleme özelliğine sahip tarayıcı tabanlı atölye deneyimi
- **📝 Yapılandırılmış Atölye Talimatları**: Keşiften özelleştirmeye uzanan 7 adımlı rehberli öğrenme yolu
  - 0-Introduction: Atölyeye genel bakış ve kurulum
  - 1-Select-AI-Template: Şablonları keşfetme ve seçme süreci
  - 2-Validate-AI-Template: Dağıtım ve doğrulama yordamları
  - 3-Deconstruct-AI-Template: Şablon mimarisini anlama
  - 4-Configure-AI-Template: Yapılandırma ve özelleştirme
  - 5-Customize-AI-Template: Gelişmiş değişiklikler ve yinelemeler
  - 6-Teardown-Infrastructure: Temizleme ve kaynak yönetimi
  - 7-Wrap-up: Özet ve sonraki adımlar
- **🛠️ Atölye Araçları**: Daha iyi bir öğrenme deneyimi için Material temalı MkDocs yapılandırması
- **🎯 Uygulamalı Öğrenme Yolu**: 3 adımlı yöntem (Keşif → Dağıtım → Özelleştirme)
- **📱 GitHub Codespaces Entegrasyonu**: Sorunsuz geliştirme ortamı kurulumu

#### Geliştirildi
- **Yapay Zekâ Atölyesi Laboratuvarı**: Kapsamlı, 2-3 saatlik yapılandırılmış öğrenme deneyimiyle genişletildi
- **Atölye Belgelendirmesi**: Gezinme ve görsel yardımcılar içeren profesyonel sunum
- **Öğrenme İlerlemesi**: Şablon seçimiyle üretim dağıtımı arasında açık, adım adım rehberlik
- **Geliştirici Deneyimi**: Daha akıcı geliştirme iş akışları için entegre araçlar

#### İyileştirildi
- **Erişilebilirlik**: Arama, kopyalama işlevi ve tema geçişi içeren tarayıcı tabanlı arayüz
- **Kendi Hızında Öğrenme**: Farklı öğrenme hızlarına uyum sağlayan esnek atölye yapısı
- **Uygulamalı Çalışma**: Gerçek dünyadaki yapay zekâ şablonu dağıtım senaryoları
- **Topluluk Entegrasyonu**: Atölye desteği ve iş birliği için Discord entegrasyonu

#### Atölye Özellikleri
- **Yerleşik Arama**: Anahtar sözcükleri ve dersleri hızla bulma
- **Kod Bloklarını Kopyala**: Tüm kod örnekleri için üzerine gelince kopyalama işlevi
- **Tema Değiştirici**: Koyu/farklı tercihler için açık mod desteği
- **Görsel Öğeler**: Daha iyi anlamak için ekran görüntüleri ve diyagramlar
- **Yardım Entegrasyonu**: Topluluk desteği için doğrudan Discord erişimi

### [v3.2.0] - 2025-09-17

#### Kapsamlı Gezinme Yeniden Yapılandırması ve Bölüm Tabanlı Öğrenme Sistemi
**Bu sürüm, tüm depoda geliştirilmiş gezinme ile kapsamlı, bölüm tabanlı bir öğrenme yapısı sunuyor.**

#### Eklendi
- **📚 Bölüm Tabanlı Öğrenme Sistemi**: Kursun tamamı, aşamalı ilerleyen 8 öğrenme bölümü olarak yeniden yapılandırıldı
  - Bölüm 1: Temeller ve Hızlı Başlangıç (⭐ - 30-45 dakika)
  - Bölüm 2: Yapay Zekâ Öncelikli Geliştirme (⭐⭐ - 1-2 saat)
  - Bölüm 3: Yapılandırma ve Kimlik Doğrulama (⭐⭐ - 45-60 dakika)
  - Bölüm 4: Kod Olarak Altyapı ve Dağıtım (⭐⭐⭐ - 1-1,5 saat)
  - Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri (⭐⭐⭐⭐ - 2-3 saat)
  - Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama (⭐⭐ - 1 saat)
  - Bölüm 7: Sorun Giderme ve Hata Ayıklama (⭐⭐ - 1-1,5 saat)
  - Bölüm 8: Üretim ve Kurumsal Kalıplar (⭐⭐⭐⭐ - 2-3 saat)
- **📚 Kapsamlı Gezinme Sistemi**: Tüm belgelerde tutarlı gezinme üstbilgileri ve altbilgileri
- **🎯 İlerleme Takibi**: Kursu tamamlama kontrol listesi ve öğrenme doğrulama sistemi
- **🗺Öğrenme Yolu Rehberliği**: Farklı deneyim düzeyleri ve hedefler için anlaşılır başlangıç noktaları
- **🔗 Çapraz Başvuru Gezinmesi**: İlgili bölümler ve ön koşullar açıkça bağlantılandırıldı

#### Geliştirildi
- **README Yapısı**: Bölüm tabanlı düzenlemeyle yapılandırılmış bir öğrenme platformuna dönüştürüldü
- **Belge Gezinmesi**: Artık her sayfada bölüm bağlamı ve ilerleme rehberliği bulunuyor
- **Şablonların Düzenlenmesi**: Örnekler ve şablonlar uygun öğrenme bölümleriyle eşleştirildi
- **Kaynak Entegrasyonu**: Kısa başvuru kılavuzları, SSS'ler ve çalışma kılavuzları ilgili bölümlere bağlandı
- **Atölye Entegrasyonu**: Uygulamalı laboratuvarlar birden çok bölümün öğrenme hedefiyle eşleştirildi

#### Değiştirildi
- **Öğrenme İlerlemesi**: Doğrusal belgelerden esnek, bölüm tabanlı öğrenmeye geçildi
- **Yapılandırmanın Konumu**: Daha iyi bir öğrenme akışı için yapılandırma kılavuzu 3. Bölüme taşındı
- **Yapay Zekâ İçeriği Entegrasyonu**: Öğrenme yolculuğunda yapay zekâya özgü içerikler daha iyi bütünleştirildi
- **Üretim İçeriği**: İleri düzey kalıplar, kurumsal öğrenenler için 8. Bölümde bir araya getirildi

#### İyileştirildi
- **Kullanıcı Deneyimi**: Açık gezinme izleri ve bölüm ilerleme göstergeleri
- **Erişilebilirlik**: Kursta gezinmeyi kolaylaştıran tutarlı gezinme kalıpları
- **Profesyonel Sunum**: Akademik ve kurumsal eğitime uygun, üniversite tarzı kurs yapısı
- **Öğrenme Verimliliği**: Geliştirilmiş düzen sayesinde ilgili içeriği bulma süresi kısaldı

#### Teknik Uygulama
- **Gezinme Üstbilgileri**: 40'tan fazla belge dosyasında standartlaştırılmış bölüm gezinmesi
- **Altbilgi Gezinmesi**: Tutarlı ilerleme rehberliği ve bölüm tamamlama göstergeleri
- **Çapraz Bağlantı**: İlgili kavramları birbirine bağlayan kapsamlı bir iç bağlantı sistemi
- **Bölüm Eşlemesi**: Şablonlar ve örnekler öğrenme hedefleriyle açıkça ilişkilendirildi

#### Çalışma Kılavuzu Geliştirmesi
- **📚 Kapsamlı Öğrenme Hedefleri**: Çalışma kılavuzu, 8 bölümlü sisteme uyacak şekilde yeniden yapılandırıldı
- **🎯 Bölüm Tabanlı Değerlendirme**: Her bölümde belirli öğrenme hedefleri ve uygulamalı alıştırmalar bulunuyor
- **📋 İlerleme Takibi**: Ölçülebilir sonuçlar ve tamamlama kontrol listeleri içeren haftalık öğrenme programı
- **❓ Değerlendirme Soruları**: Profesyonel sonuçlarla birlikte her bölüm için bilgi doğrulama soruları
- **🛠Uygulamalı Alıştırmalar**: Gerçek dağıtım senaryoları ve sorun giderme içeren uygulamalı etkinlikler
- **📊 Beceri İlerlemesi**: Kariyer gelişimine odaklanarak temel kavramlardan kurumsal kalıplara net ilerleme
- **🎓 Sertifikasyon Çerçevesi**: Mesleki gelişim sonuçları ve topluluk takdir sistemi
- **⏱Zaman Çizelgesi Yönetimi**: Kilometre taşı doğrulaması içeren yapılandırılmış 10 haftalık öğrenme planı

### [v3.1.0] - 2025-09-17

#### Geliştirilmiş Çoklu Aracılı Yapay Zekâ Çözümleri
**Bu sürüm, daha iyi aracı adlandırması ve geliştirilmiş belgelerle çoklu aracılı perakende çözümünü iyileştiriyor.**

#### Değiştirildi
- **Çoklu Aracı Terminolojisi**: Daha anlaşılır olması için perakende çoklu aracılı çözümünün tamamında "Cora agent" yerine "Customer agent" kullanıldı
- **Aracı Mimarisi**: Tutarlı "Customer agent" adlandırması kullanmaları için tüm belgeler, ARM şablonları ve kod örnekleri güncellendi
- **Yapılandırma Örnekleri**: Güncellenmiş adlandırma kurallarıyla aracı yapılandırma kalıpları modernleştirildi
- **Belge Tutarlılığı**: Tüm başvurularda profesyonel ve açıklayıcı aracı adları kullanılması sağlandı

#### Geliştirildi
- **ARM Şablon Paketi**: retail-multiagent-arm-template, Customer agent başvurularıyla güncellendi
- **Mimari Diyagramlar**: Mermaid diyagramları, güncellenmiş aracı adlarıyla yenilendi
- **Kod Örnekleri**: Python sınıfları ve uygulama örneklerinde artık CustomerAgent adlandırması kullanılıyor
- **Ortam Değişkenleri**: Tüm dağıtım betikleri güncellendi ve artık şu adlandırma kullanılıyor: CUSTOMER_AGENT_NAME kuralları

#### İyileştirildi
- **Geliştirici Deneyimi**: Belgelerde daha açık aracı rolleri ve sorumlulukları
- **Üretime Hazırlık**: Kurumsal adlandırma kurallarıyla daha iyi uyum
- **Öğrenme Materyalleri**: Eğitim amacıyla daha sezgisel aracı adlandırması
- **Şablon Kullanılabilirliği**: Aracı işlevlerinin ve dağıtım kalıplarının daha kolay anlaşılması

#### Teknik Ayrıntılar
- Mermaid mimari diyagramları CustomerAgent başvurularıyla güncellendi
- Python örneklerinde CoraAgent sınıf adları CustomerAgent olarak değiştirildi
- ARM şablonu JSON yapılandırmaları, "customer" aracı türünü kullanacak şekilde değiştirildi
- Ortam değişkenleri CORA'dan_AGENT_* şu CUSTOMER_AGENT_* kalıplarına güncellendi
- Tüm dağıtım komutları ve kapsayıcı yapılandırmaları yenilendi

### [v3.0.0] - 2025-09-12

#### Önemli Değişiklikler - Yapay Zekâ Geliştiricilerine Odaklanma ve Microsoft Foundry Entegrasyonu
**Bu sürüm, depoyu Microsoft Foundry entegrasyonuyla yapay zekâya odaklı kapsamlı bir öğrenme kaynağına dönüştürüyor.**

#### Eklendi
- **🤖 Yapay Zekâ Öncelikli Öğrenme Yolu**: Yapay zekâ geliştiricileri ve mühendislerine öncelik verecek şekilde tamamen yeniden yapılandırıldı
- **Microsoft Foundry Entegrasyon Kılavuzu**: AZD'yi Microsoft Foundry hizmetlerine bağlamaya yönelik kapsamlı belgeler
- **Yapay Zekâ Modeli Dağıtım Kalıpları**: Model seçimi, yapılandırma ve üretim dağıtım stratejilerini kapsayan ayrıntılı kılavuz
- **Yapay Zekâ Atölyesi Laboratuvarı**: Yapay zekâ uygulamalarını AZD ile dağıtılabilir çözümlere dönüştürmeye yönelik 2-3 saatlik uygulamalı atölye
- **Üretimde Yapay Zekâ İçin En İyi Uygulamalar**: Yapay zekâ iş yüklerini ölçeklendirme, izleme ve güvenliğini sağlamaya yönelik kurumsal kullanıma hazır kalıplar
- **Yapay Zekâya Özgü Sorun Giderme Kılavuzu**: Microsoft Foundry Modelleri, Cognitive Services ve yapay zekâ dağıtımı sorunlarına yönelik kapsamlı sorun giderme
- **Yapay Zekâ Şablon Galerisi**: Karmaşıklık dereceleriyle öne çıkan Microsoft Foundry şablonları koleksiyonu
- **Atölye Materyalleri**: Uygulamalı laboratuvarlar ve başvuru materyalleri içeren eksiksiz atölye yapısı

#### Geliştirildi
- **README Yapısı**: Microsoft Foundry Discord topluluğundan alınan %45 topluluk ilgi verisiyle yapay zekâ geliştiricilerine odaklandı
- **Öğrenme Yolları**: Öğrenciler ve DevOps mühendisleri için geleneksel yolların yanı sıra yapay zekâ geliştiricilerine özel öğrenme yolculuğu
- **Şablon Önerileri**: azure-search-openai-demo, contoso-chat ve openai-chat-app-quickstart dâhil öne çıkan yapay zekâ şablonları
- **Topluluk Entegrasyonu**: Yapay zekâya özel kanallar ve tartışmalarla geliştirilmiş Discord topluluk desteği

#### Güvenlik ve Üretime Odaklanma
- **Yönetilen Kimlik Kalıpları**: Yapay zekâya özgü kimlik doğrulama ve güvenlik yapılandırmaları
- **Maliyet Optimizasyonu**: Yapay zekâ iş yükleri için belirteç kullanımını izleme ve bütçe denetimleri
- **Çok Bölgeli Dağıtım**: Yapay zekâ uygulamalarının küresel dağıtımına yönelik stratejiler
- **Performans İzleme**: Yapay zekâya özgü ölçümler ve Application Insights entegrasyonu

#### Belge Kalitesi
- **Doğrusal Kurs Yapısı**: Başlangıç düzeyinden ileri yapay zekâ dağıtım kalıplarına mantıksal ilerleme
- **Doğrulanmış URL'ler**: Tüm harici depo bağlantıları doğrulandı ve erişilebilir
- **Eksiksiz Başvuru Kaynağı**: Tüm iç belge bağlantıları doğrulandı ve çalışır durumda
- **Üretime Hazır**: Gerçek dünya örnekleriyle kurumsal dağıtım kalıpları

### [v2.0.0] - 2025-09-09

#### Önemli Değişiklikler - Depo Yeniden Yapılandırması ve Profesyonel Geliştirme
**Bu sürüm, depo yapısında ve içerik sunumunda önemli bir yenileme sunuyor.**

#### Eklendi
- **Yapılandırılmış Öğrenme Çerçevesi**: Tüm belge sayfalarında artık Giriş, Öğrenme Hedefleri ve Öğrenme Kazanımları bölümleri bulunuyor
- **Gezinme Sistemi**: Eklendi: Önceki/Rehberli öğrenme ilerlemesi için tüm belgelerde sonraki ders bağlantıları
- **Çalışma Kılavuzu**: Öğrenme hedefleri, alıştırmalar ve değerlendirme materyalleri içeren kapsamlı study-guide.md
- **Profesyonel Sunum**: Erişilebilirliği ve profesyonel görünümü iyileştirmek için tüm emoji simgeleri kaldırıldı
- **Geliştirilmiş İçerik Yapısı**: Öğrenme materyallerinin düzeni ve akışı iyileştirildi

#### Değiştirildi
- **Belge Biçimi**: Tüm belgeler, tutarlı ve öğrenme odaklı bir yapıda standartlaştırıldı
- **Gezinme Akışı**: Tüm öğrenme materyallerinde mantıksal ilerleme uygulandı
- **İçerik Sunumu**: Açık ve profesyonel biçimlendirme tercih edilerek dekoratif öğeler kaldırıldı
- **Bağlantı Yapısı**: Yeni gezinme sistemini desteklemek için tüm iç bağlantılar güncellendi

#### İyileştirildi
- **Erişilebilirlik**: Ekran okuyucularla uyumluluğu artırmak için emoji bağımlılıkları kaldırıldı
- **Profesyonel Görünüm**: Kurumsal öğrenmeye uygun, sade ve akademik tarzda sunum
- **Öğrenme Deneyimi**: Her ders için açık hedefler ve kazanımlar içeren yapılandırılmış yaklaşım
- **İçerik Düzeni**: İlgili konular arasında daha iyi mantıksal akış ve bağlantı

### [v1.0.0] - 2025-09-09

#### İlk Sürüm - Kapsamlı AZD Öğrenme Deposu

#### Eklendi
- **Temel Belge Yapısı**
  - Eksiksiz başlangıç kılavuzları dizisi
  - Kapsamlı dağıtım ve sağlama belgeleri
  - Ayrıntılı sorun giderme kaynakları ve hata ayıklama kılavuzları
  - Dağıtım öncesi doğrulama araçları ve yordamları

- **Başlangıç Modülü**
  - AZD Temelleri: Temel kavramlar ve terminoloji
  - Kurulum Kılavuzu: Platforma özgü kurulum yönergeleri
  - Yapılandırma Kılavuzu: Ortam kurulumu ve kimlik doğrulama
  - İlk Proje Eğitimi: Adım adım uygulamalı öğrenme

- **Dağıtım ve Sağlama Modülü**
  - Dağıtım Kılavuzu: Eksiksiz iş akışı belgeleri
  - Sağlama Kılavuzu: Bicep ile Kod Olarak Altyapı
  - Üretim dağıtımları için en iyi uygulamalar
  - Çok hizmetli mimari kalıpları

- **Dağıtım Öncesi Doğrulama Modülü**
  - Kapasite Planlaması: Azure kaynaklarının kullanılabilirliğini doğrulama
  - SKU Seçimi: Hizmet katmanları için kapsamlı yönergeler
  - Ön Kontroller: Otomatik doğrulama betikleri (PowerShell ve Bash)
  - Maliyet tahmini ve bütçe planlama araçları

- **Sorun Giderme Modülü**
  - Yaygın Sorunlar: Sık karşılaşılan sorunlar ve çözümleri
  - Hata Ayıklama Kılavuzu: Sistematik sorun giderme yöntemleri
  - İleri düzey tanılama teknikleri ve araçları
  - Performans izleme ve optimizasyon

- **Kaynaklar ve Başvuru Materyalleri**
  - Komut Kısa Başvuru Kılavuzu: Temel komutlar için hızlı başvuru
  - Sözlük: Kapsamlı terminoloji ve kısaltma tanımları
  - SSS: Yaygın sorulara ayrıntılı yanıtlar
  - Harici kaynak bağlantıları ve topluluk bağlantıları

- **Örnekler ve Şablonlar**
  - Basit Web Uygulaması örneği
  - Statik Web Sitesi dağıtım şablonu
  - Kapsayıcı Uygulaması yapılandırması
  - Veritabanı entegrasyon kalıpları
  - Mikro hizmet mimarisi örnekleri
  - Sunucusuz işlev uygulamaları

#### Özellikler
- **Çoklu Platform Desteği**: Windows, macOS ve Linux için kurulum ve yapılandırma kılavuzları
- **Birden Çok Beceri Düzeyi**: Öğrencilerden profesyonel geliştiricilere kadar herkes için tasarlanmış içerik
- **Uygulamaya Odaklanma**: Uygulamalı örnekler ve gerçek dünya senaryoları
- **Kapsamlı Kapsam**: Temel kavramlardan ileri kurumsal kalıplara kadar
- **Güvenlik Öncelikli Yaklaşım**: Güvenlik en iyi uygulamaları içerik boyunca bütünleştirildi
- **Maliyet Optimizasyonu**: Maliyet etkin dağıtımlar ve kaynak yönetimi için yönergeler

#### Belge Kalitesi
- **Ayrıntılı Kod Örnekleri**: Uygulanabilir, test edilmiş kod örnekleri
- **Adım Adım Yönergeler**: Açık ve uygulanabilir rehberlik
- **Kapsamlı Hata İşleme**: Yaygın sorunlar için sorun giderme
- **En İyi Uygulamaların Entegrasyonu**: Sektör standartları ve öneriler
- **Sürüm Uyumluluğu**: En yeni Azure hizmetleri ve azd özellikleriyle güncel

## Gelecekte Yapılması Planlanan Geliştirmeler

### Sürüm 3.1.0 (Planlandı)
#### Yapay Zekâ Platformunun Genişletilmesi
- **Çoklu Model Desteği**: Hugging Face, Azure Machine Learning ve özel modeller için entegrasyon kalıpları
- **Yapay Zekâ Aracı Çerçeveleri**: LangChain, Semantic Kernel ve AutoGen dağıtımları için şablonlar
- **İleri Düzey RAG Kalıpları**: Azure AI Search dışındaki vektör veritabanı seçenekleri (Pinecone, Weaviate vb.)
- **Yapay Zekâ Gözlemlenebilirliği**: Model performansı, belirteç kullanımı ve yanıt kalitesi için geliştirilmiş izleme

#### Geliştirici Deneyimi
- **VS Code Eklentisi**: Bütünleşik AZD + Microsoft Foundry geliştirme deneyimi
- **GitHub Copilot Entegrasyonu**: Yapay zekâ destekli AZD şablonu oluşturma
- **Etkileşimli Eğitimler**: Yapay zekâ senaryoları için otomatik doğrulama içeren uygulamalı kodlama alıştırmaları
- **Video İçerikleri**: Yapay zekâ dağıtımlarına odaklanan, görsel öğrenenler için ek video eğitimleri

### Sürüm 4.0.0 (Planlandı)
#### Kurumsal Yapay Zekâ Kalıpları
- **Yönetişim Çerçevesi**: Yapay zekâ modeli yönetişimi, uyumluluk ve denetim izleri
- **Çok Kiracılı Yapay Zekâ**: Birden çok müşteriye yalıtılmış yapay zekâ hizmetleri sunmaya yönelik kalıplar
- **Uç Yapay Zekâ Dağıtımı**: Azure IoT Edge ve kapsayıcı örnekleriyle entegrasyon
- **Hibrit Bulut Yapay Zekâ**: Yapay zekâ iş yükleri için çoklu bulut ve hibrit dağıtım kalıpları

#### İleri Düzey Özellikler
- **Yapay Zekâ İşlem Hattı Otomasyonu**: Azure Machine Learning işlem hatlarıyla MLOps entegrasyonu
- **İleri Düzey Güvenlik**: Sıfır güven kalıpları, özel uç noktalar ve gelişmiş tehdit koruması
- **Performans Optimizasyonu**: Yüksek aktarım hızlı yapay zekâ uygulamaları için ileri düzey ayarlama ve ölçeklendirme stratejileri
- **Küresel Dağıtım**: Yapay zekâ uygulamaları için içerik dağıtımı ve uç önbelleğe alma kalıpları

### Sürüm 3.0.0 (Planlandı) - Mevcut Sürümle Geçersiz Kılındı
#### Önerilen Eklemeler - Artık v3.0.0'da Uygulandı
- ✅ **Yapay Zekâ Odaklı İçerik**: Kapsamlı Microsoft Foundry entegrasyonu (Tamamlandı)
- ✅ **Etkileşimli Eğitimler**: Uygulamalı yapay zekâ atölyesi laboratuvarı (Tamamlandı)
- ✅ **İleri Düzey Güvenlik Modülü**: Yapay zekâya özgü güvenlik kalıpları (Tamamlandı)
- ✅ **Performans Optimizasyonu**: Yapay zekâ iş yükü ayarlama stratejileri (Tamamlandı)

### Sürüm 2.1.0 (Planlandı) - v3.0.0'da kısmen uygulandı
#### Küçük İyileştirmeler - Bazıları Mevcut Sürümde Tamamlandı
- ✅ **Ek Örnekler**: Yapay zekâ odaklı dağıtım senaryoları (Tamamlandı)
- ✅ **Genişletilmiş SSS**: Yapay zekâya özgü sorular ve sorun giderme (Tamamlandı)
- **Araç Entegrasyonu**: Geliştirilmiş IDE ve düzenleyici entegrasyonu kılavuzları
- ✅ **İzleme Kapsamının Genişletilmesi**: Yapay zekâya özgü izleme ve uyarı kalıpları (Tamamlandı)

#### Gelecek Sürümler İçin Hâlâ Planlanıyor
- **Mobil Uyumlu Belgeler**: Mobil öğrenme için duyarlı tasarım
- **Çevrimdışı Erişim**: İndirilebilir belge paketleri
- **Geliştirilmiş IDE Entegrasyonu**: AZD + yapay zekâ iş akışları için VS Code uzantısı
- **Topluluk Panosu**: Gerçek zamanlı topluluk ölçümleri ve katkı takibi

## Değişiklik Günlüğüne Katkıda Bulunma

### Değişiklikleri Bildirme
Bu depoya katkıda bulunurken, değişiklik günlüğü girişlerinin şunları içerdiğinden emin olun:

1. **Sürüm Numarası**: Anlamsal sürüm oluşturma kurallarına uygun (major.minor.patch)
2. **Tarih**: YYYY-MM-DD biçiminde yayın veya güncelleme tarihi
3. **Kategori**: Eklendi, Değiştirildi, Kullanımdan Kaldırılması Planlandı, Kaldırıldı, Düzeltildi, Güvenlik
4. **Açık Açıklama**: Nelerin değiştiğine dair kısa açıklama
5. **Etki Değerlendirmesi**: Değişikliklerin mevcut kullanıcıları nasıl etkilediği

### Değişiklik Kategorileri

#### Eklendi
- Yeni özellikler, belge bölümleri veya yetenekler
- Yeni örnekler, şablonlar veya öğrenme kaynakları
- Ek araçlar, betikler veya yardımcı programlar

#### Değiştirildi
- Mevcut işlevsellikte veya belgelerde yapılan değişiklikler
- Açıklığı veya doğruluğu artırmaya yönelik güncellemeler
- İçeriğin veya düzenin yeniden yapılandırılması

#### Kullanımdan Kaldırılması Planlandı
- Kademeli olarak kullanımdan kaldırılan özellikler veya yaklaşımlar
- Kaldırılması planlanan belge bölümleri
- Daha iyi alternatifleri bulunan yöntemler

#### Kaldırıldı
- Artık geçerli olmayan özellikler, belgeler veya örnekler
- Güncelliğini yitirmiş bilgiler veya kullanımdan kaldırılmış yaklaşımlar
- Yinelenen veya birleştirilmiş içerik

#### Düzeltildi
- Belgelerdeki veya koddaki hataların düzeltilmesi
- Bildirilen sorunların çözüme kavuşturulması
- Doğruluk veya işlevsellik iyileştirmeleri

#### Güvenlik
- Güvenlikle ilgili iyileştirmeler veya düzeltmeler
- Güvenlik en iyi uygulamalarına yönelik güncellemeler
- Güvenlik açıklarının giderilmesi

### Anlamsal Sürüm Oluşturma İlkeleri

#### Ana Sürüm (X.0.0)
- Kullanıcının işlem yapmasını gerektiren geriye dönük uyumsuz değişiklikler
- İçeriğin veya düzenin önemli ölçüde yeniden yapılandırılması
- Temel yaklaşımı veya yöntemi değiştiren değişiklikler

#### Ara Sürüm (X.Y.0)
- Yeni özellikler veya içerik eklemeleri
- Geriye dönük uyumluluğu koruyan iyileştirmeler
- Ek örnekler, araçlar veya kaynaklar

#### Yama Sürümü (X.Y.Z)
- Hata düzeltmeleri ve düzeltmeler
- Mevcut içerikte küçük iyileştirmeler
- Açıklamalar ve küçük iyileştirmeler

## Topluluk Geri Bildirimleri ve Önerileri

Bu öğrenme kaynağını geliştirmek için topluluktan aktif olarak geri bildirim bekliyoruz:

### Geri Bildirim Nasıl Sağlanır?
- **GitHub Sorunları**: Sorunları bildirin veya iyileştirme önerilerinde bulunun (Yapay zekâya özgü sorunlarınızı iletebilirsiniz)
- **Discord Tartışmaları**: Fikirlerinizi paylaşın ve Microsoft Foundry topluluğuyla etkileşim kurun
- **Çekme İstekleri**: Özellikle yapay zekâ şablonları ve kılavuzları olmak üzere içerikte doğrudan iyileştirmelere katkıda bulunun
- **Microsoft Foundry Discord**: Katılın: #AZD + yapay zekâ tartışmaları için Azure kanalı
- **Topluluk Forumları**: Azure geliştiricilerine yönelik daha geniş kapsamlı tartışmalara katılın

### Geri Bildirim Kategorileri
- **Yapay Zekâ İçeriğinin Doğruluğu**: Yapay zekâ hizmeti entegrasyonu ve dağıtım bilgilerine yönelik düzeltmeler
- **Öğrenme Deneyimi**: Yapay zekâ geliştiricileri için öğrenme akışının iyileştirilmesine yönelik öneriler
- **Eksik Yapay Zekâ İçeriği**: Ek yapay zekâ şablonları, kalıpları veya örnekleri için talepler
- **Erişilebilirlik**: Farklı öğrenme gereksinimlerine yönelik iyileştirmeler
- **Yapay Zekâ Araç Entegrasyonu**: Yapay zekâ geliştirme iş akışlarıyla daha iyi entegrasyona yönelik öneriler
- **Üretim Ortamı Yapay Zekâ Kalıpları**: Kurumsal yapay zekâ dağıtım kalıpları talepleri

### Yanıt Taahhüdü
- **Sorun Yanıtı**: Bildirilen sorunlar için 48 saat içinde
- **Özellik Talepleri**: Bir hafta içinde değerlendirme
- **Topluluk Katkıları**: Bir hafta içinde inceleme
- **Güvenlik Sorunları**: Hızlandırılmış yanıtla en yüksek öncelik

## Bakım Takvimi

### Düzenli Güncellemeler
- **Aylık İncelemeler**: İçerik doğruluğu ve bağlantıların doğrulanması
- **Üç Aylık Güncellemeler**: Önemli içerik eklemeleri ve iyileştirmeleri
- **Altı Aylık İncelemeler**: Kapsamlı yeniden yapılandırma ve iyileştirme
- **Yıllık Sürümler**: Önemli iyileştirmeler içeren ana sürüm güncellemeleri

### İzleme ve Kalite Güvencesi
- **Otomatik Testler**: Kod örneklerinin ve bağlantıların düzenli olarak doğrulanması
- **Topluluk Geri Bildirimlerinin Entegrasyonu**: Kullanıcı önerilerinin düzenli olarak dahil edilmesi
- **Teknoloji Güncellemeleri**: En yeni Azure hizmetleri ve azd sürümleriyle uyum
- **Erişilebilirlik Denetimleri**: Kapsayıcı tasarım ilkelerine uygunluğun düzenli olarak incelenmesi

## Sürüm Destek Politikası

### Mevcut Sürüm Desteği
- **En Son Ana Sürüm**: Düzenli güncellemelerle tam destek
- **Önceki Ana Sürüm**: 12 ay boyunca güvenlik güncellemeleri ve kritik düzeltmeler
- **Eski Sürümler**: Yalnızca topluluk desteği; resmî güncelleme yok

### Geçiş Kılavuzu
Ana sürümler yayımlandığında şunları sağlarız:
- **Geçiş Kılavuzları**: Adım adım geçiş talimatları
- **Uyumluluk Notları**: Geriye dönük uyumsuz değişikliklerle ilgili ayrıntılar
- **Araç Desteği**: Geçişe yardımcı olacak betikler veya yardımcı programlar
- **Topluluk Desteği**: Geçişle ilgili sorular için özel forumlar

---

**Gezinme**
- **Önceki Ders**: [Çalışma Kılavuzu](resources/study-guide.md)
- **Sonraki Ders**: Şuraya dön: [Ana README](README.md)

**Güncel Kalın**: Öğrenme materyallerindeki yeni sürümler ve önemli güncellemeler hakkında bildirim almak için bu depoyu izleyin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->