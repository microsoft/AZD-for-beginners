# Perakende Çoklu Aracı Altyapı İskeleti

**Gelişmiş mimari örneği — çalışan bir çoklu aracılı uygulama değildir.**

[Kurs ana sayfası](../../README.md) ·
[5. Bölüm](../../docs/chapter-05-multi-agent/README.md) ·
[Mimari planı](../retail-scenario.md)

## Bu dağıtım neleri içeriyor?

Bu dizinde bir ARM şablonu, parametreler ve bir Bash dağıtım betiği bulunur.
Bir **yoktur `azure.yaml` veya perakende uygulaması kaynak kodu**.

| Kaynak | Sağlama sonrasındaki gerçek durum |
|---|---|
| Birincil Azure OpenAI hesabı | `chat` kullanarak dağıtım `gpt-6.1-sol` sürümü `2026-09-29`, `GlobalStandard` |
| İkincil OpenAI hesabı (isteğe bağlı) | `inventory` dağıtım, model `gpt-5.4-mini` sürümü `2026-03-17`, `GlobalStandard` |
| Embeddings hesabı (isteğe bağlı) | `embedding` dağıtım, `text-embedding-3-small` sürümü `1`, `GlobalStandard`; indeksleme işlem hattı yok |
| Grader OpenAI hesabı | `grader` dağıtım, model `gpt-6.1-sol` sürümü `2026-09-29`, `GlobalStandard`; değerlendirici yok |
| AI Search | Boş hizmet; indeks veya belge yok |
| Depolama | Boş `documents` ve `uploads` blob kapsayıcıları |
| Cosmos DB | Sunucusuz hesap, `chathistory` veritabanı, `conversations` şuna göre bölümlenmiş kapsayıcı `/userId`, öğe TTL'si 30 gün |
| Container Apps | Yönlendirici ve ön uç birlikte çalışır `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 80 numaralı bağlantı noktasında |
| Key Vault (isteğe bağlı) | RBAC etkin, boş kasa; **gizli dizi veya rol ataması yok** |
| Application Insights / Log Analytics (isteğe bağlı) | Kaynaklar ve ortam günlüklerinin toplanması; özel uygulama enstrümantasyonu, uyarılar veya panolar yok |
| Document Intelligence | S0 hesabı; belge işleme iş akışı yok |

Eski Bing Search v7, 11 Ağustos 2025'te kullanımdan kaldırıldı ve **sağlanmıyor**.
Yerine geçen bir web tabanlı veri entegrasyonu uygulanmamıştır.

**Dahil değildir:** müşteri/envanter aracıları, yönlendirici `/chat` API, ön uç sohbet arayüzü,
arama şeması veya alma betikleri, Azure Container Registry, özel uç noktalar,
yönetilen kimlikler, RBAC atamaları, otomatik yük devretme, Front Door, red-team
tarayıcısı, değerlendirme CLI'si, kimlik doğrulama veya CI/CD.

ARM başarı iletisi yalnızca kaynakların sağlandığını doğrular. Şunları onaylamaz:
uygulama işlevselliği, güvenlik, kullanılabilirlik veya üretime hazır olma durumu.

## Ön koşullar ve maliyetler

- Bash (Windows'ta Git Bash/WSL) ve
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, salt okunur model yaşam döngüsü için `python3`olarak kullanılabilir/SKU/kotasını
  önceden denetler. Yalnızca Python'un standart kitaplığını kullanır.
- Listelenen tüm kaynakları oluşturma iznine sahip bir abonelik.
- Her modelin **sürümünün/SKU'sunun/seçilen her bölgedeki kullanılabilirliğini** ve
  aboneliğinizin kotasını denetleyin. Varsayılanlar örnektir, garanti değildir.
  Başvurun: [model kullanılabilirliği](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Test sonrasında silebileceğiniz özel bir kaynak grubu seçin.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Varsayılan konumlar: birincil `eastus2`, ikincil `westus3`, embeddings `francecentral`;
sağlayıcı, aksi belirtilmedikçe birincil bölgeyi kullanır `graderLocation` belirtilmişse.
`--no-multi-region` ikincil ve embeddings hesaplarını atlar;
grader hesabını atlamaz.

Search, boş olsa bile sağlandığı süre boyunca ücretlendirilir. Container'ın minimum çoğaltma sayısı,
depolama yedekliliği, Cosmos DB istekleri,/depolama, model belirteçleri, Document Intelligence
çağrıları ve günlük alımı/depolaması ek ücret getirebilir. Sabit veya doğrulanmış bir **aylık toplam
yoktur**. Tam SKU'ları şu araçta tahmin edin:
[Azure fiyatlandırma hesaplayıcısı](https://azure.microsoft.com/pricing/calculator/) ve
dağıtımdan önce bir bütçe yapılandırın.

### Dağıtım modları

Bu ayarlar kaynak boyutlarını belirtir; **üretim veya SLA sertifikalarını değil**:

| Mod | Sohbet / mini / embedding / grader kapasite birimleri | Yönlendirici çoğaltmaları | Ön uç çoğaltmaları | Search katmanı | Depolama |
|---|---|---|---|---|---|
| minimum | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 çoğaltma | Standard_LRS |
| standart | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 çoğaltma | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 çoğaltma | Standard_GRS |

Model kapasite birimleri, model/SKU'suna özeldir; evrensel bir TPM
garantisi olarak toplanmamalıdır. Premium, Container Apps için bölge yedekliliğini etkinleştirmez: bunun için
ek ağ tasarımı gerekir. Basic Search vektör aramayı destekler; hizmet
sınırlamaları geçerlidir; vektörlerle doğası gereği uyumsuz değildir.

`GlobalStandard` işleme, hesabın bölgesiyle sınırlı değildir. Veri yerleşimi
gereksinimleriniz varsa desteklenen bölgesel bir/data-zone SKU'su seçin ve kullanmadan önce
dağıtımı ve buna karşılık gelen ön denetimleri güncelleyin.

## 🚀 Hızlı Dağıtım

Önce `azuredeploy.json` ve `azuredeploy.parameters.json` gözden geçirin. Aşağıdaki komutlar
faturalandırılabilir Azure kaynakları **oluşturur;**; bunlar çevrimdışı denetimler değildir.

Depo kök dizininden:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Betik kendi dizinine göreli yollar kullanır, oturum açma durumunu denetler,/araçları/bağımsız değişkenleri,
bölgesi için genel kullanıma sunulduğu listelenmeyen modelleri reddeder/SKU'yu denetler,
toplam model kapasitesini kullanılabilir kotayla karşılaştırır, yoksa kaynak grubunu
oluşturur, dağıtımı doğrular, kaynakları sağlar ve
gizli olmayan çıktıları gösterir. Hiçbir `jq`veri yükleme, gizli dizi alma veya
dağıtım sonrası uygulama kurulumu gerekmez ya da gerçekleştirilmez.

Şunu kullanın: `--subscription "$SUBSCRIPTION_ID"` paylaşılan Azure CLI varsayılanlarını değiştirmeden
bir aboneliği hedeflemek için. Salt okunur model denetimi için şunu çalıştırın:
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Çevrimdışı regresyonlarını şu komutla çalıştırın:
`python3 -m unittest discover -s . -p "test_*.py"`.

Betikteki varsayılan komut satırı değerleri,
parametreler dosyasındaki karşılık gelen değerleri geçersiz kılar. İkincil ve/üçüncül
bölgeler gibi ayarlar için parametreler dosyasını düzenleyin; istediğiniz parametreleri geçersiz kılmanız gerekiyorsa doğrudan CLI dağıtımını kullanın:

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
model yaşam döngüsü kısıtlamaları nedeniyle başarısız olabilir. Körlemesine yeniden denemeyin: önce başarısız işlemi inceleyin.

## Yapılandırma seçenekleri

| Parametre | Şablondaki varsayılan | Anlamı |
|---|---|---|
| `projectName` | Gerekli (`retail` parametreler dosyasında) | 3–10 küçük harf/rakam |
| `location` | Kaynak grubu konumu | Birincil bölge (`eastus2` parametreler dosyasında) |
| `secondaryLocation` | `westus3` | Mini model hesabı bölgesi |
| `tertiaryLocation` | `francecentral` | Embeddings hesabı bölgesi |
| `graderLocation` | Birincil bölge | Bağımsız grader hesabı bölgesi |
| `environmentName` | `dev` | `dev`, `staging`, veya `prod`; yalnızca ad, güvenlik sağlamlaştırma seçeneği değil |
| `deploymentMode` | `standard` | SKU/kapasite seçimi |
| `enableMultiRegion` | `true` | İkincil ve embeddings hesaplarını ekle |
| `enableMonitoring` | `true` | Insights ekle/çalışma alanı ve ortam günlüklerinin toplanması |
| `enableSecurity` | `true` | Yalnızca RBAC etkin, boş bir kasa oluştur |

Yanıltıcı `openAiApiVersion` parametresi kaldırıldı: bir veri düzlemi API sürümü
ARM kaynak sürümlerini veya model sürümlerini denetlemez. Model adı/ve sürüm eşleşmeleri
şurada bulunur: `variables.modelDeployments`; bunları dağıtım SKU'suyla birlikte denetleyin.

## Sağlamayı doğrulama

Betik çıktısındaki dağıtım adını kullanın veya `az deployment group list`.
Yukarıdaki doğrudan dağıtım için:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Beklenen: dağıtım durumu `Succeeded`. Başarısızlık durumunda işlem hatası
ayrıntılarını inceleyin. Kaynak listesi çıktısı, sağlamanın durumunu güvenilir biçimde doğrulamaz.

Yer tutucu **kök uç noktasını**, mevcut olmayan bir aracı uç noktasını değil, test edin:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Beklenen: HTTP 200 hello-world sayfası, **sohbet yanıtı değil**. Bir HTTP hatası
başarılı doğrulama sayılmaz.

Dört model dağıtımının tümünü **yalnızca sentetik girdilerle** (ücretli olarak),
test etmek için parolasız duman test aracını kullanın. Oturum açmış kimliğinizin çıkarım
rolüne (örneğin **Cognitive Services OpenAI User)**, yeni hesaplarda veya
onlara ayrılmış grupta atanmış olması gerekir. Yönetim düzlemi izni tek başına model
çıkarımı sağlamaz. Şablon bu rolü sizin yerinize atamaz.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Bunu, bu örnek dizininden **çok bölgeli** dağıtımdan sonra çalıştırın. Tek
bölgeli hızlı başlangıç, envanter ve embeddings'i özellikle atlar; bu nedenle
dört dağıtımlı denetimi geçemez. Şunları ayarlayın: `SUBSCRIPTION_ID` ve `RG` gizli tutun;
değerlerini veya dağıtım çıktısını depoya göndermeyin.

Beklenen: tamamlanmış sohbet,/envanter ve/pozitif belirteç kullanımıyla grader denetimleri ve
sonlu, sıfırdan farklı, 1.536 boyutlu iki embedding vektörü. Envanter denetimi
uydurma bir ürün kullanır ve SKU'sunu doğrular. Denetleyici, kısa ömürlü Entra
belirteçlerini bellekte kullanır; API anahtarlarını hiçbir zaman almaz, yönlendirmeleri reddeder ve
uç noktaları, kaynak tanımlayıcılarını, model metnini veya embedding değerlerini yazdırmaz.

Yanıt isteklerinde `store: false`ayarlanır; bu, Azure'un geçerli
hizmet günlüğü veya kötüye kullanım izleme ilkelerini devre dışı bırakmaz. Azure sentetik test
isteklerini alır ve `GlobalStandard` işleme, hesap bölgesinin dışında gerçekleşebilir.
Akıl yürütme belirteçleri çıktı sınırına dahildir; tamamlanmamış bir yanıt
başarılı bir HTTP testi değil, başarısız bir denetimdir. Bunlar dağıtım duman testleridir;
uygulanmış bir aracın, envanter entegrasyonunun, erişim işlem hattının
veya bölgeler arası yük devretmenin kanıtı değildir.

## 🔧 Dağıtım Sonrası: Sonraki Adımlar

Bu, tamamlanmış bir çalışma değil, **bir geliştirme iş listesi**, niteliğindedir:

1. Kimliği doğrulanmış müşteri/envanter aracılarını ve yönlendirici sözleşmesini uygulayın.
2. Ön ucu uygulayın ve yapılandırmasını doğrulayın.
3. Şu boyuta uygun bir/profille arama indeksi oluşturup doldurun:
   embedding modeliniz; belge hatalarını ve güncellemelerini ele alın.
4. Bir kayıt defteri oluşturun ve görüntü çekme kimliği/izinlerini yapılandırın.
5. Gerçek görüntüler oluşturup gönderin. Test etmeden önce Container App giriş bağlantı noktalarını ve yoklamalarını
   bu görüntülere uygun hale getirin; buradaki 80 numaralı bağlantı noktası yer tutuculara aittir.
6. Gizli dizileri veya yönetilen kimlikleri ve kapsamı belirlenmiş veri düzlemi rollerini yapılandırın. Var olmayan gizli dizi adlarına
   başvurmayın: bu şablon uygulama gizli dizileri oluşturmaz.
7. Uygulamaları enstrümante edin, uyarıları yapılandırın, hata/kurtarmayı test edin ve
   sonuçları temsili temel gerçeklerle ve insan incelemesiyle değerlendirin.

Tasarım sınırları için [mimari planına](../retail-scenario.md) bakın.

## Sorun giderme ve güvenlik sınırları

- **Model kullanılamıyor:** modeli/sürümünü/SKU'sunu ve bölgesini birlikte güncelleyin. Betik,
  yaşam döngüsü, SKU veya kota doğrulanamazsa kaynak oluşturulmadan önce durur.
  Doğrudan `az deployment` komutlar, betiğin model ön denetimlerini atlar.
- **Search bölgesel kapasitesi:** `InsufficientResourcesAvailable` ARM doğrulaması başarılı olduktan
  sonra bile kullanılamayabilir. Başarısız dağıtım işlemini inceleyin; model
  kota denetimleri Search kapasitesini ayırmaz. Onaylanmış, desteklenen bir bölge kullanın
  veya yalnızca kapasite değiştikten sonra yeniden deneyin; kısmi test kaynaklarını kaldırın.
- **İzleme devre dışı:** ortam günlüklerinin hedefi `none`değeridir; bu,
  geçersiz ve boş bir Log Analytics yapılandırması değildir.
- **Yalnızca yer tutucular:** `/chat`, aracı değerlendirmesi ve dosya alımı yoktur.
- **Ağ/kimliği:** genel uç noktalar ve yerel kimlik doğrulama etkindir.
  Key Vault için RBAC'yi etkinleştirmek, rol atamaları veya kimlikler oluşturmaz.
- **Üretim için:** kimlik doğrulama, kapsamı belirlenmiş kimlikler, gizli dizi yönetimi,
  uygun yerlerde özel ağ, kullanılabilirlik tasarımı ve operasyonel testler ekleyin.
  Yalnızca çok bölgeli model hesaplarına sahip olmak yük devretme sağlamaz.

## Temizleme

Burada bir AZD projesi yoktur; `azd down` temizleme komutu değildir.
Grubun yalnızca öğrenme kaynaklarınızı içerdiğini doğruladıktan sonra:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Silme tamamlandıktan sonra beklenen: `false`. Key Vault ve Cognitive Services
yumuşak silinen kaynakların adları tutulabilir; kalıcı silme için uygun izinler gerekir.
Gecikmeli kullanım ücretleri için Cost Management'ı denetleyin.

[Sorun bildirin](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->