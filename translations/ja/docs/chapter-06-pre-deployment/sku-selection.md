# SKU選択ガイド - 適切な Azure サービス階層の選び方

**章のナビゲーション:**
- **📚 コースホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第6章 - デプロイ前の検証と計画
- **⬅️ 前へ**: [容量計画](capacity-planning.md)
- **➡️ 次へ**: [事前チェック](preflight-checks.md)
- **🚀 次の章**: [第7章：トラブルシューティング](../chapter-07-troubleshooting/common-issues.md)

## はじめに

この包括的なガイドでは、最適な Azure サービス SKU の選択方法を説明します (Stock Keeping Units（在庫管理単位）) さまざまな環境、ワークロード、要件に対応するためのガイドです。パフォーマンスのニーズ、コスト、スケーラビリティ要件を分析し、Azure Developer CLI のデプロイに最適なサービス階層を選択する方法を学びます。

## 学習目標

このガイドを修了すると、次のことができるようになります。
- Azure SKU の概念、価格モデル、機能の違いを理解する
- 開発、ステージング、本番環境に応じた SKU 選択戦略を習得する
- ワークロード要件を分析し、適切なサービス階層に対応付ける
- 適切な SKU 選択によるコスト最適化戦略を実践する
- SKU の選択に関するパフォーマンステストと検証の手法を適用する
- SKU の推奨と監視を自動化するように構成する

## 学習成果

修了後、次のことができるようになります。
- ワークロード要件と制約に基づいて適切な Azure サービス SKU を選択する
- 適切な階層を選択して、費用対効果の高いマルチ環境アーキテクチャを設計する
- SKU の選択についてパフォーマンスのベンチマークと検証を実施する
- SKU の推奨とコスト最適化を行う自動化ツールを作成する
- 要件の変化に応じた SKU の移行とスケーリング戦略を計画する
- サービス階層の選択に Azure Well-Architected Framework の原則を適用する

## 目次

