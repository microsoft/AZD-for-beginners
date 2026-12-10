# Kendi azd Şablonunuzu Oluşturma

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar için AZD](../../README.md)
- **📖 Mevcut Bölüm**: Bölüm 4 - Kod Olarak Altyapı ve Dağıtım
- **⬅️ Önceki**: [Dağıtım Kılavuzu](deployment-guide.md)
- **🚀 Sonraki Bölüm**: [Bölüm 5: Çoklu Aracı Çözümleri](../chapter-05-multi-agent/README.md)

> Şu tarihe göre gözden geçirildi: `azd 1.37.2` (Kasım 2026). Bu, **eksik dosyalar içeren bir oluşturma anlatımıdır**, eksiksiz bir şablon değildir: uygulama kodunu ve `modules/web.bicep` ortamı, kayıt defterini, Container App'i ve çıktılarıyla birlikte sağlamanız gerekir. Bu incelemede Azure sağlama işlemi yürütülmemiştir.

## Giriş

Şimdiye kadar *kullandınız* şablonları `azd init --template <name>`. Ancak ekibinizin beğendiği bir proje düzenine (örneğin Cosmos DB ve doğru izleme ayarlarına sahip bir Container App) ulaştığınızda bunu kendi yeniden kullanılabilir şablonunuza dönüştürmek isteyeceksiniz. Şablon, azd'nin nasıl okuyacağını bildiği öngörülebilir bir yapıya sahip Git deposundan ibarettir. Bu ders, sıfırdan nasıl oluşturacağınızı, test edeceğinizi ve (isteğe bağlı olarak) topluluk galerisine yayımlayacağınızı gösterir.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:
- Bir klasörü "azd şablonu" yapan şeyin ne olduğunu anlayın
- Gerekli dosyaları ve klasör düzenini bilin
- Bir `azure.yaml` ve `infra/` başkalarının yeniden kullanabileceği bir
- Şablonunuzu paylaşmadan önce yerel olarak test edin
- Yayımlayın ve (isteğe bağlı olarak) Awesome AZD'ye gönderin

## Öğrenme Çıktıları

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:
- Yeni bir şablon deposu iskeleti oluşturmak
- Herhangi bir abonelikte çalışması için altyapıyı parametreleştirmek
- Bir şablonu `azd init` ve `azd up`
- Topluluk galerisinin gerektirdiği meta verileri eklemek

---

## Şablon Gerçekte Nedir?

Bir azd şablonu, **bir Git deposudur** en azından şunları içeren:

| Dosya / klasör | Amaç | Gerekli mi? |
|---------------|---------|-----------|
| `azure.yaml` | Hizmetleri, barındırma ortamlarını ve altyapı sağlayıcısını açıklar | ✅ Evet |
| `infra/` | Bicep veya Terraform sağlama tanımları | Bu açık IaC örneği için gereklidir; oluşturulan altyapı kullanan projeler bunu atlayabilir |
| `src/` (veya kodunuz) | azd'nin dağıttığı uygulama kodu | Kaynak tabanlı hizmetler için gereklidir; tüm şablonlarda uygulama kodu bulunmaz |
| `README.md` | Şablonun nasıl kullanılacağı | ✅ Kesinlikle önerilir |
| `.azdo/` veya `.github/` | CI/CD işlem hattı tanımları | İsteğe bağlı |
| `.devcontainer/` | Yeniden üretilebilir geliştirme ortamı | İsteğe bağlı |
| `azure.yaml` `metadata` | Şablon kimliği/telemetri bilgisi | Önerilir; Git deposu yayımlamak için gerekli değildir |

Burada sihirli bir şey yok: `azd init --template you/your-repo`çalıştırdığınızda, azd depoyu klonlar ve şunu okur: `azure.yaml`.

---

## Adım 1: Depoyu İskelet Olarak Oluşturun

Klasör yapısını elle oluşturun veya minimal bir şablonla başlayıp düzenleyin:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

Tipik bir tamamlanmış düzen şöyle görünür:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## Adım 2: Yazın `azure.yaml`

Bu, şablonun temelidir. azd'ye neyi ve nasıl dağıtacağını söyler:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> Bu `metadata.template` alanı, galeri telemetrisinin kullanım sayısını belirlemek için kullandığı alandır. Şu `name@version` adlandırma kuralını kullanın.

---

## Adım 3: Altyapıyı Parametreleştirin

Bir *yeniden kullanılabilir* şablon için en önemli kural: **adları, bölgeleri veya aboneliğe özgü değerleri asla sabit kodlamayın.** Aynı şablonun herkesin aboneliğinde çalışması için parametreleri ve kaynak belirteci desenini kullanın.

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

Bu şablonu kullanışlı kılan iki şey vardır:

1. **`azd-env-name` etiketi** — azd bunu ortam başına kaynakları izlemek ve temizlemek için kullanır.
2. **`uniqueString(...)` kaynak belirteci** — çakışmaları azaltmak için kararlı bir karma soneki üretir; genel benzersizliği garanti etmez.

