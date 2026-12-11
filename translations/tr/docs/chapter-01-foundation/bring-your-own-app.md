# Kendi Uygulamanızı Getirin - Mevcut Bir Projeye azd Ekleyin

**Bölüm Gezinme:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 1 - Temel Bilgiler ve Hızlı Başlangıç
- **⬅️ Önceki**: [İlk Projeniz](first-project.md)
- **➡️ Sonraki**: [Dev Containers ve Codespaces](dev-containers.md)

> Komut ve yapılandırma inceleme hedefi: `azd 1.37.2` (Kasım 2026). Oluşturulan dosyalar algılanan uygulamaya bağlıdır; bu inceleme sırasında Azure'a dağıtım yapılmamıştır.

## Giriş

adlı [İlk Projeniz](first-project.md) dersinde bir şablonla başlayarak bir uygulama dağıttınız. Ancak çoğu zaman zaten *sahip olduğunuz* bir uygulama (Node.js API'si, Python Flask hizmeti veya .NET web uygulaması) makinenizdeki bir klasörde durur. Bu ders, şablon gerektirmeden uygulamanızı dağıtabilmeniz için mevcut kodunuza azd'yi nasıl ekleyeceğinizi gösterir `azd up`.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:
- azd projesi başlatmanın üç yolunu anlamak
- komutunu mevcut bir kod tabanında çalıştırmak `azd init` içinde
- ve `azure.yaml` klasörünün uygulamanız için ne işe yaradığını anlamak `infra/` klasörünün
- Altyapıyı azd'ye oluşturtmak ile kendiniz yazmak arasında ne zaman seçim yapacağınızı bilmek
- komutuyla mevcut uygulamanızı Azure'a dağıtmak `azd up`

## Öğrenme Çıktıları

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:
- Zaten sahip olduğunuz bir projede azd'yi başlatmak
- Temel bir `azure.yaml` dosyasını okumak ve düzenlemek
- ile başlangıç altyapısı oluşturmak `azd infra generate`
- Uygulamanız için uygun bir Azure barındırıcısı seçmek
- Kendi uygulamanızı dağıtmak ve temizlemek

---

## azd Projesi Başlatmanın Üç Yolu

| Başlangıç noktası | Komut | Kullanım amacı |
|----------------|---------|-------------|
| **Bir şablondan** | `azd init --template <name> .` (boş dizin) | Öğrenmek veya kanıtlanmış bir örnekten yeni bir uygulama başlatmak |
| **Mevcut kodunuzdan** | `azd init` (proje klasörünüzde) | Zaten bir uygulamanız var ve onu dağıtmak istiyorsunuz |
| **Bir Git deposundan** | `azd init --from-code` (klonlanmış depoda) | Mevcut bir depoya azd'yi dahil etmek |

İlk seçeneği zaten denediniz. Bu ders, ikinci seçeneği, yani gerçek dünyada en sık karşılaşılan senaryoyu ele alıyor.

---

## 1. Adım: Çalıştırın `azd init` Projenizde

Bir terminal açın **mevcut proje klasörünüzde** ve şunu çalıştırın:

```bash
cd my-existing-app
azd init
```

azd, nasıl başlatmak istediğinizi soracaktır. Şunu seçin:

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

Şunu seçin: **"Geçerli dizindeki kodu kullan."** azd daha sonra klasörünüzü tarar, dilinizi ve çerçevenizi algılar ve bir barındırma seçeneği önerir.

### azd'nin Algıladıkları

azd, aşağıdakiler gibi uygulama sinyallerini arar: `package.json`, `requirements.txt`, `pom.xml`, `*.csproj`veya `Dockerfile`. Koddan başlatma akışı, desteklenen her dağıtım hedefi için genel amaçlı bir barındırma seçimi sihirbazı değildir:

| Uygulamanız | Muhtemelen algılanan barındırma seçeneği |
|----------|----------------------|
| Desteklenen Node.js uygulaması / Python uygulaması / .NET web uygulaması | Genellikle Azure Container Apps; oluşturulan tanımı inceleyin |
| Konteynerleştirilmiş uygulama (`Dockerfile`) | Azure Container Apps |
| Functions uygulaması veya Static Web Apps projesi | Eşleşen bir şablon kullanın ya da `azure.yaml` ve altyapıyı kendiniz yazın; koddan başlatma düzeninizi desteklemiyorsa bunu yapın |

Algılanan hizmeti onaylayın((ler)ini); azd ihtiyacınız olan dosyaları oluşturur.

---

## 2. Adım: azd'nin Oluşturduklarını Anlayın

Başlatma işleminden sonra `azure.yaml`dosyasını inceleyin. Altyapı oluşturma akışında, siz çalıştırana kadar altyapı örtük kalabilir `azd infra generate`; varsaymayın `infra/` zaten mevcut olduğunu:

```
my-existing-app/
├── azure.yaml          # ← NEW: tells azd what to deploy and where
├── infra/              # Materialized with azd infra generate when using implicit infrastructure
│   ├── main.bicep
│   └── main.parameters.json
├── src/ (your code)    # unchanged
└── ...                 # your existing files, untouched
```

### `azure.yaml` — proje tanımı

Bu, azd projesinin temelini oluşturur. Aşağıdaki **örnek App Service tanımı** eşleşen App Service altyapısı gerektirir; altyapıyı da değiştirmeden, oluşturulmuş bir Container Apps barındırıcısını değiştirmek için gerekçe değildir:

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

şu `services` bölümü kilit noktadır: her girdi, kodunuzdaki bir klasörü bir Azure barındırıcısına eşler. Uygulamanızda hem ön yüz hem de API varsa iki hizmetiniz olur.

### `infra/` — Azure kaynaklarınızın kod olarak tanımı

şu `infra/` klasörü, uygulamanızın ihtiyaç duyduğu Azure kaynaklarını tanımlayan Bicep dosyalarını içerir ((App Service, veritabanı vb.)). Bunları elle yazmanız gerekmez; azd işlevsel bir başlangıç noktası oluşturur. Daha sonra bunları *düzenleyebilir* kaynak eklemek veya güvenliği sıkılaştırmak için değiştirebilirsiniz (konusu [Bölüm 4'te ele alınmaktadır](../chapter-04-infrastructure/README.md)).

> **İpucu:** Dağıtımdan önce oluşturulan altyapıyı görmek veya özelleştirmek mi istiyorsunuz? Şunu çalıştırın: `azd infra generate` (şu seçenekle de kullanılabilir: `azd infra synth`) IaC dosyalarını diske yazdırarak inceleyebilir ve sürüm denetimine alabilirsiniz.

---

## 3. Adım: Gerekli Yapılandırmayı Ayarlayın

Uygulamanızın ayarlara veya gizli bilgilere ihtiyacı varsa (örneğin bir bağlantı dizesi veya API anahtarı), bunları kodda sabit değer olarak kullanmayın. Ortam değerlerini kullanın:

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

Bu yalnızca yerel bir değer kaydeder. Uygulamayı etkilemesi için bu değeri altyapı parametrelerinde, desteklenen bir hizmet ayarında veya kancada açıkça kullanın; gelişigüzel bir değişken ayarlamak dağıtılan çalışma zamanını yapılandırmaz.

Gerçek gizli bilgiler için bunları Key Vault'ta saklayın ve altyapınızdan başvurun; ayrıntılar için bkz. [Bölüm 3: Yapılandırma ve Kimlik Doğrulama](../chapter-03-configuration/authsecurity.md).

---

## 4. Adım: Dağıtın

Şimdi zaten bildiğiniz aynı iş akışını kullanın:

```bash
# Authenticate (required for azd)
azd auth login

# Preview the resources that will be created
azd provision --preview

# Provision infrastructure and deploy your code
azd up
```

İşlem tamamlandığında azd, uygulamanızın URL'sini yazdırır. Bunu diğer azd uygulamalarında yaptığınız gibi doğrulayın:

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## İlk Kullanımda Sık Karşılaşılan Sorunlar

| Belirti | Muhtemel neden | Çözüm |
|---------|--------------|-----|
| azd uygulamamı algılamadı | Bildirim dosyası eksik (ör. `package.json`) | Bildirimi ekleyin veya `azd init` |
| sırasında barındırma seçeneğini elle belirleyin `azd up` | Derleme başarısız oluyor | Uygulama bir derleme adımına ihtiyaç duyuyor `prepackage` Uygulamanın paket betiklerini veya hizmet `dist` kancasını yapılandırın; dağıtım çıktısı için `buildCommand`/`outputPath` |
| kullanın, | değil/Uygulama başlıyor ancak hatalar veriyor | Yapılandırma veya gizli bilgi eksik `azd env set` Değerleri çalışma zamanı uygulama ayarlarına veya bir Key Vault başvurusuna bağlayın; |
| tek başına yeterli değildir | Yanlış barındırma seçildi | Otomatik algılama ihtiyaçlarınızla uyuşmuyor `host:` Hem |

hem de karşılık gelen altyapıyı değiştirin veya uygun bir şablon seçin [Daha fazla bilgi için bkz.](../chapter-07-troubleshooting/README.md).

---

## Bölüm 7: Sorun Giderme

```bash
azd down --force --purge
```

---

## Temizleme

- `azd init` → **"Özet"** Geçerli dizindeki kodu kullan
- `azure.yaml` azd'yi zaten sahip olduğunuz bir uygulamaya ekler. `infra/` kod klasörlerinizi Azure barındırma seçenekleriyle eşler;
- `azd infra generate` kaynakları Bicep ile tanımlar.
- oluşturulan altyapıyı incelemenizi veya özelleştirmenizi sağlar. `azd up` / `azd down` Başlatma işleminden sonra mevcut uygulamanız, şablon tabanlı bir uygulamayla tamamen aynı

---

## iş akışını kullanır.

| 🔗 Gezinme | Yön |
|-----------|--------|
| **Ders** | [Önceki](first-project.md) |
| **İlk Projeniz** | [Sonraki](dev-containers.md) |

## Dev Containers ve Codespaces

- [📖 İlgili Kaynaklar](azd-basics.md)
- [AZD Temelleri](../chapter-04-infrastructure/README.md)
- [Bölüm 4: Kod Olarak Altyapı](../chapter-03-configuration/authsecurity.md)
- [Yapılandırma ve Kimlik Doğrulama](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->