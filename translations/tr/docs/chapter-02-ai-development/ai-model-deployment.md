# Azure Developer CLI ile Yapay Zekâ Modeli Dağıtımı

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Öncelikli Geliştirme
- **⬅️ Önceki**: [Yapay Zekâ Ajanları](agents.md)
- **➡️ Sonraki**: [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

Bu kılavuz, model seçiminden üretim dağıtım örüntülerine kadar her konuyu kapsayarak AZD şablonlarını kullanarak yapay zekâ modellerini dağıtmaya yönelik kapsamlı yönergeler sunar.

> **Sürüm incelemesi (2026-11-04):** İlgili CLI değişiklikleri şu kaynakla karşılaştırılarak incelendi: `azd` `1.37.2`; model kullanılabilirliği, sürümler ve kota bölgeye ve aboneliğe bağlı olmaya devam eder. `azd deploy --timeout <seconds>` hizmet dağıtım penceresini belirler; aracının etkinleştirileceğini garanti etmez. Bkz. [geçerli sürüm notları ve yapay zekâ geçiş kılavuzu](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## İçindekiler

- [Model Seçim Stratejisi](#model-selection-strategy)
- [Yapay Zekâ Modelleri için AZD Yapılandırması](#azd-configuration-for-ai-models)
- [Dağıtım Örüntüleri](#deployment-patterns)
- [Model Yönetimi](#model-management)
- [Üretimle İlgili Hususlar](#production-considerations)
- [İzleme ve Gözlemlenebilirlik](#monitoring-and-observability)

## Model Seçim Stratejisi

### Microsoft Foundry'deki Azure OpenAI Modelleri

Kullanım senaryonuza uygun modeli seçin:

Model dağıtımlarını Bicep içinde tanımlayın (aşağıda), rastgele `services.*.config.AZURE_OPENAI_MODELS` ayarlarında değil. AZD, böyle bir ayarı model kaynaklarının listesi olarak yorumlamaz. Bir hizmetin `project` uygulama kaynağına işaret eder; `infra/` dizinine değil.

Örneklerde yayımlanmış olan `gpt-4.1-mini` sürüm **`2025-04-14`** ve ekleme sürümü kullanılır **`1`**. Model sürümünün ve dağıtım SKU'sunun hedef bölgenizde desteklendiğini doğrulayın/sağlamadan önce hesabınızda.

### Model Kapasitesi Planlaması

| Model Türü | Kullanım Senaryosu | Örnek Token Talebi | Maliyetle İlgili Hususlar |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | Sohbet, Soru-Cevap | 10.000-50.000 TPM | İş yükünüz için maliyeti ve kaliteyi kıyaslayın |
| gpt-4.1 | Karmaşık görevler | 20.000-100.000 TPM | Kalite kazanımlarını token maliyetine göre değerlendirin |
| text-embedding-3-large | Arama, RAG | 30.000-120.000 TPM | Sorgu trafiğinin yanı sıra veri alımını da hesaba katın |
| Whisper | Konuşmadan metne | Ses süresine ve istek sınırlarına göre plan yapın | Metin modeli TPM kapasite formülünü uygulamayın |

TPM, dakika başına token anlamına gelir. Bu Standart metin dağıtımlarında ARM `sku.capacity` şu birimlerle **1.000 TPM'lik birimler**, tek tek TPM kapasitesi değil (kapasite `10` 10.000 TPM anlamına gelir). RPM/TPM oranları modele/ve dağıtım türüne göre değişir; her iki sınırı da şu kaynaktan doğrulayın: [kota belgeleri](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). Bu aralıklar örnektir, boyutlandırma önerisi değildir.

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
    name: 'gpt-4.1-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
    sku: {
      name: 'Standard'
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

Bu, kaynak grubu kapsamındaki bir **geliştirme altyapısı örneğidir**, ve eksiksiz bir AZD uygulama şablonu değildir. Hesap genel ağ erişimine izin verir ve çağıranlar için Entra ID/RBAC kimlik doğrulaması (`Cognitive Services OpenAI User` gerektirir). Üretim ortamı, Bölüm 8'de açıklanan özel uç noktayı, DNS'yi ve uygulama bağlantısını gerektirir. AZD ayrıca bir ana şablonun/parametre eşlemesine ve uygulama ana bilgisayarı kaynaklarına ihtiyaç duyar; tam dağıtım için çalışan bir örnek kullanın.

### Ortam Değişkenleri

Uygulama ortamınızı yapılandırın:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Bunlar uygulama tarafından tanımlanan adlardır; bunları ana makine yapılandırmanıza bağlayın. Aşağıdaki durum denetiminde kullanılan Azure OpenAI v1 uç noktası, tarihli `api-version` sorgu parametresini gerektirmez; eski `AzureOpenAI` istemciler gerektirir, bu nedenle uygulamanızın kullandığı API neslini izleyin.

## Dağıtım Örüntüleri

### Örüntü 1: Tek Bölgeli Dağıtım

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-4.1-mini
```

Şunlar için idealdir:
- Geliştirme ve test
- Tek pazara yönelik uygulamalar
- Maliyet optimizasyonu

### Örüntü 2: Çok Bölgeli Dağıtım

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

Atlanan hesap özelliklerinin/SKU değeri belirtilmelidir; bu parça yazıldığı haliyle dağıtılamaz. Her hesapta modeller dağıtın ve yönlendirme/yedekleme ve veri yerleşimi denetimlerini ayrı ayrı uygulayın.

Şunlar için idealdir:
- Küresel uygulamalar
- Yüksek kullanılabilirlik gereksinimleri
- Yük dağıtımı

### Örüntü 3: Hibrit Dağıtım

Microsoft Foundry Modellerini diğer yapay zekâ hizmetleriyle birleştirin:

Aşağıdaki parçalar, adların ve `location` içeren şablon tarafından sağlandığını varsayar.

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

Model sürümlerini uygulamanızın yapılandırmasında veya IaC'de izleyin. Bu JSON, **uygulama tarafından tanımlanmış bir örnektir**, yerleşik bir AZD model şeması değildir; geri dönüş açıkça uygulanıp dağıtılmalıdır:

```json
{
  "models": {
    "chat": {
      "name": "gpt-4.1-mini",
      "version": "2025-04-14",
      "fallback": "gpt-4.1"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### Model Güncellemeleri

Salt okunur bir kullanılabilirlik denetimi için AZD kancası kullanın, ardından IaC'yi güncelleyip dağıtım işlemini gerçekleştirin:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

Çalıştırın `azd up` **dışında** değişen model altyapısını uygulamak ve kodu dağıtmak için kanca. Hiçbir zaman `azd deploy` şunu bir `predeploy` kancanın içinden çağırmayın: aynı kancayı yinelemeli olarak tetikler. `azd deploy --timeout 1800` uygulama dağıtım zaman aşımını uzatır; Bicep kaynaklarını güncellemez.

### A/B Testi

Aşağıdaki örnek kaynak bir dağıtım adı ve kapasitesi seçer; **tek** dağıtım oluşturur, A/B testi oluşturmaz. Gerçek bir deney için birbirinden farklı iki dağıtım kaynağı sağlayın, isteklerin denetimli bir bölümünü her birine yönlendirin ve kaliteyi, gecikmeyi ve maliyeti karşılaştırın. Şu kaynağın mevcut olduğunu varsayar: `openAi` hesap örneğinden:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## Üretimle İlgili Hususlar

### Kapasite Planlaması

Gerekli kapasiteyi kullanım örüntülerine göre hesaplayın:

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

Beklenen çıktı: `Required capacity: 9100 TPM`. 1.000 TPM'lik kapasite birimleriyle, en az şu değere yuvarlayın: `10`, ardından modele özgü RPM'yi ve hizmet hız sınırı tahminini doğrulayın (istenen çıktı bütçesi dahil). Bu token talebi tahmini, hız sınırlamasına takılmayacağınızı garanti etmez.

### Otomatik Ölçeklendirme Yapılandırması

Container Apps için otomatik ölçeklendirmeyi yapılandırın:

**Kısmi kaynak:** şu ayarları `template.scale` konum, yönetilen ortam, kapsayıcı görüntüsü, kaynaklar ve giriş içeren eksiksiz bir Container App ile birleştirin. Çoğaltma sayısını ölçeklendirmek model kotasını artırmaz.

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

**Örnek bütçe kaynağında:** tanımlayın `budgetStartDate` geçerli ayın UTC cinsinden ilk günü olarak (örneğin `2026-11-01T00:00:00Z` bu inceleme için), ve iletişim adresini değiştirin. Başlangıç tarihi, hizmetin geçerli tarih kısıtlarını karşılamalıdır. Bütçeler gecikmeli faturalama verileriyle ilgili uyarılar verir; harcamayı durdurmaz.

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

Kaynak parçası şunların mevcut olduğunu varsayar: `applicationInsightsName`, `location`, ayrıca mevcut bir `logAnalyticsWorkspace`. İzlemeyi sağlar ancak uygulamayı araçlandırmaz veya özel ölçümler oluşturmaz.

### Özel Ölçümler

Yapay zekâya özgü ölçümleri izleyin:

Desteklenen şu bileşeni kullanın: [Azure Monitor OpenTelemetry dağıtımı](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), eski `applicationinsights` Python SDK'sını değil. Şunları yükleyin: `azure-monitor-opentelemetry`, yapılandırın: `APPLICATIONINSIGHTS_CONNECTION_STRING`, ardından başlangıçta bir kez başlatın:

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

Bu örnek, özniteliklerin gönderilmesini gösterir; gerçek model çağrılarının araçlandırılmasını değil. Süresini ölçmek için gerçek isteği bir span içine alın; Application Insights'ta şunu inceleyin: `dependencies`/`traces` . İstemleri, yanıtları, anahtarları veya hassas veriler içeren ham özel durum iletilerini göndermeyin.

### Durum Denetimleri

Yapay zekâ hizmeti durum izlemesini uygulayın:

Şunları yükleyin: `fastapi`, `uvicorn`, `httpx`, ve `azure-identity`. Uç noktayı ayarlayın/yukarıdaki dağıtım değişkenlerini ve çağırana şu izni verin: `Cognitive Services OpenAI User`. Bu **hazır olma yoklaması** Entra ID ile Azure OpenAI v1 veri düzlemini kullanır; ücretlendirilen bir model çağrısı yapar. Şu komutla çalıştırın: `uvicorn health:app` şu adla kaydettikten sonra: `health.py`. Ayrı, hafif bir canlılık denetimi kullanın; hız sınırına uyun/hazır olma sonuçlarını önbelleğe alın ve erişim denetimleri olmadan bu yolu herkese açık hale getirmeyin.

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
                    "max_completion_tokens": 8,
                },
            )
        response.raise_for_status()
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

Beklenen: `GET /health/ai-models` şunu döndürür `200 {"status":"healthy"}` yapılandırılmış sohbet dağıtımı kullanılabilir olduğunda; aksi halde `503` üst hizmetin ayrıntılarını açığa çıkarmadan. Dağıtımları listelemek bir yönetim düzlemi işlemidir ve geçerli bir veri düzlemi durum yoklaması değildir.

## Sonraki Adımlar

1. **Şu kaynağı inceleyin: [Microsoft Foundry Entegrasyon Kılavuzu](microsoft-foundry-integration.md)** hizmet entegrasyonu örüntüleri için
2. **Şunu tamamlayın: [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md)** uygulamalı deneyim kazanmak için
3. **Şunu uygulayın: [Üretim Yapay Zekâ Uygulamaları](../chapter-08-production/production-ai-practices.md)** kurumsal dağıtımlar için
4. **Şunu keşfedin: [Yapay Zekâ Sorun Giderme Kılavuzu](../chapter-07-troubleshooting/ai-troubleshooting.md)** yaygın sorunlar için

## Kaynaklar

- [Microsoft Foundry Modellerinin Kullanılabilirliği](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI Belgeleri](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps Ölçeklendirmesi](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Yapay Zekâ Modeli Maliyet Optimizasyonu](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 2 - Yapay Zekâ Öncelikli Geliştirme
- **⬅️ Önceki**: [Yapay Zekâ Ajanları](agents.md)
- **➡️ Sonraki**: [Yapay Zekâ Atölyesi Laboratuvarı](ai-workshop-lab.md)
- **🚀 Sonraki Bölüm**: [Bölüm 3: Yapılandırma](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->