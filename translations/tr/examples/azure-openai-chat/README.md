# Azure OpenAI Sohbeti — Yerel CLI ve AZD Altyapısı

**Seviye:** Orta · **Süre:** Kurulum dâhil 35–60 dakika

Bu örnek bir **Azure OpenAI kaynağı ve Key Vault**, oluşturur, ardından
etkileşimli bir Python sohbet CLI’ını **makinenizde çalıştırır**. Bir web uygulaması barındırmaz
veya Container App. Varsayılan model `gpt-4.1`, sürüm `2025-04-14`, ve
`GlobalStandard` dağıtım kapasitesi 20’dir. Sağlama işleminden önce seçtiğiniz bölgedeki güncel kullanılabilirliği ve kotayı kontrol edin; model yaşam döngüsü tarihleri değişebilir.
sağlama işleminden önce; model yaşam döngüsü tarihleri değişebilir.

## Öğrenme hedefleri

- Bicep ve azd ile model altyapısını sağlayın.
- Dağıtım çıktılarında yer vermeden Key Vault’tan bir API anahtarı alın.
- Chat Completions istekleri gönderin ve konuşma geçmişini koruyun.
- Token sayılarını ve maliyet tahminlerinin sınırlamalarını yorumlayın.

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

Bu örnekte yönetilen kimlik için çalışma zamanı entegrasyonu, çok bölgeli yük devretme, özel bir
hız sınırlayıcı, akış modu veya barındırılan işlem altyapısı yoktur. OpenAI SDK’sı
yeniden denenebilir hatalar için en fazla iki kez yeniden deneme yapar; CLI kalan hataları bildirir.

## Önkoşullar

