# Bölüm 2: Yapay Zekâ Öncelikli Geliştirme

**📚 Kurs**: [Yeni Başlayanlar İçin AZD](../../README.md) | **⏱️ Süre**: Atölye çalışması dâhil 4-5 saat | **⭐ Karmaşıklık**: Orta Düzey

---

## Genel Bakış

Bu bölümde, Azure Developer CLI ve Microsoft Foundry hizmetlerini kullanarak yapay zekâ destekli uygulamaların dağıtımına odaklanacağız. Basit yapay zekâ sohbet uygulamalarından araçlarla çalışan akıllı aracılara kadar.

> **Foundry GA güncellemesi (2026-11-09):** Bu `microsoft.foundry` 1.0 paketi genel kullanıma sunuldu [genel kullanıma sunuldu](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Şunu kullanın: `azd >= 1.37.0`; değerlendirmeler ayrı bir kurulum olarak kalır. Şu [barındırılan aracı adım adım anlatan kılavuz](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) yerel Agent Inspector testlerini ve uzak kod dağıtımını kapsar. Bu, canlı bir dağıtım doğrulaması değil, dokümantasyon incelemesidir; isteğe bağlı önizleme özellikleri kendi durumlarını korur.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda şunları yapabileceksiniz:
- Önceden oluşturulmuş AZD şablonlarını kullanarak yapay zekâ uygulamaları dağıtmak
- Microsoft Foundry'nin AZD ile tümleşmesini anlamak
- GA paketini yüklemek ve kaynak kodunu Foundry'ye dağıtmadan önce barındırılan bir aracıyı yerel olarak test etmek
- Gözden geçirin `azure.yaml`, değerlendirme varlıklarını ve yeni ya da yeniden kullanılan projeler için temizleme işlemlerini
- Araçlarla çalışan yapay zekâ aracılarını yapılandırmak ve özelleştirmek
- RAG (Bilgi Getirimli Üretim) uygulamalarını dağıtmak

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry Tümleştirmesi](microsoft-foundry-integration.md) | GA paketi, barındırılan aracının yerelden buluta iş akışı ve değerlendirmeler | 60 dakika |
| 2 | [Yapay Zekâ Aracıları Kılavuzu](agents.md) | Araçlarla çalışan akıllı aracıları dağıtın | 45 dakika |
| 3 | [Yapay Zekâ Modeli Dağıtımı](ai-model-deployment.md) | Yapay zekâ modellerini dağıtın ve yapılandırın | 30 dakika |
| 4 | [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md) | Uygulamalı: Bir şablonu inceleyin ve dönüştürme planınızı oluşturun | 2-3 saat |

---

## 🚀 Hızlı Başlangıç

Yeni ve boş bir dizinde bir seçenek belirleyin. Sondaki `.` geçerli dizini başlatır; aksi takdirde AZD, kabuğun çalışma dizinini değiştirmeden bir alt dizin oluşturabilir.

Şu **GA barındırılan aracı kod dağıtım yolunu**, kullanmak için [adım adım kılavuzla](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)başlayın. AZD 1.37.0 veya üzeri, güncel uv, Python 3.13 veya üzeri, Foundry izinleri ve model kotası gerekir. Aşağıdaki tam uygulama şablonları bu kılavuzun alternatifi olup ön koşulu değildir.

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
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Atıflı RAG sohbeti | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Araçlarla çalışan yapay zekâ aracısı | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Temel yapay zekâ sohbeti | OpenAI + Container Apps |

---

## 💰 Maliyet Bilinci

Bunlar fiyat teklifi veya üst sınır değil, örnek aralıklardır; model trafiği, Search/işlem SKU'ları, bölge ve isteğe bağlı özellikler bu tutarları aşabilir. Kaynakları oluşturmadan önce seçtiğiniz örneğin güncel fiyatlandırma yönergelerini inceleyin.

| Ortam | Tahmini Aylık Maliyet |
|-------------|----------------------|
| Geliştirme | $80-150 |
| Hazırlık | $150-300 |
| Üretim | $300-3,500+ |

**Temizleme:** Onaylamadan önce `azd down` şunu gözden geçirin: Yeni oluşturulan bir Foundry projesinde kaynak grubunu ve içindeki her şeyi siler. Yeniden kullanılan bir Foundry projesinde proje ve aracı kaynaklarını olduğu gibi bırakır; istenmeyen kaynakları ayrı ayrı kaldırmak için [kılavuzdaki temizleme yönergelerini](microsoft-foundry-integration.md#7-clean-up-deliberately) izleyin.

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 1: Temeller](../chapter-01-foundation/README.md) |
| **Sonraki** | [Bölüm 3: Yapılandırma](../chapter-03-configuration/README.md) |
| **Şuraya atla:** | [Bölüm 8: Üretim Kalıpları](../chapter-08-production/README.md) |

---

## 📖 İlgili Kaynaklar

- [Yapay Zekâ Sorunlarını Giderme](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Üretimde Yapay Zekâ Uygulamaları](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->