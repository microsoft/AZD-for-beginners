# การจัดเตรียมทรัพยากร Azure ด้วย AZD

**การนำทางบท:**
- **📚 หน้าหลักหลักสูตร**: [AZD สำหรับผู้เริ่มต้น](../../README.md)
- **📖 บทปัจจุบัน**: บทที่ 4 - โครงสร้างพื้นฐานในรูปแบบโค้ดและการปรับใช้
- **⬅️ ก่อนหน้า**: [คู่มือการปรับใช้](deployment-guide.md)
- **➡️ บทถัดไป**: [บทที่ 5: โซลูชัน AI แบบหลายเอเจนต์](../../examples/retail-scenario.md)
- **🔧 ที่เกี่ยวข้อง**: [บทที่ 6: การตรวจสอบก่อนการปรับใช้](../chapter-06-pre-deployment/capacity-planning.md)

## บทนำ

คู่มือนี้ครอบคลุมการจัดเตรียมและจัดการทรัพยากร Azure โดยใช้ Azure Developer CLI พร้อมตัวให้บริการ Bicep และ Terraform ที่มีมาให้ในตัว

> ตรวจทานเทียบกับ `azd 1.37.2` (พฤศจิกายน 2026) เว้นแต่จะระบุไว้เป็นอย่างอื่น ตัวอย่าง Bicep, Terraform และสคริปต์เป็น **ส่วนย่อยเพื่อประกอบการอธิบาย** ไม่ใช่เทมเพลตที่สมบูรณ์ ให้นำไปรวมกับโปรเจกต์ที่จัดเตรียมพารามิเตอร์ โมดูล อัตลักษณ์ เครือข่าย และโค้ดแอปพลิเคชันที่อ้างอิงไว้ การจัดเตรียม Azure ไม่ได้ดำเนินการในระหว่างการตรวจทานนี้

## เป้าหมายการเรียนรู้

เมื่อทำคู่มือนี้เสร็จแล้ว คุณจะสามารถ:
- เชี่ยวชาญหลักการโครงสร้างพื้นฐานในรูปแบบโค้ดและการจัดเตรียมทรัพยากร Azure
- ทำความเข้าใจตัวให้บริการ IaC หลายตัวที่ Azure Developer CLI รองรับ
- ออกแบบและนำเทมเพลต Bicep ไปใช้กับสถาปัตยกรรมแอปพลิเคชันทั่วไป
- กำหนดค่าพารามิเตอร์ทรัพยากร ตัวแปร และการตั้งค่าเฉพาะสภาพแวดล้อม
- นำรูปแบบโครงสร้างพื้นฐานขั้นสูงไปใช้ รวมถึงเครือข่ายและความปลอดภัย
- จัดการวงจรชีวิตทรัพยากร การอัปเดต และการแก้ไขการพึ่งพา

## ผลลัพธ์การเรียนรู้

เมื่อเรียนจบแล้ว คุณจะสามารถ:
- ออกแบบและจัดเตรียมโครงสร้างพื้นฐาน Azure โดยใช้ Bicep และเทมเพลต ARM
- กำหนดค่าสถาปัตยกรรมที่มีหลายบริการซับซ้อน พร้อมการพึ่งพาทรัพยากรที่เหมาะสม
- นำเทมเพลตที่กำหนดพารามิเตอร์ได้ไปใช้กับหลายสภาพแวดล้อมและการกำหนดค่า
- แก้ไขปัญหาการจัดเตรียมโครงสร้างพื้นฐานและแก้ไขความล้มเหลวในการปรับใช้
- นำหลักการของ Azure Well-Architected Framework มาใช้ในการออกแบบโครงสร้างพื้นฐาน
- จัดการการอัปเดตโครงสร้างพื้นฐานและใช้กลยุทธ์การกำหนดเวอร์ชันโครงสร้างพื้นฐาน

## ภาพรวมการจัดเตรียมโครงสร้างพื้นฐาน

Azure Developer CLI รองรับตัวให้บริการโครงสร้างพื้นฐานในรูปแบบโค้ด (IaC) หลายตัว:
- **Bicep** (แนะนำ) - ภาษาสำหรับโดเมนเฉพาะของ Azure
- **เทมเพลต ARM** - Bicep คอมไพล์เป็น ARM; JSON ของ ARM แบบดิบไม่ใช่ `infra.provider` ในตัวแยกต่างหาก
- **Terraform** - เครื่องมือโครงสร้างพื้นฐานแบบหลายคลาวด์
- **ตัวให้บริการส่วนขยาย** - ต้องติดตั้งส่วนขยายตัวให้บริการแยกต่างหากและกำหนดค่าตามเอกสาร อย่าสันนิษฐานว่ารองรับสตริงตัวให้บริการใดก็ได้

## ทำความเข้าใจทรัพยากร Azure

### ลำดับชั้นของทรัพยากร
```
Azure Account
└── Subscriptions
    └── Resource Groups
        └── Resources (App Service, Storage, Database, etc.)
```

### บริการ Azure ทั่วไปสำหรับแอปพลิเคชัน
- **การประมวลผล**: App Service, Container Apps, Functions, Virtual Machines
- **พื้นที่จัดเก็บข้อมูล**: Storage Account, Cosmos DB, SQL Database, PostgreSQL
- **เครือข่าย**: Virtual Network, Application Gateway, CDN
- **ความปลอดภัย**: Key Vault, Application Insights, Log Analytics
- **AI/ML**: Azure AI Services, Azure OpenAI, Azure Machine Learning

