# AZD ile Container App Dağıtım Örnekleri

Bu dizin, kaynak kodu, Dockerfile'lar,
Bicep altyapısı ve `azure.yaml`içeren iki öğrenme örneği barındırır. Hiçbiri üretim ortamı için güçlendirilmemiştir.

## Bir örnek seçin

| Örnek | Uygulananlar | Ön koşul |
|---|---|---|
| [Basit Flask API'si](../../../../examples/container-app/simple-flask-api) | Tek Python CRUD API'si, bellekte tutulan öğeler, sağlık yoklamaları, HTTP ölçeklendirmesi | Temel CLI ve HTTP bilgisi |
| [İki hizmetli mikro hizmetler](../../../../examples/container-app/microservices) | Node.js ağ geçidi, dahili salt okunur Python ürün hizmeti, telemetri ve ölçeklendirme | Önce tek hizmetli örneği tamamlayın |

Kurulum ve doğrulama dâhil 30–60 dakika ayırın. Azure sağlama süreleri değişebilir.

## Ön koşullar

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) doğrulama komutları için
- Bu container görüntülerini oluşturmak için arka plan programı çalışır durumda olan Docker
- Kaynak oluşturma izinleri ve yeterli bölgesel kotası olan bir Azure aboneliği
- Kabuk örnekleri için Bash veya eşdeğer PowerShell komutları

```bash
azd version
az version
docker info
azd auth login
az login
```

İki aracın oturum açma oturumları ayrıdır. Güncel kararlı bir azd sürümü kullanın; inceleme sırasında
doğrulanmış güncel sürüm (2026-12-10) 1.40.1'dir. Daha eski asgari sürüm iddiaları bir
uyumluluk garantisi değildir.

## Hızlı başlangıç

Depo kök dizininden:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Beklenen: HTTP 200 ve `"status": "healthy"`. Öğe oluşturmak,
okumak, güncellemek ve silmek, ayrıca günlükleri incelemek için örnek README dosyasındaki yönergeleri izleyin.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

İlk sağlama işleminde 80 numaralı bağlantı noktasında herkese açık bir hello-world görüntüsü kullanılır. Hizmete özel
Bicep parametre dosyaları, `azd deploy` bunu oluşturulan uygulama görüntüsüyle
ve doğru uygulama bağlantı noktasıyla/yoklamaları (Flask için 8000/ürün, ağ geçidi için 8080).
Bu dosyaları kendi `azure.yaml` `module` ayarlarıyla birlikte tutun.

## Yapılandırma: neyi ne değiştirir

`azure.yaml` kaynak dizinlerini, dilleri, barındırıcıları ve dağıtım modüllerini seçer.
Container CPU'su/bellek, giriş, yoklamalar, çoğaltma sayıları ve ölçeklendirme kuralları
içinde **Bicep'te**, rastgele `resources`, `scale`veya `regions` hizmet özelliklerinde değil, tanımlanır.

`azd env set SOME_VALUE ...` bir değeri yerel olarak depolar. Yalnızca bir parametre, ortam eşlemesi veya kanca bu değeri açıkça kullanıyorsa dağıtılan bir
kaynağı değiştirir.
Bu örnekler `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`veya azd ortam değerlerinden özel canary ayarlarını kullanmaz.
İlgili Bicep dosyasını düzenleyip `azd up` yeniden sağlama ve dağıtım yapmak için çalıştırın.

Uygulama kaynak kodunu `infra/`. `project` altına koymayın; kaynak
dizini Dockerfile'ı ve bağımlılık bildirimini içermelidir.

## İzleme ve maliyetler

- `azd monitor --logs` bir portal görünümü açar; bu, terminalde akan bir günlük değildir.
  Gerçek kaynak adıyla birlikte `az containerapp logs show --follow` kullanın.
- Basit API, Container Apps/Log Analytics aracılığıyla toplanan stdout günlükleri yazar.
  Sağlanan Application Insights kaynağı otomatik olarak enstrümante edilmez.
