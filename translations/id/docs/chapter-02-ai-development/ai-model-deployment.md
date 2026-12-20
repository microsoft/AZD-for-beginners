# Penerapan Model AI dengan Azure Developer CLI

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 2 - Pengembangan yang Mengutamakan AI
- **⬅️ Sebelumnya**: [Agen AI](agents.md)
- **➡️ Berikutnya**: [Lokakarya AI](ai-workshop-lab.md)
- **🚀 Bab Berikutnya**: [Bab 3: Konfigurasi](../chapter-03-configuration/configuration.md)

Panduan ini memberikan petunjuk lengkap untuk menerapkan model AI menggunakan templat AZD, mulai dari pemilihan model hingga pola penerapan produksi.

> **Tinjauan rilis (2026-11-04):** Perubahan CLI terkait telah ditinjau berdasarkan `azd` `1.37.2`; ketersediaan model, versi, dan kuota tetap bergantung pada wilayah dan langganan. `azd deploy --timeout <seconds>` mengontrol jendela penerapan layanan, bukan menjamin aktivasi agen. Lihat [catatan rilis terkini dan panduan migrasi AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Pembaruan model (2026-12-10):** Contoh di bawah menggunakan model GA yang terverifikasi di katalog,
> bukan versi GPT-4.1 yang kini berlabel `Legacy`. Periksa siklus hidup **dan** SKU/serta kuota sebelum
> setiap penerapan; kecualikan versi lama, yang tidak digunakan lagi, dan yang sudah dihentikan. Untuk proyek tanpa kata sandi dan klien v1 terkini, gunakan
> contoh obrolan lokal
> [.](../../examples/azure-openai-chat/README.md).

## Daftar Isi

- [Strategi Pemilihan Model](#model-selection-strategy)
- [Konfigurasi AZD untuk Model AI](#azd-configuration-for-ai-models)
- [Pola Penerapan](#deployment-patterns)
- [Pengelolaan Model](#model-management)
- [Pertimbangan Produksi](#production-considerations)
- [Pemantauan dan Observabilitas](#monitoring-and-observability)

## Strategi Pemilihan Model

### Model Azure OpenAI di Microsoft Foundry

Pilih model yang tepat untuk kasus penggunaan Anda:

Deklarasikan penerapan model di Bicep (di bawah ini), bukan dalam `services.*.config.AZURE_OPENAI_MODELS` pengaturan sembarang. AZD tidak menafsirkan pengaturan semacam itu sebagai daftar sumber daya model. Nilai `project` suatu layanan mengarah ke sumber aplikasi, bukan ke direktori `infra/` .

Contoh menggunakan `gpt-5.4-mini` versi **`2026-03-17`**, `gpt-6.1-sol` versi
**`2026-09-29`**, dan versi embedding **`1`**. Model-model tersebut tercantum sebagai
`GenerallyAvailable` di East US 2 saat ditinjau. Pastikan versi model yang tepat
dan SKU penerapan di wilayah/serta akun Anda sebelum penyediaan.

### Perencanaan Kapasitas Model

| Jenis Model | Kasus Penggunaan | Perkiraan Kebutuhan Token | Pertimbangan Biaya |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Obrolan, Tanya Jawab | 10.000-50.000 TPM | Tolok ukur biaya dan kualitas untuk beban kerja Anda |
| gpt-6.1-sol | Tugas kompleks | 20.000-100.000 TPM | Evaluasi peningkatan kualitas dibandingkan biaya token |
| text-embedding-3-large | Pencarian, RAG | 30.000-120.000 TPM | Perhitungkan lalu lintas penyerapan data serta kueri |
| Whisper | Ucapan ke teks | Buat perencanaan berdasarkan durasi audio dan batas permintaan | Jangan terapkan rumus kapasitas TPM model teks |

TPM berarti token per menit. ARM `sku.capacity` menggunakan **satuan khusus/SKU model**,
bukan TPM mentah. Jangan berasumsi bahwa satu unit selalu berarti 1.000 TPM untuk model penalaran modern
. Verifikasi TPM per unit dan RPM per unit berdasarkan
[dokumentasi kuota](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Rentang ini merupakan perkiraan kebutuhan, bukan rekomendasi penentuan ukuran.

## Konfigurasi AZD untuk Model AI

### Konfigurasi Templat Bicep

Buat penerapan model melalui templat Bicep:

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

Contoh infrastruktur yang cakupannya adalah grup sumber daya ini **untuk pengembangan**, , bukan templat aplikasi AZD yang lengkap. Akun ini mengizinkan akses jaringan publik dan mewajibkan autentikasi Entra ID/RBAC (`Cognitive Services OpenAI User` bagi pemanggil). Produksi memerlukan titik akhir privat, DNS, dan konektivitas aplikasi seperti yang dijelaskan di Bab 8. AZD juga memerlukan pemetaan parameter templat utama/serta sumber daya host aplikasi; gunakan contoh yang berfungsi untuk penerapan lengkap.

### Variabel Lingkungan

Konfigurasikan lingkungan aplikasi Anda:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Nama-nama ini ditentukan oleh aplikasi; hubungkan ke konfigurasi host Anda. Titik akhir v1 Azure OpenAI yang digunakan oleh pemeriksaan kesehatan di bawah ini tidak memerlukan parameter kueri `api-version` bertanggal; klien lama `AzureOpenAI` memerlukannya, jadi ikuti generasi API yang digunakan aplikasi Anda.

## Pola Penerapan

### Pola 1: Penerapan Satu Wilayah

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

Paling cocok untuk:
- Pengembangan dan pengujian
- Aplikasi untuk satu pasar
- Optimalisasi biaya

### Pola 2: Penerapan Multiwilayah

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

Properti akun yang tidak disertakan/SKU harus diberikan; fragmen ini tidak dapat diterapkan sebagaimana tertulis. Terapkan model di setiap akun dan implementasikan perutean,/failover, serta kontrol residensi data secara terpisah.

Paling cocok untuk:
- Aplikasi global
- Persyaratan ketersediaan tinggi
- Distribusi beban

### Pola 3: Penerapan Hibrida

Gabungkan Model Microsoft Foundry dengan layanan AI lainnya:

Fragmen berikut mengasumsikan bahwa nama dan `location` disediakan oleh templat yang memuatnya.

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

## Pengelolaan Model

### Kontrol Versi

Lacak versi model dalam konfigurasi aplikasi atau IaC Anda. JSON ini adalah **contoh yang ditentukan aplikasi**, bukan skema model AZD bawaan; mekanisme fallback harus diimplementasikan dan diterapkan secara eksplisit:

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

### Pembaruan Model

Gunakan hook AZD untuk memeriksa ketersediaan hanya-baca, lalu perbarui IaC dan lakukan penyediaan:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Jalankan `azd up` **di luar** hook untuk menerapkan perubahan infrastruktur model dan menerapkan kode. Jangan pernah memanggil `azd deploy` dari `predeploy` hook: tindakan ini akan memicu hook yang sama secara rekursif. `azd deploy --timeout 1800` memperpanjang batas waktu penerapan aplikasi; tindakan ini tidak memperbarui sumber daya Bicep.

### Pengujian/A/B

Sumber daya ilustratif di bawah ini memilih nama dan kapasitas penerapan; sumber daya ini membuat **satu** penerapan, bukan pengujian A/B. Untuk eksperimen nyata, sediakan dua sumber daya penerapan yang berbeda, arahkan bagian permintaan yang terkontrol ke masing-masing sumber daya, lalu bandingkan kualitas, latensi, dan biaya. Contoh ini mengasumsikan/dari contoh akun: `openAi` yang ada di contoh akun:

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

## Pertimbangan Produksi

### Perencanaan Kapasitas

Hitung kapasitas yang diperlukan berdasarkan pola penggunaan:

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

Keluaran yang diharapkan: `Required capacity: 9100 TPM`. Bagi dengan/SKU model yang dipilih
, bulatkan ke atas, lalu verifikasi RPM dan estimasi pembatasan laju layanan,
termasuk anggaran keluaran yang diminta. Estimasi ini tidak menjamin bahwa pembatasan laju tidak akan terjadi.

### Konfigurasi Penskalaan Otomatis

Konfigurasikan penskalaan otomatis untuk Container Apps:

**Sumber daya parsial:** gabungkan `template.scale` pengaturan ke dalam Container App lengkap yang mencakup lokasi, lingkungan terkelola, citra kontainer, sumber daya, dan ingress. Penskalaan replika tidak meningkatkan kuota model.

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

### Optimalisasi Biaya

Terapkan kontrol biaya:

**Sumber daya anggaran ilustratif:** tetapkan `budgetStartDate` sebagai hari pertama bulan ini dalam UTC (misalnya `2026-11-01T00:00:00Z` untuk tinjauan ini), lalu ganti alamat kontak. Tanggal mulai harus memenuhi batasan tanggal layanan saat ini. Anggaran memberikan peringatan berdasarkan data penagihan yang tertunda; anggaran tidak menghentikan pengeluaran.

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

## Pemantauan dan Observabilitas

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

Fragmen sumber daya mengasumsikan `applicationInsightsName`, `location`, dan adanya `logAnalyticsWorkspace`. Fragmen ini menyediakan pemantauan, tetapi tidak menginstrumentasikan aplikasi atau membuat metrik khusus.

### Metrik Khusus

Lacak metrik khusus AI:

Gunakan distribusi OpenTelemetry Azure Monitor yang didukung [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), bukan `applicationinsights` Python SDK lama. Instal `azure-monitor-opentelemetry`, konfigurasikan `APPLICATIONINSIGHTS_CONNECTION_STRING`, lalu inisialisasi sekali saat aplikasi dimulai:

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

Contoh ini menunjukkan emisi atribut, bukan instrumentasi pemanggilan model yang sebenarnya. Bungkus permintaan sebenarnya dalam span untuk mengukur durasinya; periksa `dependencies`/`traces` di Application Insights. Jangan kirim prompt, respons, kunci, atau pesan pengecualian mentah yang berisi data sensitif.

### Pemeriksaan Kesehatan

Terapkan pemantauan kesehatan layanan AI:

Instal `fastapi`, `uvicorn`, `httpx`, dan `azure-identity`. Tetapkan titik akhir/ke variabel penerapan di atas dan berikan kepada pemanggil `Cognitive Services OpenAI User`. Probe **kesiapan** ini menggunakan bidang data v1 Azure OpenAI dengan Entra ID; probe ini melakukan pemanggilan model yang dikenai biaya. Jalankan dengan `uvicorn health:app` setelah menyimpannya sebagai `health.py`. Gunakan pemeriksaan keaktifan ringan yang terpisah, batasi laju,/simpan hasil kesiapan dalam cache, dan jangan paparkan rute ini ke publik tanpa kontrol akses.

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

Hasil yang diharapkan: `GET /health/ai-models` mengembalikan `200 {"status":"healthy"}` ketika penerapan obrolan yang dikonfigurasi dapat digunakan, atau `503` tanpa mengungkapkan detail dari layanan hulu. Mencantumkan penerapan adalah operasi bidang kontrol dan bukan pemeriksaan kesehatan bidang data yang valid.

## Langkah Berikutnya

1. **Tinjau [Panduan Integrasi Microsoft Foundry](microsoft-foundry-integration.md)** untuk pola integrasi layanan
2. **Selesaikan [Lokakarya AI](ai-workshop-lab.md)** untuk pengalaman langsung
3. **Terapkan [Praktik AI Produksi](../chapter-08-production/production-ai-practices.md)** untuk penerapan perusahaan
4. **Jelajahi [Panduan Pemecahan Masalah AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** untuk masalah umum

## Sumber Daya

- [Ketersediaan Model Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentasi Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Penskalaan Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimalisasi Biaya Model AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigasi Bab:**
- **📚 Beranda Kursus**: [AZD untuk Pemula](../../README.md)
- **📖 Bab Saat Ini**: Bab 2 - Pengembangan yang Mengutamakan AI
- **⬅️ Sebelumnya**: [Agen AI](agents.md)
- **➡️ Berikutnya**: [Lokakarya AI](ai-workshop-lab.md)
- **🚀 Bab Berikutnya**: [Bab 3: Konfigurasi](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->