# AZD による Azure リソースのプロビジョニング

**章ナビゲーション:**
- **📚 コースのホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第4章 - Infrastructure as Code とデプロイ
- **⬅️ 前へ**: [デプロイガイド](deployment-guide.md)
- **➡️ 次の章**: [第5章: マルチエージェント AI ソリューション](../../examples/retail-scenario.md)
- **🔧 関連項目**: [第6章: デプロイ前の検証](../chapter-06-pre-deployment/capacity-planning.md)

## はじめに

このガイドでは、Azure Developer CLI に組み込まれた Bicep および Terraform プロバイダーを使用して、Azure リソースをプロビジョニングおよび管理する方法を説明します。

> レビュー日 `azd 1.37.2` (2026年11月)。特に記載がない限り、Bicep、Terraform、およびスクリプトの例は <strong>説明用の断片</strong>, であり、完全なテンプレートではありません。参照されているパラメーター、モジュール、ID、ネットワーク、およびアプリケーションコードを用意するプロジェクトに組み込んでください。このレビューでは Azure のプロビジョニングを実行していません。

## 学習目標

このガイドを修了すると、次のことができるようになります。
- Infrastructure as Code の原則と Azure リソースのプロビジョニングを習得する
- Azure Developer CLI がサポートする複数の IaC プロバイダーを理解する
- 一般的なアプリケーションアーキテクチャ向けの Bicep テンプレートを設計、実装する
- リソースパラメーター、変数、および環境固有の設定を構成する
- ネットワークやセキュリティなどの高度なインフラストラクチャパターンを実装する
- リソースのライフサイクル、更新、および依存関係の解決を管理する

## 学習成果

修了後、次のことができるようになります。
- Bicep および ARM テンプレートを使用して Azure インフラストラクチャを設計、プロビジョニングする
- 適切なリソース依存関係を備えた複雑なマルチサービスアーキテクチャを構成する
- 複数の環境や構成に対応するパラメーター化されたテンプレートを実装する
- インフラストラクチャのプロビジョニングに関する問題をトラブルシューティングし、デプロイの失敗を解決する
- インフラストラクチャ設計に Azure Well-Architected Framework の原則を適用する
- インフラストラクチャの更新を管理し、インフラストラクチャのバージョン管理戦略を実装する

## インフラストラクチャのプロビジョニングの概要

Azure Developer CLI は、複数の Infrastructure as Code (IaC) プロバイダーをサポートしています。
- **Bicep** (推奨) - Azure のドメイン固有言語
- **ARM テンプレート** - Bicep は ARM にコンパイルされます。生の ARM JSON は別個の組み込みプロバイダーではありません `infra.provider`
- **Terraform** - マルチクラウド対応のインフラストラクチャツール
- <strong>拡張機能プロバイダー</strong> - 別途インストールするプロバイダー拡張機能と、そのドキュメントに記載された構成が必要です。任意のプロバイダー文字列がサポートされていると想定しないでください

## Azure リソースを理解する

### リソース階層
```
Azure Account
└── Subscriptions
    └── Resource Groups
        └── Resources (App Service, Storage, Database, etc.)
```

### アプリケーションでよく使われる Azure サービス
- <strong>コンピューティング</strong>: App Service、Container Apps、Functions、Virtual Machines
- <strong>ストレージ</strong>: Storage Account、Cosmos DB、SQL Database、PostgreSQL
- <strong>ネットワーク</strong>: Virtual Network、Application Gateway、CDN
- <strong>セキュリティ</strong>: Key Vault、Application Insights、Log Analytics
- **AI//ML**: Azure AI Services、Azure OpenAI、Azure Machine Learning

## Bicep インフラストラクチャテンプレート

### 基本的な Bicep テンプレートの構造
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

完全な azd プロジェクトでは、このモジュールをサブスクリプションスコープの `infra/main.bicep` から呼び出して、タグ付きのリソースグループを作成し、そのスコープを渡します。 `environmentName`/`location` 内の `main.parameters.json`と一致させてください。 `azd-service-name: web` タグはリソースを `services.web`に関連付けます。出力名を任意に指定しただけでは、サービス検出は構成されません。

### 高度な Bicep パターン

#### モジュール化されたインフラストラクチャ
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

#### 条件付きのリソース作成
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

