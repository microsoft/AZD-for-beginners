# 使用 AZD 预配 Azure 资源

**章节导航:**
- **📚 课程主页**: [AZD 入门](../../README.md)
- **📖 当前章节**: 第 4 章 - 基础设施即代码与部署
- **⬅️ 上一章**: [部署指南](deployment-guide.md)
- **➡️ 下一章**: [第 5 章：多智能体 AI 解决方案](../../examples/retail-scenario.md)
- **🔧 相关内容**: [第 6 章：部署前验证](../chapter-06-pre-deployment/capacity-planning.md)

## 简介

本指南介绍如何使用 Azure Developer CLI 及其内置的 Bicep 和 Terraform 提供程序来预配和管理 Azure 资源。

> 审核基准 `azd 1.37.2` (2026 年 11 月)。除非另有说明，Bicep、Terraform 和脚本示例均为 <strong>示意片段</strong>, 并非完整模板。请将它们合并到提供所引用参数、模块、标识、网络和应用程序代码的项目中。本次审核未执行 Azure 资源预配。

## 学习目标

完成本指南后，你将能够：
- 掌握基础设施即代码原则和 Azure 资源预配
- 了解 Azure Developer CLI 支持的多种 IaC 提供程序
- 为常见应用程序架构设计并实现 Bicep 模板
- 配置资源参数、变量和特定于环境的设置
- 实现包括网络和安全在内的高级基础设施模式
- 管理资源生命周期、更新和依赖项解析

## 学习成果

完成后，你将能够：
- 使用 Bicep 和 ARM 模板设计并预配 Azure 基础设施
- 配置具有适当资源依赖项的复杂多服务架构
- 实现适用于多个环境和配置的参数化模板
- 排查基础设施预配问题并解决部署失败
- 在基础设施设计中应用 Azure Well-Architected Framework 原则
- 管理基础设施更新并实施基础设施版本控制策略

## 基础设施预配概述

Azure Developer CLI 支持多种基础设施即代码 (IaC) 提供程序：
- **Bicep** (推荐) - Azure 的领域专用语言
- **ARM 模板** - Bicep 会编译为 ARM；原始 ARM JSON 并非单独内置的 `infra.provider`
- **Terraform** - 多云基础设施工具
- <strong>扩展提供程序</strong> - 需要单独安装提供程序扩展，并遵循其文档中的配置；不要假设任何提供程序字符串都受支持

## 了解 Azure 资源

### 资源层次结构
```
Azure Account
└── Subscriptions
    └── Resource Groups
        └── Resources (App Service, Storage, Database, etc.)
```

### 应用程序常用 Azure 服务
- <strong>计算</strong>: App Service、Container Apps、Functions、Virtual Machines
- <strong>存储</strong>: Storage Account、Cosmos DB、SQL Database、PostgreSQL
- <strong>网络</strong>: Virtual Network、Application Gateway、CDN
- <strong>安全</strong>: Key Vault、Application Insights、Log Analytics
- **人工智能/和机器学习**: Azure AI Services、Azure OpenAI、Azure Machine Learning

## Bicep 基础设施模板

### 基本 Bicep 模板结构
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

要构成完整的 azd 项目，请从订阅范围的 `infra/main.bicep` 调用此模块，该模块会创建带标记的资源组并传入其范围。请确保 `environmentName`/`location` 中的 `main.parameters.json`相匹配。 `azd-service-name: web` 标记会将资源与 `services.web`关联；仅使用任意输出名称不会配置服务发现。

### 高级 Bicep 模式

#### 模块化基础设施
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

#### 有条件地创建资源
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

Bicep 是 azd 的默认选项，但 azd 也支持 **Terraform**—如果团队已经采用它作为标准，或者你要管理多云基础设施，那么它会很有用。azd 工作流 (`azd up`, `azd provision`, `azd down`) 保持不变；变化的只有基础设施语言和文件夹布局。

### 告知 azd 使用 Terraform

添加一个 `infra` 部分到 `azure.yaml` 以指向 Terraform 提供程序：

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

### Terraform 文件夹布局

使用 Terraform 提供程序时，你的 `infra/` 文件夹使用 `.tf` 文件，而非 Bicep 文件：

```
infra/
├── main.tf            # resource definitions
├── variables.tf       # input variables
├── outputs.tf         # outputs azd reads back (endpoints, names)
├── provider.tf        # azurerm/azurecaf providers + backend
└── main.tfvars.json   # values azd injects per environment
```

### 一个 `main.tf` 片段

此片段只会创建资源组和计划，并不会部署可用的服务。你还必须声明输入变量、兼容的 `azurerm` 提供程序、Web 应用和服务标记/资源名称映射。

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

### azd 如何连接到 Terraform 输出

azd 会读取 Terraform <strong>输出</strong> 并将其写入环境值。此片段假设你已定义 `azurerm_linux_web_app.web`；服务发现仍然需要匹配的资源名称或 `azd-service-name` 标记：

