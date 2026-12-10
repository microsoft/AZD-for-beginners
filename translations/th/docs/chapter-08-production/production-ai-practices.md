# แนวปฏิบัติที่ดีที่สุดสำหรับเวิร์กโหลด AI ในระบบ Production ด้วย AZD

**การนำทางบท:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 8 - รูปแบบสำหรับ Production และองค์กร
- **⬅️ บทก่อนหน้า**: [บทที่ 7: การแก้ไขปัญหา](../chapter-07-troubleshooting/debugging.md)
- **⬅️ เกี่ยวข้องด้วย**: [เวิร์กช็อป AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 จบหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)

## ภาพรวม

คู่มือนี้อธิบายรูปแบบการออกแบบ AI สำหรับ Production โดยใช้ Azure Developer CLI (AZD)นี่คือเอกสารอ้างอิงด้านการออกแบบ ไม่ใช่แอปพลิเคชันที่นำไปปรับใช้ได้หรือการรับรองความพร้อมสำหรับ Production

**ขอบเขตของตัวอย่าง:** เว้นแต่จะระบุไว้ชัดเจนว่าสมบูรณ์ ส่วนย่อยของ Bicep จะถือว่ามีพารามิเตอร์และทรัพยากรที่อ้างอิงอยู่ในเทมเพลตที่ครอบอยู่ โดยละเว้นอิมเมจโฮสต์/แผน บัญชีผู้ใช้ การกำหนดบทบาท การตั้งค่า DNS เอาต์พุต และการผสานรวมอื่น ๆ ที่จำเป็น เส้นทางบริการใน YAML และฮุก/สคริปต์ทดสอบเป็นเพียงไฟล์ตัวอย่างที่ต้องสร้างขึ้นใน **แอปพลิเคชันของคุณเอง**; หลักสูตรนี้ไม่มีไฟล์เหล่านั้นให้ ใช้ตัวอย่าง AZD ที่ทำงานได้เป็นจุดเริ่มต้น คอมไพล์โครงสร้างพื้นฐานให้ครบถ้วน และทดสอบในสภาพแวดล้อมที่แยกไว้ก่อนนำขึ้น Production

## ความท้าทายสำคัญที่กล่าวถึง

ข้อกังวลทั่วไปสำหรับ Production ได้แก่ การปรับใช้หลายบริการ การจัดการข้อมูลประจำตัวและข้อมูลลับ การปรับขนาด การควบคุมค่าใช้จ่าย และการตรวจสอบ คู่มือนี้ไม่ได้อ้างความแพร่หลายจากการวัดผล

## รูปแบบสถาปัตยกรรมสำหรับ AI ใน Production

### รูปแบบที่ 1: สถาปัตยกรรม AI แบบไมโครเซอร์วิส

**ควรใช้เมื่อ**: แอปพลิเคชัน AI ที่ซับซ้อนและมีความสามารถหลายด้าน

```mermaid
graph TD
    Frontend[Web Frontend] --- Gateway[API Gateway] --- LB[Load Balancer]
    Gateway --> Chat[Chat Service]
    Gateway --> Image[Image Service]
    Gateway --> Text[Text Service]
    Chat --> OpenAI[Microsoft Foundry Models]
    Image --> Vision[Computer Vision]
    Text --> DocIntel[Document Intelligence]
```

**การนำไปใช้ด้วย AZD**:

```yaml
# azure.yaml
name: enterprise-ai-platform
services:
  web:
    project: ./web
    host: staticwebapp
  api-gateway:
    project: ./api-gateway
    host: containerapp
  chat-service:
    project: ./services/chat
    host: containerapp
  vision-service:
    project: ./services/vision
    host: containerapp
  text-service:
    project: ./services/text
    host: containerapp
```

### รูปแบบที่ 2: การประมวลผล AI แบบขับเคลื่อนด้วยเหตุการณ์

**ควรใช้เมื่อ**: การประมวลผลแบบกลุ่ม การวิเคราะห์เอกสาร เวิร์กโฟลว์แบบอะซิงโครนัส

```bicep
// Event Hub for AI processing pipeline
resource eventHub 'Microsoft.EventHub/namespaces@2024-01-01' = {
  name: eventHubNamespaceName
  location: location
  sku: {
    name: 'Standard'
    tier: 'Standard'
    capacity: 1
  }
}

// Service Bus for reliable message processing
resource serviceBus 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
  name: serviceBusNamespaceName
  location: location
  sku: {
    name: 'Premium'
    tier: 'Premium'
    capacity: 1
  }
}

// Function App for processing
resource functionApp 'Microsoft.Web/sites@2023-01-01' = {
  name: functionAppName
  location: location
  kind: 'functionapp,linux'
  properties: {
    siteConfig: {
      appSettings: [
        {
          name: 'FUNCTIONS_EXTENSION_VERSION'
          value: '~4'
        }
        {
          name: 'AZURE_OPENAI_ENDPOINT'
          value: '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=openai-endpoint)'
        }
      ]
    }
  }
}
```

ส่วนนี้สร้างเพียงส่วนย่อยของ namespace ไม่ได้สร้างฮับ คิว การสมัครรับข้อมูล หรือทริกเกอร์ของ Function การทำให้ Function ทำงานได้จริงยังต้องมีแผนโฮสต์ รันไทม์/การกำหนดค่าพื้นที่จัดเก็บ การผูกข้อมูลประจำตัว RBAC และการเข้าถึงเครือข่าย การอ้างอิง Key Vault ต้องได้รับสิทธิ์อ่านข้อมูลลับ ส่วน URL ของปลายทางไม่ใช่ข้อมูลรับรอง

## การพิจารณาสุขภาพของ AI Agent

เมื่อเว็บแอปแบบดั้งเดิมมีปัญหา อาการมักคุ้นเคย เช่น หน้าเว็บโหลดไม่ขึ้น API ส่งข้อผิดพลาด หรือการปรับใช้ล้มเหลว แอปพลิเคชันที่ขับเคลื่อนด้วย AI ก็มีปัญหาแบบเดียวกันได้ แต่ยังอาจทำงานผิดพลาดในรูปแบบที่ละเอียดอ่อนกว่าและไม่แสดงข้อความผิดพลาดที่ชัดเจน

ส่วนนี้ช่วยให้คุณสร้างกรอบความคิดในการตรวจสอบเวิร์กโหลด AI เพื่อให้รู้ว่าควรเริ่มตรวจสอบจากจุดใดเมื่อมีสิ่งผิดปกติ

### สุขภาพของ Agent แตกต่างจากสุขภาพของแอปแบบดั้งเดิมอย่างไร

แอปแบบดั้งเดิมก็อาจมีข้อผิดพลาดด้านความถูกต้องที่สังเกตได้ยากเช่นกัน AI Agent เพิ่มคุณภาพการตอบกลับที่ไม่แน่นอนเข้ามาจากข้อกังวลทั่วไปเรื่องความพร้อมใช้งานและความถูกต้อง ลองคิดถึงสุขภาพของ Agent เป็นสองชั้น:

| ชั้น | สิ่งที่ต้องจับตา | ตรวจดูที่ใด |
|-------|--------------|---------------|
| **สุขภาพของโครงสร้างพื้นฐาน** | บริการกำลังทำงานอยู่หรือไม่ มีการจัดเตรียมทรัพยากรแล้วหรือยัง เข้าถึงปลายทางได้หรือไม่ | `azd monitor`สถานะสุขภาพของทรัพยากรใน Azure Portal บันทึกของคอนเทนเนอร์/แอป |
| **สุขภาพด้านพฤติกรรม** | Agent ตอบได้อย่างถูกต้องหรือไม่ การตอบกลับทันเวลาหรือไม่ มีการเรียกใช้โมเดลอย่างถูกต้องหรือไม่ | การติดตามใน Application Insights เมตริกเวลาแฝงของการเรียกโมเดล บันทึกคุณภาพการตอบกลับ |

สุขภาพของโครงสร้างพื้นฐานเป็นเรื่องคุ้นเคย ซึ่งเหมือนกันกับแอป azd ทั่วไป สุขภาพด้านพฤติกรรมเป็นชั้นใหม่ที่เวิร์กโหลด AI เพิ่มเข้ามา

### ตรวจสอบที่ใดเมื่อแอป AI ทำงานไม่เป็นไปตามที่คาด

หากแอปพลิเคชัน AI ของคุณไม่ได้ให้ผลลัพธ์ตามที่คาดไว้ ลองใช้รายการตรวจสอบเชิงแนวคิดนี้:

1. **เริ่มจากพื้นฐาน.** แอปกำลังทำงานอยู่หรือไม่ เชื่อมต่อกับส่วนที่ต้องพึ่งพาได้หรือไม่ ตรวจสอบ `azd monitor` และสถานะสุขภาพของทรัพยากรเช่นเดียวกับที่ทำกับแอปทั่วไป
2. **ตรวจสอบการเชื่อมต่อกับโมเดล.** แอปพลิเคชันของคุณเรียกใช้โมเดล AI ได้สำเร็จหรือไม่ การเรียกโมเดลที่ล้มเหลวหรือหมดเวลามักเป็นสาเหตุที่พบบ่อยที่สุดของปัญหาแอป AI และจะปรากฏในบันทึกของแอปพลิเคชัน
3. **ตรวจสอบอินพุตและข้อมูลพื้นฐานอย่างปลอดภัย.** คำตอบที่ผิดอาจเกิดจากการดึงข้อมูล คำสั่ง ข้อจำกัดของโมเดล หรือการทำงานของเครื่องมือ ใช้ข้อมูลวินิจฉัยที่จำกัดสิทธิ์การเข้าถึงและปกปิดข้อมูล ห้ามเปิดการบันทึกพรอมป์ต์และการตอบกลับ/แบบไม่เลือกกรองใน Production
4. **ตรวจสอบเวลาแฝงของการตอบกลับ.** การเรียกโมเดล AI ใช้เวลานานกว่าการเรียก API ทั่วไป หากแอปของคุณดูช้า ให้ตรวจสอบว่าเวลาตอบกลับของโมเดลเพิ่มขึ้นหรือไม่ ซึ่งอาจบ่งชี้ถึงการจำกัดอัตรา ขีดจำกัดด้านความจุ หรือความแออัดในระดับภูมิภาค
5. **เฝ้าระวังสัญญาณด้านค่าใช้จ่าย.** การใช้โทเค็นหรือการเรียก API ที่เพิ่มขึ้นอย่างไม่คาดคิดอาจบ่งชี้ว่ามีลูป พรอมป์ต์ที่กำหนดค่าไม่ถูกต้อง หรือมีการลองใหม่มากเกินไป

คุณไม่จำเป็นต้องเชี่ยวชาญเครื่องมือด้านการสังเกตการณ์ระบบในทันที ประเด็นสำคัญคือแอปพลิเคชัน AI มีพฤติกรรมอีกชั้นหนึ่งที่ต้องตรวจสอบ และระบบตรวจสอบในตัวของ azd (`azd monitor`) ช่วยให้คุณเริ่มตรวจสอบทั้งสองชั้นได้

---

