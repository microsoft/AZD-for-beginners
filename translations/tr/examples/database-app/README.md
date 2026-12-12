# App Service Üzerinde Flask ve Azure SQL

**Seviye:** Orta düzey · **Süre:** Ön koşullar tamamlandıktan sonra 30–60 dakika

Azure Developer CLI ile salt okunur bir Flask API'si dağıtın (`azd`). Bu örnek
SQL parolaları yerine Microsoft Entra belirteçlerini kullanır. Yönetilen kimlik, Azure tarafından uygulamanıza atanan bir Azure
kimliğidir; Azure kimlik bilgilerini sağlar.

Aynı **Dockerfile yerel ortamda ve Linux App Service'te çalışır**. Bir kaynak/ZIP
dağıtımından farklı olarak, bu gerçek Microsoft SQL ODBC sistem sürücüsünü ve
Python paketlerini de yükler. Parola, API anahtarı veya kayıt defteri yöneticisi kimlik bilgileri
gerekli değildir.

## Öğrenecekleriniz

Altyapıyı hazırlayacak, veritabanını dağıtım
yöneticisi olarak başlatacak ve ardından API'yi ayrı bir salt okunur kimlikle çalıştıracaksınız.

Ayrıca bulunmayan bir ürünü (404) veritabanı kesintisinden ayırt edeceksiniz (hazırlık uç noktasında
503 durum kodunu)ve Azure aboneliği olmadan yerel testleri çalıştıracaksınız.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Kaynaklar: özel kaynak grubu, B1 Linux App Service planı, kapsayıcı Web App,
Basic Azure Container Registry, kullanıcı tarafından atanan yönetilen kimlik, yalnızca Entra kullanan SQL
sunucusu, Basic 2 GB SQL veritabanı, Application Insights ve Log Analytics.

## Önkoşullar

Dağıtım için aşağıdaki araçları yükleyin. Docker Linux kapsayıcılarını çalıştırıyor olmalıdır.
gereksinim duymaz
Flask'a, pyodbc'ye veya yerel olarak yüklenmiş bir ODBC sürücüsüne.

Şunu kullanın: **aynı Azure hesabını, kiracıyı ve aboneliği** şunlar için: `az` ve `azd`.
Varsayılan şablon, bir CI hizmet sorumlusu yerine gerçek bir dağıtım kullanıcısı bekler.

• **Azure Developer CLI:** Kararlı `azd` **1.40.1 veya üzeri**, App Service kapsayıcı dağıtımı desteğiyle.
• **Azure CLI:** SQL Entra yöneticisi olabilecek bir kimlikle oturum açın.
• **Docker:** Linux derleyip çalıştırın `amd64` ARM geliştirme makinelerinde de dahil olmak üzere kapsayıcılar.
• **Python:** Hook'lar için ana makinede Python 3.10+; uygulama imajı **3.15.3**, 2026-12-10 tarihinde doğrulanan en son kararlı sürümü kullanır.
• **PowerShell 7:** Windows azd hook'ları için gereklidir. POSIX hook'ları `sh` ve `python3`.
• **Azure izinleri:** Kaynak oluşturma izinleri ve `Microsoft.Authorization/roleAssignments/write`örneğin dağıtım kapsamındaki Contributor ve Role Based Access Control Administrator. Sağlama, uygulamaya ACR kapsamlı AcrPull ve dağıtımı yapana AcrPush atar.
• **Ağ:** Makinenizin genel giden IPv4 adresini bilin. VPN veya kurumsal proxy, SQL'in gördüğü adresi değiştirebilir.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python bağımlılıkları, 2026-12-10 tarihinde doğrulanmış kararlı sürümlere sabitlenmiştir:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 ve
microsoft-opentelemetry 1.6.0. Görüntü Debian 13 kullanır (Trixie), Microsoft ODBC Driver 18 tarafından desteklenen
ve güncel `msodbcsql18` paketini
Microsoft'un Debian 13 deposundan yükler. Derleme sırasında bu sürücünün EULA'sı kabul edilir.
Docker derlemesi varsayılan olarak genel PyPI dizinini kullanır; `PYTHON_PACKAGE_INDEX` bir
kuruluşun güvenilir HTTPS paket aynası için isteğe bağlı derleme bağımsız değişkenidir.
Ayna kimlik bilgilerini asla derleme bağımsız değişkenlerine koymayın.

## Dağıtın ve başlatın

Aşağıdaki komutlar depo kök dizininde PowerShell kullanır. Kendinize ait
genel IPv4 adresinizi gizli tutarak sağlayın; hesap bilgilerini veya belirteçleri
Git'e, sorunlara veya günlük kayıtlarına. `azd` ortam değerlerini yoksayılan `.azure`
dizin.

