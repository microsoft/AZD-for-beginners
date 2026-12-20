# การปรับใช้โมเดล AI ด้วย Azure Developer CLI

**การนำทางในบท:**
- **📚 หน้าแรกของหลักสูตร**: [AZD For Beginners](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 2 - การพัฒนาโดยเน้น AI เป็นหลัก
- **⬅️ ก่อนหน้า**: [เอเจนต์ AI](agents.md)
- **➡️ ถัดไป**: [แล็บเวิร์กช็อป AI](ai-workshop-lab.md)
- **🚀 บทถัดไป**: [บทที่ 3: การกำหนดค่า](../chapter-03-configuration/configuration.md)

คู่มือนี้ให้คำแนะนำอย่างครอบคลุมสำหรับการปรับใช้โมเดล AI โดยใช้เทมเพลต AZD ครอบคลุมตั้งแต่การเลือกโมเดลไปจนถึงรูปแบบการปรับใช้จริง

> **การตรวจสอบรุ่น (2026-11-04):** ตรวจสอบการเปลี่ยนแปลง CLI ที่เกี่ยวข้องเทียบกับ `azd` `1.37.2`; ความพร้อมใช้งานของโมเดล เวอร์ชัน และโควตายังคงขึ้นอยู่กับภูมิภาคและการสมัครใช้งาน `azd deploy --timeout <seconds>` ควบคุมช่วงเวลาการปรับใช้บริการ ไม่ได้รับประกันว่าเอเจนต์จะเปิดใช้งาน โปรดดู [บันทึกประจำรุ่นล่าสุดและแนวทางการย้าย AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **การปรับปรุงโมเดล (2026-12-10):** ตัวอย่างด้านล่างใช้โมเดล GA ที่ตรวจสอบกับแค็ตตาล็อกแล้ว
> ไม่ใช่เวอร์ชัน GPT-4.1 ที่ปัจจุบันระบุว่า `Legacy`โปรดตรวจสอบวงจรการใช้งาน **และ** โควตา/ของ SKU ก่อน
> การปรับใช้แต่ละครั้ง; อย่าใช้เวอร์ชันเก่า เลิกใช้แล้ว หรือปลดระวาง หากต้องการโปรเจกต์ที่ไม่ต้องใช้รหัสผ่านครบถ้วนและไคลเอ็นต์ v1 ปัจจุบัน ให้ใช้
> ตัวอย่างแชตในเครื่อง
> [ตัวอย่างแชตในเครื่อง](../../examples/azure-openai-chat/README.md).

## สารบัญ

- [กลยุทธ์การเลือกโมเดล](#model-selection-strategy)
- [การกำหนดค่า AZD สำหรับโมเดล AI](#azd-configuration-for-ai-models)
- [รูปแบบการปรับใช้](#deployment-patterns)
- [การจัดการโมเดล](#model-management)
- [ข้อควรพิจารณาสำหรับระบบจริง](#production-considerations)
- [การตรวจสอบและการสังเกตการณ์](#monitoring-and-observability)

## กลยุทธ์การเลือกโมเดล

### โมเดล Azure OpenAI ใน Microsoft Foundry

เลือกโมเดลที่เหมาะกับกรณีใช้งานของคุณ:

ประกาศการปรับใช้โมเดลใน Bicep (ด้านล่างนี้), ไม่ใช่ใน `services.*.config.AZURE_OPENAI_MODELS` การตั้งค่าตามอำเภอใจ AZD ไม่ได้ตีความการตั้งค่าดังกล่าวว่าเป็นรายการทรัพยากรโมเดล `project` ของบริการจะชี้ไปยังซอร์สโค้ดแอปพลิเคชัน ไม่ใช่ `infra/` ไดเรกทอรี

ตัวอย่างใช้ `gpt-5.4-mini` เวอร์ชัน **`2026-03-17`**, `gpt-6.1-sol` เวอร์ชัน
**`2026-09-29`**, และเวอร์ชันของ embedding **`1`**. ระบุว่าเป็น
`GenerallyAvailable` ใน East US 2 ณ เวลาที่ตรวจสอบ โปรดยืนยันเวอร์ชันโมเดลที่แน่นอนแต่ละรายการ
และ SKU สำหรับการปรับใช้ในภูมิภาคของคุณ/และบัญชีก่อนจัดเตรียมทรัพยากร

### การวางแผนความจุของโมเดล

| ประเภทโมเดล | กรณีใช้งาน | ปริมาณโทเค็นโดยประมาณ | ข้อควรพิจารณาด้านต้นทุน |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | แชต, ถาม-ตอบ | 10,000-50,000 TPM | เปรียบเทียบต้นทุนและคุณภาพตามเวิร์กโหลดของคุณ |
| gpt-6.1-sol | งานที่ซับซ้อน | 20,000-100,000 TPM | ประเมินการเพิ่มขึ้นของคุณภาพเทียบกับต้นทุนโทเค็น |
| text-embedding-3-large | การค้นหา, RAG | 30,000-120,000 TPM | คำนึงถึงทั้งปริมาณการนำเข้าข้อมูลและปริมาณการสืบค้น |
| Whisper | แปลงเสียงพูดเป็นข้อความ | วางแผนโดยพิจารณาจากระยะเวลาของเสียงและขีดจำกัดคำขอ | อย่าใช้สูตรคำนวณความจุ TPM ของโมเดลข้อความ |

TPM หมายถึงโทเค็นต่อนาที ARM `sku.capacity` ใช้ **หน่วยเฉพาะของ/SKU โมเดล**,
ไม่ใช่ TPM ดิบ อย่าคิดว่าหนึ่งหน่วยจะเท่ากับ 1,000 TPM เสมอสำหรับโมเดลการให้เหตุผลสมัยใหม่
ตรวจสอบทั้ง TPM ต่อหน่วยและ RPM ต่อหน่วยกับเอกสารโควตา
[เอกสารโควตา](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
ช่วงตัวเลขเหล่านี้เป็นเพียงปริมาณความต้องการโดยประมาณ ไม่ใช่คำแนะนำในการกำหนดขนาด

## การกำหนดค่า AZD สำหรับโมเดล AI

### การกำหนดค่าเทมเพลต Bicep

สร้างการปรับใช้โมเดลผ่านเทมเพลต Bicep:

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

นี่คือตัวอย่างโครงสร้างพื้นฐานที่กำหนดขอบเขตระดับกลุ่มทรัพยากรสำหรับ **การพัฒนา**, ไม่ใช่เทมเพลตแอปพลิเคชัน AZD ที่สมบูรณ์ บัญชีนี้อนุญาตการเข้าถึงเครือข่ายสาธารณะและต้องใช้การตรวจสอบสิทธิ์ Entra ID/RBAC (`Cognitive Services OpenAI User` สำหรับผู้เรียกใช้). ระบบจริงต้องมี private endpoint, DNS และการเชื่อมต่อแอปพลิเคชันตามที่อธิบายไว้ในบทที่ 8 นอกจากนี้ AZD ยังต้องมีการแมปพารามิเตอร์เทมเพลตหลัก/และทรัพยากรโฮสต์แอปพลิเคชัน ให้ใช้ตัวอย่างที่ใช้งานได้จริงสำหรับการปรับใช้แบบเต็มรูปแบบ

### ตัวแปรสภาพแวดล้อม

กำหนดค่าสภาพแวดล้อมของแอปพลิเคชัน:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ชื่อเหล่านี้กำหนดโดยแอปพลิเคชัน โปรดเชื่อมโยงเข้ากับการกำหนดค่าโฮสต์ของคุณ endpoint ของ Azure OpenAI v1 ที่ใช้ในการตรวจสอบความสมบูรณ์ด้านล่างไม่จำเป็นต้องใช้ `api-version` พารามิเตอร์ query; ไคลเอ็นต์รุ่นเก่าต้องใช้พารามิเตอร์นี้ `AzureOpenAI` ดังนั้นให้ทำตาม API รุ่นที่แอปพลิเคชันของคุณใช้อยู่

## รูปแบบการปรับใช้

### รูปแบบที่ 1: การปรับใช้ในภูมิภาคเดียว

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

เหมาะสำหรับ:
- การพัฒนาและการทดสอบ
- แอปพลิเคชันที่ให้บริการตลาดเดียว
- การปรับต้นทุนให้เหมาะสม

### รูปแบบที่ 2: การปรับใช้หลายภูมิภาค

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

คุณสมบัติบัญชีที่ละไว้/ต้องระบุ SKU; ส่วนนี้ไม่สามารถนำไปปรับใช้ได้ตามที่เขียนไว้ ให้ปรับใช้โมเดลในแต่ละบัญชีและพัฒนาการกำหนดเส้นทาง/การสลับไปใช้ระบบสำรองและการควบคุมถิ่นที่อยู่ของข้อมูลแยกต่างหาก

เหมาะสำหรับ:
- แอปพลิเคชันทั่วโลก
- ข้อกำหนดด้านความพร้อมใช้งานสูง
- การกระจายโหลด

### รูปแบบที่ 3: การปรับใช้แบบไฮบริด

ผสานโมเดล Microsoft Foundry เข้ากับบริการ AI อื่นๆ:

ส่วนต่อไปนี้ตั้งสมมติฐานว่าชื่อและ `location` ได้รับการระบุโดยเทมเพลตที่ครอบอยู่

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

## การจัดการโมเดล

### การควบคุมเวอร์ชัน

ติดตามเวอร์ชันโมเดลในการกำหนดค่าหรือ IaC ของแอปพลิเคชัน JSON นี้เป็นตัวอย่างที่ **กำหนดโดยแอปพลิเคชัน**, ไม่ใช่สคีมาโมเดล AZD ในตัว; ต้องติดตั้งใช้งานกลไกสำรองอย่างชัดเจน:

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

### การอัปเดตโมเดล

ใช้ AZD hook เพื่อตรวจสอบความพร้อมใช้งานแบบอ่านอย่างเดียว จากนั้นอัปเดต IaC และจัดเตรียมทรัพยากร:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

เรียกใช้ `azd up` **ภายนอก** hook เพื่อใช้การเปลี่ยนแปลงโครงสร้างพื้นฐานของโมเดลและปรับใช้โค้ด อย่าเรียกใช้ `azd deploy` จาก `predeploy` hook เพราะจะทำให้เรียก hook เดิมซ้ำแบบวนซ้ำ `azd deploy --timeout 1800` เพิ่มระยะหมดเวลาของการปรับใช้แอปพลิเคชัน แต่ไม่ได้อัปเดตทรัพยากร Bicep

### การทดสอบ/B

ทรัพยากรตัวอย่างด้านล่างเลือกชื่อการปรับใช้และความจุ โดยสร้าง **หนึ่งรายการ** การปรับใช้ ไม่ใช่การทดสอบ A/B สำหรับการทดลองจริง ให้จัดเตรียมทรัพยากรการปรับใช้ที่แตกต่างกันสองรายการ กำหนดเส้นทางคำขอสัดส่วนที่ควบคุมไว้ไปยังแต่ละรายการ และเปรียบเทียบคุณภาพ เวลาแฝง และต้นทุน โดยสมมติว่ามี `openAi` จากตัวอย่างบัญชี:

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

## ข้อควรพิจารณาสำหรับระบบจริง

### การวางแผนความจุ

คำนวณความจุที่ต้องการตามรูปแบบการใช้งาน:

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

ผลลัพธ์ที่คาดหวัง: `Required capacity: 9100 TPM`. หารด้วย/SKU ของโมเดลที่เลือก
ค่า TPM ต่อหน่วยตามเอกสาร ปัดขึ้น และตรวจสอบ RPM กับการประเมินอัตราจำกัดของบริการ
รวมถึงงบประมาณผลลัพธ์ที่ร้องขอ การประมาณนี้ไม่ได้รับประกันว่าจะไม่มีการจำกัดปริมาณ

### การกำหนดค่าการปรับขนาดอัตโนมัติ

กำหนดค่าการปรับขนาดอัตโนมัติสำหรับ Container Apps:

**ทรัพยากรบางส่วน:** ผสาน `template.scale` การตั้งค่าเข้ากับ Container App ที่สมบูรณ์ ซึ่งมี location, managed environment, container image, resources และ ingress การปรับขนาดเรพลิกาไม่ได้เพิ่มโควตาโมเดล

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

### การปรับต้นทุนให้เหมาะสม

กำหนดการควบคุมต้นทุน:

**ทรัพยากรงบประมาณตัวอย่าง:** กำหนดค่า `budgetStartDate` เป็นวันแรกของเดือนปัจจุบันตามเวลา UTC (ตัวอย่างเช่น `2026-11-01T00:00:00Z` สำหรับการตรวจสอบครั้งนี้)และเปลี่ยนที่อยู่อีเมลติดต่อ วันที่เริ่มต้นต้องเป็นไปตามข้อกำหนดวันที่ปัจจุบันของบริการ งบประมาณจะแจ้งเตือนเมื่อข้อมูลการเรียกเก็บเงินล่าช้า แต่ไม่ได้หยุดการใช้จ่าย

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

## การตรวจสอบและการสังเกตการณ์

### การผสานรวม Application Insights

กำหนดค่าการตรวจสอบสำหรับเวิร์กโหลด AI:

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

ส่วนทรัพยากรนี้ตั้งสมมติฐานว่ามี `applicationInsightsName`, `location`และมี `logAnalyticsWorkspace`อยู่แล้ว โดยจะจัดเตรียมการตรวจสอบ แต่ไม่ได้เพิ่มการวัดผลให้แอปหรือสร้างเมตริกแบบกำหนดเอง

### เมตริกแบบกำหนดเอง

ติดตามเมตริกเฉพาะของ AI:

ใช้ [การแจกจ่าย Azure Monitor OpenTelemetry ที่รองรับ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), ไม่ใช่ `applicationinsights` Python SDK รุ่นเก่า ติดตั้ง `azure-monitor-opentelemetry`, กำหนดค่า `APPLICATIONINSIGHTS_CONNECTION_STRING`, และเริ่มต้นใช้งานครั้งเดียวเมื่อเริ่มทำงาน:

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

ตัวอย่างนี้แสดงการส่งแอตทริบิวต์ ไม่ใช่การวัดผลการเรียกใช้โมเดลจริง ให้ครอบคำขอจริงด้วย span เพื่อวัดระยะเวลา แล้วตรวจสอบ `dependencies`/`traces` ใน Application Insights อย่าส่งพรอมป์ คำตอบ คีย์ หรือข้อความข้อยกเว้นดิบที่มีข้อมูลละเอียดอ่อน

### การตรวจสอบความสมบูรณ์

ติดตั้งการตรวจสอบความสมบูรณ์ของบริการ AI:

ติดตั้ง `fastapi`, `uvicorn`, `httpx`, และ `azure-identity`. กำหนด endpoint/เป็นตัวแปรการปรับใช้ด้านบน และให้สิทธิ์ผู้เรียกใช้ `Cognitive Services OpenAI User`. การตรวจสอบนี้ **ความพร้อมใช้งาน** ใช้ data plane ของ Azure OpenAI v1 ร่วมกับ Entra ID และเรียกใช้โมเดลที่มีค่าใช้จ่าย เรียกใช้ด้วย `uvicorn health:app` หลังจากบันทึกเป็น `health.py`. ใช้การตรวจสอบ liveness แบบเบาแยกต่างหาก จำกัดอัตราการเรียกใช้/แคชผลการตรวจสอบความพร้อมใช้งาน และอย่าเปิดเผยเส้นทางนี้สู่สาธารณะโดยไม่มีการควบคุมการเข้าถึง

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

ผลลัพธ์ที่คาดหวัง: `GET /health/ai-models` ส่งกลับ `200 {"status":"healthy"}` เมื่อการปรับใช้แชตที่กำหนดค่าไว้พร้อมใช้งาน หรือ `503` โดยไม่เปิดเผยรายละเอียดของระบบต้นทาง การแสดงรายการการปรับใช้เป็นการดำเนินการของ management plane จึงไม่ใช่การตรวจสอบความสมบูรณ์ของ data plane ที่ถูกต้อง

## ขั้นตอนถัดไป

1. **ศึกษา [คู่มือการผสานรวม Microsoft Foundry](microsoft-foundry-integration.md)** เพื่อดูรูปแบบการผสานรวมบริการ
2. **ทำ [แล็บเวิร์กช็อป AI](ai-workshop-lab.md)** ให้เสร็จเพื่อรับประสบการณ์ลงมือปฏิบัติ
3. **นำ [แนวทางปฏิบัติด้าน AI สำหรับระบบจริง](../chapter-08-production/production-ai-practices.md)** ไปใช้กับการปรับใช้ระดับองค์กร
4. **ศึกษา [คู่มือการแก้ไขปัญหา AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** สำหรับปัญหาที่พบบ่อย

## แหล่งข้อมูล

- [ความพร้อมใช้งานของโมเดล Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [เอกสารประกอบ Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [การปรับขนาด Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [การปรับต้นทุนโมเดล AI ให้เหมาะสม](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**การนำทางในบท:**
- **📚 หน้าแรกของหลักสูตร**: [AZD For Beginners](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 2 - การพัฒนาโดยเน้น AI เป็นหลัก
- **⬅️ ก่อนหน้า**: [เอเจนต์ AI](agents.md)
- **➡️ ถัดไป**: [แล็บเวิร์กช็อป AI](ai-workshop-lab.md)
- **🚀 บทถัดไป**: [บทที่ 3: การกำหนดค่า](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->