## แนวปฏิบัติที่ดีที่สุดด้านความปลอดภัย

### 1. โมเดลความปลอดภัยแบบ Zero Trust

**แนวทางการนำไปใช้**:
- ไม่มีการสื่อสารระหว่างบริการโดยไม่ยืนยันตัวตน
- การเรียก API ทั้งหมดใช้ managed identities
- แยกเครือข่ายด้วย private endpoints
- การควบคุมการเข้าถึงตามสิทธิ์เท่าที่จำเป็น

```bicep
// Managed Identity for each service
resource chatServiceIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'chat-service-identity'
  location: location
}

// Role assignments with minimal permissions
resource openAIUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, chatServiceIdentity.id, '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: chatServiceIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 2. การจัดการข้อมูลลับอย่างปลอดภัย

**รูปแบบการผสานรวม Key Vault**:

```bicep
// Key Vault with proper access policies
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    sku: {
      family: 'A'
      name: 'standard' // Premium is needed for HSM-backed keys, not ordinary secrets
    }
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    enablePurgeProtection: true    // Prevent accidental deletion
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Optional legacy key-auth alternative; omit when using Entra ID.
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
    attributes: {
      enabled: true
    }
  }
}
```

กำหนดข้อมูลประจำตัวของรันไทม์ `Key Vault Secrets User` ในขอบเขตที่เหมาะสมและผูกเข้ากับโฮสต์ `enableRbacAuthorization` เพียงอย่างเดียวไม่ได้ให้สิทธิ์เข้าถึง ควรเลือกใช้การยืนยันตัวตน OpenAI ด้วย managed identity ร่วมกับ `disableLocalAuth: true`ข้อมูลลับที่เป็นคีย์ซึ่งเลือกใช้ได้จะเหมาะสมก็ต่อเมื่อบัญชีเปิดใช้คีย์โดยตั้งใจ และตัวตนที่ใช้จัดเตรียมทรัพยากรก็ต้องมีสิทธิ์เขียนข้อมูลลับด้วย

### 3. ความปลอดภัยของเครือข่าย

**การกำหนดค่า Private Endpoint**:

```bicep
// Virtual Network for AI services
resource virtualNetwork 'Microsoft.Network/virtualNetworks@2023-04-01' = {
  name: vnetName
  location: location
  properties: {
    addressSpace: {
      addressPrefixes: ['10.0.0.0/16']
    }
    subnets: [
      {
        name: 'ai-services-subnet'
        properties: {
          addressPrefix: '10.0.1.0/24'
          privateEndpointNetworkPolicies: 'Disabled'
        }
      }
      {
        name: 'app-services-subnet'
        properties: {
          addressPrefix: '10.0.2.0/24'
          delegations: [
            {
              name: 'Microsoft.Web/serverFarms'
              properties: {
                serviceName: 'Microsoft.Web/serverFarms'
              }
            }
          ]
        }
      }
    ]
  }
}

// Private endpoints for all AI services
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

Private endpoints ยังต้องมี private DNS zone groups/ลิงก์ VNet และการผสานรวม VNet ของแอปพลิเคชัน ทั้งนี้ไม่ได้ปิดกั้นการเข้าถึงแบบสาธารณะโดยอัตโนมัติ ให้ปิดการเข้าถึงเครือข่ายสาธารณะของบัญชี AI อย่างชัดเจน หลังจากตรวจสอบการเชื่อมต่อแบบส่วนตัวและการเข้าถึงสำหรับการปรับใช้แล้ว

## ประสิทธิภาพและการปรับขนาด

### 1. กลยุทธ์การปรับขนาดอัตโนมัติ

**การปรับขนาดอัตโนมัติของ Container Apps**:

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'http'
      }
    }
    template: {
      scale: {
        minReplicas: 2  // Always have 2 instances minimum
        maxReplicas: 50 // Scale up to 50 for high load
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '20'  // Scale when >20 concurrent requests
              }
            }
          }
          {
            name: 'cpu-scaling'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'  // Scale when CPU >70%
              }
            }
          }
        ]
      }
    }
  }
}
```

### 2. กลยุทธ์การแคช

**Redis Cache สำหรับการตอบกลับจาก AI**:

```bicep
// Legacy Azure Cache for Redis example (not recommended for new deployments)
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Premium'
      family: 'P'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
    redisConfiguration: {
      'maxmemory-policy': 'allkeys-lru'
    }
    // Sharding distributes data; replication/failover provides availability.
    shardCount: 2
  }
}

// Cache configuration in application
var cacheConnectionString = '${redisCache.properties.hostName}:6380,password=${redisCache.listKeys().primaryKey},ssl=True,abortConnect=False'
```

Azure Cache for Redis Basic/Standard/Premium อยู่ในช่วง [เตรียมยุติการให้บริการ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)ควรใช้ Azure Managed Redis สำหรับการออกแบบใหม่ และใช้การกำหนดค่า SKU ข้อมูลประจำตัว และ TLS ตามเอกสาร แทนการคัดลอกทรัพยากรรุ่นเก่านี้ไปใช้ในระบบ Production ใหม่ บรรทัด connection string เป็นเพียงตัวแทนที่ใช้งานไม่ได้ ไม่ใช่ข้อมูลรับรอง แบ่งพาร์ติชันคีย์แคชตามการอนุญาต คำสั่ง/และเวอร์ชันการดึงข้อมูล พร้อมกำหนดวันหมดอายุ แคชที่ใช้ร่วมกันและอิงเฉพาะคิวรีอาจเปิดเผยข้อมูลของผู้ใช้อื่น

### 3. การทำ Load Balancing และการจัดการทราฟฟิก

**Application Gateway พร้อม WAF**:

```bicep
// Application Gateway with Web Application Firewall
resource applicationGateway 'Microsoft.Network/applicationGateways@2023-04-01' = {
  name: appGatewayName
  location: location
  properties: {
    sku: {
      name: 'WAF_v2'
      tier: 'WAF_v2'
      capacity: 2
    }
    webApplicationFirewallConfiguration: {
      enabled: true
      firewallMode: 'Prevention'
      ruleSetType: 'OWASP'
      ruleSetVersion: '3.2'
    }
    // Backend pools for AI services
    backendAddressPools: [
      {
        name: 'ai-services-pool'
        properties: {
          backendAddresses: [
            {
              fqdn: '${containerApp.properties.configuration.ingress.fqdn}'
            }
          ]
        }
      }
    ]
  }
}
```

ทรัพยากรเกตเวย์นี้เป็นเพียงส่วนหนึ่ง การปรับใช้จริงยังต้องมีซับเน็ตของเกตเวย์/การกำหนดค่า IP ของส่วนหน้า IP และพอร์ตของส่วนหน้า ตัวรับฟัง TLS/ใบรับรอง การตั้งค่า HTTP ของแบ็กเอนด์/โพรบ กฎการกำหนดเส้นทางและลำดับความสำคัญ รวมถึงนโยบาย WAF ที่ผ่านการตรวจทาน ชื่อโฮสต์ TLS/SNI และการยืนยันตัวตนต้องตรงกับแบ็กเอนด์ Container App

## 💰 การเพิ่มประสิทธิภาพค่าใช้จ่าย

### 1. การเลือกขนาดทรัพยากรให้เหมาะสม

**การกำหนดค่าตามสภาพแวดล้อม**:

ชื่อเหล่านี้เป็น **อินพุตตัวอย่างสำหรับเทมเพลตที่กำหนดเอง**, ไม่ใช่การตั้งค่า AZD โดยอัตโนมัติ ให้แมปแต่ละรายการเข้ากับ `infra/main.parameters.json`/การกำหนดค่า Bicep และโฮสต์ก่อน ตัวอย่างเช่น ตัวอย่าง RAG ใช้ `AZURE_SEARCH_SERVICE_SKU` และ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`ไม่ใช่ชื่อทั่วไปด้านล่าง กำหนดหน่วยความจำของ Container Apps โดยใช้หน่วยที่รองรับ เช่น `1Gi` ในทรัพยากรจริง ใช้การเปลี่ยนแปลงโครงสร้างพื้นฐานด้วย `azd up` หรือ `azd provision`; `azd deploy` เพียงอย่างเดียวไม่ได้ใช้การเปลี่ยนแปลง Bicep

```bash
# Development environment
azd env new development
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set CONTAINER_CPU 0.5
azd env set CONTAINER_MEMORY 1.0

# Production environment  
azd env new production
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 100
azd env set AZURE_SEARCH_SKU "standard"
azd env set CONTAINER_CPU 2.0
azd env set CONTAINER_MEMORY 4.0
```

### 2. การตรวจสอบค่าใช้จ่ายและงบประมาณ

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Cost management and budgets
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 2000  // In the billing currency, not necessarily USD
    category: 'Cost'
    notifications: {
      warning: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'finance@company.com'
          'engineering@company.com'
        ]
        contactRoles: [
          'Owner'
          'Contributor'
        ]
      }
      critical: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 95
        contactEmails: [
          'cto@company.com'
        ]
      }
    }
  }
}
```

เปลี่ยนผู้รับตัวอย่างและตรวจสอบสิทธิ์/ในขอบเขตที่กำหนด การแจ้งเตือนงบประมาณใช้ข้อมูลการเรียกเก็บเงินที่ล่าช้า และไม่ได้บังคับจำกัดการใช้จ่าย

### 3. การเพิ่มประสิทธิภาพการใช้โทเค็น

**การจัดการค่าใช้จ่าย OpenAI**:

นี่เป็นเพียงวิธีประมาณค่าแบบง่ายโดยอิงจำนวนอักขระสำหรับตัวอย่าง UI **ไม่ใช่** ตัวตรวจสอบขีดจำกัดโทเค็นของโมเดล โค้ด Production ต้องใช้ตัวแปลงข้อความเป็นโทเค็นที่เหมาะกับโมเดลที่นำไปใช้จริง และคำนึงถึงคำสั่งระบบ สคีมาของเครื่องมือ ประวัติการสนทนา และงบประมาณเอาต์พุต หากข้อความของผู้ใช้ใหญ่เกินไป ให้ปฏิเสธแทนการตัดข้อความทิ้งโดยไม่แจ้ง

```typescript
// Application-level token optimization
class TokenOptimizer {
  private readonly maxTokens = 4000;
  private readonly reserveTokens = 500;
  
  optimizePrompt(userInput: string, context: string): string {
    const availableTokens = this.maxTokens - this.reserveTokens;
    if (this.estimateTokens(userInput) + 8 >= availableTokens) {
      throw new Error("User input exceeds the illustrative prompt budget");
    }
    const estimatedTokens = this.estimateTokens(userInput + context) + 8;
    
    if (estimatedTokens > availableTokens) {
      // Truncate context, not user input
      context = this.truncateContext(context, Math.max(0, availableTokens - this.estimateTokens(userInput) - 8));
    }
    
    return `${context}\n\nUser: ${userInput}`;
  }
  
  private estimateTokens(text: string): number {
    // Rough estimation: 1 token ≈ 4 characters
    return Math.ceil(text.length / 4);
  }

