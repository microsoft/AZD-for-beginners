# Bölüm 1: Temeller ve Hızlı Başlangıç

**📚 Kurs**: [Yeni Başlayanlar İçin AZD](../../README.md) | **⏱️ Süre**: İlk dağıtım dâhil 75-120 dakika; ek alıştırmalar daha uzun sürer | **⭐ Zorluk**: Başlangıç

---

## Genel Bakış

Bu bölüm, Azure Developer CLI (azd) temellerini tanıtır. Temel kavramları öğrenecek, araçları kuracak ve ilk uygulamanızı Azure'a dağıtacaksınız.

> **İnceleme kapsamı:** Bölüm komutları, `azd 1.37.2` sürümüne göre Kasım ayında gözden geçirildi.
> Ayrı [Aralık örnek doğrulaması](../../examples/VALIDATION.md) şunu kullanır:
> `azd 1.40.2` ve her ders parçasını değil, seçilmiş canlı Azure kontrollerini içerir.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda şunları yapabileceksiniz:
- Azure Developer CLI'ın ne olduğunu ve Azure CLI'dan farkını anlamak
- AZD'yi platformunuza yüklemek ve yapılandırmak
- Azure'a ilk uygulamanızı dağıtmak için `azd up`
- Kaynakları temizlemek için `azd down`

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [AZD'nin Temelleri](azd-basics.md) | Temel kavramlar, terminoloji ve proje yapısı | 15 dk |
| 2 | [Kurulum ve Yapılandırma](installation.md) | Platforma özel kurulum kılavuzları | 10 dk |
| 3 | [İlk Projeniz](first-project.md) | Uygulamalı: Azure'a bir web uygulaması dağıtma | 20 dk |
| 4 | [Kendi Uygulamanızı Getirin](bring-your-own-app.md) | azd'yi mevcut bir projenize ekleyin | 15 dk |
| 5 | [Dev Container'lar ve Codespaces](dev-containers.md) | Dev Container'larla tekrarlanabilir azd ortamları | 15 dk |

---

## ✅ Buradan Başlayın: Kurulumunuzu Doğrulayın

Başlamadan önce, yerel makinenizin Bölüm 1 şablonunu kullanmaya hazır olduğunu doğrulayın:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Komut dosyası eksik araçlar bildirirse önce bunları yükleyin, ardından bölüme devam edin.

---

## 🚀 Hızlı Başlangıç

Docker çalışırken, depodaki kök dizinden bu Bash komutlarını çalıştırın. Bakımı sürdürülen yerel Flask örneğini kullanın;
eski todo şablivları arşivlenmiştir.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Beklenen sağlık yanıtı: HTTP 200 ve `"status": "healthy"`. CRUD kontrolleri için şu kılavuzu izleyin:
[örnek kılavuzu](../../../../examples/container-app/simple-flask-api) CRUD kontrolleri için.
Azure'da kaynakların kaldırıldığını doğrulayın; varsayılan olarak force veya purge kullanmayın.

---

## ✅ Başarı Ölçütleri

Bu bölümü tamamladıktan sonra şunları yapabiliyor olmalısınız:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Sonraki** | [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/README.md) |
| **Şuraya atla** | [Bölüm 3: Yapılandırma](../chapter-03-configuration/README.md) |

---

## 📖 İlgili Kaynaklar

- [Komut Hızlı Başvuru Kılavuzu](../../resources/cheat-sheet.md)
- [Sıkça Sorulan Sorular](../../resources/faq.md)
- [Sözlük](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->