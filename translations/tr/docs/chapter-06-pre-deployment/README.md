# Bölüm 6: Dağıtım Öncesi Planlama ve Doğrulama

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱Süre**: 2-4 saat okuma; uyarlanmış laboratuvarlar için ek süre | **⭐ Karmaşıklık**: Orta-İleri

---

## Genel Bakış

Bu bölümde, uygulamanızı dağıtmadan önce atmanız gereken temel planlama ve doğrulama adımları ele alınır. Doğru kapasite planlaması, SKU seçimi ve dağıtım öncesi kontrollerle maliyetli hatalardan kaçınmayı öğrenin.

> **İnceleme kapsamı:** Bölümdeki komut yönergeleri, `azd 1.37.2`
> Kasım ayında gözden geçirildi. Ayrı [Aralık ayı örnek doğrulaması](../../examples/VALIDATION.md)
> şunu kullanır: `azd 1.40.2` ve önizlemelerin ve kotanın kapasite rezervasyonu olmadığını gösterir. Daha uzun ders parçaları eksiksiz dağıtım projeleri değildir.
> Daha uzun ders parçaları eksiksiz dağıtım projeleri değildir.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda şunları yapabileceksiniz:
- Dağıtımdan önce dağıtım öncesi kontrolleri çalıştırmak
- Kapasiteyi planlamak ve kaynak gereksinimlerini tahmin etmek
- Maliyetleri optimize etmek için uygun SKU'ları seçmek
- İzleme için Application Insights'ı yapılandırmak
- Çoklu ajan koordinasyon kalıplarını ve bunların dağıtım gereksinimlerini anlamak

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Dağıtım Öncesi Kontroller](preflight-checks.md) | Dağıtımdan önce yapılandırmayı doğrulama | 15 dakika |
| 2 | [Kapasite Planlaması](capacity-planning.md) | Kaynak gereksinimlerini tahmin etme | 20 dakika |
| 3 | [SKU Seçimi](sku-selection.md) | Uygun fiyatlandırma katmanlarını seçme | 15 dakika |
| 4 | [Application Insights](application-insights.md) | İzlemeyi yapılandırma | 20 dakika |
| 5 | [Koordinasyon Kalıpları](coordination-patterns.md) | Gelişmiş çoklu ajan orkestrasyonu tasarımı | 60-75 dakika |

---

## 🚀 Hızlı Başlangıç

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Dağıtım Öncesi Kontrol Listesi

### Öncesinde `azd provision`

- [ ] Bölge kotası doğrulandı
- [ ] SKU'lar uygun şekilde seçildi
- [ ] Maliyet tahmini gözden geçirildi
- [ ] Adlandırma kuralı tutarlı
- [ ] Güvenlik/RBAC yapılandırıldı

### Öncesinde `azd deploy`

- [ ] Ortam değişkenleri ayarlandı
- [ ] Gizli bilgiler Key Vault'ta
- [ ] Bağlantı dizeleri doğrulandı
- [ ] Sağlık denetimleri yapılandırıldı

---

## 💰 SKU Seçim Kılavuzu

| İş yükü | Geliştirme | Üretim |
|----------|-------------|------------|
| Container Apps | Tüketim | Ölçülen yüke bağlı olarak Tüketim veya ayrılmış iş yükü profili |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI modelleri | Desteklenen kullandıkça öde dağıtım türü | Kullandıkça öde veya sağlanan aktarım hızı; model/bölgeye bağlıdır |
| AI Search | Ücretsiz/Sınırlar dahilinde Basic | Dizine, çoğaltmalara ve sorgu yüküne göre boyutlandırılmış Basic veya Standard katmanı |

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 5: Çoklu Ajanlar](../chapter-05-multi-agent/README.md) |
| **Sonraki** | [Bölüm 7: Sorun Giderme](../chapter-07-troubleshooting/README.md) |

---

## 📖 İlgili Kaynaklar

- [Yapılandırma Kılavuzu](../chapter-03-configuration/configuration.md)
- [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md)
- [Yaygın Sorunlar](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->