# Bölüm 4: Kod Olarak Altyapı ve Dağıtım

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Süre**: 2-3 saat okuma; dağıtım alıştırmaları için ek süre ayırın | **⭐ Zorluk**: Orta

---

## Genel Bakış

Bu bölüm, Kod Olarak Altyapı (IaC) şablonlarıyla Bicep kalıplarını, kaynak sağlamayı ve Azure Developer CLI kullanarak dağıtım stratejilerini ele alır.

> **İnceleme kapsamı:** Bölüm komutları şu tarihte incelendi: `azd 1.37.2` Kasım ayında.
> Ayrı [Aralık örnek doğrulaması](../../examples/VALIDATION.md) kullanır
> `azd 1.40.2` ve her ders parçasını değil, seçilmiş canlı Azure kontrollerini içerir.

## Öğrenme Hedefleri

Bu bölümü tamamladığınızda:
- Bicep şablonlarının yapısını ve söz dizimini anlayacaksınız
- Azure kaynaklarını şu araçla sağlayacaksınız: `azd provision`
- Uygulamaları şu araçla dağıtacaksınız: `azd deploy`
- Mavi-yeşil ve aşamalı dağıtım stratejileri uygulayacaksınız

---

## 📚 Dersler

| # | Ders | Açıklama | Süre |
|---|--------|-------------|------|
| 1 | [Kaynakları Sağlama](provisioning.md) | AZD ile Azure kaynak yönetimi | 45 dk |
| 2 | [Dağıtım Kılavuzu](deployment-guide.md) | Uygulama dağıtım stratejileri | 45 dk |
| 3 | [Kendi Şablonunuzu Oluşturma](custom-templates.md) | Yeniden kullanılabilir azd şablonları oluşturun ve yayımlayın | 30 dk |

---

## 🚀 Hızlı Başlangıç

Depo kök dizininden, Docker çalışırken bakımı yapılan Flask örneğini kullanın.
Önce önizleme yapın; ardından yalnızca seçtiğiniz öğrenme ortamında kaynakları sağlayıp dağıtım yapın.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Alternatif olarak, `azd up` kaynak sağlamayı ve dağıtımı birleştirir; bunu
ek bir zorunlu adım olarak çalıştırmayın. Doğrulamanın ardından gözden geçirin `azd down` ve onaylayın
seçilen ortamın kaynaklarının kaldırılmasını.

---

## 📁 AZD Proje Yapısı

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Temel Komutlar

| Komut | Açıklama |
|---------|-------------|
| `azd init` | Projeyi başlat |
| `azd provision` | Azure kaynaklarını oluştur |
| `azd deploy` | Uygulama kodunu dağıt |
| `azd up` | kaynakları sağla + dağıt |
| `azd down` | Seçilen ortamın yönetilen kaynaklarını gözden geçirip sil |

---

## 🔗 Gezinme

| Yön | Bölüm |
|-----------|---------|
| **Önceki** | [Bölüm 3: Yapılandırma](../chapter-03-configuration/README.md) |
| **Sonraki** | [Bölüm 5: Çoklu Aracı Çözümleri](../chapter-05-multi-agent/README.md) |

---

## 📖 İlgili Kaynaklar

- [Dağıtım Öncesi Kontroller](../chapter-06-pre-deployment/README.md)
- [Container App Örnekleri](../../examples/container-app/README.md)
- [Veritabanı Uygulaması Örneği](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->