# 使用 AZD 配置 Azure 資源

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 4 章 — 基礎結構即程式碼與部署
- **⬅️ 上一章**: [部署指南](deployment-guide.md)
- **➡️ 下一章**: [第 5 章：多代理 AI 解決方案](../../examples/retail-scenario.md)
- **🔧 相關內容**: [第 6 章：部署前驗證](../chapter-06-pre-deployment/capacity-planning.md)

## 簡介

本指南介紹如何使用 Azure Developer CLI 及其內建的 Bicep 和 Terraform 提供者配置及管理 Azure 資源。

> 審閱基準日期： `azd 1.37.2` (2026 年 11 月)。除非另有說明，Bicep、Terraform 和指令碼範例均為 <strong>示意片段</strong>, 而非完整範本。請將它們合併至具備所引用參數、模組、身分識別、網絡及應用程式程式碼的專案中。本次審閱未有實際執行 Azure 配置。

## 學習目標

完成本指南後，你將能夠：
- 掌握基礎結構即程式碼原則及 Azure 資源配置
- 了解 Azure Developer CLI 支援的多種 IaC 提供者
- 為常見的應用程式架構設計及實作 Bicep 範本
- 配置資源參數、變數及環境專屬設定
- 實作包括網絡及安全性的進階基礎結構模式
- 管理資源生命週期、更新及相依性解析

## 學習成果

完成後，你將能夠：
- 使用 Bicep 和 ARM 範本設計及配置 Azure 基礎結構
- 配置具有適當資源相依性的複雜多服務架構
- 實作適用於多種環境及配置的參數化範本
- 診斷基礎結構配置問題並解決部署失敗
- 在基礎結構設計中應用 Azure Well-Architected Framework 原則
- 管理基礎結構更新並實作基礎結構版本管理策略

## 基礎結構配置概覽

Azure Developer CLI 支援多種基礎結構即程式碼 (IaC) 提供者：
- **Bicep** (建議使用) - Azure 的領域專屬語言
- **ARM 範本** - Bicep 會編譯成 ARM；原始 ARM JSON 並非獨立的內建選項 `infra.provider`
- **Terraform** - 多雲基礎結構工具
- <strong>擴充功能提供者</strong> - 需要另行安裝提供者擴充功能，並遵循其文件中的配置；不可假設任何提供者字串都受支援

## 了解 Azure 資源

### 資源階層
```
Azure Account
└── Subscriptions
    └── Resource Groups
        └── Resources (App Service, Storage, Database, etc.)
```

### 常見的應用程式 Azure 服務
- <strong>運算</strong>: App Service、Container Apps、Functions、Virtual Machines
- <strong>儲存體</strong>: Storage Account、Cosmos DB、SQL Database、PostgreSQL
- <strong>網絡</strong>: Virtual Network、Application Gateway、CDN
- <strong>安全性</strong>: Key Vault、Application Insights、Log Analytics
- **AI/ML**: Azure AI Services、Azure OpenAI、Azure Machine Learning

## Bicep 基礎結構範本

### Bicep 範本基本結構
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

若要建立完整的 azd 專案，請從訂閱範圍呼叫此模組；該模組會 `infra/main.bicep` 建立已加上標籤的資源群組並傳入其範圍。請確保 `environmentName`/`location` 中的 `main.parameters.json`相符。 `azd-service-name: web` 標籤會將資源與 `services.web`關聯；單靠任意的輸出名稱並不能配置服務探索。

### 進階 Bicep 模式

#### 模組化基礎結構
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

#### 有條件地建立資源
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

## 🌐 在 azd 中使用 Terraform

Bicep 是 azd 的預設選項，但 azd 亦支援 **Terraform**—如果你的團隊已採用 Terraform 作為標準，或需要管理多雲基礎結構，它便是實用的選擇。azd 工作流程 (`azd up`, `azd provision`, `azd down`) 保持不變；只有基礎結構語言及資料夾結構會改變。

### 設定 azd 使用 Terraform

加入 `infra` 區段至 `azure.yaml` 並指向 Terraform 提供者：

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

### Terraform 資料夾結構

使用 Terraform 提供者時，你的 `infra/` 資料夾會使用 `.tf` 檔案，而非 Bicep：

```
infra/
├── main.tf            # resource definitions
├── variables.tf       # input variables
├── outputs.tf         # outputs azd reads back (endpoints, names)
├── provider.tf        # azurerm/azurecaf providers + backend
└── main.tfvars.json   # values azd injects per environment
```

### 此 `main.tf` 片段

只會建立資源群組和方案，並不是可部署的服務。你還必須宣告輸入變數、相容的 `azurerm` 提供者、Web 應用程式及其服務標籤/資源名稱對應。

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

### azd 如何連接 Terraform 輸出

azd 會將 Terraform <strong>輸出</strong> 讀取至環境值。此片段假設你已定義 `azurerm_linux_web_app.web`；服務探索仍需要相符的資源名稱或 `azd-service-name` 標籤：

