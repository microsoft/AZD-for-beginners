# İki Servisli Mikroservisler — Azure Container Apps

**Seviye:** Orta · **Süre:** Kurulum dahil 45–60 dakika

Bu öğrenme örneği, **Node.js API Ağ Geçidi** ve **salt okunur Python
Ürün Servisi** uygular. Kaynak, Docker dosyaları, Bicep ve azd yapılandırması dahil edilmiştir.
Bu bir üretim ortamı için sağlamlaştırılmış sistem değildir.

## Öğrenecekleriniz

- İki servisi bağımsız olarak dağıtma.
- Dahili bir backend FQDN'yi HTTPS üzerinden kullanma.
- Başarı, bulunamadı ve hizmet kullanılamıyor yanıtlarını doğrulama.
- Telemetriyi ve bağımsız ölçeklendirme sınırlarını anlama.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Ürün kataloğu bellekte beş sabit ürün içerir. **POST,
PUT veya DELETE işleyicileri**, veritabanı, Service Bus, sipariş/kullanıcı/bildirim servisi,
C# veya Go kodu yoktur. Bunlar gelecekteki geliştirme fikirleridir, dahil olmayan özelliklerdir.
Ağ geçidi kullanıcıları kimlik doğrulamaz; dahili giriş, uygulama yetkilendirmesinin yerini tutmaz.


## Önkoşullar

