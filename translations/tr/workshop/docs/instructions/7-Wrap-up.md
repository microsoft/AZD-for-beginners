# 7. Kapanış ve Sonraki Adımlar

> [!TIP]
> **ÖNE ÇIKAN MESAJLAR**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Başardıklarınız

Tebrikler! Bu atölyede başarıyla şunları yaptınız:

| Modül | Başarı |
|:---|:---|
| **Modül 1** | Azure Developer CLI'ı keşfettiniz ve bir yapay zekâ şablonu seçtiniz |
| **Modül 2** | Eksiksiz bir yapay zekâ aracıları çözümünü dağıttınız ve doğruladınız |
| **Modül 3** | Mimarisini anlamak için şablonun bileşenlerini incelediniz |
| **Modül 4** | Keşfettiniz `azure.yaml` yapılandırmayı ve yaşam döngüsü kancalarını |
| **Modül 5** | Şablonu kendi senaryonuza göre özelleştirdiniz |
| **Modül 6** | Altyapıyı güvenli bir şekilde kaldırdınız ve kaynakları yönettiniz |

---

## 2. Öğrendiğiniz Temel Kavramlar

### Azure Developer CLI (azd)
- `azd init` - Projeleri şablonlardan başlatma
- `azd up` - Tek bir komutla kaynakları sağlama ve dağıtma
- `azd env` - Ortam değişkenlerini yönetme
- `azd down` - Kaynakları güvenli bir şekilde temizleme

### AZD Şablon Yapısı
- `azure.yaml` - Yapılandırma ve dağıtım kancaları
- `infra/` - Bicep ile altyapı kodu
- `src/` - Uygulama kaynak kodu
- `scripts/` - Otomasyon ve kurulum betikleri

### Microsoft Foundry Özellikleri
- Akıllı asistanlar için AI Agent Service
- Bilgiye erişim için File Search ve Azure AI Search
- Yerleşik izleme, takip ve değerlendirme
- Yapay zekâ güvenliğini doğrulamak için kırmızı takım çalışmaları

---

## 3. Öğrenme Yolculuğunuza Devam Edin

### Önerilen Sonraki Adımlar

| Yol | Kaynak | Süre |
|:---|:---|:---|
| **Kursu Tamamlayın** | [Yeni Başlayanlar için AZD Müfredatı](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Kendi hızınızda |
| **Başka Bir Şablon Deneyin** | [Microsoft Foundry Şablonları](https://ai.azure.com/templates) | 1-2 saat |
| **Derinlemesine İnceleme** | [Azure Developer CLI Belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Sürekli |
| **Topluluk** | [Azure Discord](https://aka.ms/foundry/discord) | Bugün katılın! |

### Sırada Deneyebileceğiniz Önerilen Şablonlar

1. **[Yapay Zekâ Sohbetiyle Başlayın](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Verilerinizle temel sohbet
2. **[Azure Search OpenAI Demosu](https://github.com/Azure-Samples/azure-search-openai-demo)** - Gelişmiş RAG kalıpları
3. **[Contoso Sohbeti](https://github.com/Azure-Samples/contoso-chat)** - Kurumsal perakende senaryoları

---

## 4. Atölye Görevi

Becerilerinizi sınamaya hazır mısınız? Şu görevleri deneyin:

| Görev | Açıklama | Zorluk |
|:---|:---|:---|
| **1. Çoklu Aracı Senaryosu** | Farklı bir sektör için dağıtın ve özelleştirin (ör. sağlık, finans) | ⭐⭐ |
| **2. Özel Bilgi Tabanı** | Kendi veri dosyalarınızı ekleyin ve özel bir arama dizini oluşturun | ⭐⭐⭐ |
| **3. Üretim Ortamına Dağıtım** | CI'yi ayarlayın/GitHub Actions kullanarak CD `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Geri Bildiriminizi Paylaşın

Geri bildiriminiz bu atölyeyi geliştirmemize yardımcı olur!

- **GitHub Sorunları**: [Geri bildiriminizi paylaşın](https://github.com/microsoft/azd-for-beginners/issues) - şu etiketi ekleyin `Workshop`
- **Discord**: Katılın [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - şu kanala yazın `#get-help`
- **Katkılar**: Pull request göndererek atölyeyi geliştirmemize yardımcı olun!

---

## Teşekkürler! 🎉

AZD ile Yapay Zekâ Geliştiricileri Atölyesini tamamladığınız için teşekkür ederiz. Bu deneyimin, Azure'da yapay zekâ uygulamaları oluşturup dağıtmanız için gereken beceri ve özgüveni kazandırdığını umuyoruz.

**Geliştirmeye ve öğrenmeye devam edin; Azure yapay zekâ geliştirici topluluğuna hoş geldiniz!**

---

| | |
|:---|:---|
| **📚 Kurs Ana Sayfası** | [Yeni Başlayanlar için AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Belgeler** | [Azure Developer CLI Belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Yapay Zekâ Şablonları** | [Microsoft Foundry Şablonları](https://ai.azure.com/templates) |
| **💬 Topluluk** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->