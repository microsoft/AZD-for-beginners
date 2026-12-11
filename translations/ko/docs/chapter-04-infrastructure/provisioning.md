# AZD를 사용한 Azure 리소스 프로비저닝

**장 탐색:**
- **📚 과정 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 4장 - 코드형 인프라와 배포
- **⬅이전**: [배포 가이드](deployment-guide.md)
- **➡다음 장**: [5장: 멀티 에이전트 AI 솔루션](../../examples/retail-scenario.md)
- **🔧 관련 항목**: [6장: 배포 전 검증](../chapter-06-pre-deployment/capacity-planning.md)

## 소개

이 가이드에서는 Azure Developer CLI의 기본 제공 Bicep 및 Terraform 공급자를 사용하여 Azure 리소스를 프로비저닝하고 관리하는 방법을 다룹니다.

> 검토 기준: `azd 1.37.2` (2026년 11월). 별도로 명시하지 않는 한 Bicep, Terraform 및 스크립트 예제는 **설명용 코드 조각**, 이며 완전한 템플릿이 아닙니다. 참조된 매개 변수, 모듈, ID, 네트워킹 및 애플리케이션 코드를 제공하는 프로젝트에 병합하세요. 이번 검토에서는 Azure 프로비저닝을 실행하지 않았습니다.

## 학습 목표

이 가이드를 완료하면 다음을 수행합니다.
- 코드형 인프라 원칙과 Azure 리소스 프로비저닝 숙달
- Azure Developer CLI가 지원하는 여러 IaC 공급자 이해
- 일반적인 애플리케이션 아키텍처용 Bicep 템플릿 설계 및 구현
- 리소스 매개 변수, 변수 및 환경별 설정 구성
- 네트워킹과 보안을 포함한 고급 인프라 패턴 구현
- 리소스 수명 주기, 업데이트 및 종속성 해결 관리

## 학습 성과

완료 후 다음을 수행할 수 있습니다.
- Bicep 및 ARM 템플릿을 사용하여 Azure 인프라 설계 및 프로비저닝
- 적절한 리소스 종속성을 갖춘 복잡한 다중 서비스 아키텍처 구성
- 여러 환경과 구성을 위한 매개 변수화된 템플릿 구현
- 인프라 프로비저닝 문제 해결 및 배포 실패 복구
- 인프라 설계에 Azure Well-Architected Framework 원칙 적용
- 인프라 업데이트 관리 및 인프라 버전 관리 전략 구현

## 인프라 프로비저닝 개요

Azure Developer CLI는 여러 코드형 인프라 (IaC) 공급자를 지원합니다.
- **Bicep** (권장) - Azure의 도메인 전용 언어
- **ARM 템플릿** - Bicep은 ARM으로 컴파일되며, 원시 ARM JSON은 별도의 기본 제공 공급자가 아닙니다 `infra.provider`
- **Terraform** - 멀티 클라우드 인프라 도구
- **확장 공급자** - 별도로 설치한 공급자 확장과 해당 문서에 명시된 구성이 필요합니다. 임의의 공급자 문자열이 지원된다고 가정하지 마세요

## Azure 리소스 이해

### 리소스 계층 구조
```
Azure Account
└── Subscriptions
    └── Resource Groups
        └── Resources (App Service, Storage, Database, etc.)
```

### 애플리케이션에 일반적으로 사용되는 Azure 서비스
- <strong>컴퓨팅</strong>: App Service, Container Apps, Functions, Virtual Machines
- <strong>스토리지</strong>: Storage Account, Cosmos DB, SQL Database, PostgreSQL
- <strong>네트워킹</strong>: Virtual Network, Application Gateway, CDN
- <strong>보안</strong>: Key Vault, Application Insights, Log Analytics
- **AI/ML**: Azure AI Services, Azure OpenAI, Azure Machine Learning

## Bicep 인프라 템플릿

### 기본 Bicep 템플릿 구조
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

완전한 azd 프로젝트에서는 태그가 지정된 리소스 그룹을 만들고 해당 범위를 전달하는 구독 범위의 `infra/main.bicep` 에서 이 모듈을 호출하세요. 다음 항목을 일치시키세요. `environmentName`/`location` 위치: `main.parameters.json`. `azd-service-name: web` 태그는 리소스를 다음 항목과 연결합니다. `services.web`; 임의의 출력 이름만으로는 서비스 검색이 구성되지 않습니다.

### 고급 Bicep 패턴

#### 모듈식 인프라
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

#### 조건부 리소스 생성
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

## 🌐 azd에서 Terraform 사용

