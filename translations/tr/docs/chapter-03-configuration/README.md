# Bölüm 3: Yapılandırma ve Kimlik Doğrulama

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱Süre**: Entegrasyon alıştırmaları dâhil 90-150 dakika | **⭐ Karmaşıklık**: Orta düzey

---

## Genel Bakış

Bu bölümde Azure Developer CLI dağıtımları için ortam yapılandırması, kimlik doğrulama yöntemleri ve güvenlik en iyi uygulamaları ele alınmaktadır.

> **İnceleme kapsamı:** Bölümdeki komutlar şu kaynakla karşılaştırılarak gözden geçirildi `azd 1.37.2` Kasım ayında.
> Ayrı [Aralık örnek doğrulaması](../../examples/VALIDATION.md) şunları kullanır
> `azd 1.40.2` ve her ders parçasını değil, seçilmiş canlı Azure denetimlerini içerir.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda:
- AZD yapılandırma hiyerarşisinde ustalaşacaksınız
- Birden fazla ortamı yöneteceksiniz (dev, staging, prod)
- Yönetilen kimliklerle güvenli kimlik doğrulama uygulayacaksınız
- Ortama özgü ayarları yapılandıracaksınız

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Yapılandırma Kılavuzu](configuration.md) | Ortam kurulumu ve yönetimi | 30 dk |
| 2 | [Kimlik Doğrulama ve Güvenlik](authsecurity.md) | Yönetilen kimlik ve RBAC yöntemleri | 30 dk |

---

## 🚀 Hızlı Başlangıç

Zaten başlatılmış bir **azd uygulamasının**, kök dizininden çalıştırın; kurs deposundan değil. Bu adlar zaten kullanılıyorsa kullanılmayan ortam adlarını seçin.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` temsili niteliktedir: yalnızca şablonunuz açıkça kullanıyorsa altyapıyı etkiler. Normal `azd env set` değerler yerel olarak düz metin biçiminde kaydedilir; güvenli bir gizli bilgi deposu değildir.

---

## 🔧 Yapılandırma Hiyerarşisi

Üç farklı yapılandırma alanını birbirinden ayrı tutun: genel tercihler (`azd config`), proje yapısı (`azure.yaml`)ve ortama özgü değerler (`azd env`). Bayraklar yalnızca gerçekten destekledikleri ayarları geçersiz kılar; rastgele ortam değişkenlerini `azure.yaml` ya da Bicep'e uygulayan evrensel bir katman yoktur.

---

## 🔐 Güvenlik En İyi Uygulamaları

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 2: Yapay Zekâ ile Geliştirme](../chapter-02-ai-development/README.md) |
| **Sonraki** | [Bölüm 4: Altyapı](../chapter-04-infrastructure/README.md) |

---

## 📖 İlgili Kaynaklar

- [Dağıtım Öncesi Denetimler](../chapter-06-pre-deployment/README.md)
- [Sorun Giderme](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->