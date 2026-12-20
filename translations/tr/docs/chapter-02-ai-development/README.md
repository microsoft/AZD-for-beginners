# Bölüm 2: Yapay Zekâ Öncelikli Geliştirme

**📚 Kurs**: [Yeni Başlayanlar İçin AZD](../../README.md) | **⏱️ Süre**: Atölye dâhil 4-5 saat | **⭐ Karmaşıklık**: Orta düzey

---

## Genel Bakış

Bu bölümde Azure Developer CLI ve Microsoft Foundry hizmetlerini kullanarak yapay zekâ destekli uygulamaların dağıtımına odaklanıyoruz. Basit yapay zekâ sohbet uygulamalarından araçlar kullanan akıllı aracılara kadar.

> **Foundry GA güncellemesi (2026-11-09):** Şu `microsoft.foundry` 1.0 paketi artık [genel kullanıma sunulmuştur](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Şunu kullanın `azd >= 1.37.0`; değerlendirmeler ayrı bir kurulum olmaya devam ediyor. [Barındırılan aracı adım adım anlatan kılavuz](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) yerel Agent Inspector testlerini ve uzak kod dağıtımını kapsar. Bu, canlı dağıtım doğrulaması değil, dokümantasyon incelemesidir; isteğe bağlı önizleme özellikleri kendi durumlarını korur.

> **Örnek kanıt (2026-12-10):** Şu [azd 1.40.2 doğrulama kaydı](../../examples/VALIDATION.md)
> parolasız yerel sohbet CLI çıkarımını içerir. Bu, şu öğeleri doğrulamaz:
> barındırılan aracı adım adım anlatan kılavuz, değerlendirmeler veya eksiksiz harici RAG/aracı uygulamaları.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda şunları yapabileceksiniz:
- Önceden oluşturulmuş AZD şablonlarını kullanarak yapay zekâ uygulamalarını dağıtma
- Microsoft Foundry ile AZD arasındaki tümleştirmeyi anlama
- GA paketini yükleme ve kaynak kodunu Foundry'ye dağıtmadan önce barındırılan bir aracıyı yerel olarak test etme
- Şunları inceleme: `azure.yaml`, değerlendirme varlıkları ve yeni ya da yeniden kullanılan projeleri temizleme
- Araçlarla yapay zekâ aracı yapılandırma ve özelleştirme
- RAG ((Getirim Artırımlı Üretim)) uygulamalarını dağıtma

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry Tümleştirmesi](microsoft-foundry-integration.md) | GA paketi, barındırılan aracı için yerelden buluta iş akışı ve değerlendirmeler | 60 dakika |
| 2 | [Yapay Zekâ Aracı Kılavuzu](agents.md) | Araçlar kullanan akıllı aracıları dağıtma | 45 dakika |
| 3 | [Yapay Zekâ Modeli Dağıtımı](ai-model-deployment.md) | Yapay zekâ modellerini dağıtma ve yapılandırma | 30 dakika |
| 4 | [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md) | Uygulamalı: Bir şablonu inceleyin ve dönüştürme planınızı oluşturun | 2-3 saat |

---

## 🚀 Hızlı Başlangıç

Yeni ve boş bir dizinde seçeneklerden birini belirleyin. Sondaki `.` geçerli dizini başlatır; aksi takdirde AZD, kabuğun çalışma dizinini değiştirmeden bir alt dizin oluşturabilir.

GA **barındırılan aracı kod dağıtım yolunu**, kullanmak için [adım adım kılavuzla](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)başlayın. AZD 1.37.0 veya üzeri, güncel uv, Python 3.13 veya üzeri, Foundry izinleri ve model kotası gerekir. Aşağıdaki tam uygulama şablonları bu kılavuzun alternatifi olup ön koşulu değildir.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Öne Çıkan Yapay Zekâ Şablonları

| Şablon | Açıklama | Hizmetler |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Kaynak gösterimli RAG sohbeti | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Araçlar kullanan yapay zekâ aracısı | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Temel yapay zekâ sohbeti | OpenAI + Container Apps |

---

## 💰 Maliyet Bilinci

Bunlar teklif veya üst sınır değil, örnek aralıklardır; model trafiği ve Search/işlem SKU'ları, bölge ve isteğe bağlı özellikler bu aralıkları aşabilir. Kaynak sağlamadan önce seçtiğiniz örneğin güncel fiyatlandırma yönergelerini inceleyin.

| Ortam | Tahmini Aylık Maliyet |
|-------------|----------------------|
| Geliştirme | $80-150 |
| Hazırlık | $150-300 |
| Üretim | $300-3,500+ |

**Temizleme:** Onaylamadan önce `azd down` şunu inceleyin: yeni oluşturulan bir Foundry projesinde bu işlem kaynak grubunu ve içindeki her şeyi siler. Yeniden kullanılan bir Foundry projesinde ise projeyi ve aracı kaynaklarını yerinde bırakır; istenmeyen kaynakları ayrıca kaldırmak için [kılavuzdaki temizleme yönergelerini](microsoft-foundry-integration.md#7-clean-up-deliberately) izleyin.

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 1: Temeller](../chapter-01-foundation/README.md) |
| **Sonraki** | [Bölüm 3: Yapılandırma](../chapter-03-configuration/README.md) |
| **Şuraya atla:** | [Bölüm 8: Üretim Kalıpları](../chapter-08-production/README.md) |

---

## 📖 İlgili Kaynaklar

- [Yapay Zekâ Sorun Giderme](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Üretimde Yapay Zekâ Uygulamaları](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->