  private truncateContext(text: string, estimatedBudget: number): string {
    return text.slice(0, Math.max(0, estimatedBudget) * 4);
  }
}
```

## การตรวจสอบและการสังเกตการณ์ระบบ

### 1. Application Insights แบบครอบคลุม

```bicep
// Application Insights with advanced features
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
    SamplingPercentage: 100  // Ingestion setting; review cost and SDK sampling separately
    DisableIpMasking: false  // Retain IP masking
  }
}

// Custom metrics for AI operations
resource aiMetricAlerts 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: 'ai-high-error-rate'
  location: 'global'
  properties: {
    description: 'Alert when failed request count exceeds 10 in five minutes'
    severity: 2
    enabled: true
    scopes: [
      applicationInsights.id
    ]
    evaluationFrequency: 'PT1M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'high-error-rate'
          metricName: 'requests/failed'
          operator: 'GreaterThan'
          threshold: 10
          timeAggregation: 'Count'
        }
      ]
    }
  }
}
```

### 2. การตรวจสอบเฉพาะด้าน AI

**แดชบอร์ดแบบกำหนดเองสำหรับเมตริก AI**:

```json
{
  "dashboard": {
    "name": "AI Application Monitoring",
    "tiles": [
      {
        "name": "OpenAI Request Volume",
        "query": "dependencies | where target contains 'openai' | summarize count() by bin(timestamp, 5m)"
      },
      {
        "name": "AI Response Latency",
        "query": "dependencies | where target contains 'openai' | summarize avg(duration) by bin(timestamp, 5m)"
      },
      {
        "name": "Token Usage",
        "query": "customMetrics | where name == 'openai_tokens_used' | summarize sum(value) by bin(timestamp, 1h)"
      },
      {
        "name": "Cost per Hour",
        "query": "customMetrics | where name == 'openai_cost' | summarize sum(value) by bin(timestamp, 1h)"
      }
    ]
  }
}
```

JSON นี้เป็นเพียงร่างที่แอปพลิเคชันกำหนดเอง ไม่ใช่สคีมาแดชบอร์ด Azure Portal ที่นำเข้าได้ ส่วนโทเค็น/คิวรีค่าใช้จ่ายต้องอาศัยให้แอปของคุณส่งเมตริกแบบกำหนดเองเหล่านั้นตามชื่อที่ระบุ AZD ไม่ได้สร้างเมตริกเหล่านี้ ปรับตัวกรอง dependency ให้ตรงกับปลายทางโมเดลจริงของคุณ/และชื่อ span

### 3. การตรวจสอบสถานะและเวลาทำงาน

```bicep
// Application Insights availability tests
resource availabilityTest 'Microsoft.Insights/webtests@2022-06-15' = {
  name: 'ai-app-availability-test'
  location: location
  tags: {
    'hidden-link:${applicationInsights.id}': 'Resource'
  }
  properties: {
    SyntheticMonitorId: 'ai-app-availability-test'
    Name: 'AI Application Availability Test'
    Description: 'Tests AI application endpoints'
    Enabled: true
    Frequency: 300  // 5 minutes
    Timeout: 120    // 2 minutes
    Kind: 'standard'
    Locations: [
      {
        Id: 'us-east-2-azr'
      }
      {
        Id: 'us-west-2-azr'
      }
    ]
    Request: {
      RequestUrl: 'https://${webApp.properties.defaultHostName}/health'
      HttpVerb: 'GET'
      FollowRedirects: true
      ParseDependentRequests: false
    }
    ValidationRules: {
      ExpectedHttpStatusCode: 200
      SSLCheck: true
      SSLCertRemainingLifetimeCheck: 7
    }
  }
}
```

## การกู้คืนจากภัยพิบัติและความพร้อมใช้งานสูง

การทดสอบก่อนหน้านี้ถือว่ามีทรัพยากร App Service `webApp` และ Application Insights อยู่แล้ว การทดสอบความพร้อมใช้งานแบบ Standard มีค่าใช้จ่ายและต้องใช้ปลายทางที่เข้าถึงได้ แอปที่เข้าถึงได้เฉพาะภายในต้องมีรูปแบบการตรวจสอบส่วนตัวที่เหมาะสม การทดสอบ URL ping เลิกใช้แล้ว ให้ใช้ [การทดสอบความพร้อมใช้งานแบบ Standard](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. การปรับใช้หลายภูมิภาค

```yaml
# azure.yaml - Multi-region configuration
name: ai-app-multiregion
services:
  api-primary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: eastus
  api-secondary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: westus2
```

```bicep
// Separate App Service topology, not the Container Apps declarations above
resource trafficManager 'Microsoft.Network/trafficManagerProfiles@2022-04-01' = {
  name: trafficManagerProfileName
  location: 'global'
  properties: {
    profileStatus: 'Enabled'
    trafficRoutingMethod: 'Priority'
    dnsConfig: {
      relativeName: trafficManagerProfileName
      ttl: 30
    }
    monitorConfig: {
      protocol: 'HTTPS'
      port: 443
      path: '/health'
      intervalInSeconds: 30
      toleratedNumberOfFailures: 3
      timeoutInSeconds: 10
    }
    endpoints: [
      {
        name: 'primary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: primaryAppService.id
          endpointStatus: 'Enabled'
          priority: 1
        }
      }
      {
        name: 'secondary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: secondaryAppService.id
          endpointStatus: 'Enabled'
          priority: 2
        }
      }
    ]
  }
}
```

ตัวแปรสภาพแวดล้อมไม่ได้เป็นตัวเลือกตำแหน่งที่ตั้งของทรัพยากร IaC ต้องจัดเตรียมโฮสต์แยกกันในแต่ละภูมิภาค และผูกบริการแต่ละรายการด้วยแท็ก `resourceName` หรือ `azd-service-name` แท็ก ส่วนตัวอย่าง Traffic Manager เป็น **โทโพโลยี App Service แยกต่างหาก** (`primaryAppService`/`secondaryAppService`)ไม่ใช่การกำหนดเส้นทางสำหรับการประกาศ Container Apps โดย Container Apps ต้องมีปลายทางภายนอกที่กำหนดค่าอย่างเหมาะสม/front door, TLS/การกำหนดเส้นทางโดเมนแบบกำหนดเอง และโพรบตรวจสอบสถานะ

### 2. การสำรองและกู้คืนข้อมูล

```bicep
// Backup configuration for critical data
resource backupVault 'Microsoft.DataProtection/backupVaults@2023-05-01' = {
  name: backupVaultName
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    storageSettings: [
      {
        datastoreType: 'VaultStore'
        type: 'LocallyRedundant'
      }
    ]
  }
}

```

วอลต์เพียงอย่างเดียวไม่ได้สำรองข้อมูลใด ๆ ให้กำหนด **นโยบายที่รองรับและอินสแตนซ์สำรองที่จำเพาะต่อเวิร์กโหลด**, สิทธิ์ของแหล่งข้อมูล ระยะเวลาเก็บรักษา และการทดสอบการกู้คืน โดยใช้ [เมทริกซ์การรองรับ Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix)ไม่มีนโยบาย Azure Backup แบบทั่วไปสำหรับการปรับใช้โมเดล Azure OpenAI ที่โฮสต์อยู่ เก็บโครงสร้างพื้นฐาน/และคำจำกัดความการปรับใช้โมเดลไว้ในการควบคุมเวอร์ชันซอร์สโค้ด ปกป้องเอกสารที่อัปโหลด ข้อมูลแอปพลิเคชัน และอาร์ติแฟกต์การปรับแต่งแบบละเอียด โดยใช้คุณสมบัติการสำรองข้อมูลและ/การส่งออกที่บริการต้นทางแต่ละแห่งรองรับ กำหนดและทดสอบ RPO/และ RTO อย่างชัดเจน

## การผสานรวม DevOps และ/CD

### 1. เวิร์กโฟลว์ GitHub Actions

```yaml
# .github/workflows/deploy-ai-app.yml
name: Deploy AI Application

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
          
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest
          
      - name: Run tests
        run: pytest tests/
        
      - name: AI Safety Tests
        run: |
          python scripts/test_ai_safety.py
          python scripts/validate_prompts.py

```

นี่คือ **ส่วนที่ใช้สำหรับการทดสอบเท่านั้น** ของเวิร์กโฟลว์ และถือว่าคุณได้สร้าง `requirements.txt`, `tests/`และสคริปต์ความปลอดภัยทั้งสองแล้ว เพิ่มงานจัดเตรียมทรัพยากรที่ยืนยันตัวตนด้วย OIDC/และงานปรับใช้จาก [CI/การกำหนดค่าไปป์ไลน์ CD](#cicd-pipeline-configuration)พร้อมด้วย `needs: test`ทริกเกอร์ push ที่เชื่อถือได้/ทริกเกอร์ด้วยตนเอง และสภาพแวดล้อม GitHub ที่มีการป้องกัน อย่าปรับใช้โค้ดจาก pull request ที่ไม่น่าเชื่อถือพร้อมข้อมูลรับรองคลาวด์ Runner ใหม่จะไม่มีสภาพแวดล้อม AZD ในเครื่องที่เลือกไว้ ให้ระบุอินพุตสภาพแวดล้อม/การสมัครใช้งาน/และตำแหน่งที่ตั้ง แล้วใช้ `azd auth login`แทนการใช้เพียง `azure/login`.

### 2. การตรวจสอบความถูกต้องของโครงสร้างพื้นฐาน

```bash
# scripts/validate_infrastructure.sh
#!/bin/bash
set -euo pipefail

echo "Validating AI infrastructure deployment..."

# Requires Azure CLI login and the resource group selected explicitly.
: "${AZURE_RESOURCE_GROUP:?Set AZURE_RESOURCE_GROUP}"
: "${AZURE_OPENAI_NAME:?Set AZURE_OPENAI_NAME}"
: "${AZURE_OPENAI_CHAT_DEPLOYMENT:?Set the actual deployment name}"

# A successful empty list is not proof that resources exist.
types=("Microsoft.CognitiveServices/accounts" "Microsoft.Search/searchServices"
       "Microsoft.Storage/storageAccounts" "Microsoft.KeyVault/vaults")
for resource_type in "${types[@]}"; do
    count=$(az resource list --resource-group "$AZURE_RESOURCE_GROUP" \
        --resource-type "$resource_type" --query "length(@)" -o tsv)
    if [[ "$count" -lt 1 ]]; then
        echo "ERROR: No $resource_type found in $AZURE_RESOURCE_GROUP"
        exit 1
    fi
done

# Validate OpenAI model deployments
echo "Validating OpenAI model deployments..."
state=$(az cognitiveservices account deployment show \
  --name "$AZURE_OPENAI_NAME" --resource-group "$AZURE_RESOURCE_GROUP" \
  --deployment-name "$AZURE_OPENAI_CHAT_DEPLOYMENT" \
  --query "properties.provisioningState" -o tsv)
if [[ "$state" != "Succeeded" ]]; then
    echo "ERROR: Required model deployment is not provisioned successfully"
    exit 1
fi

