# AZD ile Container App dağıtım örnekleri

Bu dizin, kaynak kodu, Dockerfile'lar,
Bicep altyapısı ve `azure.yaml`. Hiçbiri üretim ortamına hazır değildir.

## Bir örnek seçin

| Örnek | Uygulananlar | Ön koşul |
|---|---|---|
| [Basit Flask API'si](../../../../examples/container-app/simple-flask-api) | Tek Python CRUD API'si, bellekte tutulan öğeler, sağlık yoklamaları, HTTP ölçeklendirmesi | Temel CLI ve HTTP bilgisi |
| [İki hizmetli mikro hizmetler](../../../../examples/container-app/microservices) | Node.js ağ geçidi, salt okunur dahili Python ürün hizmeti, telemetri ve ölçeklendirme | Önce tek hizmetli örneği tamamlayın |

Kurulum ve doğrulama dâhil 30–60 dakika ayırın. Azure sağlama süreleri değişiklik gösterebilir.

## Ön koşullar

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) doğrulama komutları için
- Bu kapsayıcı görüntülerini oluşturmak için arka plan hizmeti çalışan Docker
- Kaynak oluşturma izinlerine ve yeterli bölgesel kotaya sahip bir Azure aboneliği
- Kabuk örnekleri için Bash veya eşdeğer PowerShell komutları

```bash
azd version
az version
docker info
azd auth login
az login
```

İki aracın oturum açma oturumları birbirinden ayrıdır. Güncel kararlı bir azd sürümü kullanın; inceleme sırasında yayımlanmış güncel
sürüm 1.37.2'dir. Daha eski asgari sürüm iddiaları bir
uyumluluk garantisi değildir.

## Hızlı başlangıç

Depo kök dizininden:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Beklenen: HTTP 200 ve `"status": "healthy"`. Bir öğe oluşturmak,
okumak, güncellemek ve silmek, ayrıca günlükleri incelemek için örneğin README dosyasını izleyin.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

İlk sağlama işleminde 80 numaralı bağlantı noktasında herkese açık bir hello-world görüntüsü kullanılır. Hizmete özgü
Bicep parametre dosyaları, `azd deploy` bunu oluşturulmuş uygulama görüntüsüyle
ve doğru uygulama bağlantı noktasıyla/yoklamalar (Flask için 8000/ürün hizmeti için, ağ geçidi için 8080).
Bu dosyaları ilgili `azure.yaml` `module` ayarlarla birlikte tutun.

## Yapılandırma: hangi ayar neyi değiştirir

`azure.yaml` kaynak dizinlerini, dilleri, ana makineleri ve dağıtım modüllerini seçer.
Kapsayıcı CPU/belleği, giriş, yoklamalar, çoğaltma sayıları ve ölçeklendirme kuralları
şurada tanımlanır: **Bicep**, rastgele `resources`, `scale`ya da `regions` hizmet özelliklerinde değil.

`azd env set SOME_VALUE ...` bir değeri yerel olarak depolar. Bir parametre, ortam eşlemesi veya kanca bu değeri açıkça kullanmadığı sürece dağıtılmış bir
kaynağı değiştirmez. Bu örneklerde
değerinden, `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`veya azd ortam değerlerindeki özel canary ayarlarından yararlanılmaz.
İlgili Bicep dosyasını düzenleyin ve `azd up` yeniden sağlamak ve dağıtmak için çalıştırın.

Uygulama kaynak kodunu `infra/`. `project` altına koymayın; bu, Dockerfile'ı ve bağımlılık bildirimini içeren kaynak
dizinini göstermelidir.

## İzleme ve maliyetler

- `azd monitor --logs` portal görünümünü açar; terminalde canlı bir günlük akışı değildir.
  Gerçek kaynak adıyla birlikte `az containerapp logs show --follow` kullanın.
- Basit API, Container Apps üzerinden toplanan stdout günlüklerini/Log Analytics'e yazar.
  Sağlanan Application Insights kaynağı otomatik olarak izleme için yapılandırılmaz.
- Mikro hizmetler ağ geçidi Node.js Application Insights SDK'sını kullanır; Python
  hizmeti uygulama günlük izlerini dışa aktarır. Tam Python istek/bağımlılık izleme
  yapılandırılmamıştır.
- Sıfıra ölçeklendirme işlem ücretlerini azaltabilir ancak kayıt defteri ve günlük alımı/depolama maliyetleri
  yine de oluşabilir. Mikro hizmetlerin varsayılan ayarları çoğaltmaları çalışır durumda tutar.
  Bölgeniz ve kullanımınız için tahmininizi
  [Azure fiyatlandırma hesaplayıcısında](https://azure.microsoft.com/pricing/calculator/).

## gelişmiş örüntüler — uygulamaya dâhil değildir

Bunlar tasarım yönlendirmeleridir; ek yerel projeler veya kopyalayıp çalıştırılabilir kod parçacıkları değildir:

- **Kalıcı veriler ve kimlik doğrulama:** bellek içi depoları değiştirin ve
  Microsoft Entra ID kimlik doğrulaması/ile üretim öncesinde yetkilendirme ekleyin.
- **Mavi-yeşil/canary:** Container Apps'in çoklu revizyon modunu, revizyon
  etiketlerini, trafik ağırlıklarını, sağlık doğrulamasını ve geri alma prosedürlerini kullanın.
  Bu örneklerde `deploymentStrategy: canary` azd yapılandırması yoktur.
  Bkz. [revizyon yönetimi](https://learn.microsoft.com/azure/container-apps/revisions).
- **Çok bölgeli:** Bicep'te ayrı ortamlar ve uygulamalar oluşturun; ayrıca
  genel yönlendirme ve veri tutarlılığını tasarlayın. Bir hizmet `regions` listesi, azd'nin bir dağıtım
  mekanizması değildir.
- **Kuyruk çalışanları:** çalışan kaynak kodu ve bağımlılıkları, kuyruk kaynaklarını, veri düzlemi rolleri atanmış bir yönetilen
  kimliği ve kimliği doğrulanmış bir ölçeklendirme kuralını ekleyin. Boş bir
  yolunu `src/worker` kopyalayıp çalıştırılabilir bir proje elde etmeyi beklemeyin.
- **Dapr:** bileşenleri sağlayın, sidecar'ı yapılandırın, uyumlu SDK'yı yükleyin
  ve durum yönetimiyle/pub-sub hata işlemeyi uygulayın.
- **Gizli diziler:** mümkün olduğunda yönetilen kimlik ve rol atamalarını kullanın. Yalnızca
  bir Key Vault oluşturmak, uygulamalara erişim vermez veya gizli dizileri yüklemez.

## Temizleme

Örnek dizininden:

```bash
azd down
```

Silme istemlerini inceleyin ve ayrılmış kaynak grubunun kaldırıldığını doğrulayın.
Ek tasarım ve testler yapmadan bu örnekleri üretim için temel olarak kullanmayın.

[Örnekler dizini](../README.md) · [Kurs ana sayfası](../../README.md) ·
[Container Apps belgeleri](https://learn.microsoft.com/azure/container-apps/) ·
[Sorun bildirin](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->