# Azure Developer CLI を使った AI モデルのデプロイ

**章のナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第2章 - AI ファースト開発
- **⬅️ 前へ**: [AI エージェント](agents.md)
- **➡️ 次へ**: [AI ワークショップラボ](ai-workshop-lab.md)
- **🚀 次の章**: [第3章：構成](../chapter-03-configuration/configuration.md)

このガイドでは、モデルの選択から本番環境へのデプロイパターンまで、AZD テンプレートを使って AI モデルをデプロイするための手順を包括的に説明します。

> **リリースレビュー (2026-11-04):** 関連する CLI の変更は、次の内容と照らし合わせて確認しました `azd` `1.37.2`。モデルの可用性、バージョン、クォータは、引き続きリージョンとサブスクリプションに依存します。 `azd deploy --timeout <seconds>` はサービスのデプロイ期間を制御するものであり、エージェントの有効化を保証するものではありません。 [最新のリリースノートと AI 移行ガイダンス](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## 目次

- [モデル選択の戦略](#model-selection-strategy)
- [AI モデル向け AZD の構成](#azd-configuration-for-ai-models)
- [デプロイパターン](#deployment-patterns)
- [モデル管理](#model-management)
- [本番環境での考慮事項](#production-considerations)
- [監視と可観測性](#monitoring-and-observability)

## モデル選択の戦略

### Microsoft Foundry の Azure OpenAI モデル

ユースケースに適したモデルを選択します。

モデルのデプロイは Bicep で宣言します (以下)。任意の `services.*.config.AZURE_OPENAI_MODELS` 設定ではありません。AZD はこのような設定をモデルリソースのリストとして解釈しません。サービスの `project` はアプリケーションのソースを指し、 `infra/` ディレクトリを指すものではありません。

この例では、公開済みの `gpt-4.1-mini` バージョン **`2025-04-14`** と埋め込みモデルのバージョン **`1`**. プロビジョニングの前に、モデルのバージョンとデプロイ SKU が対象リージョンと/アカウントでサポートされていることを確認してください。

### モデルのキャパシティ計画

| モデルの種類 | ユースケース | トークン需要の例 | コストに関する考慮事項 |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | チャット、Q&A | 10,000～50,000 TPM | ワークロードのコストと品質をベンチマークで評価する |
| gpt-4.1 | 複雑なタスク | 20,000～100,000 TPM | トークンコストに見合う品質向上があるか評価する |
| text-embedding-3-large | 検索、RAG | 30,000～120,000 TPM | クエリのトラフィックだけでなく、データ取り込みも考慮する |
| Whisper | 音声からテキストへの変換 | 音声の長さとリクエスト制限に基づいて計画する | テキストモデルの TPM キャパシティ計算式を適用しない |

TPM は 1 分あたりのトークン数を意味します。これらの Standard テキストデプロイでは、ARM の `sku.capacity` 単位は **1,000 TPM**, 個々の TPM 容量ではなく、 (容量 `10` は 10,000 TPM を意味します)。RPM と TPM の比率はモデルや/デプロイの種類によって異なります。両方の制限を [クォータのドキュメント](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)で確認してください。これらの範囲は例であり、キャパシティの推奨値ではありません。

## AI モデル向け AZD の構成

### Bicep テンプレートの構成

Bicep テンプレートを使ってモデルのデプロイを作成します。

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-4.1-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
    sku: {
      name: 'Standard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

これはリソースグループをスコープとする <strong>開発インフラストラクチャの例</strong>, であり、完全な AZD アプリケーションテンプレートではありません。このアカウントではパブリックネットワークアクセスが許可され、呼び出し元には Entra ID の/RBAC 認証 (`Cognitive Services OpenAI User` が必要です)。本番環境では、第8章で説明するプライベートエンドポイント、DNS、アプリケーション接続が必要です。また、AZD にはメインテンプレートの/パラメーターのマッピングとアプリケーションホストのリソースも必要です。完全なデプロイには、動作するサンプルを使用してください。

### 環境変数

アプリケーション環境を構成します。

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

これらはアプリケーションで定義する名前です。ホストの構成に組み込んでください。以下のヘルスチェックで使用する Azure OpenAI v1 エンドポイントでは、日付付きの `api-version` クエリパラメーターは不要です。以前の `AzureOpenAI` クライアントでは必要になるため、アプリケーションで使う API 世代に従ってください。

## デプロイパターン

### パターン1：単一リージョンへのデプロイ

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-4.1-mini
```

最適な用途：
- 開発とテスト
- 単一市場向けアプリケーション
- コストの最適化

### パターン2：複数リージョンへのデプロイ

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

省略されているアカウントのプロパティ/では SKU の指定が必要です。この断片は、そのままではデプロイできません。各アカウントにモデルをデプロイし、ルーティング、/フェールオーバー、データ所在地の制御は別途実装してください。

最適な用途：
- グローバルアプリケーション
- 高可用性の要件
- 負荷分散

### パターン3：ハイブリッドデプロイ

Microsoft Foundry Models と他の AI サービスを組み合わせます。

以下の断片では、名前と `location` が、含まれるテンプレート内で指定されていることを前提としています。

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## モデル管理

### バージョン管理

アプリケーションの構成または IaC でモデルのバージョンを管理します。この JSON は、 <strong>アプリケーションで定義する例</strong>, であり、組み込みの AZD モデルスキーマではありません。フォールバックは明示的に実装してデプロイする必要があります。

```json
{
  "models": {
    "chat": {
      "name": "gpt-4.1-mini",
      "version": "2025-04-14",
      "fallback": "gpt-4.1"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### モデルの更新

AZD フックを使って読み取り専用の可用性チェックを行い、その後 IaC を更新してプロビジョニングします。

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

実行する `azd up` <strong>フックの外で</strong> 変更したモデルインフラストラクチャを適用してコードをデプロイします。 `azd deploy` を `predeploy` フックから呼び出さないでください。同じフックが再帰的に起動します。 `azd deploy --timeout 1800` はアプリケーションのデプロイタイムアウトを延長するものであり、Bicep リソースは更新しません。

### A/B テスト

次のリソース例では、デプロイ名とキャパシティを選択しますが、作成するのは **1つの** デプロイであり、A/B テストではありません。実際に実験を行うには、異なる2つのデプロイリソースをプロビジョニングし、リクエストの一定割合をそれぞれにルーティングして、品質、レイテンシ、コストを比較します。次の値は `openAi` アカウントの例にあるものを前提とします。

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## 本番環境での考慮事項

### キャパシティ計画

使用パターンに基づいて必要なキャパシティを計算します。

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

予想される出力： `Required capacity: 9100 TPM`。1,000 TPM 単位のキャパシティでは、少なくとも `10`に切り上げてから、モデル固有の RPM とサービスのレート制限推定を確認します (（要求された出力予算を含む）)。このトークン需要の推定値は、スロットリングが発生しないことを保証するものではありません。

### 自動スケーリングの構成

Container Apps の自動スケーリングを構成します。

**部分的なリソース定義です。:** これらの `template.scale` 設定を、場所、マネージド環境、コンテナーイメージ、リソース、イングレスを含む完全な Container App にマージしてください。レプリカをスケーリングしても、モデルのクォータは増加しません。

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### コストの最適化

コスト管理を実装します。

**予算リソースの例です。:** を定義します `budgetStartDate` （UTC での当月初日） (例として `2026-11-01T00:00:00Z` このレビュー向けの値を使用しています)。開始日はサービスの現在の日付制約を満たす必要があります。予算アラートは遅延した請求データに基づいて通知するものであり、支出を停止するものではありません。

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## 監視と可観測性

### Application Insights との統合

AI ワークロードの監視を構成します。

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

このリソース断片では `applicationInsightsName`, `location`と既存の `logAnalyticsWorkspace`が指定されていることを前提としています。監視機能はプロビジョニングしますが、アプリケーションのインストルメント化やカスタムメトリックの作成は行いません。

### カスタムメトリック

AI 固有のメトリックを追跡します。

サポートされている [Azure Monitor OpenTelemetry ディストリビューション](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)を使用し、従来の `applicationinsights` Python SDK は使用しないでください。 `azure-monitor-opentelemetry`をインストールし、 `APPLICATIONINSIGHTS_CONNECTION_STRING`を構成して、起動時に一度だけ初期化します。

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

これは属性の出力例であり、実際のモデル呼び出しのインストルメント化ではありません。実際のリクエストをスパンでラップして処理時間を測定し、 `dependencies`/`traces` を Application Insights で確認してください。機密データを含むプロンプト、応答、キー、未加工の例外メッセージは送信しないでください。

### ヘルスチェック

AI サービスの正常性監視を実装します。

をインストールし、 `fastapi`, `uvicorn`, `httpx`と `azure-identity`を設定します。エンドポイントには/上記のデプロイ変数を設定し、呼び出し元に `Cognitive Services OpenAI User`を付与します。この <strong>準備完了プローブ</strong> は Entra ID を使用して Azure OpenAI v1 データプレーンにアクセスし、課金対象のモデル呼び出しを行います。 `uvicorn health:app` として保存した後、 `health.py`で実行してください。軽量なライブネスチェックは別途用意し、準備完了状態の結果をレート制限付きで/キャッシュしてください。アクセス制御なしにこのルートをパブリックに公開しないでください。

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 8,
                },
            )
        response.raise_for_status()
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

想定される結果： `GET /health/ai-models` は、構成済みのチャットデプロイが利用可能な場合に `200 {"status":"healthy"}` を返し、 `503` 上流の詳細情報は開示しません。デプロイの一覧表示は管理プレーンの操作であり、有効なデータプレーンのヘルスプローブではありません。

## 次のステップ

1. **次のガイドを確認してください： [Microsoft Foundry 統合ガイド](microsoft-foundry-integration.md)** サービス統合パターンを確認できます
2. **次のラボを完了してください： [AI ワークショップラボ](ai-workshop-lab.md)** 実践的な経験を積めます
3. **次を実装してください： [本番環境向け AI プラクティス](../chapter-08-production/production-ai-practices.md)** エンタープライズへのデプロイに備えられます
4. **次のガイドをご覧ください： [AI トラブルシューティングガイド](../chapter-07-troubleshooting/ai-troubleshooting.md)** 一般的な問題を確認できます

## リソース

- [Microsoft Foundry Models のモデル可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps のスケーリング](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI モデルのコスト最適化](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**章のナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第2章 - AI ファースト開発
- **⬅️ 前へ**: [AI エージェント](agents.md)
- **➡️ 次へ**: [AI ワークショップラボ](ai-workshop-lab.md)
- **🚀 次の章**: [第3章：構成](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->