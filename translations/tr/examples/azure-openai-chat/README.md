# Parolasız Azure OpenAI Sohbeti

Bu orta düzey örnek bir **özel Microsoft Foundry hesabı, projesi
ve model dağıtımı oluşturur**, ardından makinenizde bir Python sohbet CLI'si çalıştırır. Şunları kullanır:
Microsoft Entra oturum açma ve OpenAI **v1 Responses API'sini**. API anahtarı, parola,
Key Vault gizli bilgisi veya barındırılan sohbet uygulaması gerekmez.

Varsayılan değer `gpt-6.1-sol`, sürüm `2026-09-29`, `GlobalStandard`, kapasite 10.
Azure model kataloğu bu sürümü şu bölgede kullanılabilir olarak bildirdi: `GenerallyAvailable` East US 2'de
10 Aralık 2026 tarihinde. Kullanılabilirlik ve kotalar aboneliğinize bağlıdır. Dağıtımdan önce
güncel kataloğu ve [model yaşam döngüsü yönergelerini](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
kontrol edin; kullanım dışı bırakılmış veya kullanımdan kaldırılmış sürümleri seçmeyin.

## Neler öğreneceksiniz?

- azd/Bicep ile yalıtılmış bir Foundry projesi ve modeli oluşturma.
- Oturum açmış kimliğe `Cognitive Services OpenAI User` erişim verme.
- Uygulamada kimlik bilgilerini kaydetmeden otomatik belirteç yenilemeyi kullanma.
- Sohbet geçmişini yerel olarak tutma ve maliyet uydurmadan kullanımı yorumlama.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Ön koşullar

Güncel kararlı [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(sürümü denetlendi: **1.40.2**), Azure CLI ve Python **3.11+**. Dağıtımı gerçekleştiren hesabın
Foundry kaynakları, model dağıtımları ve rol atamaları oluşturmasına izin verilmelidir. Çıkarım işlemi, yalnızca kaynak yönetimi izinlerini değil,
oturum açmış kimliği kullanır.
Her araçta kullanmak istediğiniz aboneliği seçin. Belirteçleri veya hesap

```bash
azd auth login
az login
azd version
az version
```

bilgilerini kaynak koda, ekran görüntülerine, sorun raporlarına veya PR açıklamalarına kopyalamayın.
Dağıtma ve çalıştırma

## Sağlama ve çalıştırma

Depo kök dizininden örneğin ortamını başlatın:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Onaylamadan önce kaynak ve rol ataması değişikliklerini gözden geçirin. Uygulama hizmeti bulunmaz:
komutu `azure.yaml`; `azd provision` altyapıyı oluşturur.
Proje şu adla oluşturulur: `chat-learning` yeni oluşturulan hesapta.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Beklenen: model adı ve belirteç sınırı görünür, ardından `You:`görünür. Kısa bir selamlama isteyin. Başarılı yanıt metin ve sıfırdan büyük bir belirteç sayısı içerir.
SDK,
kullanır `DefaultAzureCredential` ve belirteçleri otomatik olarak yeniler.
Hesapta yerel anahtarla kimlik doğrulama devre dışıdır.

Komutlar: `stats`, `clear`, ve `quit`/`exit`. `clear` sohbet geçmişini siler
ancak oturum kullanım toplamlarını korur. İstekler şu ayarı kullanır: `store=False`; uygulama
geçmişini yalnızca bellekte tutar. Bu, hizmet tarafında hiçbir günlük tutulmayacağı veya veri saklanmayacağı anlamına gelmez: hizmetinizin veri işleme politikalarını inceleyin.
yapılandırma ve maliyetler

## Yapılandırma ve maliyetler

| Çalışma zamanı değişkeni | Anlamı |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | API yolu içermeyen, HTTPS kullanan gerekli kaynak uç noktası |
| `AZURE_OPENAI_MODEL` | Dağıtım adı; varsayılan değer `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Akıl yürütme dahil çıktı sınırı; varsayılan 4096, aralık 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 1.000 giriş belirteci başına isteğe bağlı USD ücreti |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 1.000 çıkış belirteci başına isteğe bağlı USD ücreti |

Her **iki** fiyatı da girin ya da hiçbirini girmeyin. Girilmezlerse CLI `not configured`,
yanıltıcı bir sıfır dolar tahmini yerine bir tahmin bildirmez. Ücretler dağıtım
adından çıkarılmaz. Yapılandırılan tahminler önbelleğe alınmış giriş indirimlerini, SKU/bölgesel
farklarını, yeniden denemeleri veya vergileri hesaba katmaz; [güncel fiyatlandırmayı](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

kontrol edin. Başka bir güncel model seçmek için `openAIModelName`, `openAIModelVersion`,
ve `openAICapacity` değerlerini `infra/main.bicep`değiştirin, katalogdaki yaşam döngüsünü kontrol edin/SKU/kotasını ve
kaynakları yeniden sağlayın. Çalışma zamanı model değişkeni yalnızca mevcut bir dağıtımı seçer.
Örnek, her akıl yürütme modeli tarafından desteklenmeyen temperature parametresini özellikle kullanmaz.
Bunun yerine `max_output_tokens` eski `max_tokens`.

## Doğrulama ve sorun giderme

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Bunlar, bulutta çıkarım yapıldığını kanıtlayan testler değil, taklit edilmiş regresyon testleridir. Canlı çıkarımı doğrulamak için kaynakları sağladıktan sonra CLI'yi çalıştırın. Bağlamı sınamak için modele
hatırlamasını istediğiniz bir şey sorun
`cedar`ardından hangi kelimeyi verdiğinizi sorun. Modelin kullandığı ifadeler değişebilir.

- **403:** oturum açmış kiracıyı ve `Cognitive Services OpenAI User` rolü kontrol edin;
  yeni rol atamalarının geçerli olması birkaç dakika sürebilir.
- **404:** uç noktayı, dağıtım adını, model durumunu ve seçili ortamı kontrol edin.
- **429:** bekleyin ve bölgesel kotayı doğrulayın. Başarısız turlar yerel geçmişe eklenmez.
- **Eksik yanıt:** çıktı belirteci bütçesini artırın veya içerik filtrelerini inceleyin.
- **Uzun sohbet:** kullanın `clear`; örnek bağlamı kısaltmaz.

Öğrenme amacıyla genel uç noktalar etkinleştirilmiştir. Barındırılan bir hizmet oluşturmadan önce uygulama kimlik doğrulaması, ağ
denetimleri, değerlendirme, izleme ve kalıcı depolama ekleyin.
Bu proje aracıları, otomatik yük devretmeyi veya üretim ortamına yönelik sağlamlaştırmayı dağıtmaz.

## Temizleme

Bu örnek dizininden, onaylamadan önce tam olarak hangi kaynakların silineceğini gözden geçirin:

```bash
azd down
```

**Geçiş:** Önceki sürümlerde API anahtarı tabanlı bir OpenAI hesabı ve Key
Vault oluşturuluyordu. Bu sürüm farklı, parolasız bir hesap//proje topolojisi oluşturur.
Bir **yeni ortam**, kullanın; ardından eski ortamları ayrıca inceleyip kaldırın;
artımlı bir yeniden dağıtım eski kasadaki/gizli bilgileri otomatik olarak silmez.

[v1 API'si ve kimlik doğrulama](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Örnekler dizini](../README.md) · [Kurs ana sayfası](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->