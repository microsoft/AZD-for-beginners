# Penerapan Model AI dengan Azure Developer CLI

**Navigasi Bab:**
- **📚 Laman Utama Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Semasa**: Bab 2 - Pembangunan Berteraskan AI
- **⬅️ Sebelumnya**: [Ejen AI](agents.md)
- **➡️ Seterusnya**: [Makmal Bengkel AI](ai-workshop-lab.md)
- **🚀 Bab Seterusnya**: [Bab 3: Konfigurasi](../chapter-03-configuration/configuration.md)

Panduan ini menyediakan arahan menyeluruh untuk menggunakan model AI dengan templat AZD, merangkumi segala-galanya daripada pemilihan model hingga corak penerapan pengeluaran.

> **Semakan keluaran (2026-11-04):** Perubahan CLI berkaitan telah disemak berdasarkan `azd` `1.37.2`; ketersediaan model, versi dan kuota masih bergantung pada rantau dan langganan. `azd deploy --timeout <seconds>` mengawal tetingkap penerapan perkhidmatan, bukan jaminan pengaktifan ejen. Lihat [nota keluaran semasa dan panduan migrasi AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Penyegaran model (2026-12-10):** Contoh di bawah menggunakan model GA yang disahkan dalam katalog,
> bukan versi GPT-4.1 yang kini dilabelkan `Legacy`. Semak kitar hayat **dan** SKU/kuota sebelum
> setiap penerapan; kecualikan versi lama, usang dan dihentikan. Untuk projek tanpa kata laluan yang lengkap dan klien v1 semasa, gunakan
> contoh sembang setempat
> [contoh sembang setempat](../../examples/azure-openai-chat/README.md).

## Jadual Kandungan

- [Strategi Pemilihan Model](#model-selection-strategy)
- [Konfigurasi AZD untuk Model AI](#azd-configuration-for-ai-models)
- [Corak Penerapan](#deployment-patterns)
- [Pengurusan Model](#model-management)
- [Pertimbangan Pengeluaran](#production-considerations)
- [Pemantauan dan Kebolehcerapan](#monitoring-and-observability)

## Strategi Pemilihan Model

### Model Azure OpenAI dalam Microsoft Foundry

Pilih model yang sesuai untuk kes penggunaan anda:

Isytiharkan penerapan model dalam Bicep (di bawah), bukan dalam `services.*.config.AZURE_OPENAI_MODELS` tetapan sewenang-wenangnya. AZD tidak mentafsir tetapan sedemikian sebagai senarai sumber model. Sesuatu perkhidmatan `project` merujuk kepada kod sumber aplikasi, bukan `infra/` direktorinya.

Contoh ini menggunakan `gpt-5.4-mini` versi **`2026-03-17`**, `gpt-6.1-sol` versi
**`2026-09-29`**, dan versi pembenaman **`1`**. Model-model ini disenaraikan sebagai
`GenerallyAvailable` di East US 2 semasa semakan. Sahkan setiap versi model yang tepat
dan SKU penerapan di rantau anda/akaun sebelum peruntukan.

### Perancangan Kapasiti Model

| Jenis Model | Kes Penggunaan | Anggaran Permintaan Token | Pertimbangan Kos |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Sembang, Soal Jawab | 10,000-50,000 TPM | Tanda aras kos dan kualiti untuk beban kerja anda |
| gpt-6.1-sol | Tugas kompleks | 20,000-100,000 TPM | Nilai peningkatan kualiti berbanding kos token |
| text-embedding-3-large | Carian, RAG | 30,000-120,000 TPM | Ambil kira trafik penyerapan serta trafik pertanyaan |
| Whisper | Pertuturan kepada teks | Rancang berdasarkan tempoh audio dan had permintaan | Jangan gunakan formula kapasiti TPM model teks |

TPM bermaksud token seminit. ARM `sku.capacity` menggunakan **unit khusus/SKU model**,
bukan TPM mentah. Jangan anggap satu unit sentiasa bersamaan 1,000 TPM untuk model penaakulan moden
. Sahkan TPM setiap unit dan RPM setiap unit berdasarkan
[dokumentasi kuota](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Julat ini ialah anggaran permintaan, bukan saranan penentuan saiz.

## Konfigurasi AZD untuk Model AI

### Konfigurasi Templat Bicep

Cipta penerapan model melalui templat Bicep:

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

Ini ialah contoh infrastruktur berskop kumpulan sumber untuk **pembangunan**, bukan templat aplikasi AZD yang lengkap. Akaun ini membenarkan akses rangkaian awam dan memerlukan pengesahan RBAC/Entra ID (`Cognitive Services OpenAI User` untuk pemanggil). Pengeluaran memerlukan titik akhir peribadi, DNS dan kesalinghubungan aplikasi yang diterangkan dalam Bab 8. AZD juga memerlukan pemetaan parameter templat utama/serta sumber hos aplikasi; gunakan contoh berfungsi untuk penerapan penuh.

### Pemboleh Ubah Persekitaran

Konfigurasikan persekitaran aplikasi anda:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Ini ialah nama yang ditakrifkan aplikasi; sambungkannya kepada konfigurasi hos anda. Titik akhir Azure OpenAI v1 yang digunakan oleh pemeriksaan kesihatan di bawah tidak memerlukan parameter pertanyaan bertarikh `api-version` ; klien yang lebih lama `AzureOpenAI` memerlukannya, jadi ikut generasi API yang digunakan oleh aplikasi anda.

## Corak Penerapan

### Corak 1: Penerapan Satu Rantau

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

Paling sesuai untuk:
- Pembangunan dan pengujian
- Aplikasi untuk satu pasaran
- Pengoptimuman kos

### Corak 2: Penerapan Berbilang Rantau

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

Sifat akaun yang tidak disertakan/SKU mesti dibekalkan; fragmen ini tidak boleh diterapkan seperti yang ditulis. Terapkan model dalam setiap akaun dan laksanakan penghalaan/pengesahan failover dan kawalan kediaman data secara berasingan.

Paling sesuai untuk:
- Aplikasi global
- Keperluan ketersediaan tinggi
- Pengagihan beban

### Corak 3: Penerapan Hibrid

Gabungkan Model Microsoft Foundry dengan perkhidmatan AI lain:

Fragmen berikut mengandaikan nama dan `location` dibekalkan oleh templat yang mengandunginya.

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

## Pengurusan Model

### Kawalan Versi

Jejaki versi model dalam konfigurasi aplikasi atau IaC anda. JSON ini ialah contoh yang **ditakrifkan aplikasi**, bukan skema model AZD terbina dalam; sandaran mesti dilaksanakan dan diterapkan secara jelas:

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

### Kemas Kini Model

Gunakan cangkuk AZD untuk pemeriksaan ketersediaan baca sahaja, kemudian kemas kini IaC dan peruntukkannya:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Jalankan `azd up` **di luar** cangkuk untuk menggunakan infrastruktur model yang diubah dan menerapkan kod. Jangan sekali-kali memanggil `azd deploy` daripada `predeploy` cangkuk: tindakan itu mencetuskan cangkuk yang sama secara rekursif. `azd deploy --timeout 1800` melanjutkan tamat masa penerapan aplikasi; ia tidak mengemas kini sumber Bicep.

### Ujian/B

Sumber ilustrasi di bawah memilih nama penerapan dan kapasiti; ia mencipta **satu** penerapan, bukannya ujian A/B. Untuk eksperimen sebenar, peruntukkan dua sumber penerapan yang berbeza, halakan pecahan permintaan yang terkawal kepada setiap satunya, dan bandingkan kualiti, kependaman serta kos. Ia mengandaikan `openAi` daripada contoh akaun:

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

## Pertimbangan Pengeluaran

### Perancangan Kapasiti

Kira kapasiti yang diperlukan berdasarkan corak penggunaan:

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

Output yang dijangka: `Required capacity: 9100 TPM`. Bahagikan dengan/SKU model terpilih
TPM setiap unit yang didokumenkan, bundarkan ke atas dan sahkan anggaran RPM serta had kadar perkhidmatan,
termasuk belanjawan output yang diminta. Anggaran ini tidak menjamin tiada pendikitan.

### Konfigurasi Penskalaan Automatik

Konfigurasikan penskalaan automatik untuk Container Apps:

**Sumber separa:** cantumkan `template.scale` tetapan ke dalam Container App lengkap yang mempunyai lokasi, persekitaran terurus, imej kontena, sumber dan ingress. Penskalaan replika tidak meningkatkan kuota model.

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

### Pengoptimuman Kos

Laksanakan kawalan kos:

**Sumber belanjawan ilustrasi:** tentukan `budgetStartDate` sebagai hari pertama bulan semasa dalam UTC (contohnya `2026-11-01T00:00:00Z` untuk semakan ini), dan gantikan alamat hubungan. Tarikh mula mesti mematuhi kekangan tarikh semasa perkhidmatan. Belanjawan memberi amaran berdasarkan data pengebilan yang tertangguh; belanjawan tidak menghentikan perbelanjaan.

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

## Pemantauan dan Kebolehcerapan

### Integrasi Application Insights

Konfigurasikan pemantauan untuk beban kerja AI:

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

Fragmen sumber ini mengandaikan `applicationInsightsName`, `location`, dan `logAnalyticsWorkspace`sedia ada. Ia menyediakan pemantauan, tetapi tidak melengkapkan instrumentasi aplikasi atau mencipta metrik tersuai.

### Metrik Tersuai

Jejaki metrik khusus AI:

Gunakan [edaran Azure Monitor OpenTelemetry yang disokong](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), bukan `applicationinsights` SDK Python legasi. Pasang `azure-monitor-opentelemetry`, konfigurasikan `APPLICATIONINSIGHTS_CONNECTION_STRING`, dan mulakan sekali semasa permulaan:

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

Ini menunjukkan pengeluaran atribut, bukannya instrumentasi panggilan model sebenar. Balut permintaan sebenar dalam span untuk mengukur tempohnya; periksa `dependencies`/`traces` dalam Application Insights. Jangan hantar gesaan, respons, kunci atau mesej pengecualian mentah yang mengandungi data sensitif.

### Pemeriksaan Kesihatan

Laksanakan pemantauan kesihatan perkhidmatan AI:

Pasang `fastapi`, `uvicorn`, `httpx`, dan `azure-identity`. Tetapkan titik akhir/pemboleh ubah penerapan di atas dan berikan pemanggil `Cognitive Services OpenAI User`. Probe **kesediaan** ini menggunakan satah data Azure OpenAI v1 dengan Entra ID; ia membuat panggilan model yang boleh dikenakan bayaran. Jalankan dengan `uvicorn health:app` selepas menyimpannya sebagai `health.py`. Gunakan pemeriksaan keaktifan ringan yang berasingan, hadkan kadar/keputusan kesediaan cache, dan jangan dedahkan laluan ini kepada umum tanpa kawalan akses.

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

Dijangka: `GET /health/ai-models` mengembalikan `200 {"status":"healthy"}` apabila penerapan sembang yang dikonfigurasikan boleh digunakan, atau `503` tanpa mendedahkan butiran huluan. Menyenaraikan penerapan ialah operasi satah pengurusan dan bukan probe kesihatan satah data yang sah.

## Langkah Seterusnya

1. **Semak [Panduan Integrasi Microsoft Foundry](microsoft-foundry-integration.md)** untuk corak integrasi perkhidmatan
2. **Lengkapkan [Makmal Bengkel AI](ai-workshop-lab.md)** untuk pengalaman amali
3. **Laksanakan [Amalan AI Pengeluaran](../chapter-08-production/production-ai-practices.md)** untuk penerapan perusahaan
4. **Terokai [Panduan Penyelesaian Masalah AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** untuk isu lazim

## Sumber

- [Ketersediaan Model Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Penskalaan Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Pengoptimuman Kos Model AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigasi Bab:**
- **📚 Laman Utama Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Semasa**: Bab 2 - Pembangunan Berteraskan AI
- **⬅️ Sebelumnya**: [Ejen AI](agents.md)
- **➡️ Seterusnya**: [Makmal Bengkel AI](ai-workshop-lab.md)
- **🚀 Bab Seterusnya**: [Bab 3: Konfigurasi](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->