Kaynak sağlama işlemi Azure kaynaklarını değiştirir ve belgelenmiş rol atamalarını oluşturur.
Çalıştırmadan önce şablonu ve maliyet etkilerini gözden geçirin.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

İstendiğinde desteklenen bir bölge seçin. `AZURE_PRINCIPAL_ID`, azd tarafından sağlanan,
SQL Entra yöneticisi olur. SQL parola kimlik doğrulaması devre dışı bırakılır.
Sağlama, bekleyen bir kapsayıcı görüntüsü başvurusu bırakır; site sunmaya
uygulamayı yalnızca `azd deploy` görüntüsünü derleyip gönderip seçtikten sonra.

Bu `postprovision` kancası:

1. Uygulama imajının benzersiz bir etiket taşıyan yerel kopyasını oluşturur.
2. Azure CLI oturumunuzdan, şu öğeyi kullanarak SQL kapsamlı bir erişim belirteci alır:
   sağlanan abonelik.
3. Bu belirteci kısa ömürlü bir kapsayıcıya şu yolla iletir: **standart girdi**, komut bağımsız değişkenleriyle değil,
   bir ortam dosyasıyla, imaj katmanıyla veya dağıtım çıktılarıyla da değil.
4. Oluşturur `dbo.products` ve yalnızca tablo boş olduğunda beş satır ekler.
5. Uygulamanın yönetilen kimliği için kapsüllenmiş bir veritabanı kullanıcısı oluşturur ve
   **yalnızca SELECT yetkisini `dbo.products` için verir**. SID'nin açıkça belirtilerek oluşturulması, şu izinlere duyulan gereksinimi ortadan kaldırır:
   SQL sunucusu kimliği için dizin okuma izinlerine. Yönetilen kimlikler `TYPE = E`
   için bu SID, kimliğin **istemci kimliğini**, değil,
   nesne/sorumlu kimliğini kodlar. Hook şu değeri okur: `WEB_IDENTITY_CLIENT_ID`; uygulama şu yolla aynı kimliği seçer:
   aynı kimliği şu yolla seçer: `AZURE_CLIENT_ID`. Sorumlu kimlikleri, şu işlemler için doğru olmaya devam eder:
   Azure rol atamaları; ancak bu SQL SID'si için kullanılmamalıdır.
6. İşlemi atomik olarak tamamlar veya hata durumunda geri alır; ardından kapsayıcısını ve
   benzersiz bir etiket taşıyan imajı kaldırır. İşlemsel bir uygulama kilidi, önyükleme çalıştırmalarını sıraya koyar.
   İşlem sahipliği ODBC'de kalır (`autocommit=False` ve
   `commit()`/`rollback()`); üzerine açık bir SQL `BEGIN TRANSACTION` komutu eklenmez.
   Başarı, yalnızca işlem tamamlandıktan ve bağlantı kapatıldıktan sonra günlüğe kaydedilir.

Uygulama başlangıçta şemayı hiçbir zaman oluşturmaz veya verileri tohumlamaz ve DDL/yazma
izinleri yoktur. Gunicorn yalnızca istekleri sunar. Önyükleme, SQL
hazır olana kadar kısa süre yeniden dener. Başarısız olursa CLI kimliğinizi, SQL Entra yöneticisini ve
güvenlik duvarı adresini kontrol edip yeniden deneyin:

```powershell
azd hooks run postprovision
azd deploy
```

Silme/uygulama kimliğini değiştirme, mevcut bir
SQL kullanıcısını sessizce yeniden eşlemez: önyükleme başarısız olur; böylece bir yönetici önce bu kullanıcıyı inceleyebilir.
Bu örneğin parola tabanlı eski bir sürümünden geçişte kullanılması gereken ortam
**yeni bir azd ortamıdır**; mevcut bir sunucunun kimlik doğrulamasını ve kullanıcılarını dönüştürmek
ayrı bir yönetim geçişidir.

## Dağıtılan API'yi doğrulayın

Dağıtımdan sonra aşağıdaki uç noktaları çağırın. API'nin tarayıcı arayüzü veya yazma
rotaları yoktur. Boş bir tablo geçerlidir; dokunulmamış bir veritabanında beş
ürün görmelisiniz.

`/health` uygulamanın sorgulayabildiğini **gerçek ürünler tablosunu**, yalnızca
bir bağlantı açmasını değil. Bu nedenle eksik şemayı ve eksik SELECT
iznini ve bağlantı hatalarını da algılar.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Beklenen: ana sayfa 200; sağlık 200 ile `status: healthy`; beş ürün; Laptop fiyatı
1299.99; mevcut olmayan kimlik 404. Veritabanı hatası sağlık 503 ve sorgu 500 döndürür,
bağlantı ayrıntılarını açığa çıkarmayan genel hatalarla/hesap ayrıntıları.