echo "Infrastructure validation completed successfully!"
```

ผลที่คาดหวัง: ออกจากการทำงานด้วยรหัสศูนย์และแสดงข้อความเสร็จสมบูรณ์เฉพาะเมื่อมีประเภทที่คาดไว้ทั้งหมดและมีการจัดเตรียมการปรับใช้โมเดลตามที่ระบุแล้วเท่านั้น การตรวจสอบนี้เช็กบัญชีทรัพยากร/สถานะการจัดเตรียม **ไม่ใช่** สถานะสุขภาพของทรัพยากร โทโพโลยีที่ถูกต้องครบถ้วน RBAC การเข้าถึงเครือข่าย หรือพฤติกรรมของโมเดล ปรับประเภทที่คาดไว้ให้ตรงกับสถาปัตยกรรมของคุณ จากนั้นทดสอบความพร้อมของแอปพลิเคชันแยกต่างหากโดยยืนยันตัวตน

## รายการตรวจสอบความพร้อมสำหรับ Production

### ความปลอดภัย ✅
- [ ] บริการทั้งหมดใช้ managed identities
- [ ] จัดเก็บข้อมูลลับไว้ใน Key Vault
- [ ] กำหนดค่า private endpoints แล้ว
- [ ] ติดตั้ง Network Security Groups แล้ว
- [ ] ใช้ RBAC โดยให้สิทธิ์เท่าที่จำเป็น
- [ ] เปิดใช้ WAF บนปลายทางสาธารณะ

### ประสิทธิภาพ ✅
- [ ] กำหนดค่าการปรับขนาดอัตโนมัติแล้ว
- [ ] นำการแคชมาใช้แล้ว
- [ ] ตั้งค่า Load Balancing แล้ว
- [ ] ใช้ CDN สำหรับเนื้อหาแบบคงที่
- [ ] ใช้ connection pooling กับฐานข้อมูล
- [ ] เพิ่มประสิทธิภาพการใช้โทเค็นแล้ว

### การตรวจสอบ ✅
- [ ] กำหนดค่า Application Insights แล้ว
- [ ] กำหนดเมตริกแบบกำหนดเองแล้ว
- [ ] ตั้งค่ากฎการแจ้งเตือนแล้ว
- [ ] สร้างแดชบอร์ดแล้ว
- [ ] นำการตรวจสอบสถานะมาใช้แล้ว
- [ ] กำหนดนโยบายการเก็บรักษาบันทึกแล้ว

### ความเชื่อถือได้ ✅
- [ ] ปรับใช้หลายภูมิภาคแล้ว
- [ ] มีแผนสำรองและกู้คืนข้อมูลแล้ว
- [ ] นำ circuit breakers มาใช้แล้ว
- [ ] กำหนดค่านโยบายการลองใหม่แล้ว
- [ ] รองรับการลดระดับการทำงานอย่างเหมาะสม
- [ ] มีปลายทางตรวจสอบสถานะแล้ว

### การจัดการค่าใช้จ่าย ✅
- [ ] กำหนดค่าการแจ้งเตือนงบประมาณแล้ว
- [ ] เลือกขนาดทรัพยากรให้เหมาะสมแล้ว
- [ ] ส่วนลดสำหรับ/Dev และ test ถูกนำมาใช้แล้ว
- [ ] ซื้อ Reserved Instances แล้ว
- [ ] มีแดชบอร์ดตรวจสอบค่าใช้จ่ายแล้ว
- [ ] ทบทวนค่าใช้จ่ายเป็นประจำ

### การปฏิบัติตามข้อกำหนด ✅
- [ ] เป็นไปตามข้อกำหนดด้านสถานที่จัดเก็บข้อมูล
- [ ] เปิดใช้การบันทึกการตรวจสอบแล้ว
- [ ] ใช้นโยบายการปฏิบัติตามข้อกำหนดแล้ว
- [ ] นำพื้นฐานด้านความปลอดภัยมาใช้แล้ว
- [ ] ประเมินความปลอดภัยเป็นประจำ
- [ ] มีแผนรับมือเหตุการณ์แล้ว

## เกณฑ์มาตรฐานประสิทธิภาพ

### เป้าหมายตัวอย่างสำหรับ Production

ค่าเหล่านี้เป็น SLO ตัวอย่างที่ต้องตกลงและทดสอบโหลด ไม่ใช่เกณฑ์มาตรฐานที่วัดได้หรือการรับประกัน เวลาแฝงของการตอบกลับขึ้นอยู่กับโมเดลและ/ความยาวเอาต์พุต ส่วนค่าใช้จ่ายโทเค็นรายเดือนขึ้นอยู่กับทราฟฟิกและราคา ไม่ใช่จำนวนโทเค็นเพียงอย่างเดียว

| เมตริก | เป้าหมาย | การตรวจสอบ |
|--------|--------|------------|
| **เวลาตอบกลับ** | < 2 วินาที | Application Insights |
| **ความพร้อมใช้งาน** | 99.9% | การตรวจสอบเวลาทำงาน |
| **อัตราข้อผิดพลาด** | < 0.1% | บันทึกของแอปพลิเคชัน |
| **ค่าใช้จ่ายของโมเดล** | < $500/เดือน (งบประมาณตัวอย่าง) | การจัดการค่าใช้จ่าย |
| **ผู้ใช้พร้อมกัน** | 1000+ | 1000+ |
| **ระยะเวลากู้คืน** | < 1 ชั่วโมง | การทดสอบการกู้คืนจากภัยพิบัติ |

### การทดสอบโหลด

ต่อไปนี้เป็นโครงร่างอินเทอร์เฟซสำหรับสคริปต์ทดสอบโหลด **คุณต้องนำไปใช้งานเอง**; ที่เก็บนี้ไม่มี `scripts/load_test.py`กำหนดเพย์โหลดคำขอ การตรวจสอบสิทธิ์ เวิร์กโหลดที่เป็นตัวแทน ค่าเปอร์เซ็นไทล์ของเวลาแฝง/การตรวจสอบข้อผิดพลาด และเพดานค่าใช้จ่ายในเครื่องมือทดสอบโหลดที่คุณเลือกก่อนเรียกใช้:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 แนวทางปฏิบัติที่ดีจากชุมชน

อ้างอิงความคิดเห็นจากชุมชน Microsoft Foundry Discord:

### คำแนะนำยอดนิยมจากชุมชน:

1. **เริ่มจากเล็ก ๆ แล้วค่อยขยาย**: เริ่มด้วย SKU พื้นฐานและปรับขนาดตามการใช้งานจริง
2. **ตรวจสอบทุกอย่าง**: ตั้งค่าการตรวจสอบอย่างครอบคลุมตั้งแต่วันแรก
3. **ทำให้ความปลอดภัยเป็นอัตโนมัติ**: ใช้โครงสร้างพื้นฐานเป็นโค้ดเพื่อให้การรักษาความปลอดภัยสอดคล้องกัน
4. **ทดสอบอย่างละเอียด**: รวมการทดสอบเฉพาะ AI ไว้ในไปป์ไลน์ของคุณ
5. **วางแผนค่าใช้จ่าย**: ตรวจสอบการใช้โทเค็นและตั้งการแจ้งเตือนงบประมาณตั้งแต่เนิ่น ๆ

### ข้อผิดพลาดที่พบบ่อยซึ่งควรหลีกเลี่ยง:

- ❌ ฝังคีย์ API ไว้ในโค้ด
- ❌ ไม่ตั้งค่าการตรวจสอบที่เหมาะสม
- ❌ มองข้ามการปรับค่าใช้จ่ายให้เหมาะสม
- ❌ ไม่ทดสอบสถานการณ์ความล้มเหลว
- ❌ ปรับใช้โดยไม่มีการตรวจสอบสถานะ

## คำสั่งและส่วนขยาย AZD AI CLI

AZD มีชุดคำสั่งและส่วนขยายเฉพาะสำหรับ AI ที่เพิ่มขึ้นอย่างต่อเนื่อง เพื่อช่วยให้เวิร์กโฟลว์ AI สำหรับใช้งานจริงมีประสิทธิภาพยิ่งขึ้น เครื่องมือเหล่านี้เชื่อมช่องว่างระหว่างการพัฒนาในเครื่องกับการปรับใช้เวิร์กโหลด AI ในระบบจริง

> **อัปเดต Foundry GA (2026-11-09):** ชุด `microsoft.foundry` เข้าสู่สถานะ **1.0 / พร้อมใช้งานทั่วไป** เมื่อวันที่ [5 พฤศจิกายน 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)ใช้ **`azd >= 1.37.0`** สำหรับเวิร์กโฟลว์นี้ ส่วนการทบทวน `azd 1.37.2`ก่อนหน้านี้ ซึ่งครอบคลุม agents beta.23 และ evaluations beta.2 จะเก็บไว้ด้านล่างในฐานะประวัติการย้ายระบบ ไม่ใช่เวอร์ชันชุดปัจจุบัน นี่คือการ/ตรวจทานแหล่งข้อมูลในเอกสาร ไม่ใช่การตรวจสอบการปรับใช้จริง หรือการยืนยันว่าทุกส่วนขยาย API หรือฟีเจอร์พรีวิวที่เป็นทางเลือกพร้อมใช้งานทั่วไปแล้ว

### ส่วนขยาย AZD สำหรับ AI

AZD ใช้ระบบส่วนขยายเพื่อเพิ่มความสามารถเฉพาะสำหรับ AI ติดตั้งและจัดการส่วนขยายด้วยคำสั่งต่อไปนี้:

```bash
# List all available extensions (including AI)
azd extension list

# Inspect installed versions
azd version
azd ext list --installed

# Install the GA Foundry bundle
azd ext install microsoft.foundry

