# 2&#46; Bir Şablonu Doğrulama

> Kaynak yönergeleri, 4 Kasım 2026 tarihinde AZD 1&#46;37&#46;2 ve güncel örnekle karşılaştırılarak incelendi&#46; Ekran görüntüleri açıklama amaçlıdır; portalda gezinme, şablon varsayılanları ve hizmet kullanılabilirliği değişebilir&#46; Bu incelemede canlı bir Azure dağıtımı gerçekleştirilmedi&#46;

> [!TIP]
> **Bu modülün sonunda şunları yapabileceksiniz:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1&#46; Ön koşulları denetleyin

Azure [Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) uygulama dağıtımını şablonun yapılandırmasını, altyapısını ve kodunu kullanarak yönetir&#46; Yüklü sürümünüzü denetleyin&#58;

```bash
azd version
```

Gerekirse [geçerli yükleme/güncelleştirme yönergelerini](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) kullanın&#46; İncelenen örnek AZD sürümünü belirtir&#58; `>=1.14.0`, ancak desteklenen güncel bir sürüm kullanmanız önerilir&#46; İsteğe bağlı yapay zekâ uzantılarının ayrı sürüm gereksinimleri vardır; bu örneğin olağan `azd up` iş akışı agents uzantısını gerektirmez&#46;

Kaynak sağlamadan önce örneğin [Azure hesabı kurulumunu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) ve [dağıtım kılavuzunu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md)okuyun&#46; Aboneliğinizi, izinlerinizi, model kullanılabilirliğini, bölgesel kotayı ve beklenen ücretleri doğrulayın&#46; Ücretsiz Azure hesabı, gerekli her hizmete erişimi veya her hizmetin ücretsiz kullanımını garanti etmez&#46;

## 2&#46; Seçilen örneği açın

1&#46; Modülde başlattığınız [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) deposunu kullanın&#46; Başlatmadıysanız şu alternatiflerden birini seçin&#58;