## 🌐 azd で Terraform を使用する

Bicep は azd の既定ですが、azd は **Terraform**—もサポートしています。チームですでに Terraform を標準としている場合や、マルチクラウドのインフラストラクチャを管理している場合に便利です。azd のワークフローは (`azd up`, `azd provision`, `azd down`) 同じで、変わるのはインフラストラクチャ言語とフォルダー構成だけです。

### Terraform を使うよう azd に指定する

次の `infra` セクションを `azure.yaml` に追加して、Terraform プロバイダーを指定します。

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

### Terraform のフォルダー構成

Terraform プロバイダーを使用する場合、 `infra/` フォルダーでは Bicep ではなく `.tf` ファイルを使用します。

```
infra/
├── main.tf            # resource definitions
├── variables.tf       # input variables
├── outputs.tf         # outputs azd reads back (endpoints, names)
├── provider.tf        # azurerm/azurecaf providers + backend
└── main.tfvars.json   # values azd injects per environment
```

### 次の `main.tf` 断片

が作成するのはリソースグループとプランだけで、デプロイ可能なサービスは作成しません。入力変数、互換性のある `azurerm` プロバイダー、Web アプリ、およびサービスのタグ/リソース名のマッピングも宣言する必要があります。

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

### azd が Terraform の出力と連携する方法

azd は Terraform の <strong>出力</strong> を環境値として読み込みます。この断片では、 `azurerm_linux_web_app.web`が定義済みであることを前提としています。サービス検出には、引き続き一致するリソース名または `azd-service-name` タグが必要です。

```hcl
# infra/outputs.tf
output "AZURE_LOCATION" {
  value = var.location
}

output "SERVICE_WEB_ENDPOINT_URL" {
  value = "https://${azurerm_linux_web_app.web.default_hostname}"
}
```

> **重要:** azd は `azd-env-name` タグと `AZURE_*` 出力を使って環境ごとにリソースを追跡します。リソースグループには必ず `"azd-env-name" = var.environment_name` をタグ付けして、 `azd down` がすべてを検索して削除できるようにしてください。

### Terraform でデプロイする

コマンドは Bicep の場合とまったく同じです。

```bash
azd auth login
azd env new dev
azd provision --preview   # azd runs 'terraform plan' under the hood
azd up                    # provision + deploy
azd down --force          # destroys the Terraform-managed resources
```

> **前提条件:** Terraform をインストールし、 `PATH`に追加しておく必要があります。azd は Terraform の <em>ワークフロー</em> を管理しますが、Terraform 自体はインストールしません。状態管理について、azd は既定でローカル状態を使用します。チームで利用する場合は、リモートバックエンドを構成してください。 (たとえば Azure Storage バックエンド) の `provider.tf`.