# Install the separate Foundry evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Upgrade the Foundry bundle
azd ext upgrade microsoft.foundry
```

**ส่วนขยาย AI ที่มีให้ใช้งาน:**

| ส่วนขยาย | วัตถุประสงค์ | สถานะ |
|-----------|---------|--------|
| `microsoft.foundry` | เมตาแพ็กเกจที่ติดตั้งส่วนขยายหลักเจ็ดรายการด้านล่าง โดยไม่มีกลุ่มคำสั่งเป็นของตัวเอง | ชุด GA 1.0 |
| `azure.ai.agents` | `azd ai agent`: การตั้งค่าเอเจนต์ การเรียกใช้ในเครื่อง และการดำเนินงาน | รวมอยู่ด้วย; มีการกำหนดเวอร์ชันแยกต่างหาก |
| `azure.ai.connections` | `azd ai connection`: การเชื่อมต่อโปรเจกต์ | รวมอยู่ด้วย; มีการกำหนดเวอร์ชันแยกต่างหาก |
| `azure.ai.inspector` | `azd ai inspector`: UI ของ Agent Inspector ในเครื่อง | รวมอยู่ด้วย; มีการกำหนดเวอร์ชันแยกต่างหาก |
| `azure.ai.projects` | `azd ai project`: ทรัพยากรโปรเจกต์และการปรับใช้โมเดล | รวมอยู่ด้วย; มีการกำหนดเวอร์ชันแยกต่างหาก |
| `azure.ai.routines` | `azd ai routine`: กำหนดการและทริกเกอร์ | รวมอยู่ด้วย; มีการกำหนดเวอร์ชันแยกต่างหาก |
| `azure.ai.skills` | `azd ai skill`: แนวทางพฤติกรรมที่นำกลับมาใช้ซ้ำได้ | รวมอยู่ด้วย; มีการกำหนดเวอร์ชันแยกต่างหาก |
| `azure.ai.toolboxes` | `azd ai toolbox`: ชุดเครื่องมือที่กำหนดเวอร์ชัน | รวมอยู่ด้วย; มีการกำหนดเวอร์ชันแยกต่างหาก |
| `azure.ai.evaluations` | ชุดข้อมูลประเมิน ตัวประเมิน กลุ่มการประเมิน และการเรียกใช้ | ติดตั้งแยกต่างหาก/รุ่น |
| `azure.ai.dataset` | การลงทะเบียนและกำหนดเวอร์ชันชุดข้อมูล | ติดตั้งแยกต่างหาก/รุ่น |
| `azure.ai.finetune` | การปรับแต่งโมเดล Foundry | ติดตั้งแยกต่างหาก/รุ่น |
| `azure.ai.models` | โมเดลแบบกำหนดเองของ Foundry | ติดตั้งแยกต่างหาก/รุ่น |

การติดตั้ง `azure.ai.agents` แยกเป็นรายตัวก็ยังรองรับและจะติดตั้งการขึ้นต่อกันให้ด้วย; ชุดรวมเป็นค่าเริ่มต้นของหลักสูตรสำหรับเวิร์กโฟลว์ GA การที่ชุดรวมเป็น GA ไม่ได้หมายความว่าฟีเจอร์เสริมของทุกองค์ประกอบมีสถานะพร้อมใช้งานทั่วไป ดู [การจัดแพ็กเกจและการตรวจสอบส่วนขยาย](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) และตรวจสอบวิธีใช้คำสั่งที่ติดตั้งไว้ก่อนนำไปใช้

> อัปเกรด CLI หลักก่อนด้วย `azd update` หรือ [วิธี/อัปเดตการติดตั้งที่เหมาะสม](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)จากนั้นเรียกใช้ `azd ext upgrade microsoft.foundry`อัปเดต evaluations ที่ติดตั้งแยกต่างหากตามความจำเป็นด้วย `azd ext upgrade azure.ai.evaluations`ไม่มีคำสั่ง `azd upgrade` สำหรับ core CLI บันทึกและตรวจทานส่วนขยายที่กำหนดเวอร์ชันแยกต่างหากในระบบอัตโนมัติสำหรับใช้งานจริง การอัปเกรดจะไม่ย้ายการกำหนดค่าเก่าให้โดยอัตโนมัติ

### การเปลี่ยนแปลงและการแก้ไขล่าสุดในรุ่นต่าง ๆ

| รุ่น | สิ่งที่เปลี่ยนแปลงสำหรับหลักสูตรนี้ |
|---------|------------------------------|
| `microsoft.foundry` GA 1.0 (2026-11-05) | ใช้ชุดส่วนขยายเจ็ดรายการเป็นค่าเริ่มต้น และเก็บการตั้งค่าการ/ปรับใช้เอเจนต์ไว้ใน `azure.yaml`ทดสอบในเครื่องด้วย Agent Inspector และอัปโหลดโค้ดเพื่อให้ Foundry สร้างจากระยะไกล ติดตั้ง evaluations แยกต่างหาก และติดตั้งส่วนขยายที่จำเป็นอีกครั้งบน CI runner |
| `azd 1.37.0` | เพิ่ม API ดูตัวอย่างการปรับใช้ที่เสถียร และแก้ปัญหาการแก้ไขส่วนขยายที่เขียนทับ `azure.yaml` การตั้งค่าที่ไม่เกี่ยวข้อง |
| `azd 1.37.1` | แก้ไขการส่งต่อ Ctrl+C ระหว่างส่วนขยาย และแยกการยกเลิกออกจาก/การหมดเวลาและข้อผิดพลาดทั่วไป |
| `azd 1.37.2` | ปรับปรุงการตรวจสอบการจัดเตรียมทรัพยากร: คำเตือนสำคัญมีค่าเริ่มต้นเป็น **ไม่**, ดำเนินการต่อหากไม่มีการยืนยันในการเรียกใช้แบบไม่โต้ตอบ และการยกเลิกจะข้ามฮุกหลังการจัดเตรียม นอกจากนี้ยังแก้ไขค่าของสภาพแวดล้อมที่ยังไม่คลี่คลายในรายการปฏิเสธของ Deployment Stacks เมื่อเปิดใช้ฟีเจอร์อัลฟานั้น |
| เอเจนต์ `beta.22` | ย้ายการประเมินไปใช้ `azd ai eval`เปลี่ยนการปรับแต่งเป็น API GA v1 กำหนดให้ใช้ `toolboxes`รูปพหูพจน์ และแยกตัวเลือกการเข้าร่วมแบบพรีวิวสำหรับ managed-harness, voice และการทำงานระยะยาว แก้ไขการเลือกโมเดลเฉพาะสภาพแวดล้อมและการตรวจสอบสิทธิ์ toolbox |
| เอเจนต์ `beta.23` | เปิดให้ใช้งาน `init --harness`; แก้ไขเอาต์พุตคำตอบ A2A 0.3 พาธ/โมดูลของ prompt-agent ที่ไม่ถูกต้อง ปัญหาวินิจฉัย activation-timeout ในหลายเลเยอร์ของโครงสร้างพื้นฐาน และคำเตือน RBAC สำหรับนักพัฒนาที่ยังคงแสดงอยู่ |
| การประเมิน `beta.2` | กำหนดให้การกำหนดค่าการประเมินใช้ camelCase เพิ่ม/การเขียนบทสนทนาจำลองแบบสแตติกและแหล่งที่มาของไฟล์ในเครื่องอย่างชัดเจน พร้อมแก้ไขการจัดการเวอร์ชัน/ตัวตนของชุดข้อมูล จำนวนในเกณฑ์คุณภาพ และการวินิจฉัยการเรียกใช้ที่ล้มเหลว |

การหมดเวลาในการเปิดใช้งานเอเจนต์ไม่ได้ **ยืนยันว่า** การปรับใช้ล้มเหลว: ตรวจสอบเวอร์ชันที่พยายามใช้และสถานะของเวอร์ชันนั้นก่อนลองอีกครั้ง คำเตือน RBAC สำหรับนักพัฒนาอาจยังปรากฏแม้การจัดเตรียมจะสำเร็จ ให้แก้ไขสิทธิ์การเข้าถึงที่ขาดหายก่อนเรียกใช้ในฐานะนักพัฒนารายนั้น

รายการรุ่นเบตาด้านบนอธิบายการแก้ไขก่อนหน้าและขอบเขตการย้ายระบบ ไม่ได้กำหนดให้โปรเจกต์ใหม่ต้องตรึงไว้กับเวอร์ชันเหล่านั้น

แหล่งข้อมูล: [ประกาศ Foundry GA](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [รุ่น AZD](https://github.com/Azure/azure-dev/releases), [รุ่น agents beta.23](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [การย้ายระบบ agents beta.22](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)และ [รุ่น evaluations beta.2](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**ส่วนขยาย `skills` และ `connections` ที่รวมมาในชุดมีอะไรบ้าง?**

ติดตั้งสิ่งเหล่านี้พร้อมกับชุด core แต่มีวัตถุประสงค์ต่างกัน:

- **`azure.ai.skills`** — **สกิล** คือแพ็กเกจแนวทางพฤติกรรมที่นำกลับมาใช้ซ้ำได้สำหรับเอเจนต์ แชร์คำแนะนำที่ผ่านการตรวจทานแล้วระหว่างเอเจนต์ แทนการคัดลอก สกิลไม่ได้ทำหน้าที่สร้างเครื่องมือหรือให้สิทธิ์เข้าถึงข้อมูลด้วยตัวเอง ให้ใช้ toolboxes และโค้ดแอปพลิเคชันเพื่อเรียกใช้เครื่องมือ
- **`azure.ai.connections`** — **การเชื่อมต่อ** คือลิงก์ที่จัดการได้จากโปรเจกต์ Foundry ไปยังทรัพยากรภายนอกที่เอเจนต์ต้องใช้ ซึ่งอาจเป็นแหล่งข้อมูล (เช่น Azure AI Search)ปลายทางของเครื่องมือ หรือบริการอื่น การเชื่อมต่อจะรวมศูนย์ *ตำแหน่งที่* และ *วิธีที่* เอเจนต์ใช้เข้าถึงข้อมูล ทำให้ข้อมูลประจำตัวและปลายทางอยู่ในที่เดียวที่มีการกำกับดูแล แทนที่จะกระจายอยู่ในโค้ด

คุณไม่จำเป็นต้องกำหนดค่าความสามารถทุกอย่างในชุดเพื่อปรับใช้เอเจนต์ตัวแรก ใช้สกิลเมื่อเอเจนต์ใช้แนวทางพฤติกรรมร่วมกัน และใช้การเชื่อมต่อเมื่อมีทรัพยากรภายนอกร่วมกัน

### การเริ่มต้นโปรเจกต์เอเจนต์ด้วย `azd ai agent init`

คำสั่ง `azd ai agent init` จะสร้างโครงร่างโปรเจกต์เอเจนต์ Microsoft Foundry หากต้องการตัวอย่างการปรับใช้โค้ดที่เรียกใช้งานได้ด้วย Python 3.13+ และ uv เวอร์ชันปัจจุบัน ให้ทำตาม [คู่มือ Hosted Agent รุ่น GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)ส่วนคำสั่งด้านล่างแสดงวิธีนำ **ของคุณเอง** มาใช้ใน `azure.yaml` เทมเพลตโปรเจกต์ปัจจุบัน; หลักสูตรนี้ไม่มีเทมเพลตในเครื่องที่ระบุชื่อไว้ให้:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**แฟล็กสำคัญ:**

| แฟล็ก | คำอธิบาย |
|------|-------------|
| `-t, --template` | พาธหรือ URI ของ GitHub ที่รองรับซึ่งชี้ไปยังเอกสารโปรเจกต์ `azure.yaml` โปรเจกต์ |
| `-p, --project-id` | ID โปรเจกต์ Microsoft Foundry ที่มีอยู่แล้วสำหรับสภาพแวดล้อม azd ของคุณ |
| `-s, --src` | ไดเรกทอรีต้นทางสำหรับเอเจนต์ที่สร้างขึ้น หรือไดเรกทอรีเป้าหมายเมื่อนำโปรเจกต์มาใช้ |
| `--deploy-mode code` | อัปโหลดซอร์สเพื่อให้ Foundry สร้างจากระยะไกล แทนการสร้างคอนเทนเนอร์ในเครื่อง |
| `--model-deployment` | นำการปรับใช้โมเดลที่มีชื่อและมีอยู่แล้วกลับมาใช้ระหว่างการเริ่มต้น |
| `--kind` | เริ่มต้นใช้งาน `hosted`, `prompt`หรือพรีวิว `prompt-voice` เอเจนต์ |
| `--harness` | execution harness เสริมสำหรับ `--kind prompt`; ต้องเปิดใช้ตัวเลือกเข้าร่วมพรีวิว |
| `-e, --environment` | สภาพแวดล้อม azd ที่จะใช้ |

`--manifest`/`-m` เป็นชื่อแทนที่เลิกใช้แล้วของ `--template`/`-t`; การเปลี่ยนชื่อแฟล็กไม่ได้แปลง manifest เก่าให้เป็นเอกสารโปรเจกต์ปัจจุบัน `--host containerapp` ไม่ใช่แฟล็กปัจจุบันของ agent-init สำหรับแอปพลิเคชัน Container Apps ทั่วไป ให้ใช้ `azd init --template` กับเทมเพลตที่ประกาศ `host: containerapp`.

สำหรับโปรเจกต์ที่มีอยู่ซึ่งมี `azure.ai.project` บริการเพียงรายการเดียว คำสั่ง `azd ai agent add support-agent --file ./agents/support-agent.yaml` จะเพิ่มหรืออัปเดตข้อกำหนดเอเจนต์โดยตรง โดยไม่จัดเตรียมทรัพยากรหรือปรับใช้ คำสั่งรันไทม์จะปฏิเสธข้อกำหนด `agent.yaml`/AgentManifest แบบเดิมที่กำหนดโดยนัยและ service แบบซ้อน `config:` ให้ย้ายไปเป็นบริการ `azure.ai.agent` ปัจจุบัน เมื่อ init แสดง `cd` ขั้นตอนถัดไป ให้เรียกใช้ขั้นตอนนั้นก่อน `azd up`: init จะไม่เปลี่ยนไดเรกทอรีของเชลล์

**เคล็ดลับสำหรับระบบใช้งานจริง**: ใช้ `--project-id` เพื่อเชื่อมต่อกับโปรเจกต์ Foundry ที่มีอยู่โดยตรง โดยเชื่อมโยงโค้ดเอเจนต์กับทรัพยากรคลาวด์ตั้งแต่เริ่มต้น

#### ฟีเจอร์พรีวิวเสริม

managed harness, voice และการเรียกใช้ระยะยาวจะถูกปิดไว้เป็นค่าเริ่มต้นแยกจากกัน ให้ตั้งค่าเฉพาะสวิตช์ของฟีเจอร์ที่ต้องการใน **สภาพแวดล้อมของเชลล์/สภาพแวดล้อมกระบวนการ CI**, ไม่ใช่ด้วย `azd env set`:

| ฟีเจอร์ | ตัวแปรสภาพแวดล้อมของกระบวนการ |
|---------|------------------------------|
| managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| การเรียกใช้ระยะยาว | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

ตัวอย่างเช่น ใช้ `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` ใน Bash หรือ `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` ใน PowerShell ก่อนเรียกใช้คำสั่งที่เกี่ยวข้อง สวิตช์หนึ่งรายการจะไม่เปิดใช้ฟีเจอร์อื่น ดู [README ของ agents รุ่นที่เผยแพร่แล้ว](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) เพื่อดูสวิตช์พรีวิวและข้อจำกัดทั้งหมด

### การจัดการวงจรชีวิตเอเจนต์

ส่วนขยาย `azure.ai.agents` ของชุดรองรับการทดสอบในเครื่องและการดำเนินงานของเอเจนต์ที่ปรับใช้แล้ว ติดตั้ง `azure.ai.evaluations` แยกต่างหากเพื่อวัดคุณภาพ:

```bash
# Start the local agent and Agent Inspector (leave running)
azd ai agent run