## เทมเพลตโครงสร้างพื้นฐาน Bicep

### โครงสร้างพื้นฐานของเทมเพลต Bicep
```bicep
// infra/modules/web.bicep - resource-group-scoped module fragment
targetScope = 'resourceGroup'
@description('The name of the environment')
param environmentName string

@description('The location for all resources')
param location string = resourceGroup().location

@description('The name of the application')
param applicationName string = 'myapp'

// Variables
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))
var tags = {
  'azd-env-name': environmentName
  'azd-app': applicationName
}

// App Service Plan
resource appServicePlan 'Microsoft.Web/serverfarms@2022-03-01' = {
  name: '${applicationName}-${environmentName}-plan'
  location: location
  tags: tags
  sku: {
    name: 'B1'
    capacity: 1
  }
  properties: {
    reserved: true // Linux App Service Plan
  }
}

// Web App
resource webApp 'Microsoft.Web/sites@2022-03-01' = {
  name: '${applicationName}-web-${resourceToken}'
  location: location
  tags: union(tags, { 'azd-service-name': 'web' })
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    serverFarmId: appServicePlan.id
    siteConfig: {
      linuxFxVersion: 'NODE|22-lts'
      alwaysOn: true
      ftpsState: 'Disabled'
      minTlsVersion: '1.2'
      appSettings: [
        {
          name: 'WEBSITES_ENABLE_APP_SERVICE_STORAGE'
          value: 'false'
        }
        {
          name: 'NODE_ENV'
          value: 'production'
        }
      ]
    }
    httpsOnly: true
  }
}

// Output values for azd
output WEB_URL string = 'https://${webApp.properties.defaultHostName}'
output WEB_NAME string = webApp.name
```

สำหรับโปรเจกต์ azd ที่สมบูรณ์ ให้เรียกใช้โมดูลนี้จาก `infra/main.bicep` ที่กำหนดขอบเขตระดับการสมัครใช้งาน ซึ่งสร้างกลุ่มทรัพยากรที่มีแท็กและส่งขอบเขตของกลุ่มนั้นให้ จับคู่ `environmentName`/`location` ใน `main.parameters.json` แท็ก `azd-service-name: web` เชื่อมโยงทรัพยากรกับ `services.web`; ชื่อเอาต์พุตทั่วไปเพียงอย่างเดียวไม่ได้กำหนดค่าการค้นหาบริการ

### รูปแบบ Bicep ขั้นสูง

#### โครงสร้างพื้นฐานแบบโมดูลาร์
```bicep
// infra/modules/app-service.bicep
@description('App Service configuration')
param name string
param location string
param planId string
param appSettings array = []

resource webApp 'Microsoft.Web/sites@2022-03-01' = {
  name: name
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    serverFarmId: planId
    siteConfig: {
      appSettings: appSettings
      linuxFxVersion: 'NODE|22-lts'
      alwaysOn: true
    }
    httpsOnly: true
  }
}

output hostname string = webApp.properties.defaultHostName
output principalId string = webApp.identity.principalId
```

```bicep
// infra/main.bicep - Using modules
module webAppModule 'modules/app-service.bicep' = {
  name: 'webApp'
  params: {
    name: '${applicationName}-web-${resourceToken}'
    location: location
    planId: appServicePlan.id
    appSettings: [
      {
        name: 'API_URL'
        value: apiModule.outputs.endpoint
      }
      {
        name: 'DATABASE_URL'
        value: '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=database-url)'
      }
    ]
  }
}
```

#### การสร้างทรัพยากรแบบมีเงื่อนไข
```bicep
@description('Whether to create a database')
param createDatabase bool = true

@description('Database SKU')
param databaseSku string = 'Basic'

resource database 'Microsoft.Sql/servers/databases@2021-11-01' = if (createDatabase) {
  name: '${sqlServer.name}/${applicationName}-db'
  location: location
  sku: {
    name: databaseSku
    tier: databaseSku == 'Basic' ? 'Basic' : 'Standard'
  }
  properties: {
    collation: 'SQL_Latin1_General_CP1_CI_AS'
  }
}
```

## 🌐 การใช้ Terraform กับ azd

Bicep เป็นค่าเริ่มต้นของ azd แต่ azd ก็รองรับ **Terraform** ด้วย ซึ่งมีประโยชน์หากทีมของคุณกำหนดให้ใช้ Terraform เป็นมาตรฐานอยู่แล้ว หรือคุณจัดการโครงสร้างพื้นฐานแบบหลายคลาวด์ เวิร์กโฟลว์ของ azd (`azd up`, `azd provision`, `azd down`) เหมือนกันทุกประการ มีเพียงภาษาโครงสร้างพื้นฐานและโครงสร้างโฟลเดอร์ที่เปลี่ยนไป

### แจ้งให้ azd ใช้ Terraform

เพิ่มส่วน `infra` ลงใน `azure.yaml` โดยระบุตัวให้บริการ Terraform:

```yaml
# azure.yaml
name: my-terraform-app
infra:
  provider: terraform   # default is "bicep"
  path: infra           # folder containing your .tf files
services:
  web:
    project: ./src
    language: js
    host: containerapp
```

### โครงสร้างโฟลเดอร์ Terraform

เมื่อใช้ตัวให้บริการ Terraform โฟลเดอร์ `infra/` ของคุณจะใช้ไฟล์ `.tf` แทน Bicep:

```
infra/
├── main.tf            # resource definitions
├── variables.tf       # input variables
├── outputs.tf         # outputs azd reads back (endpoints, names)
├── provider.tf        # azurerm/azurecaf providers + backend
└── main.tfvars.json   # values azd injects per environment
```

### ส่วนย่อยของ `main.tf`

ส่วนนี้สร้างเพียงกลุ่มทรัพยากรและแผนเท่านั้น ไม่ใช่บริการที่นำไปปรับใช้ได้ คุณต้องประกาศตัวแปรอินพุต ตัวให้บริการ `azurerm` ที่เข้ากันได้ เว็บแอป และการจับคู่แท็กบริการ/ชื่อทรัพยากรด้วย

```hcl
# infra/main.tf
resource "azurerm_resource_group" "rg" {
  name     = "rg-${var.environment_name}"
  location = var.location
  tags     = { "azd-env-name" = var.environment_name }
}

resource "azurerm_service_plan" "plan" {
  name                = "plan-${var.environment_name}"
  resource_group_name = azurerm_resource_group.rg.name
  location            = azurerm_resource_group.rg.location
  os_type             = "Linux"
  sku_name            = "B1"
}
```

### azd เชื่อมต่อกับเอาต์พุต Terraform ของคุณอย่างไร

azd อ่าน **เอาต์พุต** ของ Terraform ไปเป็นค่าของสภาพแวดล้อม ส่วนย่อยนี้สมมติว่าคุณได้กำหนด `azurerm_linux_web_app.web` ไว้แล้ว การค้นหาบริการยังคงต้องใช้ชื่อทรัพยากรหรือแท็ก `azd-service-name` ที่ตรงกัน:

```hcl
# infra/outputs.tf
output "AZURE_LOCATION" {
  value = var.location
}

output "SERVICE_WEB_ENDPOINT_URL" {
  value = "https://${azurerm_linux_web_app.web.default_hostname}"
}
```

> **สำคัญ:** azd ใช้แท็ก `azd-env-name` และเอาต์พุต `AZURE_*` เพื่อติดตามทรัพยากรในแต่ละสภาพแวดล้อม ติดแท็กกลุ่มทรัพยากรด้วย `"azd-env-name" = var.environment_name` เสมอ เพื่อให้ `azd down` ค้นหาและลบทุกอย่างได้

### ปรับใช้ด้วย Terraform

คำสั่งเหมือนกับ Bicep ทุกประการ:

```bash
azd auth login
azd env new dev
azd provision --preview   # azd runs 'terraform plan' under the hood
azd up                    # provision + deploy
azd down --force          # destroys the Terraform-managed resources
```

> **ข้อกำหนดเบื้องต้น:** ต้องติดตั้ง Terraform และเพิ่มไว้ใน `PATH` ของคุณ azd จัดการ *เวิร์กโฟลว์* ของ Terraform แต่ไม่ได้ติดตั้ง Terraform ให้คุณ สำหรับสถานะ ค่าเริ่มต้นของ azd คือสถานะในเครื่อง สำหรับทีม ให้กำหนดค่าแบ็กเอนด์ระยะไกล (เช่น แบ็กเอนด์ Azure Storage) ใน `provider.tf`