- Mikro hizmetler ağ geçidi Node.js Application Insights SDK'sını kullanır; Python
  hizmeti, bağlantı dizesi ayarlandığında Flask istekleri, desteklenen bağımlılıklar
  ve uygulama günlükleri için desteklenen Microsoft OpenTelemetry dağıtımını kullanır.
- Sıfıra ölçekleme işlem ücretlerini azaltabilir; ancak kayıt defteri ve günlük alımı/depolama maliyetleri
  yine de ücret doğurabilir. Mikro hizmetlerin varsayılan ayarları çoğaltmaları çalışır durumda tutar.
  Bölgenizi ve kullanımınızı
  [Azure fiyatlandırma hesaplayıcısında](https://azure.microsoft.com/pricing/calculator/).

## Gelişmiş kalıplar — uygulamaya dâhil edilmemiştir

Bunlar tasarım yönlendirmeleridir; ek yerel projeler veya kopyalayıp çalıştırılabilir kod parçacıkları değildir:

- **Kalıcı veriler ve kimlik doğrulama:** bellekte tutulan depoları değiştirin ve
  Microsoft Entra ID kimlik doğrulaması/ile yetkilendirme ekleyin; bunu üretime geçmeden önce yapın.
- **Mavi-yeşil/canary:** Container Apps'in çoklu revizyon modunu, revizyon
  etiketlerini, trafik ağırlıklarını, sağlık doğrulamasını ve geri alma prosedürlerini kullanır.
  Bu örneklerde `deploymentStrategy: canary` azd yapılandırması yoktur.
  Bkz. [revizyon yönetimi](https://learn.microsoft.com/azure/container-apps/revisions).
- **Çok bölgeli:** Bicep'te ayrı ortamlar ve uygulamalar oluşturun; ardından
  genel yönlendirme ve veri tutarlılığını tasarlayın. Bir hizmet `regions` listesi bir azd
  dağıtım mekanizması değildir.
- **Kuyruk çalışanları:** çalışan kaynak kodu, bağımlılıklar, kuyruk kaynakları, veri düzlemi rollerine sahip bir yönetilen
  kimlik ve kimliği doğrulanmış bir ölçeklendirme kuralı ekleyin. Boş bir
  yolu `src/worker` kopyalayıp çalıştırılabilir bir proje elde etmeyi beklemeyin.
- **Dapr:** bileşenleri sağlayın, sidecar'ı yapılandırın, eşleşen SDK'yı yükleyin
  ve durum/yayın-abone hata işlemesini uygulayın.
- **Gizli bilgiler:** mümkün olduğunda yönetilen kimlik ve rol atamalarını kullanın. Yalnızca
  bir Key Vault oluşturmak uygulamalara erişim vermez veya gizli bilgileri yüklemez.

## Sürümler ve yerel regresyon denetimleri

Görüntüler Node.js 26 LTS ve Python 3.15 kullanır. Microsoft OpenTelemetry 1.6.0,
üst sınır belirtmeden `Python >=3.10` bildirir; PyPI sınıflandırıcıları şu anda
3.14'e kadar olan sürümleri listeliyor; bu, 3.15'in açıkça hariç tutulduğu anlamına gelmez.
Bağımlılıklar, 2026-12-10 tarihinde doğrulanmış kararlı sürümlere sabitlenmiştir.

• **Python API'leri**: Flask 3.1.3, Werkzeug 3.1.9 ve Gunicorn 27.0.1.
• **Ağ geçidi**: Express 5.3.0, Axios 1.22.0 ve Application Insights 3.17.1.
  `npm ci` Onaylanmış bütünlük denetimli kilit dosyasını kullanır.
  Uyumluluk geçersiz kılmaları, dışa aktarıcıyı `1.0.0-beta.47` ve OpenTelemetry API'sini
  `1.9.1` SDK'nin OpenTelemetry 2.x bağımlılık grafiği için korur; dışa aktarıcı `beta.48` uyumsuz bir
  3.x grafiğini getirir. SDK etkin durumdayken yapılan gerçek regresyon denetimi bu sınırı korur.
• **Python telemetrisi**: `microsoft-opentelemetry` 1.6.0, kullanım dışı bırakılan
  `opencensus-ext-azure`yerine geçer. Kararlı dağıtımı, yukarı akıştaki ön sürüm
  OpenTelemetry enstrümantasyonlarını/ve dışa aktarıcılarını içerir; bunlar desteklenen paketin
  bağımlılık kümesidir; geçişli her paketin GA olduğu iddiası değildir.
• **Görüntü çekme**: her uygulamanın kayıt defteri kapsamlı
  kendi kullanıcı tarafından atanan yönetilen kimliği `AcrPull`vardır; kayıt defteri yönetici parolaları devre dışıdır. Dağıtımı yapan
  sorumlunun kaynakların yanı sıra rol atamaları oluşturma izni de olmalıdır.
  `LegacyRegistryPermissions` ACR'nin RBAC modunu açıkça seçer; `AcrPull`;
  ABAC'ye geçmek farklı depo rolleri gerektirir.

Önce her örneğin kaynak testi komutlarını izleyin. Ardından depo kök dizininden
yerel container'larınızda paylaşılan HTTP duman testlerini **yalnızca**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Ürünün 8000 numaralı bağlantı noktasını, doğrudan ürün denetimleri için ana makinenin 8001 numaralı bağlantı noktasına yayımlayın.
Ayarlanmamış URL'ler ilgili örneği atlar. Yalnızca ürün container'ınızı durdurun, ardından hata işlemeyi
ile `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
aynı unittest komutunu (boş `PRODUCT_URL` bırakarak)sınayın. Sonrasında container'ı yeniden başlatın.
Testler gerçek CRUD işlemlerini, salt okunur ürünleri, ağ geçidi yönlendirmesini ve temizlenmiş
503 hatalarını kapsar. Azure işlemleri veya kimlik bilgileri gerekmez.

Resmî başvurular: [Python yaşam döngüsü](https://devguide.python.org/versions/),
[Node.js sürümleri](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API'si ve çalışma zamanı desteği](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[yukarı akış sürüm geçmişi](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
ve [Microsoft'un kullanıma başlama önerisi](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker derlemeleri varsayılan olarak herkese açık PyPI'yi/ve npm'yi kullanır. Ortamınız onaylı bir
anonim yansı kullanıyorsa `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` veya
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`seçeneğini iletin. Kimlik bilgilerini derleme
argümanlarına, kilit dosyalarına, `.env` dosyalara veya depoya kaydedilen kaynak koduna asla koymayın. npm kilit dosyasını
ile `npm install --package-lock-only --omit-lockfile-registry-resolved` yeniden oluşturun; böylece
ortama özgü paket kaynağı/hesap URL'leri kaydedilmez; bütünlük karmaları korunur.

Bicep şablonları kararlı API'leri kullanır:
[Container Apps/ortamları 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
ve [kaynak grupları 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Yerel derleme dağıtımın başarılı olacağını kanıtlamaz; daha eski Bicep tür paketleri
en yeni Registry şemasının kullanılamadığı konusunda uyarı verebilir.

### Doğrulama anlık görüntüsü — 2026-12-10

Ağ geçidi görüntüsü yerel ARM64 Docker altyapısında başarıyla oluşturuldu
(Node.js 26.15.0). Her iki Python görüntüsü de yeniden oluşturulup
`--platform linux/amd64`Python 3.15.3 çalıştırılarak test edildi. Tüm görüntüler UID 1000 olarak çalışır. Herkese açık paket CDN'sine TLS el sıkışmaları test ortamında başarısız olduğu için onaylı anonim
paket yansı kullanıldı; sertifika denetimleri devre dışı bırakılmadı ve hiçbir sürüm düşürülmedi.
yapılmadı.
`azd` Container Apps görüntü derlemelerinde varsayılan olarak AMD64 kullanır; yerel görüntü testleri
Azure'da dağıtımı ve telemetri alımını doğrulamanın yerini tutmaz.

• **Kaynak testleri**: Flask 5/5, ürün 6/6, ağ geçidi 8/8 test geçti; buna her ağ geçidi ürün rotasında gerçek bir
  beş saniyelik zaman aşımı da dâhildir. Her iki Python görüntüsü de
  `python -m pip check`denetiminden geçti; ağ geçidi `npm ls --omit=dev` sorun bildirmedi.
• **HTTP duman testleri**: oluşturulan container'larda dinamik olarak atanan geri döngü bağlantı noktalarında üç test paketinin de tüm testleri geçti.
  Yalnızca ürün container'ını durdurmak, temizlenmiş ağ geçidi 503 yanıtları
  oluşturdu; yeniden başlatmak 200 yanıtlarını geri getirdi.
  Durdurulmuş ve/yeniden başlatılmış testler, kasıtlı olarak ilgisiz iki test paketini atladı.
  Bu tam yığın denetimleri başlangıçta Python 3.14 kullanıyordu; 3.15.3'e güncelledikten sonra
  her iki Python görüntüsü de kaynak testlerini, bağımlılık denetimlerini ve gerçek
  Gunicorn HTTP CRUD/salt okunur denetimlerini AMD64 üzerinde yeniden geçti.
• **Telemetri başlatma**: yüklenen Microsoft dağıtımının konsol dışa aktarıcısı
  çevrimdışı olarak gerçek bir Flask istek span'i oluşturdu. Azure'a dışa aktarma ve alım
  denenmedi. İzleyen etkin telemetri regresyon testleri, çerçeve içe aktarma sırası düzeltilmeden önce eksik
  SERVER span'lerini yeniden oluşturdu. Node için ayrıca temiz ve
  uyumlu bir OpenTelemetry bağımlılık grafiği gerekiyordu: Önceki karışık API sürümleri,
  yalnızca HTTP testleri geçmesine rağmen hiçbir işlem yapmayan bir sağlayıcı bırakıyordu. Düzeltilmiş kilit dosyası
  önceki eş bağımlılık çözümleme uyarıları olmadan oluşturuluyor ve gerçek SDK
  artık yerel olarak yakalanan istek/bağımlılık span'lerini ortak bir izleme kimliğiyle dışa aktarıyor.
• **Altyapı**: yalnızca yerel olan bu komutlar her iki ana şablonu
  ve hizmet modüllerini Bicep 0.48.1 ile derledi:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Derleyici, `BCP081` Registry API 2026-11-01 için türlerin (henüz mevcut olmadığı
konusunda yerel derleyici paketinde uyardı) ve daha yeni bir Bicep sürümünü önerdi; genel araçlar
güncellenmedi. `git diff --check -- examples/container-app` başarıyla geçti. Depodaki
çevrimdışı bağlantı denetleyicisi düzenlenen üç README dosyasının tümünü doğruladı: 15 yerel bağlantı, sıfır
hata (ana makinede Markdown bulunmadığı için tek kullanımlık bir container'da çalıştırıldı).
Azure kaynağı
işlemi, bulut dağıtımı, görüntü yayımlama veya canlı telemetri doğrulaması
bu örnekler için gerçekleştirilmedi. Sağlama,/dağıtım ve Azure RBAC yayılımı
ayrı tümleştirme denetimleridir.

## Temizleme

Örnek dizininden:

```bash
azd down
```

Silme istemlerini inceleyin ve özel kaynak grubunun kaldırıldığını doğrulayın.
Ek tasarım ve testler yapmadan bu örnekleri üretim için temel almayın.

[Örnekler dizini](../README.md) · [Kurs ana sayfası](../../README.md) ·
[Container Apps belgeleri](https://learn.microsoft.com/azure/container-apps/) ·
[Sorun bildirin](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->