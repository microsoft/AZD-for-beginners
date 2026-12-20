# Örnek doğrulama kaydı

İnceleme tarihi: **10 Aralık 2026**. Bu kayıt, çalıştırılabilir yerel
uygulamaları; altyapı iskeletlerinden, örnek niteliğindeki ders parçalarından ve
harici projelerden ayırır. Başarılı bir derleme veya taklit edilmiş test, dağıtımın gerçekleştiğini kanıtlamaz.

## Planlama ve sürüm temeli

1. Herkese açık sürüm meta verilerini ve desteklenen çalışma zamanı/yaşam döngülerini kontrol edin.
2. Dört yerel uygulamayı ve perakende altyapısını gerektiğinde güncelleyin.
3. Odaklanmış uygulama testlerini, kapsayıcı derlemelerini, altyapı doğrulamasını,
   İngilizce bağlantı denetimlerini ve katı atölye derlemesini çalıştırın.
4. Kimlik doğrulama, bölgesel kota ve ağ
   erişiminin elverdiği durumlarda yalıtılmış Azure testleri yapın; engelleri açıkça kaydedin.
5. Pull request göndermeden önce diff'i kimlik bilgileri açısından inceleyin.

Mevcut kararlı azd sürümü
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Dev container bu temel CLI sürümünü sabitler; `azd:0` özellik etiketi ise
ayrı bir sürümdür. Foundry paketinin minimum temel sürümü olan **1.37.0**, ise
en son sürüm olduğu iddiası değil, bir minimum değerdir.

1.40.2 sürümü, Bicep sırasında tırnakları, ters eğik çizgileri ve yeni satırları korur/Terraform
ortam değişkeni değiştirme işlemi. Mevcut işlem hatları için `azd pipeline config` yeniden çalıştırın
ve yeniden oluşturulan değişken yönetimini inceleyin. Uzantı sağlayıcısı desteği
`azd infra generate` için **önizleme**, bu örnekler için bir gereklilik değildir.