## Azure olmadan yerel doğrulama

Bu komutlar gerçek çalışma zamanını derler ve standart kitaplık birim testlerini çalıştırır.
Testler SQL bağlantılarını ve kimlik bilgilerini taklit eder, **ancak** Flask yönlendirmesini veya yanıt
serileştirmesini taklit etmez. Azure oturumu açma, SQL hizmeti, gizli bilgi veya telemetri hedefi
gerekli değildir.

Aşağıdaki HTTP fixture açıkça **taklit edilmiş SQL kullanır**: Gunicorn'u ve
HTTP sözleşmesini doğrular; Azure SQL kimlik doğrulamasını veya SQL sözdizimini değil. Test dosyaları hariç tutulur
uygulama imajından.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Canlı bir yerel HTTP duman testi için benzersiz bir kapsayıcı adı ve kullanılmayan bir bağlantı noktası seçin:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

İstek göndermeden önce Gunicorn'un başlaması için biraz bekleyin. Hataları kontrol etmek için,
imajı normal şekilde çalıştırın **SQL ayarları olmadan**: `/` 200 olarak kalır ve `/health`
sahte bir veritabanını etkinleştiren bir çalışma zamanı anahtarı özellikle yoktur.

Sağlama yapmadan altyapıyı derleyin:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Gerçek SQL ile yerel geliştirme

Yerel geliştirme için Python 3.15 ve Microsoft ODBC Driver 18 yüklü olmalıdır.
Uygulama, Azure CLI kimliğinizi kullanır, eğer `AZURE_CLIENT_ID` ayarlanmamışsa. Azure,
bu değişkeni dağıtılan kapsayıcıda atanmış yönetilen kimliğe ayarlar.