Bicep은 azd의 기본값이지만 azd는 다음도 지원합니다. **Terraform**—팀이 이미 이를 표준으로 사용하거나 멀티 클라우드 인프라를 관리하는 경우 유용합니다. azd 워크플로 (`azd up`, `azd provision`, `azd down`) 는 동일하며 인프라 언어와 폴더 구조만 달라집니다.

### azd가 Terraform을 사용하도록 설정

다음 섹션을 추가하세요. `infra` 대상: `azure.yaml` Terraform 공급자를 가리키도록 합니다.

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

### Terraform 폴더 구조

Terraform 공급자를 사용하면 `infra/` 폴더에서 Bicep 대신 다음을 사용합니다. `.tf` 파일

```
infra/
├── main.tf            # resource definitions
├── variables.tf       # input variables
├── outputs.tf         # outputs azd reads back (endpoints, names)
├── provider.tf        # azurerm/azurecaf providers + backend
└── main.tfvars.json   # values azd injects per environment
```

### 다음의 `main.tf` 코드 조각

이 코드는 리소스 그룹과 플랜만 만들며 배포 가능한 서비스는 만들지 않습니다. 입력 변수와 호환되는 `azurerm` 공급자, 웹앱 및 해당 서비스 태그/리소스 이름 매핑도 선언해야 합니다.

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

### azd가 Terraform 출력에 연결하는 방법

azd는 Terraform <strong>출력</strong> 을 환경 값으로 읽습니다. 이 코드 조각은 다음을 정의했다고 가정합니다. `azurerm_linux_web_app.web`; 서비스 검색에는 여전히 일치하는 리소스 이름 또는 다음 태그가 필요합니다. `azd-service-name` 태그:

```hcl
# infra/outputs.tf
output "AZURE_LOCATION" {
  value = var.location
}

output "SERVICE_WEB_ENDPOINT_URL" {
  value = "https://${azurerm_linux_web_app.web.default_hostname}"
}
```

> **중요:** azd는 다음을 사용합니다. `azd-env-name` 태그와 `AZURE_*` 출력으로 환경별 리소스를 추적합니다. 항상 리소스 그룹에 다음 태그를 지정해야 `"azd-env-name" = var.environment_name` 다음이 `azd down` 모든 항목을 찾아 제거할 수 있습니다.

### Terraform으로 배포

명령은 Bicep과 완전히 동일합니다.

```bash
azd auth login
azd env new dev
azd provision --preview   # azd runs 'terraform plan' under the hood
azd up                    # provision + deploy
azd down --force          # destroys the Terraform-managed resources
```

> **사전 요구 사항:** Terraform이 설치되어 있고 다음 경로에 있어야 합니다. `PATH`. azd는 Terraform <em>워크플로</em> 를 관리하지만 Terraform을 대신 설치하지는 않습니다. 상태는 기본적으로 로컬에 저장되며, 팀에서는 원격 백엔드 (예: Azure Storage 백엔드) 를 다음 위치에 구성하세요. `provider.tf`.