| Bağımlılık | Kontrol edilen güncel sürüm | Yukarı akış kaynağı |
|---|---|---|
| Python | Test edilen uygulama imajlarında 3.15.3 | [Python indirmeleri](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js sürümleri](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry dağıtımı | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Kayıt defteri meta verileri, kurulumun kanıtı değildir. İlk bağımlılık kurulumu
yakın tarihli OpenAI sürümlerini içermeyen bir dizin kullandı. Herkese açık PyPI'da 3.66.0 listelenmişti ancak wheel'inin
meta verileri/doğrulama ana makinesinden yapılan TLS el sıkışmasını geçemedi.
Aynı **resmî GitHub 3.66.0 sürüm etiketi** başarıyla kuruldu ve
`pip check`altı taklit edilmiş regresyonu ve canlı çıkarımı geçti. Sertifika denetimleri
devre dışı bırakılmadı. Standart PyPI kurulum yolu, ağınızın paket CDN'sine
erişimine bağlı olmaya devam ediyor.

## Uygulama ve altyapı matrisi

| Örnek | Kapsam | Doğrulama durumu |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Bellek içi CRUD uygulaması | Python 3.15 AMD64 imajı, odaklanmış CRUD regresyonları, gerçek yerel ve dağıtılmış CRUD HTTP, bağımlılık tutarlılığı, Bicep, azd preview ve tam Azure dağıtımı başarılı |
| [Mikro hizmetler](../../../examples/container-app/microservices) | Ağ geçidi ve salt okunur ürün API'si | Node 26/Python 3.15 imajları, odaklanmış regresyonlar, gerçek HTTP/hata kurtarma, Bicep, Azure önizlemeleri/dağıtımlar, gerçek sunucu isteği alımı ve hizmetler arası ilişkilendirilmiş üç işlem başarılı |
| [Veritabanı](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 kapsayıcı regresyonu, yerel ODBC 18, kök olmayan Gunicorn, Bicep/şema, Azure önizlemesi ve West US 3 dağıtımı başarılı. İki önyükleme çalıştırması, kalıcı beş ürünün ve doğru SQL kimliğinin yeni bağlantıyla doğrulanması ve gerçek yönetilen kimlik HTTP okumaları başarılı |
| [Sohbet](../../../examples/azure-openai-chat) | Yerel CLI, parolasız Foundry projesi/modeli | Altı regresyon, bağımlılık tutarlılığı, Bicep, Azure şablonu doğrulaması, azd 1.40.2 önizlemesi/paket/sağlama, canlı çıkarım ve konuşma geçmişi başarılı |
| [Perakende](../../../examples/retail-multiagent-arm-template) | Altyapı ve hello-world yer tutucuları | Standart/tek bölgeli West US 3 dağıtımı ve her iki yer tutucu HTTP denetimi başarılı. Takip çalışmasında: 11 model/yanıtı/gizliliği regresyonu ve gerçek envanter/gömme çıkarımı başarılı; aşağıda ayrıntıları verilen şekilde çok bölgeli sağlamanın tamamlanması engellendi |

Sohbetin varsayılanı `gpt-6.1-sol` (`2026-09-29`) ve perakende envanterinin varsayılanı
`gpt-5.4-mini` (`2026-03-17`) şu şekilde listelenmişti: `GenerallyAvailable` East US 2
Perakende gömmeleri `text-embedding-3-small` sürümünü kullanır `1`, eski
Ada gömme modelini değil. Bu, tarihe bağlı bir gözlemdir; her bölgede veya abonelikte kullanılabilirlik vaadi değildir.
Her bölgeyi ayrı ayrı kontrol edin ve sağlamadan önce
kullanımdan kaldırılan/sürümleri hariç tutun.

Yeni özel Foundry hesabı/proje/modeli başarıyla sağlandı. Gerçek
parolasız v1 çıkarımı, bildirilen 31 belirteçle istenen sözcüğü döndürdü;
ikinci istek önceki konuşma bağlamını doğru kullandı. Hesap şu değeri bildiriyor:
`disableLocalAuth: true`. Hiçbir API anahtarı alınmadı veya kaydedilmedi.

Perakende testi, başarılı ARM doğrulamasının ve model kotasının neden
kapasite rezervasyonu olmadığını gösteriyor: East US 2 Search şu sonucu döndürdü: `InsufficientResourcesAvailable`.
Başarısız işlem incelendi. Kullanıcının açık onayıyla, ayrı bir
West US 3 standart/tek bölgeli testi daha sonra başarıyla sağlandı. Her iki testte de
yer tutucu uç noktalar denetlendi ve tamamlanan yeniden denemenin Search kaynağı
standart katman sağlamasının başarılı olduğunu bildirdi. Bu ilk testler
çok bölgeli sağlamayı, envanter/gömme çıkarımını veya çalışan bir
aracı uygulamasını doğrulamadı. Aşağıdaki takip çalışması gerçek envanter ve gömme çağrılarını ekler
ancak çalışan bir aracı uygulaması olduğunu iddia etmez.

Tam varsayılan model denetimi, gerçek yapılandırma kusurlarını da yakaladı: mevcut
envanter modeli West US 2'de, seçilen bölgesel gömme SKU'su ise
France Central'da yoktu. Varsayılanlar artık envanter için West US 3'ü ve gömmeler için
`GlobalStandard` değerini kullanıyor. Dört varsayılan modelin tümünde/sürüm/SKU ve toplam
kota denetimleri, yapılandırılmış üç bölgenin tamamında başarılı. Küresel işleme,
hesabın bölgesinde veri yerleşimi olduğu anlamına gelmez.

Telemetri güncellemesi yalnızca bağımlılık yükseltmesi değil, davranış değişikliğidir: SDK'lar
web çerçeveleri içe aktarılmadan önce başlatılmalıdır. Node'un OpenTelemetry geçişli bağımlılık grafiği
ayrıca belgelenmiş, uyumlu API/dışa aktarıcı geçersiz kılmalarını gerektiriyordu; sağlayıcı nesillerini gelişigüzel
karıştırmak, hiçbir işlem yapmayan izleme üretti. Gerçek SDK span regresyonları artık
bunu kapsıyor ve yeniden oluşturulan Azure imajları, paylaşılan
işlem kimlikleriyle her iki hizmetin de sunucu span'lerini üretti. Basit Flask örneği stdout'a yazmaya devam eder; bir Insights kaynağı
bu uygulamayı otomatik olarak enstrümante etmez.

SQL bulut testi, taklit edilmiş okumaların ortaya çıkarmadığı iki kusur buldu. Veritabanı kullanıcısı
yönetilen kimliğin **istemci kimliğine**, eşlenmelidir ve ODBC
bağlantısı açık bir commit ile tek bir işleme sahip olmalıdır. İç içe işlem,
`BEGIN TRANSACTION` şemayı, başlangıç satırlarını veya kullanıcıyı kalıcılaştırmadan daha önce başarı kaydı oluşturuyordu.
Durum bilgili regresyonlar artık commit ve rollback işlemlerini kapsıyor.
Yeniden oluşturulan imaj önyüklemeyi iki kez tamamladı; ardından yeni bir yönetici bağlantısı
kalıcı olarak saklanan tam beş satırı ve istemci kimliğine ait SQL kullanıcısını doğruladı. Dağıtılan uygulamanın
yönetilen kimliği beklenen durum yanıtını, tam JSON alanları ve fiyatlarıyla beş ürünü, eşleşen ürün ayrıntısını ve
doğru bir ürün bulunamadı 404 yanıtını döndürdü. SQL için yalnızca Entra kimlik doğrulaması etkinleştirildi ve
kayıt defteri yöneticisi kimlik doğrulaması devre dışı bırakıldı.
SQL bölgesinin ilk isteği şu sonucu verdi:

; açıkça onaylanan `ProvisioningDisabled`West US 3 yeniden denemesi başarılı oldu. Doğrulama ana makinesinin HTTPS proxy adresi de
SQL bağlantı adresinden farklıydı. Önyükleme için yalnızca SQL'in gözlemlediği kesin istemci
adresine izin verildi; hiçbir belirteç, adres veya ham bağlantı hatası
yayımlanmadı.
Özel Foundry kaynakları kullanıcının isteği üzerine tutuluyor ve ücret oluşturmaya devam edebilir. Diğer altı test kaynak grubunun temizlenmesine

onay verildi ve işlem başlatıldı. İlk altı geçici grubun tamamının artık mevcut olmadığı
doğrulandı; buna daha önce beklemede olan mikro hizmetler grubu da dahil. Takip
perakende kaynakları ilk olarak inceleme için tutulmuştu; ayrı olarak onaylanan
temizleme artık tamamlandı ve grubun mevcut olmadığı doğrulandı. Kullanılmayan
yedek grup da mevcut değil olarak doğrulandı. Özel sohbet Foundry kaynakları
tutulmaya devam ediyor. İlgisiz hiçbir kaynak grubu hedef alınmadı.
Takip kapsamı ve güvenli dağıtım planları
Takip çalışmasında özel

## uygulama verileri değil, oluşturulmuş test metinleri ve temiz, herkese açık kaynak kullanılır. Herkese açık kanıtlar paket sürümlerini, herkese açık commit kimliklerini,

denetimleri ve sonuçları içerir; kimlik bilgilerini, özel uç noktaları, hesap ve
kaynak tanımlayıcılarını, ham ortam dökümlerini, model metnini ve vektör değerlerini içermez.
Derlemeler ve yerel testler bulut dağıtımından ayrıdır. Aşağıdaki beş harici
dağıtım planı

çalıştırılmamış veya sağlama için onaylanmamıştır
ve her biri **hizmet kullanılabilirliği, kota, izinler ve gizlilik açısından yeni denetimler gerektirir.**; Gerçek perakende envanteri ve gömme çağrıları
Yalıtılmış çok bölgeli bir deneme, West US 3'te bir envanter dağıtımı

### ve France Central'da bir gömme dağıtımı oluşturdu. Envanter modeli, uydurma bir ürün

SKU'su hakkındaki soruyu doğru yanıtlayarak yanıtı tamamladı ve pozitif
belirteç kullanımı bildirdi. Gömme modeli, benzersiz olarak indekslenmiş, sonlu ve sıfır olmayan iki
vektör döndürdü; bu vektörlerin her biri/1.536 boyutluydu
ve pozitif kullanım bildirdi. Her iki çağrı da işlem belleğindeki kısa ömürlü
Entra belirteçlerini kullandı; hiçbir API anahtarı alınmadı. **Standart East US 2 iskeleti, başarılı ARM doğrulaması ve yalnızca oluşturma önizlemesinden sonra da**, Search kapasite hatasıyla karşılaştı. Açıkça onaylanan
West US 3 yedeği daha sonra hizmet tarafındaki bir sağlama kısıtlaması nedeniyle engellendi;

yedek kaynak grubu oluşturulmadı. Başka sağlama girişimi yapılmadı. Azure
desteğinin bu kısıtlamayı çözmesi gerekir; kimlikleri, bölgeleri veya API'leri değiştirmek
bir çözüm değildir.
Kullanıcının isteği üzerine her iki özgün ARM düzenlemesi iptal edildi ve
iptal edildiği doğrulandı
. Tamamlanan takip kaynakları ilk olarak

inceleme için tutuldu. Kullanıcı daha sonra yalnızca kalan
perakende doğrulama grubunun silinmesini onayladı ve özel sohbet Foundry grubunun tutulmasını açıkça istedi. `Canceled`Perakende grubu silindi ve ardından yapılan açık varlık denetimi
grubun mevcut olmadığını doğruladı. Tutulan Foundry grubu hâlâ mevcut; ilk altı
geçici grubun tamamının ve kullanılmayan yedek grubun da mevcut olmadığı kontrol edildi.
Son denetim salt okunurdu: hiçbir silme işlemi yeniden gönderilmedi, geçici olarak silinmiş hiçbir öğe
kalıcı olarak silinmedi ve başka bir sağlama girişiminde bulunulmadı. Tutulan Foundry
kaynakları ücret oluşturmaya devam edebilir; silinmiş kaynaklara ilişkin faturalama kayıtları gecikebilir.
Yeni birincil
değerlendirici hesabı oluşturma ve çok bölgeli iskeletin tamamı
onaylanmadı

Tutulan sohbet Foundry dağıtımı hedef alınmadı./Yeniden kullanılabilir
**sentetik duman testi denetleyicisi**. dört dağıtımın da mevcut olmasını gerektirir ve herhangi biri eksikse başarısız olur. Yanıt,

gömme biçimi, HTTPS hedefi, yönlendirme reddi ve hata gizleme denetimleri [perakende test paketiyle kapsanır. Beklenen](../../../examples/retail-multiagent-arm-template/verify_inference.py)
metin tamamlanmadan, pozitif kullanım bildirilmeden veya gerekli vektör biçimi sağlanmadan alınan HTTP başarısı, başarılı sayılmaz.
Dev-container imajının eksiksiz derlemesi
Özelliklerin tümünü içeren imaj başarıyla derleniyor:
Python 3.15 Bookworm

### Trixie denemesi iki kurulum kusurunu ortaya çıkardı: Docker özelliği

Docker CE seçimini **gerektiriyordu ve dağıtımın Azure CLI paketi**. bozuk
içe aktarma işlemleri yapıyordu. Bookworm, Microsoft'un Azure CLI
paketini kendi Python ortamıyla kurar; CLI ve uygulamanın aynı yorumlayıcı sürümünü kullanması gerekmez. İsteğe bağlı Node paket kurulumu da (`moby: false`)gereksiz ve başarısız olan npm kayıt defteri yolunu önleyecek şekilde
ayarlandı. `monitor` Tamamlanan imaj `rdbms` Uygulama Python sürümünü
Azure CLI sürümünü
ve CLI'nin
paketlenmiş Python sürümünü bildiriyor.

Dev-container imajının Python yama sürümü,
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
ayrı olarak test edilen 3.15.3 uygulama imajlarının sürümünden farklıdır; **3.15.2**, aynı küçük sürüm etiketinin kullanılması, yama sürümünün de aynı olduğu anlamına gelmez. **2.94.1**, Varsayılan
oluşturma sonrası komutu, bu doğrulama ağında herkese açık PyPI dosya barındırıcısının TLS el sıkışması **3.14.10**. nedeniyle hâlâ başarısız oluyor.
Açıkça seçilen ve
sertifikası doğrulanmış herkese açık bir yansıyla, oluşturma sonrası işlem ve katı atölye derlemesi

başarılı oluyor. Bu çalıştırmada, **MySQL yardım çıktısı ve gerçek Bicep derlemesi
de başarılı oluyor. Yansı isteğe bağlıdır; varsayılan yapılandırmaya gömülü değildir. Bkz.**. dev-container kılavuzu
Hiçbir sertifika doğrulaması devre dışı bırakılmadı.
Derlemelerde Git içermeyen, dışa aktarılmış herkese açık bir checkout kullanıldı; `az monitor --help`bulut durumu, kullanıcı profilleri,
SSH aracıları, kayıt defteri kimlik doğrulaması, özel ortam dosyaları veya bağlanmış
ana makine Docker soketi kullanılmadı. Ayrıcalıklı kapsayıcı çalıştırılmadı. Docker özelliklerinin kurulumu [ve istemci araçları kapsanıyor; ayrıcalıklı Docker-in-Docker arka plan hizmetinin davranışı ve](../docs/chapter-01-foundation/dev-containers.md).
VS Code

Codespaces etkileşimli başlangıcı/bu denetimlerle
onaylanmıyor.
Harici kaynak sabitlemeleri ve doğrulama kapsamı
Harici takip çalışmasında değişken bir dal değil, bu kesin herkese açık commit'ler kullanılıyor.
254/255 **256** 257

### 258

Harici takip çalışmasında değişken bir dal değil, bu kesin herkese açık commit'ler kullanılıyor.
Payda **20 dağıtılabilir uygulama birimidir**: ayrı ayrı beyan edilen
hizmetler ayrı sayılırken, birleşik bir API/ön yüzü görüntüsü bir kez sayılır.
Kaynak derleme, kapsayıcı görüntüsü oluşturma, yerel HTTP duman testi ve Azure
dağıtımı farklı kanıt düzeyleridir; hiçbiri bir sonrakinin yerini tutmaz.

| Harici depo | Arşivlendi | Birim | Sabitlenmiş herkese açık commit |
|---|---|---:|---|
| todo-nodejs-mongo | Evet | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Evet | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Evet | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Evet | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Hayır | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Hayır | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Hayır | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Hayır | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Evet | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Hayır | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Arşivlenmiş kaynaklar, derlemenin başarılı olup olmamasından bağımsız olarak tarihsel başvuru niteliğini korur.
Aşağıdaki beş plan yalnızca bakımı sürdürülen başvurular için geçerlidir ve yukarı akış kodlarında bulut işlemlerine veya değişikliklere
izin vermez.

**20 birim düzeyindeki kontrolden on biri tamamlandı:** dört kapsayıcı görüntüsü, iki C# API
sürüm derlemesi ve beş Java modülü derlemesi/testi (yedi test geçti).
Yalnızca Go görüntüsü varsayılan paket yolunu kullandı; diğer üç başarılı
görüntü açıkça belirtilmiş bir herkese açık Python yansısı kullandı. Her iki C# API'si de
alternatif resmi NuGet v2 uç noktasını gerektirdi. Bunlar uçtan uca uygulama
veya Azure dağıtımı başarıları değildir. Search sonucu ön uç paketlemesini ya da
dağıtım kancalarını değil, arka uç görüntüsünü kapsar.

Diğer **dokuz birim tamamlanamadı**. Varsayılan Python indirmeleri başarısız oldu
herkese açık dosya sunucusunun TLS bağlantısı; npm'de dahili yükleme hataları oluşmaya veya sertifika doğrulaması etkin ve TLS 1.2 seçiliyken TLS başarısız olmaya devam etti.
Gerekli derleme araçları eksikken npm çıkış kodunun
sıfır olması başarı olarak kabul edilmedi.
Arşivlenmiş Python todo API'sinde ayrıca bağımsız bir test bağımlılığı hatası var:
bildirilen gereksinimleri `httpx`içermediğinden testlerin toplanması, herhangi bir
test veya veritabanı işlemi başlamadan önce başarısız oldu.

### Harici birim düzeyinde derleme kanıtı

Aşağıdaki kaynak yolları, sabitlenmiş herkese açık depolara göredir. Dil
komutları, belirtilen dizinlerde geçici Linux kapsayıcılarının içinde çalıştırıldı;
Java komutları depo kök dizininden çalıştırıldı. Görüntü satırları, listelenen herkese açık bağlamdan
`docker build -f Dockerfile .` boş kimlik doğrulamalı bir Docker istemci yapılandırmasıyla, soketi bir
kapsayıcıya bağlamadan oluşturulan görüntülere karşılık gelir. Yukarı akıştaki uygulama kodu değiştirilmedi. Python Dockerfile kopyalama işlemlerinde
yalnızca paket aktarımına yönelik bir ayarlama yapıldı.
kullanıldı.
Harici kaynaklarda belirtilen SDK/taban/çalışma zamanı sürümleri sınandı;
bu dersin mevcut yerel sürüm temel çizgisine göre güncellenmedi veya sertifikalandırılmadı.

| Birim | Kaynak yolu | Komut ve sonuç |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: npm dahili çıkış işleyicisi hatasıyla çıkış kodu 0; `npm run build`: çıkış kodu 127, eksik `tsc` |
| Node todo API | `src/api` | Aynı yükleme sonucu; `npm run build`: çıkış kodu 127, eksik prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` ve `dotnet build Todo.Api.csproj -c Release --no-restore`: ikisi de çıkış kodu 0, iki nullable uyarısı |
| C# SQL web | `src/web` | `npm ci --include=dev`: dahili hatayla çıkış kodu 0; `npm run build`: çıkış kodu 127, eksik `tsc` |
| C# Function API | `src/api` | Aynı açık yapılandırmalı geri yükleme: çıkış kodu 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: çıkış kodu 0, oluşturulan WorkerExtensions geri yüklemesi dahil |
| C# Function web | `src/web` | `npm ci --include=dev`: dahili hatayla çıkış kodu 0; `npm run build`: çıkış kodu 127, eksik `tsc` |
| Python todo API | `src/api` | Varsayılan Docker derlemesi: PyPI TLS hatası. Yansı destekli `pip install -r requirements.txt -r requirements-test.txt`: çıkış kodu 0; `pytest -s -q tests`: içe aktarma sırasında çıkış kodu 4, eksik `httpx`. Yansı destekli başarılı bir görüntü derlemesi yok |
| Python todo web | `src/web` | `npm ci --include=dev`: dahili hatayla çıkış kodu 0; `npm run build`: çıkış kodu 127, eksik `tsc` |
| Store Node | `node-service` | Dockerfile derlemesi: 1. adımda çıkış kodu 1 `npm install`; görüntü yok |
| Store Python | `python-service` | Yansı destekli Dockerfile kopyalama derlemesi: çıkış kodu 0 |
| Store Go | `go-service` | Varsayılan Dockerfile derlemesi: çıkış kodu 0; ağdan yalıtılmış yerel `GET /inventory?id=smoke` beklenen varsayılan yanıtı döndürdü |
| Birleşik AI Chat görüntüsü | `src` | Yansı destekli Dockerfile kopyalama: NodeSource adımında çıkış kodu 1/Python bağımlılıklarından sonra APT kurulumu. Ayrı pnpm önyüklemesi katı TLS nedeniyle başarısız oldu; ön uç derlemesine geçilmedi |
| Birleşik AI Agents görüntüsü | `src` | Aynı görüntü derleme aşaması ve pnpm önyükleme hataları; ön uç derlemesine geçilmedi |
| Search arka uç görüntüsü | `app/backend` | Yansı destekli Dockerfile kopyalama derlemesi: çıkış kodu 0; ön uç, testler, kancalar ve bulut duman testi çalıştırılmadı |
| Contoso Chat API görüntüsü | `src/api` | Yansı destekli Dockerfile kopyalama derlemesi: çıkış kodu 0; çıkarım/değerlendirmesi yapılmadı |
| Java API ağ geçidi | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: çıkış kodu 0, dört test |
| Java müşterileri | `src/spring-petclinic-customers-service` | Aynı Maven komutu, `-pl spring-petclinic-customers-service`: çıkış kodu 0, bir test |
| Java veterinerleri | `src/spring-petclinic-vets-service` | Aynı Maven komutu, `-pl spring-petclinic-vets-service`: çıkış kodu 0, bir test |
| Java ziyaretleri | `src/spring-petclinic-visits-service` | Aynı Maven komutu, `-pl spring-petclinic-visits-service`: çıkış kodu 0, bir test |
| Java sohbet aracısı | `src/spring-petclinic-chat-agent` | Aynı Maven komutu, `-pl spring-petclinic-chat-agent`: çıkış kodu 0; test bildirilmedi veya model çağrılmadı |

Beş todo ön yüzü/npm derlemesi başarısız olan API'ler
`npm ci --include=dev` kullandı; `NODE_OPTIONS=--tls-max-v1.2` katı SSL yine de
etkin durumdaydı. İki AI `npm install -g pnpm@10.6.0` hızlı başlangıcı için ortak
denemesi TLS el sıkışma uyarısı nedeniyle çıkış kodu 1 ile sonlandı. Sözdizimi kontrolleri ve tamamlanan bağımlılık kurulumları başarılı uygulama derlemesi sayılmaz.
Başarılı uygulama derlemesi olarak sayılmaz.

Alternatif Python kaynağı
`https://pypi.tuna.tsinghua.edu.cn/simple`açıkça seçildi;
`--index-url` kalıcı bir ana makine ayarı olarak değil, temiz derleme çalışma alanlarında kullanıldı.
Sertifika doğrulaması etkin kaldı. Herkese açık bir yansı ayrı bir
paket tedarik zinciri güveni kararıdır; özel bağımlılıkları veya
uygulama verilerini göndermenin bir yolu değildir. Kendi çalışmalarınız için kuruluşunuzca onaylanmış bir kaynak kullanın.

Her iki C# derlemesinde .NET 8 SDK kapsayıcıları ve geçici bir `/workspace/NuGet.Config`
kullanıldı; bu kapsayıcının paket kaynağı listesinde yalnızca `https://www.nuget.org/api/v2/`.
Function derlemesi ayrıca oluşturulan WorkerExtensions geri yüklemesi için bu kaynağı açıkça kullandı. Bu geçici ayarlar yukarı akışa işlenmedi.
edilmedi.
Arşivlenmiş kaynakların başarıyla derlenmesi, çalışma zamanı desteği onayı anlamına gelmez.

Harici AZD kancaları, bulut dağıtımları, model çağrıları, paylaşılan veritabanı değişiklikleri
veya ayrıcalıklı çalışma zamanı testleri yürütülmedi. Java derlemesi/testleri,
kapsayıcı görüntülerini veya hizmetlerini sertifikalandırmaz. Buradaki tek harici hizmet
çalışma zamanı duman testi Go HTTP duman testidir; başarılı diğer kontroller yalnızca derleme/testleridir.

### Harici dağıtım planı: Container Apps Store API

Ayrı olarak onaylanmış bir bölgede yeni ve özel bir kaynak grubu kullanın. Temel kurulum için
özel bir kayıt defteri, bir Container Apps ortamı, üç hizmet, Log Analytics,
Application Insights, Cosmos DB, bir sipariş veritabanı/kapsayıcısı ve Dapr durumu gerekir.
Cosmos kapsayıcısının otomatik ölçeklendirme üst sınırı 4.000 RU/'dur. İlk testte isteğe bağlı API
Management'ı devre dışı bırakın; Bicep varsayılanını kabul etmeyin.

Sağlama işleminden önce, yukarı akıştaki kayıt defteri kullanıcı adı/ve parola parametrelerini
ve Cosmos anahtarı tabanlı durum bileşenini ele alın. Kapsamı sınırlı, yönetilen kimlikle kayıt defterinden
çekme ve desteklenen Entra tabanlı Dapr durum erişimini tercih edin. Kimlik bilgilerini bir
parametre dosyasına yazmayın veya harici şablonu sessizce değiştirip doğrulanmış olarak sunmayın.
Bu planın onaylanabilmesi için ayrıca gözden geçirilmiş, parolasız bir yapılandırma gerekir.
Ardından/üç görüntüyü derleyip
gönderin; gözden geçirilmiş şablonu ve önizlemeyi doğrulayın, dağıtım yapın ve sınayın `/`, `/inventory?id=smoke`, ayrıca açıkça onaylanmış sentetik
sipariş yazma/ve okuma işlemlerini gerçekleştirin. Kullanıcı incelemesine kadar tüm kaynakları koruyun; yalnızca ayrı bir temizlik onayından sonra tam olarak belirtilen
özel kaynak grubunu silin.

### Harici dağıtım planı: AI Chat hızlı başlangıcı

Eğitim için tutulan projeyi değil, yeni bir kaynak grubu ve AI projesi kullanın. Yukarı akış
temel kurulumu bir AI hesabı/projesi ve sohbet dağıtımı, Storage, kayıt defteri,
izleme, Container Apps ortamı/uygulaması, iş yükü kimliği ve rol atamalarını içerir.
Search isteğe bağlıdır ve varsayılan olarak kapalıdır. Yukarı akıştaki modelin/sürümünü/kapasitesini
mevcut bölgesel katalogla kontrol edin; varsayılanlarının hâlâ uygun olduğunu varsaymayın.
uygun olduğunu varsaymayın.

Çalıştırmadan önce `preup` ortam doğrulama ve `postdeploy` betiklerini inceleyin
`azd up`. Bölgeyi, model kotasını, rol atama izinlerini ve
anahtarsız iş yükü erişimini doğrulayın; GenAI içerik kaydını devre dışı bırakın. Şablon
doğrulaması ve/önizlemesinden ve açık dağıtım onayından sonra kullanıcı arayüzünün kökünü ve tamamlanmış çıktıya sahip bir
sentetik `/chat` isteği sınayın. İncelemeye kadar yeni kaynakları koruyun; temizlik için yumuşak silme davranışı dahil tam kaynak grubuna özel onay gerekir.
İncelemeye kadar kaynakları koruyun; temizlik için yumuşak silme davranışı dahil tam kaynak grubuna özel onay gerekir.

### Harici dağıtım planı: AI Agents hızlı başlangıcı

Başka yeni bir kaynak grubu/ve sabitlenmiş Bicep'in izin verdiği bir bölgede bir proje kullanın
(`eastus`, `eastus2`, `swedencentral`, `westus`, veya `westus3`), mevcut
aracı/model kullanılabilirliğine bağlı olarak. Temel kurulumda bir AI hesabı/projesi, model,
Storage, kayıt defteri, izleme, bir Container Apps ortamı/uygulaması, iş yükü
kimliği ve rol atamaları bulunur. İsteğe bağlı Search ve yerleştirmeler varsayılan olarak kapalıdır.
Parametre dosyası ve Bicep yedek model ayarları farklıdır; bunları açıkça çözüme kavuşturun.

Tüm AZD kancalarını inceleyin, ileti içerik izlemesini devre dışı bırakın, seçilen
modeli/sürümünü/SKU'sunu/ve kapasitesini doğrulayın; onay öncesinde yalnızca oluşturma işlemi içeren bir önizleme hazırlayın.
Ardından sağlayın/gözden geçirilmiş `azd up` akışıyla dağıtın, `/`sınayın ve
örneğin `/agent` uç noktasını sentetik girdilerle kullanın. Aracı değerlendirmesi veya
red-team iş akışları ayrı ve ücretlendirilen işlemlerdir; otomatik duman
kontrolleri değildir. İncelemeye kadar kaynakları ve tüm sentetik test durumunu koruyun; temizlik
için ayrıca tam kaynak grubuna yönelik yetkilendirme gerekir.

### Harici dağıtım planı: Search + OpenAI demosu

Önce barındırma hedefini seçin: sabitlenmiş Bicep, README'de Container Apps'ten söz edilmesine rağmen varsayılan olarak App Service'i ve bir
B1 planını kullanır. İlk plan tek bir
yeni B1 planı,/Web App, Basic Search, OpenAI sohbet ve/yerleştirme dağıtımları, Storage ve
izleme içerir. İsteğe bağlı Speech, Cosmos geçmişi, değerlendirme ve bulut alımını
kapalı tutun. Mevcut model adlarını, sürümlerini, dağıtım adlarını, SKU'ları ve
kapasiteleri açıkça seçin; ortam değişkeni ikameleri doğrulanmış dağıtım varsayılanları değildir.

AZD kancalarını ve dizin oluşturma davranışını inceleyin, yalnızca oluşturulmuş belgeleri kullanın ve
uygulamanın Search/OpenAI/ve Storage erişimi için Entra rollerini doğrulayın. Bölgesel kontrollerin ardından,
doğrulama,/önizleme ve dağıtım onayından sonra gözden geçirilmiş `azd up`akışı çalıştırın,
`/`sentetik bir `/chat` yanıtı beklenen alıntılarla doğrulayın. Asla
özel belgeleri tohum verisi dizinine koymayın. Kesintiye uğramış bir dağıtımdan
sonra bile Search ücret doğurabilir. İnceleme için özel kaynak grubunu koruyun ve
daha sonra kapsamı tam olarak belirlenmiş temizlik onayı isteyin.

### Harici dağıtım planı: Container Apps üzerinde Java

Yukarı akışın izin verdiği bir bölgede yeni ve özel bir kaynak grubu kullanın. Temel kurulumda
bir kayıt defteri, kimlikler, VNet/alt ağı, Container Apps ortamı, üç yönetilen Java
bileşeni, beş uygulama hizmeti, MySQL Flexible Server/veritabanı, izleme ve
OpenAI bulunur. Veritabanı varsayılanları Burstable B1ms, 20 GB, yedi günlük yedekleme ve HA olmamasıdır.
Dağıtım yapılandırmasını seçmeden önce eski yerleştirme varsayılanını ve tarihli görüntüleri güncel yaşam döngüsü
ve görüntü desteği açısından inceleyin.

Önce ikinci bir uyuşmazlığı giderin: parametreler tarihi, önceden oluşturulmuş MCR
görüntülerini seçerken, `azure.yaml` kaynak derlemelerini açıklıyor ve özel `up` iş akışı
yalnızca kaynak sağlıyor. Önceden oluşturulmuş görüntüler ile kaynaktan derlenen görüntüler arasında açıkça seçim yapın; iki yol da Maven derlemesiyle sertifikalandırılmaz. Ayrıca yönetici parolası
önyüklemesini ve geniş kapsamlı Azure hizmetleri veritabanı güvenlik duvarı kuralını
onaydan önce çözüme kavuşturun.
Desteklendiği durumlarda parolasız veritabanı/başlatma erişimini tercih edin; parola içeren
dosyalara veya gizli bilgi içeren komut satırlarına bu plan kapsamında izin verilmez. Bu
kararların ardından kancaları gözden geçirin,/önizlemeyi doğrulayın, seçilen görüntü yolunu dağıtın ve
ağ geçidini ve salt okunur Petclinic rotalarını test edin. Sentetik bir sohbet aracısı çağrısı
ayrı bir model kontrolüdür. İnceleme için her şeyi saklayın; daha sonraki temizlik
yeniden kullanılan harici kaynakları değil, yalnızca özel olarak yetkilendirilmiş grubu kapsamalıdır.

## Dokümantasyon ve kapsam sınırları

Mevcut bağlantı denetleyicisi birim testleri başarılı oluyor ve katı MkDocs atölye derlemesi,
geri yüklendikten sonra `requirements-dev.txt` yalıtılmış bir ortamda başarılı oluyor.
Çevrimdışı son İngilizce kontrolünde **67 dosya, 725 yerel bağlantı ve sıfır hata raporlanıyor**;
272 harici URL'si getirilmeyip envantere alınıyor.

İngilizce bölümlerde kısmi Bicep/YAML/Python entegrasyon parçaları ve elle yürütülen
komutlar ile bağımsız olarak sürdürülen harici şablonlar bulunuyor. Bunlar **tümünün
tek başına çalıştırılabilir uygulamalar olduğu anlamına gelmez**. Çitli kod bloklarının her birini betik olarak çalıştırmayın
ve harici projelerin bu yerel testlerle doğrulandığını söylemeyin. Tarihli mevcut
Kasım incelemeleri, Aralık ayında yeni yürütülmüş testler değil, geçmişe ait kanıtlardır.

İlk denetimde kök README, İngilizce bölümler, kaynaklar ve atölye için yapılan kod bloğu envanterinde
şunlar bulundu: **42 Python bloğu**, Python 3.13'ün araçlarıyla tümü ayrıştırılabiliyor
`ast.parse`. Bu yalnızca
sözdizimini denetler; içe aktarımları, hizmet uyumluluğunu, çevresindeki uygulama kodunun eksikliğini,
kimlik bilgilerini veya çalışma zamanı davranışını denetlemez. Aynı envanterde 105 Bicep
parçası, 59 YAML bloğu ve 474 düz Bash bloğu da bulunuyor; bunların tümü topluca çalıştırılmadı.
Bash kurulumundaki/retail betikleri ile PowerShell kurulum betiği sözdizimi kontrollerini geçiyor.
İlk denetimde dev-container görüntüsü/özellikleri uçtan uca derlenmedi;
takip sonuçları bir görüntü derlemesi ile araçların çalışmasını ve oluşturma sonrası
yürütmeyi birbirinden ayırıyor.

Oluşturulan `translations/` ve `translated_images/` düzenlenmez.
Bu doğrulama kaydında gerçek kimlik bilgilerine, ortam dökümlerine, hesap tanımlayıcılarına veya bağlantı
dizelerine yer verilmemelidir.

Örnekler dizininde bağlantı verilen on harici deponun tümüne erişilebiliyor. Beşi
arşivlenmiş durumda: dört `todo-*` bağlantı ve `contoso-chat`. Bunlar artık açıkça
geçmişe ait referanslardır; kök hızlı başlangıç kılavuzu, bakımı sürdürülen yerel Flask API'sini kullanır.
Yukarıdaki sabitlenmiş derleme kanıtları, bakımı sürdürülen beş
harici uygulamanın uçtan uca dağıtıldığını veya çalıştığını göstermez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->