完全に動作する Terraform ベースのスターターを探すには、 [Awesome AZD ギャラリー](https://azure.github.io/awesome-azd/) で Terraform に絞り込むか、公式の [azd Terraform ドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

## 🧩 その他のインフラストラクチャツール

Pulumi は azd 1.37.2 に組み込まれたプロビジョニングプロバイダーではありません。 `infra.provider: pulumi` を設定しただけでは、正常に機能する統合が実現するわけではありません。また、 `azd env new` が自動的に作成したり、/Pulumi スタックを選択したりすることもありません。別の IaC ツールを使う場合は、検証済みのプロバイダー拡張機能のドキュメントに従うか、独自のワークフローでそのライフサイクルを明示的に管理してください。このコースでは Pulumi プロバイダーの提供や検証は行っていません。

## 🎯 サービスのホスティング先を選ぶ

の `host` フィールドで `azure.yaml` コードの実行先を決定します。azd は複数のホスティング先をサポートしています。適切な選択は、インフラストラクチャ言語よりも重要です。初心者向けに比較してみましょう。

| `host` 値 | 最適な用途 | 理由 |
|--------------|----------|-----|
| `appservice` | 従来型の Web アプリと API | 最もシンプルな PaaS。コンテナーは不要 |
| `staticwebapp` | フロントエンドの SPA (React、Vue、Angular) | グローバル CDN と無料の SSL、API サポートを内蔵 |
| `function` | イベント駆動型およびサーバーレスのワークロード | ゼロまでスケールし、実行ごとに課金 |
| `containerapp` | コンテナー化されたマイクロサービス | サーバーレスコンテナー、ゼロまでのスケーリング、組み込みのイングレス |
| `aks` | 複雑なオーケストレーションが必要な場合 | 本当に必要な場合に、Kubernetes を完全に制御可能 |
| `springapp` | 既存の Azure Spring Apps デプロイ | レガシーなターゲット。サービスは2028年3月31日に終了し、新規顧客への提供は終了しています |

### AKS を選ぶべき場合

**Azure Kubernetes Service (`host: aks`)** では、カスタムコントローラー、サービスメッシュ、複雑なネットワーク、きめ細かなスケジューリングなど、Kubernetes の機能を最大限に活用できます。ただし、その代わりに運用負荷が増え、ノードプール、アップグレード、クラスターのネットワークを管理する必要があります。

```yaml
services:
  api:
    project: ./src/api
    language: js
    host: aks          # deploys to an existing AKS cluster
```

> **可能なら、まずはシンプルな方法から.** ほとんどのマイクロサービスでは、 **Container Apps** を使うと、クラスターを管理せずにコンテナー、自動スケーリング、ゼロまでのスケーリングを利用できます。Kubernetes 固有の機能が必要な場合に限り、AKS を選んでください。

### Azure Spring Apps を使うべき場合

**Azure Spring Apps (`host: springapp`)** は、Spring Boot 専用に構築されたマネージドランタイムです。サービス検出、構成サーバー、ブルーグリーンデプロイを処理するため、Java チームが独自のインフラストラクチャを運用する必要はありません。

```yaml
services:
  catalog:
    project: ./src/catalog
    language: java
    host: springapp
```

> 新しい初心者向けプロジェクトでは Azure Spring Apps を選ばないでください。新規顧客への提供は終了しており、 [2028年3月31日にサービスが終了します](https://learn.microsoft.com/azure/spring-apps/basic-standard/retirement-announcement)。Container Apps などのサポート対象の代替サービスを優先し、既存のデプロイについては移行を計画してください。

## 🗃️ データベースのプロビジョニング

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
**断片を使用するための前提条件:** を宣言し、 `@secure() param databasePassword string` 強固な値を設定してください。パブリックアクセスを選ぶ **か、** 委任されたサブネットを統合して/以下でプライベート DNS を設定してください。この2つのスニペットは自動的には接続されません。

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

この `0.0.0.0` ルールでは、自分のサブスクリプション以外の Azure サービスからも接続できます。これはプライベートネットワークではありません。実際のワークロードでは、アクセスを制限したネットワーク設計を優先してください。

## 🔒 セキュリティとシークレット管理

### Key Vault の統合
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

### マネージド ID の構成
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

システム割り当て ID の場合、 `AZURE_CLIENT_ID` にそのプリンシパル ID を設定しないでください。ユーザー割り当て ID では、 **クライアント ID**, を使用します。オブジェクト/プリンシパル ID ではありません。また、Key Vault の参照には、アプリの ID に対する Key Vault ロールの割り当てとネットワークアクセスも必要です。

## 🌍 ネットワークと接続

### 仮想ネットワークの構成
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

### SSL 対応 Application Gateway
**デプロイ可能なゲートウェイではなく、不完全なアーキテクチャの断片:** 専用の `gateway-subnet` を VNet に追加し、さらにバックエンドプール、HTTP 設定、リスナー、優先順位付きのルーティング規則、および TLS 証明書を追加してください。 (または承認済みの Key Vault 参照を設定します)。ポート 443 を開くだけでは HTTPS は構成されません。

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

## 📊 監視と可観測性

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

### カスタムメトリックとアラート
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

## 🔧 環境固有の構成

### 環境別のパラメーターファイル
以下の2つのファイルは **パラメーターファイルの別々の例**. です。azd は環境名に応じて `main.parameters.dev.json` や `main.parameters.prod.json` を自動的に選択しません。環境による置換を含めた実際の `main.parameters.json` を使用し、 (たとえば `${APP_SERVICE_SKU=B1}`)を宣言して/Bicep で各パラメーターを使用してください。

の内容例 `infra/main.parameters.dev.json`:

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

の内容例 `infra/main.parameters.prod.json`:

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

### 条件付きのリソースプロビジョニング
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

## 🚀 高度なプロビジョニングパターン

### マルチリージョンデプロイ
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

### インフラストラクチャのテスト
```bash
# Local compilation checks syntax/types; this does not provision infrastructure
az bicep build --file infra/main.bicep --stdout

# After deploying your own complete app, test an actual application route
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error "$WEB_URL"
```

インフラストラクチャのプロビジョニングでは、アプリケーションコードはデプロイされません。アプリケーションのチェックは、 `azd deploy`/`azd up`の後にのみ実行し、アプリが実装している場合に限って `/health` を使用してください。ARM デプロイスクリプトは Azure リソースを作成するため、追加の ID、サポート対象のランタイムバージョン、およびアクセス許可が必要です。ローカルの単体テストではありません。

## 🧪 インフラストラクチャのプレビューと検証 (新規)

### デプロイ前にインフラストラクチャの変更をプレビューする

この `azd provision --preview` 機能を使うと、リソースを実際にデプロイする前に、 <strong>インフラストラクチャのプロビジョニングをシミュレート</strong> できます。考え方は `terraform plan` や `bicep what-if`と似ており、Azure 環境にどのような変更が加えられるかを <strong>ドライランで確認</strong> できます。

#### 🛠️ 機能
- **IaC テンプレートを分析する** (Bicep または Terraform)
- <strong>リソースの変更をプレビュー表示する</strong>: 追加、削除、更新
- <strong>プロバイダーが提案するインフラストラクチャの変更は適用されません</strong> — プロジェクトのフックを先に確認してください。スクリプトには副作用がある可能性があり、プレビューにも Azure のアクセス許可が必要です

#### ユースケース
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Preview for specific environment
azd provision --preview -e production
```

このコマンドを使うと、次のことができます。
- <strong>インフラストラクチャの変更を検証する</strong> リソースをコミットする前に
- <strong>構成ミスを早期に発見する</strong> 開発サイクルの早い段階で
- <strong>安全に共同作業する</strong> チーム環境で
- <strong>最小権限のデプロイを徹底する</strong> 予期しない問題を防いで

次のような場合に特に役立ちます。
- 複雑なマルチサービス環境で作業する場合
- 本番インフラストラクチャを変更する場合
- PR 承認前にテンプレートの変更を検証する場合
- 新しいチームメンバーにインフラストラクチャのパターンを教える場合

### プレビュー出力の例
プレビューの正確な出力はプロバイダーやプロジェクト構成によって異なりますが、結果には適用前の変更案が明確に示されます。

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

## �🔄 リソースの更新と移行

### 安全なリソース更新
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

### データベースの移行
**不完全なデプロイスクリプトのパターン:** を使用するには、必要に応じて構成済みのユーザー割り当て ID、サポート対象の Azure CLI ランタイム、利用可能な移行ツール、指定された移行ディレクトリ、/構成、およびデータベース接続が必要です。このリソースをテンプレートに貼り付けるだけでは実行できません。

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

## 🎯 ベストプラクティス

### 1. リソースの命名規則
```bicep
var naming = {
  resourceGroup: 'rg-${applicationName}-${environmentName}-${location}'
  appService: '${applicationName}-web-${resourceToken}'
  database: '${applicationName}-db-${resourceToken}'
  storage: 'st${resourceToken}' // lowercase alphanumeric, <=24 characters
  keyVault: 'kv-${resourceToken}' // <=24 characters
}
```

### 2. タグ付け戦略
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

### 3. パラメーターの検証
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

### 4. 出力の整理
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

## 次のステップ

- [デプロイ前の計画](../chapter-06-pre-deployment/capacity-planning.md) - リソースの利用可能性を確認する
- [よくある問題](../chapter-07-troubleshooting/common-issues.md) - インフラストラクチャの問題をトラブルシューティングする
- [デバッグガイド](../chapter-07-troubleshooting/debugging.md) - プロビジョニングの問題をデバッグする
- [SKU の選択](../chapter-06-pre-deployment/sku-selection.md) - 適切なサービス ティアを選択する

## 追加リソース

- [Azure Bicep のドキュメント](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/)
- [Azure Resource Manager テンプレート](https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/)
- [Azure アーキテクチャ センター](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [デプロイガイド](deployment-guide.md)
- <strong>次のレッスン</strong>: [容量計画](../chapter-06-pre-deployment/capacity-planning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->