หากต้องการโปรเจกต์เริ่มต้นที่ใช้ Terraform และเรียกใช้งานได้อย่างสมบูรณ์ ให้เรียกดู [แกลเลอรี Awesome AZD](https://azure.github.io/awesome-azd/) แล้วกรองตาม Terraform หรือดู [เอกสาร Terraform ของ azd อย่างเป็นทางการ](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd)

## 🧩 เครื่องมือโครงสร้างพื้นฐานอื่น ๆ

Pulumi ไม่ใช่ตัวให้บริการจัดเตรียมทรัพยากรในตัวของ azd 1.37.2 การตั้งค่า `infra.provider: pulumi` เพียงอย่างเดียวไม่ได้ทำให้การผสานรวมใช้งานได้ และ `azd env new` จะไม่สร้าง/เลือกสแต็ก Pulumi โดยอัตโนมัติ หากคุณใช้เครื่องมือ IaC อื่น ให้ทำตามเอกสารของส่วนขยายตัวให้บริการที่ผ่านการตรวจสอบแล้ว หรือจัดการวงจรชีวิตของเครื่องมือนั้นอย่างชัดเจนในเวิร์กโฟลว์ของคุณเอง หลักสูตรนี้ไม่มีตัวให้บริการ Pulumi และไม่ได้ตรวจสอบความถูกต้องของตัวให้บริการดังกล่าว

## 🎯 การเลือกโฮสต์สำหรับบริการของคุณ

ฟิลด์ `host` ใน `azure.yaml` เป็นตัวกำหนดว่าโค้ดของคุณจะทำงานที่ใด azd รองรับโฮสต์หลายแบบ การเลือกให้เหมาะสมสำคัญกว่าภาษาโครงสร้างพื้นฐาน ต่อไปนี้คือการเปรียบเทียบที่เข้าใจง่ายสำหรับผู้เริ่มต้น:

| ค่า `host` | เหมาะที่สุดสำหรับ | เหตุผล |
|--------------|----------|-----|
| `appservice` | เว็บแอปและ API แบบดั้งเดิม | PaaS ที่เรียบง่ายที่สุด ไม่ต้องใช้คอนเทนเนอร์ |
| `staticwebapp` | SPA ฝั่งฟรอนต์เอนด์ (React, Vue, Angular) | CDN ทั่วโลก + SSL ฟรี พร้อมการรองรับ API ในตัว |
| `function` | เวิร์กโหลดแบบขับเคลื่อนด้วยเหตุการณ์และไร้เซิร์ฟเวอร์ | ปรับขนาดลงเหลือศูนย์ จ่ายตามการเรียกใช้งาน |
| `containerapp` | ไมโครเซอร์วิสที่ใช้คอนเทนเนอร์ | คอนเทนเนอร์ไร้เซิร์ฟเวอร์ ปรับขนาดลงเหลือศูนย์ มี ingress ในตัว |
| `aks` | ความต้องการด้านการประสานงานที่ซับซ้อน | ควบคุม Kubernetes ได้เต็มรูปแบบเมื่อจำเป็นจริง ๆ |
| `springapp` | การปรับใช้ Azure Spring Apps ที่มีอยู่ | เป้าหมายเดิม บริการจะยุติในวันที่ 31 มีนาคม 2028 และปิดรับลูกค้าใหม่ |

### ควรเลือกใช้ AKS เมื่อใด

**Azure Kubernetes Service (`host: aks`)** มอบความสามารถทั้งหมดของ Kubernetes ทั้งคอนโทรลเลอร์แบบกำหนดเอง เซอร์วิสเมช เครือข่ายที่ซับซ้อน และการจัดตารางงานอย่างละเอียด แต่ความสามารถเหล่านี้ก็มาพร้อมภาระด้านการปฏิบัติงาน: คุณต้องจัดการพูลโหนด การอัปเกรด และเครือข่ายคลัสเตอร์

```yaml
services:
  api:
    project: ./src/api
    language: js
    host: aks          # deploys to an existing AKS cluster
```

> **เริ่มจากสิ่งที่ง่ายกว่าหากทำได้** สำหรับไมโครเซอร์วิสส่วนใหญ่ **Container Apps** มอบคอนเทนเนอร์ การปรับขนาดอัตโนมัติ และการปรับขนาดลงเหลือศูนย์ โดยไม่ต้องจัดการคลัสเตอร์ เลือก AKS เฉพาะเมื่อต้องใช้ฟีเจอร์เฉพาะของ Kubernetes เท่านั้น

### ควรใช้ Azure Spring Apps เมื่อใด

**Azure Spring Apps (`host: springapp`)** เป็นสภาพแวดล้อมรันไทม์ที่มีการจัดการ ซึ่งออกแบบมาโดยเฉพาะสำหรับ Spring Boot โดยจัดการการค้นหาบริการ เซิร์ฟเวอร์การกำหนดค่า และการปรับใช้แบบ blue-green เพื่อให้ทีม Java ไม่ต้องดูแลโครงสร้างพื้นฐานเอง

```yaml
services:
  catalog:
    project: ./src/catalog
    language: java
    host: springapp
```

> อย่าเลือก Azure Spring Apps สำหรับโปรเจกต์ใหม่ของผู้เริ่มต้น: บริการปิดรับลูกค้าใหม่และ [จะยุติในวันที่ 31 มีนาคม 2028](https://learn.microsoft.com/azure/spring-apps/basic-standard/retirement-announcement) ควรเลือกทางเลือกที่ยังรองรับ เช่น Container Apps และวางแผนย้ายระบบสำหรับการปรับใช้ที่มีอยู่

## 🗃️ การจัดเตรียมฐานข้อมูล

### Cosmos DB
```bicep
resource cosmosAccount 'Microsoft.DocumentDB/databaseAccounts@2023-04-15' = {
  name: '${applicationName}-cosmos-${resourceToken}'
  location: location
  tags: tags
  kind: 'GlobalDocumentDB'
  properties: {
    databaseAccountOfferType: 'Standard'
    locations: [
      {
        locationName: location
        failoverPriority: 0
        isZoneRedundant: false
      }
    ]
    capabilities: [
      {
        name: 'EnableServerless'
      }
    ]
  }
}

resource cosmosDatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2023-04-15' = {
  parent: cosmosAccount
  name: '${applicationName}db'
  properties: {
    resource: {
      id: '${applicationName}db'
    }
  }
}

resource todoContainer 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases/containers@2023-04-15' = {
  parent: cosmosDatabase
  name: 'todos'
  properties: {
    resource: {
      id: 'todos'
      partitionKey: {
        paths: ['/userId']
        kind: 'Hash'
      }
    }
  }
}
```

### PostgreSQL
**ข้อกำหนดเบื้องต้นของส่วนย่อย:** ประกาศ `@secure() param databasePassword string` และใช้ค่าที่กำหนดมาให้อย่างรัดกุม เลือกการเข้าถึงแบบสาธารณะ **หรือ** ผสานรวมซับเน็ตที่มอบหมายและ DNS ส่วนตัวด้านล่าง ทั้งสองส่วนย่อยไม่ได้เชื่อมต่อกันโดยอัตโนมัติ

```bicep
resource postgresServer 'Microsoft.DBforPostgreSQL/flexibleServers@2022-12-01' = {
  name: '${applicationName}-postgres-${resourceToken}'
  location: location
  tags: tags
  sku: {
    name: 'Standard_B1ms'
    tier: 'Burstable'
  }
  properties: {
    version: '14'
    administratorLogin: 'dbadmin'
    administratorLoginPassword: databasePassword
    storage: {
      storageSizeGB: 32
    }
    backup: {
      backupRetentionDays: 7
      geoRedundantBackup: 'Disabled'
    }
    highAvailability: {
      mode: 'Disabled'
    }
  }
}

resource postgresDatabase 'Microsoft.DBforPostgreSQL/flexibleServers/databases@2022-12-01' = {
  parent: postgresServer
  name: '${applicationName}db'
  properties: {
    charset: 'utf8'
    collation: 'en_US.utf8'
  }
}

// Allow Azure services to connect
resource firewallRule 'Microsoft.DBforPostgreSQL/flexibleServers/firewallRules@2022-12-01' = {
  parent: postgresServer
  name: 'AllowAzureServices'
  properties: {
    startIpAddress: '0.0.0.0'
    endIpAddress: '0.0.0.0'
  }
}
```

กฎ `0.0.0.0` อนุญาตการเชื่อมต่อจากบริการ Azure นอกเหนือจากการสมัครใช้งานของคุณเอง นี่ไม่ใช่เครือข่ายส่วนตัว สำหรับเวิร์กโหลดจริงควรเลือกการออกแบบเครือข่ายที่จำกัดการเข้าถึง

## 🔒 การจัดการความปลอดภัยและข้อมูลลับ

### การผสานรวม Key Vault
```bicep
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: '${applicationName}-kv-${resourceToken}'
  location: location
  tags: tags
  properties: {
    sku: {
      family: 'A'
      name: 'standard'
    }
    tenantId: subscription().tenantId
    enableRbacAuthorization: true
    enableSoftDelete: true
    softDeleteRetentionInDays: 7
  }
}

// Grant Key Vault access to the web app
resource webAppKeyVaultAccess 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(keyVault.id, webApp.id, 'Key Vault Secrets User')
  scope: keyVault
  properties: {
    roleDefinitionId: subscriptionResourceId(
      'Microsoft.Authorization/roleDefinitions',
      '4633458b-17de-408a-b874-0445c86b69e6' // Key Vault Secrets User
    )
    principalId: webApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}

// Store database connection string in Key Vault
resource databaseConnectionSecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'database-connection-string'
  properties: {
    value: 'Server=${postgresServer.properties.fullyQualifiedDomainName};Database=${postgresDatabase.name};Port=5432;User Id=${postgresServer.properties.administratorLogin};Password=${databasePassword};'
  }
}
```

### การกำหนดค่า Managed Identity
```bicep
resource webApp 'Microsoft.Web/sites@2022-03-01' = {
  name: '${applicationName}-web-${resourceToken}'
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    serverFarmId: appServicePlan.id
    siteConfig: {
      appSettings: [
        {
          name: 'DATABASE_CONNECTION_STRING'
          value: '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=database-connection-string)'
        }
        {
          name: 'NODE_ENV'
          value: 'production'
        }
      ]
    }
  }
}
```

สำหรับอัตลักษณ์ที่กำหนดโดยระบบ อย่าตั้งค่า `AZURE_CLIENT_ID` เป็นรหัสหลักของอัตลักษณ์ อัตลักษณ์ที่กำหนดโดยผู้ใช้จะใช้ **รหัสไคลเอ็นต์** ไม่ใช่รหัสออบเจ็กต์/รหัสหลัก การอ้างอิง Key Vault ยังต้องมีการกำหนดบทบาทของ vault ให้กับอัตลักษณ์ของแอป และต้องมีสิทธิ์เข้าถึงเครือข่ายด้วย

## 🌍 เครือข่ายและการเชื่อมต่อ

### การกำหนดค่าเครือข่ายเสมือน
```bicep
resource vnet 'Microsoft.Network/virtualNetworks@2023-04-01' = {
  name: '${applicationName}-vnet-${resourceToken}'
  location: location
  tags: tags
  properties: {
    addressSpace: {
      addressPrefixes: ['10.0.0.0/16']
    }
    subnets: [
      {
        name: 'app-subnet'
        properties: {
          addressPrefix: '10.0.1.0/24'
          serviceEndpoints: [
            {
              service: 'Microsoft.Storage'
            }
            {
              service: 'Microsoft.KeyVault'
            }
          ]
        }
      }
      {
        name: 'db-subnet'
        properties: {
          addressPrefix: '10.0.2.0/24'
          delegations: [
            {
              name: 'postgres-delegation'
              properties: {
                serviceName: 'Microsoft.DBforPostgreSQL/flexibleServers'
              }
            }
          ]
        }
      }
    ]
  }
}

// Private DNS Zone for PostgreSQL
resource privateDnsZone 'Microsoft.Network/privateDnsZones@2020-06-01' = {
  name: '${applicationName}.postgres.database.azure.com'
  location: 'global'
  tags: tags
}

resource privateDnsZoneLink 'Microsoft.Network/privateDnsZones/virtualNetworkLinks@2020-06-01' = {
  parent: privateDnsZone
  name: '${applicationName}-dns-link'
  location: 'global'
  properties: {
    registrationEnabled: false
    virtualNetwork: {
      id: vnet.id
    }
  }
}
```

### Application Gateway พร้อม SSL
**ส่วนย่อยสถาปัตยกรรมที่ไม่สมบูรณ์ ไม่ใช่เกตเวย์ที่นำไปปรับใช้ได้:** เพิ่ม `gateway-subnet` โดยเฉพาะลงใน VNet พร้อมพูลแบ็กเอนด์ การตั้งค่า HTTP ตัวรับฟัง กฎการกำหนดเส้นทางที่มีลำดับความสำคัญ และใบรับรอง TLS (หรือการอ้างอิง Key Vault ที่ได้รับอนุญาต) การเปิดพอร์ต 443 เพียงอย่างเดียวไม่ได้กำหนดค่า HTTPS

```bicep
resource publicIP 'Microsoft.Network/publicIPAddresses@2023-04-01' = {
  name: '${applicationName}-agw-pip-${resourceToken}'
  location: location
  tags: tags
  sku: {
    name: 'Standard'
    tier: 'Regional'
  }
  properties: {
    publicIPAllocationMethod: 'Static'
  }
}

resource applicationGateway 'Microsoft.Network/applicationGateways@2023-04-01' = {
  name: '${applicationName}-agw-${resourceToken}'
  location: location
  tags: tags
  properties: {
    sku: {
      name: 'Standard_v2'
      tier: 'Standard_v2'
      capacity: 1
    }
    gatewayIPConfigurations: [
      {
        name: 'appGatewayIpConfig'
        properties: {
          subnet: {
            id: '${vnet.id}/subnets/gateway-subnet'
          }
        }
      }
    ]
    frontendIPConfigurations: [
      {
        name: 'appGatewayFrontendIP'
        properties: {
          publicIPAddress: {
            id: publicIP.id
          }
        }
      }
    ]
    frontendPorts: [
      {
        name: 'port80'
        properties: {
          port: 80
        }
      }
      {
        name: 'port443'
        properties: {
          port: 443
        }
      }
    ]
  }
}
```

## 📊 การติดตามตรวจสอบและการสังเกตการณ์

### Application Insights
```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: '${applicationName}-logs-${resourceToken}'
  location: location
  tags: tags
  properties: {
    sku: {
      name: 'PerGB2018'
    }
    retentionInDays: 30
  }
}

resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: '${applicationName}-ai-${resourceToken}'
  location: location
  tags: tags
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalytics.id
  }
}

// Output connection string for applications
output APPLICATION_INSIGHTS_CONNECTION_STRING string = applicationInsights.properties.ConnectionString
```

### เมตริกและการแจ้งเตือนแบบกำหนดเอง
```bicep
resource cpuAlert 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: '${applicationName}-cpu-alert'
  location: 'global'
  tags: tags
  properties: {
    description: 'Alert when CPU usage is high'
    severity: 2
    enabled: true
    scopes: [appServicePlan.id]
    evaluationFrequency: 'PT5M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'CPU Usage'
          metricName: 'CpuPercentage'
          metricNamespace: 'Microsoft.Web/serverfarms'
          operator: 'GreaterThan'
          threshold: 80
          timeAggregation: 'Average'
        }
      ]
    }
    actions: [
      {
        actionGroupId: actionGroup.id
      }
    ]
  }
}
```

## 🔧 การกำหนดค่าเฉพาะสภาพแวดล้อม

### ไฟล์พารามิเตอร์สำหรับสภาพแวดล้อมต่าง ๆ
ไฟล์สองไฟล์ด้านล่างเป็น **ตัวอย่างไฟล์พารามิเตอร์ทางเลือก** azd ไม่ได้เลือก `main.parameters.dev.json` หรือ `main.parameters.prod.json` ตามชื่อสภาพแวดล้อมโดยอัตโนมัติ ให้ใช้ `main.parameters.json` จริงพร้อมการแทนค่าสภาพแวดล้อม (เช่น `${APP_SERVICE_SKU=B1}`) และประกาศ/ใช้พารามิเตอร์ทุกตัวใน Bicep

ตัวอย่างเนื้อหาสำหรับ `infra/main.parameters.dev.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSku": {
      "value": "B1"
    },
    "databaseSku": {
      "value": "Standard_B1ms"
    },
    "enableBackup": {
      "value": false
    }
  }
}
```

ตัวอย่างเนื้อหาสำหรับ `infra/main.parameters.prod.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSku": {
      "value": "P1v3"
    },
    "databaseSku": {
      "value": "Standard_D2s_v3"
    },
    "enableBackup": {
      "value": true
    },
    "replicaCount": {
      "value": 3
    }
  }
}
```

### การจัดเตรียมทรัพยากรแบบมีเงื่อนไข
```bicep
@description('Environment type (dev, staging, prod)')
@allowed(['dev', 'staging', 'prod'])
param environmentType string = 'dev'

// Development resources
resource devStorage 'Microsoft.Storage/storageAccounts@2023-01-01' = if (environmentType == 'dev') {
  name: 'stdev${resourceToken}'
  location: location
  kind: 'StorageV2'
  sku: {
    name: 'Standard_LRS'
  }
}

// Production resources with geo-redundancy
resource prodStorage 'Microsoft.Storage/storageAccounts@2023-01-01' = if (environmentType == 'prod') {
  name: 'stprod${resourceToken}'
  location: location
  kind: 'StorageV2'
  sku: {
    name: 'Standard_GRS'
  }
  properties: {
    accessTier: 'Hot'
    supportsHttpsTrafficOnly: true
    minimumTlsVersion: 'TLS1_2'
  }
}
```

## 🚀 รูปแบบการจัดเตรียมขั้นสูง

### การปรับใช้หลายภูมิภาค
```bicep
@description('Primary region')
param primaryLocation string = 'eastus2'

@description('Secondary region')
param secondaryLocation string = 'westus2'

// Primary region resources
module primaryRegion 'modules/region.bicep' = {
  name: 'primary-region'
  params: {
    location: primaryLocation
    isPrimary: true
    applicationName: applicationName
    environmentName: environmentName
  }
}

// Secondary region resources
module secondaryRegion 'modules/region.bicep' = {
  name: 'secondary-region'
  params: {
    location: secondaryLocation
    isPrimary: false
    applicationName: applicationName
    environmentName: environmentName
  }
}

// Traffic Manager for global load balancing
resource trafficManager 'Microsoft.Network/trafficmanagerprofiles@2022-04-01' = {
  name: '${applicationName}-tm-${resourceToken}'
  location: 'global'
  properties: {
    profileStatus: 'Enabled'
    trafficRoutingMethod: 'Priority'
    dnsConfig: {
      relativeName: '${applicationName}-${environmentName}'
      ttl: 30
    }
    monitorConfig: {
      protocol: 'HTTPS'
      port: 443
      path: '/health'
    }
    endpoints: [
      {
        name: 'primary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: primaryRegion.outputs.webAppId
          priority: 1
        }
      }
      {
        name: 'secondary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: secondaryRegion.outputs.webAppId
          priority: 2
        }
      }
    ]
  }
}
```

### การทดสอบโครงสร้างพื้นฐาน
```bash
# Local compilation checks syntax/types; this does not provision infrastructure
az bicep build --file infra/main.bicep --stdout

# After deploying your own complete app, test an actual application route
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error "$WEB_URL"
```

การจัดเตรียมโครงสร้างพื้นฐานไม่ได้ปรับใช้โค้ดแอปพลิเคชันของคุณ ให้เรียกใช้การตรวจสอบแอปพลิเคชันหลังจาก `azd deploy`/`azd up` เท่านั้น และใช้ `/health` เฉพาะเมื่อแอปของคุณรองรับ การปรับใช้สคริปต์ ARM สร้างทรัพยากร Azure และต้องมีอัตลักษณ์ เวอร์ชันรันไทม์ที่รองรับ และสิทธิ์เพิ่มเติม สคริปต์เหล่านี้ไม่ใช่การทดสอบหน่วยในเครื่อง

## 🧪 การแสดงตัวอย่างและการตรวจสอบโครงสร้างพื้นฐาน (ใหม่)

### แสดงตัวอย่างการเปลี่ยนแปลงโครงสร้างพื้นฐานก่อนปรับใช้

ฟีเจอร์ `azd provision --preview` ช่วยให้คุณ **จำลองการจัดเตรียมโครงสร้างพื้นฐาน** ก่อนปรับใช้ทรัพยากรจริง แนวคิดคล้ายกับ `terraform plan` หรือ `bicep what-if` โดยแสดง **มุมมองการทดลองใช้งาน** ของการเปลี่ยนแปลงที่จะเกิดขึ้นกับสภาพแวดล้อม Azure ของคุณ

#### 🛠️ ฟีเจอร์นี้ทำอะไร
- **วิเคราะห์เทมเพลต IaC ของคุณ** (Bicep หรือ Terraform)
- **แสดงตัวอย่างการเปลี่ยนแปลงทรัพยากร**: การเพิ่ม การลบ และการอัปเดต
- **ไม่ได้นำการเปลี่ยนแปลงโครงสร้างพื้นฐานที่ตัวให้บริการเสนอไปใช้** — ตรวจสอบฮุกของโปรเจกต์ก่อน สคริปต์อาจมีผลข้างเคียง และการแสดงตัวอย่างยังคงต้องใช้สิทธิ์ Azure

#### กรณีการใช้งาน
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Preview for specific environment
azd provision --preview -e production
```

คำสั่งนี้ช่วยให้คุณ:
- **ตรวจสอบการเปลี่ยนแปลงโครงสร้างพื้นฐาน** ก่อนจัดเตรียมทรัพยากร
- **ตรวจพบการกำหนดค่าผิดพลาดได้ตั้งแต่เนิ่น ๆ** ในวงจรการพัฒนา
- **ทำงานร่วมกันได้อย่างปลอดภัย** ในสภาพแวดล้อมการทำงานเป็นทีม
- **รับรองการปรับใช้โดยใช้สิทธิ์น้อยที่สุด** โดยไม่มีเรื่องไม่คาดคิด

มีประโยชน์เป็นพิเศษเมื่อ:
- ทำงานกับสภาพแวดล้อมที่มีหลายบริการซับซ้อน
- เปลี่ยนแปลงโครงสร้างพื้นฐานสำหรับใช้งานจริง
- ตรวจสอบการแก้ไขเทมเพลตก่อนอนุมัติ PR
- ฝึกสมาชิกใหม่ในทีมเกี่ยวกับรูปแบบโครงสร้างพื้นฐาน

### ตัวอย่างผลลัพธ์การแสดงตัวอย่าง
ผลลัพธ์การแสดงตัวอย่างที่แน่นอนแตกต่างกันไปตามตัวให้บริการและโครงสร้างโปรเจกต์ แต่ผลลัพธ์ควรระบุการเปลี่ยนแปลงที่เสนอไว้อย่างชัดเจนก่อนนำสิ่งใดไปใช้

```text
$ azd provision --preview

🔍 Previewing infrastructure changes...

The following resources will be created:
  + azurerm_resource_group.rg
  + azurerm_app_service_plan.plan
  + azurerm_linux_web_app.web
  + azurerm_cosmosdb_account.cosmos

The following resources will be modified:
  ~ azurerm_key_vault.kv
    ~ access_policy (forces replacement)

The following resources will be destroyed:
  - azurerm_storage_account.old_storage

⚠️  Warning: 1 resource will be replaced

✅ Preview completed successfully!
```

## �🔄 การอัปเดตและการย้ายทรัพยากร

### การอัปเดตทรัพยากรอย่างปลอดภัย
```bash
# Preview infrastructure changes first (RECOMMENDED)
azd provision --preview

# Apply changes after preview confirmation
azd provision
# In automation, --no-prompt uses known values and fails on unresolved decisions;
# it is not an approval bypass.

# For rollback, use Git to revert infrastructure changes:
git revert HEAD  # Revert last infrastructure commit
azd provision    # Apply previous infrastructure state
```

### การย้ายฐานข้อมูล
**รูปแบบสคริปต์การปรับใช้ที่ไม่สมบูรณ์:** ต้องกำหนดค่าอัตลักษณ์ที่กำหนดโดยผู้ใช้ในกรณีที่จำเป็น ใช้รันไทม์ Azure CLI ที่รองรับ มีเครื่องมือย้ายข้อมูลพร้อมใช้งาน จัดเตรียมไดเรกทอรี/การกำหนดค่าการย้ายข้อมูล และมีการเชื่อมต่อฐานข้อมูล ไม่สามารถเรียกใช้ได้เพียงแค่วางทรัพยากรนี้ลงในเทมเพลต

```bicep
resource migrationScript 'Microsoft.Resources/deploymentScripts@2020-10-01' = {
  name: 'database-migration'
  location: location
  kind: 'AzureCLI'
  properties: {
    azCliVersion: '2.40.0'
    scriptContent: '''
      # Install database migration tools
      npm install -g db-migrate db-migrate-pg
      
      # Run migrations
      db-migrate up --config database.json --env production
      
      echo "Database migration completed successfully"
    '''
    environmentVariables: [
      {
        name: 'DATABASE_URL'
        secureValue: databaseConnectionString
      }
    ]
    timeout: 'PT30M'
    cleanupPreference: 'OnSuccess'
    retentionInterval: 'P1D'
  }
}
```

## 🎯 แนวทางปฏิบัติที่ดีที่สุด

### 1. ข้อตกลงการตั้งชื่อทรัพยากร
```bicep
var naming = {
  resourceGroup: 'rg-${applicationName}-${environmentName}-${location}'
  appService: '${applicationName}-web-${resourceToken}'
  database: '${applicationName}-db-${resourceToken}'
  storage: 'st${resourceToken}' // lowercase alphanumeric, <=24 characters
  keyVault: 'kv-${resourceToken}' // <=24 characters
}
```

### 2. กลยุทธ์การติดแท็ก
```bicep
// utcNow is only allowed in a parameter default, not directly in a variable.
param deploymentDate string = utcNow('yyyy-MM-dd')

var commonTags = {
  'azd-env-name': environmentName
  'azd-app': applicationName
  'environment': environmentName
  'cost-center': 'engineering'
  'owner': 'platform-team'
  'project': applicationName
  'deployment-date': deploymentDate
}
```

### 3. การตรวจสอบพารามิเตอร์
```bicep
@description('Environment name')
@minLength(3)
@maxLength(20)
param environmentName string

@description('Location for resources')
@allowed(['eastus2', 'westus2', 'centralus'])
param location string

@description('App Service SKU')
@allowed(['B1', 'B2', 'S1', 'S2', 'P1v3', 'P2v3'])
param appServiceSku string = 'B1'
```

### 4. การจัดระเบียบเอาต์พุต
```bicep
// Service endpoints
output WEB_URL string = 'https://${webApp.properties.defaultHostName}'
output API_URL string = 'https://${apiApp.properties.defaultHostName}'

// Resource identifiers
output WEB_APP_NAME string = webApp.name
output API_APP_NAME string = apiApp.name
output DATABASE_NAME string = database.name

// Connection strings (for secure reference)
output DATABASE_CONNECTION_STRING_KEY string = '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=database-connection-string)'
```

## ขั้นตอนถัดไป

- [การวางแผนก่อนการปรับใช้](../chapter-06-pre-deployment/capacity-planning.md) - ตรวจสอบความพร้อมใช้งานของทรัพยากร
- [ปัญหาที่พบบ่อย](../chapter-07-troubleshooting/common-issues.md) - แก้ไขปัญหาโครงสร้างพื้นฐาน
- [คู่มือการแก้ไขข้อบกพร่อง](../chapter-07-troubleshooting/debugging.md) - แก้ไขปัญหาการจัดเตรียมทรัพยากร
- [การเลือก SKU](../chapter-06-pre-deployment/sku-selection.md) - เลือกระดับบริการที่เหมาะสม

## แหล่งข้อมูลเพิ่มเติม

- [เอกสารประกอบ Azure Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [เทมเพลต Azure Resource Manager](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/)
- [ศูนย์สถาปัตยกรรม Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [กรอบงาน Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

---

**การนำทาง**
- **บทเรียนก่อนหน้า**: [คู่มือการปรับใช้](deployment-guide.md)
- **บทเรียนถัดไป**: [การวางแผนความจุ](../chapter-06-pre-deployment/capacity-planning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->