# From a second terminal in the project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Invoke a deployed agent and view server response timing
# (total latency and time to first byte)
azd ai agent invoke

# Show the live endpoint configuration before changing it
azd ai agent endpoint show

# Download the deployed source of a code-based hosted agent
# (with SHA-256 verification)
azd ai agent code download

# Delete a hosted agent and all of its versions
# (--force terminates active sessions)
azd ai agent delete --force
```

**ภาพรวมวงจรชีวิต:**

| ขั้นตอน | คำสั่ง | การใช้งานจริง |
|-------|---------|----------------|
| ทดสอบในเครื่อง | `azd ai agent run`แล้วตามด้วย `azd ai agent invoke --local "Test prompt"` | ตรวจสอบคำขอและคำตอบก่อนปรับใช้; การเรียกโมเดล Azure ยังคงมีค่าใช้จ่าย |
| ปรับใช้ | `azd deploy` | ในโหมด code ให้สร้างจากซอร์สที่อัปโหลดจากระยะไกลใน Foundry |
| ทดสอบ | `azd ai agent invoke` | ตรวจสอบคำตอบและวัดเวลาแฝงก่อนเผยแพร่ |
| วินิจฉัย | `azd ai agent doctor`, `azd ai agent monitor --follow` | ตรวจสอบการตั้งค่า/สิทธิ์ และสตรีมบันทึกของเอเจนต์ |
| ตรวจสอบ | `azd ai agent endpoint show` | ทบทวนการตรวจสอบสิทธิ์ของปลายทาง/การกำหนดค่า; ตรวจพบการเปลี่ยนแปลงที่ทำให้ระบบใช้งานไม่ได้ตั้งแต่เนิ่น ๆ |
| วัดผล | `azd ai eval init`, `generate`, `run start` | กำหนด ปรับใช้ และเรียกใช้การประเมินที่ทำซ้ำได้ |
| ปรับปรุง | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | นำการประเมินที่เข้ากันได้กลับมาใช้เพื่อปรับแต่งเอเจนต์ |
| กู้คืน | `azd ai agent code download` | ดึงซอร์สที่ปรับใช้จริงฉบับตรงกันทุกประการมาใช้ตรวจสอบ/ย้อนกลับ |
| เลิกใช้งาน | `azd ai agent delete --force` | ลบเอเจนต์และเวอร์ชันทั้งหมดอย่างเรียบร้อย |

> เรียกใช้ `azd ai agent --help` เพื่อตรวจสอบคำสั่งในเวอร์ชันที่ติดตั้งไว้ ชุดรวมเป็น GA แล้ว แต่ฟีเจอร์พรีวิวที่ต้องเปิดใช้งานแยกกันยังคงเป็นตัวเลือกเข้าร่วม ก่อนล้างข้อมูล ให้แยกการลบเอเจนต์ออกจากการลบโปรเจกต์: `azd down` การลบกลุ่มทรัพยากรของโปรเจกต์ที่สร้างใหม่ แต่จะคงทรัพยากรของโปรเจกต์ที่นำกลับมาใช้ไว้ ทำตาม [คำแนะนำการล้างข้อมูล](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` รองรับเอเจนต์ hosted, prompt และ voice แต่การอัปเดตปลายทางรองรับเฉพาะ hosted เท่านั้น และไม่รองรับ workflow agents การดาวน์โหลดโค้ดและตัวอย่างการเลิกใช้งาน hosted-agent ด้านบนไม่ใช่การดำเนินการทั่วไปที่ใช้ได้กับเอเจนต์ทุกชนิด

#### การย้ายระบบการประเมินและการตรวจสอบคุณภาพ

ตั้งแต่ agents **1.0.0-beta.22 (2026-10-23)**, คำสั่ง `azd ai agent eval` แบบเดิมจะให้คำแนะนำในการย้ายระบบแทนเวิร์กโฟลว์การประเมินแบบเดิม อย่าคัดลอกตัวอย่าง `eval generate --dataset ...` เก่า: ตอนนี้การประเมินอยู่ภายใต้ **`azd ai eval`**.

ในโปรเจ็กต์ agent ที่เริ่มต้นแล้ว ให้ยืนยันตัวตนด้วย `azd auth login`ยืนยัน environment ที่เลือก/โปรเจ็กต์ Foundry และติดตั้ง `azure.ai.evaluations`ต้องมีการ deployment โมเดล judge สำหรับการให้คะแนนโดยใช้โมเดล ส่วนการสร้างและการจำลองบทสนทนาอาจต้องเลือกโมเดลแยกต่างหาก และมีค่าใช้จ่ายเพิ่มเติม

```bash
# Generate a draft rubric and dataset from the deployed agent
azd ai eval generate

# After reviewing the assets, configure a named evaluation
azd ai eval init --name quality

# Review generated files, then register datasets, evaluators, and eval groups
azd up

# Start an evaluation and wait for its results
azd ai eval run start --eval quality --wait

# Inspect runs and available test-case output
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>
```

สำหรับตัวอย่างในประกาศ GA ให้เลือก **ชุดข้อมูลและ evaluator** และ **Turn** ระหว่างการสร้าง จากนั้นเลือก asset ที่ผ่านการตรวจสอบแล้วและโมเดล judge ระหว่างการเริ่มต้นใช้งาน ให้ทำตามขั้นตอนถัดไปที่แสดงไว้ แทนการคาดเดาว่า asset ที่สร้างขึ้นได้ลงทะเบียนไว้แล้ว คุณยังเริ่มต้นใช้งานด้วยชุดข้อมูลที่ผ่านการตรวจสอบแล้วซึ่งมีอยู่/rubric โดยไม่ต้องสร้างข้อมูลใหม่ โดยปกติการกำหนดค่าการประเมินจะอยู่ใน `evals/azure.eval.yaml`ซึ่ง `azure.ai.eval` service ที่ `azure.yaml`อ้างอิงถึง Key ใช้รูปแบบ **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)ส่วน key การกำหนดค่าแบบเก่าใน snake_case จะถูกปฏิเสธ พาธภายในไฟล์การกำหนดค่าที่อ้างอิงจะยึดตำแหน่งของไฟล์นั้นเป็นหลัก ไม่ใช่ root ของ repository

สำหรับการประเมินบทสนทนา ให้เลือก **static** เพื่อให้คะแนนบทถอดเสียงที่เสร็จสมบูรณ์โดยไม่เรียกใช้ agent หรือเลือก **simulation** เพื่อสร้างบทสนทนาจาก seed ของสถานการณ์ การจำลองต้องมีเป้าหมาย agent โมเดล simulator และการเลือกโมเดล judge แยกต่างหาก สำหรับคำสั่งที่ทำงานโดยไม่มีผู้ดูแล ให้ระบุอินพุตที่ `azd ai eval init --help` และ `azd ai eval generate --help`กำหนดไว้ อย่าคิดว่าโมเดลสำหรับสร้างข้อมูลจะเป็นโมเดล judge หรือ simulator ด้วย

