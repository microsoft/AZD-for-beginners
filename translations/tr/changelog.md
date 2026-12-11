# Değişiklik Günlüğü - AZD For Beginners

## Giriş

Bu değişiklik günlüğü, AZD For Beginners deposundaki dikkate değer tüm değişiklikleri, güncellemeleri ve iyileştirmeleri belgeler. Anlamsal sürüm oluşturma ilkelerini izliyor ve kullanıcıların sürümler arasındaki değişiklikleri anlamasına yardımcı olmak için bu günlüğü tutuyoruz.

## Öğrenme Hedefleri

Bu değişiklik günlüğünü inceleyerek şunları yapabileceksiniz:
- Yeni özelliklerden ve eklenen içeriklerden haberdar olmak
- Mevcut belgelerde yapılan iyileştirmeleri anlamak
- Doğruluğu sağlamak için hata düzeltmelerini ve düzeltmeleri takip etmek
- Öğrenme materyallerinin zaman içindeki gelişimini izlemek

## Öğrenme Çıktıları

Değişiklik günlüğü girdilerini inceledikten sonra şunları yapabileceksiniz:
- Öğrenme için sunulan yeni içerikleri ve kaynakları belirlemek
- Hangi bölümlerin güncellendiğini veya iyileştirildiğini anlamak
- En güncel materyallere göre öğrenme yolunuzu planlamak
- Gelecekteki iyileştirmeler için geri bildirim ve öneriler sunmak

## Sürüm Geçmişi

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry uzantısı 1.0 artık genel kullanıma sunuldu

