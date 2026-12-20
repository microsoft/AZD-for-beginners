# Azure Developer CLI を使用した AI モデルのデプロイ

**章ナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第2章 - AI ファースト開発
- **⬅️ 前へ**: [AI エージェント](agents.md)
- **➡️ 次へ**: [AI ワークショップラボ](ai-workshop-lab.md)
- **🚀 次の章**: [第3章: 構成](../chapter-03-configuration/configuration.md)

このガイドでは、モデルの選択から本番環境へのデプロイパターンまで、AZD テンプレートを使用して AI モデルをデプロイする手順を包括的に説明します。

> **リリースレビュー (2026-11-04):** 関連する CLI の変更は、 `azd` `1.37.2`と照合して確認しました。モデルの可用性、バージョン、クォータは、リージョンとサブスクリプションによって異なります。 `azd deploy --timeout <seconds>` はサービスのデプロイ期間を制御するものであり、エージェントの有効化を保証するものではありません。以下を参照してください。 [最新のリリースノートと AI 移行ガイダンス](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **モデルの更新 (2026-12-10):** 以下の例では、カタログで GA が確認されたモデルを使用しています。
> 現在は GPT-4.1 バージョンとして表示されていない `Legacy`です。ライフサイクルを確認してください。 <strong>および</strong> SKU/デプロイの前に
> 毎回確認してください。レガシー、非推奨、提供終了のバージョンは除外してください。パスワードレスのプロジェクトと最新の v1 クライアントについては、
> を使用してください。
> [ローカルチャットのサンプル](../../examples/azure-openai-chat/README.md).

## 目次

- [モデル選択の戦略](#model-selection-strategy)
- [AI モデル向け AZD 構成](#azd-configuration-for-ai-models)
- [デプロイパターン](#deployment-patterns)
- [モデル管理](#model-management)
- [本番環境に関する考慮事項](#production-considerations)
- [監視と可観測性](#monitoring-and-observability)

## モデル選択の戦略

### Microsoft Foundry の Azure OpenAI モデル

ユースケースに適したモデルを選択してください。

Bicep でモデルのデプロイを宣言します (以下)任意の `services.*.config.AZURE_OPENAI_MODELS` 設定ではありません。AZD はこのような設定をモデルリソースの一覧として解釈しません。サービスの `project` はアプリケーションのソースを指し、 `infra/` ディレクトリを指すものではありません。

この例では `gpt-5.4-mini` バージョンを使用しています **`2026-03-17`**, `gpt-6.1-sol` バージョン
**`2026-09-29`**, および埋め込みモデルのバージョンを使用しています **`1`**. レビュー時点では、これらは次のように掲載されていました。
`GenerallyAvailable` プロビジョニングする前に、各モデルの正確なバージョンを
およびデプロイ SKU を、対象リージョンと/アカウントで確認してください。

### モデルのキャパシティ計画

| モデルの種類 | ユースケース | 参考トークン需要 | コストに関する考慮事項 |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | チャット、Q&A | 10,000～50,000 TPM | ワークロードのコストと品質をベンチマークする |
| gpt-6.1-sol | 複雑なタスク | 20,000～100,000 TPM | トークンコストに対する品質向上を評価する |
| text-embedding-3-large | 検索、RAG | 30,000～120,000 TPM | クエリだけでなく取り込み時のトラフィックも考慮する |
| Whisper | 音声テキスト変換 | 音声の長さとリクエスト制限を基に計画する | テキストモデルの TPM キャパシティ計算式を適用しない |

TPM は 1 分あたりのトークン数を意味します。ARM `sku.capacity` では **モデル/SKU 固有の単位が使用され、**,
生の TPM は使用されません。最新の推論
モデルで、1 単位が常に 1,000 TPM に相当すると仮定しないでください。単位あたりの TPM と RPM の両方を、
[クォータに関するドキュメント](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
これらは需要の参考範囲であり、サイジングの推奨値ではありません。

## AI モデル向け AZD 構成

### Bicep テンプレートの構成

Bicep テンプレートを使ってモデルのデプロイを作成します。

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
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

これはリソースグループをスコープとする **開発用インフラストラクチャの例であり、**, 完全な AZD アプリケーションテンプレートではありません。このアカウントではパブリックネットワークアクセスが許可され、呼び出し元には Entra ID の/RBAC 認証が必要です (`Cognitive Services OpenAI User` 。)本番環境では、第8章で説明するプライベートエンドポイント、DNS、アプリケーション接続が必要です。また AZD には、メインテンプレートの/パラメーターのマッピングとアプリケーションホストのリソースも必要です。デプロイ全体には、動作するサンプルを使用してください。

### 環境変数

アプリケーション環境を構成します。

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

これらはアプリケーションで定義する名前です。ホスト構成に接続してください。以下のヘルスチェックで使用する Azure OpenAI v1 エンドポイントでは、日付付きの `api-version` クエリパラメーターは不要です。以前の `AzureOpenAI` クライアントでは必要になるため、アプリケーションで使用している API 世代に従ってください。

## デプロイパターン

### パターン 1: 単一リージョンへのデプロイ

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

適した用途:
- 開発とテスト
- 単一市場向けアプリケーション
- コストの最適化

### パターン 2: マルチリージョンへのデプロイ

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

省略されているアカウントプロパティでは/SKU の指定が必要です。この断片はそのままではデプロイできません。各アカウントにモデルをデプロイし、ルーティング、/フェールオーバー、データ所在地の制御は別途実装してください。

適した用途:
- グローバルアプリケーション
- 高可用性が求められる場合
- 負荷分散

### パターン 3: ハイブリッドデプロイ

Microsoft Foundry Models を他の AI サービスと組み合わせます。

以下の断片では、名前と `location` が、これを含むテンプレートで指定されていることを前提としています。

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

アプリケーションの構成または IaC でモデルのバージョンを追跡します。この JSON は **アプリケーションで定義する例であり、**, AZD に組み込まれたモデルスキーマではありません。フォールバックは明示的に実装してデプロイする必要があります。

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### モデルの更新

AZD フックを使って読み取り専用の可用性チェックを実行し、その後 IaC を更新してプロビジョニングします。

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

実行して `azd up` <strong>フックの外で</strong> 変更されたモデルインフラストラクチャを適用し、コードをデプロイします。次は絶対に `azd deploy` から呼び出さないでください `predeploy` フックから呼び出すと、同じフックが再帰的に実行されます。 `azd deploy --timeout 1800` はアプリケーションのデプロイタイムアウトを延長するもので、Bicep リソースは更新しません。

### A/B テスト

以下の参考リソースはデプロイ名とキャパシティを選択しますが、作成するのは **1 つの** デプロイであり、A/B テストではありません。実際に実験するには、個別のデプロイリソースを 2 つプロビジョニングし、制御された割合のリクエストをそれぞれにルーティングして、品質、レイテンシ、コストを比較します。この例では、アカウントのサンプルにある `openAi` を前提としています。

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## 本番環境に関する考慮事項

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

予想される出力: `Required capacity: 9100 TPM`。選択したモデルの/SKU の
文書化された単位あたりの TPM で割り、切り上げて、RPM とサービスのレート制限の見積もりを確認します。
要求された出力予算も含めてください。この見積もりはスロットリングが発生しないことを保証するものではありません。

### 自動スケーリングの構成

Container Apps の自動スケーリングを構成します。

**部分的なリソース定義です。:** この `template.scale` 設定を、場所、マネージド環境、コンテナーイメージ、リソース、イングレスを含む完全な Container App にマージしてください。レプリカをスケーリングしても、モデルのクォータは増えません。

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

**参考用の予算リソースです。:** を定義してください。 `budgetStartDate` UTC での当月の初日を (たとえば `2026-11-01T00:00:00Z` 今回のレビュー用に)指定し、連絡先アドレスを置き換えてください。開始日は、サービスの現在の日付制約を満たす必要があります。予算アラートは遅延のある請求データに基づきます。支出を停止するものではありません。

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

### Application Insights の統合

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

このリソース断片では `applicationInsightsName`, `location`および既存の `logAnalyticsWorkspace`があることを前提としています。監視はプロビジョニングしますが、アプリケーションの計測やカスタムメトリックの作成は行いません。

### カスタムメトリック

AI 固有のメトリックを追跡します。

サポートされている [Azure Monitor OpenTelemetry ディストリビューション](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)を使用し、レガシーの `applicationinsights` Python SDK は使用しないでください。 `azure-monitor-opentelemetry`をインストールして、 `APPLICATIONINSIGHTS_CONNECTION_STRING`を構成し、起動時に一度だけ初期化してください。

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

これは属性の出力例であり、実際のモデル呼び出しの計測ではありません。実際のリクエストをスパンでラップして処理時間を測定し、 `dependencies`/`traces` を Application Insights で確認してください。プロンプト、応答、キー、機密データを含む未加工の例外メッセージを送信しないでください。

### ヘルスチェック

AI サービスの正常性監視を実装します。

をインストールし、 `fastapi`, `uvicorn`, `httpx`と `azure-identity`を設定します。エンドポイントには、上記の/デプロイ変数を設定し、呼び出し元に `Cognitive Services OpenAI User`を付与してください。この <strong>レディネスプローブ</strong> は Entra ID を使って Azure OpenAI v1 データプレーンにアクセスし、課金対象のモデル呼び出しを行います。 `uvicorn health:app` として保存した後、 `health.py`を指定して実行してください。軽量なライブネスチェックを別途用意し、レディネス結果を/レート制限しながらキャッシュしてください。また、アクセス制御なしにこのルートを公開しないでください。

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
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

想定される結果: `GET /health/ai-models` は、構成済みのチャットデプロイが使用可能な場合に `200 {"status":"healthy"}` を返し、そうでない場合は `503` を返します。上流の詳細は公開されません。デプロイの一覧表示は管理プレーンの操作であり、データプレーンの有効なヘルスプローブではありません。

## 次のステップ

1. **を確認する [Microsoft Foundry 統合ガイド](microsoft-foundry-integration.md)** サービス統合パターンについて
2. **を完了する [AI ワークショップラボ](ai-workshop-lab.md)** で実践的な経験を積む
3. **を実装する [本番環境向け AI プラクティス](../chapter-08-production/production-ai-practices.md)** エンタープライズへのデプロイに向けて
4. **を確認する [AI トラブルシューティングガイド](../chapter-07-troubleshooting/ai-troubleshooting.md)** 一般的な問題について

## リソース

- [Microsoft Foundry Models のモデル可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps のスケーリング](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI モデルのコスト最適化](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**章ナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第2章 - AI ファースト開発
- **⬅️ 前へ**: [AI エージェント](agents.md)
- **➡️ 次へ**: [AI ワークショップラボ](ai-workshop-lab.md)
- **🚀 次の章**: [第3章: 構成](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->