# AZD を使った本番 AI ワークロードのベストプラクティス

**章のナビゲーション:**
- **📚 コースホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第8章 - 本番環境とエンタープライズのパターン
- **⬅️ 前の章**: [第7章：トラブルシューティング](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 関連項目**: [AI ワークショップラボ](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 コース修了**: [初心者向け AZD](../../README.md)

## 概要

このガイドでは、Azure Developer CLI を使用した本番 AI の設計パターンを説明します (AZD)。これは設計リファレンスであり、デプロイ可能なアプリケーションでも本番環境の認定でもありません。

**例の適用範囲:** 明示的に完全と記載されていない限り、Bicep の断片は、それを含むテンプレートのパラメーターと参照リソースを前提としています。ホストイメージ/プラン、ID、ロール割り当て、DNS、出力、その他の必要な統合は省略されています。YAML のサービスパスとフック/テストスクリプトは、次の場所に作成するファイルの例です： <strong>ご自身のアプリケーション</strong>; これらはこのコースでは提供されません。動作する AZD サンプルを基盤として使用し、インフラストラクチャ全体をコンパイルして、本番環境への導入前に分離された環境でテストしてください。

## 対象となる主な課題

本番環境での一般的な懸念には、複数サービスのデプロイ、ID とシークレットの管理、スケーリング、コスト管理、監視が含まれます。ここでは、これらの発生頻度に関する測定結果を示すものではありません。

## 本番 AI のアーキテクチャパターン

### パターン1：マイクロサービス AI アーキテクチャ

<strong>使用する場面</strong>: 複数の機能を持つ複雑な AI アプリケーション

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

**AZD による実装**:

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

### パターン2：イベント駆動型 AI 処理

<strong>使用する場面</strong>: バッチ処理、ドキュメント分析、非同期ワークフロー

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

これは名前空間の断片を作成するものであり、ハブ、キュー、サブスクリプション、Function トリガーは作成しません。実行可能な Function には、ホスティングプラン、ランタイム/ストレージ構成、アタッチされた ID、RBAC、ネットワークアクセスも必要です。Key Vault 参照にはシークレットを読み取る権限が必要です。エンドポイント URL 自体は資格情報ではありません。

## AI エージェントの正常性を考える

従来の Web アプリが故障した場合、ページが読み込まれない、API がエラーを返す、デプロイが失敗するといった症状はよく知られています。AI を搭載したアプリケーションでも同じ問題が起こりますが、明らかなエラーメッセージを出さずに、より微妙な形で不適切に動作することもあります。

このセクションでは、AI ワークロードの監視に関する考え方を身につけ、何かがおかしいと感じたときにどこを調べればよいかを理解します。

### エージェントの正常性と従来のアプリの正常性の違い

従来のアプリでも、正確性に関する微妙な問題が発生することはあります。AI エージェントでは、通常の可用性と正確性の懸念に加え、応答品質の非決定性も考慮する必要があります。エージェントの正常性を2つの層に分けて考えましょう。

| 層 | 監視対象 | 確認場所 |
|-------|--------------|---------------|
| <strong>インフラストラクチャの正常性</strong> | サービスは稼働しているか？リソースはプロビジョニングされているか？エンドポイントに到達できるか？ | `azd monitor`、Azure Portal のリソース正常性、コンテナー/アプリのログ |
| <strong>動作の正常性</strong> | エージェントは正確に応答しているか？応答はタイムリーか？モデルは正しく呼び出されているか？ | Application Insights のトレース、モデル呼び出しの待機時間メトリック、応答品質ログ |

インフラストラクチャの正常性は、どの azd アプリでも同じように確認する馴染みのあるものです。動作の正常性は、AI ワークロードによって新たに加わる層です。

### AI アプリが期待どおりに動作しないときの確認場所

AI アプリケーションが期待する結果を出していない場合は、次のチェックリストを参考にしてください。

1. **基本から確認する.** アプリは稼働しているか？依存先に到達できるか？次を確認し、 `azd monitor` リソースの正常性も他のアプリと同様に確認します。
2. **モデルへの接続を確認する.** アプリケーションは AI モデルを正常に呼び出せていますか？モデル呼び出しの失敗やタイムアウトは AI アプリの問題で最も一般的な原因であり、アプリケーションログに記録されます。
3. **入力とグラウンディングを安全に調査する.** 誤った回答は、検索、指示、モデルの限界、ツールの実行が原因で生じることがあります。アクセス制御と機密情報のマスキングを施した診断データを使用し、本番環境でプロンプト/応答の無差別なログ記録を有効にしないでください。
4. **応答の待機時間を確認する.** AI モデルの呼び出しは、一般的な API 呼び出しよりも低速です。アプリの動作が遅く感じられる場合は、モデルの応答時間が増加していないか確認してください。スロットリング、容量制限、リージョンレベルの混雑を示している可能性があります。
5. **コストの兆候に注意する.** トークン使用量や API 呼び出しの予期せぬ急増は、ループ、プロンプトの設定ミス、過剰な再試行を示している可能性があります。

オブザーバビリティツールをすぐに習得する必要はありません。重要なのは、AI アプリケーションには監視すべき動作の層がもう1つあり、azd の組み込み監視機能 (`azd monitor`) が両方の層を調査するための出発点になるということです。

---

## セキュリティのベストプラクティス

### 1. ゼロトラストセキュリティモデル

<strong>実装戦略</strong>:
- 認証なしのサービス間通信を禁止する
- すべての API 呼び出しでマネージド ID を使用する
- プライベートエンドポイントによるネットワーク分離
- 最小特権のアクセス制御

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

### 2. 安全なシークレット管理

**Key Vault 統合パターン**:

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

ランタイム ID に次のロールを割り当てます： `Key Vault Secrets User` 適切なスコープで割り当て、ID をホストにアタッチしてください。 `enableRbacAuthorization` だけではアクセス権は付与されません。OpenAI のマネージド ID 認証には次の使用を推奨します： `disableLocalAuth: true`。オプションのキーシークレットは、意図的にキーを有効にしたアカウントでのみ意味があり、プロビジョニングを行うプリンシパルにもシークレットの書き込み権限が必要です。

### 3. ネットワークセキュリティ

<strong>プライベートエンドポイントの構成</strong>:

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

プライベートエンドポイントには、プライベート DNS ゾーングループ/VNet リンク、アプリケーションの VNet 統合も必要です。パブリックアクセスは自動的にはブロックされません。プライベート接続とデプロイアクセスを検証した後、AI アカウントのパブリックネットワークアクセスを明示的に無効にしてください。

## パフォーマンスとスケーリング

### 1. 自動スケーリング戦略

**Container Apps の自動スケーリング**:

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

### 2. キャッシュ戦略

**AI 応答用の Redis キャッシュ**:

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

Azure Cache for Redis の Basic/Standard/Premium は、 [提供終了に向けた移行](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)の対象です。新しい設計では、この旧式のリソースを新しい本番システムにコピーするのではなく、Azure Managed Redis と、そのドキュメントに記載された SKU、ID、TLS 構成を使用してください。接続文字列の行は機能しないプレースホルダーであり、資格情報ではありません。キャッシュキーは、認可、モデル/指示、検索のバージョンで分割し、有効期限を設定してください。クエリのみをキーとする共有キャッシュでは、別のユーザーのデータが露出する可能性があります。

### 3. 負荷分散とトラフィック管理

**WAF を使用した Application Gateway**:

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

これはゲートウェイリソースの一部です。実際のデプロイには、ゲートウェイサブネット/IP 構成、フロントエンド IP とポート、TLS リスナー/証明書、バックエンド HTTP 設定/プローブ、ルーティングルールと優先順位、およびレビュー済みの WAF ポリシーも必要です。TLS ホスト名/SNI、認証は Container App バックエンドと一致している必要があります。

## 💰 コスト最適化

### 1. リソースの適正サイズ化

<strong>環境固有の構成</strong>:

これらの名前は <strong>カスタムテンプレート入力の例</strong>, であり、自動的に適用される AZD 設定ではありません。まずそれぞれを次に対応付けてください： `infra/main.parameters.json`/Bicep とホストの構成。たとえば、RAG サンプルでは次を使用します： `AZURE_SEARCH_SERVICE_SKU` および `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`。以下の汎用名は使用しません。実際のリソースでは、Container Apps のメモリに次のようなサポートされている単位を指定してください： `1Gi` インフラストラクチャの変更は次を使用して適用します： `azd up` または `azd provision`; `azd deploy` だけでは Bicep の変更は適用されません。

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

### 2. コスト監視と予算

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

例の受信者を置き換え、スコープ/権限を確認してください。予算アラートは遅延のある課金データを使用し、支出の上限を強制するものではありません。

### 3. トークン使用量の最適化

**OpenAI のコスト管理**:

これは UI プレビュー用の文字数に基づく簡易的な推定にすぎず、 <strong>モデルのトークン制限を検証するものではありません</strong> 。本番コードでは、デプロイされたモデルに適したトークナイザーを使用し、システム指示、ツールスキーマ、履歴、出力予算を考慮する必要があります。大きすぎるユーザーメッセージは、黙って切り詰めるのではなく拒否してください。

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

## 監視とオブザーバビリティ

### 1. 包括的な Application Insights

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

### 2. AI 固有の監視

**AI メトリック用カスタムダッシュボード**:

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

この JSON はアプリケーション側で定義する構想例であり、インポート可能な Azure portal ダッシュボードのスキーマではありません。トークン/コストのクエリには、アプリがその名前どおりのカスタムメトリックを出力する必要があります。これらは AZD によって作成されません。依存関係フィルターは、実際のモデルエンドポイント/スパン名に合わせて調整してください。

### 3. 正常性チェックと稼働時間の監視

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

## ディザスターリカバリーと高可用性

直前のテストは、既存の App Service `webApp` と Application Insights リソースを前提としています。標準可用性テストは課金対象で、到達可能なエンドポイントが必要です。プライベート専用アプリには適切なプライベート監視設計が必要です。URL ping テストは非推奨です。次を使用してください： [標準可用性テスト](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. マルチリージョンデプロイ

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

環境変数によってリソースの場所が選択されるわけではありません。IaC でリージョンごとに別個のホストをプロビジョニングし、各サービスを次のいずれかでバインドする必要があります： `resourceName` または `azd-service-name` タグ。Traffic Manager の例は **独立した App Service トポロジ** (`primaryAppService`/`secondaryAppService`)であり、Container Apps の宣言に対するルーティングではありません。Container Apps には、適切に構成された外部エンドポイント/フロントドア、TLS/カスタムドメインルーティング、正常性プローブが必要です。

### 2. データのバックアップと復旧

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

コンテナーだけでは何もバックアップされません。次を構成してください： <strong>ワークロード固有のサポート対象ポリシーとバックアップインスタンス</strong>, ソース権限、保持設定、復元テスト。次を参照してください： [Azure Backup のサポートマトリックス](https://learn.microsoft.com/azure/backup/backup-support-matrix)。ホスト型 Azure OpenAI モデルデプロイ用の汎用 Azure Backup ポリシーはありません。インフラストラクチャ/モデルデプロイの定義をソース管理下に置き、アップロードされたドキュメント、アプリケーションデータ、ファインチューニングの成果物は、各バックエンドサービスがサポートするバックアップ/エクスポート機能を使って保護してください。RPO/RTO を明示的に定義し、テストしてください。

## DevOps と CI/CD 統合

### 1. GitHub Actions ワークフロー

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

これはワークフローの <strong>テスト専用部分</strong> であり、次のものを作成済みであることを前提としています： `requirements.txt`, `tests/`、および2つの安全性確認スクリプト。認証済み OIDC によるプロビジョニング/デプロイのジョブを次から追加してください： [CI/CD パイプライン構成](#cicd-pipeline-configuration)。次を使用し、 `needs: test`信頼されたプッシュ/手動トリガー、および保護された GitHub 環境を設定してください。信頼されていないプルリクエストのコードをクラウド資格情報を使ってデプロイしないでください。新規ランナーではローカル AZD 環境が選択されていません。環境/サブスクリプション/場所の入力を指定し、次を使用してください： `azd auth login`。次だけでは不十分です： `azure/login`.

### 2. インフラストラクチャの検証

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

期待される結果：必要な型がすべて存在し、指定されたモデルデプロイがプロビジョニングされている場合に限り、終了コードがゼロになり、完了メッセージが表示されます。これはインベントリ/プロビジョニング状態を確認するものであり、 <strong>確認対象ではありません</strong> リソースの正常性、正確なトポロジ、RBAC、ネットワーク到達性、モデルの動作は。期待される型をアーキテクチャに合わせて調整し、別途、認証済みのアプリケーション準備状態テストを実施してください。

## 本番環境への準備状況チェックリスト

### セキュリティ ✅
- [ ] すべてのサービスがマネージド ID を使用している
- [ ] シークレットが Key Vault に保存されている
- [ ] プライベートエンドポイントが構成されている
- [ ] ネットワークセキュリティグループが実装されている
- [ ] 最小特権に基づく RBAC が設定されている
- [ ] パブリックエンドポイントで WAF が有効になっている

### パフォーマンス ✅
- [ ] 自動スケーリングが構成されている
- [ ] キャッシュが実装されている
- [ ] 負荷分散が設定されている
- [ ] 静的コンテンツ用の CDN が設定されている
- [ ] データベース接続プールが設定されている
- [ ] トークン使用量が最適化されている

### 監視 ✅
- [ ] Application Insights が構成されている
- [ ] カスタムメトリックが定義されている
- [ ] アラートルールが設定されている
- [ ] ダッシュボードが作成されている
- [ ] 正常性チェックが実装されている
- [ ] ログ保持ポリシーが設定されている

### 信頼性 ✅
- [ ] マルチリージョンデプロイが行われている
- [ ] バックアップと復旧の計画がある
- [ ] サーキットブレーカーが実装されている
- [ ] 再試行ポリシーが構成されている
- [ ] 段階的な機能縮退が実装されている
- [ ] 正常性チェック用エンドポイントがある

### コスト管理 ✅
- [ ] 予算アラートが構成されている
- [ ] リソースが適正サイズ化されている
- [ ] 開発/テストの割引が適用されている
- [ ] 予約インスタンスが購入されている
- [ ] コスト監視ダッシュボードがある
- [ ] 定期的にコストをレビューしている

### コンプライアンス ✅
- [ ] データ保存場所の要件を満たしている
- [ ] 監査ログが有効になっている
- [ ] コンプライアンスポリシーが適用されている
- [ ] セキュリティベースラインが実装されている
- [ ] 定期的にセキュリティ評価を行っている
- [ ] インシデント対応計画がある

## パフォーマンスベンチマーク

### 本番環境の目標例

これらは合意形成と負荷テストの対象となる SLO の例であり、実測ベンチマークや保証ではありません。応答の待機時間はモデル/出力の長さに依存します。月間のトークン支出は、トークン数だけでなく、トラフィックと価格にも依存します。

| メトリック | 目標 | 監視 |
|--------|--------|------------|
| <strong>応答時間</strong> | < 2秒 | Application Insights |
| <strong>可用性</strong> | 99.9% | 稼働時間の監視 |
| <strong>エラー率</strong> | < 0.1% | アプリケーションログ |
| <strong>モデルの支出</strong> | < $500/月 (予算例) | コスト管理 |
| <strong>同時ユーザー数</strong> | 1000+ | 負荷テスト |
| <strong>復旧時間</strong> | < 1時間 | 災害復旧テスト |

### 負荷テスト

以下は負荷テストスクリプトのインターフェースの概略です <strong>実装する必要があります</strong>; このリポジトリには含まれていません `scripts/load_test.py`リクエストペイロード、認証、代表的なワークロード、パーセンタイルレイテンシ/エラーアサーション、および支出上限を、実行前に選択した負荷テストツールで定義してください：

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 コミュニティのベストプラクティス

Microsoft Foundry Discordコミュニティからのフィードバックに基づく：

### コミュニティからの主なおすすめ：

1. **小さく始め、段階的に拡大する**: 基本的なSKUから始め、実際の使用状況に応じてスケールアップする
2. <strong>すべてを監視する</strong>: 初日から包括的な監視を設定する
3. <strong>セキュリティを自動化する</strong>: 一貫したセキュリティを実現するため、Infrastructure as Codeを使用する
4. <strong>徹底的にテストする</strong>: パイプラインにAI固有のテストを含める
5. <strong>コストを計画する</strong>: トークン使用量を監視し、早い段階で予算アラートを設定する

### 避けるべきよくある落とし穴：

- ❌ コードにAPIキーをハードコーディングする
- ❌ 適切な監視を設定しない
- ❌ コスト最適化を無視する
- ❌ 障害シナリオをテストしない
- ❌ ヘルスチェックなしでデプロイする

## AZD AI CLIのコマンドと拡張機能

AZDには、AI向けの本番ワークフローを効率化するAI固有のコマンドと拡張機能が次々と追加されています。これらのツールは、AIワークロードのローカル開発と本番デプロイの間をつなぎます。

> **Foundry GAの更新 (2026-11-09):** この `microsoft.foundry` バンドルは **1.0 / 一般提供** となりました（ [2026年11月5日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)）。このワークフローでは **`azd >= 1.37.0`** を使用してください。それ以前の `azd 1.37.2`、agents beta.23、および evaluations beta.2 のレビューは、現在のバンドルバージョンではなく、移行履歴として以下に残しています。これはドキュメント/のソースレビューであり、ライブデプロイの検証でも、すべてのオプション拡張機能、API、またはプレビュー機能がGAであるという主張でもありません。

### AI向けAZD拡張機能

AZDは拡張機能システムを使用して、AI固有の機能を追加します。次のコマンドで拡張機能をインストール、管理できます：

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

**利用可能なAI拡張機能:**

| 拡張機能 | 目的 | 状態 |
|-----------|---------|--------|
| `microsoft.foundry` | 以下の7つのコア拡張機能をインストールするメタパッケージ。独自のコマンドグループはありません | GAバンドル1.0 |
| `azure.ai.agents` | `azd ai agent`：エージェントのセットアップ、ローカル実行、運用 | 同梱。個別にバージョン管理 |
| `azure.ai.connections` | `azd ai connection`：プロジェクト接続 | 同梱。個別にバージョン管理 |
| `azure.ai.inspector` | `azd ai inspector`：ローカルのAgent Inspector UI | 同梱。個別にバージョン管理 |
| `azure.ai.projects` | `azd ai project`：プロジェクトのリソースとモデルのデプロイ | 同梱。個別にバージョン管理 |
| `azure.ai.routines` | `azd ai routine`：スケジュールとトリガー | 同梱。個別にバージョン管理 |
| `azure.ai.skills` | `azd ai skill`：再利用可能な行動ガイドライン | 同梱。個別にバージョン管理 |
| `azure.ai.toolboxes` | `azd ai toolbox`：バージョン管理されたツールコレクション | 同梱。個別にバージョン管理 |
| `azure.ai.evaluations` | 評価データセット、評価器、評価グループ、実行 | 別途インストール/リリース |
| `azure.ai.dataset` | データセットの登録とバージョン管理 | 別途インストール/リリース |
| `azure.ai.finetune` | Foundryモデルのファインチューニング | 別途インストール/リリース |
| `azure.ai.models` | Foundryカスタムモデル | 別途インストール/リリース |

個別に `azure.ai.agents` インストールする方法も引き続きサポートされ、依存関係もインストールされます。バンドルは、このコースのGAワークフローにおける既定の選択肢です。バンドルのGAは、構成要素のオプション機能すべてのリリース状態を一律に保証するものではありません。 [拡張機能のパッケージ化と検証](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) を参照し、使用前にインストール済みコマンドのヘルプを確認してください。

> まずコアCLIを次の方法でアップグレードします： `azd update` または適切な [インストール/更新方法](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)。次に `azd ext upgrade microsoft.foundry`を実行します。別途インストールした評価機能は、必要に応じて `azd ext upgrade azure.ai.evaluations`で更新してください。コアには `azd upgrade` コマンドがありません。本番自動化では、個別にバージョン管理された拡張機能を記録して確認してください。アップグレードしても古い構成が自動的に移行されるわけではありません。

### 最近のリリース変更と修正

| リリース | このコースでの変更点 |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | 7つの拡張機能バンドルを既定とし、エージェントの/デプロイ設定は `azure.yaml`に保持します。Agent Inspectorでローカルテストし、リモートのFoundryビルド用にコードをアップロードします。評価機能は別途インストールし、CIランナーにも必要な拡張機能を再インストールします。 |
| `azd 1.37.0` | 安定版のデプロイプレビューAPIを追加し、拡張機能の編集によって無関係な `azure.yaml` 設定が書き換えられる問題を修正。 |
| `azd 1.37.1` | 拡張機能間でCtrl+Cが伝播するよう修正し、キャンセルによる/タイムアウトと一般的な失敗を区別。 |
| `azd 1.37.2` | プロビジョニングの検証を改善：重大な警告は、既定で <strong>いいえ</strong>, となり、無人実行時には確認なしで失敗します。また、キャンセル時にはプロビジョニング後のフックをスキップします。Deployment Stacksのdenyリストで、alpha機能が有効な場合に環境値が解決されない問題も修正。 |
| Agents `beta.22` | 評価機能を `azd ai eval`に移行し、最適化をGA v1 APIに変更。複数形の `toolboxes`を必須にし、マネージドハーネス、音声、長時間実行のプレビューオプトインを分離。環境固有のモデル選択とツールボックス認証を修正。 |
| Agents `beta.23` | を公開。A2A 0.3の回答出力、無効なprompt-agentパス、 `init --harness`インフラストラクチャ層間のモジュール、アクティブ化タイムアウトの診断、および保持される開発者RBAC警告を修正。/（修正） |
| Evaluations `beta.2` | 評価構成でcamelCaseを必須とし、静的な/シミュレーション会話の作成と明示的なローカルファイルソースを追加。データセットのID、/バージョン処理、品質ゲートの件数、失敗した実行の診断を修正。 |

エージェントのアクティブ化タイムアウトは、デプロイ失敗を <strong>証明するものでは</strong> ありません。再試行する前に、試行したバージョンとその状態を確認してください。プロビジョニングが成功しても開発者RBAC警告が残る場合があります。その開発者として呼び出す前に、不足しているアクセス権を解決してください。

上記のベータ版の行は、以前の修正と移行上の境界を示すものであり、新しいプロジェクトをそれらのバージョンに固定する要件ではありません。

ソース： [Foundry GAの発表](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZDリリース](https://github.com/Azure/azure-dev/releases), [agents beta.23リリース](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22の移行](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)、および [evaluations beta.2リリース](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**バンドルに含まれる `skills` と `connections` 拡張機能とは何ですか？?**

これらはコアバンドルとともにインストールされますが、目的はそれぞれ異なります：

- **`azure.ai.skills`** — <strong>スキル</strong> は、エージェント向けの再利用可能な行動ガイドラインをまとめたものです。レビュー済みの指示をコピーするのではなく、エージェント間で共有できます。スキル自体がツールを実装したり、データへのアクセスを許可したりすることはありません。ツールの実行にはツールボックスとアプリケーションコードを使用してください。
- **`azure.ai.connections`** — <strong>接続</strong> とは、エージェントが必要とする外部リソースへの、Foundryプロジェクトからの管理されたリンクです。データソース（ (Azure AI Searchなど)）、ツールエンドポイント、または別のサービスが該当します。接続を使うと、 <em>どこに</em> 、 <em>どのように</em> エージェントがデータにアクセスするかを一元管理できるため、認証情報やエンドポイントがコード内に散在せず、統制された場所に保管されます。

最初のエージェントをデプロイするために、バンドル内のすべての機能を設定する必要はありません。エージェント間で行動ガイドラインを共有する場合はスキルを、外部リソースを共有する場合は接続を利用してください。

### を使ったエージェントプロジェクトの初期化 `azd ai agent init`

この `azd ai agent init` コマンドはMicrosoft Foundryエージェントプロジェクトのひな形を作成します。Python 3.13以降と最新のuvを使って実行可能なコードデプロイを行う例については、 [GA版ホスト型エージェントのチュートリアル](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)を参照してください。以下のコマンドは、代わりに <strong>独自の</strong> 現行の `azure.yaml` プロジェクトテンプレートを採用する方法を示します。ここで名前を挙げているローカルテンプレートは、このコースには含まれていません：

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**主なフラグ:**

| フラグ | 説明 |
|------|-------------|
| `-t, --template` | へのパス、またはサポート対象のGitHub URI `azure.yaml` プロジェクトドキュメント |
| `-p, --project-id` | azd環境に設定する既存のMicrosoft FoundryプロジェクトID |
| `-s, --src` | 生成するエージェントのソースディレクトリ、またはプロジェクトを採用する際の対象ディレクトリ |
| `--deploy-mode code` | ローカルコンテナーをビルドする代わりに、リモートのFoundryビルド用にソースをアップロードする |
| `--model-deployment` | 初期化時に、名前を指定した既存のモデルデプロイを再利用する |
| `--kind` | を初期化する。 `hosted`, `prompt`またはプレビュー版の `prompt-voice` エージェント |
| `--harness` | のためのオプションの実行ハーネス `--kind prompt`。プレビューのオプトインが必要 |
| `-e, --environment` | 使用するazd環境 |

`--manifest`/`-m` は、非推奨の別名であり、 `--template`/`-t`に置き換えられます。フラグ名を変更しても、古いマニフェストが現行のプロジェクトドキュメントに変換されるわけではありません。 `--host containerapp` は、現行のagent-initフラグではありません。通常のContainer Appsアプリケーションには、 `azd init --template` を使用し、 `host: containerapp`.

を宣言するテンプレートを指定してください。 `azure.ai.project` サービスがちょうど1つある既存のプロジェクトでは、 `azd ai agent add support-agent --file ./agents/support-agent.yaml` はプロビジョニングやデプロイを行わずに、直接のエージェント定義を追加または更新します。ランタイムコマンドは、レガシー形式の暗黙的な `agent.yaml`/AgentManifestや、ネストされたサービス `config:` 定義を受け付けません。これらは現行の `azure.ai.agent` サービスに移行してください。initが `cd` 次の手順を表示した場合は、 `azd up`の前に実行してください。initはシェルのディレクトリを変更しません。

<strong>本番環境向けのヒント</strong>: を使用して `--project-id` 既存のFoundryプロジェクトに直接接続し、エージェントコードとクラウドリソースを最初から連携させましょう。

#### オプションのプレビュー機能

マネージドハーネス、音声、長時間実行の呼び出しは、それぞれ既定で無効になっています。必要な機能に対応するスイッチだけを、 **シェル/またはCIプロセスの環境**, で設定します。 `azd env set`:

| 機能 | プロセス環境変数 |
|---------|------------------------------|
| マネージドハーネス (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| 音声 (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| 長時間実行の呼び出し | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

たとえば、関連するコマンドを実行する前に、Bashでは `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` 、 `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` PowerShellでは [を使用します。1つのスイッチで他の機能が有効になることはありません。すべてのプレビュー用スイッチと制限については、](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) リリース済みagents README

### を参照してください。

バンドルの `azure.ai.agents` 拡張機能は、ローカルテストとデプロイ済みエージェントの運用をサポートします。品質を測定するには、 `azure.ai.evaluations` を別途インストールしてください：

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

**ライフサイクルの概要:**

| 段階 | コマンド | 本番環境での用途 |
|-------|---------|----------------|
| ローカルテスト | `azd ai agent run`を実行し、その後 `azd ai agent invoke --local "Test prompt"` | デプロイ前にリクエストとレスポンスを確認します。Azureモデルの呼び出しには引き続き料金が発生します |
| デプロイ | `azd deploy` | コードモードでは、アップロードしたソースをFoundry上でリモートビルドします |
| テスト | `azd ai agent invoke` | リリース前に応答を検証し、レイテンシを測定します |
| 診断 | `azd ai agent doctor`, `azd ai agent monitor --follow` | セットアップと/アクセス許可を確認し、エージェントログをストリーミングします |
| 検査 | `azd ai agent endpoint show` | エンドポイント認証/構成を確認し、重大な変更を早期に検出します |
| 測定 | `azd ai eval init`, `generate`, `run start` | 再現可能な評価を定義、デプロイ、実行します |
| 改善 | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 互換性のある評価を再利用してエージェントを最適化します |
| 復旧 | `azd ai agent code download` | 監査や/ロールバック |
| のために、デプロイ済みの正確なソースを取得します | `azd ai agent delete --force` | エージェントとそのバージョンを適切に削除します |

> を実行して `azd ai agent --help` インストール済みのバージョンで利用できるコマンドを確認します。バンドルはGAですが、個別に制御されるプレビュー機能は引き続きオプトインが必要です。クリーンアップの前に、エージェントの削除とプロジェクトの削除を区別してください。 `azd down` は新規作成したプロジェクトのリソースグループを削除しますが、再利用したプロジェクトのリソースはそのまま残します。 [クリーンアップのガイダンス](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` はホスト型、プロンプト型、音声エージェントをサポートしますが、エンドポイントの更新はホスト型のみです。ワークフローエージェントはサポート対象外です。コードのダウンロードと上記のホスト型エージェントの廃止例は、すべての種類のエージェントに適用できる一般的な操作ではありません。

#### 評価の移行と品質チェック

agents **1.0.0-beta.22 (2026-10-23)**, のリリース以降、レガシーの `azd ai agent eval` コマンドは、以前の評価ワークフローに代わって移行ガイダンスを提供します。以前の `eval generate --dataset ...` 例をコピーしないでください。評価機能は現在、 **`azd ai eval`**.

初期化済みのエージェントプロジェクトでは、次を使用して認証します `azd auth login`選択した環境を確認し/Foundry プロジェクト `azure.ai.evaluations`をインストールします。モデルベースのスコアリングにはジャッジモデルのデプロイが必要です。生成や会話シミュレーションでは、それぞれ別のモデル選択が必要になる場合があり、追加料金が発生します。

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

GA の発表で示された例では、次を選択します <strong>データセットと評価器</strong> および <strong>ターン</strong> 生成時に選択し、その後、初期化時にレビュー済みのアセットとジャッジモデルを選択します。生成されたアセットがすでに登録済みだと決めつけず、表示された次の手順に従ってください。新しいデータを生成せずに、既存のレビュー済みデータセット/／ルーブリック `evals/azure.eval.yaml`に通常保存される評価構成も使用できます。これは `azure.ai.eval` 内の `azure.yaml`サービスによって参照されます。キーは **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)です。以前の snake_case 構成キーは拒否されます。参照される構成内のパスは、リポジトリのルートではなく、そのファイルを基準に解決されます。

会話評価では、次を選択します <strong>静的</strong> エージェントを呼び出さずに完了済みトランスクリプトをスコアリングする場合、または <strong>シミュレーション</strong> シナリオシードから会話を生成する場合です。シミュレーションには、エージェントのターゲット、シミュレーターモデル、別途選択するジャッジモデルが必要です。自動実行するコマンドでは、 `azd ai eval init --help` と `azd ai eval generate --help`に記載された入力を指定してください。生成モデルがジャッジモデルやシミュレーターモデルも兼ねると決めつけないでください。

CI では、 `azd ai eval run start --help` (`--fail-on`) を使用して明示的な品質ポリシーを構成し、ホストの終了コードが 0 以外なら失敗として扱います。実行が完了しただけでは、品質基準を満たしたことにはなりません。失敗した行/、エラー行、診断情報を確認してください。結果数が欠落または不整合であることは、成功の根拠になりません。登録済みデータセットは、サービスの ID と/バージョンを保持します。 `--max-samples` では登録済みデータセットをサブセット化できません。意図的に小さなデータセットを公開するか、サポートされているローカルファイルソースを使用してください。

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

合格率ゲートは、合格したテストケース数を総テストケース数で割って算出します。失敗、エラー、スキップなど、合格していない行はすべて合格率を下げます。判定が得られる前に終了する `--no-wait`とゲートを併用しないでください。

#### 最適化構成の移行

最適化では GA v1 API を使用するようになりました。互換性のある **ターン単位の、データセットベースの** 新しいワークフローの評価を再利用するには、次の手順を実行します。

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` 評価を選択します。 `--eval-config` その構成ファイルを選択します (ファイルベースの定義を含みます). `--config` 代わりに、 **スタンドアロンの最適化 API リクエスト** を YAML または JSON で指定します。以前のエージェント `eval.yaml` や新しい `azure.eval.yaml` を `--config`に渡したり、 `--config` と `--eval`/`--eval-config`を併用したりしないでください。会話、トレースベース、シミュレーションの各評価は、データセットベースの最適化ショートカットとは互換性がありません。これらのシナリオでは、サポートされている最適化リクエスト形式を使用してください。候補を適用またはデプロイする前にレビューしてください。

正確なオプションについては、 [レビュー済みリリースの評価リファレンス](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) および [レビュー済みリリースの最適化コマンドのソース](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) を参照してください。

#### 読み取り専用のホステッドエージェントデプロイプレビュー

既存の Foundry 接続済み環境で、統合された `azure.ai.agent` サービスが `kind: hosted`の場合は、デプロイ前にサポート対象の構成を比較してください。

```bash
azd deploy <service-name> --preview --no-prompt
```

このプレビューではエージェントはデプロイされません。また、インフラストラクチャ全体の/セキュリティ差分でもありません。プロンプト、/音声、/ワークフローエージェント、レガシー構成レイアウト、一部のホステッド設定は対象外です。結果が `unknown` であっても、デプロイが承認されたことにはなりません。スタンドアロンの `azd ai agent deploy` コマンドやエージェント `--dry-run` コマンドはありません。コアのデプロイワークフローを使用してください。

### モデルコンテキストプロトコル (MCP) を使用 `azd mcp`

AZD には MCP サーバーのサポートが組み込まれて (います（アルファ版）)。標準化されたプロトコルを介して、AI エージェントやツールが Azure リソースとやり取りできます。

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP サーバーは、環境、サービス、Azure リソースといった azd プロジェクトのコンテキストを AI 搭載の開発ツールに公開します。これにより、次のことが可能になります。

- **AI によるデプロイ支援**: コーディングエージェントがプロジェクトの状態を照会し、デプロイを実行できるようにする
- <strong>リソースの検出</strong>: AI ツールがプロジェクトで使用されている Azure リソースを検出できる
- <strong>環境管理</strong>: エージェントが開発環境、/ステージング環境、/本番環境を切り替えられる

### によるインフラストラクチャの生成 `azd infra generate`

本番 AI ワークロードでは、自動プロビジョニングに頼らず、Infrastructure as Code を生成してカスタマイズできます。

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

サポート状況はプロジェクト、/ホスト、インストール済みプロバイダーによって異なります。これは任意の Azure リソースを対象とする一般的なリバースエンジニアリングコマンドではなく、Bicep と Terraform の両方を生成することを保証するものでもありません。 `azd infra generate --help` を実行して、生成された形式を確認してください。サポートされている場合、IaC をディスクに書き出すと、次のことができます。
- デプロイ前にインフラストラクチャをレビューして監査する
- カスタムのセキュリティポリシーを追加する (ネットワークルール、プライベートエンドポイントなど)
- 既存の IaC レビュープロセスに統合する
- インフラストラクチャの変更をアプリケーションコードとは別にバージョン管理する

### 本番ライフサイクルフック

AZD フックを使うと、デプロイライフサイクルの各段階にカスタムロジックを挿入できます。これは本番 AI ワークフローに不可欠です。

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

**AI ワークロード向けの推奨本番フック:**

| フック | 用途 |
|------|----------|
| `preprovision` | AI モデル容量のサブスクリプションクォータを検証する |
| `postprovision` | プライベート接続と必要なリソース出力を確認する |
| `predeploy` | AI 安全性テストを実行し、プロンプトテンプレートを検証する |
| `postdeploy` | エージェントの応答をスモークテストし、モデル接続を確認する |

### CI/CD パイプライン構成

まずプロジェクトをローカルで検証し、正常に完了する `azd up`を実行します。その後、 `azd pipeline config` を使って、安全な Azure 認証で GitHub Actions または Azure Pipelines に接続します。

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

このコマンドは次の処理を行います。
- パイプライン ID を作成または構成します。生成されたロールのスコープと/権限を確認し、最小権限が適用されていると決めつけないでください
- フェデレーション資格情報を構成します (シークレットの保存は不要です)
- パイプライン定義ファイルを生成または更新します
- CI の/CD システムに必要な環境変数を設定します

#### 手順：初めての GitHub Actions パイプライン

動作する azd プロジェクトから、プッシュのたびに自動デプロイするまでの手順を説明します。

**1. プロジェクトが GitHub にあることを確認する**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. パイプライン構成を実行する**

```bash
azd pipeline config --provider github
```

azd が対話形式で次の処理を行います。
- 対象とする Azure サブスクリプションと環境を尋ねる
- Entra の <strong>アプリ登録とサービスプリンシパルを作成する</strong> （パイプライン用）
- を設定する **フェデレーション資格情報 (（OIDC）)**—を使い、GitHub が短期間有効なトークンで Azure に認証できるようにする。これにより、 <strong>シークレットを保存せずに済みます</strong>
- 必要な <strong>変数</strong> を GitHub リポジトリにプッシュする (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. 生成されたワークフローを理解する**

サポートされているテンプレートでは、/を構成して `.github/workflows/azure-dev.yml`をレビューします。次の Foundry の例では、チェックアウト、OIDC サインイン、ターゲット環境の設定を維持し、ランナーに GA バンドルと evaluations をインストールします。アプリに必要なツールチェーンとインフラストラクチャプロバイダーの要件を追加してください。Terraform の場合は、生成されたセットアップ、リモート状態、認証の手順を維持してください。レビュー済みの AZD バージョンを選択して固定し、1.37.0 以上を使用してください。この抜粋では、発表時点の最小バージョンを使用しています。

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

評価ステップには、コミット済みの `evals/azure.eval.yaml`、そのサービス参照を含む `azure.yaml`、レビュー済みの非機密テストアセット、および参照先のデータセット、評価器、モデルデプロイへのパイプラインアクセスが必要です。 `quality` 評価を構成してからこのステップを有効にしてください。プロジェクトで評価を使用しない場合は、このステップと evaluations のインストールの両方を省略します。実行が完了しただけでは品質ゲートになりません。この例では、全ケースの少なくとも 90% が合格することを求めます。

ステージごとに AZD 環境を分け、適切な承認を設定してください。同時実行グループが直列化するのはこのワークフローだけであり、同じエージェントを更新する他のツールやリポジトリは対象外です。パイプライン ID に必要なリソースおよび Foundry の権限を付与し、必要なランタイム資格情報はコミット済み構成ではなくシークレットに保存してください。プロバイダー固有の要件については、 [Foundry CI の完全な/CD ガイド](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) を参照してください。

**4. 動作を確認する**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

GitHub リポジトリの **Actions** タブを開き、ワークフローの実行を確認します。 `azd provision` その後、 `azd deploy` 自動的に実行されます。

> **フェデレーション資格情報が重要な理由:** 以前のパイプラインでは、GitHub にクライアントシークレットを保存していました。OIDC フェデレーション資格情報を使えば、そのシークレットを完全に排除できます。GitHub は実行時に短期間有効なトークンを要求するため、より安全で、ローテーションや漏えいの心配もありません。これは `azd pipeline config` が既定で設定する方式です。

> **シークレットと変数:** 機密ではない識別子 (`AZURE_CLIENT_ID`など) はリポジトリの <strong>変数</strong>. に保存します。アプリでビルド時にシークレットが本当に必要な場合は、GitHub の <strong>シークレット</strong> として追加し、 `${{ secrets.NAME }}`を使って参照します。ただし、実行時には Key Vault とマネージド ID を優先してください (。 [第 3 章](../chapter-03-configuration/authsecurity.md)).

**を参照してください。:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### 手順：Azure DevOps Pipelines

GitHub Actions より Azure DevOps を使いたい場合も、azd はネイティブにサポートしています。 `azdo` プロバイダーを使います。流れはほぼ同じで、azd がパイプラインファイルを生成し、サービス接続を作成して、認証を設定します。

**1. Azure DevOps プロジェクトがあることを確認する**

次の場所に組織とプロジェクトが必要です `https://dev.azure.com/<your-org>`。Personal Access Token (（PAT）) に次のスコープを付与します。 **ビルド (読み取りと実行)**, **コード (読み取りと書き込み)**, および **サービス接続 (読み取り、クエリ、管理)** 。azd がトークンの入力を求めます。

**2. パイプラインを構成する**

```bash
azd pipeline config --provider azdo
```

azd は次の処理を行います。
- Azure DevOps の組織とプロジェクトを尋ねる
- Azure への (サービス接続を作成する) 、または既存のものを再利用する <strong>サービス接続</strong> （サービスプリンシパルを使用）
- を構成する **ワークロード ID フェデレーション (（OIDC）)** を使い、クライアントシークレットを保存しないようにする
- パイプライン定義を構成する (通常は `.azdo/pipelines/azure-dev.yml`) プロジェクトのパイプラインテンプレートから

**3. 生成されたパイプラインをレビューする**

次の内容を含む、プロジェクトで生成されたパイプラインを使用します。 **Azure サービス接続と AZD 認証の手順**. 公式の [Azure Pipelines セットアップガイド](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) には以下のインストーラーフラグメントが示されていますが、これは <strong>インストールのみ</strong>, であり、認証済みのデプロイを実行できるワークフローではありません。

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

タスクが組織で利用できない場合は、AZD Azure DevOps 拡張機能をインストールしてください。Foundry ジョブでは、AZD 1.37.0 以降を確認し、ランナーに `microsoft.foundry` をインストールします。評価が必要な場合は、 `azure.ai.evaluations` もインストールしてください。認証なしで単独の `azd provision`/`azd deploy` シェルステップをコピーしないでください。サービス接続を構成しただけでは、すべてのプロセスが自動的に AZD にログインするわけではありません。生成されたテンプレートに含まれるOIDCログインおよび認可されたタスクコンテキストに従い、対象の環境（environment）、サブスクリプション（subscription）、およびリージョン（location）を指定してください。

**4. 変数の保存場所**

azd は環境値を (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) として保存します。 **Azure DevOps の変数グループ** に保存され、パイプラインから読み取れます。次の場所で表示および編集できます。 **Pipelines → Library**.

> **GitHub と同じ OIDC の利点:** この `azdo` プロバイダーも既定でワークロード ID フェデレーションを構成するため、サービス接続にクライアントシークレットは保存されません。Azure DevOps が実行時に短期間有効なトークンを交換します。 `--auth-type client-credentials` は、組織がまだ OIDC を利用できない場合にのみ渡してください。

**5. 実行する**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps の **Pipelines** を開いて、 `azd provision` が `azd deploy` 実行されるのを確認します。

### を使用してコンポーネントを追加する `azd add`

既存のプロジェクトに Azure サービスを段階的に追加できます。

```bash
# Add a new service component interactively
azd add
```

これは本番 AI アプリケーションの拡張に特に役立ちます。たとえば、ベクトル検索サービス、新しいエンドポイント、監視コンポーネントを既存のデプロイに追加できます。

## その他のリソース

- **Azure Well-Architected Framework**: [AI ワークロードのガイダンス](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry ドキュメント**: [公式ドキュメント](https://learn.microsoft.com/azure/ai-studio/)
- <strong>コミュニティテンプレート</strong>: [Azure Samples](https://github.com/Azure-Samples)
- **Discord コミュニティ**: [#Azure チャンネル](https://discord.gg/microsoft-azure)
- **Azure 向けエージェントスキル**: [microsoft/skills.sh の github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI、Foundry、デプロイ、コスト最適化、診断に使える再利用可能なエージェントスキル。エディターにインストールできます。
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**章のナビゲーション:**
- **📚 コースのホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第 8 章 - 本番環境とエンタープライズ向けパターン
- **⬅️ 前の章**: [第7章: トラブルシューティング](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 関連項目**: [AI ワークショップ ラボ](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 コース完了**: [初心者向け AZD](../../README.md)

<strong>覚えておきましょう</strong>: 本番環境の AI ワークロードには、慎重な計画、監視、継続的な最適化が必要です。まずはこれらのパターンから始め、特定の要件に合わせて調整してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
