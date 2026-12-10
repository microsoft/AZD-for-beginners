# 5. Şablonu özelleştirme

[!TIP]
> **BU MODÜLÜN SONUNDA ŞUNLARI YAPABİLECEKSİNİZ:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Bir başlangıç noktası belirleme

Önceki modüllerde başlattığınız [AI Agents ile çalışmaya başlama](https://github.com/Azure-Samples/get-started-with-ai-agents) deposunu kullanın. Herhangi bir değişiklik yapmadan önce şablon revizyonunu, AZD sürümünü, seçili ortamı, model dağıtımını ve çalışan örnek soruları kaydedin.

Örnek, bir aracıyla desteklenen sohbet uygulaması uygular. Yalnızca ortam değişkenlerini ayarlayarak veya ek yönerge dosyaları kaydederek **bir** iki aracılı perakende sistemine dönüşmez. Ek aracılar, araç işleyicileri, yönlendirme, yetkilendirme ve veri erişimi uygulama kodu gerektirir.

Şu anda dağıtılmış aracının yönergelerini ve araçlarını Foundry'de inceleyin. Olgusal bir soru, bilgi getirme gerektiren bir soru ve örnek verilerin yanıtlayamayacağı bir soru deneyin. Akıcı bir yanıtın doğru olduğunu varsaymak yerine alıntıları gerçek kaynak belgelerle karşılaştırarak doğrulayın.

## 5.2 Bilgi getirmeyi özelleştirme

Şablon, dosya tabanlı bilgi getirmeyi ve isteğe bağlı Azure AI Search tümleştirmesini destekler. Dizin oluşturma ve araç yapılandırması için [güncel AI Search kılavuzunu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) izleyin.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Hizmeti etkinleştirmek, bilgi getirme sürecinin yalnızca bir parçasıdır. Kendi verilerinizi yüklemeden önce:

1. Belgeleri kullanma izniniz olduğunu doğrulayın ve hassas bilgileri kaldırın.
2. Bölgenizde desteklenen bir katıştırma modeli seçin ve uyumlu sürümünü, dağıtım türünü ve vektör boyutlarını ayarlayın.
3. Oluşturun ve/dizini örnekte belgelenen süreci kullanarak doldurun.
4. Aracının bilgi getirme aracını bu dizini kullanacak şekilde yapılandırın.
5. Bilgi getirmeyi, alıntıları, yetkilendirmeyi ve ilgili bir belge bulunmadığında gerçekleşen davranışı test edin.

Boyutları kontrol etmeden ve gerekirse vektörleri yeniden oluşturup `text-embedding-3-small` yeniden dizinlemeden/farklı bir katıştırma modeline geçmeyin. Şu tür bir ad `retail-products` uygulanmış bir katalog veya erişim denetimi ilkesi değildir.

## 5.3 İzleme ve takip

Örneğin [gözlemlenebilirlik kılavuzunu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring)izleyin. Gerekli Application Insights kaynağının ve bağlantısının zaten mevcut olduğundan emin olun; altyapı ayarlarını değiştiriyorsanız `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Bir test isteği gönderin, ardından Container App'in uygulama günlüklerini ve Foundry'deki aracının izleme görünümünü inceleyin. Gecikmeyi, araç çağrılarını, hataları ve istek ile iz arasındaki ilişkiyi kontrol edin. Dağıtımın başarılı olmasına bakarak telemetri bağlantısının kurulduğunu varsaymayın.

Açık rıza, maskeleme, saklama ve erişim denetimlerini özellikle incelemediyseniz `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` devre dışı bırakın. Sıradan uygulama günlükleri zararsız görünse bile izler hassas araç bağımsız değişkenleri veya belge içeriği içerebilir.

## 5.4 Aracı değerlendirmesi

Örneğin değerlendirme giriş noktası artık [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)değil, bir `evals/` dizindir. Örnek kök dizininden, belgelenen gereksinimleri karşılayan bir Python ortamı kullanın:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Çalıştırmadan önce [değerlendirme ön koşullarını](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)tamamlayın. Testler yapılandırmayı seçili `.azure/<environment>/.env`ortamdan yükler; amaçlanan ortamın seçili olduğunu doğrulayın. Önemli girdiler şunlardır:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, geçerli örneğin gerektirdiği biçimde (incelenen sürüm `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`yargıç modeli dağıtımı olarak kullanılan

Değerlendirici seçimini, eşikleri, gerekli rolleri ve model maliyetlerini anlamak için testleri inceleyin. Çalıştırmanın tamamlanması, kalite eşiğinin otomatik olarak geçildiği anlamına gelmez; puanları, başarısız/ve hatayla sonuçlanan durumları ve bağlantılı Foundry sonuçlarını inceleyin.

### Ayrı AZD Evaluations uzantısı

Yukarıdaki Python testi, **örneğe özgü bir iş akışıdır**. İsteğe bağlı `azure.ai.evaluations` uzantısı, kendine ait `evals/azure.eval.yaml` yapılandırması olan farklı bir iş akışıdır. Ayrı olarak yüklenir ve genel kullanıma sunulan `microsoft.foundry` 1.0 paketine dahil değildir:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Uzantının eksiksiz kurulum bilgileri için [değerlendirme iş akışlarına ve geçişe](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)bakın. Agents extension beta.22'den itibaren kaldırılan `azd ai agent eval` komutlarını kullanmayın. Evaluations uzantısını yüklemek, örneğin Python testlerini dönüştürmez veya otomatik olarak bir değerlendirme yapılandırması oluşturmaz.

Ayrı bir **GA tarafından barındırılan aracı alıştırması**, için bu atölyenin örneğinin dışında boş bir klasör kullanın ve [Foundry yerelden buluta kılavuzunu](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)izleyin. Bu kılavuz AZD 1.37.0+, `microsoft.foundry` paketini, Python 3.13+ ve güncel uv'yi kullanır. Şunları inceleyeceksiniz: `azure.yaml`, Agent Inspector ile yerel olarak test edecek, uzak bir Foundry derlemesi için kaynak kodunu dağıtacak ve/yapılandırmadan önce bir veri kümesi ile değerlendirme ölçütlerini oluşturup inceleyeceksiniz `azd ai eval init --name quality`. Bu örneğin testlerini bununla değiştirmeyin ve paketi yüklemenin barındırma modelini değiştirdiğini varsaymayın.

## 5.5 Yapay zekâ için kırmızı takım testleri ve sürekli değerlendirme

Geçerli örnek şunları sağlar: [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Çalıştırmadan önce ön koşullarını tamamlayın ve hedefi ve maliyetleri inceleyin:

```bash
pytest tests/test_red_teaming.py -s
```

Yetkili bir test dağıtımı ve sentetik veriler kullanın. Oluşturulan saldırıları ve sonuçları inceleyin; bu tarama, bir uygulamanın güvenli veya uyumlu olduğunu kanıtlamaz.

Ayrıca [gözlemlenebilirlik kılavuzu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) kapsayıcı başlangıcında yapılandırılan sürekli değerlendirmeyi de açıklar. Bu, oluşturulmuş test trafiğini değil gerçek kullanıcı etkileşimlerini değerlendirir ve değerlendirici desteği bölgeye göre değişir. Etkileşim yoksa değerlendirme girdisi de olmaz. Her dağıtımın aynı varsayılan ayarlara sahip olduğunu varsaymak yerine yüklenen örnek sürümünü ve değerlendirici yapılandırmasını doğrulayın.

Kimlik doğrulama, değerlendirmeden ayrıdır. Örnekte belgelenen kimlik ve/erişim kurulum adımlarını izleyin. Herkese açık bir uç noktayı korumak için güvenilebilecek, belgelenmiş bir “temel kimlik doğrulama yedeği” yoktur.

## 5.6 Tasarım alıştırması: perakende özelleştirmesi

> [!WARNING]
> **Tasarım alıştırmasıdır; tamamlanmış bir dağıtım değildir**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Şunları ele alan kısa bir plan yazın:

| Alan | Karar ve toplanacak kanıtlar |
|------|----------------------------------|
| Aracı sorumlulukları | Tek bir aracıyla başlayın veya Ayrı Shopper ve Loyalty aracılarını ve yönlendirme mantığını gerekçelendirin |
| Veriler | Sentetik bir katalog tanımlayın/ödül veri kümesi ve güncellemelerin sorumluluğunu belirleyin |
| Araçlar | Önce salt okunur işleyicileri uygulayın; yazma işlemleri için yetkilendirme ve doğrulamayı belirtin |
| Modeller | Kullanılabilir model/sürümünü seçin/SKU birleşimlerini ve kotayı doğrulayın; kullanılmayacak modelleri sağlamaktan kaçının |
| Bilgi getirme | Dizin oluşturmayı, katıştırma boyutlarını, alıntıları ve belge düzeyinde erişim denetimlerini tanımlayın |
| Değerlendirme | Açık eşiklerle beklenen yanıt, desteklenmeyen soru, araç kullanımı ve güvenlik senaryoları ekleyin |
| Operasyonlar | Telemetriyi, gecikme/ve hata bütçelerini, maliyet sınırlarını ve temizleme sorumluluğunu tanımlayın |

Kaydetmek `custom-agents/shopper-agent-instructions.md` örneğin bunu yüklemesini sağlamaz. Şunu oluşturan uygulama kodunu bulun:/aracıyı günceller; incelediğiniz yönergeleri oraya bağlayın ve test etmeden önce ortaya çıkan aracı sürümünü doğrulayın. Yönergeler, uygulamadığınız verilere veya araçlara erişim izni veremez.

Her seferinde tek bir değişiklik uygulayın, etkilenen bileşenleri yeniden dağıtın ve başlangıç sorularınızı ve değerlendirmelerinizi yeniden çalıştırın. Karşılaştırma için çalışan bir revizyonu saklayın. Mimari fikir edinmek için [perakende taslağına](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)bakın; bu da eksiksiz bir perakende uygulaması değildir.

> [!NOTE]
> **BU LABORATUVARIN SONUNDA ŞUNLARA SAHİP OLMANIZ GEREKİR**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Şuraya devam edin: [Altyapıyı kaldırma](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->