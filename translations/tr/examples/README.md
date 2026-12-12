# Örnekler — İngilizce Kaynak ve Azure Örnekleri

Bunlar öğrenme amaçlı örneklerdir; üretim için sertifikalandırılmış uygulamalar değildir. Komutları
çalıştırmadan önce her örneğin ön koşullarını, sınırlamalarını, maliyetlerini ve temizleme yönergelerini
okuyun. Azure kullanılabilirliğini ve kotalarını aboneliğinizde kontrol etmelisiniz.

- [Kurs ana sayfası](../README.md)
- [Kurulum](../docs/chapter-01-foundation/installation.md)
- [Sorun giderme](../docs/chapter-07-troubleshooting/common-issues.md)

## Yerel ortamda gerçekte neler var?

Toplamda **dört uygulama örneği** ve **bir altyapı iskeleti**:

| Örnek | Yerel uygulama | Öğrenme odağı | Seviye |
|---|---|---|---|
| [Basit Flask API'si](../../../examples/container-app/simple-flask-api) | Flask CRUD API'si, Dockerfile, Bicep, `azure.yaml` | Kapsayıcı dağıtımı, problar, günlükler | Başlangıç |
| [İki hizmetli mikro hizmetler](../../../examples/container-app/microservices) | Node.js ağ geçidi ve salt okunur Python ürün hizmeti, Dockerfile'lar, Bicep, `azure.yaml` | Dahili HTTPS iletişimi, bağımsız ölçeklendirme | Orta |
| [Veritabanı uygulaması](../../../examples/database-app) | Flask okuma API'si, Azure SQL, App Service, Bicep, `azure.yaml` | SQL bağlantısı, başlatma, günlükler | Orta |
| [Azure OpenAI sohbeti](../../../examples/azure-openai-chat) | Yerel Python CLI'si, parolasız Foundry hesabı/projesi/model Bicep'i, yalnızca altyapı `azure.yaml` | Entra kimlik doğrulaması, v1 Responses, sohbet geçmişi | Orta |
| [Perakende altyapısı](../../../examples/retail-multiagent-arm-template) | ARM şablonu, parametreler, Bash dağıtım betiği; **yalnızca hello-world kapsayıcıları** | Gelecekteki çok etmenli bir uygulama için altyapı | İleri |

Bu [perakende senaryosu](retail-scenario.md) bir **mimari taslaktır**, tam bir
çok etmenli uygulama değildir. Perakende etmeni kodu, sohbet ön yüzü, yönlendirici
API'si, arama veri işlem hattı, değerlendirme CLI'si, otomatik yük devretme veya üretim
ortamına hazırlık dahil değildir. Bunlar ayrıca tasarlanmalı, geliştirilmeli ve test edilmelidir.

Mikro hizmetler [genel bakışı](microservices/README.md) çalıştırılabilir
iki hizmetli örneğe işaret eder; ayrı bir dağıtım dizini değildir.

## Doğrulananlar

10 Aralık 2026 tarihli [doğrulama kaydı](VALIDATION.md) kesin kontrolleri listeler
azd 1.40.2 kullanılarak her yerel uygulama için. Bunlar gerçek HTTP kontrollerini,
parolasız model çağrılarını, SQL kalıcılığını ve yönetilen kimlik kontrollerini ve
uygulandığı yerlerde hizmetler arası telemetriyi içerir. Sohbet uygulaması, barındırılan bir
web uygulaması değil, Azure'ı çağıran yerel bir CLI olarak kalır.

Perakende örneğinde envanter ve gömme çıkarımı için başarılı sonuç kanıtları vardır; ancak
çok bölgeli iskeletin tamamlanması hâlâ engellenmiştir ve çalışan bir etmen uygulaması
sunulmamaktadır. Tam bir dev-container imajı derlemesi de başarılıdır; ancak belgelenmiş bir
varsayılan, oluşturma sonrası paket ağı sınırlaması vardır. Kaynak kodu derlemesini, imaj
derlemesini, canlı hizmet kontrolünü ve tamamlanmış bir Azure dağıtımını farklı sonuçlar olarak değerlendirin.

## Önerilen öğrenme yolu

1. Flask API'sini dağıtın ve `/health` ve CRUD işlemlerini doğrulayın.
2. Veritabanı uygulamasını dağıtın ve önceden eklenmiş beş ürünü doğrulayın.
3. İki hizmetli örneği dağıtın ve ağ geçidinden ürüne yapılan istekleri doğrulayın.
4. Sohbet kaynaklarını oluşturun ve etkileşimli CLI'yi **yerel olarak**.
5. çalıştırın.

Ön koşullar ve doğrulama dahil her uygulama örneği için yaklaşık 30–60 dakika ayırın.
Perakende uygulamasının geliştirilmesi ayrı bir geliştirme projesidir;
30 dakikalık bir atölye çalışması değildir. Mimarisini okumak yaklaşık 2–3 saat sürer; uygulama
geliştirme ve üretime hazırlık, kılavuzda belirtilen örnek niteliğindeki
80–120 geliştirme saatinden çok daha uzun sürebilir.

## Hızlı başlangıç

Depo kök dizininden, ilk kapsayıcı örneği için:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Beklenen: HTTP 200 ve şunu içeren JSON: `"status": "healthy"`.
Yerel kapsayıcı derlemesi için Docker'ın çalışıyor olması gerekir.

Sohbet için [sohbet README'sini](azure-openai-chat/README.md): izleyin;
`azd provision`, gizli olmayan uç nokta/dağıtım çıktısını yükleyin,
Azure CLI'da oturum açın, `src/requirements.txt`uygulamasını yükleyin ve `python src/chat.py`.
Barındırılan bir sohbet hizmeti veya alınacak bir API anahtarı yoktur.

Perakende örneği için [ARM kılavuzunu](retail-multiagent-arm-template/README.md).
kullanın. Burada `azure.yaml` yoktur ve **dağıtılmaz** veya kaldırılmaz. `azd up`/`azd down`.

## Maliyetler ve sınırlamalar

- Tüm dağıtımlar ücretlendirilen Azure kaynakları oluşturur. Sıfıra ölçeklendirme yalnızca
  uygulama işlem kaynakları için geçerlidir; kayıt defteri, veritabanı, depolama, arama veya günlük maliyetlerini ortadan kaldırmaz.
- Kesin fiyatlar bölgeye, para birimine, trafiğe, model/SKU'suna ve saklama süresine bağlıdır.
  Dağıtımdan önce [Azure fiyatlandırma hesaplayıcısını](https://azure.microsoft.com/pricing/calculator/)
  kullanın ve Azure Maliyet Yönetimi'nde bir bütçe yapılandırın.
- Flask CRUD verileri bellekte tutulur; varsayılan olarak tek bir çalışanla ve en fazla bir çoğaltmayla sınırlıdır.
  Yeniden başlatma veya sıfıra ölçeklendirme sırasında kaybolur. Bu, kalıcı depolama değildir.
- Ürün mikro hizmeti yalnızca GET uç noktalarını sunar. Sipariş hizmeti, kullanıcı
  hizmeti, veritabanı, Service Bus, C## veya Go uygulaması dahil değildir.
- Application Insights kaynakları her uygulamayı otomatik olarak araçlandırmaz.
  Gerçekte hangi telemetrinin üretildiği için her örneğin belgelerine bakın.
- Örneklerde uygulama kimlik doğrulaması yoktur. Üretim öncesinde kimlik, yetkilendirme,
  kalıcı depolama, ağ denetimleri, testler ve operasyonel prosedürler ekleyin.

## Harici Azure Örnekleri — ayrı olarak klonlayın

Bu bağlantılar ayrı depolardaki referanslardır; **yerel örnekler değildir**.
Kurulum yönergeleri, uygulama, bağımlılıklar ve maliyetler ilgili depoların bakım sorumlularına aittir.

| Örnek | Odak |
|---|---|
| [Node.js + MongoDB yapılacaklar uygulaması](https://github.com/Azure-Samples/todo-nodejs-mongo) | Veritabanı kullanan Node.js uygulaması |
| [C# + SQL yapılacaklar uygulaması](https://github.com/Azure-Samples/todo-csharp-sql) | C# ve Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C# Functions ve SQL içeren statik ön yüz |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python sunucusuz uygulaması |
| [Container Apps mağaza API'si](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Kapsayıcıya alınmış mağaza arka ucu |
| [Yapay zekâ sohbeti hızlı başlangıcı](https://github.com/Azure-Samples/get-started-with-ai-chat) | Yapay zekâ sohbet uygulaması |
| [Yapay zekâ etmenleri hızlı başlangıcı](https://github.com/Azure-Samples/get-started-with-ai-agents) | Etmen uygulaması |
| [Search + OpenAI demosu](https://github.com/Azure-Samples/azure-search-openai-demo) | Arama ve alıntılarla RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Diyaloğa dayalı yapay zekâ örneği |
| [Container Apps'te Java](https://github.com/Azure-Samples/java-on-aca) | Java mikro hizmetleri |

**Kaynak depoların durumu 10 Aralık 2026'da kontrol edildi:** dört `todo-*` depo
ve `contoso-chat` bu tabloda **arşivlenmiştir**. Bunları yalnızca geçmişe dönük
referanslar olarak saklayın; güncel dağıtım başlangıç noktaları olarak kullanmayın. Diğer beş depo
arşivlenmemiştir. [Sabitlenmiş takip belgesi](VALIDATION.md#external-source-pins-and-validation-scope)
tamamlanmış 11 bileşen derlemesi/ve 20 test kontrolünü kaydeder; bunlara alternatif
genel paket aktarım yöntemleri de dahildir. Dokuz birim hâlâ engellenmiştir; bu harici
uygulamaların hiçbiri bu denetimde Azure'a yeniden dağıtılmamıştır.

Daha fazla projeyi [AZD şablon galerisinde](https://azure.github.io/awesome-azd/).
keşfedin. Harici bir projenin `azd` desteklediğini, güncel README'sini kontrol etmeden varsaymayın.

## Depo yapısı

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Bu dizinde vaat edilen ortak bir `configurations/`, `scripts/`veya test dizini
yoktur. Gerçek dosyalar ve isteğe bağlı genişletme fikirleri her kılavuzda belirtilmiştir.

## Temizleme

Dört AZD örneği için, seçtiğiniz örnek dizininden bunu **çalıştırın**:

```bash
azd down
```

Silme istemini inceleyin. Perakende örneği için yalnızca oluşturduğunuz özel kaynak grubunu,
ARM kılavuzundaki yönergeleri kullanarak silin. Temizleme sonrasında Azure Maliyet Yönetimi'ni kontrol edin;
faturalama verileri daha sonra gelebilir. Silme işleminin yalnızca gönderilmiş değil,
tamamlanmış olduğunu doğrulayın. Yeniden kullanılan Foundry projelerini kaldırmayın veya
silinmiş durumdaki öğeleri ayrı bir sahiplik incelemesi ve açık onay olmadan kalıcı olarak silmeyin.

## Katkıda bulunma

Her uygulama örneğine kaynak kodunu, altyapıyı, dağıtım yapılandırmasını, uygulanabilir kurulum ve
doğrulama adımlarını, sınırlamaları ve temizleme yönergelerini ekleyin.
Yalnızca mimari içeren malzemeleri ve tamamlanmamış kod parçacıklarını açıkça etiketleyin.
Dağıtım, işlevsellik ve operasyon testleri olmadan üretime hazır olduğunu iddia etmeyin.

[SSS](../resources/faq.md) · [Çalışma kılavuzu](../resources/study-guide.md) ·
[Sorun bildirin](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->