# Bölüm 5: Çoklu Aracılı Yapay Zekâ Çözümleri

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱Süre**: 2-3 saat | **⭐ Karmaşıklık**: İleri

---

## Genel Bakış

Bu bölümde ileri düzey çoklu aracı mimarisi kalıpları, aracı düzenleme ve üretim dağıtımları için gereken tasarım çalışmaları ele alınmaktadır.

> **İnceleme kapsamı:** Bölüm komutlarına ilişkin kılavuz, şu kaynakla karşılaştırılarak incelendi: `azd 1.37.2`
> Kasım ayında. Şu [Aralık örnek doğrulaması](../../examples/VALIDATION.md)
> kullanır `azd 1.40.2`; perakende model çağrıları, çalışan bir çoklu aracı uygulamasını doğrulamaz.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda:
- Çoklu aracı mimarisi kalıplarını anlayın
- Koordineli yapay zekâ aracı sistemlerini dağıtın
- Araçtan araca iletişimi uygulayın
- Üretim öncesinde uygulama ve operasyon gereksinimlerini belirleyin

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Çoklu Aracı Temelleri](multi-agent-basics.md) | Uygulamalı: çalışan bir çoklu aracı uygulamasını şu araçla dağıtın: `azd up` | 45 dk |
| 2 | [Koordinasyon Kalıpları](../chapter-06-pre-deployment/coordination-patterns.md) | Aracı düzenleme stratejileri (6. Bölümde devam eder) | 30 dk |
| 3 | [ARM Şablonu Dağıtımı](../../examples/retail-multiagent-arm-template/README.md) | Altyapı iskeleti ve sentetik model kontrolleri; aracı uygulaması yok | Plana bağlı |

> **1. Dersle başlayın.** Bu, bu bölümde tamamen uygulamalı ve dağıtılabilir olan tek derstir. 2. Ders 6. Bölümde yer alır (dağıtım öncesi planlamayla paylaşılır), ve [Retail Multi-Agent Solution](../../examples/retail-scenario.md) bir mimari taslağıdır—tek komutla çalıştırılabilen bir şablon değil, tasarım başvuru kaynağıdır.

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

> **Hangi yaklaşım?** Kullanın `azd init --template` çalışan bir örnekle başlamak için. Şunu kullanın: `azd ai agent init` etkileşimli olarak veya `azd ai agent init --template <path-to-azure.yaml>` güncel bir aracı projesini benimsemek için. Şuraya bakın: [AZD AI CLI başvurusu](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) sürüm gereksinimleri ve değerlendirme geçişi için.

Bu alternatifleri ayrı ve boş klasörlerde çalıştırın. GA Foundry iş akışı şunu gerektirir: `azd >= 1.37.0`; etkileşimli akışı, koordinasyon dersindeki özel Service Bus işlem hattını oluşturmaz. Yerel test, kod dağıtımı ve yeni ya da yeniden kullanılan projelerin temizliği için şu kaynağı izleyin: [barındırılan aracı kılavuzu](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Çoklu Aracı Mimarisi

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Öne Çıkan Çözüm: Retail Multi-Agent

Şu çözüm: [Retail Multi-Agent Solution](../../examples/retail-scenario.md) aşağıdaki mimariyi önerir; bu aracılar, çözümün yer tutucu
kapsayıcıları tarafından uygulanmamıştır:
kapsayıcıları:

- **Müşteri Aracısı**: Kullanıcı etkileşimlerini ve tercihlerini yönetir
- **Envanter Aracısı**: Stok ve sipariş işlemlerini yönetir
- **Orkestratör**: Aracılar arasındaki koordinasyonu sağlar
- **Paylaşılan Bellek**: Aracılar arası bağlam yönetimi

### Kullanılan Hizmetler

| Hizmet | Amaç |
|---------|---------|
| Microsoft Foundry Models | Dil anlama |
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
- [Yapay Zekâ Sorun Giderme](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->