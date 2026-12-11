# Perakende Çoklu Aracı Altyapı İskeleti

**Gelişmiş mimari örneği — çalışan bir çoklu aracı uygulaması değildir.**

[Kurs ana sayfası](../../README.md) ·
[Bölüm 5](../../docs/chapter-05-multi-agent/README.md) ·
[Mimari planı](../retail-scenario.md)

## Bu dağıtım neleri içeriyor?

Bu dizin bir ARM şablonu, parametreler ve bir Bash dağıtım betiği içerir.
Burada **yoktur `azure.yaml` veya perakende uygulaması kaynak kodu**.

| Kaynak | Sağlama işleminden sonraki gerçek durum |
|---|---|
| Birincil Azure OpenAI hesabı | `gpt-4.1-chat` dağıtımı `gpt-4.1` sürümünü kullanır `2025-04-14`, `GlobalStandard` |
| İkincil OpenAI hesabı (isteğe bağlı) | `gpt-4.1-mini-inventory`, model `gpt-4.1-mini` sürümünü kullanır `2025-04-14`, `GlobalStandard` |
| Gömme hesabı (isteğe bağlı) | `text-embedding-ada-002` sürümünü kullanır `2`, `Standard`; indeksleme işlem hattı yoktur |
| Değerlendirici OpenAI hesabı | `gpt-4.1-grader`, model `gpt-4.1` sürümünü kullanır `2025-04-14`, `GlobalStandard`; değerlendirici yoktur |
| AI Search | Boş hizmet; indeks veya belge yok |
| Depolama | Boş `documents` ve `uploads` blob kapsayıcıları |
| Cosmos DB | Sunucusuz hesap, `chathistory` veritabanı, `conversations` şuna göre bölümlenmiş kapsayıcı `/userId`, 30 günlük öğe TTL'si |
| Container Apps | Yönlendirici ve ön uç, `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 80 numaralı bağlantı noktasında çalışır |
| Key Vault (isteğe bağlı) | RBAC etkin boş kasa; **gizli bilgi veya rol ataması yok** |
| Application Insights / Log Analytics (isteğe bağlı) | Kaynaklar ve ortam günlük toplama; özel uygulama izleme, uyarı veya pano yok |
| Document Intelligence | S0 hesabı; belge işleme iş akışı yok |

Eski Bing Search v7, 11 Ağustos 2025'te kullanımdan kaldırıldı ve **sağlanmıyor**.
Yerine web'den bilgi temellendirme tümleştirmesi uygulanmamıştır.

**Dahil değildir:** müşteri/envanter aracıları, yönlendirici `/chat` API'si, ön uç sohbet kullanıcı arayüzü,
arama şeması veya alım betikleri, Azure Container Registry, özel uç noktalar,
yönetilen kimlikler, RBAC atamaları, otomatik yük devretme, Front Door, kırmızı takım
tarayıcısı, değerlendirme CLI'ı, kimlik doğrulama veya CI/CD'si.

ARM başarı iletisi yalnızca kaynakların sağlandığını doğrular. Şunları belgelemez:
uygulama işlevselliği, güvenlik, kullanılabilirlik veya üretime hazır olma.

## Ön koşullar ve maliyetler

- Bash (Windows'ta Git Bash/veya WSL) ile
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Listelenen tüm kaynakları oluşturma izinlerine sahip bir abonelik.
- Her modelin kullanılabilirliğini **model/sürümünü/seçilen her bölgedeki SKU'suyla birlikte kontrol edin** ve
  aboneliğinizdeki kotayı kontrol edin. Varsayılanlar örnektir, garanti değildir.
  Başvurun: [model kullanılabilirliği](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Testten sonra silebileceğiniz özel bir kaynak grubu seçin.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Varsayılan konumlar: birincil `eastus2`, ikincil `westus2`, gömme `francecentral`;
değerlendirici varsayılan olarak birincil bölgeyi kullanır; şu parametre `graderLocation` belirtilmedikçe.
`--no-multi-region` ikincil ve gömme hesaplarını atlar;
değerlendirici hesabını atlamaz.

Search, boş olsa bile sağlandığı sürece ücretlendirilir. Container minimum çoğaltma sayıları,
depolama yedekliliği, Cosmos DB istekleri/depolaması, model belirteçleri, Document Intelligence
çağrıları ve günlük alımı/depolaması ek ücrete neden olabilir. Şu yoktur: **sabit veya doğrulanmış bir
aylık toplam**. Tam SKU'ları şu araçta tahmin edin:
[Azure fiyatlandırma hesaplayıcısı](https://azure.microsoft.com/pricing/calculator/) ve
dağıtımdan önce bir bütçe yapılandırın.

### Dağıtım modları

Bu ayarlar kaynak boyutlarıdır, **üretim veya SLA sertifikaları değildir**:

| Mod | Sohbet / mini / gömme / değerlendirici kapasite birimleri | Yönlendirici çoğaltmaları | Ön uç çoğaltmaları | Search katmanı | Depolama |
|---|---|---|---|---|---|
| asgari | 10 / 10 / 20 / 5 | 0–3 | 1–2 | temel, 1 çoğaltma | Standard_LRS |
| standart | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standart, 1 çoğaltma | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 çoğaltma | Standard_GRS |

Model kapasite birimleri modele özgüdür;/SKU'ya bağlıdır; bunları genel TPM
garantisi olarak toplamayın. Premium, Container Apps için bölge yedekliliğini etkinleştirmez: bunun için
ek ağ tasarımı gerekir. Basic Search, hizmet
sınırlarına tabi olmak üzere vektör aramasını destekler; vektörlerle doğası gereği uyumsuz değildir.

## 🚀 Hızlı Dağıtım

Önce `azuredeploy.json` ve `azuredeploy.parameters.json` gözden geçirin. Komutlar
aşağıda **ücretli Azure kaynakları oluşturur;**; çevrimdışı denetimler değildir.

Depo kök dizininden:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Betik, kendi dizinine göreli yollar kullanır; oturum açma durumunu/araçları ve/bağımsız değişkenleri
denetler, yoksa kaynak grubunu oluşturur, dağıtımı doğrular, kaynakları sağlar ve
gizli olmayan çıktıları gösterir. Şunlar `jq`gerekmez: veri doldurma, gizli bilgi alma veya
dağıtım sonrası uygulama kurulumu; bunlar gerçekleştirilmez.

Betiğin varsayılan komut satırı değerleri,
parametre dosyasındaki ilgili değerlerin üzerine yazar. İkincil/üçüncül
bölgeler gibi ayarlar için parametre dosyasını düzenleyin; isteğe bağlı parametre geçersiz kılmaları gerekiyorsa doğrudan CLI dağıtımını kullanın:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Sağlama 15–45 dakika veya daha uzun sürebilir ve bölgesel kotalar ya da
model yaşam döngüsü kısıtlamaları nedeniyle başarısız olabilir. Körü körüne yeniden denemeyin: önce başarısız işlemi inceleyin.

## Yapılandırma seçenekleri

| Parametre | Şablondaki varsayılan | Anlamı |
|---|---|---|
| `projectName` | Gerekli (`retail` parametre dosyasında) | 3–10 küçük harf/rakam |
| `location` | Kaynak grubu konumu | Birincil bölge (`eastus2` parametre dosyasında) |
| `secondaryLocation` | `westus2` | Mini model hesabı bölgesi |
| `tertiaryLocation` | `francecentral` | Gömme hesabı bölgesi |
| `graderLocation` | Birincil bölge | Bağımsız değerlendirici hesabı bölgesi |
| `environmentName` | `dev` | `dev`, `staging`, veya `prod`; yalnızca ad, güvenlik güçlendirme anahtarı değil |
| `deploymentMode` | `standard` | SKU/kapasite seçimi |
| `enableMultiRegion` | `true` | İkincil ve gömme hesaplarını ekle |
| `enableMonitoring` | `true` | Insights'ı ekle/çalışma alanı ve ortam günlük toplama |
| `enableSecurity` | `true` | Yalnızca RBAC etkin boş kasa oluştur |

Yanıltıcı `openAiApiVersion` parametresi kaldırıldı: veri düzlemi API sürümü,
ARM kaynak sürümlerini veya model sürümlerini denetlemez. Model adı/sürüm çiftleri
şurada `variables.modelDeployments`bulunur; bunları dağıtım SKU'suyla birlikte kontrol edin.

## Sağlamayı doğrulama

Betiğin çıktısındaki dağıtım adını kullanın veya `az deployment group list`.
Yukarıdaki doğrudan dağıtım için:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Beklenen: dağıtım durumu `Succeeded`. Başarısızlık durumunda işlem hata
ayrıntılarını inceleyin. Kaynak listesi çıktısı, sağlama durumunun güvenilir bir denetimi değildir.

Yer tutucuyu test edin: **kök**, var olmayan bir aracı uç noktası değil:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Beklenen: HTTP 200 hello-world sayfası, **sohbet yanıtı değil**. HTTP hatası
başarılı doğrulama sayılmaz.

Gerçek birincil model çıkarımını test etmek için (ücretlidir):

```bash
OPENAI_ENDPOINT=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.openAiEndpointPrimary.value -o tsv)
OPENAI_NAME=$(az cognitiveservices account list -g "$RG" \
  --query "[?kind=='OpenAI' && contains(name, '-openai-primary-')].name | [0]" -o tsv)
