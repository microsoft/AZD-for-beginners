# Bölüm 8: Üretim ve Kurumsal Kalıplar

**📚 Kurs**: [AZD'ye Yeni Başlayanlar İçin](../../README.md) | **⏱️ Süre**: 2-3 saat | **⭐ Karmaşıklık**: İleri düzey

---

## Genel Bakış

Bu bölümde, üretim ortamındaki yapay zekâ iş yükleri için kurumsal kullanıma hazır dağıtım kalıpları, güvenliğin güçlendirilmesi, izleme ve maliyet optimizasyonu ele alınmaktadır.

Bu, mimari bir başvuru kaynağıdır; dağıtıma hazır eksiksiz bir üretim şablonu değildir. Örneklerde, kendi uygulamanızda sağlamanız ve test etmeniz gereken entegrasyon ayrıntıları yer almaz; kontrol listesini okumak üretime hazır olduğunuzu belgelemez.

> **Foundry GA güncellemesi (2026-11-09):** Kullanın `azd >= 1.37.0` ve genel kullanıma sunulan `microsoft.foundry` Foundry iş akışı için 1.0 paketini; değerlendirmeler ayrı olarak yüklenir. Şunlara bakın: [sürüm kapsamı ve geçiş](production-ai-practices.md#recent-release-changes-and-fixes) ve [kimlik doğrulamalı işlem hattı örneği](production-ai-practices.md#cicd-pipeline-configuration). Bu, bir dokümantasyon incelemesidir; canlı dağıtım doğrulaması veya isteğe bağlı önizleme özelliklerinin tümünün genel kullanıma sunulduğuna dair bir beyan değildir.

> **Örnek kanıtlar (2026-12-10):** Belirli canlı uygulama kontrolleri ve devam eden eksiklikler için [azd 1.40.2 doğrulama kaydına](../../examples/VALIDATION.md)
> bakın. Bu kontroller
> buradaki kalıpların üretime hazır olduğunu, dayanıklılığını veya dağıtıldığını kanıtlamaz.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda:
- Çok bölgeli, dayanıklı uygulamalar dağıtın
- Kurumsal güvenlik kalıplarını uygulayın
- Kapsamlı izlemeyi yapılandırın
- Ölçeği büyütürken maliyetleri optimize edin
- CI/AZD ile CD işlem hatlarını kurun

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Üretim Yapay Zekâsı Uygulamaları](production-ai-practices.md) | Kurumsal dağıtım kalıpları | 90 dk |

---

## 🚀 Üretim Kontrol Listesi

- [ ] Dayanıklılık için çok bölgeli dağıtım
- [ ] Kimlik doğrulama için yönetilen kimlik (anahtar gerekmez)
- [ ] İzleme için Application Insights
- [ ] Maliyet bütçeleri ve uyarıları yapılandırıldı
- [ ] Güvenlik taraması etkinleştirildi
- [ ] CI/CD işlem hattı tümleştirmesi
- [ ] Olağanüstü durum kurtarma planı

---

## 🏗️ Mimari Kalıplar

### Kalıp 1: Mikro hizmetlerde yapay zekâ

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Kalıp 2: Olay odaklı yapay zekâ

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Güvenlik İçin En İyi Uygulamalar

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Maliyet Optimizasyonu

| Strateji | Temel Kısıt |
|----------|---------|
| Sıfıra ölçeklendirme (Container Apps) | Uygun bir tetikleyici gerektirir; diğer hizmetler maliyet oluşturmaya devam eder |
| Geliştirme ortamında tüketim katmanlarını kullanın | Seçilen hizmetlerin fiyatlarını ve iş yükünü karşılaştırın |
| Zamanlanmış ölçeklendirme | Desteklenen altyapı üzerinden ölçeklendirin/otomasyon |
| Rezervasyonlar/sağlanan kapasite | Yalnızca desteklendiğinde; taahhütler atıl kapasite maliyetlerini artırabilir |

Şunu kullanın: [eksiksiz bütçe kaynak kalıbı](production-ai-practices.md#2-cost-monitoring-and-budgets) geçerli bir başlangıç tarihi, faturalama kapsamı, alıcılar ve izinlerle. Bütçe uyarılar gönderir; harcamaları sınırlamaz. Tasarruf, ölçülen kullanıma bağlıdır ve belirli yüzdeler garanti edilmez.

---

## 📊 İzleme Kurulumu

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 7: Sorun Giderme](../chapter-07-troubleshooting/README.md) |
| **Kurs Tamamlandı** | [Kurs Ana Sayfası](../../README.md) |

---

## 📖 İlgili Kaynaklar

- [Yapay Zekâ Aracıları Kılavuzu](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Çoklu Aracı Çözümleri](../chapter-05-multi-agent/README.md)
- [Mikro hizmetler Örneği](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->