실행 가능한 완전한 Terraform 기반 시작 프로젝트를 찾으려면 [Awesome AZD 갤러리](https://azure.github.io/awesome-azd/) 에서 Terraform으로 필터링하거나 공식 [azd Terraform 문서](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

## 🧩 기타 인프라 도구

Pulumi는 azd 1.37.2의 기본 제공 프로비저닝 공급자가 아닙니다. 다음을 설정하는 것 `infra.provider: pulumi` 만으로는 작동하는 통합이 구성되지 않으며, `azd env new` 는 자동으로 다음을 만들거나/Pulumi 스택을 선택하지 않습니다. 다른 IaC 도구를 사용하는 경우 검증된 공급자 확장의 문서를 따르거나 자체 워크플로에서 해당 수명 주기를 명시적으로 관리하세요. 이 과정은 Pulumi 공급자를 제공하거나 검증하지 않습니다.

## 🎯 서비스 호스트 선택

다음의 `host` 필드는 `azure.yaml` 코드가 실행되는 위치를 결정합니다. azd는 여러 호스트를 지원하며, 올바른 호스트를 선택하는 것이 인프라 언어보다 중요합니다. 초보자를 위한 비교는 다음과 같습니다.

| `host` 값 | 적합한 용도 | 이유 |
|--------------|----------|-----|
| `appservice` | 기존 웹앱 및 API | 가장 단순한 PaaS이며 컨테이너가 필요 없음 |
| `staticwebapp` | 프런트엔드 SPA (React, Vue, Angular) | 글로벌 CDN과 무료 SSL, 기본 제공 API 지원 |
| `function` | 이벤트 기반 및 서버리스 워크로드 | 0으로 축소 가능, 실행당 과금 |
| `containerapp` | 컨테이너화된 마이크로서비스 | 서버리스 컨테이너, 0으로 축소 가능, 기본 제공 수신 기능 |
| `aks` | 복잡한 오케스트레이션 요구 사항 | 정말 필요할 때 Kubernetes를 완전히 제어 |
| `springapp` | 기존 Azure Spring Apps 배포 | 레거시 대상이며 서비스는 2028년 3월 31일에 종료되고 신규 고객에게 제공되지 않음 |

### AKS를 선택할 때

**Azure Kubernetes Service (`host: aks`)** 는 사용자 지정 컨트롤러, 서비스 메시, 복잡한 네트워킹, 세밀한 스케줄링 등 Kubernetes의 모든 기능을 제공합니다. 그만큼 노드 풀, 업그레이드 및 클러스터 네트워킹을 직접 관리해야 하는 운영 부담이 따릅니다.

```yaml
services:
  api:
    project: ./src/api
    language: js
    host: aks          # deploys to an existing AKS cluster
```

> **가능하면 더 단순하게 시작하세요.** 대부분의 마이크로서비스에서는 **Container Apps** 를 사용하면 클러스터를 관리하지 않고도 컨테이너, 자동 크기 조정 및 0으로 축소하는 기능을 이용할 수 있습니다. Kubernetes 고유 기능이 필요한 경우에만 AKS를 선택하세요.

### Azure Spring Apps를 사용할 때

**Azure Spring Apps (`host: springapp`)** 는 Spring Boot를 위해 특별히 제작된 관리형 런타임입니다. 서비스 검색, 구성 서버 및 블루-그린 배포를 처리하므로 Java 팀이 자체 인프라를 운영할 필요가 없습니다.

```yaml
services:
  catalog:
    project: ./src/catalog
    language: java
    host: springapp
```

> 새 초보자 프로젝트에 Azure Spring Apps를 선택하지 마세요. 신규 고객에게 제공되지 않으며 [2028년 3월 31일에 종료됩니다](https://learn.microsoft.com/azure/spring-apps/basic-standard/retirement-announcement). Container Apps와 같은 지원되는 대안을 우선 사용하고 기존 배포의 마이그레이션을 계획하세요.

## 🗃️ 데이터베이스 프로비저닝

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
**코드 조각의 사전 요구 사항:** 다음을 선언하고 `@secure() param databasePassword string` 제공된 강력한 값을 사용하세요. 공용 액세스를 선택하거나 <strong>또는</strong> 아래의 위임된 서브넷과/프라이빗 DNS를 통합하세요. 두 코드 조각은 자동으로 연결되지 않습니다.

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

다음 `0.0.0.0` 규칙은 자체 구독 외부의 Azure 서비스에서도 연결을 허용합니다. 이는 프라이빗 네트워킹이 아니므로 실제 워크로드에는 제한된 네트워크 설계를 사용하는 것이 좋습니다.

## 🔒 보안 및 비밀 관리

### Key Vault 통합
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

### 관리 ID 구성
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

시스템 할당 ID의 경우 다음을 `AZURE_CLIENT_ID` 해당 보안 주체 ID로 설정하지 마세요. 사용자 할당 ID에는 해당 **클라이언트 ID**, 를 사용하며 개체/보안 주체 ID는 사용하지 않습니다. Key Vault 참조에는 앱 ID의 자격 증명 모음 역할 할당과 네트워크 액세스도 필요합니다.

## 🌍 네트워킹 및 연결

### 가상 네트워크 구성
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

### SSL을 사용하는 Application Gateway
**배포 가능한 게이트웨이가 아닌 불완전한 아키텍처 코드 조각:** 전용 `gateway-subnet` 을 VNet에 추가하고 백엔드 풀, HTTP 설정, 수신기, 우선순위가 지정된 라우팅 규칙 및 TLS 인증서 (또는 승인된 Key Vault 참조)를 추가하세요. 포트 443을 여는 것만으로는 HTTPS가 구성되지 않습니다.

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

## 📊 모니터링 및 관찰 가능성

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

### 사용자 지정 메트릭 및 경고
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

## 🔧 환경별 구성

### 환경별 매개 변수 파일
아래 두 파일은 **서로 대체 가능한 매개 변수 파일 예제입니다**. azd는 환경 이름을 기준으로 다음을 `main.parameters.dev.json` 또는 `main.parameters.prod.json` 자동 선택하지 않습니다. 실제 `main.parameters.json` 을 환경 변수 치환과 함께 사용하고 (예: `${APP_SERVICE_SKU=B1}`), 모든 매개 변수를 Bicep에서 선언하고/사용하세요.

다음의 예제 내용 `infra/main.parameters.dev.json`:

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

다음의 예제 내용 `infra/main.parameters.prod.json`:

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

### 조건부 리소스 프로비저닝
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

## 🚀 고급 프로비저닝 패턴

### 다중 지역 배포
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

### 인프라 테스트
```bash
# Local compilation checks syntax/types; this does not provision infrastructure
az bicep build --file infra/main.bicep --stdout

# After deploying your own complete app, test an actual application route
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error "$WEB_URL"
```

인프라를 프로비저닝해도 애플리케이션 코드는 배포되지 않습니다. 애플리케이션 검사는 다음 작업 후에만 실행하고 `azd deploy`/`azd up`, 다음은 `/health` 앱에서 구현한 경우에만 사용하세요. ARM 배포 스크립트는 Azure 리소스를 생성하며 추가 ID, 지원되는 런타임 버전 및 권한이 필요합니다. 로컬 단위 테스트가 아닙니다.

## 🧪 인프라 미리 보기 및 검증 (신규)

### 배포 전 인프라 변경 사항 미리 보기

다음 `azd provision --preview` 기능을 사용하면 **인프라 프로비저닝을 시뮬레이션** 한 후 실제로 리소스를 배포할 수 있습니다. 취지는 다음과 비슷합니다. `terraform plan` 또는 `bicep what-if`. 이를 통해 **드라이런 보기** 로 Azure 환경에 적용될 변경 사항을 확인할 수 있습니다.

#### 🛠️ 기능
- **IaC 템플릿 분석** (Bicep 또는 Terraform)
- **리소스 변경 사항 미리 보기 표시**: 추가, 삭제, 업데이트
- **공급자가 제안한 인프라 변경 사항을 적용하지 않음** — 먼저 프로젝트 후크를 확인하세요. 스크립트에 부작용이 있을 수 있으며 미리 보기에도 Azure 권한이 필요합니다

#### 사용 사례
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Preview for specific environment
azd provision --preview -e production
```

이 명령은 다음 작업에 도움이 됩니다.
- **인프라 변경 사항 검증** 리소스를 확정하기 전에 수행
- **잘못된 구성 조기 발견** 개발 주기 초기에 수행
- **안전하게 협업** 팀 환경에서 수행
- **최소 권한 배포 보장** 예상치 못한 상황 방지

특히 다음 상황에서 유용합니다.
- 복잡한 다중 서비스 환경에서 작업할 때
- 프로덕션 인프라를 변경할 때
- PR 승인 전에 템플릿 수정을 검증할 때
- 새 팀원에게 인프라 패턴을 교육할 때

### 미리 보기 출력 예제
정확한 미리 보기 출력은 공급자와 프로젝트 구조에 따라 다르지만, 결과에는 적용 전에 제안된 변경 사항이 명확하게 표시되어야 합니다.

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

## 🔄 리소스 업데이트 및 마이그레이션

### 안전한 리소스 업데이트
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

### 데이터베이스 마이그레이션
**불완전한 배포 스크립트 패턴:** 필요한 경우 구성된 사용자 할당 ID, 지원되는 Azure CLI 런타임, 사용 가능한 마이그레이션 도구, 제공된 마이그레이션 디렉터리/구성 및 데이터베이스 연결이 필요합니다. 이 리소스를 템플릿에 붙여 넣는 것만으로는 실행할 수 없습니다.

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

## 🎯 모범 사례

### 1. 리소스 명명 규칙
```bicep
var naming = {
  resourceGroup: 'rg-${applicationName}-${environmentName}-${location}'
  appService: '${applicationName}-web-${resourceToken}'
  database: '${applicationName}-db-${resourceToken}'
  storage: 'st${resourceToken}' // lowercase alphanumeric, <=24 characters
  keyVault: 'kv-${resourceToken}' // <=24 characters
}
```

### 2. 태그 지정 전략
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

### 3. 매개 변수 검증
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

### 4. 출력 구성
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

## 다음 단계

- [배포 전 계획](../chapter-06-pre-deployment/capacity-planning.md) - 리소스 가용성 검증
- [일반적인 문제](../chapter-07-troubleshooting/common-issues.md) - 인프라 문제 해결
- [디버깅 가이드](../chapter-07-troubleshooting/debugging.md) - 프로비저닝 문제 디버깅
- [SKU 선택](../chapter-06-pre-deployment/sku-selection.md) - 적절한 서비스 계층 선택

## 추가 리소스

- [Azure Bicep 설명서](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Resource Manager 템플릿](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/)
- [Azure 아키텍처 센터](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

<strong>탐색</strong>
- **이전 강의**: [배포 가이드](deployment-guide.md)
- **다음 강의**: [용량 계획](../chapter-06-pre-deployment/capacity-planning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->