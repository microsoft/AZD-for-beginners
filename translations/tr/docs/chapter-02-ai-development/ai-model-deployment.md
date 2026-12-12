# Azure Developer CLI ile Yapay Z zekâ Modeli Dağıtımı

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [AZD Yeni Başlayanlar İçin](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Odaklı Geliştirme
- **⬅️ Önceki**: [Yapay Zekâ Aracıları](agents.md)
- **➡️ Sonraki**: [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

Bu kılavuz, model seçiminden üretim dağıtım kalıplarına kadar her şeyi kapsayan, AZD şablonları kullanarak yapay zekâ modellerini dağıtmaya yönelik kapsamlı yönergeler sunar.

> **Sürüm incelemesi (2026-11-04):** İlgili CLI değişiklikleri şu kaynakla karşılaştırılarak incelendi: `azd` `1.37.2`; model kullanılabilirliği, sürümleri ve kotalar bölgeye ve aboneliğe bağlı olmaya devam eder. `azd deploy --timeout <seconds>` hizmet dağıtım penceresini belirler; aracının etkinleştirileceğini garanti etmez. Şunlara bakın: [geçerli sürüm notları ve yapay zekâ geçiş kılavuzu](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Model yenilemesi (2026-12-10):** Aşağıdaki örneklerde katalogda doğrulanmış GA modelleri kullanılır;
> artık şu şekilde etiketlenen GPT-4.1 sürümleri kullanılmaz: `Legacy`. Yaşam döngüsünü kontrol edin **ve** SKU/kotası
> her dağıtımdan önce; eski, kullanımdan kaldırılmış ve süresi dolmuş sürümleri hariç tutun. Parolasız eksiksiz bir proje ve geçerli v1 istemcisi için
> kullanın:
> [yerel sohbet örneği](../../examples/azure-openai-chat/README.md).

## İçindekiler

- [Model Seçim Stratejisi](#model-selection-strategy)
- [Yapay Zekâ Modelleri için AZD Yapılandırması](#azd-configuration-for-ai-models)
- [Dağıtım Kalıpları](#deployment-patterns)
- [Model Yönetimi](#model-management)
- [Üretimle İlgili Hususlar](#production-considerations)
- [İzleme ve Gözlemlenebilirlik](#monitoring-and-observability)

## Model Seçim Stratejisi

### Microsoft Foundry'deki Azure OpenAI Modelleri

Kullanım senaryonuza uygun modeli seçin:

Bicep'te model dağıtımlarını bildirin (aşağıda), rastgele `services.*.config.AZURE_OPENAI_MODELS` ayarlarında değil. AZD, böyle bir ayarı model kaynaklarının listesi olarak yorumlamaz. Bir hizmetin `project` uygulama kaynaklarını gösterir, `infra/` dizinini değil.

Örneklerde `gpt-5.4-mini` sürümü **`2026-03-17`**, `gpt-6.1-sol` sürümü
**`2026-09-29`**, ve ekleme sürümü kullanılır. **`1`**. İnceleme sırasında Doğu ABD 2'de şu şekilde listelenmişlerdi:
`GenerallyAvailable` . Sağlama işleminden önce bölgenizdeki her bir modelin tam sürümünü
ve dağıtım SKU'sunu/hesabınızda doğrulayın.

### Model Kapasitesini Planlama

| Model Türü | Kullanım Senaryosu | Örnek Token Talebi | Maliyetle İlgili Hususlar |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Sohbet, Soru-Cevap | 10.000-50.000 TPM | İş yükünüz için maliyet ve kaliteyi kıyaslayın |
| gpt-6.1-sol | Karmaşık görevler | 20.000-100.000 TPM | Kalite artışlarını token maliyetine göre değerlendirin |
| text-embedding-3-large | Arama, RAG | 30.000-120.000 TPM | Sorgu trafiğinin yanı sıra veri alımını da hesaba katın |
| Whisper | Konuşmayı metne dönüştürme | Ses süresini ve istek sınırlarını temel alarak planlayın | Metin modeli TPM kapasite formülünü uygulamayın |

TPM, dakika başına token anlamına gelir. ARM `sku.capacity` şunları kullanır: **model/SKU'ya özgü birimler**,
ham TPM değerini değil. Modern bir akıl yürütme
modeli için bir birimin her zaman 1.000 TPM anlamına geldiğini varsaymayın. Birim başına TPM ve birim başına RPM değerlerini
[kota belgelerinde](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
doğrulayın. Bu aralıklar örnek talep değerleridir, boyutlandırma önerileri değildir.

## Yapay Zekâ Modelleri için AZD Yapılandırması

### Bicep Şablonu Yapılandırması

Bicep şablonları aracılığıyla model dağıtımları oluşturun:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

Bu, kaynak grubu kapsamındaki bir **geliştirme altyapısı örneğidir;**, eksiksiz bir AZD uygulama şablonu değildir. Hesap, genel ağ erişimine izin verir ve arayanlar için Entra ID/RBAC kimlik doğrulaması (`Cognitive Services OpenAI User` gerektirir). Üretim ortamı, Bölüm 8'de açıklanan özel uç nokta, DNS ve uygulama bağlantısını gerektirir. AZD ayrıca bir ana şablon/parametre eşlemesi ve uygulama barındırma kaynaklarına ihtiyaç duyar; eksiksiz dağıtım için çalışan bir örnek kullanın.

### Ortam Değişkenleri

Uygulama ortamınızı yapılandırın:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Bunlar uygulama tarafından tanımlanan adlardır; bunları ana makine yapılandırmanıza bağlayın. Aşağıdaki sistem durumu denetiminde kullanılan Azure OpenAI v1 uç noktası, tarihli `api-version` sorgu parametresini gerektirmez; eski `AzureOpenAI` istemciler gerektirir, bu nedenle uygulamanızın kullandığı API neslini izleyin.

## Dağıtım Kalıpları

### Kalıp 1: Tek Bölgeli Dağıtım

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

Şunlar için uygundur:
- Geliştirme ve test
- Tek pazara yönelik uygulamalar
- Maliyet optimizasyonu

### Kalıp 2: Çok Bölgeli Dağıtım

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

Atlanan hesap özelliklerinde/SKU belirtilmelidir; bu parça yazıldığı hâliyle dağıtılamaz. Her hesapta modeller dağıtın ve yönlendirme/yük devretme ve veri yerleşimi denetimlerini ayrıca uygulayın.

Şunlar için uygundur:
- Küresel uygulamalar
- Yüksek kullanılabilirlik gereksinimleri
- Yük dağıtımı

### Kalıp 3: Hibrit Dağıtım

Microsoft Foundry Modellerini diğer yapay zekâ hizmetleriyle birleştirin:

Aşağıdaki parçalar, adların ve `location` bunları içeren şablon tarafından sağlandığını varsayar.

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## Model Yönetimi

### Sürüm Denetimi

Model sürümlerini uygulamanızın yapılandırmasında veya IaC'nizde izleyin. Bu JSON, **uygulama tarafından tanımlanan bir örnektir;**, yerleşik bir AZD model şeması değildir; yedek seçeneği açıkça uygulanıp dağıtılmalıdır:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### Model Güncellemeleri

Salt okunur bir kullanılabilirlik denetimi için AZD kancası kullanın, ardından IaC'yi güncelleyip sağlayın:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Çalıştırın `azd up` **kancanın dışında** değiştirilen model altyapısını uygulamak ve kodu dağıtmak için. Asla `azd deploy` komutunu bir `predeploy` kancasından çağırmayın: aynı kancayı yinelemeli olarak tetikler. `azd deploy --timeout 1800` bir uygulama dağıtımının zaman aşımı süresini uzatır; Bicep kaynaklarını güncellemez.

### A/B Testi

Aşağıdaki örnek kaynak, bir dağıtım adı ve kapasite seçer; **tek bir** dağıtım oluşturur, A/B testi oluşturmaz. Gerçek bir deney için iki ayrı dağıtım kaynağı sağlayın, isteklerin belirli bir bölümünü her birine yönlendirin ve kaliteyi, gecikmeyi ve maliyeti karşılaştırın. Şunu varsayar: `openAi` hesap örneğinden:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## Üretimle İlgili Hususlar

### Kapasite Planlaması

Kullanım düzenlerine göre gereken kapasiteyi hesaplayın:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

Beklenen çıktı: `Required capacity: 9100 TPM`. Seçilen modelin/SKU'sunun belgelenmiş
birim başına TPM değerine bölün, yukarı yuvarlayın ve istenen çıktı bütçesi de dâhil olmak üzere RPM ile hizmet hız sınırı tahminini doğrulayın.
Bu tahmin, kısıtlamayla karşılaşılmayacağını garanti etmez.

### Otomatik Ölçeklendirme Yapılandırması

Container Apps için otomatik ölçeklendirmeyi yapılandırın:

**Kısmi kaynak;:** ayarları konum, yönetilen ortam, kapsayıcı görüntüsü, kaynaklar ve giriş içeren eksiksiz bir Container App ile birleştirin. Çoğaltmaları ölçeklendirmek model kotasını artırmaz. `template.scale` ayarlarını

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### Maliyet Optimizasyonu

Maliyet denetimleri uygulayın:

**Örnek bütçe kaynağında:** şunu tanımlayın: `budgetStartDate` geçerli ayın UTC saat dilimindeki ilk günü olarak (örneğin, `2026-11-01T00:00:00Z` bu inceleme için); ayrıca iletişim adresini değiştirin. Başlangıç tarihi, hizmetin geçerli tarih kısıtlamalarını karşılamalıdır. Bütçeler, gecikmeli faturalandırma verileri üzerinden uyarı verir; harcamayı durdurmaz.

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## İzleme ve Gözlemlenebilirlik

### Application Insights Entegrasyonu

Yapay zekâ iş yükleri için izlemeyi yapılandırın:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

Kaynak parçası şunların mevcut olduğunu varsayar: `applicationInsightsName`, `location`ve mevcut bir `logAnalyticsWorkspace`. İzleme kaynaklarını sağlar ancak uygulamayı enstrümante etmez veya özel ölçümler oluşturmaz.

### Özel Ölçümler

Yapay zekâya özgü ölçümleri izleyin:

Desteklenen [Azure Monitor OpenTelemetry dağıtımını](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)eski `applicationinsights` Python SDK yerine kullanın. Şunu yükleyin: `azure-monitor-opentelemetry`, yapılandırın `APPLICATIONINSIGHTS_CONNECTION_STRING`ve başlangıçta bir kez başlatın:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

Bu örnek, öznitelik yayımını gösterir; gerçek model çağrısı enstrümantasyonunu değil. Süresini ölçmek için gerçek isteği bir span içine alın; şunu inceleyin: `dependencies`/`traces` Application Insights'ta. Hassas veriler içeren istemleri, yanıtları, anahtarları veya ham özel durum iletilerini göndermeyin.

### Sistem Durumu Denetimleri

Yapay zekâ hizmeti sistem durumu izlemesini uygulayın:

Şunu yükleyin: `fastapi`, `uvicorn`, `httpx`ve `azure-identity`. Uç noktayı yukarıdaki/dağıtım değişkenlerine ayarlayın ve arayana şunu verin: `Cognitive Services OpenAI User`. Bu **hazır olma araştırması** Entra ID ile Azure OpenAI v1 veri düzlemini kullanır; ücretlendirilen bir model çağrısı yapar. Şununla çalıştırın: `uvicorn health:app` şu adla kaydettikten sonra: `health.py`. Ayrı ve hafif bir canlılık denetimi kullanın; hazır olma sonuçlarını hız sınırına tabi tutup/önbelleğe alın ve erişim denetimleri olmadan bu yolu herkese açık hâle getirmeyin.

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

Beklenen: `GET /health/ai-models` şunu döndürür: `200 {"status":"healthy"}` yapılandırılan sohbet dağıtımı kullanılabilir olduğunda; aksi hâlde `503` üst hizmete ilişkin ayrıntıları açıklamadan döndürür. Dağıtımları listelemek bir yönetim düzlemi işlemidir ve geçerli bir veri düzlemi sistem durumu denetimi değildir.

## Sonraki Adımlar

1. **Şunu inceleyin: [Microsoft Foundry Entegrasyon Kılavuzu](microsoft-foundry-integration.md)** hizmet entegrasyonu kalıpları için
2. **Şunu tamamlayın: [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md)** uygulamalı deneyim kazanmak için
3. **Şunu uygulayın: [Üretim Yapay Zekâ Uygulamaları](../chapter-08-production/production-ai-practices.md)** kurumsal dağıtımlar için
4. **Şunu keşfedin: [Yapay Zekâ Sorun Giderme Kılavuzu](../chapter-07-troubleshooting/ai-troubleshooting.md)** yaygın sorunlar için

## Kaynaklar

- [Microsoft Foundry Modelleri Model Kullanılabilirliği](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps Ölçeklendirmesi](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Yapay Zekâ Modeli Maliyet Optimizasyonu](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [AZD Yeni Başlayanlar İçin](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Odaklı Geliştirme
- **⬅️ Önceki**: [Yapay Zekâ Aracıları](agents.md)
- **➡️ Sonraki**: [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->