- [SKU を理解する](#understanding-skus)
- [環境に基づく選択](#environment-based-selection)
- [サービス別ガイドライン](#service-specific-guidelines)
- [コスト最適化戦略](#cost-optimization-strategies)
- [パフォーマンスに関する考慮事項](#performance-considerations)
- [クイックリファレンス表](#quick-reference-tables)
- [検証ツール](#validation-tools)

---

## SKU を理解する

> **例の範囲:** 以下の YAML SKU マップとパフォーマンス構成は設計上のメモであり、 `azure.yaml` スキーマや負荷テストツールの構成ではありません。Bicep ブロックは代替案です。/それらを組み合わせる場合は、各フラグメントのパラメーターと親リソースを宣言し、一意のシンボル名を使用して、モジュールを実際に動作するプロジェクトに組み込んでください。料金、制限、リージョンでの/SKU の提供状況は、デプロイ前にサブスクリプションで確認する必要があります。

### SKU とは？

SKU（Stock Keeping Units） (Stock Keeping Units（在庫管理単位）は) Azure リソースのさまざまなサービス階層とパフォーマンスレベルを表します。各 SKU には、次のような違いがあります。

- <strong>パフォーマンス特性</strong> (CPU、メモリ、スループット)
- <strong>利用可能な機能</strong> (スケーリングのオプション、SLA レベル)
- <strong>価格モデル</strong> (従量課金、予約容量)
- <strong>リージョンでの提供状況</strong> (すべてのリージョンですべての SKU が利用できるわけではありません)

### SKU 選択の主な要因

1. <strong>ワークロード要件</strong>
   - 予想されるトラフィック/負荷パターン
   - パフォーマンス要件 (CPU、メモリ、I/O)
   - ストレージのニーズとアクセスパターン

2. <strong>環境の種類</strong>
   - 開発/本番環境とテスト環境の違い
   - 可用性要件
   - セキュリティとコンプライアンスのニーズ

3. <strong>予算の制約</strong>
   - 初期費用と運用コスト
   - 予約容量による割引
   - 自動スケーリングがコストに与える影響

4. <strong>成長予測</strong>
   - スケーラビリティ要件
   - 将来的に必要となる機能
   - 移行の複雑さ

---

## 環境に基づく選択

### 開発環境

<strong>優先事項</strong>: コスト最適化、基本機能、簡単なプロビジョニング/プロビジョニング解除

#### 推奨 SKU
```yaml
# Development environment configuration
environment: development
skus:
  app_service: "F1"          # Free tier
  sql_database: "Basic"       # Basic tier, 5 DTU
  storage: "Standard_LRS"     # Locally redundant
  cosmos_db: "Standard"      # Free tier is an account opt-in, not a SKU
  key_vault: "Standard"      # Standard pricing tier
  application_insights: "workspace-based" # Consumption billing; no Free SKU
```

#### 特性
- **App Service**: F1 (Free) または B1 (Basic) 簡単なテスト向け
- <strong>データベース</strong>: リソースを最小限に抑えた Basic 階層
- <strong>ストレージ</strong>: ローカル冗長のみの Standard
- <strong>コンピューティング</strong>: 共有リソースでも問題ありません
- <strong>ネットワーク</strong>: 基本的な構成

### ステージング/テスト環境

<strong>優先事項</strong>: 本番環境に近い構成、コストのバランス、パフォーマンステストの実施能力

#### 推奨 SKU
```yaml
# Staging environment configuration
environment: staging
skus:
  app_service: "S1"          # Standard tier
  sql_database: "S2"         # Standard tier, 50 DTU
  storage: "Standard_GRS"    # Geo-redundant
  cosmos_db: "Standard"      # 400 RU/s provisioned
  container_apps: "Consumption" # Pay-per-use
```

#### 特性
- <strong>パフォーマンス</strong>: 本番環境の容量の70～80%
- <strong>機能</strong>: 本番環境の機能の大半を有効化
- <strong>冗長性</strong>: 一部の地理的冗長性
- <strong>スケーリング</strong>: テスト向けの限定的な自動スケーリング
- <strong>監視</strong>: 完全な監視スタック

### 本番環境

<strong>優先事項</strong>: パフォーマンス、可用性、セキュリティ、コンプライアンス、スケーラビリティ

#### 推奨 SKU
```yaml
# Production environment configuration
environment: production
skus:
  app_service: "P1V3"        # Premium v3 tier
  sql_database: "P2"         # Premium tier, 250 DTU
  storage: "Standard_GRS"    # Geo-redundant; Premium_GRS is not a storage SKU
  cosmos_db: "Provisioned"   # Dedicated throughput
  container_apps: "Dedicated" # Dedicated environment
  key_vault: "Premium"       # Premium with HSM
```

#### 特性
- <strong>高可用性</strong>: 99.9% 以上の SLA 要件
- <strong>パフォーマンス</strong>: 専用リソース、高スループット
- <strong>セキュリティ</strong>: プレミアム セキュリティ機能
- <strong>スケーリング</strong>: 完全な自動スケーリング機能
- <strong>監視</strong>: 包括的なオブザーバビリティ

---

## サービス別ガイドライン

### Azure App Service

#### SKU 選択マトリックス

| ユースケース | 推奨 SKU | 根拠 |
|----------|----------------|-----------|
| 開発/テスト | F1 (Free) または B1 (Basic) | 費用対効果が高く、テストに十分 |
| 小規模な本番アプリ | S1 (Standard) | カスタム ドメイン、SSL、自動スケーリング |
| 中規模な本番アプリ | P1V3 (Premium V3) | パフォーマンスと機能が向上 |
| 高トラフィックのアプリ | P2V3 または P3V3 | 専用リソース、高いパフォーマンス |
| ミッションクリティカルなアプリ | I1V2 (Isolated V2) | ネットワーク分離、専用ハードウェア |

#### 構成例

<strong>開発</strong>
```bicep
resource appServicePlan 'Microsoft.Web/serverfarms@2022-03-01' = {
  name: 'asp-${environmentName}-dev'
  location: location
  sku: {
    name: 'F1'
    tier: 'Free'
    capacity: 1
  }
  properties: {
    reserved: false
  }
}
```

<strong>本番環境</strong>
```bicep
resource appServicePlan 'Microsoft.Web/serverfarms@2022-03-01' = {
  name: 'asp-${environmentName}-prod'
  location: location
  sku: {
    name: 'P1V3'
    tier: 'PremiumV3'
    capacity: 3
  }
  properties: {
    reserved: false
  }
}
```

### Azure SQL Database

#### SKU 選択フレームワーク

1. **DTU ベース (Database Transaction Units（データベース トランザクション ユニット）)**
   - **Basic**: 5 DTU - 開発/テスト
   - **Standard**: S0～S12 (10～3000 DTU) - 汎用
   - **Premium**: P1～P15 (125～4000 DTU) - パフォーマンスが重要な用途

2. **vCore ベース** (本番環境に推奨)
   - <strong>汎用</strong>: コンピューティングとストレージのバランス
   - **Business Critical**: 低レイテンシ、高 IOPS
   - **Hyperscale**: 高い拡張性を備えたストレージ。現在のサイズ制限とリージョンでの対応状況を確認してください

#### 構成例

```bicep
// Development
resource sqlDatabase 'Microsoft.Sql/servers/databases@2022-05-01-preview' = {
  name: 'db-${environmentName}-dev'
  parent: sqlServer
  location: location
  sku: {
    name: 'Basic'
    tier: 'Basic'
    capacity: 5
  }
  properties: {
    maxSizeBytes: 2147483648 // 2GB
  }
}

// Production
resource sqlDatabase 'Microsoft.Sql/servers/databases@2022-05-01-preview' = {
  name: 'db-${environmentName}-prod'
  parent: sqlServer
  location: location
  sku: {
    name: 'GP_Gen5'
    tier: 'GeneralPurpose'
    family: 'Gen5'
    capacity: 4
  }
  properties: {
    maxSizeBytes: 536870912000 // 500GB
  }
}
```

### Azure Container Apps

#### 環境の種類

1. <strong>従量課金</strong>
   - 使用量に応じた料金
   - 開発や変動のあるワークロードに適しています
   - 共有インフラストラクチャ

2. **専用 (ワークロード プロファイル)**
   - 専用コンピューティング リソース
   - 予測可能なパフォーマンス
   - 本番ワークロードにより適しています

#### 構成例

**開発 (従量課金)**
```bicep
resource containerAppEnvironment 'Microsoft.App/managedEnvironments@2022-10-01' = {
  name: 'cae-${environmentName}-dev'
  location: location
  properties: {
    zoneRedundant: false
  }
}

resource containerApp 'Microsoft.App/containerApps@2022-10-01' = {
  name: 'ca-${environmentName}-dev'
  location: location
  properties: {
    managedEnvironmentId: containerAppEnvironment.id
    configuration: {
      ingress: {
        external: true
        targetPort: 80 // nginx listens on 80 by default
      }
    }
    template: {
      containers: [{
        name: 'main'
        image: 'nginx:latest'
        resources: {
          cpu: json('0.25')
          memory: '0.5Gi'
        }
      }]
      scale: {
        minReplicas: 0
        maxReplicas: 1
      }
    }
  }
}
```

**本番環境 (専用)**
```bicep
resource containerAppEnvironment 'Microsoft.App/managedEnvironments@2024-03-01' = {
  name: 'cae-${environmentName}-prod'
  location: location
  properties: {
    zoneRedundant: true
    workloadProfiles: [{
      name: 'production-profile'
      workloadProfileType: 'D4'
      minimumCount: 3
      maximumCount: 10
    }]
  }
}
```

ゾーン冗長性には、対応リージョンのインフラストラクチャと適切な VNet/サブネット構成も必要ですが、ここでは省略しています。この例では専用ノードを3つ使用します。ゾーン間に分散するには、アプリのレプリカを少なくとも2つ構成し、ゾーン障害に備えて両方のレプリカとノードのサイズを適切に設定してください。詳しくは、 [Container Apps の信頼性に関するガイダンス](https://learn.microsoft.com/azure/reliability/reliability-azure-container-apps)を参照してください。このプロファイルでアプリを実行するには、その `workloadProfileName: 'production-profile'`を設定します。プロファイルを作成しただけでは、アプリはそのプロファイルに移動しません。

### Azure Cosmos DB

#### スループット モデル

1. **手動プロビジョニング スループット**
   - 予測可能なパフォーマンス
   - 予約容量による割引
   - 安定したワークロードに最適

2. **自動スケーリングによるプロビジョニング スループット**
   - 使用量に基づく自動スケーリング
   - 使用した分だけ支払う (最低使用量あり)
   - 変動のあるワークロードに適しています

3. <strong>サーバーレス</strong>
   - リクエストごとの従量課金
   - プロビジョニングされたスループットなし
   - 開発や断続的なワークロードに最適

#### SKU の例

```bicep
// Development - Serverless
resource cosmosAccount 'Microsoft.DocumentDB/databaseAccounts@2023-04-15' = {
  name: 'cosmos-${environmentName}-dev'
  location: location
  properties: {
    databaseAccountOfferType: 'Standard'
    locations: [{
      locationName: location
    }]
    capabilities: [{
      name: 'EnableServerless'
    }]
  }
}

// Production - Provisioned with Autoscale
resource cosmosAccount 'Microsoft.DocumentDB/databaseAccounts@2023-04-15' = {
  name: 'cosmos-${environmentName}-prod'
  location: location
  properties: {
    databaseAccountOfferType: 'Standard'
    locations: [
      {
        locationName: location
        failoverPriority: 0
      }
      {
        locationName: secondaryLocation
        failoverPriority: 1
      }
    ]
    enableAutomaticFailover: true
    enableMultipleWriteLocations: false
  }
}

resource cosmosDatabase 'Microsoft.DocumentDB/databaseAccounts/sqlDatabases@2023-04-15' = {
  name: 'main'
  parent: cosmosAccount
  properties: {
    resource: {
      id: 'main'
    }
    options: {
      autoscaleSettings: {
        maxThroughput: 4000
      }
    }
  }
}
```

### Azure Storage Account

#### ストレージ アカウントの種類

1. **Standard_LRS** - 開発、重要度の低いデータ
2. **Standard_GRS** - 本番環境、地理的冗長性が必要
3. **Premium_LRS** - 高パフォーマンスのアプリケーション
4. **Premium_ZRS** - ゾーン冗長性による高可用性

#### パフォーマンス階層

- **Standard**: 汎用、費用対効果が高い
- **Premium**: 高パフォーマンス、低レイテンシが求められるシナリオ

```bicep
// Development
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: 'sa${uniqueString(resourceGroup().id)}dev'
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
    minimumTlsVersion: 'TLS1_2'
  }
}

// Production
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: 'sa${uniqueString(resourceGroup().id)}prod'
  location: location
  sku: {
    name: 'Standard_GRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
    minimumTlsVersion: 'TLS1_2'
    networkAcls: {
      defaultAction: 'Deny'
      virtualNetworkRules: []
      ipRules: []
    }
  }
}
```

---

## コスト最適化戦略

### 1. 予約容量

リソースを1～3年間予約すると、大幅な割引を受けられます。

```bash
# With the reservation extension available, inspect the subscription catalog
az reservations catalog show \
  --subscription-id "$AZURE_SUBSCRIPTION_ID" \
  --reserved-resource-type SqlDatabases
```

予約プランと対象リソースの種類は異なります。すべてのサービスで/SKU が予約の対象になると想定せず、カタログと購入条件を確認してください。

### 2. 適正なサイズへの調整

小さい SKU から始め、実際の使用状況に応じてスケールアップします。

```yaml
# Progressive scaling approach
development:
  app_service: "F1"    # Free tier
testing:
  app_service: "B1"    # Basic tier  
staging:
  app_service: "S1"    # Standard tier
production:
  app_service: "P1V3"  # Premium tier
```

### 3. 自動スケーリングの構成

インテリジェントなスケーリングを実装してコストを最適化します。

```bicep
resource autoScaleSettings 'Microsoft.Insights/autoscalesettings@2022-10-01' = {
  name: 'autoscale-${appServicePlan.name}'
  location: location
  properties: {
    profiles: [{
      name: 'default'
      capacity: {
        minimum: '1'
        maximum: '10'
        default: '2'
      }
      rules: [
        {
          metricTrigger: {
            statistic: 'Average'
            metricName: 'CpuPercentage'
            metricResourceUri: appServicePlan.id
            operator: 'GreaterThan'
            threshold: 70
            timeAggregation: 'Average'
            timeGrain: 'PT1M'
            timeWindow: 'PT5M'
          }
          scaleAction: {
            direction: 'Increase'
            type: 'ChangeCount'
            value: '1'
            cooldown: 'PT5M'
          }
        }
        {
          metricTrigger: {
            statistic: 'Average'
            metricName: 'CpuPercentage'
            metricResourceUri: appServicePlan.id
            operator: 'LessThan'
            threshold: 30
            timeAggregation: 'Average'
            timeGrain: 'PT1M'
            timeWindow: 'PT5M'
          }
          scaleAction: {
            direction: 'Decrease'
            type: 'ChangeCount'
            value: '1'
            cooldown: 'PT5M'
          }
        }
      ]
    }]
    enabled: true
    targetResourceUri: appServicePlan.id
  }
}
```

### 4. スケジュールに基づくスケーリング

営業時間外にスケールダウンします。

```json
{
  "profiles": [
    {
      "name": "business-hours",
      "capacity": {
        "minimum": "2",
        "maximum": "10", 
        "default": "3"
      },
      "recurrence": {
        "frequency": "Week",
        "schedule": {
          "timeZone": "Pacific Standard Time",
          "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
          "hours": [8],
          "minutes": [0]
        }
      }
    },
    {
      "name": "off-hours",
      "capacity": {
        "minimum": "1",
        "maximum": "2",
        "default": "1"
      },
      "recurrence": {
        "frequency": "Week", 
        "schedule": {
          "timeZone": "Pacific Standard Time",
          "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
          "hours": [18],
          "minutes": [0]
        }
      }
    }
  ]
}
```

---

## パフォーマンスに関する考慮事項

### パフォーマンスのベースライン要件

SKU を選択する前に、明確なパフォーマンス要件を定義します。

```yaml
performance_requirements:
  response_time:
    p95: "< 500ms"
    p99: "< 1000ms"
  throughput:
    requests_per_second: 1000
    concurrent_users: 500
  availability:
    uptime: "99.9%"
    rpo: "15 minutes"
    rto: "30 minutes"
```

### 負荷テスト

さまざまな SKU をテストして、パフォーマンスを検証します。

```bash
# Azure Load Testing service (requires an existing load-testing resource,
# the load extension, and a valid config plus referenced test script)
az load test create \
  --load-test-resource "$LOAD_TEST_RESOURCE" \
  --resource-group "$RESOURCE_GROUP" \
  --test-id "sku-performance-test" \
  --load-test-config-file load-test-config.yaml
```

### 監視と最適化

包括的な監視を設定します。

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: 'ai-${environmentName}'
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
    IngestionMode: 'LogAnalytics'
  }
}

resource logAnalyticsWorkspace 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: 'law-${environmentName}'
  location: location
  properties: {
    sku: {
      name: 'PerGB2018'
    }
    retentionInDays: 30
  }
}
```

---

## クイックリファレンス表

### App Service SKU クイックリファレンス

| SKU | 階層 | vCPU | RAM | ストレージ | 価格帯 | ユースケース |
|-----|------|------|-----|---------|-------------|----------|
| F1 | Free | 共有 | 1GB | 1GB | 無料 | 開発 |
| B1 | Basic | 1 | 1.75GB | 10GB | $ | 小規模アプリ |
| S1 | Standard | 1 | 1.75GB | 50GB | $$ | 本番環境 |
| P1V3 | Premium V3 | 2 | 8GB | 250GB | $$$ | 高パフォーマンス |
| I1V2 | Isolated V2 | 2 | 8GB | 1TB | $$$$ | エンタープライズ |

### SQL Database SKU クイックリファレンス

| SKU | 階層 | DTU/vCore | ストレージ | 価格帯 | ユースケース |
|-----|------|-----------|---------|-------------|----------|
| Basic | Basic | 5 DTU | 2GB | $ | 開発 |
| S2 | Standard | 50 DTU | 250GB | $$ | 小規模な本番環境 |
| P2 | Premium | 250 DTU | 1TB | $$$ | 高パフォーマンス |
| GP_Gen5_4 | 汎用 | 4 vCore | 4TB | $$$ | バランス型 |
| BC_Gen5_8 | Business Critical | 8 vCore | 4TB | $$$$ | ミッションクリティカル |

### Container Apps SKU クイックリファレンス

| モデル | 料金体系 | CPU/メモリ | ユースケース |
|-------|---------|------------|----------|
| 従量課金 | 使用量に応じた料金 | 対応する CPU と/メモリの組み合わせは環境/プロファイルによって異なります | 開発または本番環境、変動する負荷 |
| 専用 D4 | 専用ノードの課金 | ノードあたり 4 vCPU、16GiB | 継続的な負荷/分離のニーズ |
| 専用 D8 | 専用ノードの課金 | ノードあたり 8 vCPU、32GiB | より高い継続的な負荷 |

---

## 検証ツール

### SKU 提供状況チェッカー

```bash
#!/bin/bash
# Check SKU availability in target region

check_sku_availability() {
    local region=$1
    local resource_type=$2
    local sku=$3
    
    echo "Checking $sku availability for $resource_type in $region..."
    
    case $resource_type in
        "app-service")
            az appservice list-locations --sku $sku --output table
            ;;
        "sql-database")
            az sql db list-editions --location $region --output table
            ;;
        "storage")
            # Name availability is not SKU availability.
            az storage sku list --query "[?name=='$sku'].{name:name,locations:locations,restrictions:restrictions}" --output json
            ;;
        *)
            echo "Resource type not supported"
            ;;
    esac
}

# Usage
check_sku_availability "eastus" "app-service" "P1V3"
```

### コスト見積もりスクリプト

**疑似コードのみ:** `Get-ResourceCost` 以下は、現在のリージョン別/契約料金と使用量の想定に基づいて実装する必要がある、プロジェクト固有の関数です。PowerShell コマンドレットでも Azure コマンドレットでもありません。

```powershell
# PowerShell script for cost estimation
function Get-AzureCostEstimate {
    param(
        [string]$SubscriptionId,
        [string]$ResourceGroup,
        [hashtable]$Resources
    )
    
    $totalCost = 0
    
    foreach ($resource in $Resources.GetEnumerator()) {
        $resourceType = $resource.Key
        $sku = $resource.Value
        
        # Use Azure Pricing API or calculator
        $cost = Get-ResourceCost -Type $resourceType -SKU $sku
        $totalCost += $cost
        
        Write-Host "$resourceType ($sku): $cost/month"
    }
    
    Write-Host "Total estimated cost: $totalCost/month"
}

# Usage
$resources = @{
    "AppService" = "P1V3"
    "SqlDatabase" = "GP_Gen5_4"
    "StorageAccount" = "Standard_GRS"
}

Get-AzureCostEstimate -ResourceGroup "rg-myapp-prod" -Resources $resources
```

### パフォーマンスの検証

以下の YAML は要件の概要であり、 <strong>では</strong> ありません。上記の負荷テスト コマンドを実行する前に、選択したツールの実際の構成に変換してください。

```yaml
# Load test configuration for SKU validation
test_configuration:
  duration: "10m"
  users:
    spawn_rate: 10
    max_users: 100
  
  scenarios:
    - name: "sku_performance_test"
      requests:
        - url: "https://myapp.azurewebsites.net/api/health"
          method: "GET"
          expect:
            - status_code: 200
            - response_time_ms: 500
        
        - url: "https://myapp.azurewebsites.net/api/data"
          method: "POST"
          expect:
            - status_code: 201
            - response_time_ms: 1000

  thresholds:
    http_req_duration:
      - "p(95)<500"  # 95% of requests under 500ms
      - "p(99)<1000" # 99% of requests under 1s
    http_req_failed:
      - "rate<0.1"   # Less than 10% failure rate
```

---

## ベスト プラクティスのまとめ

### 推奨事項

1. <strong>小さく始めてスケールアップする</strong> 実際の使用状況に応じて
2. **環境ごとに異なる SKU を使用する**
3. <strong>パフォーマンスとコストを継続的に監視する</strong>
4. <strong>本番ワークロードには予約容量を活用する</strong>
5. <strong>適切な場合は自動スケーリングを実装する</strong>
6. <strong>現実的なワークロードでパフォーマンスをテストする</strong>
7. **成長を見込んで計画しつつ、過剰なプロビジョニングは避ける**
8. <strong>可能な場合は開発に無料枠を利用する</strong>

### 避けるべきこと

1. **開発に本番 SKU を使用しない**
2. **リージョンごとの SKU 提供状況を無視しない**
3. <strong>データ転送コストを忘れない</strong>
4. <strong>根拠なく過剰にプロビジョニングしない</strong>
5. <strong>依存関係の影響を無視しない</strong>
6. <strong>自動スケーリングの上限を高く設定しすぎない</strong>
7. <strong>コンプライアンス要件を忘れない</strong>
8. <strong>価格だけを基準に判断しない</strong>

---

<strong>ヒント</strong>: Azure Cost Management と Advisor を活用すると、実際の使用パターンに基づいて SKU 選択を最適化するための、個別の推奨事項を取得できます。

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [容量計画](capacity-planning.md)
- <strong>次のレッスン</strong>: [事前チェック](preflight-checks.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->