- Örnek için bir [Codespace açın](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Örneği kopyalayın ve yerel/dev&#45;container kurulum yönergelerini izleyin&#46;
- Bir **boş dizinde**, şunu çalıştırın&#58;

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Mevcut bir projenin üzerine ikinci bir şablon başlatmayın&#46; Sonraki komutları, kurs deposunun kökünden değil, `azure.yaml`içeren örnek kök dizininden çalıştırın&#46;

Örnek, Container Apps üzerinde arka ucunda bir aracı bulunan sohbet uygulaması barındırır ve destekleyici Foundry kaynaklarını sağlar&#46; Eski bir ekran görüntüsünü kaynakların kesin envanteri olarak kabul etmek yerine güncel mimariyi ve isteğe bağlı hizmetleri inceleyin&#46;

![Açıklama amaçlı mimari](../../../../../translated_images/tr/architecture.8cec470ec15c65c7.webp)

## 3&#46; Bilinçli biçimde dağıtın

```bash
azd auth login
azd up
```

İstemleri inceleyin&#58;

1. Benzersiz bir AZD ortam adı seçin&#46;
2. İlk sunulan aboneliği seçmek yerine kullanmayı amaçladığınız aboneliği seçin&#46;
3. Gerekli modelin desteklendiği bir bölge/sürümü/SKU&#39;su ve kotanızla uyumlu bir bölge seçin&#46;
4. Sağlama, dağıtım ve dağıtım sonrası kanca çıktısını okuyun&#46;

İncelenen varsayılanlarda `gpt-5-mini`, sürüm `2025-08-07`ve `GlobalStandard`bulunur&#46; Başlattığınız şablonu ve [desteklenen model/bölge eşleşmelerini](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support)denetleyin&#46; Her koşulda çalışacağı garanti edilen bir bölge yoktur&#46;

Dağıtım süresi değişebilir&#46; Sağlama başarısız olursa hatayı saklayın ve yeniden denemeden önce nedenini giderin&#46; Genel bir sorun giderme adımı olarak dağıtımı silmeyin veya kaynakları kalıcı olarak temizlemeyin&#46;

## 4&#46; Uygulamayı doğrulayın

```bash
azd show
```

Şunun uç noktasını açın&#58; `api_and_frontend`ya da dağıtımın kaynak grubundaki Container App&#39;i [Azure portalında](https://portal.azure.com/)bulun&#46; Oturum açma gerekiyorsa örneğin erişim/kimlik doğrulama yönergelerini izleyin; hızlı bir testi geçmek için kimlik doğrulamayı devre dışı bırakmayın&#46;

![Açıklama amaçlı uygulama ekranı](../../../../../translated_images/tr/03-test-application.471910da12c3038e.webp)

Birkaç [örnek soru](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Genel bir bilgi sorusu&#46;
- Yanıtı örneğe yüklenen belgelerde bulunması gereken bir soru&#46;
- Bu belgelerden yanıtlanamayacak bir soru&#46;

Arayüzün yüklendiğini, API&#39;nin yanıt verdiğini, bilgi getirme işleminin beklenen verileri kullandığını, alıntıların kaynak içeriğiyle eşleştiğini ve yanıtlanamayan soruların uygun şekilde ele alındığını doğrulayın&#46; Başarılı bir `azd up` ileti tek başına bu sonuçları kanıtlamaz&#46;

## 5&#46; Dağıtılan aracıyı inceleyin

Projenizi [Foundry portalında](https://ai.azure.com/)açın&#46; İncelenen portal akışında **Build&#39;i**, ve ardından **Agents&#39;ı**, seçin ve örneğin oluşturduğu aracıyı bulun&#46; Gezinme etiketleri değişebilir&#46;

Şunları kaydedin&#58;

- Aracının adı ve sürümü&#46;
- Yapılandırılmış model dağıtımı&#46;
- Gerçek yönergeler ve etkinleştirilmiş araçlar&#46;
- Hangi dosyaların veya arama dizininin bağlı olduğu ve kurulumun başarıyla tamamlanıp tamamlanmadığı&#46;

İncelenen örnek, değerlendirme testleri için `agent_name:agent_version` biçiminde bir aracı tanımlayıcısı kullanır&#46; Eski bir ekran görüntüsündeki klasik aracı/iş parçacığı tanımlayıcısını daha yeni bir API iş akışına kopyalamayın&#46;

Yüklenen belgeleri, başlattığınız sürümdeki `src/files/` ile karşılaştırın&#46; Önceki ekran görüntülerinde 32 dosya vardı; bu sayı güncel varsayılan olarak garanti edilmez&#46; Örnek müşterilerle ilgili her yanıtın/ürünlerini gerçek sentetik kaynak verilerine göre doğrulayın ve bu alıştırma için gerçek müşteri verilerini yüklemeyin&#46;

## 6&#46; Oyun alanıyla karşılaştırın

Foundry&#39;de seçilen aracının oyun alanını açın ve aynı bilgi getirme sorusunu sorun&#46; Yapılandırılan aracı sürümünü, araçları, alıntıları ve yanıt kalitesini dağıtılan uygulamayla karşılaştırın&#46;

Yanıtlar olasılıksaldır; ölçüt, kelimesi kelimesine eşleşme değildir&#46; Sonuçlar önemli ölçüde farklıysa uygulamanın ve oyun alanının aynı projeyi, aracı/sürümünü ve bilgi kaynağını hedeflediğini denetleyin&#46;

## 7&#46; Gözlemlenebilirlik ön koşullarını denetleyin

Örnekle ilgili [gözlemlenebilirlik kılavuzu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) izleme, değerlendirme ve kırmızı takım testlerinin kurulumunda başvurulacak temel kaynaktır&#46;

İncelenen altyapı varsayılanlarında Application Insights etkindir, ancak **istemci izleme devre dışıdır** (`ENABLE_AZURE_MONITOR_TRACING=false`)&#46; Bir izleme kaynağı oluşturmak, uygulamanın izleri dışarı aktardığını kanıtlamaz&#46; Modül 5&#39;te izlemeyi etkinleştirme ve test isteği oluşturma ele alınır&#46;

Başlangıç/API hatalarını araştırmak için Container App&#39;in uygulama günlüklerini kullanın&#46; Foundry&#39;de aracının kullanılabilir izleme ve gözlemleme görünümlerini inceleyin&#46; Değerlendirme girdileri için ilgili yapılandırma, desteklenen değerlendiriciler,/bölge ve gerçek istekler gerekir; bunların her çalıştırmada otomatik olarak görünmesi garanti edilmez&#46;

Gizlilik, saklama, erişim ve maskeleme gereksinimleri incelenene kadar istem/ve yanıt içeriğinin yakalanmasını devre dışı bırakın&#46;

## 8&#46; Ortam değerlerini anlayın

AZD, seçilen ortamı `.azure/<environment-name>/`altında saklar&#46; Kalıcı girdiler ve dağıtım çıktıları şu komutla okunabilir&#58;

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` tüm değerleri listeler; bu değerlere hassas yapılandırmalar da dahil olabilir&#46; Bu çıktıyı herkese açık sorun kayıtlarına veya günlüklere yapıştırmayın&#46;

AZD, komutlarını/kancaları çalıştırırken seçilen ortamı kullanır; işlem ortamı değişkenleri de komutları ve şablonları etkileyebilir&#46; Ancak bu, değerleri üst kabuğunuza veya bağımsız olarak başlatılan tüm Python işlemlerine **aktarmaz&#46;** Örneğin yerel geliştirme için [yönergelerini izleyin&#46;](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Şablon varsayılanları `infra/main.parameters.json` içinde uygulanabilir ve açık yerel değerler olarak görünmeyebilir&#46; Rastgele bir değişken ayarlamak, şablon bu değişkeni kullanmadığı sürece altyapıyı değiştirmez&#46;

Örneğin, incelenen model varsayılanlarını açıkça seçmek için&#58;

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Önce uyumluluğu, kapasiteyi, kullanılabilirliği ve planlanan değişiklikleri inceleyin&#46; Altyapı güncelleştirmeleri için sağlama gerekir; `azd deploy` tek başına yeterli değildir&#46; Desteklenen model değişiklikleri için genellikle uygulamanın tamamını kaldırmak gerekmez&#46;

`azd env refresh` erişilebilir bir ortamın dağıtım çıktılarını alır; tüm özel girdileri yeniden oluşturmaz, gizli bilgileri eşitlemez veya yapılandırma yönetiminin yerini almaz&#46;

## 9&#46; Başlangıç durumunuzu kaydedin

- [ ] Doğru ortam, abonelik, bölge ve model doğrulandı&#46;
- [ ] Sağlama, dağıtım ve gerekli kurulum kancaları, çözümlenmemiş hata olmadan tamamlandı&#46;
- [ ] Uygulamaya erişim, sohbet, bilgi getirme ve alıntılar denetlendi&#46;
- [ ] Aracının/sürümü ve bilgi kaynağı belirlendi&#46;
- [ ] Gözlemlenebilirlik ön koşulları ve kalan engeller belgelendi&#46;

Şuradan devam edin&#58; [Bir Şablonu Tersine Mühendislikle İnceleme](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->