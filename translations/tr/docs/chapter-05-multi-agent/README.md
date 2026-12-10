# Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri

**📚 Kurs**: [Yeni Başlayanlar İçin AZD](../../README.md) | **⏱️ Süre**: 2-3 saat | **⭐ Karmaşıklık**: İleri düzey

---

## Genel Bakış

Bu bölümde ileri düzey çoklu aracı mimari kalıpları, aracı orkestrasyonu ve karmaşık senaryolar için üretime hazır yapay zekâ dağıtımları ele alınmaktadır.

> Komut yönergeleri yayımlanan `azd 1.37.2` başvuruya göre gözden geçirilmiştir. Bulut dağıtımları gerçekleştirilmemiştir.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda:
- Çoklu aracı mimari kalıplarını anlayacaksınız
- Koordineli yapay zekâ aracı sistemlerini dağıtacaksınız
- Araçlar arası iletişimi uygulayacaksınız
- Üretime hazır çoklu aracı çözümleri oluşturacaksınız

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Çoklu Aracı Temelleri](multi-agent-basics.md) | Uygulamalı: çalışan bir çoklu aracı uygulamasını dağıtın `azd up` | 45 dk |
| 2 | [Koordinasyon Kalıpları](../chapter-06-pre-deployment/coordination-patterns.md) | Aracı orkestrasyon stratejileri (6. Bölümde devam ediyor) | 30 dk |
| 3 | [ARM Şablonu Dağıtımı](../../examples/retail-multiagent-arm-template/README.md) | Tek tıklamayla dağıtım örneği | 30 dk |

> **1. Dersle Başlayın.** Bu bölümdeki dağıtılabilir ve tamamen uygulamalı tek derstir. 2. Ders 6. Bölümde yer alır (dağıtım öncesi planlamada ortak olarak ele alınır)ve [Perakende Çoklu Aracı Çözümü](../../examples/retail-scenario.md) bir mimari taslağıdır; tek komutla çalışan bir şablon değil, tasarım başvurusudur.

---

## 🚀 Hızlı Başlangıç

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Hangi yaklaşım?** çalışan bir örnekle başlamak için kullanın. Etkileşimli olarak `azd init --template` kullanın ya da güncel bir aracı projesini benimsemek için `azd ai agent init` kullanın. Sürüm gereksinimleri ve değerlendirme geçişi için `azd ai agent init --template <path-to-azure.yaml>` sayfasına bakın. [AZD AI CLI başvuru kılavuzu](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

Bu alternatifleri ayrı ve boş klasörlerde çalıştırın. GA Foundry iş akışı için `azd >= 1.37.0`gerekir; etkileşimli akışı, koordinasyon dersindeki özel Service Bus işlem hattını oluşturmaz. Yerel test, kod dağıtımı ve yeni ya da yeniden kullanılan projelerin temizlenmesi için [barındırılan aracı adım adım kılavuzunu izleyin](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Çoklu Aracı Mimarisi

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Öne Çıkan Çözüm: Perakende Çoklu Aracı

Bu çözüm [Perakende Çoklu Aracı Çözümü](../../examples/retail-scenario.md) şunları gösterir:

- **Müşteri Aracısı**: Kullanıcı etkileşimlerini ve tercihlerini yönetir
- **Envanter Aracısı**: Stok ve sipariş işlemlerini yönetir
- **Orkestratör**: Araçlar arasındaki koordinasyonu sağlar
- **Paylaşılan Bellek**: Araçlar arası bağlam yönetimi

### Kullanılan Hizmetler

| Hizmet | Amaç |
|---------|---------|
| Microsoft Foundry Modelleri | Dil anlama |
| Azure AI Search | Ürün kataloğu |
| Cosmos DB | Aracı durumu ve belleği |
| Container Apps | Aracı barındırma |
| Application Insights | İzleme |

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 4: Altyapı](../chapter-04-infrastructure/README.md) |
| **Sonraki** | [Bölüm 6: Dağıtım Öncesi](../chapter-06-pre-deployment/README.md) |

---

## 📖 İlgili Kaynaklar

- [Yapay Zekâ Aracıları Kılavuzu](../chapter-02-ai-development/agents.md)
- [Üretim Yapay Zekâsı Uygulamaları](../chapter-08-production/production-ai-practices.md)
- [Yapay Zekâ Sorunlarını Giderme](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->