- Güncel kararlı bir [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (inceleme sırasında yayımlanmış sürüm: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 önerilir) ve bir sanal ortam.
- Cognitive Services ve Key Vault
  kaynakları oluşturma, modelleri dağıtma ve kasanın gizli dizilerini okuma iznine sahip bir Azure aboneliği.
- Bölgesel kullanılabilirlik ve `GlobalStandard` kota `gpt-4.1`için. Erişim gereksinimleri
  aboneliğe ve özelliğe bağlıdır; onay için garantili bir zaman aralığı yoktur.

```bash
azd version
az version
python --version
azd auth login
az login
```

Bunlar ayrı kimlik doğrulama oturumlarıdır. Aşağıdaki komutları çalıştırmadan önce her iki
araçta da aynı aboneliği seçin.

## Hızlı başlangıç (Bash)

Depo kök dizininden çalıştırın:

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

Desteklenen bir bölge seçin. Sağlama işlemi bir kaynak grubu, OpenAI hesabı,
model dağıtımı, Key Vault ve `openai-endpoint`/`openai-api-key` gizli dizilerini oluşturur.
Dağıtılacak **hiçbir hizmet** yoktur `azure.yaml`.

Gizli olmayan çıktıları yükleyin ve gizli diziyi geçerli kabuğunuza alın:

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

PowerShell’de şu komutla etkinleştirin: `.\.venv\Scripts\Activate.ps1` ve ortam
değişkenlerini şu komutla atayın: `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(ve model için de benzer şekilde). API anahtarını şu komutla alın:
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
Ayarlayın `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` önce.

API anahtarını yazdırmayın, işlemeye almayın veya sorun bildirimlerine yapıştırmayın. CLI, işlem
ortam değişkenlerini okur; Key Vault gizli dizilerini almaz veya **bunları** dosyalarını yüklemez. `.env` dosyalarını yüklemez.
`config.py` başlangıçta uç noktayı, token sınırını ve sıcaklığı doğrular.

Beklenen çıktı (içeriği ve kullanımı değişebilir):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

Komutlar: `stats` toplamları gösterir, `clear` konuşma geçmişini temizler ve
`quit`/`exit` oturumu sonlandırır. Şu komutlar `--stream`, `--show-tokens`, `tokens`,
veya `cost` yoktur.

## Dağıtımı doğrulama

Yukarıdaki kabuk değişkenlerini yükledikten sonra:

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

Başarılı: API, HTTP 200 ve `choices[0].message.content` ile yanıt verir; `usage`;
kasada `openai-api-key` ve `openai-endpoint`listelenir. ARM dağıtımının başarılı olması
tek başına çıkarımın çalıştığını doğrulamaz.

## Dosyalar ve yapılandırma

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

Sağlanan modelin/sürümünü veya/kapasitesini değiştirmek için varsayılanları şu dosyada düzenleyin:
`infra/main.bicep` ve şu komutu çalıştırın: `azd provision`Ayarlamak `AZURE_OPENAI_MODEL` değerini
kabuğunuzda yalnızca bir **mevcut dağıtım adını seçer;**; başka bir model dağıtmaz.

| Çalışma zamanı değişkeni | Varsayılan / kaynak |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Gerekli; azd’nin gizli olmayan çıktısı |
| `AZURE_OPENAI_API_KEY` | Gerekli; Key Vault’tan alın |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`; Azure dağıtım adı |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (doğrulama aralığı 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (aralık 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0,002 USD; örnek niteliğinde önbelleğe alınmamış girdi ücreti |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0,008 USD; örnek niteliğinde çıktı ücreti |

## Maliyetler ve güvenlik sınırlamaları

Maliyet gösterimi bir **tahmindir**, Azure faturası değildir. API token
kullanımını yapılandırılmış ücretlerle çarpar; önbelleğe alınmış girdi indirimlerini,
bölgesel/SKU farklılıklarını, vergileri, fiyat değişikliklerini veya başarısız/yeniden denenen çağrıları hesaba katmaz.
Başka bir model veya SKU kullanırken **her iki ücreti de** geçersiz kılın ve güncel
[Azure OpenAI fiyatlandırmasını](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

doğrulayın. Örnek olarak, varsayılan ücretlerle her biri 500 önbelleğe alınmamış girdi ve 200 çıktı token’ı kullanan 100 isteğin maliyeti
şu kadardır: `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault işlemleri ve/depolama ayrıca ücretlendirilir. Sabit bir $50/aylık
ücret yoktur; şablonda bu yerel CLI için barındırılan işlem altyapısı da bulunmaz.

Kasa, dağıtımı yapan sorumlu için bir erişim ilkesi kullanır; bu, RBAC veya
yönetilen kimlik kullanan bir uygulama örneği değildir. Öğretim amacıyla herkese açık uç noktalar ve API anahtarı kimlik doğrulaması
kullanılır. Üretime uyarlamadan önce izinleri sınırlayın ve uygun kimlik/ağı
denetimlerini ekleyin.

## Uygulamalı alıştırmalar

### 1. Bağlamı doğrulayın ve sıfırlayın

**CLI’ı:** çalıştırarak başlayın. **Amaç::** geçmişi gözlemlemek.
“Cedar kelimesini hatırla” deyin, ardından “Senden hangi kelimeyi hatırlamanı istemiştim?” diye sorun.
Çalıştırın `stats`; başarılı iki tur, gidip gelen iki mesaj olarak sayılmalıdır.
Çalıştırın `clear` ve `stats`; gidip gelen mesaj sayısı sıfır olmalıdır (token toplamları korunur).
Modelin kullandığı tam ifade belirli değildir.

### 2. Yanıt sınırını değiştirin

**Başlayın::** aynı kabuğu koruyarak CLI’dan çıkın.
Çalıştırın `export AZURE_OPENAI_MAX_TOKENS=100`, yeniden başlatın `python src/chat.py`ve
azd hakkında kısa bir açıklama isteyin. Başlıkta 100 değerinin gösterildiğini kontrol edin.
Şu komutla eski değere dönün: `unset AZURE_OPENAI_MAX_TOKENS`. Daha küçük bir yanıt sınırı, önceden gönderilmiş
geçmiş token’larını azaltmaz.

### Sık karşılaşılan sorunlar

- **Eksik ortam değişkenleri:** sağlama işlemi kabuk değişkenlerini dışa aktarmaz;
  dışa aktarma adımlarını yineleyin. Yeni bir terminalde bunları yeniden ayarlamanız gerekir.
- **Key Vault okunurken 403 hatası:** Azure CLI aboneliğini ve/oturum açma durumunu, ayrıca sorumlunun
  kasadaki erişim ilkesinde yer aldığını doğrulayın. İlke değişikliklerinin etkili olması zaman alabilir.
- **Çıkarım sırasında 404 hatası:** dağıtım adını, uç noktayı ve dağıtım durumunu kontrol edin.
- **Çıkarım sırasında 429 hatası:** hız sınırlarının sıfırlanmasını bekleyin; bölgesel model kotasını doğrulayın.
  CLI, başarısız turları geçmişten çıkarır; böylece yeniden denemek yinelenen girişlere neden olmaz.
- **Bağlam uzunluğu:** örnek uzun konuşmaları kısaltmaz; `clear`.
- **Model kullanılamıyor/veya kullanım dışı:** mevcut model kullanılabilirliğini kontrol edin ve
  modeli/sürümünü/ve SKU’yu birlikte güncelleyin; API sürümü ile model sürümü farklı ayarlardır.

## Temizleme ve sonraki adımlar

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault’un geçici silme saklama süresi yedi gündür; kalıcı olarak silmek için ayrı izinler gerekir.
Depoda bir test paketi yoktur; mevcut olmayan bir `pytest tests/` komutunu çalıştırmayın.
Kodu genişletmeden önce API için taklit kullanan testler ekleyin.

[Container örnekleri](../../../../examples/container-app) · [Perakende mimarisi taslağı](../retail-scenario.md) ·
[Kurs ana sayfası](../../README.md) · [Sorun bildirin](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->