# การผสานรวม Microsoft Foundry กับ AZD

**การนำทางบท:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 2 - การพัฒนาโดยให้ AI เป็นหลัก
- **⬅️ บทก่อนหน้า**: [บทที่ 1: โปรเจกต์แรกของคุณ](../chapter-01-foundation/first-project.md)
- **➡️ ถัดไป**: [เอเจนต์ AI](agents.md)
- **🚀 บทถัดไป**: [บทที่ 3: การกำหนดค่า](../chapter-03-configuration/configuration.md)

## ภาพรวม

คู่มือนี้สาธิตวิธีผสานรวมบริการ Microsoft Foundry กับ Azure Developer CLI (AZD) เพื่อให้การปรับใช้แอปพลิเคชัน AI เป็นไปอย่างคล่องตัวยิ่งขึ้น Microsoft Foundry มอบแพลตฟอร์มที่ครอบคลุมสำหรับการสร้าง ปรับใช้ และจัดการแอปพลิเคชัน AI ขณะที่ AZD ช่วยให้กระบวนการด้านโครงสร้างพื้นฐานและการปรับใช้เรียบง่ายขึ้น

## Microsoft Foundry คืออะไร?

Microsoft Foundry คือแพลตฟอร์มแบบรวมของ Microsoft สำหรับการพัฒนา AI ซึ่งประกอบด้วย:

- **แค็ตตาล็อกโมเดล**: เข้าถึงโมเดล AI ที่ล้ำสมัย
- **Prompt Flow**: เครื่องมือออกแบบเวิร์กโฟลว์ AI แบบภาพ
- **พอร์ทัล Microsoft Foundry**: สภาพแวดล้อมการพัฒนาแบบผสานรวมสำหรับแอปพลิเคชัน AI
- **ตัวเลือกการปรับใช้**: ตัวเลือกการโฮสต์และการปรับขนาดที่หลากหลาย
- **ความปลอดภัยและการรักษาความปลอดภัย**: ฟีเจอร์ AI ที่มีความรับผิดชอบในตัว

## AZD + Microsoft Foundry: ทำงานร่วมกันได้ดียิ่งขึ้น

| ฟีเจอร์ | Microsoft Foundry | ประโยชน์จากการผสานรวมกับ AZD |
|---------|-----------------|------------------------|
| **การปรับใช้โมเดล** | ปรับใช้ด้วยตนเองผ่านพอร์ทัล | ปรับใช้แบบอัตโนมัติและทำซ้ำได้ |
| **โครงสร้างพื้นฐาน** | การกำหนดค่าโปรเจกต์และทรัพยากร | เริ่มต้นจาก `azure.yaml`; สร้างไฟล์ Bicep หรือ Terraform เมื่อจำเป็น |
| **การจัดการสภาพแวดล้อม** | มุ่งเน้นสภาพแวดล้อมเดียว | หลายสภาพแวดล้อม (dev/staging/prod) |
| **การผสานรวม CI/CD** | บริการปรับใช้และประเมินผล | นำการกำหนดค่าไปใช้ซ้ำใน GitHub Actions หรือ Azure DevOps |
| **การจัดการค่าใช้จ่าย** | การตรวจสอบพื้นฐาน | ปรับค่าใช้จ่ายให้เหมาะสมตามสภาพแวดล้อม |

## ข้อกำหนดเบื้องต้น

- การสมัครใช้งาน Azure ที่มีสิทธิ์เหมาะสม
- Azure Developer CLI 1.37.0 ขึ้นไปสำหรับเวิร์กโฟลว์ Foundry รุ่น GA
- สิทธิ์เข้าถึงบริการ Microsoft Foundry Models
- ความคุ้นเคยพื้นฐานกับ Microsoft Foundry

> **อัปเดต Foundry GA (2026-11-09):** ชุดส่วนขยาย `microsoft.foundry` ออกเวอร์ชัน 1.0 และพร้อมใช้งานทั่วไปเมื่อ [5 พฤศจิกายน 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) ขั้นตอนด้านล่างเป็นไปตามประกาศดังกล่าวและคู่มือเริ่มต้นใช้งานฉบับย่อของ Microsoft Learn ที่เชื่อมโยงไว้นั้น นี่คือการทบทวนเอกสาร ไม่ใช่การตรวจสอบการปรับใช้จริง ฟีเจอร์ตัวอย่างที่เลือกใช้ได้และส่วนขยายที่ออกแยกต่างหากยังคงมีสถานะการเผยแพร่ของตนเอง