Sürüm `microsoft.foundry` 1.0 paketi **yayında ve genel kullanıma sunuldu**, duyurulduğu üzere [5 Kasım 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurs artık yakında çıkacak sürümü değil, yayımlanmış GA iş akışını öğretiyor. AZD'yi kullanmaya başlamak için **1.37.0 veya üzerini** kullanın `azd ext install microsoft.foundry`.

#### Bu kurs güncellemesinde sunulanlar
- İngilizce kılavuz, varsayılan yükleme yolu olarak GA paketini kullanıyor ve bağımsız olarak sürümlendirilen yedi temel uzantısını açıklıyor.
- Bir [barındırılan aracı tanıtımı](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) upstream Python Agent Framework Responses API örneğini, güncel uv'yi, Python 3.13 veya üzerini, yeni/mevcut proje seçimini, modelin yeniden kullanımını ve incelemesini kapsıyor `azure.yaml`.
- Yerelden buluta iş akışı; Agent Inspector ile test etmeyi, Azure destekli model çağrısı maliyetlerini, uzaktan kod derlemelerini, dağıtılan uygulamayı çağırmayı, bulut izlemesini, dağıtım önizlemesini, günlükleri ve tanılamayı kapsıyor.
- Ayrı değerlendirme kılavuzu; veri kümelerinin oluşturulmasını ve incelenmesini kapsıyor/rubrikleri, adlandırılmış bir değerlendirmenin yapılandırılmasını, varlıkların kaydedilmesini ve sonuçların incelenmesini. Eski değerlendirme/optimizasyonu yönergeleri mevcut sürümün temelini değil, geçiş geçmişini oluşturuyor.
- Foundry CI/CD kılavuzu; çalıştırıcı uzantısının yüklenmesini, kimliği doğrulanmış dağıtımı, değerlendirme varlıklarına/erişimi ve açık bir kalite eşiğini kapsıyor.
- Temizleme kılavuzu, yeni oluşturulan Foundry projeleri ile yeniden kullanılanları birbirinden ayırıyor. Atölye, örneğe özgü testlerinin yerine geçmeden ayrı GA alıştırmasına bağlantı veriyor.
- Kurs gezintisi, öğrenme hedefleri, kurulum önkoşulları, başvuru belgesi, SSS ve çalışma kılavuzu GA iş akışını yansıtıyor. Oluşturulan çeviriler elle düzenlenmiyor.

#### İnceleme kapsamı
- GA duyurusu, bağlantı verilen Microsoft Learn kılavuzu ve upstream örnek yapılandırması temel alınmıştır. Canlı Azure sağlama, dağıtım, model çağrısı veya değerlendirme yapılmamıştır.
- Paketin GA olması; isteğe bağlı her özelliğin, bağımsız uzantının veya SDK'nın GA olduğu anlamına gelmez ve örneklerin üretim için uygunluğunu onaylamaz.

### [v3.24.0]- 2026-11-04

#### Düzeltildi
- İngilizce kurs gezintisi, taşınan sayfa yolları, eksik bağlantı hedefleri ve güncelliğini yitirmiş harici başvurular düzeltildi. Bunlara Bölüm 2'deki üretim yapay zekâ kılavuzu bağlantısı da dahildir.
- Güncel kılavuz; yayımlanmış AZD 1.37.2, agents 1.0.0-beta.23 ve evaluations 1.0.0-beta.2 sürümlerine göre incelendi. Ayrı `azd ai eval` iş akışı ve optimizasyon yapılandırması geçişi belgelendi.
- Desteklenmeyen CLI bayrakları, kimlik doğrulama sınırları, düz metin ortam değişkeni/gizli dizin yönergeleri, altyapı güncellemeleri, model yapılandırması ve yıkıcı kurtarma örnekleri düzeltildi.
- Atölye; gerçek kancalar, yapılandırma girdileri, değerlendirme testleri, red-team işlemlerine giriş noktaları ve gözlemlenebilirlik de dahil olmak üzere güncel AI Agents örneğine göre yenilendi.
- Örnek uygulamayla ilgili iddialar düzeltildi ve ilişkili uygulama/altyapısı/yapılandırma sorunları giderildi. Perakende mimarisi materyalinin tamamlanmış, çalışan bir uygulamadan farklı olduğu açıkça belirtildi.
- CodeQL dil matrisi geri yüklendi, dev container için desteklenen Node.js 24 seçildi ve kurulum doğrulayıcılarının başarısız sürüm komutlarını bildirmesi sağlandı.

#### Eklendi
- Yalnızca İngilizce için çevrimdışı bağlantı/denetleyicisi, regresyon testleri ve atölyeyi katı modda da derleyen bir belge iş akışı eklendi. Oluşturulan çeviriler ve çevrilmiş görseller kapsam dışı bırakıldı.

#### Doğrulama kapsamı
- Kaynak, sözdizimi, yapılandırma, yerel davranış ve ağ bağlantısı denetimleri; canlı Azure dağıtılabilirliğini, kotayı, RBAC'yi, bölgesel model kullanılabilirliğini, faturalandırmayı, güvenlik uyumluluğunu veya üretime hazır olmayı kanıtlamaz.
- Aşağıdaki eski girdiler tarihsel kayıtlardır; güncel komut veya sürüm yönergeleri değildir.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 Yenilemesi: Sürüm Güncelliği Güncellemesi
**Bu sürüm, kursu yeniden `azd` `1.27.1` (Temmuz 2026'daki en son kararlı sürüme) ve güncel önizleme AI agent uzantısına göre doğruluyor `azure.ai.agents` `1.0.0-beta.5`, böylece 1.26.0, 1.27.0 ve 1.27.1 sürümlerinin ardından tüm "şuna göre doğrulandı" başlıkları güncelleniyor.**

#### Değiştirildi
- **✅ Doğrulama temeli güncellendi** döneminden `azd 1.25.6` (Haziran 2026) dönemine `azd 1.27.1` (Temmuz 2026) kök README'de, tüm bölüm README'lerinde, Bölüm 1 dev-container dersinde (sabitlenmiş sürüm örnekleri de dahil olmak üzere), Bölüm 4 özel şablonlar dersinde, Bölüm 5 çoklu aracı dersinde ve atölye belgelerinde
- **🤖 Bölüm 2'nin temeli yenilendi** döneminden `azd 1.23.12` (Mart 2026) dönemine `azd 1.27.1` genelinde `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`ve `microsoft-foundry-integration.md`; doğrulama notlarının tarihleri 2026-07-13 olarak güncellendi
- **🧩 AI agent uzantısı yükseltildi** sürümünden `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` güncel sürüme `1.0.0-beta.5` Bölüm 2 README'sinde ve `agents.md`
- **🧪 Atölye doğrulama örneğinin** (`azd version` çıktısı) şuna güncellendi: `1.27.1`

#### İlgili azd sürümleriyle ilgili notlar (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions için Flex Consumption desteği, `azd config sub-filter` kiracı başına abonelik filtreleri, kendi içinde tüm bileşenleri barındıran uzantı paketleri (`azd x pack --bundle`)ve `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry projelerini/doğrudan `azure.yaml` (Bicep kullanmadan/Terraform kullanmadan başlatma), App Service için kapsayıcı dağıtım desteği (`host: appservice` + `language: docker`), doğrudan `-s/--source` komutlar için `azd extension` ve `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` bayrağı `azd extension install`; kullanımdan kaldırılmış modeller varsayılan olarak katalogdan çıkarıldı/; kota istemleri varsayılan olarak hariç tutuldu ve çeşitli hatalar düzeltildi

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

#### Başlangıç Düzeyindeki Eksiklerin Giderilmesi #2: Şablon Yazma, Dev Containers, Pulumi, Azure DevOps, Hizmet Sorumluları ve Daha Fazlası
**Bu sürüm, azd-coverage analizinin ortaya çıkardığı kalan orta düzeydeki eksikleri gideriyor: kendi şablonunuzu yazma ve yayımlama, tekrarlanabilir dev-container/Codespaces ortamları, Pulumi altyapı sağlayıcısı, Azure DevOps CI/CD tanıtımı, hizmet sorumlusu kimlik doğrulaması, barındırıcı seçimi kılavuzu (AKS/Spring Apps), `azd restore`/`azd package` açıklamaları, kanca hata işleme ve ekip/paylaşılan ortam uygulamaları.**

#### Eklendi
- **🧱 Yeni Bölüm 4 dersi** `docs/chapter-04-infrastructure/custom-templates.md` — kendi azd şablonunuzu yazma: gerekli yapı (`azure.yaml`, `infra/`, `src/`), `metadata.template` alanı, altyapıyı `uniqueString()` kaynak belirteci ve `azd-env-name` etiketiyle parametreleştirme, yerel olarak test etme `azd init --template <local-path>`, GitHub'da yayımlama ve Awesome AZD galerisine gönderme
- **📦 Yeni Bölüm 1 dersi** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers ve GitHub Codespaces ile tekrarlanabilir azd ortamları: minimal bir `.devcontainer/devcontainer.json` resmî `ghcr.io/azure/azure-dev/azd` özelliğini kullanan, dile özgü özellikler içeren `docker-in-docker` kapsayıcı barındırıcıları için `azd auth login --use-device-code` uzaktan oturum açma için
- **🧩 Pulumi ve azd** bölümü `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi klasör düzeni, azd ortamlarına eşlenen yığınlar, gerekli çıktılar/etiketleme ve aynı `azd up` / `azd down` iş akışı
- **🎯 Barındırıcı seçimi kılavuzu** bölümünde `docs/chapter-04-infrastructure/provisioning.md` şunların başlangıç düzeyine uygun bir karşılaştırması `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`ve `springapp`; AKS veya Azure Spring Apps'in hangi durumlarda seçileceğine ilişkin kılavuzla birlikte
- **🛠️ Azure DevOps CI/CD tanıtımı** bölümünde `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, iş yükü kimliği birleştirmeli hizmet bağlantısı (OIDC), oluşturulan `azure-dev.yml`ve değişken grubu kurulumu
- **🔑 Hizmet Sorumluları (Desen 4)** şuraya eklendi: `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, etkileşimsiz `azd auth login` istemci gizli dizisiyle veya birleştirilmiş/OIDC kimlik bilgileri; ne zaman kullanılacakları ve kimlik bilgilerinin güvenli saklanması
- **🪝 Kanca hata işleme** alt bölümü `docs/chapter-04-infrastructure/deployment-guide.md` — çıkış kodları ve `set -e`, `continueOnError`, kancaları tek başına test etme `azd hooks run`, işletim sistemine özgü kabuklar ve `--debug`
- **👥 Ekip / paylaşılan ortamlar** bölümü `docs/chapter-03-configuration/configuration.md` içinde nelerin bulunduğu `.azure/`, nelerin gitignore'a eklenmesi gerektiği, geliştirici başına ortamlar `azd env list`/`select`ve CI'da ortam değerlerinin sağlanması/CD
- **🧰 `azd restore` ve genişletilmiş `azd package`** açıklamalar `resources/cheat-sheet.md` — bağımlılıkları geri yükleme ve dağıtılabilir bir yapıtı dağıtmadan derleme

#### Değiştirildi
- **🧭 Bölüm 4 dersleri tablosu** yeni "Kendi Şablonunuzu Yazma" dersini içerecek şekilde güncellendi (3. Ders)
- **🧭 Bölüm 1 dersleri tablosu** yeni "Dev Containers ve Codespaces" dersini içerecek şekilde güncellendi (5. Ders); gezinme altbilgileri şu bölümler arasında bağlandı: `bring-your-own-app.md` ve `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Başlangıç Düzeyindeki Eksiklerin Giderilmesi: Uygulamalı Çoklu Aracı Dersi, "Kendi Uygulamanızı Getirin", Terraform ve CI/CD Tanıtımı
**Bu sürüm, iki yeni uygulamalı ders ekleyerek başlangıç düzeyindekiler için eksiksiz bir kılavuzdaki en büyük boşlukları gideriyor (dağıtılabilir bir çoklu aracı tanıtımı ve mevcut bir uygulamaya azd ekleme), başlangıç düzeyine uygun bir kancalara giriş, Terraform ve azd bölümü, adım adım GitHub Actions işlem hattı tanıtımı, yeni önizleme uzantılarına ilişkin açıklama ve açık bir dağıtım doğrulama kontrol listesi.**

#### Eklendi
- **🤝 Yeni Bölüm 5 dersi** `docs/chapter-05-multi-agent/multi-agent-basics.md` — tamamen uygulamalı, dağıtılabilir iki aracılı bir tanıtım (orkestratör + uzmanlar) gerçek bir şablon kullanılarak (`contoso-creative-writer`), çoklu aracının ne zaman kullanılacağını, `azd up` iş akışını, dağıtılan kaynakları anlamayı, aracılar arası izlemeyi, özelleştirmeyi ve temizlemeyi kapsıyor
- **📦 Yeni Bölüm 1 dersi** `docs/chapter-01-foundation/bring-your-own-app.md` — mevcut bir projeye azd ekleme `azd init` ("geçerli dizindeki kodu kullan")anlama `azure.yaml` ve `infra/`, `azd infra generate`, barındırıcı algılama ve dağıtım `azd up`
- **🌐 Terraform ve azd** bölümü eklendi `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` yapılandırması, `.tf` klasör düzeni, gerekli `AZURE_*` çıktılar ve `azd-env-name` etiketleme ve aynı `azd up` / `azd down` iş akışı (Terraform desteğinin mevcut olduğu söylenmesine karşın yalnızca Bicep'in gösterildiği eksikliği gideriyor)
- **⚙️ GitHub Actions adım adım anlatımı** bölümünde `docs/chapter-08-production/production-ai-practices.md` — GitHub deposundan otomatik dağıtımlara: `azd pipeline config`, OIDC federasyon kimlik bilgileri (saklanan gizli bilgiler olmadan)oluşturulan `azure-dev.yml`ve gizli bilgiler ile değişkenler arasındaki farkı açıklayan yönergeler
- **🪝 Kancalara yeni başlayanlar için “Kancalarda yeni misiniz?” tanıtımı** bölümünde `docs/chapter-04-infrastructure/deployment-guide.md` — kancanın ne olduğu, kanca aşamalarını gösteren bir tablo, ilk basit kanca ve kancaları elle çalıştırma `azd hooks run`
- **✅ "Dağıtımınızı Doğrulayın” kontrol listesi** 5. Adıma eklendi `docs/chapter-01-foundation/first-project.md` — duman testi, sağlık uç noktası denetimi ve açık başarı ölçütleri
- **🧩 Yeni önizleme uzantıları için açıklama** `azure.ai.skills` ve `azure.ai.connections` (bunların ne olduğu ve ne zaman kullanılacağı) bölümünde `docs/chapter-08-production/production-ai-practices.md`

#### Değiştirildi
- **🧭 5. Bölüm dersleri tablosu** düzeltildi: `multi-agent-basics.md` artık 1. Ders (uygulamalı tek ders)olarak gösteriliyor; 2. Ders'in 6. Bölüm'de yer aldığı ve Retail senaryosunun tek komutla kullanılabilen bir şablon değil, mimari taslak olduğu açıkça belirtiliyor
- **🧭 1. Bölüm dersleri tablosu** artık yeni “Kendi Uygulamanı Getir” dersini içeriyor (4. Ders)
- **🔗 Gezinme altbilgileri** güncellendi: `first-project.md` artık şuraya yönlendiriyor: `bring-your-own-app.md`

#### Düzeltildi
- **🧱 “Var olduğu söylenen ama bulunmayan” Terraform boşluğu kapatıldı** — kursta daha önce Terraform desteğinden söz ediliyor, ancak gösterilmiyordu
- **🔀 Yanıltıcı 5. Bölüm çapraz bağlantıları düzeltildi** bunlar, yalnızca bir mimari taslak varken tam bir çok aracılı uygulama varmış izlenimi veriyordu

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

#### AZD 1.25.6 yenilemesi, tam aracı yaşam döngüsü komutları ve Aspire markasının yenilenmesi
**Bu sürüm, kursun şu sürüme göre yeniden doğrulanmasını sağlar: `azd` `1.25.6` (Haziran 2026) ve `azure.ai.agents` `0.1.40-preview` uzantısı; yapay zekâ yönergelerini “bir aracı iskeleti oluşturma”dan tam aracı yaşam döngüsünü kapsayacak şekilde genişletir (test et → değerlendir → iyileştir → incele → sil), yeni `azure.ai.skills` ve `azure.ai.connections` önizleme uzantılarını tanıtır ve “.NET Aspire” ürün adının “Aspire” olarak yenilendiğini belirtir.**

#### Eklendi
- **🔁 Tam aracı yaşam döngüsü kapsamı** belgeler genelinde yeni başlayanlar ve yapay zekâ mühendisleri için:
  - `docs/chapter-01-foundation/azd-basics.md` — Yaşam döngüsü tablosu (iskelet oluştur → test et → ölç → iyileştir → incele → temizle) Uzantılar ve Yapay Zekâ Komutları bölümüne eklendi
  - `docs/chapter-08-production/production-ai-practices.md` — “Aracı Yaşam Döngüsünü Yönetme” başlıklı yeni bölüm; şunları kapsıyor: `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ve `delete --force`
  - `resources/cheat-sheet.md` — Yapay Zekâ Aracı Komutları şu öğelerle genişletildi: `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, ve `delete --force`
- **🧩 Yeni önizleme uzantıları** belgelendi: `azure.ai.skills` (yeniden kullanılabilir aracı becerileri) ve `azure.ai.connections` (Foundry bağlantıları) uzantılar tablosuna ve kısa başvuru kılavuzuna eklendi
- **⏱️ Yanıt zamanlaması yönergeleri** — `azd ai agent invoke` örneklerde artık toplam gecikmenin ve ilk bayta kadar geçen sürenin yazdırıldığı belirtiliyor
- **📌 Sürüm başlığı** kök README dosyasında öğrencileri şu adrese yönlendiriyor: `azd version` ve `azd upgrade`

#### Değiştirildi
- **✅ Doğrulama temeli güncellendi** şu tarihten `azd 1.23.12` (Mart 2026) şu tarihe `azd 1.25.6` (Haziran 2026) tüm bölüm README dosyalarında ve atölye belgelerinde
- **🤖 2. Bölüm uzantı notu** şu sürümden güncellendi: `azure.ai.agents` `0.1.18-preview` şu sürüme: `0.1.40-preview`
- **🧪 Atölye doğrulama örneğinin** (`azd version` çıktısı) şu sürüme güncellendi: `1.25.6`
- **🧭 README “azd'de Yenilikler”"** uçtan uca aracı yaşam döngüsünü, yeni yapay zekâ uzantılarını ve yakın zamanda yapılan kullanım kolaylığı düzeltmelerini öne çıkaracak şekilde yenilendi (`azd init` yinelenen işlemlerin güvenli biçimde tekrarlanabilmesi, `azd auth login` eski belirteçlerin temizlenmesi, `azd tool` ilk çalıştırma istemi)
- **📖 2. Bölüm agents.md dosyası (4. Seçenek)** öğrencileri dağıtım sonrası yaşam döngüsü komutlarına yönlendiriyor; artık burada sonlanmıyor `azd up`

#### Düzeltildi
- **🏷️ Ürün adlandırması** — Aspire markasının yenilendiğine dair bir not eklendi (“.NET Aspire” artık yalnızca “Aspire” olarak adlandırılıyor); azd'nin Aspire desteği değişmedi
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

#### Yeni Başlayanların Oryantasyonunun Netleştirilmesi, Kurulum Doğrulaması ve AZD Komutlarının Son Temizliği
**Bu sürüm, AZD 1.23 doğrulama taramasını yeni başlayanlara odaklı bir belge incelemesiyle tamamlıyor: AZD öncelikli kimlik doğrulama yönergelerini netleştiriyor, yerel kurulum doğrulama betikleri ekliyor, önemli komutları canlı AZD CLI'ye göre doğruluyor ve değişiklik günlüğü dışındaki eski İngilizce kaynaklı komut başvurularını kaldırıyor.**

#### Eklendi
- **🧪 Yeni başlayanlara yönelik kurulum doğrulama betikleri** ile `validate-setup.ps1` ve `validate-setup.sh` öğrencilerin 1. Bölüm'e başlamadan önce gerekli araçlara sahip olduklarını doğrulamalarını sağlar
- **✅ Başlangıçta kurulum doğrulama adımları** kök README dosyasına ve 1. Bölüm README dosyasına eklendi; böylece eksik önkoşullar, önceden belirleniyor `azd up`

#### Değiştirildi
- **🔐 Yeni başlayanlar için kimlik doğrulama yönergeleri** artık tutarlı biçimde `azd auth login` AZD iş akışlarının birincil yöntemi olarak ele alıyor; `az login` Azure CLI komutları doğrudan kullanmıyorsanız isteğe bağlı olduğu belirtiliyor
- **📚 1. Bölüm'e başlangıç akışı** öğrencileri kurulum, kimlik doğrulama ve ilk dağıtım adımlarından önce yerel kurulumlarını doğrulamaya yönlendiriyor
- **🛠️ Doğrulayıcı mesajları** artık yalnızca AZD kullanan yeni başlayanlar için engelleyici gereksinimleri isteğe bağlı Azure CLI uyarılarından açıkça ayırıyor
- **📖 Yapılandırma, sorun giderme ve örnek belgeleri** önceden bağlam belirtilmeden birlikte sunulan AZD kimlik doğrulaması gereksinimi ile isteğe bağlı Azure CLI oturum açma işlemini artık birbirinden ayırıyor

#### Düzeltildi
- **📋 İngilizce kaynaklı kalan komut başvuruları** güncel AZD biçimlerini kullanacak şekilde güncellendi; bunlara şunlar dahil: `azd config show` kısa başvuru kılavuzunda ve `azd monitor --overview` Azure Portal genel bakış yönergelerinin amaçlandığı yerde
- **🧭 1. Bölüm'deki yeni başlayanlara yönelik iddialar** tüm şablonlar ve Azure kaynaklarında sıfır hata ya da geri alma davranışının garanti edildiği izlenimini vermemek için yumuşatıldı
- **🔎 Canlı CLI doğrulaması** şunlar için güncel desteği doğruladı: `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, ve `azd down --force --purge`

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
**Bu sürüm, belgeleri şu sürüme göre doğrular: `azd` `1.23.12`, eski AZD komut örneklerini günceller, yapay zekâ modeli yönergelerini güncel varsayılanlara göre yeniler ve atölye talimatlarını GitHub Codespaces'in ötesine genişleterek dev container'ları ve yerel klonları da destekler.**

#### Eklendi
- **✅ Temel bölümlere ve atölye belgelerine doğrulama notları** öğrencilerin yeni veya eski CLI derlemelerinde test edilen AZD temelini açıkça görmesi için
- **⏱️ Dağıtım zaman aşımı yönergeleri** kullanılarak yapılan uzun süreli yapay zekâ uygulaması dağıtımları için `azd deploy --timeout 1800`
- **🔎 Uzantı inceleme adımları** ile `azd extension show azure.ai.agents` yapay zekâ iş akışı belgelerinde
- **🌐 Daha geniş atölye ortamı yönergeleri** MkDocs ile GitHub Codespaces'i, dev container'ları ve yerel klonları kapsıyor

#### Değiştirildi
- **📚 Bölüm giriş README dosyaları** artık doğrulamanın şu sürüme göre yapıldığını tutarlı biçimde belirtiyor: `azd 1.23.12` temel bilgiler, yapılandırma, altyapı, çoklu aracılar, dağıtım öncesi işlemler, sorun giderme ve üretim bölümlerinde
- **🛠️ AZD komut başvuruları** belgelerin tamamında güncel biçimleri kullanacak şekilde güncellendi:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` veya `azd env get-value(s)` bağlama göre
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights genel bakışının amaçlandığı yerde
- **🧪 Önizleme sağlama örnekleri** şu anki desteklenen kullanımları yansıtacak şekilde basitleştirildi; örneğin `azd provision --preview` ve `azd provision --preview -e production`
- **🧭 Atölye akışı** öğrencilerin yalnızca Codespaces kullanacakları varsayılmadan laboratuvarları Codespaces'te, bir dev container'da veya yerel klonda tamamlayabilmeleri için güncellendi
- **🔐 Kimlik doğrulama yönergeleri** artık `azd auth login` AZD iş akışları için tercih ediyor; `az login` Azure CLI komutları doğrudan kullanıldığında isteğe bağlı olarak konumlandırılıyor

#### Düzeltildi
- **🪟 Windows kurulum komutları** güncel biçime göre standartlaştırıldı `winget` kurulum kılavuzundaki paket adlarının büyük/küçük harf kullanımı
- **🐧 Linux kurulum yönergeleri** desteklenmeyen dağıtıma özgü `azd` paket yöneticisi talimatlarının önüne geçecek ve uygun durumlarda sürüm varlıklarına yönlendirecek şekilde düzeltildi
- **📦 Yapay zekâ modeli örnekleri** şu tür eski varsayılanlardan güncellendi: `gpt-35-turbo` ve `text-embedding-ada-002` şu anki örneklere, örneğin: `gpt-4.1-mini`, `gpt-4.1`, ve `text-embedding-3-large`
- **📋 Dağıtım ve tanılama kod parçacıkları** günlüklerde, betiklerde ve sorun giderme adımlarında güncel ortam ve durum komutlarını kullanacak şekilde düzeltildi
- **⚙️ GitHub Actions yönergeleri** şu biçimden güncellendi: `Azure/setup-azd@v1.0.0` şu biçime: `Azure/setup-azd@v2`
- **🤖 MCP/Copilot onay yönergeleri** şu biçimden güncellendi: `azd mcp consent` şu biçime: `azd copilot consent list`

#### İyileştirildi
- **🧠 Yapay zekâ bölümü yönergeleri** artık önizlemeye bağlı davranışları daha iyi açıklıyor `azd ai` kiracıya özgü oturum açma, güncel uzantı kullanımı ve güncellenmiş model dağıtımı önerileri
- **🧪 Atölye talimatları** artık uygulamalı laboratuvarlar için daha gerçekçi sürüm örnekleri ve daha net ortam kurulum açıklamaları kullanıyor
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

#### AZD Yapay Zekâ CLI Komutları, İçerik Doğrulaması ve Şablonların Genişletilmesi
**Bu sürüm şunları ekler `azd ai`, `azd extension`, ayrıca `azd mcp` tüm yapay zekâ odaklı bölümlerde komut kapsamını genişletir, agents.md dosyasındaki bozuk bağlantıları ve kullanımdan kaldırılmış kodu düzeltir, hızlı başvuru sayfasını günceller ve Doğrulanmış açıklamalar ile yeni Azure AI AZD şablonları içeren Örnek Şablonlar bölümünü baştan düzenler.**

#### Eklendi
- **🤖 AZD AI CLI kapsamı** 7 dosyada (önceden yalnızca Bölüm 8'de bulunuyordu):
  - `docs/chapter-01-foundation/azd-basics.md` — Şunları tanıtan yeni "Uzantılar ve AI Komutları" bölümü `azd extension`, `azd ai agent init`, ve `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Seçenek 4: `azd ai agent init` karşılaştırma tablosuyla (şablon ve manifest yaklaşımı)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry için AZD Uzantıları" ve "Önce Aracı Dağıtımı" alt bölümleri
  - `docs/chapter-05-multi-agent/README.md` — Hızlı Başlangıç artık hem şablon hem de manifest tabanlı dağıtım yollarını gösteriyor
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Dağıtım bölümüne artık şu `azd ai agent init` seçeneği de eklendi
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "Tanılama için AZD AI Uzantı Komutları" alt bölümü
  - `resources/cheat-sheet.md` — Şunları içeren yeni "AI ve Uzantı Komutları" bölümü `azd extension`, `azd ai agent init`, `azd mcp`, ve `azd infra generate`
- **📦 Yeni AZD AI örnek şablonları** içinde `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel ve sesli sohbet desteğiyle .NET RAG sohbeti
  - **azure-search-openai-demo-java** — ACA kullanan Langchain4J tabanlı Java RAG sohbeti/AKS dağıtım seçenekleri
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding ve Prompty kullanan çok aracılı yaratıcı yazarlık uygulaması
  - **serverless-chat-langchainjs** — Ollama yerel geliştirme desteğiyle Azure Functions + LangChain.js + Cosmos DB kullanan sunucusuz RAG
  - **chat-with-your-data-solution-accelerator** — Yönetim portalı, Teams entegrasyonu ve PostgreSQL içeren kurumsal RAG hızlandırıcısı/Cosmos DB seçenekleri
  - **azure-ai-travel-agents** — .NET, Python, Java ve TypeScript sunucuları içeren çok aracılı MCP orkestrasyon referans uygulaması
  - **azd-ai-starter** — Minimal Azure AI altyapısı için Bicep başlangıç şablonu
  - **🔗 Awesome AZD AI Galerisi bağlantısı** — Şuraya referans [awesome-azd AI galerisi](https://azure.github.io/awesome-azd/?tags=ai) (80'den fazla şablon)

#### Düzeltildi
- **🔗 agents.md gezinme bağlantıları**: Önceki/Sonraki bağlantılar artık Bölüm 2 README ders sırasıyla eşleşiyor (Microsoft Foundry Entegrasyonu → Aracılar → AI Model Dağıtımı)
- **🔗 agents.md bozuk bağlantıları**: `production-ai-practices.md` şu şekilde düzeltildi: `../chapter-08-production/production-ai-practices.md` (3 oluşum)
- **📦 agents.md kullanımdan kaldırılmış kod**: Şunun yerine `opencensus` kullanıldı: `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md geçersiz API**: Şuradan taşındı: `max_tokens` şuradan `create_agent()` şuraya `create_run()` olarak `max_completion_tokens`
- **🔢 agents.md belirteç sayımı**: Kabaca yapılan `len//4` tahmini yerine `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Hizmetler "Cognitive Search + App Service" yerine "Azure AI Search + Azure Container Apps" olarak düzeltildi (varsayılan barındırma ortamı Ekim 2024'te değişti)
- **contoso-chat**: Açıklama, deponun gerçek başlığı ve teknoloji yığınıyla eşleşecek şekilde Azure AI Foundry + Prompty'ye atıfta bulunacak biçimde güncellendi

#### Kaldırıldı
- **ai-document-processing**: İşlevsel olmayan şablon referansı kaldırıldı (depo, AZD şablonu olarak herkese açık değil)

#### İyileştirildi
- **📝 agents.md alıştırmaları**: Alıştırma 1'e beklenen çıktı ve `azd monitor` adımı eklendi; Alıştırma 2'ye tam `FunctionTool` kayıt kodu eklendi; Alıştırma 3'te muğlak yönlendirmeler somut `prepdocs.py` komutlarla değiştirildi
- **📚 agents.md kaynakları**: Dokümantasyon bağlantıları güncel Azure AI Agent Service belgelerine ve hızlı başlangıç kılavuzuna yönlendirilecek şekilde güncellendi
- **📋 agents.md Sonraki Adımlar tablosu**: Bölümün tamamını kapsayan AI Workshop Lab bağlantısı eklendi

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

#### Kurs Gezinmesinin İyileştirilmesi
**Bu sürüm, geliştirilmiş tablo biçimiyle README.md bölüm gezinmesini iyileştiriyor.**

#### Değiştirildi
- **Kurs Haritası Tablosu**: Doğrudan ders bağlantıları, süre tahminleri ve karmaşıklık derecelendirmeleriyle geliştirildi
- **Klasör Temizliği**: Gereksiz eski klasörler kaldırıldı (dağıtım/, başlangıç/, dağıtım öncesi/, sorun giderme/)
- **Bağlantı Doğrulaması**: Kurs Haritası tablosundaki 21'den fazla dahili bağlantının tümü doğrulandı

### [v3.16.0] - 2026-02-05

#### Ürün Adı Güncellemeleri
**Bu sürüm, ürün referanslarını güncel Microsoft markalamasına göre güncelliyor.**

#### Değiştirildi
- **Microsoft Foundry → Microsoft Foundry**: Çeviri dosyaları dışındaki tüm dosyalardaki referanslar güncellendi
- **Azure AI Agent Service → Foundry Agents**: Hizmet adı güncel markalamayı yansıtacak şekilde güncellendi

#### Güncellenen Dosyalar
- `README.md` - Ana kurs açılış sayfası
- `changelog.md` - Sürüm geçmişi
- `course-outline.md` - Kurs yapısı
- `docs/chapter-02-ai-development/agents.md` - AI aracıları kılavuzu
- `examples/README.md` - Örnekler belgeleri
- `workshop/README.md` - Atölye açılış sayfası
- `workshop/docs/index.md` - Atölye dizini
- `workshop/docs/instructions/*.md` - Tüm atölye yönerge dosyaları

---

### [v3.15.0] - 2026-02-05

#### Büyük Depo Yeniden Yapılandırması: Bölüm Tabanlı Klasör Adları
**Bu sürüm, gezinmeyi kolaylaştırmak için belgeleri özel bölüm klasörleri altında yeniden yapılandırıyor.**

#### Klasör Adları Değiştirildi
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
- **📚 Bölüm README dosyaları**: Her bölüm klasöründe şu içeriklere sahip README.md dosyaları oluşturuldu:
  - Öğrenme hedefleri ve süre
  - Açıklamalarıyla ders tablosu
  - Hızlı başlangıç komutları
  - Diğer bölümlere gezinme bağlantıları

#### Değiştirildi
- **🔗 Tüm dahili bağlantılar güncellendi**: Tüm dokümantasyon dosyalarında 78'den fazla yol güncellendi
- **🗺️ Ana README.md**: Kurs Haritası yeni bölüm yapısına göre güncellendi
- **📝 örnekler/README.md**: Bölüm klasörlerine yapılan çapraz başvurular güncellendi

#### Kaldırıldı
- Eski klasör yapısı (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Depo Yeniden Yapılandırması: Bölüm Gezinmesi
**Bu sürüm, bölüm gezinmesi için README dosyaları ekledi (v3.15.0 sürümüyle geçersiz kılındı).**

---

### [v3.13.0] - 2026-02-05

#### Yeni AI Aracıları Kılavuzu
**Bu sürüm, Azure Developer CLI ile AI aracıları dağıtmaya yönelik kapsamlı bir kılavuz ekliyor.**

#### Eklendi
- **🤖 docs/microsoft-foundry/agents.md**: Şunları kapsayan kapsamlı kılavuz:
  - AI aracılarının ne olduğu ve sohbet robotlarından nasıl farklılaştığı
  - Üç hızlı başlangıç aracısı şablonu (Foundry Agents, Prompty, RAG)
  - Aracı mimarisi kalıpları (tek aracı, RAG, çoklu aracı)
  - Araç yapılandırması ve özelleştirme
  - İzleme ve ölçüm takibi
  - Maliyet değerlendirmeleri ve iyileştirme
  - Yaygın sorun giderme senaryoları
  - Başarı ölçütleriyle üç uygulamalı alıştırma

#### İçerik Yapısı
- **Giriş**: Yeni başlayanlar için aracı kavramları
- **Hızlı Başlangıç**: Şununla aracıları dağıtın: `azd init --template get-started-with-ai-agents`
- **Mimari Kalıpları**: Aracı kalıplarının görsel şemaları
- **Yapılandırma**: Araç kurulumu ve ortam değişkenleri
- **İzleme**: Application Insights entegrasyonu
- **Alıştırmalar**: Aşamalı uygulamalı öğrenme (Her biri 20-45 dakika)

---

### [v3.12.0] - 2026-02-05

#### DevContainer Ortamı Güncellemesi
**Bu sürüm, AZD öğrenme deneyimi için geliştirme kapsayıcısı yapılandırmasını modern araçlar ve daha iyi varsayılanlarla güncelliyor.**

#### Değiştirildi
- **🐳 Temel Görüntü**: Şuradan güncellendi: `python:3.12-bullseye` şuna: `python:3.12-bookworm` (en güncel Debian kararlı sürümü)
- **📛 Kapsayıcı Adı**: Daha anlaşılır olması için "Python 3" yerine "AZD for Beginners" olarak yeniden adlandırıldı

#### Eklendi
- **🔧 Yeni Dev Container Özellikleri**:
  - `azure-cli` Bicep desteği etkinleştirilmiş olarak
  - `node:20` (AZD şablonları için LTS sürümü)
  - `github-cli` şablon yönetimi için
  - `docker-in-docker` kapsayıcı uygulaması dağıtımları için

- **🔌 Bağlantı Noktası Yönlendirme**: Yaygın geliştirme ihtiyaçları için önceden yapılandırılmış bağlantı noktaları:
  - 8000 (MkDocs önizlemesi)
  - 3000 (Web uygulamaları)
  - 5000 (Python Flask)
  - 8080 (API'ler)

- **🧩 Yeni VS Code Uzantıları**:
  - `ms-python.vscode-pylance` - Gelişmiş Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions desteği
  - `ms-azuretools.vscode-docker` - Docker desteği
  - `ms-azuretools.vscode-bicep` - Bicep dil desteği
  - `ms-azure-devtools.azure-resource-groups` - Azure kaynak yönetimi
  - `yzhang.markdown-all-in-one` - Markdown düzenleme
  - `DavidAnson.vscode-markdownlint` - Markdown lint denetimi
  - `bierner.markdown-mermaid` - Mermaid şeması desteği
  - `redhat.vscode-yaml` - YAML desteği (azure.yaml için)
  - `eamodio.gitlens` - Git görselleştirme
  - `mhutchie.git-graph` - Git geçmişi

- **⚙️ VS Code Ayarları**: Python yorumlayıcısı, kaydetme sırasında biçimlendirme ve boşlukları temizleme için varsayılan ayarlar eklendi

- **📦 requirements-dev.txt güncellendi**:
  - MkDocs küçültme eklentisi eklendi
  - Kod kalitesi için pre-commit eklendi
  - Azure SDK paketleri eklendi (azure-identity, azure-mgmt-resource)

#### Düzeltildi
- **Oluşturma Sonrası Komut**: Artık kapsayıcı başlatıldığında AZD ve Azure CLI kurulumunu doğruluyor

---

### [v3.11.0] - 2026-02-05

#### Yeni Başlayanlara Uygun README Yenilemesi
**Bu sürüm, README.md dosyasını yeni başlayanlar için çok daha erişilebilir hâle getiriyor ve AI geliştiricileri için temel kaynaklar ekliyor.**

#### Eklendi
- **🆚 Azure CLI ve AZD Karşılaştırması**: Her aracın ne zaman kullanılacağına ilişkin uygulamalı örneklerle açık bir açıklama
- **🌟 Awesome AZD Bağlantıları**: Topluluk şablon galerisine ve katkı kaynaklarına doğrudan bağlantılar:
  - [Awesome AZD Galerisi](https://azure.github.io/awesome-azd/) - Dağıtıma hazır 200'den fazla şablon
  - [Şablon Gönder](https://github.com/Azure/awesome-azd/issues) - Topluluk katkısı
- **🎯 Hızlı Başlangıç Kılavuzu**: Basitleştirilmiş, başlangıca yönelik 3 adımlı bölüm (Yükle → Oturum aç → Dağıt)
- **📊 Deneyime Göre Gezinme Tablosu**: Geliştirici deneyimine göre nereden başlanacağına ilişkin açık yönlendirme

#### Değiştirildi
- **README Yapısı**: Aşamalı bilgi sunumu için yeniden düzenlendi; temel bilgiler öne alındı
- **Giriş Bölümü**: Yeni başlayanlara "The Magic of `azd up`" ifadesini açıklayacak şekilde yeniden yazıldı
- **Yinelenen İçerik Kaldırıldı**: Yinelenen sorun giderme bölümü kaldırıldı
- **Sorun Giderme Komutları**: Düzeltildi `azd logs` geçerli komutları kullanacak şekilde başvuru `azd monitor --logs`

#### Düzeltildi
- **🔐 Kimlik Doğrulama Komutları**: Eklendi `azd auth login` ve `azd auth logout` cheat-sheet.md dosyasına
- **Geçersiz Komut Başvuruları**: kalan başvurular kaldırıldı `azd logs` README sorun giderme bölümünden

#### Notlar
- **Kapsam**: Değişiklikler ana README.md ve resources/cheat-sheet.md dosyasında uygulandı
- **Hedef Kitle**: özellikle AZD'ye yeni başlayan geliştiricilere yönelik iyileştirmeler

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI Komut Doğruluğu Güncellemesi
**Bu sürüm, belgelerde mevcut olmayan AZD komutlarını düzelterek tüm kod örneklerinin geçerli Azure Developer CLI söz dizimini kullanmasını sağlar.**

#### Düzeltildi
- **🔧 Mevcut Olmayan AZD Komutları Kaldırıldı**: Geçersiz komutların kapsamlı denetimi ve düzeltilmesi:
  - `azd logs` (mevcut değil) → şunlarla değiştirildi: `azd monitor --logs` veya Azure CLI alternatifleri
  - `azd service` alt komutlar (mevcut değil) → şunlarla değiştirildi: `azd show` ve Azure CLI
  - `azd infra import/export/validate` (mevcut değil) → kaldırıldı veya geçerli alternatiflerle değiştirildi
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` bayraklar (mevcut değil) → kaldırıldı
  - `azd provision --what-if/--rollback` bayraklar (mevcut değil) → kullanılacak şekilde güncellendi `--preview`
  - `azd config validate` (mevcut değil) → şununla değiştirildi: `azd config list`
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
  - `docs/getting-started/installation.md`: Sabit kodlanmış `1.5.0` sürümü genel bir sürümle değiştirildi `1.x.x` ve sürüm notlarına bağlantı eklendi

#### Değiştirildi
- **Geri Alma Stratejileri**: Belgeler Git tabanlı geri alma yöntemini kullanacak şekilde güncellendi (AZD yerel bir geri alma özelliğine sahip değil)
- **Günlükleri Görüntüleme**: Başvurular değiştirildi `azd logs` başvuruları ile değiştirildi `azd monitor --logs`, `azd monitor --live`, ayrıca Azure CLI komutları eklendi
- **Performans Bölümü**: Mevcut olmayan paralel/ve artımlı dağıtım bayrakları kaldırıldı, geçerli alternatifler sunuldu

#### Teknik Ayrıntılar
- **Geçerli AZD Komutları**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Geçerli azd monitor Bayrakları**: `--live`, `--logs`, `--overview`
- **Kaldırılan Özellikler**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Notlar
- **Doğrulama**: Komutlar Azure Developer CLI v1.23.x sürümüne göre doğrulandı

---

### [v3.9.0] - 2026-02-05

#### Atölye Tamamlama ve Belge Kalitesi Güncellemesi
**Bu sürüm, etkileşimli atölye modüllerini tamamlar, tüm bozuk belge bağlantılarını düzeltir ve Microsoft AZD kullanan yapay zekâ geliştiricileri için genel içerik kalitesini artırır.**

#### Eklendi
- **📝 CONTRIBUTING.md**: Aşağıdakileri içeren yeni katkıda bulunma yönergeleri belgesi:
  - Sorun bildirme ve değişiklik önerme konusunda açık talimatlar
  - Yeni içerikler için belge standartları
  - Kod örneği yönergeleri ve commit mesajı kuralları
  - Topluluk katılımı bilgileri

#### Tamamlandı
- **🎯 Atölye Modülü 7 (Kapanış)**: Aşağıdakileri içeren kapanış modülü tamamen tamamlandı:
  - Atölyede elde edilen başarıların kapsamlı özeti
  - AZD, şablonlar ve Microsoft Foundry konularında edinilen temel kavramları kapsayan bölüm
  - Öğrenme yolculuğuna devam etmek için öneriler
  - Zorluk dereceleri belirtilmiş atölye görevleri
  - Topluluk geri bildirimi ve destek bağlantıları

- **📚 Atölye Modülü 3 (Yapısını İnceleme)**: Aşağıdakileri içeren öğrenme hedefleri güncellendi:
  - MCP sunucularıyla GitHub Copilot'ı etkinleştirme yönergeleri
  - AZD şablon klasörü yapısını anlama
  - Altyapı kodu (Bicep) düzenleme kalıpları
  - Uygulamalı laboratuvar talimatları

- **🔧 Atölye Modülü 6 (Dağıtımı Kaldırma)**: Aşağıdakiler tamamlandı:
  - Kaynak temizleme ve maliyet yönetimi hedefleri
  - `azd down` altyapıyı güvenli biçimde kaldırma kullanımı
  - Silinmek üzere işaretlenmiş bilişsel hizmetleri kurtarma yönergeleri
  - GitHub Copilot ve Azure Portal için ek keşif önerileri

#### Düzeltildi
- **🔗 Bozuk Bağlantı Düzeltmeleri**: 15'ten fazla bozuk dahili belge bağlantısı çözüldü:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md dosyasının yolları düzeltildi
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md ve production-ai-practices.md dosyalarının yolları düzeltildi
  - `docs/getting-started/first-project.md`: Mevcut olmayan cicd-integration.md, deployment-guide.md ile değiştirildi
  - `examples/retail-scenario.md`: SSS ve sorun giderme kılavuzu yolları düzeltildi
  - `examples/container-app/microservices/README.md`: Kurs ana sayfası ve dağıtım kılavuzu yolları düzeltildi
  - `resources/faq.md` ve `resources/glossary.md`: Yapay zekâ bölümü başvuruları güncellendi
  - `course-outline.md`: Eğitmen kılavuzu ve yapay zekâ atölyesi laboratuvarı başvuruları düzeltildi

- **📅 Atölye Durum Bandı**: "Yapım Aşamasında" durumundan Şubat 2026 tarihli etkin atölye durumuna güncellendi

- **🔗 Atölye Gezinmesi**: Atölye README.md dosyasındaki, mevcut olmayan lab-1-azd-basics klasörüne işaret eden bozuk gezinme bağlantıları düzeltildi

#### Değiştirildi
- **Atölye Sunumu**: "Yapım aşamasında" uyarısı kaldırıldı; atölye artık tamamlandı ve kullanıma hazır
- **Gezinme Tutarlılığı**: Tüm atölye modüllerinde modüller arası gezinmenin düzgün olması sağlandı
- **Öğrenme Yolu Başvuruları**: Bölümler arası başvurular doğru microsoft-foundry yollarını kullanacak şekilde güncellendi

#### Doğrulandı
- ✅ Tüm İngilizce Markdown dosyalarının dahili bağlantıları geçerli
- ✅ 0-7 arasındaki atölye modülleri öğrenme hedefleriyle birlikte tamamlandı
- ✅ Bölümler ve modüller arasında gezinme doğru çalışıyor
- ✅ İçerik, Microsoft AZD kullanan yapay zekâ geliştiricileri için uygun
- ✅ Başlangıç seviyesine uygun dil ve yapı içerik boyunca korundu
- ✅ CONTRIBUTING.md topluluk katkıcılarına açık yönergeler sunuyor

#### Teknik Uygulama
- **Bağlantı Doğrulama**: Otomatik PowerShell betiği tüm .md dahili bağlantılarını doğruladı
- **İçerik Denetimi**: Atölyenin eksiksizliği ve başlangıç seviyesine uygunluğu elle incelendi
- **Gezinme Sistemi**: Tutarlı bölüm ve modül gezinme kalıpları uygulandı

#### Notlar
- **Kapsam**: Değişiklikler yalnızca İngilizce belgelere uygulandı
- **Çeviriler**: Bu sürümde çeviri klasörleri güncellenmedi (otomatik çeviri daha sonra eşitlenecek)
- **Atölye Süresi**: Tamamlanan atölye artık 3-4 saatlik uygulamalı öğrenme sunuyor

---

### [v3.8.0] - 2025-11-19

#### İleri Düzey Belgeler: İzleme, Güvenlik ve Çoklu Aracı Kalıpları
**Bu sürüm, üretim dağıtımları için Application Insights tümleştirmesi, kimlik doğrulama kalıpları ve çoklu aracı koordinasyonu hakkında kapsamlı A düzeyi dersler ekler.**

#### Eklendi
- **📊 Application Insights Tümleştirme Dersi**: içinde `docs/pre-deployment/application-insights.md`:
  - otomatik sağlama özellikli, AZD odaklı dağıtım
  - Application Insights + Log Analytics için eksiksiz Bicep şablonları
  - Özel telemetri kullanan, çalışan Python uygulamaları (1.200'den fazla satır)
  - yapay zekâ/LLM izleme kalıpları (Microsoft Foundry Models belirteç/maliyet takibi)
  - 6 Mermaid diyagramı (mimari, dağıtılmış izleme, telemetri akışı)
  - 3 uygulamalı alıştırma (uyarılar, panolar, yapay zekâ izleme)
  - Kusto sorgusu örnekleri ve maliyet iyileştirme stratejileri
  - Canlı ölçüm akışı ve gerçek zamanlı hata ayıklama
  - Üretime hazır kalıplarla 40-50 dakikalık öğrenme süresi

- **🔐 Kimlik Doğrulama ve Güvenlik Kalıpları Dersi**: içinde `docs/getting-started/authsecurity.md`:
  - 3 kimlik doğrulama kalıbı (bağlantı dizeleri, Key Vault, yönetilen kimlik)
  - Güvenli dağıtımlar için eksiksiz Bicep altyapı şablonları
  - Azure SDK tümleştirmeli Node.js uygulama kodu
  - 3 eksiksiz alıştırma (yönetilen kimliği etkinleştirme, kullanıcı tarafından atanan kimlik, Key Vault döndürme)
  - Güvenlik için en iyi uygulamalar ve RBAC yapılandırmaları
  - Sorun giderme kılavuzu ve maliyet analizi
  - Üretime hazır parolasız kimlik doğrulama kalıpları

- **🤖 Çoklu Aracı Koordinasyon Kalıpları Dersi**: içinde `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordinasyon kalıbı (sıralı, paralel, hiyerarşik, olay odaklı, uzlaşma)
  - Eksiksiz düzenleyici hizmeti uygulaması (Python/Flask, 1.500'den fazla satır)
  - 3 özelleşmiş aracı uygulaması (Araştırmacı, Yazar, Editör)
  - İleti kuyruğa alma için Service Bus tümleştirmesi
  - Dağıtık sistemler için Cosmos DB durum yönetimi
  - Aracı etkileşimlerini gösteren 6 Mermaid diyagramı
  - 3 ileri düzey alıştırma (zaman aşımı işleme, yeniden deneme mantığı, devre kesici)
  - Maliyet dökümü ($240-565/ay) iyileştirme stratejileriyle birlikte
  - İzleme için Application Insights tümleştirmesi

#### Geliştirildi
- **Dağıtım Öncesi Bölümü**: Artık kapsamlı izleme ve koordinasyon kalıplarını içeriyor
- **Başlarken Bölümü**: Profesyonel kimlik doğrulama kalıplarıyla geliştirildi
- **Üretime Hazır Olma**: Güvenlikten gözlemlenebilirliğe kadar eksiksiz kapsam
- **Kurs Taslağı**: 3. ve 6. bölümlerdeki yeni derslere başvuracak şekilde güncellendi

#### Değiştirildi
- **Öğrenme İlerlemesi**: Kurs boyunca güvenlik ve izlemenin daha iyi tümleştirilmesi
- **Belge Kalitesi**: Tutarlı A düzeyi standartlar (95-97%) yeni derslerde
- **Üretim Kalıpları**: Kurumsal dağıtımlar için baştan sona eksiksiz kapsam

#### İyileştirildi
- **Geliştirici Deneyimi**: Geliştirmeden üretim izlemeye uzanan açık yol
- **Güvenlik Standartları**: Kimlik doğrulama ve gizli dizilerin yönetimi için profesyonel kalıplar
- **Gözlemlenebilirlik**: AZD ile eksiksiz Application Insights tümleştirmesi
- **Yapay Zekâ İş Yükleri**: Microsoft Foundry Models ve çoklu aracı sistemleri için özelleşmiş izleme

#### Doğrulandı
- ✅ Tüm derslerde eksiksiz ve çalışan kod bulunuyor (kod parçacıkları değil)
- ✅ Görsel öğrenme için Mermaid diyagramları (3 derste toplam 19)
- ✅ Doğrulama adımları içeren uygulamalı alıştırmalar (toplam 9)
- ✅ Üretime hazır Bicep şablonları şu araçla dağıtılabilir: `azd up`
- ✅ Maliyet analizi ve iyileştirme stratejileri
- ✅ Sorun giderme kılavuzları ve en iyi uygulamalar
- ✅ Doğrulama komutları içeren bilgi kontrol noktaları

#### Belge Derecelendirme Sonuçları
- **belgeler/dağıtım öncesi/application-insights.md**: - Kapsamlı izleme kılavuzu
- **belgeler/başlarken/authsecurity.md**: - Profesyonel güvenlik kalıpları
- **belgeler/dağıtım öncesi/coordination-patterns.md**: - İleri düzey çoklu aracı mimarileri
- **Genel Yeni İçerik**: - Tutarlı yüksek kalite standartları

#### Teknik Uygulama
- **Application Insights**: Log Analytics + özel telemetri + dağıtılmış izleme
- **Kimlik Doğrulama**: Yönetilen Kimlik + Key Vault + RBAC kalıpları
- **Çoklu Aracı**: Service Bus + Cosmos DB + Container Apps + düzenleme
- **İzleme**: Canlı ölçümler + Kusto sorguları + uyarılar + panolar
- **Maliyet Yönetimi**: Örnekleme stratejileri, saklama ilkeleri, bütçe denetimleri

### [v3.7.0] - 2025-11-19

#### Belge Kalitesi İyileştirmeleri ve Yeni Microsoft Foundry Models Örneği
**Bu sürüm, depo genelinde belge kalitesini artırır ve gpt-4.1 sohbet arayüzüne sahip eksiksiz bir Microsoft Foundry Models dağıtım örneği ekler.**

#### Eklendi
- **🤖 Microsoft Foundry Models Sohbet Örneği**: şurada çalışan uygulamayla eksiksiz gpt-4.1 dağıtımı `examples/azure-openai-chat/`:
  - Eksiksiz Microsoft Foundry Models altyapısı (gpt-4.1 model dağıtımı)
  - Konuşma geçmişi içeren Python komut satırı sohbet arayüzü
  - Güvenli API anahtarı depolama için Key Vault tümleştirmesi
  - Belirteç kullanımını izleme ve maliyet tahmini
  - Hız sınırlaması ve hata işleme
  - 35-45 dakikalık dağıtım kılavuzu içeren kapsamlı README
  - Üretime hazır 11 dosya (Bicep şablonları, Python uygulaması, yapılandırma)
- **📚 Belge Alıştırmaları**: Yapılandırma kılavuzuna uygulamalı alıştırmalar eklendi:
  - Alıştırma 1: Çoklu ortam yapılandırması (15 dakika)
  - Alıştırma 2: Gizli dizi yönetimi uygulaması (10 dakika)
  - Açık başarı ölçütleri ve doğrulama adımları
- **✅ Dağıtım Doğrulama**: Dağıtım kılavuzuna doğrulama bölümü eklendi:
  - Durum denetimi yordamları
  - Başarı ölçütleri kontrol listesi
  - Tüm dağıtım komutları için beklenen çıktılar
  - Hızlı sorun giderme başvurusu

#### Geliştirildi
- **örnekler/README.md**: A düzeyi kaliteye yükseltildi (93%):
  - azure-openai-chat ilgili tüm bölümlere eklendi
  - Yerel örnek sayısı 3'ten 4'e çıkarıldı
  - Yapay Zekâ Uygulaması Örnekleri tablosuna eklendi
  - Orta Düzey Kullanıcılar için Hızlı Başlangıç'a eklendi
  - Microsoft Foundry Şablonları bölümüne eklendi
  - Karşılaştırma Matrisi ve teknoloji bulma bölümleri güncellendi
- **Dokümantasyon Kalitesi**: B+ düzeyinden iyileştirildi (87%) → A- (92%) docs klasörü genelinde:
  - Önemli komut örneklerine beklenen çıktılar eklendi
  - Yapılandırma değişiklikleri için doğrulama adımları eklendi
  - Uygulamalı alıştırmalarla deneyimsel öğrenme geliştirildi

#### Değiştirildi
- **Öğrenme Süreci**: Orta düzey öğrenenler için yapay zekâ örnekleri daha iyi entegre edildi
- **Dokümantasyon Yapısı**: Net sonuçları olan, daha uygulanabilir alıştırmalar
- **Doğrulama Süreci**: Önemli iş akışlarına açık başarı ölçütleri eklendi

#### İyileştirildi
- **Geliştirici Deneyimi**: Microsoft Foundry Models dağıtımı artık 35-45 dakika sürüyor (karmaşık alternatifler için gereken 60-90 dakikaya kıyasla)
- **Maliyet Şeffaflığı**: Net maliyet tahminleri ($50-200/ay) Microsoft Foundry Models örneği için
- **Öğrenme Yolu**: Yapay zekâ geliştiricileri azure-openai-chat ile net bir başlangıç noktası buluyor
- **Dokümantasyon Standartları**: Tutarlı beklenen çıktılar ve doğrulama adımları

#### Doğrulandı
- ✅ Microsoft Foundry Models örneği, şu öğeyle tamamen çalışır durumda `azd up`
- ✅ 11 uygulama dosyasının tümü sözdizimi açısından doğru
- ✅ README talimatları gerçek dağıtım deneyimiyle eşleşiyor
- ✅ Dokümantasyon bağlantıları 8'den fazla yerde güncellendi
- ✅ Örnekler dizini 4 yerel örneği doğru biçimde yansıtıyor
- ✅ Tablolarda yinelenen harici bağlantı yok
- ✅ Tüm gezinme referansları doğru

#### Teknik Uygulama
- **Microsoft Foundry Models Mimarisi**: gpt-4.1 + Key Vault + Container Apps modeli
- **Güvenlik**: Managed Identity kullanıma hazır, gizli bilgiler Key Vault'ta
- **İzleme**: Application Insights entegrasyonu
- **Maliyet Yönetimi**: Belirteç takibi ve kullanım optimizasyonu
- **Dağıtım**: Tek bir `azd up` komutla eksiksiz kurulum

### [v3.6.0] - 2025-11-19

#### Büyük Güncelleme: Container App Dağıtım Örnekleri
**Bu sürüm, Azure Developer CLI kullanılarak kapsayıcı uygulama dağıtımına yönelik kapsamlı, üretime hazır örnekler sunuyor (AZD)ile, eksiksiz dokümantasyon ve öğrenme yoluna entegrasyonla birlikte.**

#### Eklendi
- **🚀 Container App Örnekleri**: Şu konumda yeni yerel örnekler `examples/container-app/`:
  - [Ana Kılavuz](examples/container-app/README.md): Kapsayıcı dağıtımlarına, hızlı başlangıca, üretime ve gelişmiş modellere ilişkin eksiksiz genel bakış
  - [Basit Flask API'si](../../examples/container-app/simple-flask-api): Sıfıra ölçekleme, sağlık yoklamaları, izleme ve sorun giderme özelliklerine sahip, yeni başlayanlara uygun REST API
  - [Mikro hizmet Mimarisi](../../examples/container-app/microservices): Üretime hazır çok hizmetli dağıtım (API Gateway, Product, Order, User, Notification), eşzamansız mesajlaşma, Service Bus, Cosmos DB, Azure SQL, dağıtık izleme, blue-green/canary dağıtımı
- **En İyi Uygulamalar**: Güvenlik, izleme, maliyet optimizasyonu ve CI/Kapsayıcılı iş yükleri için CD rehberliği
- **Kod Örnekleri**: Eksiksiz `azure.yaml`, Bicep şablonları ve çok dilli hizmet uygulamaları (Python, Node.js, C#, Go)
- **Test ve Sorun Giderme**: Uçtan uca test senaryoları, izleme komutları, sorun giderme rehberliği

#### Değiştirildi
- **README.md**: Yeni container app örneklerini "Yerel Örnekler - Container Uygulamaları" bölümünde öne çıkaracak ve bağlantı verecek şekilde güncellendi
- **examples/README.md**: Container app örneklerini öne çıkaracak, karşılaştırma matrisi girdileri ekleyecek ve teknoloji/mimarisi referanslarını güncelleyecek şekilde güncellendi
- **Ders Planı ve Çalışma Kılavuzu**: İlgili bölümlerde yeni container app örneklerine ve dağıtım modellerine referans verecek şekilde güncellendi

#### Doğrulandı
- ✅ Tüm yeni örnekler şu bileşenle dağıtılabilir `azd up` ve en iyi uygulamalara uygundur
- ✅ Dokümantasyon içi çapraz bağlantılar ve gezinme güncellendi
- ✅ Örnekler, üretim mikro hizmetleri de dâhil olmak üzere başlangıçtan ileri düzeye senaryoları kapsıyor

#### Notlar
- **Kapsam**: Yalnızca İngilizce dokümantasyon ve örnekler
- **Sonraki Adımlar**: Gelecek sürümlerde ek gelişmiş container modelleri ve CI/CD otomasyonu eklenecek

### [v3.5.0] - 2025-11-19

#### Ürün Yeniden Markalandırması: Microsoft Foundry
**Bu sürüm, Microsoft'un resmî yeniden markalandırmasını yansıtacak şekilde tüm İngilizce dokümantasyonda "Microsoft Foundry" ürün adından "Microsoft Foundry" ürün adına kapsamlı bir geçiş gerçekleştiriyor.**

#### Değiştirildi
- **🔄 Ürün Adı Güncellemesi**: "Microsoft Foundry" adından "Microsoft Foundry" adına eksiksiz yeniden markalandırma
  - İngilizce dokümantasyondaki tüm referanslar güncellendi: `docs/` klasör
  - Klasör yeniden adlandırıldı: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Dosya yeniden adlandırıldı: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 7 dokümantasyon dosyasındaki toplam 23 içerik referansı güncellendi

- **📁 Klasör Yapısı Değişiklikleri**:
  - `docs/ai-foundry/` şununla değiştirildi: `docs/microsoft-foundry/`
  - Yeni klasör yapısını yansıtacak şekilde tüm çapraz referanslar güncellendi
  - Tüm dokümantasyondaki gezinme bağlantıları doğrulandı

- **📄 Dosya Yeniden Adlandırmaları**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Yeni dosya adına referans verecek şekilde tüm iç bağlantılar güncellendi

#### Güncellenen Dosyalar
- **Bölüm Dokümantasyonu** (7 dosya):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 gezinme bağlantısı güncellemesi
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 4 ürün adı referansı güncellendi
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Zaten Microsoft Foundry adını kullanıyordu (önceki güncellemelerden)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 referans güncellendi (genel bakış, topluluk geri bildirimleri, dokümantasyon)
  - `docs/getting-started/azd-basics.md` - 4 çapraz referans bağlantısı güncellendi
  - `docs/getting-started/first-project.md` - 2 bölüm gezinme bağlantısı güncellendi
  - `docs/getting-started/installation.md` - 2 sonraki bölüm bağlantısı güncellendi
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 referans güncellendi (gezinme, Discord topluluğu)
  - `docs/troubleshooting/common-issues.md` - 1 gezinme bağlantısı güncellendi
  - `docs/troubleshooting/debugging.md` - 1 gezinme bağlantısı güncellendi

- **Ders Yapısı Dosyaları** (2 dosya):
  - `README.md` - 17 referans güncellendi (ders genel bakışı, bölüm başlıkları, şablonlar bölümü, topluluk değerlendirmeleri)
  - `course-outline.md` - 14 referans güncellendi (genel bakış, öğrenme hedefleri, ders kaynakları)

#### Doğrulandı
- ✅ İngilizce belgelerde "ai-foundry" klasör yoluna ilişkin referans kalmadı
- ✅ İngilizce belgelerde "Microsoft Foundry" ürün adına ilişkin referans kalmadı
- ✅ Yeni klasör yapısındaki tüm gezinme bağlantıları çalışıyor
- ✅ Dosya ve klasörlerin yeniden adlandırılması başarıyla tamamlandı
- ✅ Bölümler arasındaki çapraz referanslar doğrulandı

#### Notlar
- **Kapsam**: Değişiklikler yalnızca şu klasördeki İngilizce dokümantasyona uygulandı: `docs/` klasör
- **Çeviriler**: Çeviri klasörleri (`translations/`) bu sürümde güncellenmedi
- **Atölye**: Atölye materyalleri (`workshop/`) bu sürümde güncellenmedi
- **Örnekler**: Örnek dosyalar hâlâ eski adlandırmaya referans veriyor olabilir (gelecek bir güncellemede ele alınacak)
- **Harici Bağlantılar**: Harici URL'ler ve GitHub deposu referansları değiştirilmedi

#### Katkıda Bulunanlar için Geçiş Kılavuzu
Eski yapıya referans veren yerel dallarınız veya dokümantasyonunuz varsa:
1. Klasör referanslarını güncelleyin: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Dosya referanslarını güncelleyin: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Ürün adını değiştirin: "Microsoft Foundry" → "Microsoft Foundry"
4. Tüm dahili dokümantasyon bağlantılarının hâlâ çalıştığını doğrulayın

---

### [v3.4.0] - 2025-10-24

#### Altyapı Önizlemesi ve Doğrulama İyileştirmeleri
**Bu sürüm, yeni Azure Developer CLI önizleme özelliği için kapsamlı destek sunuyor ve atölye kullanıcılarının deneyimini geliştiriyor.**

#### Eklendi
- **🧪 azd provision --preview Özellik Dokümantasyonu**: Yeni altyapı önizleme özelliğinin kapsamlı açıklaması
  - Kısa başvuru kılavuzunda komut referansı ve kullanım örnekleri
  - Kullanım senaryoları ve faydalarıyla sağlama kılavuzunda ayrıntılı entegrasyon
  - Daha güvenli dağıtım doğrulaması için dağıtım öncesi kontrol entegrasyonu
  - Güvenliği önceleyen dağıtım uygulamalarıyla başlangıç kılavuzu güncellemeleri
- **🚧 Atölye Durum Bandı**: Atölye geliştirme durumunu belirten profesyonel HTML bandı
  - Kullanıcılarla açık iletişim için inşaat göstergelerine sahip gradyan tasarımı
  - Şeffaflık için son güncelleme zaman damgası
  - Her tür cihaz için mobil uyumlu tasarım

#### Geliştirildi
- **Altyapı Güvenliği**: Önizleme işlevi dağıtım dokümantasyonunun tamamına entegre edildi
- **Dağıtım Öncesi Doğrulama**: Otomatik betiklere artık altyapı önizleme testi de dâhil
- **Geliştirici İş Akışı**: En iyi uygulama olarak önizlemeyi içerecek şekilde komut dizileri güncellendi
- **Atölye Deneyimi**: İçeriğin geliştirilme durumuyla ilgili beklentiler kullanıcılara açıkça bildirildi

#### Değiştirildi
- **Dağıtım En İyi Uygulamaları**: Önce önizleme yaklaşımı artık önerilen yöntem
- **Dokümantasyon Akışı**: Altyapı doğrulaması öğrenme sürecinin daha erken aşamasına taşındı
- **Atölye Sunumu**: Açık geliştirme takvimiyle profesyonel durum iletişimi

#### İyileştirildi
- **Güvenliği Önceleyen Yaklaşım**: Altyapı değişiklikleri artık dağıtımdan önce doğrulanabiliyor
- **Ekip İş Birliği**: Önizleme sonuçları inceleme ve onay için paylaşılabiliyor
- **Maliyet Farkındalığı**: Sağlama öncesinde kaynak maliyetleri daha iyi anlaşılabiliyor
- **Risk Azaltma**: Önceden doğrulama sayesinde dağıtım hataları azaltıldı

#### Teknik Uygulama
- **Çoklu Doküman Entegrasyonu**: Önizleme özelliği 4 temel dosyada belgelendi
- **Komut Kalıpları**: Dokümantasyon genelinde tutarlı sözdizimi ve örnekler
- **En İyi Uygulama Entegrasyonu**: Önizleme, doğrulama iş akışlarına ve betiklere eklendi
- **Görsel Göstergeler**: Kolayca fark edilebilmesi için YENİ özellik işaretleri belirginleştirildi

#### Atölye Altyapısı
- **Durum İletişimi**: Gradyan biçimlendirmeli profesyonel HTML bandı
- **Kullanıcı Deneyimi**: Geliştirme durumu açıkça belirtilerek kafa karışıklığı önleniyor
- **Profesyonel Sunum**: Beklentileri belirlerken deponun güvenilirliğini koruyor
- **Zaman Çizelgesi Şeffaflığı**: Hesap verebilirlik için Ekim 2025 son güncelleme zaman damgası

### [v3.3.0] - 2025-09-24

#### Geliştirilmiş Atölye Materyalleri ve Etkileşimli Öğrenme Deneyimi
**Bu sürüm, tarayıcı tabanlı etkileşimli kılavuzlar ve yapılandırılmış öğrenme yolları içeren kapsamlı atölye materyalleri sunuyor.**

#### Eklendi
- **🎥 Etkileşimli Atölye Kılavuzu**: MkDocs önizleme özelliğine sahip, tarayıcı tabanlı atölye deneyimi
- **📝 Yapılandırılmış Atölye Talimatları**: Keşiften özelleştirmeye uzanan 7 adımlı rehberli öğrenme yolu
  - 0-Introduction: Atölyeye genel bakış ve kurulum
  - 1-Select-AI-Template: Şablon keşfi ve seçim süreci
  - 2-Validate-AI-Template: Dağıtım ve doğrulama prosedürleri
  - 3-Deconstruct-AI-Template: Şablon mimarisini anlama
  - 4-Configure-AI-Template: Yapılandırma ve özelleştirme
  - 5-Customize-AI-Template: Gelişmiş değişiklikler ve yinelemeler
  - 6-Teardown-Infrastructure: Temizleme ve kaynak yönetimi
  - 7-Wrap-up: Özet ve sonraki adımlar
- **🛠Atölye Araçları**: Gelişmiş öğrenme deneyimi için Material temalı MkDocs yapılandırması
- **🎯 Uygulamalı Öğrenme Yolu**: 3 adımlı yöntem (Keşif → Dağıtım → Özelleştirme)
- **📱 GitHub Codespaces Entegrasyonu**: Sorunsuz geliştirme ortamı kurulumu

#### Geliştirildi
- **Yapay Zekâ Atölyesi Laboratuvarı**: Kapsamlı, yapılandırılmış 2-3 saatlik öğrenme deneyimiyle genişletildi
- **Atölye Dokümantasyonu**: Gezinme ve görsel yardımcılarla profesyonel sunum
- **Öğrenme Süreci**: Şablon seçiminden üretim dağıtımına kadar açık, adım adım yönlendirme
- **Geliştirici Deneyimi**: Daha verimli geliştirme iş akışları için entegre araçlar

#### İyileştirildi
- **Erişilebilirlik**: Arama, kopyalama işlevi ve tema geçişi sunan tarayıcı tabanlı arayüz
- **Kendi Hızında Öğrenme**: Farklı öğrenme hızlarına uyum sağlayan esnek atölye yapısı
- **Uygulamalı Deneyim**: Gerçek dünyadaki yapay zekâ şablonu dağıtım senaryoları
- **Topluluk Entegrasyonu**: Atölye desteği ve iş birliği için Discord entegrasyonu

#### Atölye Özellikleri
- **Dahili Arama**: Anahtar kelimeleri ve dersleri hızla bulma
- **Kod Bloklarını Kopyalama**: Tüm kod örnekleri için üzerine gelerek kopyalama işlevi
- **Tema Geçişi**: Koyu/farklı tercihler için açık mod desteği
- **Görsel Materyaller**: Anlamayı kolaylaştıran ekran görüntüleri ve diyagramlar
- **Yardım Entegrasyonu**: Topluluk desteği için doğrudan Discord erişimi

### [v3.2.0] - 2025-09-17

#### Kapsamlı Gezinme Yeniden Yapılandırması ve Bölüm Tabanlı Öğrenme Sistemi
**Bu sürüm, deponun tamamında gelişmiş gezinme özellikleriyle kapsamlı, bölüm tabanlı bir öğrenme yapısı sunuyor.**

#### Eklendi
- **📚 Bölüm Tabanlı Öğrenme Sistemi**: Tüm ders, aşamalı 8 öğrenme bölümüne göre yeniden yapılandırıldı
  - Bölüm 1: Temeller ve Hızlı Başlangıç (⭐ - 30-45 dakika)
  - Bölüm 2: Yapay Zekâ Öncelikli Geliştirme (⭐⭐ - 1-2 saat)
  - Bölüm 3: Yapılandırma ve Kimlik Doğrulama (⭐⭐ - 45-60 dakika)
  - Bölüm 4: Kod Olarak Altyapı ve Dağıtım (⭐⭐⭐ - 1-1,5 saat)
  - Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri (⭐⭐⭐⭐ - 2-3 saat)
  - Bölüm 6: Dağıtım Öncesi Doğrulama ve Planlama (⭐⭐ - 1 saat)
  - Bölüm 7: Sorun Giderme ve Hata Ayıklama (⭐⭐ - 1-1,5 saat)
  - Bölüm 8: Üretim ve Kurumsal Modeller (⭐⭐⭐⭐ - 2-3 saat)
- **📚 Kapsamlı Gezinme Sistemi**: Tüm dokümantasyonda tutarlı gezinme üstbilgileri ve altbilgileri
- **🎯 İlerleme Takibi**: Ders tamamlama kontrol listesi ve öğrenme doğrulama sistemi
- **🗺Öğrenme Yolu Rehberliği**: Farklı deneyim düzeyleri ve hedefler için açık başlangıç noktaları
- **🔗 Çapraz Referans Gezinmesi**: İlgili bölümlere ve ön koşullara açık bağlantılar

#### Geliştirildi
- **README Yapısı**: Bölüm tabanlı düzenlemeyle yapılandırılmış bir öğrenme platformuna dönüştürüldü
- **Dokümantasyonda Gezinme**: Her sayfada artık bölüm bağlamı ve ilerleme rehberliği bulunuyor
- **Şablon Düzenlemesi**: Örnekler ve şablonlar uygun öğrenme bölümleriyle eşleştirildi
- **Kaynak Entegrasyonu**: Kısa başvuru kılavuzları, SSS'ler ve çalışma kılavuzları ilgili bölümlere bağlandı
- **Atölye Entegrasyonu**: Uygulamalı laboratuvarlar birden fazla bölümün öğrenme hedefiyle eşleştirildi

#### Değiştirildi
- **Öğrenme İlerleyişi**: Doğrusal dokümantasyondan esnek, bölüm tabanlı öğrenmeye geçildi
- **Yapılandırmanın Konumu**: Daha iyi bir öğrenme akışı için yapılandırma kılavuzu 3. Bölüme taşındı
- **Yapay Zekâ İçeriği Entegrasyonu**: Öğrenme süreci boyunca yapay zekâya özgü içerik daha iyi entegre edildi
- **Üretim İçeriği**: Kurumsal kullanıcılar için gelişmiş kalıplar 8. Bölümde bir araya getirildi

#### İyileştirmeler
- **Kullanıcı Deneyimi**: Net gezinme kırıntıları ve bölüm ilerleme göstergeleri
- **Erişilebilirlik**: Kursta daha kolay gezinme için tutarlı gezinme kalıpları
- **Profesyonel Sunum**: Akademik ve kurumsal eğitim için uygun üniversite tarzı kurs yapısı
- **Öğrenme Verimliliği**: Geliştirilmiş düzen sayesinde ilgili içeriği bulma süresi kısaldı

#### Teknik Uygulama
- **Gezinme Başlıkları**: 40'tan fazla dokümantasyon dosyasında standartlaştırılmış bölüm gezinmesi
- **Altbilgi Gezinmesi**: Tutarlı ilerleme yönlendirmesi ve bölüm tamamlama göstergeleri
- **Çapraz Bağlantılar**: İlgili kavramları birbirine bağlayan kapsamlı dahili bağlantı sistemi
- **Bölüm Eşlemesi**: Şablonlar ve örnekler, öğrenme hedefleriyle açıkça ilişkilendirildi

#### Çalışma Kılavuzundaki İyileştirmeler
- **📚 Kapsamlı Öğrenme Hedefleri**: Çalışma kılavuzu, 8 bölümlü sistemle uyumlu olacak şekilde yeniden yapılandırıldı
- **🎯 Bölüm Tabanlı Değerlendirme**: Her bölümde belirli öğrenme hedefleri ve uygulamalı alıştırmalar bulunur
- **📋 İlerleme Takibi**: Ölçülebilir sonuçlar ve tamamlama kontrol listeleri içeren haftalık öğrenme programı
- **❓ Değerlendirme Soruları**: Profesyonel sonuçlara yönelik, her bölüm için bilgi doğrulama soruları
- **🛠️ Uygulamalı Alıştırmalar**: Gerçek dağıtım senaryoları ve sorun giderme içeren uygulamalı etkinlikler
- **📊 Beceri İlerlemesi**: Kariyer gelişimine odaklanarak temel kavramlardan kurumsal kalıplara doğru net ilerleme
- **🎓 Sertifikasyon Çerçevesi**: Mesleki gelişim çıktıları ve topluluk tarafından tanınma sistemi
- **⏱️ Zaman Çizelgesi Yönetimi**: Kilometre taşı doğrulaması içeren yapılandırılmış 10 haftalık öğrenme planı

### [v3.1.0] - 2025-09-17

#### Geliştirilmiş Çoklu Aracılı Yapay Zekâ Çözümleri
**Bu sürüm, daha iyi aracı adlandırması ve geliştirilmiş dokümantasyonla çoklu aracılı perakende çözümünü iyileştiriyor.**

#### Değiştirildi
- **Çoklu Aracı Terminolojisi**: Daha anlaşılır olması için perakende çoklu aracılı çözümünün tamamında "Cora agent" yerine "Customer agent" kullanıldı
- **Aracı Mimarisi**: Tutarlı "Customer agent" adlandırması kullanılması için tüm dokümantasyon, ARM şablonları ve kod örnekleri güncellendi
- **Yapılandırma Örnekleri**: Güncel adlandırma kurallarıyla aracı yapılandırma kalıpları yenilendi
- **Dokümantasyon Tutarlılığı**: Tüm başvurularda profesyonel ve açıklayıcı aracı adlarının kullanılması sağlandı

#### Geliştirildi
- **ARM Şablon Paketi**: retail-multiagent-arm-template, Customer agent başvurularıyla güncellendi
- **Mimari Diyagramlar**: Mermaid diyagramları güncel aracı adlandırmasıyla yenilendi
- **Kod Örnekleri**: Python sınıfları ve uygulama örneklerinde artık CustomerAgent adlandırması kullanılıyor
- **Ortam Değişkenleri**: Tüm dağıtım betikleri, aşağıdakileri kullanacak şekilde güncellendi: CUSTOMER_AGENT_NAME kuralları

#### İyileştirildi
- **Geliştirici Deneyimi**: Dokümantasyonda aracıların rolleri ve sorumlulukları daha açık hale getirildi
- **Üretime Hazır Olma**: Kurumsal adlandırma kurallarıyla daha iyi uyum
- **Öğrenme Materyalleri**: Eğitim amacıyla daha sezgisel aracı adlandırması
- **Şablon Kullanılabilirliği**: Aracı işlevleri ve dağıtım kalıpları daha kolay anlaşılır hale getirildi

#### Teknik Ayrıntılar
- CustomerAgent başvurularıyla Mermaid mimari diyagramları güncellendi
- Python örneklerinde CoraAgent sınıf adları CustomerAgent olarak değiştirildi
- ARM şablonu JSON yapılandırmaları, "customer" aracı türünü kullanacak şekilde değiştirildi
- Ortam değişkenleri CORA'dan_AGENT_* değerine, CUSTOMER_AGENT_* kalıplarıyla güncellendi
- Tüm dağıtım komutları ve kapsayıcı yapılandırmaları yenilendi

### [v3.0.0] - 2025-09-12

#### Önemli Değişiklikler - Yapay Zekâ Geliştiricilerine Odaklanma ve Microsoft Foundry Entegrasyonu
**Bu sürüm, Microsoft Foundry entegrasyonuyla depoyu kapsamlı, yapay zekâ odaklı bir öğrenme kaynağına dönüştürüyor.**

#### Eklendi
- **🤖 Yapay Zekâ Öncelikli Öğrenme Yolu**: Yapay zekâ geliştiricilerine ve mühendislere öncelik verecek şekilde tamamen yeniden yapılandırıldı
- **Microsoft Foundry Entegrasyon Kılavuzu**: AZD'yi Microsoft Foundry hizmetlerine bağlamaya yönelik kapsamlı dokümantasyon
- **Yapay Zekâ Modeli Dağıtım Kalıpları**: Model seçimi, yapılandırma ve üretim dağıtım stratejilerini kapsayan ayrıntılı kılavuz
- **Yapay Zekâ Atölyesi Laboratuvarı**: Yapay zekâ uygulamalarını AZD ile dağıtılabilir çözümlere dönüştürmeye yönelik 2-3 saatlik uygulamalı atölye
- **Üretimde Yapay Zekâ için En İyi Uygulamalar**: Yapay zekâ iş yüklerini ölçeklendirme, izleme ve güvenli hale getirmeye yönelik kurumsal kullanıma hazır kalıplar
- **Yapay Zekâya Özgü Sorun Giderme Kılavuzu**: Microsoft Foundry Modelleri, Cognitive Services ve yapay zekâ dağıtım sorunları için kapsamlı sorun giderme
- **Yapay Zekâ Şablon Galerisi**: Karmaşıklık derecelendirmeleriyle öne çıkan Microsoft Foundry şablonları koleksiyonu
- **Atölye Materyalleri**: Uygulamalı laboratuvarlar ve başvuru materyalleri içeren eksiksiz atölye yapısı

#### Geliştirildi
- **README Yapısı**: Microsoft Foundry Discord topluluğundan alınan %45 topluluk ilgisi verisiyle yapay zekâ geliştiricilerine odaklandı
- **Öğrenme Yolları**: Öğrenciler ve DevOps mühendisleri için geleneksel yolların yanı sıra yapay zekâ geliştiricilerine özel öğrenme yolculuğu
- **Şablon Önerileri**: azure-search-openai-demo, contoso-chat ve openai-chat-app-quickstart dahil öne çıkan yapay zekâ şablonları
- **Topluluk Entegrasyonu**: Yapay zekâya özel kanallar ve tartışmalarla geliştirilmiş Discord topluluk desteği

#### Güvenlik ve Üretim Odağı
- **Yönetilen Kimlik Kalıpları**: Yapay zekâya özgü kimlik doğrulama ve güvenlik yapılandırmaları
- **Maliyet Optimizasyonu**: Yapay zekâ iş yükleri için belirteç kullanım takibi ve bütçe denetimleri
- **Çok Bölgeli Dağıtım**: Yapay zekâ uygulamalarını küresel ölçekte dağıtma stratejileri
- **Performans İzleme**: Yapay zekâya özgü ölçümler ve Application Insights entegrasyonu

#### Dokümantasyon Kalitesi
- **Doğrusal Kurs Yapısı**: Yeni başlayanlardan gelişmiş yapay zekâ dağıtım kalıplarına doğru mantıklı ilerleme
- **Doğrulanmış URL'ler**: Tüm harici depo bağlantılarının doğrulanması ve erişilebilir olması sağlandı
- **Eksiksiz Başvuru Kaynağı**: Tüm dahili dokümantasyon bağlantıları doğrulandı ve çalışır durumda
- **Üretime Hazır**: Gerçek dünya örnekleri içeren kurumsal dağıtım kalıpları

### [v2.0.0] - 2025-09-09

#### Önemli Değişiklikler - Depo Yeniden Yapılandırması ve Profesyonel İyileştirmeler
**Bu sürüm, depo yapısında ve içerik sunumunda önemli bir yenileme sunuyor.**

#### Eklendi
- **Yapılandırılmış Öğrenme Çerçevesi**: Tüm dokümantasyon sayfalarında artık Giriş, Öğrenme Hedefleri ve Öğrenme Çıktıları bölümleri bulunuyor
- **Gezinme Sistemi**: Önceki/Yönlendirmeli öğrenme ilerlemesi için tüm dokümantasyona Sonraki ders bağlantıları eklendi
- **Çalışma Kılavuzu**: Öğrenme hedefleri, alıştırmalar ve değerlendirme materyalleri içeren kapsamlı study-guide.md
- **Profesyonel Sunum**: Erişilebilirliği ve profesyonel görünümü iyileştirmek için tüm emoji simgeleri kaldırıldı
- **Geliştirilmiş İçerik Yapısı**: Öğrenme materyallerinin düzeni ve akışı iyileştirildi

#### Değiştirildi
- **Dokümantasyon Biçimi**: Tüm dokümantasyon, öğrenme odaklı tutarlı bir yapıyla standartlaştırıldı
- **Gezinme Akışı**: Tüm öğrenme materyallerinde mantıklı bir ilerleme uygulandı
- **İçerik Sunumu**: Açık ve profesyonel biçimlendirme lehine dekoratif öğeler kaldırıldı
- **Bağlantı Yapısı**: Yeni gezinme sistemini desteklemek için tüm dahili bağlantılar güncellendi

#### İyileştirildi
- **Erişilebilirlik**: Ekran okuyucularla uyumluluğu artırmak için emoji bağımlılıkları kaldırıldı
- **Profesyonel Görünüm**: Kurumsal öğrenmeye uygun, sade ve akademik tarzda sunum
- **Öğrenme Deneyimi**: Her ders için net hedefler ve çıktılar içeren yapılandırılmış yaklaşım
- **İçerik Düzeni**: İlgili konular arasında daha iyi mantıksal akış ve bağlantı

### [v1.0.0] - 2025-09-09

#### İlk Sürüm - Kapsamlı AZD Öğrenme Deposu

#### Eklendi
- **Temel Dokümantasyon Yapısı**
  - Başlangıç kılavuzlarının eksiksiz serisi
  - Kapsamlı dağıtım ve kaynak sağlama dokümantasyonu
  - Ayrıntılı sorun giderme kaynakları ve hata ayıklama kılavuzları
  - Dağıtım öncesi doğrulama araçları ve prosedürleri

- **Başlangıç Modülü**
  - AZD Temelleri: Temel kavramlar ve terminoloji
  - Kurulum Kılavuzu: Platforma özel kurulum yönergeleri
  - Yapılandırma Kılavuzu: Ortam kurulumu ve kimlik doğrulama
  - İlk Proje Eğitimi: Adım adım uygulamalı öğrenme

- **Dağıtım ve Kaynak Sağlama Modülü**
  - Dağıtım Kılavuzu: İş akışının eksiksiz dokümantasyonu
  - Kaynak Sağlama Kılavuzu: Bicep ile Altyapı Kodu
  - Üretim dağıtımları için en iyi uygulamalar
  - Çok hizmetli mimari kalıpları

- **Dağıtım Öncesi Doğrulama Modülü**
  - Kapasite Planlaması: Azure kaynaklarının kullanılabilirliğini doğrulama
  - SKU Seçimi: Kapsamlı hizmet katmanı yönergeleri
  - Ön Kontroller: Otomatik doğrulama betikleri (PowerShell ve Bash)
  - Maliyet tahmini ve bütçe planlama araçları

- **Sorun Giderme Modülü**
  - Sık Karşılaşılan Sorunlar: Sık rastlanan problemler ve çözümleri
  - Hata Ayıklama Kılavuzu: Sistematik sorun giderme yöntemleri
  - Gelişmiş tanılama teknikleri ve araçları
  - Performans izleme ve optimizasyon

- **Kaynaklar ve Başvuru Bilgileri**
  - Komut Kopya Kağıdı: Temel komutlar için hızlı başvuru
  - Sözlük: Kapsamlı terminoloji ve kısaltma tanımları
  - SSS: Sık sorulan sorulara ayrıntılı yanıtlar
  - Harici kaynak bağlantıları ve topluluk bağlantıları

- **Örnekler ve Şablonlar**
  - Basit Web Uygulaması örneği
  - Statik Web Sitesi dağıtım şablonu
  - Kapsayıcı Uygulama yapılandırması
  - Veritabanı entegrasyon kalıpları
  - Mikro hizmet mimarisi örnekleri
  - Sunucusuz işlev uygulamaları

#### Özellikler
- **Çoklu Platform Desteği**: Windows, macOS ve Linux için kurulum ve yapılandırma kılavuzları
- **Farklı Beceri Düzeyleri**: Öğrencilerden profesyonel geliştiricilere kadar herkes için tasarlanmış içerik
- **Uygulamaya Odaklanma**: Uygulamalı örnekler ve gerçek dünya senaryoları
- **Kapsamlı İçerik**: Temel kavramlardan gelişmiş kurumsal kalıplara kadar
- **Güvenliği Önceleyen Yaklaşım**: Güvenlik en iyi uygulamaları içeriğin tamamına entegre edildi
- **Maliyet Optimizasyonu**: Uygun maliyetli dağıtımlar ve kaynak yönetimi için yönergeler

#### Dokümantasyon Kalitesi
- **Ayrıntılı Kod Örnekleri**: Uygulamaya yönelik, test edilmiş kod örnekleri
- **Adım Adım Yönergeler**: Açık ve uygulanabilir yönlendirmeler
- **Kapsamlı Hata İşleme**: Sık karşılaşılan sorunlar için sorun giderme
- **En İyi Uygulamaların Entegrasyonu**: Sektör standartları ve önerileri
- **Sürüm Uyumluluğu**: En yeni Azure hizmetleri ve azd özelliklerine uygun

## Gelecekte Planlanan İyileştirmeler

### 3.1.0 Sürümü (Planlandı)
#### Yapay Zekâ Platformunun Genişletilmesi
- **Çoklu Model Desteği**: Hugging Face, Azure Machine Learning ve özel modeller için entegrasyon kalıpları
- **Yapay Zekâ Aracısı Çerçeveleri**: LangChain, Semantic Kernel ve AutoGen dağıtımları için şablonlar
- **Gelişmiş RAG Kalıpları**: Azure AI Search dışındaki vektör veritabanı seçenekleri (Pinecone, Weaviate vb.)
- **Yapay Zekâ Gözlemlenebilirliği**: Model performansı, belirteç kullanımı ve yanıt kalitesi için gelişmiş izleme

#### Geliştirici Deneyimi
- **VS Code Uzantısı**: Tümleşik AZD + Microsoft Foundry geliştirme deneyimi
- **GitHub Copilot Entegrasyonu**: Yapay zekâ destekli AZD şablonu oluşturma
- **Etkileşimli Eğitimler**: Yapay zekâ senaryoları için otomatik doğrulama içeren uygulamalı kodlama alıştırmaları
- **Video İçeriği**: Yapay zekâ dağıtımlarına odaklanan, görsel öğrenenlere yönelik tamamlayıcı video eğitimleri

### 4.0.0 Sürümü (Planlandı)
#### Kurumsal Yapay Zekâ Kalıpları
- **Yönetişim Çerçevesi**: Yapay zekâ modeli yönetişimi, uyumluluk ve denetim izleri
- **Çok Kiracılı Yapay Zekâ**: Birden fazla müşteriye yalıtılmış yapay zekâ hizmetleri sunmaya yönelik kalıplar
- **Uçta Yapay Zekâ Dağıtımı**: Azure IoT Edge ve kapsayıcı örnekleriyle entegrasyon
- **Hibrit Bulut Yapay Zekâsı**: Yapay zekâ iş yükleri için çoklu bulut ve hibrit dağıtım kalıpları

#### Gelişmiş Özellikler
- **Yapay Zekâ İş Hattı Otomasyonu**: Azure Machine Learning iş hatlarıyla MLOps entegrasyonu
- **Gelişmiş Güvenlik**: Sıfır güven kalıpları, özel uç noktalar ve gelişmiş tehdit koruması
- **Performans Optimizasyonu**: Yüksek verimli yapay zekâ uygulamaları için gelişmiş ayarlama ve ölçeklendirme stratejileri
- **Küresel Dağıtım**: Yapay zekâ uygulamaları için içerik dağıtımı ve uç önbelleğe alma kalıpları

### 3.0.0 Sürümü (Planlandı) - Geçerli Sürümle Yerine Geçildi
#### Önerilen Eklemeler - Artık v3.0.0'da Uygulandı
- ✅ **Yapay Zekâ Odaklı İçerik**: Kapsamlı Microsoft Foundry entegrasyonu (Tamamlandı)
- ✅ **Etkileşimli Eğitimler**: Uygulamalı yapay zekâ atölyesi laboratuvarı (Tamamlandı)
- ✅ **Gelişmiş Güvenlik Modülü**: Yapay zekâya özgü güvenlik kalıpları (Tamamlandı)
- ✅ **Performans Optimizasyonu**: Yapay zekâ iş yükü ayarlama stratejileri (Tamamlandı)

### 2.1.0 Sürümü (Planlandı) - v3.0.0'da Kısmen Uygulandı
#### Küçük İyileştirmeler - Bazıları Geçerli Sürümde Tamamlandı
- ✅ **Ek Örnekler**: Yapay zekâ odaklı dağıtım senaryoları (Tamamlandı)
- ✅ **Genişletilmiş SSS**: Yapay zekâya özgü sorular ve sorun giderme (Tamamlandı)
- **Araç Entegrasyonu**: Geliştirilmiş IDE ve düzenleyici entegrasyon kılavuzları
- ✅ **İzlemenin Genişletilmesi**: Yapay zekâya özgü izleme ve uyarı kalıpları (Tamamlandı)

#### Gelecek Sürümler İçin Hâlâ Planlanıyor
- **Mobil Uyumlu Dokümantasyon**: Mobil öğrenme için uyarlanabilir tasarım
- **Çevrimdışı Erişim**: İndirilebilir dokümantasyon paketleri
- **Geliştirilmiş IDE Entegrasyonu**: AZD + yapay zekâ iş akışları için VS Code uzantısı
- **Topluluk Panosu**: Gerçek zamanlı topluluk ölçümleri ve katkı takibi

## Değişiklik Günlüğüne Katkıda Bulunma

### Değişiklikleri Bildirme
Bu depoya katkıda bulunurken değişiklik günlüğü girişlerinde şunların yer aldığından emin olun:

1. **Sürüm Numarası**: Anlamsal sürüm oluşturmayı izleyin (major.minor.patch)
2. **Tarih**: YYYY-MM-DD biçiminde yayın veya güncelleme tarihi
3. **Kategori**: Eklendi, Değiştirildi, Kullanımdan Kaldırıldı, Kaldırıldı, Düzeltildi, Güvenlik
4. **Açık Açıklama**: Nelerin değiştiğine ilişkin kısa açıklama
5. **Etki Değerlendirmesi**: Değişikliklerin mevcut kullanıcıları nasıl etkilediği

### Değişiklik Kategorileri

#### Eklendi
- Yeni özellikler, dokümantasyon bölümleri veya yetenekler
- Yeni örnekler, şablonlar veya öğrenme kaynakları
- Ek araçlar, betikler veya yardımcı programlar

#### Değiştirildi
- Mevcut işlevlerde veya dokümantasyonda yapılan değişiklikler
- Açıklığı veya doğruluğu iyileştirmeye yönelik güncellemeler
- İçeriğin veya düzenin yeniden yapılandırılması

#### Kullanımdan Kaldırıldı
- Aşamalı olarak kullanımdan kaldırılan özellikler veya yaklaşımlar
- Kaldırılması planlanan dokümantasyon bölümleri
- Daha iyi alternatifleri bulunan yöntemler

#### Kaldırıldı
- Artık geçerli olmayan özellikler, dokümantasyon veya örnekler
- Güncelliğini yitirmiş bilgiler veya kullanımdan kaldırılmış yaklaşımlar
- Yinelenen veya birleştirilmiş içerik

#### Düzeltildi
- Dokümantasyon veya koddaki hataların düzeltilmesi
- Bildirilen sorunların veya problemlerin giderilmesi
- Doğruluk veya işlevsellik iyileştirmeleri

#### Güvenlik
- Güvenlikle ilgili iyileştirmeler veya düzeltmeler
- Güvenlik en iyi uygulamalarına yönelik güncellemeler
- Güvenlik açıklarının giderilmesi

### Anlamsal Sürüm Oluşturma Yönergeleri

#### Ana Sürüm (X.0.0)
- Kullanıcı müdahalesi gerektiren geriye dönük uyumsuz değişiklikler
- İçeriğin veya düzenin önemli ölçüde yeniden yapılandırılması
- Temel yaklaşımı veya yöntemi değiştiren değişiklikler

#### Küçük Sürüm (X.Y.0)
- Yeni özellikler veya içerik eklemeleri
- Geriye dönük uyumluluğu koruyan iyileştirmeler
- Ek örnekler, araçlar veya kaynaklar

#### Yama Sürümü (X.Y.Z)
- Hata düzeltmeleri ve düzeltmeler
- Mevcut içerikte küçük iyileştirmeler
- Açıklığa kavuşturmalar ve küçük iyileştirmeler

## Topluluk Geri Bildirimleri ve Önerileri

Bu öğrenme kaynağını geliştirmek için topluluktan geri bildirimleri etkin biçimde teşvik ediyoruz:

### Geri Bildirim Nasıl İletilir?
- **GitHub Sorunları**: Sorunları bildirin veya iyileştirme önerilerinde bulunun (Yapay zekâya özgü sorunlar da memnuniyetle karşılanır)
- **Discord Tartışmaları**: Fikirlerinizi paylaşın ve Microsoft Foundry topluluğuyla etkileşime geçin
- **Çekme İstekleri**: Özellikle yapay zekâ şablonları ve kılavuzları olmak üzere içeriğe doğrudan katkıda bulunun
- **Microsoft Foundry Discord**: Katılın: #AZD + yapay zekâ tartışmaları için Azure kanalı
- **Topluluk Forumları**: Daha geniş kapsamlı Azure geliştirici tartışmalarına katılın

### Geri Bildirim Kategorileri
- **Yapay Zekâ İçeriğinin Doğruluğu**: Yapay zekâ hizmeti tümleştirmesi ve dağıtım bilgilerine yönelik düzeltmeler
- **Öğrenme Deneyimi**: Yapay zekâ geliştiricilerine yönelik öğrenme akışını iyileştirme önerileri
- **Eksik Yapay Zekâ İçeriği**: Ek yapay zekâ şablonları, desenleri veya örnekleri için istekler
- **Erişilebilirlik**: Farklı öğrenme gereksinimlerine yönelik iyileştirmeler
- **Yapay Zekâ Araçlarıyla Tümleştirme**: Yapay zekâ geliştirme iş akışının daha iyi tümleştirilmesine yönelik öneriler
- **Üretim Ortamına Yönelik Yapay Zekâ Desenleri**: Kurumsal yapay zekâ dağıtım desenlerine yönelik istekler

### Yanıt Taahhüdü
- **Sorunlara Yanıt**: Bildirilen sorunlar için 48 saat içinde
- **Özellik İstekleri**: Bir hafta içinde değerlendirme
- **Topluluk Katkıları**: Bir hafta içinde inceleme
- **Güvenlik Sorunları**: Hızlandırılmış yanıtla en yüksek öncelik

## Bakım Takvimi

### Düzenli Güncellemeler
- **Aylık İncelemeler**: İçerik doğruluğu ve bağlantıların doğrulanması
- **Üç Aylık Güncellemeler**: Önemli içerik eklemeleri ve iyileştirmeleri
- **Altı Aylık İncelemeler**: Kapsamlı yeniden yapılandırma ve iyileştirme
- **Yıllık Sürümler**: Önemli iyileştirmeler içeren büyük sürüm güncellemeleri

### İzleme ve Kalite Güvencesi
- **Otomatik Testler**: Kod örneklerinin ve bağlantıların düzenli olarak doğrulanması
- **Topluluk Geri Bildirimlerinin Entegrasyonu**: Kullanıcı önerilerinin düzenli olarak içeriğe dahil edilmesi
- **Teknoloji Güncellemeleri**: En yeni Azure hizmetleri ve azd sürümleriyle uyumluluk
- **Erişilebilirlik Denetimleri**: Kapsayıcı tasarım ilkelerinin düzenli olarak gözden geçirilmesi

## Sürüm Destek Politikası

### Mevcut Sürüm Desteği
- **En Son Büyük Sürüm**: Düzenli güncellemelerle tam destek
- **Önceki Büyük Sürüm**: 12 ay boyunca güvenlik güncellemeleri ve kritik düzeltmeler
- **Eski Sürümler**: Yalnızca topluluk desteği; resmi güncelleme yok

### Geçiş Kılavuzu
Büyük sürümler yayımlandığında şunları sağlıyoruz:
- **Geçiş Kılavuzları**: Adım adım geçiş yönergeleri
- **Uyumluluk Notları**: Geriye dönük uyumsuz değişikliklerle ilgili ayrıntılar
- **Araç Desteği**: Geçişe yardımcı olacak betikler veya yardımcı programlar
- **Topluluk Desteği**: Geçişle ilgili sorular için özel forumlar

---

**Gezinme**
- **Önceki Ders**: [Çalışma Kılavuzu](resources/study-guide.md)
- **Sonraki Ders**: Şuraya dön: [Ana README](README.md)

**Güncel Kalın**: Öğrenme materyallerinin yeni sürümleri ve önemli güncellemeleri hakkında bildirim almak için bu depoyu izleyin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->