```hcl
# infra/outputs.tf
output "AZURE_LOCATION" {
  value = var.location
}

output "SERVICE_WEB_ENDPOINT_URL" {
  value = "https://${azurerm_linux_web_app.web.default_hostname}"
}
```

> **重要:** azd 會使用 `azd-env-name` 標籤及 `AZURE_*` 輸出來追蹤各環境的資源。請務必為資源群組加上 `"azd-env-name" = var.environment_name` ，以便 `azd down` 找到並移除所有資源。

### 使用 Terraform 部署

指令與使用 Bicep 時完全相同：

```bash
azd auth login
azd env new dev
azd provision --preview   # azd runs 'terraform plan' under the hood
azd up                    # provision + deploy
azd down --force          # destroys the Terraform-managed resources
```

> **先決條件:** 必須已安裝 Terraform，並且位於你的 `PATH`之中。azd 會管理 Terraform <em>工作流程</em> 但不會替你安裝 Terraform。狀態預設採用本機儲存；團隊使用時，請配置遠端後端 (例如 Azure Storage 後端) 於 `provider.tf`.

如需可直接執行、以 Terraform 為基礎的入門專案，請瀏覽 [Awesome AZD 資源庫](https://azure.github.io/awesome-azd/) 並篩選 Terraform 專案，或參閱官方的 [azd Terraform 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

## 🧩 其他基礎結構工具

Pulumi 並非 azd 1.37.2 內建的配置提供者。單靠設定 `infra.provider: pulumi` 並不能建立可運作的整合，而 `azd env new` 亦不會自動建立/或選取 Pulumi 堆疊。如果你使用其他 IaC 工具，請遵循已驗證的提供者擴充功能文件，或在自己的工作流程中明確管理其生命週期。本課程不提供或驗證 Pulumi 提供者。

## 🎯 為服務選擇託管平台

中的 `host` 欄位會決定程式碼的執行位置。azd 支援多種託管平台——選擇合適的平台，比選擇基礎結構語言更重要。以下是適合初學者的比較： `azure.yaml` 比較

| `host` 值 | 最適合 | 原因 |
|--------------|----------|-----|
| `appservice` | 傳統 Web 應用程式及 API | 最簡單的 PaaS；無需容器 |
| `staticwebapp` | 前端 SPA (React、Vue、Angular) | 全球 CDN + 免費 SSL，內建 API 支援 |
| `function` | 事件驅動及無伺服器工作負載 | 可縮減至零，按執行次數付費 |
| `containerapp` | 容器化微服務 | 無伺服器容器、可縮減至零、內建入口 |
| `aks` | 複雜的協調需求 | 真正需要時才使用完整的 Kubernetes 控制能力 |
| `springapp` | 現有的 Azure Spring Apps 部署 | 舊有目標；服務將於 2028 年 3 月 31 日退役，並已停止接納新客戶 |

### 何時選用 AKS

**Azure Kubernetes Service (`host: aks`)** 讓你充分運用 Kubernetes 的能力——自訂控制器、服務網格、複雜網絡及精細排程。這種能力亦帶來營運負擔：你需要管理節點集區、升級及叢集網絡。

```yaml
services:
  api:
    project: ./src/api
    language: js
    host: aks          # deploys to an existing AKS cluster
```

> **能簡化就先選簡單方案.** 對大部分微服務而言， **Container Apps** 可提供容器、自動調整規模及縮減至零的功能，無需管理叢集。只有在需要 Kubernetes 專屬功能時才選擇 AKS。

### 何時使用 Azure Spring Apps

**Azure Spring Apps (`host: springapp`)** 是專為 Spring Boot 打造的受管理執行環境。它負責服務探索、設定伺服器及藍綠部署，讓 Java 團隊無須自行管理基礎結構。

```yaml
services:
  catalog:
    project: ./src/catalog
    language: java
    host: springapp
```

> 初學者的新專案請勿選用 Azure Spring Apps：它已停止接納新客戶，並將於 [2028 年 3 月 31 日退役](https://learn.microsoft.com/azure/spring-apps/basic-standard/retirement-announcement)。請優先選用 Container Apps 等受支援的替代方案，並為現有部署規劃遷移。

## 🗃️ 資料庫配置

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
**片段的先決條件:** 請宣告 `@secure() param databasePassword string` 並提供安全性較高的值。請選擇公開存取 <strong>或</strong> 整合已委派的子網路/及下方的私人 DNS；這兩段程式碼並不會自動互相連接。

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

此 `0.0.0.0` 規則允許來自你自己訂閱以外的 Azure 服務連線。這並非私人網絡；實際工作負載應優先採用受限的網絡設計。

## 🔒 安全性與密碼管理

### Key Vault 整合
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

### 受管理身分識別配置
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

若使用系統指派的身分識別，請勿將 `AZURE_CLIENT_ID` 設為其主體識別碼。使用者指派的身分識別則使用其 <strong>用戶端識別碼</strong>, 而非物件/主體識別碼。Key Vault 參照亦需要為應用程式身分識別指派 Key Vault 角色並配置網絡存取權。

## 🌍 網絡與連線能力

### 虛擬網絡配置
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

### 使用 SSL 的 Application Gateway
**未完整的架構片段，並非可部署的閘道:** 請在 VNet 中加入專用的 `gateway-subnet` ，以及後端集區、HTTP 設定、接聽程式、附有優先次序的路由規則和 TLS 憑證 (或已授權的 Key Vault 參照)。單純開啟連接埠 443 並不會配置 HTTPS。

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

## 📊 監察與可觀測性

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

### 自訂指標和警示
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

## 🔧 環境專屬配置

### 不同環境的參數檔案
以下兩個檔案是 <strong>不同的參數檔案範例</strong>. azd 不會按環境名稱自動選取 `main.parameters.dev.json` 或 `main.parameters.prod.json` 。請使用實際的 `main.parameters.json` 並在其中套用環境變數 (例如 `${APP_SERVICE_SKU=B1}`)，並在 Bicep 中宣告/及使用每個參數。

的範例內容 `infra/main.parameters.dev.json`:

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

的範例內容 `infra/main.parameters.prod.json`:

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

### 有條件地配置資源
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

## 🚀 進階配置模式

### 多區域部署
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

### 基礎結構測試
```bash
# Local compilation checks syntax/types; this does not provision infrastructure
az bicep build --file infra/main.bicep --stdout

# After deploying your own complete app, test an actual application route
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error "$WEB_URL"
```

配置基礎結構並不會部署應用程式程式碼。只有在 `azd deploy`/`azd up`之後才執行應用程式檢查，並且只在你的應用程式有實作相關功能時才使用 `/health` 。ARM 部署指令碼會建立 Azure 資源，並需要額外的身分識別、受支援的執行階段版本及權限；它們並非本機單元測試。

## 🧪 基礎結構預覽與驗證 (新增)

### 部署前預覽基礎結構變更

此 `azd provision --preview` 功能可讓你 <strong>模擬基礎結構配置</strong> 以便在實際部署資源前先行預覽。概念上類似 `terraform plan` 或 `bicep what-if`，讓你查看 Azure 環境將會有哪些變更的 <strong>試執行結果</strong> 。

#### 🛠️ 功能說明
- **分析你的 IaC 範本** (Bicep 或 Terraform)
- <strong>顯示資源變更預覽</strong>: 新增、刪除、更新
- <strong>不會套用提供者建議的基礎結構變更</strong> — 請先檢查專案 Hook；指令碼可能產生副作用，而且預覽仍需要 Azure 權限

#### 使用情境
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Preview for specific environment
azd provision --preview -e production
```

此指令有助於：
- <strong>驗證基礎結構變更</strong> 然後才提交資源
- <strong>及早發現配置錯誤</strong> 於開發週期中
- <strong>安全協作</strong> 於團隊環境中
- <strong>確保部署遵循最低權限原則</strong> 避免意外

以下情況尤其適用：
- 處理複雜的多服務環境
- 變更正式環境的基礎結構
- 在 PR 審批前驗證範本修改
- 培訓新團隊成員了解基礎結構模式

### 預覽輸出範例
確切的預覽輸出會因提供者及專案結構而異，但結果應清楚指出建議的變更，並確保在套用任何變更前先行檢視。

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

## �🔄 資源更新與遷移

### 安全地更新資源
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

### 資料庫遷移
**不完整的部署指令碼模式:** 需要在適用情況下配置使用者指派的身分識別、支援的 Azure CLI 執行階段、可用的遷移工具、提供的遷移目錄/配置及資料庫連線能力。單靠將此資源貼入範本並不能執行。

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

## 🎯 最佳做法

### 1. 資源命名慣例
```bicep
var naming = {
  resourceGroup: 'rg-${applicationName}-${environmentName}-${location}'
  appService: '${applicationName}-web-${resourceToken}'
  database: '${applicationName}-db-${resourceToken}'
  storage: 'st${resourceToken}' // lowercase alphanumeric, <=24 characters
  keyVault: 'kv-${resourceToken}' // <=24 characters
}
```

### 2. 標籤策略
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

### 3. 參數驗證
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

### 4. 輸出整理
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

## 下一步

- [部署前規劃](../chapter-06-pre-deployment/capacity-planning.md) - 驗證資源是否可用
- [常見問題](../chapter-07-troubleshooting/common-issues.md) - 排解基礎結構問題
- [偵錯指南](../chapter-07-troubleshooting/debugging.md) - 偵錯佈建問題
- [SKU 選擇](../chapter-06-pre-deployment/sku-selection.md) - 選擇合適的服務層級

## 其他資源

- [Azure Bicep 文件](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure 資源管理員範本](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

<strong>導覽</strong>
- <strong>上一課</strong>: [部署指南](deployment-guide.md)
- <strong>下一課</strong>: [容量規劃](../chapter-06-pre-deployment/capacity-planning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->