Eksik olan `modules/web.bicep` şunları kabul etmeli `name`, `location`ve `tags`Container Apps ortamını, kayıt defterini ve uygulamayı sağlamalı; uygulamayı/ile etiketlemeli ve `azd-service-name: web`çıktısını dışa aktarmalı `uri`. Ayrıca seçilen derleme/dağıtım akışının gerektirdiği kayıt defteri değerlerini sunmalıdır (örneğin `AZURE_CONTAINER_REGISTRY_ENDPOINT` kök modülden). Tek başına bir uç nokta çıktısı, hizmet keşfini, uygulama ayarlarını veya kayıt defteri kimlik doğrulamasını bağlamaz.

Ortamdan azd'nin eklediği değerleri okuyan eşleşen bir parametreler dosyası sağlayın:

Aşağıdakini şu adla kaydedin `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd otomatik olarak `${AZURE_ENV_NAME}` ve `${AZURE_LOCATION}` değerlerini geçerli ortamdan yerine koyar.

---

## Adım 4: Şablonunuzu Yerel Olarak Test Edin

Paylaşmadan önce şablonun temiz bir başlangıç durumunda çalıştığını doğrulayın.

**Yerel klasörden test edin** (Git'e göndermek gerekmez):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**Ardından kaldırma işlemini test edin**—iyi bir şablon her şeyi tamamen temizler:

```bash
azd down --force --purge
```

Eğer `azd down` kaynak bırakıyorsa, ortam/kaynak grubu keşfini, harici/paylaşılan kaynakları, izinleri, kilitleri ve silinme korumasını kontrol edin. `--purge` yerel `.azure/` durumu silmez.

> **İpucu:** eksik tüm dosyaları sağladıktan sonra önce `azd provision --preview` çalıştırın. Önizlemeden önce kancaları inceleyin; yan etkilere yol açan komutları yürütebilirler. Önizleme bir fiyat tahmini veya sağlamanın başarılı olacağının garantisi değildir.

---

## Adım 5: Şablonu Yayımlayın

Depoyu GitHub'a gönderin (başkalarının kullanmasını istiyorsanız herkese açık):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

Artık herkes bunu kullanabilir:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## Adım 6 (İsteğe bağlı): Awesome AZD'ye gönderin

Şu [Awesome AZD galerisi](https://azure.github.io/awesome-azd/) topluluk şablonlarını listeler. Listelenmek için deponuzda şunlar bulunmalıdır:

- ✅ Açık ve anlaşılır bir `README.md` önkoşulları, mimari diyagramı ve maliyet notlarıyla
- ✅ Çalışan bir `azure.yaml` ile `metadata.template`
- ✅ Yeni bir abonelikte sorunsuz sağlanan altyapı
- ✅ Bir `LICENSE` dosyası
- ✅ (Önerilir) Tek tıklamayla Codespaces için bir `.devcontainer/` olmalıdır

Şablonunuzu galeri veri dosyasına ekleyen bir çekme isteği açarak gönderin; şu adresteki katkı kılavuzunu izleyin: [Awesome AZD deposu](https://github.com/Azure/awesome-azd).

---

## Yaygın Tuzaklar

| Tuzak | Düzeltme |
|---------|-----|
| Sabit kodlanmış kaynak adları | Şunu kullanın: `uniqueString()` kaynak belirtecini |
| `azd down` kaynak bırakıyor | Her kaynağı etiketleyin (veya kaynak grubunu) ile `azd-env-name` |
| Şablon sizde çalışıyor, başkalarında çalışmıyor | Abonelik kimliklerini, kiracı kimliklerini ve bölge varsayımlarını kaldırın |
| Çıktılar uygulamaya bağlanmamış | Eşleştirin `azd-service-name`/`resourceName` dağıtım için ve çıktıları uygulama ayarlarıyla açıkça eşleyin |
| Galeri gönderimi reddedildi | Şunları ekleyin: `README.md`, `LICENSE`ve `metadata.template` |

---

## Özet

- Şablon, şunları içeren bir Git deposundan ibarettir: `azure.yaml`, `infra/`, ve kodunuz.
- Her yerde çalışması için adları, bölgeleri ve kimlikleri parametreleştirin.
- Kaynakları daima `azd-env-name` ile etiketleyin; böylece `azd down` çalışır.
- Yayımlamadan önce yerel olarak `azd init --template <local-path>` ile test edin.
- Awesome AZD'ye göndermek için meta veriler ve bir README ekleyin.

---

## 🔗 Gezinti

| Yön | Kaynak |
|-----------|----------|
| **Önceki** | [Dağıtım Kılavuzu](deployment-guide.md) |
| **Bölüm Ana Sayfası** | [Bölüm 4: Kod Olarak Altyapı](README.md) |
| **Sonraki Bölüm** | [Bölüm 5: Çoklu Aracı Çözümleri](../chapter-05-multi-agent/README.md) |

## 📖 İlgili Kaynaklar

- [Kaynakları Sağlama](provisioning.md)
- [Awesome AZD Galerisi](https://azure.github.io/awesome-azd/)
- [Resmî azd şablon belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->