**ผลลัพธ์การเรียนรู้:** ติดตั้งชุด GA ตรวจสอบ `azure.yaml` ของเอเจนต์ เปรียบเทียบการตอบกลับในเครื่องกับการตอบกลับที่ปรับใช้แล้ว และอธิบายขอบเขตของการประเมินผล CI/CD และการล้างทรัพยากร หากต้องการคำแนะนำการปรับใช้เอเจนต์ทีละขั้นตอน ให้ไปที่ [คำแนะนำการใช้งานเอเจนต์ที่โฮสต์](#hosted-agent-walkthrough-ga) ส่วนย่อยของทรัพยากรด้านล่างครอบคลุมรูปแบบการผสานรวมอื่นๆ

## รูปแบบการผสานรวมหลัก

**ขอบเขตของตัวอย่าง:** Bicep ด้านล่างประกอบด้วยส่วนย่อยของทรัพยากรเพื่อประกอบคำอธิบาย ไม่ใช่เทมเพลตที่ปรับใช้ได้อย่างสมบูรณ์ เทมเพลตที่ครอบส่วนเหล่านี้ต้องกำหนดชื่อ `location` ทรัพยากรที่อ้างอิง ข้อมูลระบุตัวตน เอาต์พุต และการโฮสต์แอปพลิเคชัน ใช้ตัวอย่างที่ลิงก์ไว้เพื่อเริ่มต้นใช้งานและเรียกใช้ได้ ตัวอย่าง Bash ต้องมีการตรวจสอบสิทธิ์ Azure CLI แยกจาก `azd auth login`

### รูปแบบที่ 1: การผสานรวม Microsoft Foundry Models

**กรณีใช้งาน**: ปรับใช้แอปแชตด้วยโมเดล Azure OpenAI ใน Microsoft Foundry

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**โครงสร้างพื้นฐาน (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

ผู้เรียกใช้ต้องมีข้อมูลระบุตัวตนที่มีการจัดการแนบอยู่ และมี `Cognitive Services OpenAI User` ในขอบเขตบัญชี การปิดใช้คีย์ไม่ได้ให้สิทธิ์ ตรวจสอบความพร้อมให้บริการของภูมิภาค/โมเดล/SKU และโควตาก่อนปรับใช้

### รูปแบบที่ 2: การผสานรวม AI Search + RAG

**กรณีใช้งาน**: ปรับใช้แอปพลิเคชันการสร้างแบบเสริมด้วยการดึงข้อมูล (RAG)

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

ไม่มีทรัพยากร ARM ของ `Microsoft.Search/searchServices/dataConnections` สำหรับการผสานรวมนี้ กำหนดค่าดัชนี Search แหล่งข้อมูล ตัวสร้างดัชนี/ชุดทักษะ หรือตัวสร้างเวกเตอร์ผ่าน API ของ data plane ที่ Search รองรับ หาก Search เรียกใช้โมเดลสร้าง embedding ให้เปิดใช้ข้อมูลระบุตัวตนที่มีการจัดการของโมเดลนั้น มอบหมายบทบาทโมเดลที่เกี่ยวข้อง และกำหนดค่าทักษะ embedding/ตัวสร้างเวกเตอร์ ดู [การทำเวกเตอร์แบบผสานรวม](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization)

### รูปแบบที่ 3: การผสานรวม Document Intelligence

**กรณีใช้งาน**: เวิร์กโฟลว์การประมวลผลและวิเคราะห์เอกสาร

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 รูปแบบการกำหนดค่า

### การตั้งค่าตัวแปรสภาพแวดล้อม

ยกเว้นการตั้งค่า AZD ที่มีเอกสารระบุไว้ เช่น `AZURE_LOCATION` ชื่อต่อไปนี้เป็น **ชื่ออินพุตของเทมเพลตที่กำหนดเอง** ซึ่งจะไม่มีผล เว้นแต่เทมเพลต/แอปพลิเคชันจะนำไปใช้ผ่านการแมปพารามิเตอร์และสภาพแวดล้อมโฮสต์ สำหรับ `azure-search-openai-demo` ให้ใช้ชื่อจริง เช่น `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` และ `AZURE_SEARCH_SERVICE_SKU` แทน ความจุของโมเดลไม่ใช่ SKU ของบัญชี

**การกำหนดค่าสำหรับใช้งานจริง:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**การกำหนดค่าสำหรับการพัฒนา:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### การกำหนดค่าอย่างปลอดภัยด้วย Key Vault

ควรใช้ Entra ID โดยปิดการตรวจสอบสิทธิ์ด้วยคีย์ในเครื่อง ข้อความต่อไปนี้เป็นเพียง **ทางเลือกการตรวจสอบสิทธิ์ด้วยคีย์แบบเดิม** สำหรับแอปพลิเคชันที่ต้องใช้คีย์ โดยต้องมีบัญชีที่เปิดใช้การตรวจสอบสิทธิ์ด้วยคีย์ แนบข้อมูลระบุตัวตนของแอปพลิเคชันกับโฮสต์ และมีสิทธิ์เข้าถึง/เครือข่าย Key Vault ที่ใช้งานได้ อย่าใช้การดึงคีย์ร่วมกับ `disableLocalAuth: true` แล้วคาดหวังว่าการเรียกใช้แบบใช้คีย์จะทำงานได้

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## เวิร์กโฟลว์การปรับใช้

### ส่วนขยาย AZD สำหรับ Foundry

สำหรับเวิร์กโฟลว์ GA ให้ติดตั้งชุด `microsoft.foundry` แทนการประกอบส่วนขยายหลักทีละรายการ:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

ชุดนี้ติดตั้ง agents, connections, inspector, projects, routines, skills และ toolboxes แต่ไม่ได้เพิ่มกลุ่มคำสั่ง `microsoft.foundry` ติดตั้ง evaluations, datasets, fine-tuning และ custom models แยกต่างหากเมื่อต้องการ ดู [ข้อมูลอ้างอิงการจัดแพ็กเกจส่วนขยาย](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions)

### คำแนะนำการใช้งานเอเจนต์ที่โฮสต์ (GA)

**เอเจนต์ที่โฮสต์** จะเรียกใช้โค้ดเอเจนต์ของคุณบนทรัพยากรการประมวลผลที่ Foundry จัดการ แบบฝึกหัดนี้ใช้ตัวอย่าง upstream ของ Responses API ใน Python Agent Framework แบบพื้นฐาน ไม่ใช่ส่วนโค้ดของ Agent Service SDK รุ่นคลาสสิกที่อยู่ในบทเรียนอื่น

#### 1. เตรียมและเริ่มต้นใช้งาน

ใช้ไดเรกทอรีว่างที่อยู่นอกสำเนาเช็กเอาต์ของหลักสูตรนี้ ติดตั้ง Python 3.13 ขึ้นไปและ [รุ่น uv ปัจจุบัน](https://docs.astral.sh/uv/getting-started/installation/) การติดตั้ง uv แบบสแตนด์อโลนสามารถใช้ `uv self update` ได้ ตรวจสอบ [สิทธิ์ของเอเจนต์ที่โฮสต์](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions) ความพร้อมใช้งานของโมเดล และโควตาในการสมัครใช้งานและภูมิภาคของคุณก่อนจัดเตรียมทรัพยากร การใช้ทรัพยากร Azure และการเรียกใช้โมเดลในเครื่องมีค่าใช้จ่าย

ทำ `azd auth login` และติดตั้งชุดด้านบนให้เสร็จ โค้ดตัวอย่างในเครื่องใช้ `DefaultAzureCredential` หากใช้ข้อมูลประจำตัว Azure CLI ให้ลงชื่อเข้าใช้ด้วย `az login` โดยใช้บัญชีและผู้เช่าเดียวกับ AZD การลงชื่อเข้าใช้ AZD เพียงอย่างเดียวไม่ได้ทำให้คุณลงชื่อเข้าใช้ Azure CLI

เรียกใช้คำสั่งบรรทัดเดียวนี่ใน Bash หรือ PowerShell:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

เลือกโปรเจกต์ Foundry ใหม่หรือที่มีอยู่แล้ว รวมถึงการสมัครใช้งานและภูมิภาคที่ต้องการ หากต้องการใช้การปรับใช้โมเดลซ้ำ ให้เพิ่ม `--model-deployment <existing-deployment-name>` ลงในคำสั่งเริ่มต้น **ก่อนเรียกใช้คำสั่ง** แล้วเลือกโปรเจกต์ที่มีอยู่ ทำงานต่อในไดเรกทอรีที่มีไฟล์ `azure.yaml` ที่สร้างขึ้น

#### 2. ตรวจสอบคำจำกัดความการปรับใช้

เปิด `azure.yaml` แล้วค้นหาการตั้งค่าเหล่านี้ใน [ตัวอย่าง upstream](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| การตั้งค่า | สิ่งที่ต้องตรวจสอบ |
|---------|---------------|
| `host: azure.ai.project` และ `deployments` | โปรเจกต์ Foundry และชื่อโมเดล เวอร์ชัน SKU การปรับใช้ และความจุที่ต้องการ |
| `host: azure.ai.agent` และ `project` | เอเจนต์ที่โฮสต์และไดเรกทอรีที่มีซอร์สโค้ด |
| `codeConfiguration` | รันไทม์ Python และจุดเริ่มต้น ตัวอย่างที่ตรวจสอบใช้ `python_3_13` และ `main.py` |
| `uses` | การขึ้นต่อกับบริการโปรเจกต์ Foundry |
| `container.resources` | การจัดสรร CPU และหน่วยความจำ แม้ว่าจะสร้างโค้ดจากระยะไกล |
| `env` | การแมปการปรับใช้โมเดลและ `PYTHONNOUSERSITE: "1"` เพื่อปิดการโหลดแพ็กเกจจาก user-site |
| `infra.provider` | `microsoft.foundry` ซึ่งสร้างโครงสร้างพื้นฐานที่จำเป็น |

คอมมิต `azure.yaml` ที่ตรวจสอบแล้วพร้อมกับโค้ดเอเจนต์ ไม่จำเป็นต้องเขียนโครงสร้างพื้นฐานเองเพื่อเริ่มต้น หากต้องการไฟล์จัดเตรียมทรัพยากรที่แก้ไขได้ ให้ทำตาม [การแยกโครงสร้างพื้นฐานออกมา](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) สำหรับ Bicep หรือ Terraform แล้วใช้ `azd provision` ต่อไป อย่าคอมมิตข้อมูลประจำตัวหรือสถานะสภาพแวดล้อม `.azure/`

#### 3. จัดเตรียมทรัพยากรและทดสอบในเครื่อง

```bash
azd provision
azd ai agent run
```

การจัดเตรียมทรัพยากรอาจสร้างการปรับใช้โมเดลที่ยังไม่มี **แม้ในโปรเจกต์ที่นำกลับมาใช้ซ้ำ** ตรวจสอบข้อความแจ้งเกี่ยวกับโมเดลและเลือกประเภทการปรับใช้แบบออนไลน์ที่มีให้บริการ เช่น Global Standard หรือ Data Zone Standard เนื่องจากโควตาและการรองรับในแต่ละภูมิภาคแตกต่างกัน

การเรียกใช้ในเครื่องจะเตรียมทรัพยากรที่ต้องใช้และเปิด **Agent Inspector** ซึ่งคุณสามารถตรวจสอบคำขอ การตอบกลับ และกิจกรรมของเครื่องมือ/โมเดล ปล่อยให้ทำงานต่อไป แล้วเปิดเทอร์มินัลอีกหน้าต่างในไดเรกทอรีโปรเจกต์เดียวกัน:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**จุดตรวจสอบ:** ยืนยันว่าคุณได้รับการตอบกลับที่เกี่ยวข้องและตรวจสอบกิจกรรมในเครื่องที่เกี่ยวข้องได้ การเรียกใช้ในเครื่องยังคงเรียกใช้การปรับใช้โมเดล Azure ของคุณ ไม่ใช่การทดสอบแบบออฟไลน์หรือฟรี ใช้พรอมต์สังเคราะห์และหลีกเลี่ยงการเปิดเผยความลับหรือข้อมูลที่ละเอียดอ่อนในเอาต์พุตของ inspector

#### 4. ปรับใช้และเปรียบเทียบ

เมื่อเสร็จแล้ว ให้หยุดการเรียกใช้ในเครื่องด้วย Ctrl+C ก่อนเรียกใช้จากระยะไกล ให้กำหนดค่าหรือตรวจสอบ [การเชื่อมต่อ Application Insights ของโปรเจกต์และสิทธิ์อ่าน trace](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing)

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

ในโหมดการปรับใช้โค้ด AZD จะอัปโหลดซอร์สเพื่อสร้างจากระยะไกลโดย Foundry เส้นทางนี้ไม่จำเป็นต้องสร้างคอนเทนเนอร์ในเครื่อง เอาต์พุตการปรับใช้จะแสดงลิงก์ไปยัง playground และ endpoint ตรวจสอบการตอบกลับจากเอเจนต์ที่ปรับใช้แล้วและ trace บนคลาวด์ เหตุการณ์จาก inspector ในเครื่องเพียงอย่างเดียวไม่ได้ยืนยันว่า cloud tracing ทำงานได้

หากต้องการเปลี่ยนแปลงในครั้งต่อไป ให้ตรวจสอบการกำหนดค่าของเอเจนต์ที่โฮสต์ที่รองรับด้วย `azd deploy --preview` สตรีมบันทึกด้วย `azd ai agent monitor --follow` หรือวินิจฉัยปัญหาการตั้งค่าและการเข้าถึงด้วย `azd ai agent doctor` การแสดงตัวอย่างการปรับใช้ไม่ใช่การตรวจสอบโครงสร้างพื้นฐานหรือความปลอดภัยอย่างครบถ้วน

#### 5. เพิ่มการตรวจสอบคุณภาพที่ทำซ้ำได้

ติดตั้งส่วนขยาย evaluations ที่เผยแพร่แยกต่างหาก แล้วสร้างเนื้อหาทดสอบฉบับร่าง:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

อธิบายพฤติกรรมที่ต้องการจากเอเจนต์ แล้วเลือก **Dataset and evaluator** จากนั้นเลือก **Turn** ตรวจสอบและแก้ไขกรณีทดสอบกับเกณฑ์การให้คะแนนที่สร้างขึ้น รวมถึงกรณีคำถามที่ไม่มีคำตอบรองรับ ก่อนกำหนดค่าการประเมินผล:

```bash
azd ai eval init --name quality
```

เลือกชุดข้อมูลและเกณฑ์การให้คะแนนที่ตรวจสอบแล้ว และยืนยันการปรับใช้โมเดลผู้ประเมิน ตรวจสอบ `evals/azure.eval.yaml` และข้อมูลอ้างอิงบริการประเมินผลใน `azure.yaml` จากนั้นลงทะเบียนเนื้อหาและเรียกใช้:

```bash
azd up
azd ai eval run start --eval quality
```

ตรวจสอบคะแนนและกรณีที่ล้มเหลวหรือเกิดข้อผิดพลาด การประเมินผลที่เสร็จสมบูรณ์ไม่ได้หมายความว่าผ่านเกณฑ์คุณภาพโดยอัตโนมัติ การสร้างและให้คะแนนยังมีค่าใช้จ่ายในการเรียกใช้โมเดลด้วย คอมมิตการกำหนดค่าที่ไม่มีความลับ ชุดข้อมูล และเกณฑ์การให้คะแนน เพื่อให้เพื่อนร่วมทีมเปรียบเทียบการเปลี่ยนแปลงได้ `azd ai agent optimize` นำการประเมินผลที่เข้ากันได้มาใช้ซ้ำเป็นค่าพื้นฐานได้ แต่ให้ตรวจสอบตัวเลือกก่อนปรับใช้โดยชัดแจ้ง ดู [เกณฑ์คุณภาพและการย้ายระบบ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) สำหรับโปรเจกต์เก่าและ CI

#### 6. นำเวิร์กโฟลว์ไปใช้ซ้ำใน CI/CD

หลังจาก `azd up` สำเร็จ ให้เรียกใช้ `azd pipeline config` แล้วตรวจสอบเวิร์กโฟลว์ GitHub Actions หรือ Azure DevOps ที่สร้างขึ้น ติดตั้ง `microsoft.foundry` บน runner และติดตั้ง `azure.ai.evaluations` ด้วยหากเรียกใช้การประเมินผล เก็บการตั้งค่า checkout การลงชื่อเข้าใช้ และสภาพแวดล้อมที่สร้างไว้ อย่าลืมว่าการติดตั้งเพียงอย่างเดียวไม่ได้ทำให้ไปป์ไลน์ตรวจสอบสิทธิ์แล้ว

ใช้สภาพแวดล้อม AZD แยกกันในแต่ละขั้น ให้สิทธิ์ที่จำเป็นแก่ข้อมูลระบุตัวตนของไปป์ไลน์สำหรับทรัพยากรและ Foundry และเก็บข้อมูลประจำตัวไว้ใน secrets ของไปป์ไลน์หรือใช้ข้อมูลระบุตัวตนแบบ federated คอมมิตเนื้อหาการประเมินผล และตรวจสอบว่าข้อมูลระบุตัวตนเข้าถึงชุดข้อมูล/ตัวประเมินที่อ้างอิงไว้ได้ ดู [ตัวอย่างไปป์ไลน์ของหลักสูตร](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) และ [คู่มือ CI/CD ของ Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli)

#### 7. ล้างทรัพยากรอย่างรอบคอบ

สำหรับ **โปรเจกต์ใหม่ที่สร้างโดยสภาพแวดล้อมนี้** ให้ตรวจสอบทรัพยากรที่ `azd down` แสดงรายการก่อนยืนยัน เนื่องจากคำสั่งนี้จะลบกลุ่มทรัพยากรและทุกสิ่งที่อยู่ในนั้น

สำหรับ **โปรเจกต์ที่นำกลับมาใช้ซ้ำ** `azd down` จะคงโปรเจกต์ เอเจนต์ที่โฮสต์ และทรัพยากรอื่นๆ ไว้ ลบเฉพาะทรัพยากรที่คุณเป็นเจ้าของและไม่ต้องการโดยใช้ [คำแนะนำการล้างทรัพยากรในคู่มือเริ่มต้นใช้งานฉบับย่อ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources) อย่าลบกลุ่มทรัพยากรที่ใช้ร่วมกันเพื่อล้างข้อมูลจากแบบฝึกหัดเดียว

**ตรวจสอบการทำแบบฝึกหัดเสร็จสิ้น:** อธิบายว่าการตั้งค่าใดควบคุมการทำงานในเครื่องและบนคลาวด์ แสดงการตอบกลับทั้งในเครื่องและจากการปรับใช้ ตรวจสอบผลการประเมิน และระบุว่าทรัพยากรใดจะยังคงอยู่หลังการล้างข้อมูล

### ทางเลือก: สร้างโครงร่างด้วย Microsoft Foundry Skill

ติดตั้ง [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) สำหรับโฮสต์เอเจนต์เขียนโค้ดของคุณ แล้วเปิดโฟลเดอร์ว่างแยกต่างหาก ขอให้เอเจนต์สร้างโครงร่างตัวอย่าง Responses API ใน Python Agent Framework แบบพื้นฐานในโหมดการปรับใช้โค้ด อธิบาย `azure.yaml` ที่สร้างขึ้น และเสนอการสมัครใช้งาน ภูมิภาค โปรเจกต์ และการปรับใช้โมเดล กำหนดให้ขออนุมัติ **ก่อนสร้างทรัพยากร Azure** ขอให้ทดสอบในเครื่อง และหยุดก่อนการปรับใช้ ตรวจสอบเอาต์พุตและทำตามขั้นตอนการปรับใช้ด้านบนต่อเมื่อพร้อมแล้วเท่านั้น

สำหรับโปรเจ็กต์ที่มีอยู่แล้ว `--template`/`-t` จะใช้แทนรูปแบบ `--manifest`/`-m` ที่เลิกใช้แล้ว การเปลี่ยนแฟล็กไม่ได้ย้าย manifest เดิมหรือการกำหนดค่าเอเจนต์ที่ซ้อนกัน ดู [เอกสารอ้างอิง AI CLI](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init)

### การปรับใช้ด้วยคำสั่งเดียว

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### การปรับใช้เฉพาะสภาพแวดล้อม

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## การตรวจสอบและการสังเกตการณ์

### การผสานรวม Application Insights

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

วิธีนี้จะจัดเตรียมทรัพยากร Insights ไม่ใช่การใส่เครื่องมือวัดระยะไกล เมื่อตอนที่แอปของคุณส่งสแปนการเรียกโมเดลขาออกแล้ว ให้เรียกใช้คิวรีตัวอย่างนี้ใน Application Insights Logs (ปรับตัวกรองให้ตรงกับชื่อสแปนจริงของคุณ):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### การตรวจสอบต้นทุน

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

ใช้ผู้รับจริงและตรวจสอบสิทธิ์ของขอบเขตการเรียกเก็บเงิน งบประมาณจะส่งการแจ้งเตือน แต่ไม่ได้จำกัดการใช้จ่าย

## 🔐 แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัย

### การกำหนดค่า Managed Identity

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### ความปลอดภัยของเครือข่าย

แฟรกเมนต์ endpoint นี้ยังต้องมีโซน/กลุ่ม DNS ส่วนตัว ลิงก์ VNet การเชื่อมต่อ VNet ของแอปพลิเคชัน และนโยบายการเข้าถึงสาธารณะที่ระบุไว้อย่างชัดเจน การสร้าง private endpoint เพียงอย่างเดียวไม่ได้ปิดใช้งานการเข้าถึงสาธารณะ

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## การเพิ่มประสิทธิภาพ

### กลยุทธ์การแคช

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium กำลังอยู่ใน[เส้นทางการยุติการให้บริการ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); สำหรับการปรับใช้ใหม่ ให้ใช้ Azure Managed Redis และทำตามแนวทางเทมเพลต/การรับรองความถูกต้องปัจจุบัน กำหนดขอบเขตการตอบกลับ AI ที่แคชไว้ตามสิทธิ์การอนุญาต โมเดล/คำสั่ง และเวอร์ชันข้อมูล พร้อมตั้งวันหมดอายุ อย่าแชร์การตอบกลับส่วนตัวโดยใช้เพียงข้อความคิวรี

### การกำหนดค่าการปรับขนาดอัตโนมัติ

**ทรัพยากรบางส่วน:** ผสานการตั้งค่าการปรับขนาด/ทางเข้าชุดนี้เข้ากับ Container App ที่สมบูรณ์ ซึ่งมีสภาพแวดล้อมที่จัดการแล้ว อิมเมจคอนเทนเนอร์ และขีดจำกัดทรัพยากร จำนวนเรพลิกาเพิ่มเติมไม่ได้เพิ่มโควตาโมเดล

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## การแก้ไขปัญหาที่พบบ่อย

### ปัญหาที่ 1: โควตา OpenAI เกินกำหนด

**อาการ:**
- การปรับใช้ล้มเหลวพร้อมข้อผิดพลาดเกี่ยวกับโควตา
- ข้อผิดพลาด 429 ในบันทึกของแอปพลิเคชัน

**วิธีแก้ไข:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

ตัวแปรความจุด้านบนใช้ได้เฉพาะกับเทมเพลตแบบกำหนดเองที่เชื่อมต่อให้ใช้ตัวแปรนี้ สำหรับตัวอย่าง RAG ให้ใช้ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` อย่าเปลี่ยน `AZURE_LOCATION` เพื่อย้ายทรัพยากรที่มีอยู่แบบแทนที่เดิม ให้สร้างสภาพแวดล้อมแยกต่างหากสำหรับภูมิภาคใหม่ และวางแผนการย้าย/ล้างข้อมูล

### ปัญหาที่ 2: การตรวจสอบสิทธิ์ล้มเหลว

**อาการ:**
- ข้อผิดพลาด 401/403 เมื่อเรียกใช้บริการ AI
- ข้อความ "ปฏิเสธการเข้าถึง"

**วิธีแก้ไข:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### ปัญหาที่ 3: ปัญหาการปรับใช้โมเดล

**อาการ:**
- ไม่มีโมเดลในการปรับใช้
- เวอร์ชันโมเดลบางรายการทำงานล้มเหลว

**วิธีแก้ไข:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## เทมเพลตตัวอย่าง

รายการเหล่านี้เป็นทางเลือก ไม่ใช่คำสั่งที่ต้องเรียกใช้ตามลำดับ เริ่มต้นแต่ละรายการในไดเรกทอรีว่างแยกกัน การระบุปลายทาง `.` อย่างชัดเจนจะทำให้การเริ่มต้นเกิดขึ้นในไดเรกทอรีปัจจุบันของคุณ มิฉะนั้น AZD เวอร์ชันปัจจุบันอาจสร้างไดเรกทอรีย่อยที่ตั้งชื่อตามเทมเพลต โดยไม่เปลี่ยนไดเรกทอรีทำงานของเชลล์

### แอปพลิเคชันแชต RAG (Python)

**ที่เก็บ**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**บริการ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**คำอธิบาย**: แอปพลิเคชันอ้างอิงแชต RAG สำหรับถามคำถามเกี่ยวกับเอกสารของคุณ โดยใช้ Azure AI Search เพื่อดึงข้อมูล โปรดตรวจสอบโมเดลที่ตัวอย่างปัจจุบันรองรับ ฟีเจอร์เสริม คำแนะนำด้านต้นทุน และการปรับปรุงความพร้อมใช้งานจริงก่อนใช้งาน การปรับใช้ตัวอย่างไม่ได้ทำให้แอปพลิเคชันพร้อมใช้งานจริง

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### แอปพลิเคชันแชต RAG (.NET)

**ที่เก็บ**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**บริการ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**คำอธิบาย**: ตัวอย่างแชต RAG สำหรับ .NET/C# ที่เทียบเท่ากับเวอร์ชัน Python สร้างด้วย ASP.NET Core Minimal API และส่วนหน้า Blazor WebAssembly ประกอบด้วยแชตด้วยเสียง การรองรับ GPT-4o-mini vision และไคลเอ็นต์เดสก์ท็อป/มือถือ .NET MAUI Blazor Hybrid ที่ทำงานร่วมกัน

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### แอปพลิเคชันแชต RAG (Java)

**ที่เก็บ**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**บริการ**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**คำอธิบาย**: แชต RAG ตัวอย่างเวอร์ชัน Java ที่ใช้ Langchain4J สำหรับการประสานงาน AI รองรับสถาปัตยกรรมไมโครเซอร์วิสที่ขับเคลื่อนด้วยเหตุการณ์ กลยุทธ์การค้นหาหลายรูปแบบ (ข้อความ เวกเตอร์ ไฮบริด) การอัปโหลดเอกสารด้วย Azure Document Intelligence และการปรับใช้บน Azure Container Apps หรือ Azure Kubernetes Service

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Copilot สำหรับธุรกิจค้าปลีกระดับองค์กรด้วย Microsoft Foundry

**ที่เก็บ**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**บริการ**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**คำอธิบาย**: Copilot RAG สำหรับธุรกิจค้าปลีกแบบครบวงจรที่ใช้ Microsoft Foundry และ Prompty แชตบอตผู้ค้าปลีก Contoso Outdoor ที่ใช้ข้อมูลแค็ตตาล็อกผลิตภัณฑ์และคำสั่งซื้อของลูกค้าเป็นหลักฐานในการตอบคำถาม สาธิตเวิร์กโฟลว์ GenAIOps แบบครบวงจร — สร้างต้นแบบด้วย Prompty ประเมินผลด้วยตัวประเมินที่ใช้ AI ช่วย และปรับใช้ผ่าน AZD ไปยัง Container Apps

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template contoso-chat .
azd up
```

### แอปพลิเคชันเขียนสร้างสรรค์แบบหลายเอเจนต์

**ที่เก็บ**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**บริการ**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**คำอธิบาย**: ตัวอย่างระบบหลายเอเจนต์ที่สาธิตการประสานงานเอเจนต์ AI ด้วย Prompty ใช้เอเจนต์ค้นคว้า (Bing Grounding ใน Azure AI Agent Service) เอเจนต์ผลิตภัณฑ์ (Azure AI Search) เอเจนต์เขียน และเอเจนต์แก้ไข เพื่อร่วมกันสร้างบทความที่ผ่านการค้นคว้ามาอย่างดี ประกอบด้วย CI/CD พร้อมการประเมินผลใน GitHub Actions

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### แชต RAG แบบไร้เซิร์ฟเวอร์ (JavaScript/TypeScript)

**ที่เก็บ**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**บริการ**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**คำอธิบาย**: แชตบอต RAG แบบไร้เซิร์ฟเวอร์เต็มรูปแบบที่ใช้ LangChain.js โดยใช้ Azure Functions สำหรับ API และ Azure Static Web Apps สำหรับโฮสต์ ใช้ Azure Cosmos DB เป็นทั้งที่เก็บเวกเตอร์และฐานข้อมูลประวัติแชต รองรับการพัฒนาในเครื่องด้วย Ollama เพื่อทดสอบโดยไม่มีค่าใช้จ่าย

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### ตัวเร่งโซลูชันแชตกับข้อมูลของคุณ

**ที่เก็บ**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**บริการ**: Microsoft Foundry + Azure Container Apps (เว็บ/API/การนำเข้า) + Azure AI Search ที่ใช้ Cosmos DB หรือ PostgreSQL กับ pgvector

**คำอธิบาย**: ตัวเร่งแชตที่อ้างอิงเอกสารและมีการอ้างอิงแหล่งที่มา ตัวอย่างปัจจุบันโฮสต์ส่วนหน้า React แบ็กเอนด์ FastAPI และเวิร์กเกอร์นำเข้าข้อมูล Functions บน Container Apps ตัวเลือกตัวประสานงานคือ Agent Framework และ LangGraph ตัวเลือกฐานข้อมูล/การดึงข้อมูลจะเลือกขณะปรับใช้ โซลูชันนี้เป็นจุดเริ่มต้น ไม่ใช่ระบบพร้อมใช้งานจริงแบบสำเร็จรูป อย่าคิดว่าเวอร์ชันเก่าที่ใช้ App Service, Semantic Kernel หรือ Prompt Flow อธิบายค่าเริ่มต้นปัจจุบันได้

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### เอเจนต์ท่องเที่ยว AI — การประสานงาน MCP แบบหลายเอเจนต์

**ที่เก็บ**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**บริการ**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**คำอธิบาย**: แอปพลิเคชันอ้างอิงสำหรับการประสานงาน AI แบบหลายเอเจนต์โดยใช้เฟรมเวิร์กสามแบบ (LangChain.js, LlamaIndex.TS และ Microsoft Agent Framework) มีเซิร์ฟเวอร์ MCP (Model Context Protocol) ในสี่ภาษาที่ปรับใช้เป็น Azure Container Apps แบบไร้เซิร์ฟเวอร์ พร้อมการตรวจสอบด้วย OpenTelemetry

**เริ่มต้นอย่างรวดเร็ว**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **ดูเทมเพลตเพิ่มเติม**: ไปที่ [แกลเลอรีเทมเพลต Awesome AZD AI](https://azure.github.io/awesome-azd/?tags=ai) เพื่อดูเทมเพลตที่พร้อมใช้งานในปัจจุบัน ครอบคลุมภาษาและสถานการณ์ต่างๆ ตัวอย่างที่ลิงก์แต่ละรายการเป็นที่เก็บภายนอก ไม่ใช่ตัวอย่างในเครื่องที่หลักสูตรนี้จัดเตรียมไว้ โปรดตรวจสอบข้อกำหนดเบื้องต้นและคำแนะนำสำหรับการใช้งานจริงในปัจจุบันก่อนปรับใช้

## ขั้นตอนถัดไป

1. **ลองใช้ตัวอย่าง**: เริ่มด้วยเทมเพลตที่สร้างไว้ล่วงหน้าซึ่งตรงกับกรณีการใช้งานของคุณ
2. **ปรับแต่งตามความต้องการ**: แก้ไขโครงสร้างพื้นฐานและโค้ดแอปพลิเคชัน
3. **เพิ่มการตรวจสอบ**: นำการสังเกตการณ์อย่างครอบคลุมมาใช้
4. **ปรับต้นทุนให้เหมาะสม**: ปรับแต่งการกำหนดค่าให้เหมาะกับงบประมาณ
5. **รักษาความปลอดภัยให้การปรับใช้**: นำรูปแบบความปลอดภัยระดับองค์กรมาใช้
6. **ปรับขนาดสู่การใช้งานจริง**: เพิ่มฟีเจอร์หลายภูมิภาคและความพร้อมใช้งานสูง

## 🎯 แบบฝึกหัดภาคปฏิบัติ

### แบบฝึกหัดที่ 1: ปรับใช้แอปแชตโมเดล Microsoft Foundry (30 นาที)
**เป้าหมาย**: ปรับใช้และทดสอบแอปพลิเคชันอ้างอิงแชต AI

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**เกณฑ์ความสำเร็จ:**
- [ ] การปรับใช้เสร็จสมบูรณ์โดยไม่มีข้อผิดพลาดเกี่ยวกับโควตา
- [ ] เข้าถึงอินเทอร์เฟซแชตในเบราว์เซอร์ได้
- [ ] ถามคำถามและได้รับคำตอบที่ขับเคลื่อนด้วย AI ได้
- [ ] Application Insights แสดงข้อมูลการวัดระยะไกล
- [ ] ล้างทรัพยากรได้สำเร็จ

**ต้นทุน:** ตรวจสอบคู่มือต้นทุนปัจจุบันของตัวอย่างและ SKU ที่เลือกก่อนปรับใช้ การเรียกเก็บเงินจะดำเนินต่อไปจนกว่าจะลบทรัพยากร ไม่มีการประมาณเวลาคงที่ 30 นาทีที่ใช้ได้กับทุกการกำหนดค่า

### แบบฝึกหัดที่ 2: กำหนดค่าการปรับใช้หลายโมเดล (45 นาที)
**เป้าหมาย**: ปรับใช้โมเดล AI หลายรายการด้วยการกำหนดค่าที่แตกต่างกัน

**จุดเริ่มต้น:** บัญชี Azure OpenAI ที่มีอยู่และโมดูลกลุ่มทรัพยากร AZD ที่เรียกใช้ไฟล์นี้ได้ ใช้โปรแกรมแก้ไขของคุณสร้าง `infra/ai-models.bicep` ด้วยเนื้อหาต่อไปนี้ ไฟล์นี้จะไม่ถูกปรับใช้โดยอัตโนมัติเพียงเพราะอยู่ใต้ `infra/`

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

จากโมดูลที่มีขอบเขตกลุ่มทรัพยากรซึ่งเป็นเจ้าของบัญชี ให้เพิ่มการเรียกใช้โมดูล (ปรับชื่อสัญลักษณ์ให้ตรงกับบัญชีจริงของคุณ):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

อย่าประกาศการปรับใช้เดียวกันในทั้งสองโมดูล หากจุดเริ่มต้น AZD มีขอบเขตระดับการสมัครใช้งาน ให้เรียกใช้โมดูลนี้จากโมดูลย่อยที่มีขอบเขตกลุ่มทรัพยากร และปรับเส้นทางสัมพัทธ์ สร้างโมดูลที่ครอบโมดูลนี้ด้วย `az bicep build --file <path-to-containing-module>` จากนั้น:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**เกณฑ์ความสำเร็จ:**
- [ ] ปรับใช้โมเดลหลายรายการสำเร็จ
- [ ] ใช้การตั้งค่าความจุที่แตกต่างกันแล้ว
- [ ] เข้าถึงโมเดลผ่าน API ได้
- [ ] เรียกใช้โมเดลทั้งสองจากแอปพลิเคชันได้

### แบบฝึกหัดที่ 3: ใช้การตรวจสอบต้นทุน (20 นาที)
**เป้าหมาย**: ตั้งค่าการแจ้งเตือนงบประมาณและการติดตามต้นทุน

**จุดเริ่มต้น:** รูปแบบงบประมาณด้านบนและโมดูลโครงสร้างพื้นฐานที่มีขอบเขตกลุ่มทรัพยากร เพิ่มทรัพยากรนี้โดยใช้โปรแกรมแก้ไขของคุณ ส่งค่า `budgetStartDate` จากการแมปพารามิเตอร์ของคุณ (อย่าประกาศพารามิเตอร์ซ้ำหากมีการประกาศไว้แล้ว) เปลี่ยนผู้รับและยืนยันว่าคุณมีสิทธิ์เขียนงบประมาณ

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

ผลลัพธ์ที่คาดหวัง: การตอบกลับมี `amount: 200` เกณฑ์ทั้งสองระดับ และผู้รับของคุณ ตรวจสอบ Cost Management ในพอร์ทัลเพื่อดูค่าใช้จ่ายจริง ข้อมูลต้นทุนล่าช้า และการแจ้งเตือนไม่จำเป็นต้องเกิดขึ้นในแบบฝึกหัดระยะสั้น

**เกณฑ์ความสำเร็จ:**
- [ ] สร้างการแจ้งเตือนงบประมาณใน Azure แล้ว
- [ ] กำหนดค่าการแจ้งเตือนทางอีเมลแล้ว
- [ ] ดูข้อมูลต้นทุนใน Azure Portal ได้
- [ ] ตั้งค่าเกณฑ์งบประมาณอย่างเหมาะสมแล้ว

## 💡 คำถามที่พบบ่อย

<details>
<summary><strong>ฉันจะลดต้นทุน Microsoft Foundry Models ระหว่างการพัฒนาได้อย่างไร</strong></summary>

1. **ตรวจสอบราคา**: ไม่มีโควตาฟรีรายเดือน 50,000 โทเค็นแบบครอบจักรวาลสำหรับโมเดล Azure OpenAI
2. **กำหนดขนาดความจุให้เหมาะสม**: โดยทั่วไป ความจุ `10` หมายถึง 10,000 TPM สำหรับโมเดลข้อความ Standard เหล่านี้ ไม่ใช่ 10 TPM การลดขีดจำกัดอัตรานี้ไม่ได้ลดราคาต่อโทเค็น
3. **ใช้ azd down**: ลบทรัพยากรที่ไม่จำเป็นเมื่อไม่ได้กำลังพัฒนา (วิธีนี้ไม่ใช่การยกเลิกการจัดสรร)
4. **แคชการตอบกลับ**: ใช้แคช Redis สำหรับคิวรีที่เกิดซ้ำ
5. **ใช้วิศวกรรมพรอมป์ต์**: ลดการใช้โทเค็นด้วยพรอมป์ต์ที่มีประสิทธิภาพ

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models แตกต่างจาก OpenAI API อย่างไร</strong></summary>

**Microsoft Foundry Models**:
- ความปลอดภัยและการปฏิบัติตามข้อกำหนดระดับองค์กร
- การผสานรวมเครือข่ายส่วนตัว
- การรับประกัน SLA
- การตรวจสอบสิทธิ์ Managed Identity
- มีโควตาที่สูงกว่าให้เลือก

**OpenAI API**: ข้อเสนอจากผู้ให้บริการ/API แยกต่างหาก ซึ่งมีโมเดลที่พร้อมใช้งาน ราคา การตรวจสอบสิทธิ์ และตัวเลือกการเชื่อมต่อระดับองค์กรของตนเอง โปรดเปรียบเทียบข้อเสนอปัจจุบัน แทนการสันนิษฐานว่าใช้ได้เฉพาะอินเทอร์เน็ตสาธารณะหรือมีโมเดลใหม่ก่อนเสมอ

เลือกตามข้อกำหนดขององค์กร ตัวอย่าง Managed Identity และ Private Link ที่จำเพาะกับ Azure ในหลักสูตรนี้ใช้กับบริการที่โฮสต์บน Azure ไม่ใช่โมเดล/ผู้ให้บริการทุกรายที่อยู่ในแค็ตตาล็อก Foundry
</details>

<details>
<summary><strong>ฉันจะแก้ไขข้อผิดพลาดโควตา Microsoft Foundry Models เกินกำหนดได้อย่างไร</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>ฉันสามารถใช้ข้อมูลของตัวเองกับ Microsoft Foundry Models ได้หรือไม่</strong></summary>

ได้! ใช้ **Azure AI Search** สำหรับ RAG (การสร้างเนื้อหาเสริมด้วยการดึงข้อมูล):

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

ดูเทมเพลต [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)
</details>


<summary><strong>ฉันจะรักษาความปลอดภัยให้กับจุดเชื่อมต่อโมเดล AI ได้อย่างไร</strong></summary>

**แนวทางปฏิบัติที่ดีที่สุด**:
1. ใช้ Managed Identity (ไม่ใช้คีย์ API)
2. เปิดใช้งาน Private Endpoints
3. กำหนดค่ากลุ่มความปลอดภัยเครือข่าย
4. ใช้การจำกัดอัตราการเรียกใช้
5. ใช้ Azure Key Vault สำหรับข้อมูลลับ

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## ชุมชนและการสนับสนุน

- **Microsoft Foundry Discord**: [ช่อง #Azure](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [ปัญหาและการพูดคุย](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [เอกสารอย่างเป็นทางการ](https://learn.microsoft.com/azure/ai-studio/)
- **ทักษะเอเจนต์**: [ทักษะ Microsoft Foundry บน skills.sh](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - ติดตั้งทักษะเอเจนต์ Azure + Foundry ในเอดิเตอร์ของคุณด้วย `npx skills add microsoft/github-copilot-for-azure`

---

**การนำทางบท:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 2 - การพัฒนาที่ให้ AI เป็นศูนย์กลาง
- **⬅️ บทก่อนหน้า**: [บทที่ 1: โปรเจ็กต์แรกของคุณ](../chapter-01-foundation/first-project.md)
- **➡️ ถัดไป**: [เอเจนต์ AI](agents.md)
- **🚀 บทถัดไป**: [บทที่ 3: การกำหนดค่า](../chapter-03-configuration/configuration.md)

**ต้องการความช่วยเหลือใช่ไหม** เข้าร่วมการพูดคุยในชุมชนของเรา หรือเปิด issue ในที่เก็บข้อมูล ชุมชน Azure AI + AZD พร้อมช่วยให้คุณประสบความสำเร็จ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->