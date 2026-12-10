# 4. Şablonu yapılandırma

> [!TIP]
> **Bu modülün sonunda şunları yapabileceksiniz:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. Gerçek şablonla başlayın

Şunu açın: [`azure.yaml` Yapay Zekâ Aracılarıyla Başlarken bölümündeki](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) başlattığınız depoda. Üst kaynak şablon bu atölyeden bağımsız olarak değişebilir. Aşağıdaki **alıntı** 4 Kasım 2026 tarihinde kontrol edilmiştir; dosyanın tamamının yerine geçmez:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD projesini tanımlar; `metadata.template` şablon sürümünü kaydeder.
- `requiredVersions.azd` şablonun minimum sürümüdür; eski bir CLI sürümünü kullanmaya devam etmeniz önerisi değildir. Güncel ve desteklenen bir AZD sürümü kullanın.
- `services` uygulama dağıtım hedeflerini tanımlar. Bu şablon, Python API'sini ve ön yüzünü tek bir Container Apps hizmeti olarak dağıtır.
- `project` göreli bir yoldur: `azure.yaml`.
- `remoteBuild` uzak kapsayıcı derlemesi ister. Kimliğinizin yine de gerekli Azure izinlerine sahip olması gerekir.

Şablonun Bicep dosyaları altında `infra/`, yalnızca `services` listesi değil, Microsoft Foundry, model dağıtımları, depolama ve isteğe bağlı AI Search gibi kaynakları tanımlar.

## 2. Yaşam döngüsü kancalarını anlama

Şunu inceleyin: `hooks` bölümünü ve şablonu çalıştırmadan önce başvurulan betikleri inceleyin. İncelenen sürüm şunları içeriyor:

| Kanca | Amaç | Önemli davranış |
|------|---------|--------------------|
| `preup` | Şablon ortamı girdilerini doğrulama `up` iş akışından önce | Platforma özgü kabuk betikleri, hata durumunda iş akışını durdurabilir |
| `postdeploy` | Uygulama dağıtımından sonra şablona özgü kurulum işlemlerini çalıştırma | Şunu inceleyin: `continueOnError` ve betik çıktısını; başarılı bir dağıtım, tüm kurulum görevlerinin başarıyla tamamlandığını kanıtlamaz |

Bu sürümde **yoktur** önceki atölye materyallerinde gösterilen eski `postprovision` / `write_env` kancası. Artık mevcut olmayan betiklere yönelik kanca referanslarını kopyalamayın.

Kanca anahtarları yaşam döngüsü olaylarını seçer; `posix` ve `windows` platform uygulamalarını seçer. `shell`, `run`, `interactive`, ve `continueOnError` yürütmeyi denetler. Bunlar izinlerinizle çalıştırılan yürütülebilir betiklerdir; bu nedenle tıpkı uygulama kodunu inceler gibi bunları da inceleyin.

Yaşam döngüsünün tamamı için [AZD kancaları belgelerine](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) bakın.

## 3. Ortam girdilerini altyapıya kadar izleme

Bu komutları başlatılmış örnek depodan çalıştırın:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

Şunu inceleyin: `infra/main.parameters.json` şablonun gerçekte hangi ortam değişkenlerini kullandığını görmek için. Rastgele bir ad belirlemek `azd env set` bir Azure kaynağını otomatik olarak değiştirmez.

İncelenen varsayılanlar şunları içeriyor:

| Girdi | Varsayılan / amacı |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; kota birimleri modele ve dağıtım türüne bağlıdır |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; veri işleme uygulamaları incelenmediği sürece devre dışı bırakın |

Bunlar örneğe özgü girdilerdir, genel AZD ayarları değildir. Bir model, SKU, kapasite veya konum seçmeden önce [model ve bölge desteği belgelerini](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) ve aboneliğinizin kotasını kontrol edin. Her kapasite birimini dakikada 1.000 belirteç olarak yorumlamayın.

Farklı bir sohbet modeli seçmek için modelin uyumlu **adını, sürümünü, biçimini, SKU'sunu ve kapasitesini birlikte güncelleyin**, şu kılavuzu izleyerek: [örneğe özgü özelleştirme kılavuzu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md). Yalnızca adı değiştirmek, uyumsuz bir sürüme veya dağıtım türüne yol açabilir.

## 4. Laboratuvar: isteğe bağlı arama ve izlemeyi etkinleştirme

> [!WARNING]
> **Bu ayarlar ücretli kaynaklar ekleyebilir**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

Altyapı değişiklikleri için sağlama gerekir; `azd deploy` tek başına yalnızca uygulama hizmetlerini dağıtır. Arama dizinleme ve desteklenen bilgi getirme seçenekleri için [AI Search kılavuzunu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)izleyin. İzleme için [gözlemlenebilirlik kılavuzunu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

izleyin. Gerçek müşteri verilerinde istem/yanıtı içeriği kaydını; gerekli izin, erişim denetimleri, saklama ilkesi ve veri maskeleme olmadan etkinleştirmeyin.

## 5. Mevcut kaynaklar ve CI/CD

Bir Foundry projesini yeniden kullanmak için örneğin [mevcut kaynaklara ilişkin talimatlarını](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)izleyin. Şunu ayarlamak: `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` dağıtım yolunu değiştirir; bu senaryoda şablon, Application Insights veya AI Search kaynaklarını sizin için oluşturmaz. Bağımlılıkları, rol atamalarını ve model dağıtımlarını açıkça doğrulayın.

Şu bölüm: `pipeline.variables` oluşturulan bir işlem hattına aktarılan değerleri denetler; bir gizli bilgi deposu değildir ve Azure kaynakları oluşturmaz. Uygulamada yönetilen kimliği, CI/CD için de OIDC'yi tercih edin. AZD ortam dosyaları düz metindir ve depoya gönderilmemelidir.

AZD, güvenilir ve yerel olarak hazırlanmış bir dotenv dosyasının içe aktarılmasını destekler:

```bash
azd env set --file .env
```

İçe aktarmadan önce bu dosyayı inceleyin ve gizli bilgiler içeren ortam dosyalarını paylaşılan terminallerde veya CI günlüklerinde yazdırmayın.

## 6. Bilginizi sınayın

- Uygulamayı hangi `azure.yaml` hizmeti dağıtır?
- Değiştirdiğiniz her değeri hangi altyapı parametresi kullanıyor?
- Hangi değişiklikler yalnızca dağıtım değil, sağlama gerektirir?
- Seçilen bölge ve abonelik modeli ve kotayı destekliyor mu?
- Tüm kurulum kancaları başarıyla çalıştı mı ve dağıtılan uygulamanın davranışını doğrulayabiliyor musunuz?

Şuraya geçin: [Şablonu özelleştirme](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->