OPENAI_KEY=$(az cognitiveservices account keys list -g "$RG" -n "$OPENAI_NAME" \
  --query key1 -o tsv)
curl --fail-with-body \
  "${OPENAI_ENDPOINT%/}/openai/deployments/gpt-4.1-chat/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" -H "api-key: $OPENAI_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello"}],"max_tokens":20}'
unset OPENAI_KEY
```

Beklenen: şu değerleri içeren JSON: `choices` ve `usage`. Dağıtım adı
`gpt-4.1-chat`olup, temel alınan model adı değildir `gpt-4.1`.

## 🔧 Dağıtım Sonrası: Sonraki Adımlar

Bu, **geliştirme iş listesi**, olup tamamlanmış bir alıştırma değildir:

1. Kimlik doğrulamalı müşteri/envanter aracılarını ve yönlendirici sözleşmesini uygulayın.
2. Ön ucu uygulayın ve yapılandırmasını doğrulayın.
3. Bir arama dizini oluşturup, boyutu/sizin
   gömme modelinize uygun bir profille doldurun; belge hatalarını ve güncellemelerini yönetin.
4. Bir kayıt defteri oluşturun ve görüntü çekme kimliği/izinlerini yapılandırın.
5. Gerçek görüntüler oluşturup gönderin. Test etmeden önce Container App giriş bağlantı noktalarını ve yoklamalarını,
   bu görüntülerle eşleşecek şekilde değiştirin; buradaki 80 numaralı bağlantı noktası yer tutuculara aittir.
6. Gizli bilgileri veya yönetilen kimlikleri ve kapsamı belirlenmiş veri düzlemi rollerini yapılandırın. Olmayan
   gizli bilgi adlarına başvurmayın: bu şablon uygulama gizli bilgisi oluşturmaz.
7. Uygulamaları izleyin, uyarıları yapılandırın, hata/kurtarma ve değerlendirme
   sonuçlarını temsili temel gerçeklik verileri ve insan incelemesiyle sınayın.

Tasarım sınırları için [mimari planına](../retail-scenario.md) bakın.

## Sorun giderme ve güvenlik sınırları

- **Model kullanılamıyor:** Modeli,/sürümünü,/SKU'yu, bölgeyi ve abonelik kotasını doğrulayın;
  betik model kataloğu için ön denetim yapmaz.
- **İzleme devre dışı:** ortam günlüklerinin hedefi `none`olup,
  geçersiz ve boş bir Log Analytics yapılandırması değildir.
- **Yalnızca yer tutucular:** `/chat`, aracı değerlendirmesi ve dosya alımı mevcut değildir.
- **Ağ/ve kimlik:** için genel uç noktalar ve yerel kimlik doğrulama etkindir.
  Key Vault için RBAC'yi etkinleştirmek, tek başına rol atamaları veya kimlikler oluşturmaz.
- **Üretim için:** kimlik doğrulama, kapsamı belirlenmiş kimlikler, gizli bilgi yönetimi,
  uygun olduğunda özel ağ, kullanılabilirlik tasarımı ve operasyonel testler ekleyin.
  Tek başına çok bölgeli model hesapları yük devretme sağlamaz.

## Temizleme

Burada AZD projesi yoktur; `azd down` temizleme komutu değildir.
Grubun yalnızca öğrenme kaynaklarınızı içerdiğini kontrol ettikten sonra:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Silme işlemi tamamlandıktan sonra beklenen: `false`. Key Vault ve Cognitive Services
geçici silinmiş kaynaklar adlarını koruyabilir; kalıcı silme için uygun izinler gerekir.
Gecikmeli kullanım ücretleri için Cost Management'ı kontrol edin.

[Sorun bildirin](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->