Tamamlayın [tek Flask API'yi](../../../../../examples/container-app/simple-flask-api) önce.
Güncel kararlı bir azd sürümünü yükleyin (10 Aralık 2026 itibarıyla doğrulanmış sürüm: 1.40.1), Azure CLI'yi,
ve daemon çalışır durumdayken Docker'ı. Bir Azure aboneliğine, kaynak
oluşturma ve rol atama izinlerine ve Container Apps bölgesel kotasına ihtiyacınız vardır.

```bash
azd version
az version
docker info
azd auth login
az login
```

Her iki CLI aracında aynı aboneliği kullanın. Aşağıdaki komutlar Bash kullanır.

## Yayınla ve doğrula

Depo kök dizininden:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Başarılı:** health 200; list 200 ve içinde **beş** ürün; ürün 1, fiyatı 999.99 olan ve stokta 50 adet bulunan bir Dizüstü Bilgisayar
; bilinmeyen ürün 404 döner.
Açıklamalar yanıtların içinde yer alır; zaman damgaları değişkendir.

İlk kurulumu, boş bir kayıt defterinden var olmayan görüntüleri çekmeye çalışmaması için port 80'de genel hello-world görüntüleri kullanır.
Hizmete özel Bicep modülleri
ve parametre dosyaları, bunları derlenmiş görüntüler ve uygulama portları/probları ile değiştirir
`azd deploy` sırasında. Ana parametreler, sonraki sağlama için yayınlanmış görüntü isimlerini korur.

Entegrasyon için ana girdiler `environmentName`, `location`,
`apiGatewayImage`ve `productServiceImage`. İmaj değerleri şunlara bağlanır
`SERVICE_API_GATEWAY_IMAGE_NAME` ve `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Hizmet parametreleri şu girdileri kullanır `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`ve `PRODUCT_SERVICE_HOST` çıktıları. Kayıt defteri uç noktası
şudur `AZURE_CONTAINER_REGISTRY_ENDPOINT`; genel doğrulama uç noktası ise
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` dahili bir HTTPS URL'sidir.
Kullanıcı tarafından sağlanan yeni kimlik bilgileri veya sağlama parametreleri yoktur.

## Servisler ve ağ oluşturma

| Servis | Açık uç noktalar | Varsayılan kaynaklar |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 çoğaltma |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 çoğaltma |

Product ingress, `external: false` ve `allowInsecure: false` içerir. Bicep,
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` öğesini gateway'e enjekte eder. HTTP
yönlendirecektir; HTTPS, yapılandırılmış ingress ile eşleşir. Kısa bir DNS adı,
**gerçek Container App adıyla** uyumlu olmalıdır, mantıksal servis anahtarı `product-service` ile değil.
Dizüstü bilgisayarınızdan dahili URL'yi doğrudan aramaya çalışmayın.

Ürün çağrıları için ağ geçidinde beş saniyelik zaman aşımı vardır. Eksik ürün kimlikleri
404 olarak iletilir; aktarım hataları/diğer arka uç hataları 503 döndürür. Ağ geçidi
`/health` yalnızca ağ geçidini denetler, arka ucun kullanılabilirliğini değil.
Yanıtlar arka uç adreslerini veya istisna ayrıntılarını açığa çıkarmaz. Hatalı JSON
400 döndürür, aşırı büyük bir JSON gövdesi 413 döndürür ve bilinmeyen yollar JSON 404 döndürür.

## Dosyalar ve yapılandırma

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Ölçeklendirme, CPU/bellek, portlar ve problar `infra/app/*.bicep` içinde ayarlanır. Bu
dosyaları değiştirin ve altyapıyı uygulamak ve yeniden dağıtmak için `azd up` çalıştırın.
Bu örnekte `GATEWAY_MAX_REPLICAS` ortam değişkeni parametresi yoktur.

Yalnızca kod değişiklikleri için:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node imajı Node 26 LTS kullanır; Python imajı Python 3.15 kullanır ve bu sürüm
Microsoft OpenTelemetry 1.6.0'ın `Python >=3.10` gereksinimini karşılar. Her ikisi de root olmayan kullanıcılar olarak çalışır ve şu adrese bağlanır
`0.0.0.0`./Ingress yoklamaları 8080 numaralı bağlantı noktasını kullanır (ağ geçidi) ve 8000 (ürün), sırasıyla.
Özel imaj çekme işlemlerinde ayrı yönetilen kimlikler, kayıt defteri kapsamıyla sınırlı `AcrPull`,
kayıt defteri yöneticisi parolaları yerine kullanılır. Kayıt defteri yönetici hesabı devre dışı bırakılmıştır.

Kaynak regresyon testleri için yerel ortamda Python 3.15 ve Node.js 26.12.1 veya daha yeni bir 26.x sürümü kullanın:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Beklenen: altı ürün testi ve sekiz Node test sonucu başarılı olur. Ağ geçidi testleri
zaman aşımı, bağlantı kesilmesi, arka uçta 500 hatası,
404, geçersiz kimlikler, hatalı biçimlendirilmiş JSON ve aşırı büyük girdiler dâhil olmak üzere yerel bir test arka ucunu kullanır. Azure
kimlik bilgileri gerekmez. Etkinleştirilmiş telemetri regresyon testleri ayrıca yeni
işlemlerde gerçek SDK’ları test eder ve Azure’a göndermek yerine aralıkları yerel olarak yakalar.
Şuraya bakın: [sürüm ve HTTP test kılavuzu](../README.md#versions-and-local-regression-checks)
kesin kararlı sürümler, resmî kaynaklar ve isteğe bağlı paket aynası derleme bağımsız değişkenleri için.

## Docker ile yerel geliştirme

Bu örnek dizinden çalıştırın. Bir konteynerden diğerine ulaşmak için kullanıcı tanımlı bir ağ kullanın, **`localhost` değil
**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Beklenen: beş ürün. HTTP yalnızca bu yerel Docker ağı için kullanılır.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## İzleme

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` bir portal görünümü açar; terminal günlüklerini akış olarak iletmez.
Node SDK'si **Express ve Axios yüklenmeden önce başlatılmalıdır**. Application
Insights 3.17.1, test edilen Node.js 26.15.0 çalışma zamanını destekler (Node 26 motorunun
aralığı `^26.12.1`). npm overrides, dışa aktarıcısını kasıtlı olarak şu sürümde sabitler
`1.0.0-beta.47`, Azure Monitor 1.21.0'ın bağımlılığıyla eşleşen ve OpenTelemetry API'sini
şu sürümde `1.9.1`, SDK 2.x eş bağımlılık aralığında. Exporter `beta.48` SDK 3.x bağımlılıklarını getirir;
bu grafikte her iki API neslinin de kullanılmasına izin vermek kayıt
hatalarına ve etkisiz bir tracer provider'a yol açtı. Bu uyumluluk kısıtlamalarını,
SDK güncellemesi etkin telemetri regresyon testini geçene kadar koruyun.
HTTP instrumentation geçersiz kılması sürümü sabitler `@opentelemetry/instrumentation-http` şu sürüme
`0.222.0` şunu düzeltmek için: [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Bu sürüm, imzalı URL
kimlik bilgileri gibi bilinen hassas sorgu parametrelerini gelen istek span'lerinden siler. Telemetri regresyon testi, bu
silme işlemini hassas olmayan sorgu parametrelerini korurken doğrular.

Node SDK ağ geçidi isteklerini toplar/bağımlılıklarını. Python desteklenen
`microsoft-opentelemetry` distro'yu kullanır, kullanım dışı bırakılmış OpenCensus'i değil. Flask oluşturulmadan önce,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
otomatik Flask istek enstrümantasyonunu, desteklenen bağımlılık
Şunu içe aktarın `Flask` **sonra** bu çağrıdan: enstrümantasyon aracı
yerine koyar `flask.Flask`, böylece daha önceki bir içe aktarma `from flask import Flask`
günlük kaydı ve HTTP bağımlılıkları çalışsa bile enstrümante edilmemiş bir sınıfı kullanmaya devam eder.
Distro şunu okur
`APPLICATIONINSIGHTS_CONNECTION_STRING` ortamdan; Bicep tarafından bir
Container Apps gizli dizisi olarak enjekte edilir. Bu değer olmadığında hiçbir telemetri dışa aktarıcısı başlatılmaz
yoktur, bu nedenle yerel testler çevrimdışı çalışır. Node ve Python enstrümantasyonları
standart iz bağlamını yaymalıdır; Azure'a veri alımı ve hizmetler arası korelasyon
için dağıtım doğrulaması yine de gerekir.

Gelen HTTP SERVER span'leri şu alana yönlendirilmelidir `requests`; giden HTTP CLIENT
span'leri doldurur `dependencies`. Python `logger.info` iletileri doldurur `traces`,
değil `requests`, metinlerinde “Request” yazsa bile. Gateway `console.log`
iletileri stdout günlükleri olarak kalır; konsol telemetrisi etkin değildir. Örnekleme ve
alım gecikmesi, bu tabloların satır sayılarının mutlaka eşit olmayabileceği anlamına gelir.
Ayarlanmamış bir çalışma zamanı `OTEL_SERVICE_NAME` gibi bir yedek rol üretir
`unknown_service:python3.15`; bu tek başına istek izlemenin bozuk olduğu anlamına gelmez.
Bu çalışma zamanı değişkeni şu anda Bicep tarafından eklenmiyor veya azd env'den eşlenmiyor.

Application Insights Günlüklerinde, istekler oluşturun ve inceleyin:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python uygulama mesajları için:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Veri alınmasında gecikme ve örnekleme olabilir; tam bir istek sayısı veya garanti edilen bir gecikme süresi beklemeyin.
Özel uyarılar veya panolar yapılandırılmamıştır.

## Pratik Egzersizler

### Egzersiz 1: Kataloğu Değiştirin

**Başlangıç noktası:** `src/product-service/main.py`.
**Hedef:** bağımsız servis dağıtımını doğrulamak.
Dizüstü bilgisayarın stok miktarını sabit `products` listesindeki 50'den 49'a değiştirin, çalıştırın
`azd deploy product-service`, ardından `${GATEWAY_URL}/api/products/1` isteyin.

**Başarı ölçütü / çözüm:** `"stock":49` ile HTTP 200. 50'yi geri yükleyin ve yeniden dağıtın.
**Yaygın sorun:** kataloğa sahip hizmet yerine ağ geçidinin düzenlenmesi.
Bu, kalıcı bir envanter veritabanı değil, kaynak verileri değiştirir.

### Alıştırma 2: Replika yapılandırmasını doğrula

**Başlangıç noktası:** `infra/app/product-service.bicep`.
**Hedef:** otomatik ölçeklendirmeyi tahmin etmeden bir altyapı değişikliğini gözlemlemek.
`minReplicas: 1` değerini `minReplicas: 2` olarak değiştir, `azd up` çalıştır, sonra:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Başarı kriterleri:** yapılandırılmış minimum 2 ve maksimum 10 olarak kalır.
Minimum 1'e geri al ve `azd up` çalıştır.
**Yaygın sorun:** yalnızca `azd deploy` ilgili olmayan paylaşılan
altyapıya değişiklik uygulamaz. Bir başarısızlık simülasyonu olarak `maxReplicas` değerini sıfıra ayarlamayın.
Bu, yük testi veya garanti edilen anlık kopya sayısı değil, yapılandırmayı doğrular.

### Egzersiz 3: Kullanılamayan hizmet işlemini yerel olarak test et

**Başlangıç noktası:** yukarıdaki her iki yerel Docker konteyneri çalışıyor.
**Amaç:** arka uç hatasını eksik bir ürünle ayırt etmek.
Sadece ürün konteynerini durdur:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Başarı kriterleri:** durdurulduğunda, ağ geçidi
503 döner `"error":"Product service unavailable"`; yeniden başlatıldıktan sonra liste 200 döner.
Gerekirse kısa bir başlatma gecikmesinden sonra tekrar dene.
**Yaygın sorun:** ağ geçidini durdurmak farklı bir başarısızlığı test eder (HTTP yanıtı yok).

## Maliyetler ve üretim boşlukları

Varsayılan minimum kopyalar hesaplamayı çalışır durumda tutar. Kayıt defteri ve izleme de
ücretler oluşturur. Doğrulanmış sabit 50 $/ay toplamı yoktur: bölgesel CPU/bellek,
kopya saatleri, istekler, kayıt defteri ve günlük saklamayı
[Azure fiyat hesaplayıcısı](https://azure.microsoft.com/pricing/calculator/) içinde tahmin edin.
Öğrenme kaynaklarını derhal silin.

Üretim çalışmaları kimlik doğrulamayı içerir/yetkilendirmeyi, kapsamı belirlenmiş yönetilen kimlikleri,
kalıcı verileri, girdi/ve yanıt doğrulamasını, gözlemlenebilirliğin doğrulanmasını,
yük/ve hata testlerini, CI/CD'yi, uyarıları ve kurtarma prosedürlerini içerir. Bir sipariş
hizmeti, kuyruğu veya veritabanı eklemek ayrı bir uygulama görevidir; tamamlanmış bir
alıştırma ya da burada zaten mevcut olan bir özellik değildir.

## Sorun giderme ve temizlik

- **İlk sağlama sırasında görüntü bulunamadı:** bootstrap genel kullanıma açık görüntüyü kullanmalı;
  ana görüntü parametresinin varsayılanlarını ve dağıtım modülü eşlemelerini doğrulayın.
- **503 ürünleri:** ürün günlüklerini, görüntü revizyonunu ve eklenen dahili HTTPS URL'sini kontrol edin.
- **404 beklenmeyen yol:** ürün API'si salt okunurdur; mevcut olmayan bir CRUD işleyicisini değil, rotayı doğrulayın.
- **Telemetri yok:** çalışma zamanı bağlantı dizelerini açığa çıkarmadan inceleyin ve
  veri alımının gecikmesine izin verin. Bağlantı dizesi ortam değişkeninin
  başlangıçtan önce mevcut olduğunu doğrulayın; yerel çalıştırmalarda telemetri kasıtlı olarak devre dışı bırakılır.
  SDK başlangıcını framework içe aktarımlarından önce tutun ve kaydedilmiş kilit dosyasını yükleyin
  ile `npm ci`; OpenTelemetry API'sinin farklı nesilleri,
  Node sağlayıcısını sessizce devre dışı bırakabilir. Yalnızca günlüklenen izler Flask istek enstrümantasyonunun yapıldığını kanıtlamaz.

Bu örnek dizinden:

```bash
azd down
```

Silme istemlerini gözden geçirin ve ayrılmış kaynak grubunun kaldırıldığını doğrulayın.

[Önceki: Flask API](../../../../../examples/container-app/simple-flask-api) · [Sonraki: Veritabanı uygulaması](../../../../../examples/database-app) ·
[Yapay zeka geliştirme](../../../docs/chapter-02-ai-development/README.md) ·
[Kurs ana sayfası](../../../README.md) · [Sorun bildir](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->