```hcl
# infra/outputs.tf
output "AZURE_LOCATION" {
  value = var.location
}

output "SERVICE_WEB_ENDPOINT_URL" {
  value = "https://${azurerm_linux_web_app.web.default_hostname}"
}
```

> **重要提示:** azd 使用 `azd-env-name` 标记和 `AZURE_*` 输出来跟踪每个环境的资源。请务必使用 `"azd-env-name" = var.environment_name` 为资源组添加标记，这样 `azd down` 才能找到并删除所有资源。

### 使用 Terraform 进行部署

命令与使用 Bicep 时完全相同：

```bash
azd auth login
azd env new dev
azd provision --preview   # azd runs 'terraform plan' under the hood
azd up                    # provision + deploy
azd down --force          # destroys the Terraform-managed resources
```

> **先决条件:** 必须在你的 `PATH`上安装 Terraform。azd 会管理 Terraform 的 <em>工作流</em> 但不会替你安装 Terraform。对于状态管理，azd 默认使用本地状态；对于团队，请配置远程后端 (例如 Azure Storage 后端) 于 `provider.tf`.

如需完整且可运行的 Terraform 入门项目，请浏览 [Awesome AZD 库](https://azure.github.io/awesome-azd/) 并筛选 Terraform 项目，或查看官方的 [azd Terraform 文档](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

## 🧩 其他基础设施工具

Pulumi 不是 azd 1.37.2 内置的预配提供程序。仅设置 `infra.provider: pulumi` 并不能建立可正常工作的集成，而且 `azd env new` 不会自动创建/或选择 Pulumi 堆栈。如果使用其他 IaC 工具，请遵循经过验证的提供程序扩展文档，或在自己的工作流中明确管理其生命周期。本课程不提供或验证 Pulumi 提供程序。

## 🎯 为服务选择托管平台

中的 `host` 字段 `azure.yaml` 决定代码的运行位置。azd 支持多种托管平台——选择合适的平台比选择基础设施语言更重要。以下是面向初学者的对比：

| `host` 值 | 适用场景 | 原因 |
|--------------|----------|-----|
| `appservice` | 传统 Web 应用和 API | 最简单的 PaaS；无需容器 |
| `staticwebapp` | 前端 SPA (React、Vue、Angular) | 全球 CDN + 免费 SSL，内置 API 支持 |
| `function` | 事件驱动和无服务器工作负载 | 可缩至零，按执行次数付费 |
| `containerapp` | 容器化微服务 | 无服务器容器，可缩至零，内置入口 |
| `aks` | 复杂的编排需求 | 在确实需要时提供完全的 Kubernetes 控制 |
| `springapp` | 现有 Azure Spring Apps 部署 | 旧版目标平台；服务将于 2028 年 3 月 31 日退役，并已停止接受新客户 |

### 何时选择 AKS

**Azure Kubernetes Service (`host: aks`)** 为你提供 Kubernetes 的全部能力，包括自定义控制器、服务网格、复杂网络和精细调度。这些能力也带来了运维开销：你需要管理节点池、升级和集群网络。

```yaml
services:
  api:
    project: ./src/api
    language: js
    host: aks          # deploys to an existing AKS cluster
```

> **条件允许时，从更简单的方案开始.** 对于大多数微服务， **Container Apps** 无需管理集群，即可提供容器、自动缩放和缩至零功能。只有在需要 Kubernetes 特定功能时才选择 AKS。

### 何时使用 Azure Spring Apps

**Azure Spring Apps (`host: springapp`)** 是专为 Spring Boot 打造的托管运行时。它负责服务发现、配置服务器和蓝绿部署，因此 Java 团队无需自行运行基础设施。

```yaml
services:
  catalog:
    project: ./src/catalog
    language: java
    host: springapp
```

> 请勿在新的入门项目中选择 Azure Spring Apps：该服务已停止接受新客户，并将于 [2028 年 3 月 31 日退役](https://learn.microsoft.com/azure/spring-apps/basic-standard/retirement-announcement)。请优先选择 Container Apps 等受支持的替代方案，并为现有部署规划迁移。

## 🗃️ 数据库预配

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
**片段的前提条件:** 声明 `@secure() param databasePassword string` 并使用安全性较高的已提供值。选择公共访问 <strong>或</strong> 集成委托子网和/下方的专用 DNS；这两个代码片段不会自动相互连接。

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

此 `0.0.0.0` 规则允许来自你自己的订阅之外的 Azure 服务连接。它不属于专用网络；对于实际工作负载，请优先采用受限网络设计。

## 🔒 安全与机密管理

### Key Vault 集成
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

### 托管标识配置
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

对于系统分配的标识，请勿将 `AZURE_CLIENT_ID` 设置为其主体 ID。用户分配的标识使用其 **客户端 ID**, 而不是其对象/主体 ID。Key Vault 引用还需要应用标识的保管库角色分配和网络访问权限。

## 🌍 网络与连接

### 虚拟网络配置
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

### 配置带 SSL 的 Application Gateway
**不完整的架构片段，不是可部署的网关:** 在 VNet 中添加专用的 `gateway-subnet` 以及后端池、HTTP 设置、侦听器、带优先级的路由规则和 TLS 证书 (或经授权的 Key Vault 引用)。仅开放 443 端口并不能配置 HTTPS。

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

## 📊 监视与可观测性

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

### 自定义指标和警报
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

## 🔧 特定于环境的配置

### 不同环境的参数文件
以下两个文件是 <strong>参数文件的替代示例</strong>. azd 不会自动按环境名称选择 `main.parameters.dev.json` 或 `main.parameters.prod.json` 。请使用实际的 `main.parameters.json` 并替换其中的环境变量 (例如 `${APP_SERVICE_SKU=B1}`)，并声明/，使每个参数都能在 Bicep 中使用。

以下是 `infra/main.parameters.dev.json`:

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

的示例内容 `infra/main.parameters.prod.json`:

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

### 有条件地预配资源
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

## 🚀 高级预配模式

### 多区域部署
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

### 基础设施测试
```bash
# Local compilation checks syntax/types; this does not provision infrastructure
az bicep build --file infra/main.bicep --stdout

# After deploying your own complete app, test an actual application route
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error "$WEB_URL"
```

预配基础设施并不会部署应用程序代码。请仅在 `azd deploy`/`azd up`之后运行应用程序检查，并且仅在应用实现了该功能时才使用 `/health` 。ARM 部署脚本会创建 Azure 资源，因此还需要额外的标识、受支持的运行时版本和权限；它们不是本地单元测试。

## 🧪 基础设施预览与验证 (新增)

### 在部署前预览基础设施变更

此 `azd provision --preview` 功能可让你在 <strong>实际部署资源之前模拟基础设施预配</strong> 。从理念上说，它类似于 `terraform plan` 或 `bicep what-if`，能够提供 <strong>试运行视图</strong> ，展示 Azure 环境将发生哪些变化。

#### 🛠️ 功能说明
- **分析你的 IaC 模板** (Bicep 或 Terraform)
- <strong>预览资源变更</strong>: 新增、删除、更新
- <strong>不会应用提供程序提出的基础设施变更</strong> ——请先检查项目挂钩；脚本可能产生副作用，而且预览仍需要 Azure 权限

#### 使用场景
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Preview for specific environment
azd provision --preview -e production
```

此命令可帮助你：
- <strong>验证基础设施变更</strong> 在提交资源之前
- <strong>及早发现配置错误</strong> 以便在开发周期中处理
- <strong>安全地协作</strong> 适用于团队环境
- <strong>确保以最低权限进行部署</strong> 避免意外

以下场景中特别有用：
- 处理复杂的多服务环境
- 更改生产基础设施
- 在 PR 审批前验证模板修改
- 培训新团队成员了解基础设施模式

### 预览输出示例
具体预览输出因提供程序和项目结构而异，但结果应在应用任何变更之前清楚列出拟议的更改。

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

## �🔄 资源更新与迁移

### 安全地更新资源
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

### 数据库迁移
**不完整的部署脚本模式:** 需要在必要时配置用户分配的标识、受支持的 Azure CLI 运行时、可用的迁移工具、已提供的迁移目录/配置和数据库连接。仅将此资源粘贴到模板中并不足以使其可执行。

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

## 🎯 最佳实践

### 1. 资源命名约定
```bicep
var naming = {
  resourceGroup: 'rg-${applicationName}-${environmentName}-${location}'
  appService: '${applicationName}-web-${resourceToken}'
  database: '${applicationName}-db-${resourceToken}'
  storage: 'st${resourceToken}' // lowercase alphanumeric, <=24 characters
  keyVault: 'kv-${resourceToken}' // <=24 characters
}
```

### 2. 标记策略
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

### 3. 参数验证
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

### 4. 输出组织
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

## 后续步骤

- [部署前规划](../chapter-06-pre-deployment/capacity-planning.md) - 验证资源是否可用
- [常见问题](../chapter-07-troubleshooting/common-issues.md) - 排查基础设施问题
- [调试指南](../chapter-07-troubleshooting/debugging.md) - 调试预配问题
- [SKU 选择](../chapter-06-pre-deployment/sku-selection.md) - 选择合适的服务层级

## 其他资源

- [Azure Bicep 文档](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure 资源管理器模板](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/)
- [Azure 架构中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

<strong>导航</strong>
- <strong>上一课</strong>: [部署指南](deployment-guide.md)
- <strong>下一课</strong>: [容量规划](../chapter-06-pre-deployment/capacity-planning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->