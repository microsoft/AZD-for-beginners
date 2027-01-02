# AI に特化したトラブルシューティングガイド

**章のナビゲーション:**
- **📚 コースのホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第7章 - トラブルシューティングとデバッグ
- **⬅️ 前へ**: [デバッグガイド](debugging.md)
- **➡️ 次の章**: [第8章：本番環境とエンタープライズのパターン](../chapter-08-production/production-ai-practices.md)
- **🤖 関連項目**: [第2章：AI ファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

この包括的なトラブルシューティングガイドでは、AZD を使用して AI ソリューションをデプロイする際によくある問題を取り上げ、Azure AI サービスに特化した解決策とデバッグ手法を紹介します。

> **対象範囲:** コマンドではリソース名を例として使用しています。実際の名前に置き換え、正しいサブスクリプションを選択してください。Bicep ブロックは既存のテンプレートに統合する断片であり、単独でデプロイするものではありません。Python スニペットには、記載された SDK とアプリケーション構成が必要です。このレビューでは Azure への実際のデプロイは実行していません。

## 目次

- [Microsoft Foundry Models サービスの問題](#microsoft-foundry-models-service-issues)
- [Azure AI Search の問題](#azure-ai-search-problems)
- [Container Apps のデプロイに関する問題](#container-apps-deployment-issues)
- [認証とアクセス許可のエラー](#authentication-and-permission-errors)
- [モデルのデプロイ失敗](#model-deployment-failures)
- [パフォーマンスとスケーリングの問題](#performance-and-scaling-issues)
- [コストとクォータの管理](#cost-and-quota-management)
- [デバッグツールと手法](#debugging-tools-and-techniques)

## Microsoft Foundry Models サービスの問題

### 問題：OpenAI サービスがリージョンで利用できない

**症状:**
```
Error: The requested resource type is not available in the location 'westus'
```

**原因:**
- 選択したリージョンで Microsoft Foundry Models を利用できない
- 優先リージョンのクォータを使い切っている
- リージョンのキャパシティ制約

**解決策:**

1. **リージョンの利用可否を確認する:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD の構成を更新する:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **代替リージョンを使用する:**
```bicep
// infra/main.bicep - Explicit location selection, NOT automatic fallback
@allowed([
  'eastus2'
  'francecentral'
  'canadaeast'
  'swedencentral'
])
param openAiLocation string = 'eastus2'
```

### 問題：モデルのデプロイ クォータを超過

**症状:**
```
Error: Deployment failed due to insufficient quota
```

**解決策:**

1. **現在のクォータを確認する:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **クォータの引き上げを申請する:**
該当するサブスクリプション、リージョン、モデル、デプロイの種類について、Foundry ポータルのクォータ管理ワークフローを使用してください。詳細については、 [公式のクォータガイダンス](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)を参照してください。VM クォータの申請を行っても、モデルのクォータは増えません。

3. **モデルのキャパシティを最適化する:**
```bicep
// Reduce initial capacity
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi // Existing account resource declared in your template
  name: 'chat-model'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'GlobalStandard' // Verify this model/version/type in the target region
    capacity: 1  // Capacity units are model/deployment-type specific
  }
}
```

### 問題：API バージョンが無効

**症状:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**解決策:**

1. **サポートされている API バージョンを使用する:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API バージョンの互換性を確認する:**
次を確認してください： [Azure OpenAI API のライフサイクルに関するリファレンス](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)ARM リソース プロバイダー API バージョンは、 **列挙しません。** 推論用/データプレーン API バージョンを。新しい v1 クライアントでは、日付付きバージョンを指定せずに `/openai/v1/` 日付付きの `api-version`を使用します。2 つのクライアント構成を混在させないでください。

## Azure AI Search の問題

### 問題：検索サービスの価格レベルが不十分

**症状:**
```
Error: Semantic search requires Basic tier or higher
```

**解決策:**

1. **サポートされている価格レベルを使用する:**

セマンティック ランカーには Basic 以上が必要です。Free から/Basic 以外のレベルに変更する場合、新しい検索サービスを作成してインデックスを再構築する必要があることがあります。SKU を編集しても、その場でアップグレードできるとは限りません。
```bicep
// infra/main.bicep - Use Basic tier
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  location: location
  sku: {
    name: 'basic'  // Minimum for semantic search
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
    semanticSearch: 'standard'
  }
}
```

2. **セマンティック検索を無効にする (開発):**
```bicep
// For development environments
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  sku: {
    name: 'free'
  }
  properties: {
    semanticSearch: 'disabled'
  }
}
```

### 問題：インデックスの作成に失敗する

**症状:**
```
Error: Cannot create index, insufficient permissions
```

**解決策:**

1. **検索サービスのキーを確認する:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **インデックスのスキーマを確認する:**
```python
# Validate index schema
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex

def validate_index_schema(index_definition):
    """Validate index schema before creation."""
    # These are this application's requirements, not universal Search fields.
    required_fields = ['id', 'content']
    field_names = [field.name for field in index_definition.fields]
    
    for required in required_fields:
        if required not in field_names:
            raise ValueError(f"Missing required field: {required}")
```

3. **マネージド ID を使用する:**
```bicep
// Grant index-definition management permissions to the managed identity.
// Search Index Data Contributor manages documents, not index definitions.
resource searchContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: searchService
  name: guid(searchService.id, containerApp.id, 'Search Service Contributor')
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0')
    principalType: 'ServicePrincipal'
  }
}
```

## Container Apps のデプロイに関する問題

### 問題：コンテナーのビルドに失敗する

**症状:**
```
Error: Failed to build container image
```

**解決策:**

1. **Dockerfile の構文を確認する:**
```dockerfile
# Dockerfile - Python AI app example
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

2. **依存関係を検証する:**
```txt
# Dependency names for these snippets. Resolve supported versions in your
# project's environment, test together, then commit a lock/pinned requirements file.
fastapi
uvicorn
openai
azure-identity
azure-keyvault-secrets
azure-search-documents
azure-cosmos
```

3. **ヘルスチェックを追加する:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### 問題：コンテナー アプリの起動に失敗する

**症状:**
```
Error: Container failed to start within timeout period
```

**解決策:**

1. **起動タイムアウトを延長する:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      containers: [
        {
          name: 'main'
          image: containerImage
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          probes: [
            {
              type: 'Startup'
              httpGet: {
                path: '/health'
                port: 8000
              }
              initialDelaySeconds: 30
              periodSeconds: 10
              timeoutSeconds: 5
              failureThreshold: 10  // Allow more time for AI models to load
            }
          ]
        }
      ]
    }
  }
}
```

2. **モデルの読み込みを最適化する:**
```python
# Lazy load models to reduce startup time
# Illustrative skeleton: implement _initialize_client and synchronize concurrent
# initialization before using this pattern in an application.
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI

class ModelManager:
    def __init__(self):
        self._client = None
        
    async def get_client(self):
        if self._client is None:
            self._client = await self._initialize_client()
        return self._client
        
    async def _initialize_client(self):
        # Initialize AI client here
        pass

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    app.state.model_manager = ModelManager()
    yield
    # Shutdown
    pass

app = FastAPI(lifespan=lifespan)
```

## 認証とアクセス許可のエラー

### 問題：マネージド ID のアクセス許可が拒否される

**症状:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**解決策:**

1. **ロールの割り当てを確認する:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **必要なロールを割り当てる:**
```bicep
// Required role assignments for AI services
var cognitiveServicesOpenAIUserRole = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
var searchIndexDataContributorRole = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7')

resource openAiRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAi
  name: guid(openAi.id, containerApp.id, cognitiveServicesOpenAIUserRole)
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: cognitiveServicesOpenAIUserRole
    principalType: 'ServicePrincipal'
  }
}
```

3. **認証をテストする:**
```python
# Test managed identity authentication
from azure.identity import DefaultAzureCredential
from azure.core.exceptions import ClientAuthenticationError

def test_authentication():
    try:
        with DefaultAzureCredential() as credential:
            token = credential.get_token("https://cognitiveservices.azure.com/.default")
            print(f"Token acquired; expires at Unix time {token.expires_on}")
    except ClientAuthenticationError as e:
        print(f"Authentication failed: {e}")

test_authentication()
```

トークンを取得できても、モデルを呼び出すアクセス許可があるとは限りません。目的の操作を個別にテストしてください。ローカルでは、 `DefaultAzureCredential` 開発者の資格情報が使われる場合があります。Azure では、意図したマネージド ID が選択されていることを確認してください。

### 問題：Key Vault へのアクセスが拒否される

**症状:**
```
Error: The user, group or application does not have secrets get permission
```

**解決策:**

1. **Key Vault のアクセス許可を付与する:**

次のアクセス ポリシー断片は、次の設定を持つコンテナーでのみ使用してください： `enableRbacAuthorization: false`。RBAC が有効なコンテナーでは方法2を使用してください。RBAC モードでは、アクセス ポリシーを追加してもデータプレーンへのアクセスは許可されません。
```bicep
resource keyVaultAccessPolicy 'Microsoft.KeyVault/vaults/accessPolicies@2023-07-01' = {
  parent: keyVault
  name: 'add'
  properties: {
    accessPolicies: [
      {
        tenantId: subscription().tenantId
        objectId: containerApp.identity.principalId
        permissions: {
          secrets: ['get', 'list']
        }
      }
    ]
  }
}
```

2. **アクセス ポリシーではなく RBAC を使用する:**

コンテナーは次の設定である必要があります： `enableRbacAuthorization: true`。アクセス許可モデルの変更には、既存のアクセス権を計画的に移行する必要があります。
```bicep
resource keyVaultSecretsUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: keyVault
  name: guid(keyVault.id, containerApp.id, 'Key Vault Secrets User')
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalType: 'ServicePrincipal'
  }
}
```

## モデルのデプロイ失敗

### 問題：モデル バージョンを利用できない

**症状:**
```
Error: Model version 'gpt-4-32k' is not available
```

**解決策:**

1. **利用可能なモデルを確認する:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **利用可能なモデルを明示的に選択する:**
```bicep
// Example model selection; verify version and deployment type in the catalog.
@description('Primary model configuration')
param primaryModel object = {
  name: 'gpt-4.1-mini'
  version: '2025-04-14'
}

// Bicep does not catch provisioning failures and retry a fallback model.
resource primaryDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'chat-model'
  properties: {
    model: {
      format: 'OpenAI'
      name: primaryModel.name
      version: primaryModel.version
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: 10
  }
}
```

3. **デプロイ前にモデルを検証する:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## パフォーマンスとスケーリングの問題

### 問題：応答のレイテンシが高い

**症状:**
- 応答時間が > 30秒
- タイムアウト エラー
- ユーザー エクスペリエンスの低下

**解決策:**

1. **リクエストのタイムアウトを設定する:**
```python
# Configure proper timeouts
import httpx

client = httpx.AsyncClient(
    timeout=httpx.Timeout(
        connect=5.0,
        read=30.0,
        write=10.0,
        pool=10.0
    )
)
```

2. **応答キャッシュを追加する:**
```python
# Redis cache for responses
import redis.asyncio as redis
import json

class ResponseCache:
    def __init__(self, redis_url: str):
        self.redis = redis.from_url(redis_url)
        
    async def get_cached_response(self, query_hash: str) -> str | None:
        """Get cached response if available."""
        cached = await self.redis.get(f"ai_response:{query_hash}")
        return cached.decode() if cached else None
        
    async def cache_response(self, query_hash: str, response: str, ttl: int = 3600):
        """Cache AI response with TTL."""
        await self.redis.setex(f"ai_response:{query_hash}", ttl, response)
```

3. **自動スケーリングを構成する:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      scale: {
        minReplicas: 2
        maxReplicas: 20
        rules: [
          {
            name: 'http-requests'
            http: {
              metadata: {
                concurrentRequests: '5'  // Scale aggressively for AI workloads
              }
            }
          }
          {
            name: 'cpu-utilization'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '60'  // Lower threshold for AI apps
              }
            }
          }
        ]
      }
    }
  }
}
```

### 問題：メモリ不足エラー

**症状:**
```
Error: Container killed due to memory limit exceeded
```

**解決策:**

1. **メモリ割り当てを増やす:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      containers: [
        {
          name: 'main'
          resources: {
            cpu: json('1.0')
            memory: '2Gi'  // Increase for AI workloads
          }
        }
      ]
    }
  }
}
```

2. **メモリ使用量を最適化する:**
```python
# Memory-efficient model handling
import gc
import psutil

class MemoryOptimizedAI:
    def __init__(self):
        self.max_memory_percent = 80
        
    async def _process_ai_request(self, request):
        raise NotImplementedError("Supply the application's AI operation")

    async def process_request(self, request):
        """Process request with memory monitoring."""
        # Check memory usage before processing
        memory_percent = psutil.virtual_memory().percent
        if memory_percent > self.max_memory_percent:
            gc.collect()  # Force garbage collection
            
        result = await self._process_ai_request(request)
        
        # Clean up after processing
        gc.collect()
        return result
```

## コストとクォータの管理

### 問題：予想外の高額なコスト

**症状:**
- Azure の請求額が予想より高い
- トークン使用量が見積もりを超過している
- 予算アラートが発生する

**解決策:**

1. **コスト管理を実装する:**
```python
# Token usage tracking
class TokenTracker:
    def __init__(self, monthly_limit: int = 100000):
        self.monthly_limit = monthly_limit
        self.current_usage = 0
        
    async def track_usage(self, prompt_tokens: int, completion_tokens: int):
        """Track token usage with limits."""
        total_tokens = prompt_tokens + completion_tokens
        self.current_usage += total_tokens
        
        if self.current_usage > self.monthly_limit:
            raise Exception("Monthly token limit exceeded")
            
        return total_tokens
```

このインメモリ カウンターは説明用であり、月次の支出管理には使えません。再起動時にリセットされ、レプリカ間で共有されず、呼び出し後にのみ使用量を確認します。実際に上限を設けるには、永続的な計上、リクエスト前の競合に安全な予約、月次リセットのポリシーが必要です。また、コンテナーのメモリ指標では cgroup の制限を考慮する必要があります。 `psutil.virtual_memory()` はコンテナーの上限を信頼性高く測定できず、ガベージ コレクションもメモリ上限を強制しません。

2. **コスト アラートを設定する:**
```bicep
resource budgetAlert 'Microsoft.Consumption/budgets@2023-05-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate // Parameter: first day of a supported budget period
      endDate: budgetEndDate     // Parameter: a future date
    }
    timeGrain: 'Monthly'
    amount: 500  // Notification threshold in the subscription's billing currency
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        thresholdType: 'Actual'
        contactEmails: ['admin@company.com']
        contactRoles: ['Owner']
      }
    }
  }
}
```

テンプレートで `budgetStartDate` と `budgetEndDate` を宣言してください。予算は通知を行いますが、リソースを停止したり、厳密な支出上限を適用したりするものではありません。

3. **モデルの選択を最適化する:**
```python
# Cost-aware model selection
MODEL_COST_TIERS = {
  'gpt-4.1-mini': 'low',
  'gpt-4.1': 'high'
}

def select_model_by_cost(complexity: str, budget_remaining: float) -> str:
    """Select model based on complexity and budget."""
    if complexity == 'simple' or budget_remaining < 10:
        return 'gpt-4.1-mini'
    else:
        return 'gpt-4.1'
```

## デバッグツールと手法

### AZD のデバッグ コマンド

```bash
# Enable verbose logging
azd up --debug

# Check deployment status
azd show

# View application logs (opens monitoring dashboard)
azd monitor --logs

# View live metrics
azd monitor --live

# Check environment variables
azd env get-values
```

### 診断用の AZD AI 拡張機能コマンド

エージェントをデプロイした場合、 `azd ai agent init`次の追加ツールを利用できます：

```bash
# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Check project storage permissions and agent configuration
azd ai agent doctor

# Inspect the deployed endpoint
azd ai agent endpoint show

# Stream hosted-agent logs
azd ai agent monitor --follow

# Use the MCP server to let AI tools query project state
azd mcp start

# Generate infrastructure files for review and audit
azd infra generate
```

> **ヒント:** を使用して IaC をディスクに書き出すと、プロビジョニングされたリソースを正確に確認できます。リソース構成の問題をデバッグする際に非常に役立ちます。詳細については、 `azd infra generate` を参照してください。 [AZD AI CLI リファレンス](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 。

**GA ワークフローの診断 (2026-11-09):** を確認し、バージョンが 1.37.0 以上であることを確かめてから、 `azd version` を調べてください。まず、 `azd ext list --installed`またはそのインストーラーを使用してコア CLI を更新し、次に `azd update` を使用してバンドルを更新します。ローカルで問題が起きた場合は、uv の現在のバージョン、基本サンプルに必要な Python 3.13 以降、サービス構成の `azd ext upgrade microsoft.foundry`、および `PYTHONNOUSERSITE: "1"` が使用する Azure 資格情報を確認してください。プロジェクト ディレクトリの別のターミナルから `DefaultAzureCredential`を実行しながら、 `azd ai agent run` を呼び出してください。 `--local` プロビジョニングが成功しても、開発者にデータプレーンへのアクセス権があるとは限りません。RBAC の警告と、

を確認してください。 [ホステッド エージェントのアクセス許可マトリックス](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)。タイムアウトが発生しても、デプロイに失敗したとは限りません。再試行する前に、試行したバージョンとログを確認してください。以前のエージェント beta.23 では、これらの警告と A2A の出力が改善されました。こうした過去の修正については、 [リリースノート](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)を参照してください。この beta のインストールは必須ではありません。

が利用できない場合は、 `azd ai eval` を別途インストールしてください。GA バンドルには含まれていません。古いチュートリアルのエージェント評価コマンドが移行に関する案内だけを表示する場合は、別の `azure.ai.evaluations` ワークフローを使用してください。Optimization の `azd ai eval` は、従来の評価ファイルを受け付けなくなりました。詳細については、 `--config` 評価の移行 [と](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 最適化の移行 [を参照してください。](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### アプリケーションのデバッグ

1. **構造化ログ:**
```python
import logging
import json

# Configure structured logging for AI applications
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def log_ai_request(model: str, tokens: int, latency: float, success: bool):
    """Log AI request details."""
    logger.info(json.dumps({
        'event': 'ai_request',
        'model': model,
        'tokens': tokens,
        'latency_ms': latency,
        'success': success
    }))
```

2. **ヘルスチェック エンドポイント:**
```python
# Integration fragment: add to an existing FastAPI app, protect this diagnostic
# endpoint, and configure AZURE_SEARCH_ENDPOINT. This tests Search index-list
# authorization, not Azure OpenAI inference.
import os
from azure.identity.aio import DefaultAzureCredential
from azure.search.documents.indexes.aio import SearchIndexClient
from fastapi import Response

@app.get("/debug/health")
async def detailed_health_check(response: Response):
    """Comprehensive health check for debugging."""
    checks = {}
    
    # Check Search service
    try:
        async with DefaultAzureCredential() as credential:
            async with SearchIndexClient(
                endpoint=os.environ['AZURE_SEARCH_ENDPOINT'],
                credential=credential
            ) as search_client:
                # AsyncItemPaged is iterated asynchronously, not awaited as a list.
                async for _ in search_client.list_index_names():
                    break
        checks['search'] = {'status': 'healthy'}
    except Exception:
        response.status_code = 503
        checks['search'] = {'status': 'unhealthy'}
    
    return checks
```

3. **パフォーマンスの監視:**
```python
import time
from functools import wraps

def monitor_performance(func):
    """Decorator to monitor function performance."""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = await func(*args, **kwargs)
            success = True
        except Exception as e:
            result = None
            success = False
            raise
        finally:
            end_time = time.time()
            latency = (end_time - start_time) * 1000
            
            logger.info(json.dumps({
                'function': func.__name__,
                'latency_ms': latency,
                'success': success
            }))
        
        return result
    return wrapper
```

## 一般的なエラー コードと解決策

| エラー コード | 説明 | 解決策 |
|------------|-------------|----------|
| 401 | 認証されていません | API キーとマネージド ID の構成を確認する |
| 403 | アクセスが禁止されています | RBAC ロールの割り当てを確認する |
| 429 | レート制限中 | 指数バックオフを使用した再試行ロジックを実装する |
| 500 | 内部サーバー エラー | モデルのデプロイ状態とログを確認する |
| 503 | サービスを利用できません | サービスの正常性とリージョンでの利用可否を確認する |

## 次のステップ

1. **「 [AI モデルのデプロイガイド](../chapter-02-ai-development/ai-model-deployment.md)** 」を確認して、デプロイのベスト プラクティスを学ぶ
2. **「 [本番環境の AI プラクティス](../chapter-08-production/production-ai-practices.md)** 」を完了して、エンタープライズ対応のソリューションを学ぶ
3. **コミュニティ サポートについては、 [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** に参加する
4. <strong>問題を</strong> に [AZD GitHub リポジトリ](https://github.com/Azure/azure-dev) AZD 固有の問題として報告する

## リソース

- [Azure OpenAI のクォータとスロットリングに関するトラブルシューティング](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps のトラブルシューティング](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search のトラブルシューティング](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure 診断エージェント スキル**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - エディターに Azure トラブルシューティング スキルをインストールする： `npx skills add microsoft/github-copilot-for-azure`

---

**章のナビゲーション:**
- **📚 コースのホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第7章 - トラブルシューティングとデバッグ
- **⬅️ 前へ**: [デバッグガイド](debugging.md)
- **➡️ 次の章**: [第8章：本番環境とエンタープライズのパターン](../chapter-08-production/production-ai-practices.md)
- **🤖 関連項目**: [第2章：AI ファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 リファレンス**: [Azure Developer CLI のトラブルシューティング](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->