สำหรับ CI ให้กำหนดนโยบายคุณภาพอย่างชัดเจนโดยใช้ `azd ai eval run start --help` (`--fail-on`) และถือว่าการออกจากโฮสต์ด้วยรหัสที่ไม่ใช่ศูนย์เป็นความล้มเหลว การรันที่เสร็จสมบูรณ์ไม่ได้หมายความว่าจะผ่านเกณฑ์คุณภาพโดยอัตโนมัติ ให้ตรวจสอบแถวที่ล้มเหลว/แถวที่เกิดข้อผิดพลาดและข้อมูลวินิจฉัย จำนวนผลลัพธ์ที่ขาดหายหรือไม่สอดคล้องกันไม่ใช่หลักฐานว่าการทำงานสำเร็จ ชุดข้อมูลที่ลงทะเบียนแล้วจะคงข้อมูลระบุตัวตนของ service และ/เวอร์ชันไว้ ส่วน `--max-samples` ไม่สามารถเลือกชุดย่อยจากชุดข้อมูลที่ลงทะเบียนแล้วได้ ให้เผยแพร่ชุดข้อมูลขนาดเล็กลงโดยตั้งใจ หรือใช้แหล่งข้อมูลจากไฟล์ในเครื่องที่รองรับ

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

เกณฑ์อัตราการผ่านคำนวณจากจำนวนกรณีทดสอบที่ผ่านหารด้วยจำนวนกรณีทดสอบทั้งหมด แถวที่ล้มเหลว เกิดข้อผิดพลาด ถูกข้าม หรือไม่ผ่านด้วยเหตุอื่นจะนับเป็นแถวที่ไม่ผ่าน อย่าใช้เกณฑ์ร่วมกับ `--no-wait`ซึ่งจะส่งกลับก่อนที่จะมีผลตัดสิน

#### การย้ายการกำหนดค่าการปรับให้เหมาะสม

ขณะนี้การปรับให้เหมาะสมใช้ GA v1 API หากต้องการใช้การประเมินที่เข้ากันได้ซึ่ง **อิงชุดข้อมูลระดับ Turn** จากเวิร์กโฟลว์ใหม่ซ้ำ:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` ใช้เลือกการประเมิน `--eval-config` ใช้เลือกไฟล์การกำหนดค่า (รวมถึงคำจำกัดความที่อิงไฟล์). `--config` แต่ให้ใช้ **คำขอ API การปรับให้เหมาะสมแบบสแตนด์อโลน** ใน YAML หรือ JSON อย่าส่ง agent แบบเก่า `eval.yaml` หรือ `azure.eval.yaml` แบบใหม่ไปยัง `--config`และอย่าผสาน `--config` เข้ากับ `--eval`/`--eval-config`การประเมินบทสนทนา การประเมินที่อิง trace หรือการประเมินแบบ simulation ใช้แทนทางลัดการปรับให้เหมาะสมที่อิงชุดข้อมูลไม่ได้ สำหรับสถานการณ์เหล่านั้น ให้ใช้รูปแบบคำขอการปรับให้เหมาะสมที่รองรับ ตรวจสอบตัวเลือกก่อนนำไปใช้หรือ deployment

ดู [เอกสารอ้างอิงการประเมินสำหรับรุ่นที่ผ่านการตรวจสอบแล้ว](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) และ [ซอร์สคำสั่งการปรับให้เหมาะสมสำหรับรุ่นที่ผ่านการตรวจสอบแล้ว](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) เพื่อดูตัวเลือกอย่างละเอียด

#### ตัวอย่างการตรวจสอบการ deployment ของ Hosted Agent แบบอ่านอย่างเดียว

สำหรับ environment ที่ผูกกับ Foundry และมีอยู่แล้วซึ่งใช้ `azure.ai.agent` service แบบรวมที่มี `kind: hosted`ให้เปรียบเทียบการกำหนดค่าที่รองรับก่อน deployment:

```bash
azd deploy <service-name> --preview --no-prompt
```

ตัวอย่างนี้ไม่ได้ deployment agent และไม่ใช่การเปรียบเทียบความแตกต่างด้านโครงสร้างพื้นฐานและความปลอดภัยอย่างครบถ้วน/ทั้ง prompt/voice/agent แบบ workflow เลย์เอาต์การกำหนดค่าแบบเก่า และการตั้งค่า hosted บางอย่างอยู่นอกขอบเขต ผลลัพธ์ `unknown` ไม่ได้หมายความว่าได้รับอนุมัติให้ deployment ไม่มีคำสั่ง `azd ai agent deploy` แบบสแตนด์อโลนหรือคำสั่ง `--dry-run` สำหรับ agent ให้ใช้เวิร์กโฟลว์ deployment หลัก

### Model Context Protocol (MCP) ด้วย `azd mcp`

AZD รองรับเซิร์ฟเวอร์ MCP ในตัว (Alpha)ซึ่งช่วยให้ agent AI และเครื่องมือโต้ตอบกับทรัพยากร Azure ของคุณผ่านโปรโตคอลมาตรฐานได้:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

เซิร์ฟเวอร์ MCP เปิดเผยบริบทโปรเจ็กต์ azd ของคุณ ได้แก่ environment, service และทรัพยากร Azure ให้เครื่องมือพัฒนาที่ขับเคลื่อนด้วย AI ใช้งาน ซึ่งช่วยให้ทำสิ่งต่อไปนี้ได้:

- **deployment โดยมี AI ช่วย**: ให้ coding agent สอบถามสถานะโปรเจ็กต์และเริ่ม deployment ได้
- **ค้นหาทรัพยากร**: เครื่องมือ AI ค้นพบได้ว่าโปรเจ็กต์ของคุณใช้ทรัพยากร Azure ใดบ้าง
- **การจัดการ environment**: Agent สลับระหว่าง environment สำหรับ dev/staging/และ production ได้

### การสร้างโครงสร้างพื้นฐานด้วย `azd infra generate`

สำหรับเวิร์กโหลด AI ระดับ production คุณสามารถสร้างและปรับแต่ง Infrastructure as Code แทนการพึ่งพาการจัดเตรียมทรัพยากรอัตโนมัติได้:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

การรองรับขึ้นอยู่กับโปรเจ็กต์/โฮสต์และ provider ที่ติดตั้งไว้ นี่ไม่ใช่คำสั่งทั่วไปสำหรับทำวิศวกรรมย้อนกลับทรัพยากร Azure ใด ๆ หรือคำรับประกันว่าจะสร้างได้ทั้ง Bicep และ Terraform ให้เรียกใช้ `azd infra generate --help` และตรวจสอบรูปแบบที่สร้างขึ้น ในกรณีที่รองรับ การเขียน IaC ลงดิสก์ช่วยให้คุณทำสิ่งต่อไปนี้ได้:
- ตรวจสอบและ audit โครงสร้างพื้นฐานก่อน deployment
- เพิ่มนโยบายความปลอดภัยที่กำหนดเอง (กฎเครือข่ายและ private endpoint)
- ผสานเข้ากับกระบวนการตรวจสอบ IaC ที่มีอยู่
- ควบคุมเวอร์ชันการเปลี่ยนแปลงโครงสร้างพื้นฐานแยกจากโค้ดแอปพลิเคชัน

### Hook สำหรับวงจรชีวิตระดับ Production

Hook ของ AZD ช่วยให้คุณแทรกตรรกะที่กำหนดเองในทุกขั้นตอนของวงจรชีวิต deployment ซึ่งสำคัญอย่างยิ่งสำหรับเวิร์กโฟลว์ AI ระดับ production:

```yaml
# azure.yaml - Production hooks example
name: ai-production-app
hooks:
  preprovision:
    shell: sh
    run: scripts/validate-quotas.sh    # Check AI model quota before provisioning
  postprovision:
    shell: sh
    run: scripts/verify-networking.sh  # Verify IaC-provisioned private connectivity
  predeploy:
    shell: sh
    run: scripts/run-ai-safety-tests.sh  # Run prompt safety checks
  postdeploy:
    shell: sh
    run: scripts/smoke-test.sh           # Verify agent responses post-deploy
services:
  agent-api:
    project: ./src/agent
    host: containerapp
    hooks:
      predeploy:
        shell: sh
        run: scripts/validate-model-access.sh  # Per-service hook
```

```bash
# Run a specific hook manually during development
azd hooks run predeploy
```

**Hook สำหรับเวิร์กโหลด AI ระดับ production ที่แนะนำ:**

| Hook | กรณีใช้งาน |
|------|----------|
| `preprovision` | ตรวจสอบ quota ของ subscription สำหรับความจุของโมเดล AI |
| `postprovision` | ตรวจสอบการเชื่อมต่อส่วนตัวและเอาต์พุตทรัพยากรที่จำเป็น |
| `predeploy` | เรียกใช้การทดสอบความปลอดภัย AI และตรวจสอบเทมเพลต prompt |
| `postdeploy` | ทดสอบการตอบกลับของ agent และตรวจสอบการเชื่อมต่อโมเดล |

### การกำหนดค่า/ไปป์ไลน์ CI/CD

ตรวจสอบโปรเจ็กต์ในเครื่องก่อน และทำ `azd up`ให้สำเร็จ จากนั้นใช้ `azd pipeline config` เพื่อเชื่อมต่อกับ GitHub Actions หรือ Azure Pipelines ด้วยการยืนยันตัวตน Azure ที่ปลอดภัย:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

คำสั่งนี้จะ:
- สร้างหรือกำหนดค่า identity ของ pipeline ให้ตรวจสอบขอบเขต role ที่สร้างขึ้น/และ permission อย่าคิดว่าเป็นสิทธิ์ขั้นต่ำโดยอัตโนมัติ
- กำหนดค่า federated credential (โดยไม่มี secret ที่จัดเก็บไว้)
- สร้างหรืออัปเดตไฟล์คำจำกัดความ pipeline
- ตั้งค่า environment variable ที่จำเป็นในระบบ CI/CD ของคุณ

#### ทีละขั้นตอน: ไปป์ไลน์ GitHub Actions แรกของคุณ

นี่คือคำแนะนำฉบับเต็มตั้งแต่โปรเจ็กต์ azd ที่พร้อมใช้งาน ไปจนถึง deployment อัตโนมัติทุกครั้งที่มีการ push

**1. ตรวจสอบให้แน่ใจว่าโปรเจ็กต์ของคุณอยู่บน GitHub**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. เรียกใช้ pipeline config**

```bash
azd pipeline config --provider github
```

azd จะดำเนินการแบบโต้ตอบดังนี้:
- ถามว่าต้องการใช้ Azure subscription และ environment ใด
- สร้าง Entra **app registration และ service principal** สำหรับ pipeline
- ตั้งค่า **federated credential (OIDC)**—เพื่อให้ GitHub ยืนยันตัวตนกับ Azure ด้วย token อายุสั้น และ **ไม่มีการจัดเก็บ secret**
- push **variable ที่จำเป็น** ไปยัง repository GitHub ของคุณ (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. ทำความเข้าใจเวิร์กโฟลว์ที่สร้างขึ้น**

สำหรับเทมเพลตที่รองรับ ให้กำหนดค่า/และตรวจสอบ `.github/workflows/azure-dev.yml`ตัวอย่าง Foundry ต่อไปนี้ยังคงมีขั้นตอน checkout, การลงชื่อเข้าใช้ด้วย OIDC และการตั้งค่า environment เป้าหมาย พร้อมติดตั้งชุด GA และ evaluations บน runner เพิ่ม toolchain ของแอปและข้อกำหนดของ provider โครงสร้างพื้นฐาน สำหรับ Terraform ให้คงขั้นตอนการตั้งค่า remote state และการยืนยันตัวตนที่สร้างขึ้นไว้ เลือกและ pin เวอร์ชัน AZD ที่ผ่านการตรวจสอบแล้วตั้งแต่ 1.37.0 ขึ้นไป ตัวอย่างนี้ใช้เวอร์ชันขั้นต่ำตามประกาศ

```yaml
# .github/workflows/azure-dev.yml
on:
  push:
    branches: [ main ]
  workflow_dispatch:        # lets you run it manually too