Sağlanan SQL Entra yöneticisi olarak oturum açın veya bir yöneticiden
uygun veritabanı izinlerine sahip ayrı bir geliştirici kullanıcısı oluşturmasını isteyin. Şundan emin olun
geliştirici güvenlik duvarı kuralının mevcut dış IP adresinizle eşleştiğinden emin olun.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` bir başvurudur, **otomatik olarak yüklenmez**. Uygulama bir
şifrelenmiş bağlantı dizesini ayrı ana bilgisayar adı/veritabanı ayarlarından oluşturur ve sağlar
her bağlantı için yeni bir Entra erişim belirteci sağlar. ODBC havuzlaması devre dışı bırakılır; böylece
kapatılmış, belirteçle kimlik doğrulanan bağlantılar beklenmedik biçimde yeniden kullanılmaz.

## İzleme ve sorun giderme

Uygulama **Microsoft OpenTelemetry Distro**, kullanıyor; bu seçenek artık
Microsoft Learn tarafından yeni Python enstrümantasyonu ve OpenCensus geçişleri için öneriliyor.
Flask'tan önce başlatılır ve yalnızca adı belirtilen `database_app` günlükçüyü seçer.
Application Insights ayarları altyapı üzerinden sağlanır; kod deposuna
bağlantı dizeleri olarak eklenmez veya dağıtım çıktılarında yazdırılmaz.

Otomatik Flask istek telemetrisi ve adlandırılmış uygulama günlükleri etkinleştirilir
`APPLICATIONINSIGHTS_CONNECTION_STRING` mevcut olduğunda. Bu **hiçbir şekilde** yapılandırmaz:
SQL denetimini, SQL bağımlılık aralıklarını, uyarıları veya özel ağ iletişimini. Yerel testler
telemetriyi devre dışı bırakır. Aynı işlemde hem Microsoft hem de Azure Monitor
dağıtımlarını başlatmayın veya yinelenen App Service otomatik enstrümantasyonunu etkinleştirmeyin.

İsteklerden sonra, veri alım gecikmesini göz önünde bulundurarak Application Insights Logs'u inceleyin:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Görüntü dağıtımı başarısız oluyor:** azd sürümünü, Docker'ı, ACR uç nokta çıktısını ve kayıt defteri rol atamalarının yayılımını kontrol edin. Yeniden deneyin `azd deploy` yayılımın ardından; kayıt defteri yönetici parolalarını etkinleştirmeyin.
• **ODBC hataları:** Görüntü Driver 18'i yükler ve `libgssapi-krb5-2`. Yerel geliştirme de aynı desteklenen sürücüye ihtiyaç duyar; yalnızca pyodbc'yi yüklemek yeterli değildir.
• **Önyükleme başarısız:** CLI kimliğinin ve aboneliğin azd ile eşleştiğini doğrulayın, `SQL_CLIENT_IP`, ardından kancayı yeniden çalıştırın. Kanca, ham kimlik bilgisi//sürücü istisnalarını kasıtlı olarak gizler.
  Hatalar, sürücünün
  ileti `42000` ve SQL kodu `40615` dışında yalnızca SQLSTATE ve sayısal SQL hata kodlarını bildirir; bu, SQL güvenlik duvarı engellemesine işaret eder.
  Proxy üzerinden erişilen bir HTTPS IP yankılama hizmeti,
  SQL'in giden TDS bağlantısı için kullandığı adresten farklı bir/genel IP adresi bildirebilir.
  SQL istemcisinin gerçek dışa giden bağlantı adresini özel olarak doğrulayın ve yalnızca tam olarak bu IPv4 adresine izin verin;
  sorun giderme amacıyla güvenlik duvarını hiçbir zaman tüm istemci adreslerine açmayın.
• **Sağlık denetimi 503:** Şemayı, kapsayıcı kullanıcı SID'sini, SELECT iznini ve SQL güvenlik duvarını kontrol edin. Bağlantı hatasını aşmak için TLS doğrulamasını asla devre dışı bırakmayın.
  Çalışma zamanı günlükleri yalnızca SQLSTATE ve sayısal SQL kodlarını içerir. Oturum açma hatalarında,
  SQL SID'sinin seçilen yönetilen kimliğin **istemci kimliğini**.
  kodladığını doğrulayın. Önyükleme, farklı SID'ye sahip mevcut bir kullanıcıyı kasıtlı olarak reddeder; bir
  yöneticinin bu örnek kullanıcıyı sessizce yeniden eşlemek yerine inceleyip
  yeniden oluşturması gerekir.
• **Şema değişiklikleri:** Yönetimsel önyükleme/geçişlerini güncelleyin ve kancayı yeniden çalıştırın. `azd deploy` tek başına şemayı değiştiremez.

## Alıştırmalar, maliyetler ve temizlik

Eksik bir ürün kimliği deneyin, ardından bir ürünün fiyatını SQL Sorgusu
Düzenleyicisi'nde yönetici olarak sıfıra ayarlayın. `/products/1` şunu döndürmelidir `0.0`, değil `null`.
Daha sonra fiyatı eski hâline getirin. Üretim verileri üzerinde deneme yapmayın.

B1 App Service, Basic SQL ve Basic ACR sürekli ücretlere tabidir; Log Analytics
veri alımı ve depolama ek maliyetlere yol açabilir. Web uygulamasını durdurmak App Service
plan ücretlerini durdurmaz. Şu araca göz atın: [fiyatlandırma hesaplayıcısı](https://azure.microsoft.com/pricing/calculator/).

**Öğretici kolaylıkları:** SQL genel ağ erişimi etkin. `AllowAzureServices`
diğer müşterilerin aboneliklerinden gelen Azure kaynaklı trafiğe de izin verir; ayrıca
bu uygulamaya da izin verir; yine de Entra yetkilendirmesine tabidir. `DeveloperBootstrap` sizin
sağlanan tek IP adresini ekler ve kalıcı kılar; böylece önyüklemeyi yeniden çalıştırdığınızda/yerel geliştirme çalışır.
Artık gerekmediğinde bu kuralı kaldırın veya azd ile örneğin tamamını kaldırın.
Üretim ortamı ayrıca API kimlik doğrulaması, özel/kapsamı sınırlandırılmış ağ yapılandırması, resmi
geçişler, gözlemlenebilirlik incelemesi, yedekleme/kurtarma testleri ve bağımlılık güncellemeleri gerektirir.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Silme istemini gözden geçirin ve yalnızca örneğe özel kaynakları kaldırın.
Kendi yerel test görüntünüzü şu komutla kaldırın `docker image rm database-app:local`.

## Resmî referanslar

Uygulamanın aşağıdaki kaynaklara göre incelendiği tarih **2026-12-10**.
Bulut dağıtımı, Entra kimlik doğrulama/izinleri ve telemetri alımı hâlâ
doğrulanabilmesi için gerçek bir abonelik gerektiriyor; yerel mock'lar bunları kanıtlamaz.

• [Python'ın kararlı sürümleri](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python kurulumu](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Dağıtımı kaynak kodu](https://github.com/microsoft/opentelemetry-distro-python)
• [azd ile App Service kapsayıcıları](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd kancaları](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux'ta ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra erişim belirteçleri](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID ve TYPE ile CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra yapılandırması](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Konteyner örnekleri](../../../../examples/container-app) · [Kurs ana sayfası](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->