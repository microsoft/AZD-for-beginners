# Örnekler — İngilizce Kaynak ve Azure Örnekleri

Bunlar üretim için onaylanmış uygulamalar değil, öğrenme örnekleridir. Komutları
çalıştırmadan önce her örneğin ön koşullarını, sınırlamalarını, maliyetlerini ve temizleme
talimatlarını okuyun. Azure kullanılabilirliğini ve kotalarını aboneliğinizde kontrol edin.

- [Kurs ana sayfası](../README.md)
- [Kurulum](../docs/chapter-01-foundation/installation.md)
- [Sorun giderme](../docs/chapter-07-troubleshooting/common-issues.md)

## Yerel olarak gerçekte neler var?

Burada **dört uygulama örneği** ve **bir altyapı taslağı**:

| Örnek | Yerel uygulama | Öğrenme odağı | Düzey |
|---|---|---|---|
| [Basit Flask API'si](../../../examples/container-app/simple-flask-api) | Flask CRUD API'si, Dockerfile, Bicep, `azure.yaml` | Kapsayıcı dağıtımı, yoklamalar, günlükler | Başlangıç |
| [İki hizmetli mikro hizmetler](../../../examples/container-app/microservices) | Node.js ağ geçidi ve salt okunur Python ürün hizmeti, Dockerfile'lar, Bicep, `azure.yaml` | Dahili HTTPS iletişimi, bağımsız ölçeklendirme | Orta |
| [Veritabanı uygulaması](../../../examples/database-app) | Flask okuma API'si, Azure SQL, App Service, Bicep, `azure.yaml` | SQL bağlantısı, başlatma, günlükler | Orta |
| [Azure OpenAI sohbeti](../../../examples/azure-openai-chat) | Yerel Python CLI, Azure OpenAI ve Key Vault Bicep'i; yalnızca altyapı `azure.yaml` | Model sağlama, sohbet geçmişi, belirteç tahminleri | Orta |
| [Perakende altyapısı](../../../examples/retail-multiagent-arm-template) | ARM şablonu, parametreler, Bash dağıtım betiği; **yalnızca hello-world kapsayıcıları** | Gelecekteki çok aracılı bir uygulama için altyapı | İleri |

Bu [perakende senaryosu](retail-scenario.md) bir **mimari taslağıdır**, ;
eksiksiz bir çok aracılı uygulama değildir. Perakende aracısı kodu, sohbet arayüzü, yönlendirici
API'si, arama veri hattı, değerlendirme CLI'si, otomatik yük devretme veya üretim
sağlamlaştırması içermez. Bunlar ayrı olarak tasarlanmalı, oluşturulmalı ve test edilmelidir.

Bu [mikro hizmetlere genel bakış](microservices/README.md) çalıştırılabilir
iki hizmetli örneğe işaret eder; başka bir dağıtım dizini değildir.

## Önerilen öğrenme yolu

1. Flask API'sini dağıtın ve doğrulayın: `/health` ve CRUD işlemleri.
2. Veritabanı uygulamasını dağıtın ve önceden eklenmiş beş ürününü doğrulayın.
3. İki hizmetli örneği dağıtın ve ağ geçidinden ürüne yapılan istekleri doğrulayın.
4. Sohbet kaynaklarını sağlayın ve etkileşimli CLI'yi **yerel olarak**.
5. çalıştırın. Çalışan örnekleri tamamladıktan sonra perakende taslağını inceleyin.

Ön koşullar ve doğrulama dahil her uygulama örneği için yaklaşık 30–60 dakika
ayırın. Perakende uygulaması 30 dakikalık bir atölye değil, ayrı bir geliştirme
projesidir. Mimarisini okumak yaklaşık 2–3 saat sürer; uygulama ve üretime hazırlık,
kılavuzda örnek olarak verilen
80–120 geliştirme saatinden çok daha uzun sürebilir.

## Hızlı başlangıç

İlk kapsayıcı örneği için depo kök dizininden:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Beklenen sonuç: HTTP 200 ve şu içeriği barındıran JSON: `"status": "healthy"`.
Yerel kapsayıcı derlemesi için Docker'ın çalışıyor olması gerekir.

Sohbet için [sohbet README'sindeki](azure-openai-chat/README.md)talimatları izleyin:
`azd provision`, API anahtarını Key Vault'tan geçerli kabuğa yükleyin,
`src/requirements.txt`, ardından çalıştırın `python src/chat.py`. Barındırılan bir sohbet hizmeti yoktur.

Perakende için [ARM kılavuzunu](retail-multiagent-arm-template/README.md).
kullanın. Burada `azure.yaml` yoktur ve **da** tarafından dağıtılmaz veya kaldırılmaz `azd up`/`azd down`.

## Maliyetler ve sınırlamalar

- Tüm dağıtımlar ücretlendirilen Azure kaynakları oluşturur. Sıfıra ölçeklendirme yalnızca
  uygulama işlem kaynakları için geçerlidir; kayıt defteri, veritabanı, depolama, arama veya günlük maliyetlerini ortadan kaldırmaz.
- Kesin fiyatlar bölgeye, para birimine, trafiğe, model/SKU'suna ve saklama süresine bağlıdır.
  Dağıtımdan önce [Azure fiyatlandırma hesaplayıcısını](https://azure.microsoft.com/pricing/calculator/)
  kullanın ve Azure Maliyet Yönetimi'nde bir bütçe yapılandırın.
- Flask CRUD verileri bellekte tutulur; varsayılan olarak tek çalışanla ve en fazla bir çoğaltmayla
  sınırlıdır. Yeniden başlatmada veya sıfıra ölçeklendirmede kaybolur. Bu kalıcı depolama değildir.
- Ürün mikro hizmeti yalnızca GET uç noktalarını sunar. Sipariş hizmeti, kullanıcı
  hizmeti, veritabanı, Service Bus, C#, veya Go uygulaması dahil değildir.
- Application Insights kaynakları her uygulamayı otomatik olarak izlemez.
  Gerçekte hangi telemetrinin yayımlandığını her örneğin belgelerine başvurarak öğrenin.
- Örneklerde uygulama kimlik doğrulaması uygulanmamıştır. Üretimden önce kimlik, yetkilendirme,
  kalıcı depolama, ağ denetimleri, testler ve işletim prosedürleri ekleyin.

## Harici Azure Örnekleri — ayrı olarak kopyalayın

Bu bağlantılar, ayrı depolardaki projelere referans verir; **yerel örnekler değildir**.
Kurulum talimatları, uygulama, bağımlılıklar ve maliyetlerden ilgili projelerin bakım sorumluları sorumludur.

| Örnek | Odak |
|---|---|
| [Node.js + MongoDB yapılacaklar listesi](https://github.com/Azure-Samples/todo-nodejs-mongo) | Veritabanı kullanan Node.js uygulaması |
| [C# + SQL yapılacaklar listesi](https://github.com/Azure-Samples/todo-csharp-sql) | C# ve Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C kullanan statik ön uç# Functions ve SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python sunucusuz uygulaması |
| [Container Apps mağaza API'si](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Kapsayıcılı mağaza arka ucu |
| [AI sohbeti hızlı başlangıç](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI sohbet uygulaması |
| [AI aracıları hızlı başlangıç](https://github.com/Azure-Samples/get-started-with-ai-agents) | Aracı uygulaması |
| [Search + OpenAI demosu](https://github.com/Azure-Samples/azure-search-openai-demo) | Arama ve alıntılarla RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Konuşmaya dayalı yapay zekâ örneği |
| [Container Apps'te Java](https://github.com/Azure-Samples/java-on-aca) | Java mikro hizmetleri |

Daha fazla projeyi [AZD şablon galerisinde](https://azure.github.io/awesome-azd/).
keşfedin. Güncel README dosyasını kontrol etmeden harici bir projenin `azd` desteklediğini varsaymayın.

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

Dört AZD örneği için bu komutu **seçili örnek dizininden**:

```bash
azd down
```

çalıştırın. Silme istemini gözden geçirin. Perakende için yalnızca oluşturduğunuz özel kaynak grubunu,
ARM kılavuzundaki talimatları izleyerek silin. Temizleme sonrasında Azure Maliyet Yönetimi'ni kontrol edin;
faturalama verileri daha sonra gelebilir.

## Katkıda bulunma

Her uygulama örneğine kaynak kodu, altyapı, dağıtım yapılandırması, uygulanabilir kurulum ve
doğrulama adımları, sınırlamalar ve temizleme talimatları ekleyin.
Yalnızca mimari içeren materyalleri ve tamamlanmamış kod parçacıklarını açıkça belirtin.
Dağıtım, işlevsellik ve işletim testleri olmadan üretime hazır olduğunu iddia etmeyin.

[SSS](../resources/faq.md) · [Çalışma kılavuzu](../resources/study-guide.md) ·
[Sorun bildirin](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->