permissions:
  id-token: write           # required for OIDC federated login
  contents: read

concurrency:
  group: foundry-production-deployment
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    env:
      AZURE_CLIENT_ID: ${{ vars.AZURE_CLIENT_ID }}
      AZURE_TENANT_ID: ${{ vars.AZURE_TENANT_ID }}
      AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
      AZURE_ENV_NAME: ${{ vars.AZURE_ENV_NAME }}
      AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
    steps:
      - uses: actions/checkout@v4
      - name: Install azd
        uses: Azure/setup-azd@v2
        with:
          version: 1.37.0
      - name: Install Foundry extensions
        run: azd ext install microsoft.foundry azure.ai.evaluations
      - name: Log in with OIDC
        run: azd auth login --client-id "$AZURE_CLIENT_ID" --federated-credential-provider "github" --tenant-id "$AZURE_TENANT_ID"
      - name: Provision infrastructure
        run: azd provision --no-prompt
      - name: Deploy application
        run: azd deploy --no-prompt
      - name: Evaluate deployed agent
        run: azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

ขั้นตอนการประเมินต้องใช้ `evals/azure.eval.yaml`ที่ commit ไว้ มีการอ้างอิง service ใน `azure.yaml`และมี asset ทดสอบที่ไม่ใช่ความลับซึ่งผ่านการตรวจสอบแล้ว รวมถึง pipeline ต้องเข้าถึงชุดข้อมูล evaluator และ deployment โมเดลที่อ้างอิงได้ กำหนดค่า `quality` การประเมินก่อนเปิดใช้ขั้นตอนนี้ หากโปรเจ็กต์ของคุณไม่ได้ใช้ evaluations ให้ตัดทั้งขั้นตอนนี้และการติดตั้ง evaluations ออก การรันที่เสร็จสมบูรณ์เพียงอย่างเดียวไม่ใช่เกณฑ์คุณภาพ ตัวอย่างนี้กำหนดให้กรณีทดสอบทั้งหมดผ่านอย่างน้อย 90%

ใช้ AZD environment แยกกันและการอนุมัติที่เหมาะสมสำหรับแต่ละขั้นตอน กลุ่ม concurrency จะจัดลำดับเฉพาะเวิร์กโฟลว์นี้ ไม่รวมเครื่องมือหรือ repository อื่นที่อัปเดต agent เดียวกัน ให้สิทธิ์ resource และ Foundry ที่จำเป็นแก่ identity ของ pipeline และเก็บ credential สำหรับ runtime ที่จำเป็นไว้ใน secrets ไม่ใช่ในไฟล์การกำหนดค่าที่ commit ไว้ ดู [คู่มือ CI ของ Foundry ฉบับสมบูรณ์/และ CD](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) สำหรับข้อกำหนดเฉพาะของ provider

**4. ตรวจสอบว่าทำงานได้**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

เปิดแท็บ **Actions** ใน repository GitHub ของคุณ แล้วติดตามการทำงานของเวิร์กโฟลว์ `azd provision` และ `azd deploy` โดยอัตโนมัติ

> **เหตุใด federated credential จึงสำคัญ:** ไปป์ไลน์รุ่นเก่าเก็บ client secret ไว้ใน GitHub ส่วน federated credential ของ OIDC จะตัด secret นั้นออกทั้งหมด โดย GitHub จะขอ token อายุสั้นขณะทำงาน ซึ่งปลอดภัยกว่า และไม่ต้องหมุนเวียนหรือเสี่ยงต่อการรั่วไหล นี่คือค่าเริ่มต้นที่ `azd pipeline config` ตั้งค่าให้

> **Secrets กับ variables:** ตัวระบุที่ไม่ละเอียดอ่อน (`AZURE_CLIENT_ID`และอื่น ๆ) ให้เก็บไว้ใน **variables ของ repository**. หากแอปของคุณจำเป็นต้องใช้ secret ขณะ build จริง ๆ ให้เพิ่ม secret นั้นเป็น GitHub **secret** แล้วอ้างอิงด้วย `${{ secrets.NAME }}`แต่ควรเลือกใช้ Key Vault และ managed identity ขณะ runtime มากกว่า (ดู [บทที่ 3](../chapter-03-configuration/authsecurity.md)).

**เวิร์กโฟลว์ production ด้วย pipeline config:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### ทีละขั้นตอน: Azure DevOps Pipelines

ต้องการใช้ Azure DevOps แทน GitHub Actions ใช่ไหม azd รองรับ Azure DevOps โดยตรงผ่าน `azdo` provider ขั้นตอนเกือบเหมือนกัน โดย azd จะสร้างไฟล์ pipeline สร้าง service connection และกำหนดค่าการยืนยันตัวตนให้

**1. ตรวจสอบให้แน่ใจว่าคุณมีโปรเจ็กต์ Azure DevOps**

คุณต้องมี organization และโปรเจ็กต์ที่ `https://dev.azure.com/<your-org>`สร้าง Personal Access Token (PAT) ที่มีขอบเขต **Build (Read & execute)**, **Code (Read & write)**, และ **Service Connections (Read, query & manage)** —azd จะขอ token นี้จากคุณ

**2. กำหนดค่า pipeline**

```bash
azd pipeline config --provider azdo
```

azd จะดำเนินการดังนี้:
- ถาม organization และโปรเจ็กต์ Azure DevOps ของคุณ
- สร้าง (หรือใช้ซ้ำ) กับ **service connection** ไปยัง Azure โดยใช้ service principal
- กำหนดค่า **workload identity federation (OIDC)** เพื่อไม่ให้จัดเก็บ client secret
- กำหนดค่า pipeline (โดยทั่วไปจะใช้ `.azdo/pipelines/azure-dev.yml`) จากเทมเพลต pipeline ของโปรเจ็กต์

**3. ตรวจสอบ pipeline ที่สร้างขึ้น**

ใช้ pipeline ที่สร้างขึ้นสำหรับโปรเจ็กต์ ซึ่งรวม **service connection ของ Azure และขั้นตอนการยืนยันตัวตน AZD**. คู่มืออย่างเป็นทางการของ [Azure Pipelines](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) แสดงส่วนตัวติดตั้งด้านล่าง ซึ่งเป็นเพียง **การติดตั้งเท่านั้น**, ไม่ใช่เวิร์กโฟลว์ deployment ที่ยืนยันตัวตนและเรียกใช้ได้:

```yaml
# .azdo/pipelines/azure-dev.yml (installer fragment only)
trigger:
  - main

pool:
  vmImage: ubuntu-latest

steps:
  - task: setup-azd@0
    displayName: Install azd
```

ติดตั้งส่วนขยาย Azure DevOps ของ AZD หาก task ดังกล่าวยังไม่มีใน organization ของคุณ สำหรับงาน Foundry ให้ตรวจสอบว่าใช้ AZD 1.37.0 ขึ้นไป และติดตั้ง `microsoft.foundry` บน runner พร้อมกับ `azure.ai.evaluations` เมื่อจำเป็นต้องใช้ evaluations อย่าคัดลอกขั้นตอน `azd provision`/`azd deploy` shell เปล่า ๆ ที่ไม่มีการยืนยันตัวตน การตั้งค่า service connection ไม่ได้ทำให้ทุก process ลงชื่อเข้าใช้ AZD โดยอัตโนมัติ ให้ทำตามการลงชื่อเข้าใช้ OIDC และบริบท task ที่ได้รับอนุญาตจากเทมเพลตที่สร้างขึ้น พร้อมระบุ environment ที่เลือก/subscription/และ location

**4. ค่า variable มาจากที่ใด**

azd จัดเก็บค่า environment (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) ไว้เป็น **กลุ่ม variable** ใน Azure DevOps เพื่อให้ pipeline อ่านค่าได้ คุณดูและแก้ไขได้ที่ **Pipelines → Library**.

> **ข้อดีของ OIDC เช่นเดียวกับ GitHub:** provider `azdo` ยังกำหนดค่า workload identity federation เป็นค่าเริ่มต้นด้วย จึงไม่มี client secret จัดเก็บไว้ใน service connection โดย Azure DevOps จะแลกเปลี่ยน token อายุสั้นขณะ runtime ระบุ `--auth-type client-credentials` เฉพาะเมื่อ organization ของคุณยังใช้ OIDC ไม่ได้เท่านั้น

**5. เรียกใช้**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

เปิด **Pipelines** ใน Azure DevOps เพื่อติดตามการทำงาน `azd provision` และ `azd deploy` การรัน

### การเพิ่ม Components ด้วย `azd add`

เพิ่มบริการ Azure ไปยังโปรเจ็กต์ที่มีอยู่ทีละรายการ:

```bash
# Add a new service component interactively
azd add
```

วิธีนี้มีประโยชน์อย่างยิ่งในการขยายแอปพลิเคชัน AI ระดับ production เช่น เพิ่มบริการ vector search, endpoint ของ agent ใหม่ หรือ component สำหรับ monitoring เข้าไปในการ deployment ที่มีอยู่

## แหล่งข้อมูลเพิ่มเติม

- **Azure Well-Architected Framework**: [คำแนะนำสำหรับเวิร์กโหลด AI](https://learn.microsoft.com/azure/well-architected/ai/)
- **เอกสาร Microsoft Foundry**: [เอกสารอย่างเป็นทางการ](https://learn.microsoft.com/azure/ai-studio/)
- **เทมเพลตจากชุมชน**: [ตัวอย่าง Azure](https://github.com/Azure-Samples)
- **ชุมชน Discord**: [#ช่อง Azure](https://discord.gg/microsoft-azure)
- **Agent Skills สำหรับ Azure**: [microsoft/github-copilot-for-azure บน skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - Agent skill ที่นำกลับมาใช้ซ้ำได้สำหรับ Azure AI, Foundry, deployment, การปรับต้นทุนให้เหมาะสม และการวินิจฉัย ติดตั้งใน editor ของคุณ:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**การนำทางบท:**
- **📚 หน้าหลักของหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 8 - รูปแบบ Production และ Enterprise
- **⬅️ บทก่อนหน้า**: [บทที่ 7: การแก้ไขปัญหา](../chapter-07-troubleshooting/debugging.md)
- **⬅️ เนื้อหาที่เกี่ยวข้อง**: [เวิร์กช็อป AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 จบหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)

**โปรดจำไว้**: เวิร์กโหลด AI สำหรับการใช้งานจริงต้องอาศัยการวางแผน การตรวจสอบ และการปรับปรุงอย่างต่อเนื่องอย่างรอบคอบ เริ่มต้นด้วยรูปแบบเหล่านี้ แล้วปรับให้เหมาะกับข้อกำหนดเฉพาะของคุณ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->