# Bölüm 7: Sorun Giderme ve Hata Ayıklama

**📚 Kurs**: [Yeni Başlayanlar İçin AZD](../../README.md) | **⏱️ Süre**: 1-1,5 saat | **⭐ Karmaşıklık**: Orta

---

## Genel Bakış

Bu bölüm, Azure Developer CLI ile çalışırken karşılaşılan yaygın sorunları tanılamanıza ve çözmenize yardımcı olur. Dağıtım hatalarından yapay zekâya özgü sorunlara kadar.

> **İnceleme kapsamı:** Bölümdeki komut yönergeleri şu kaynak temel alınarak incelenmiştir: `azd 1.37.2`
> Kasım ayında. Ayrı [Aralık ayı örnek doğrulaması](../../examples/VALIDATION.md)
> kullanır `azd 1.40.2` ve gerçek hizmet hatalarını ve sınırlarını kaydeder.
> Örnek kaynak adlarını ve kimliklerini değiştirin; özel tanılama verilerini asla olduğu gibi yayımlamayın.

## Öğrenme Hedefleri

Bu bölümü tamamlayarak şunları yapabileceksiniz:
- Yaygın AZD dağıtım hatalarını tanılama
- Kimlik doğrulama ve izin sorunlarında hata ayıklama
- Yapay zekâ hizmeti bağlantı sorunlarını çözme
- Sorun gidermek için Azure portalını ve CLI'yi kullanma

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Yaygın Sorunlar](common-issues.md) | Sık karşılaşılan sorunlar | 30 dk |
| 2 | [Hata Ayıklama Kılavuzu](debugging.md) | Adım adım hata ayıklama stratejileri | 45 dk |
| 3 | [Yapay Zekâ Sorunlarını Giderme](ai-troubleshooting.md) | Yapay zekâya özgü sorunlar | 30 dk |

---

## 🚨 Hızlı Çözümler

### Kimlik Doğrulama Sorunları
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Sağlama Hataları
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Kaynak Çakışmaları
Önce mevcut kaynağı ve dağıtım hatalarını inceleyin. Adlandırma çakışmasını çözmek için paylaşılan veya üretim ortamını silmeyin. Bir **yeni, geçici ortam**, için benzersiz bir ad kullanın:

```bash
azd env new different-name
azd up
```

### Kota Aşımı
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Değiştirmek `AZURE_LOCATION` mevcut kaynakları taşımaz ve yeniden dağıtım sırasında konum çakışmalarına neden olabilir.

---

## 📋 Hata Kodu Referansı

| Hata | Neden | Çözüm |
|-------|-------|----------|
| `AuthenticationError` | Oturum açılmamış | `azd auth login` |
| `ResourceNotFound` | Kaynak eksik | Kaynak adlarını denetleyin |
| `QuotaExceeded` | Abonelik sınırları | Kota artışı isteyin |
| `InvalidTemplate` | Bicep söz dizimi hatası | `az bicep build` |
| `Conflict` | Kaynak mevcut | Yeni bir ad kullanın veya silin |
| `Forbidden` | Yetersiz izinler | RBAC rollerini denetleyin |

---

## 🔄 Sıfırlama ve Kurtarma

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Tam sıfırlama verileri siler ve uç noktaları değiştirebilir. Önce yedek alın ve etkileşimli silme istemlerini inceleyin. `--force --purge` yalnızca geri alınamaz silme işleminin amaçlandığı, geçici ortamlar için uygundur.

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 6: Dağıtım Öncesi](../chapter-06-pre-deployment/README.md) |
| **Sonraki** | [Bölüm 8: Üretim](../chapter-08-production/README.md) |

---

## 📖 İlgili Kaynaklar

- [Dağıtım Öncesi Denetimler](../chapter-06-pre-deployment/preflight-checks.md)
- [Yapılandırma Kılavuzu](../chapter-03-configuration/configuration.md)
- [AZD GitHub Sorunları](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->