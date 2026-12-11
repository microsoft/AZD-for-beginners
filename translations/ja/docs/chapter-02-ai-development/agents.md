# Azure Developer CLI を使用した AI エージェント

**章のナビゲーション:**
- **📚 コースのホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第2章 - AIファースト開発
- **⬅️ 前へ**: [Microsoft Foundry の統合](microsoft-foundry-integration.md)
- **➡️ 次へ**: [AI モデルのデプロイ](ai-model-deployment.md)
- **🚀 上級**: [マルチエージェント ソリューション](../../examples/retail-scenario.md)

---

## はじめに

AI エージェントは、環境を認識し、判断を下し、特定の目標を達成するために行動を起こせる自律型プログラムです。プロンプトに応答するだけの単純なチャットボットとは異なり、エージェントには次のことができます。

- <strong>ツールを使う</strong> - API の呼び出し、データベースの検索、コードの実行
- <strong>計画と推論</strong> - 複雑なタスクを複数のステップに分解
- <strong>コンテキストから学習</strong> - メモリを保持し、動作を適応
- <strong>協調</strong> - 他のエージェントと連携 (マルチエージェント システム)

このガイドでは、Azure Developer CLI を使って Azure に AI エージェントをデプロイする方法を紹介します (azd).

会話コンテキストを使うことはモデルのトレーニングではありません。永続メモリ、アクセス制御、データ保持は、アプリケーションによって実装する必要があります/アプリケーションによって構成されます。

> **Foundry GA への更新 (2026-11-09):** 一般提供版をインストールしてください `microsoft.foundry` 1.0 バンドルは `azd >= 1.37.0`で利用できます。評価機能は別途インストールします。オプションのプレビュー機能や、以下のクラシック SDK の断片は、バンドルの発表によって GA に昇格したものではありません。このガイダンスは、稼働中の Azure デプロイではなく、 [GA 発表](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) とドキュメントに基づいています。

## 学習目標

このガイドを完了すると、次のことができるようになります。
- AI エージェントとは何か、チャットボットとどう異なるのかを理解する
- AZD を使って構築済みの AI エージェント テンプレートをデプロイする
- カスタム エージェント用に Foundry Agents を構成する
- 基本的なエージェント パターンを実装する (ツールの使用、RAG、マルチエージェント)
- デプロイしたエージェントを監視してデバッグする

## 学習成果

完了すると、次のことができるようになります。
- 1つのコマンドで AI エージェント アプリケーションを Azure にデプロイする
- エージェントのツールと機能を構成する
- 検索拡張生成を実装する (RAG) をエージェントと組み合わせる
- 複雑なワークフロー向けのマルチエージェント アーキテクチャを設計する
- エージェントのデプロイでよくある問題をトラブルシューティングする

---

## 🤖 エージェントはチャットボットとどう違うのか？

| 機能 | チャットボット | AI エージェント |
|---------|---------|----------|
| <strong>動作</strong> | プロンプトに応答する | 自律的に行動する |
| <strong>ツール</strong> | 検索またはツールを使う場合がある | 通常、目標指向のループでツールを使う |
| <strong>メモリ</strong> | アプリケーションによって異なる | 明示的に実装した場合に限り、永続メモリを使用 |
| <strong>計画</strong> | 単一の応答 | 複数ステップの推論 |
| <strong>協調</strong> | 単一の存在 | 他のエージェントと連携できる |

### 簡単な例え

- <strong>チャットボット</strong> = 案内デスクで質問に答える親切な人
- **AI エージェント** = 電話をかけたり、予定を予約したり、タスクを完了したりしてくれるパーソナル アシスタント

---

## 🚀 クイック スタート：最初のエージェントをデプロイする

次のいずれか1つを選び、 <strong>新しい空の作業ディレクトリ</strong>. 末尾の `.` はその場所に初期化します。明示的な保存先を指定しない場合、現在の AZD はテンプレート名のサブディレクトリを作成することがあり、シェルの現在のディレクトリは変更されません。各テンプレートの/環境は別々のディレクトリに配置してください。

以下の時間と/コストの範囲は参考値であり、検証済みの見積もりではありません。デプロイの前に、各サンプルの最新の前提条件、料金、モデル クォータ、オプションのサービスを確認してください。

### オプション1：Foundry Agents テンプレート (推奨)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**デプロイされるもの:** モデル、ツール、ホスティング、監視の各リソースは、サンプルの現在のインフラストラクチャと選択したオプションによって決まります。プロビジョニングの前に README と `infra/` を確認してください。すべてのエージェント テンプレートに Search や Web インターフェイスが含まれるとは限りません。

**所要時間:** ~15～20分
**コスト:** ~$100-150/月 (開発)

### オプション2：Prompty を使ったクリエイティブ ライティング エージェント

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**デプロイされるもの:** FastAPI/Azure OpenAI、Bing Grounding、Azure AI Search を使う Prompty のマルチエージェント ライティング サンプルです。以前の `agent-openai-python-prompty` リポジトリはこちらにリダイレクトされます。これは最小構成の Azure Functions 天気エージェント テンプレートではありません。ホスティング、モデル クォータ、Bing Grounding の前提条件については、最新の README に従ってください。

**所要時間:** ~10～15分
**コスト:** ~$50-100/月 (開発)

### オプション3：RAG チャット エージェント

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**デプロイされるもの:**
- ✅ Microsoft Foundry Models
- ✅ サンプル データを含む Azure AI Search
- ✅ ドキュメント処理パイプライン
- ✅ 引用付きチャット インターフェイス

**所要時間:** ~15～25分
**コスト:** ~$80-150/月 (開発)

### オプション4：GA Foundry バンドルを使ったホステッド エージェント

基本的な Python Agent Framework Responses API サンプルについては、 [ホステッド エージェントの完全なチュートリアル](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) を利用してください。このコード デプロイ方式には、Python 3.13 以降、最新の uv、Foundry のアクセス許可、リージョンごとのモデル クォータが必要です。Azure CLI の資格情報を使う場合は、ローカル SDK 呼び出しを別途認証してください。

```bash
azd auth login
azd ext install microsoft.foundry
```

空のディレクトリで、サンプルを初期化します。

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

新規または既存のプロジェクトを選択し、 `azure.yaml`を確認して、 `azd provision`を実行します。 `azd ai agent run` を使って Agent Inspector を開き、同じディレクトリで別のターミナルから `azd ai agent invoke --local "Explain how this agent is hosted."`を実行します。ローカルで検証した後、 `azd deploy` と `azd ai agent invoke "Explain how this agent is hosted."` を使ってデプロイ後の応答を比較します。Foundry はアップロードされたソースをリモートでビルドするため、ローカルでのコンテナー ビルドは不要です。

**使用する場面 `azd ai agent init` と `azd init --template`:**

| アプローチ | 最適な用途 | 仕組み |
|----------|----------|------|
| `azd init --template` | 動作するサンプル アプリから開始する | コードとインフラストラクチャを含むテンプレート リポジトリ全体を複製する |
| `azd ai agent init --template` | 最新の Foundry エージェント プロジェクトを採用する | を使用する `azure.yaml` プロジェクト ドキュメントとその定義 |

> **ヒント:** オプション1～3は完全なアプリケーション テンプレートから始めます。オプション4では GA のホステッド エージェント ワークフローを学びます。どちらの初期化コマンドも、レガシー エージェント マニフェストを自動的に移行しません。既存のプロジェクトにエージェント定義を直接追加するには、 [初期化と移行に関するガイダンス](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

インストール `azure.ai.evaluations` して、テスト データを生成・確認し、/評価基準を構成して、 `azd ai eval`を使って実行します。最適化では互換性のある評価を再利用できます。候補を確認してから明示的にデプロイしてください。 [評価ワークフロー](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) および [最適化の移行](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) に従ってから、古いサンプルを再利用してください。クリーンアップについては、既存の Foundry プロジェクトを再利用した場合、リソースは `azd down`の後も残ります。新規作成したプロジェクトでは、リソース グループが削除されます。 [チュートリアルのクリーンアップ手順](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ エージェント アーキテクチャのパターン

### パターン1：ツールを使う単一エージェント

最もシンプルなエージェント パターンです。複数のツールを使えるエージェントを1つ使用します。

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**最適な用途:**
- カスタマー サポート ボット
- リサーチ アシスタント
- データ分析エージェント

**関連するアプリケーション サンプル:** `azure-search-openai-demo` では、汎用的な任意ツールのエージェント ループではなく、RAG を紹介しています。

### パターン2：RAG エージェント (検索拡張生成)

応答を生成する前に、関連ドキュメントを検索するエージェントです。

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**最適な用途:**
- 企業のナレッジ ベース
- ドキュメントに関する質疑応答システム
- コンプライアンスと法務の調査

**AZD テンプレート:** `azure-search-openai-demo`

### パターン3：マルチエージェント システム

複数の専門エージェントが連携して、複雑なタスクに取り組みます。

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**最適な用途:**
- 複雑なコンテンツの生成
- 複数ステップのワークフロー
- 異なる専門知識が必要なタスク

**詳細を見る:** [マルチエージェントの連携パターン](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ エージェント ツールの構成

エージェントはツールを使うことで強力になります。一般的なツールを構成する方法を紹介します。

### Foundry Agents でのツール構成

この **クラシック Agent Service SDK の断片** は `azure-ai-projects==1.0.0` と `azure-ai-agents==1.1.0` を対象にしています `azure-identity`。これは、新しいバージョン管理されたエージェントの/Responses API（現在の一部の Foundry テンプレートで使用）でも、 `azure.ai.agents` AZD 拡張機能 (（別のパッケージ）)でもありません。これらの API 世代を混在させないでください。 `PROJECT_ENDPOINT` はクラシック Foundry プロジェクトのエンドポイントに設定し、 `MODEL_DEPLOYMENT_NAME` は既存のサポート対象モデルのデプロイに設定します。ローカルで `az login` を使って認証し、必要なプロジェクトのアクセス許可を付与してください。

```python
# agent_config.py
import os
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool
from azure.identity import DefaultAzureCredential

def search_knowledge_base(query: str) -> str:
    """Search the demonstration knowledge base.

    :param query: Search text.
    :return: Matching demonstration information.
    """
    # Local fixture only, not a production search implementation.
    return "Demo policy: returns are accepted within 30 days."

project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
search_tool = FunctionTool(functions={search_knowledge_base})
project_client.agents.enable_auto_function_calls(search_tool)
agent = project_client.agents.create_agent(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    name="Support Agent",
    instructions="Use search_knowledge_base for policy questions. Label results as demo data.",
    tools=search_tool.definitions,
)
```

関数スキーマを登録しても、サービス上で Python が実行されるわけではありません。この SDK では、 `enable_auto_function_calls` に加えて `agents.runs.create_and_process(...)` を使い、登録済みのコールバックをクライアント プロセス内で実行します。 [リリース済みの SDK サンプル](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)を参照してください。使用後はクライアントを閉じ、デモ用のエージェントと/スレッドを削除してください。

### 環境構成

以下の名前は **説明用のカスタム テンプレート入力値であり、**, 組み込みの AZD スイッチではありません。まず各値を `infra/main.parameters.json`、インフラストラクチャ、アプリケーション コードに反映してください。 `azd env set` だけでは、エージェントのツールや指示は変更されません。

```bash
# Set up agent-specific environment variables
azd env set AZURE_OPENAI_MODEL "gpt-4.1"
azd env set AGENT_INSTRUCTIONS "You are a helpful assistant..."
azd env set ENABLE_CODE_INTERPRETER "true"
azd env set ENABLE_FILE_SEARCH "true"

# Apply wired infrastructure and application changes
azd up
```

---

## 📊 エージェントの監視

### Application Insights の統合

選択したテンプレートが Application Insights をプロビジョニングし、インストルメンテーションを構成している場合：

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### 追跡する主なメトリック

| メトリック | 説明 | 目標 |
|--------|-------------|--------|
| 応答レイテンシ | 応答の生成にかかる時間 | < 5秒未満 |
| トークン使用量 | リクエストあたりのトークン数 | コストを監視 |
| ツール呼び出し成功率 | 成功したツール実行の割合 | > 95% |
| エラー率 | 失敗したエージェント リクエスト | < 1% |
| ユーザー満足度 | フィードバック スコア | > 4.0/5.0 |

### エージェントのカスタム ログ記録

```python
import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

# Configure Azure Monitor with OpenTelemetry
configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)

tracer = trace.get_tracer(__name__)

def log_agent_interaction(user_query, agent_response, tools_used, latency_ms):
    with tracer.start_as_current_span("agent_interaction") as span:
        span.set_attributes({
            "query_length": len(user_query),  # Do not log raw prompts or personal data
            "response_length": len(agent_response),
            "tools_used": tools_used,
            "latency_ms": latency_ms
        })
```

> **注:** 必要なパッケージをインストールします。 `pip install azure-monitor-opentelemetry`。OpenTelemetry の依存関係も含まれます。インポートの名前空間と同じ名前のパッケージをインストールする必要はありません。 `opentelemetry`.

---

## 💰 コストに関する考慮事項

### パターン別の月額費用の概算

これらは計画用の参考範囲であり、見積もりや支出上限ではありません。リージョン、モデルのトークン数、Search の/コンピューティング SKU、ツール セッション、ストレージ、トラフィックによって、これらの範囲を超える場合があります。デプロイ前に、サンプルのコストに関するガイダンスと Azure の料金を確認してください。 `azd up`.

| パターン | 開発環境 | 本番環境 |
|---------|-----------------|------------|
| 単一エージェント | $50-100 | $200-500 |
| RAG エージェント | $80-150 | $300-800 |
| マルチエージェント (2～3個のエージェント) | $150-300 | $500-1,500 |
| エンタープライズ向けマルチエージェント | $300-500 | $1,500-5,000+ |

### コストを最適化するヒント

1. **単純なタスクには gpt-4.1-mini を使う** (テンプレートがこの入力を使用する場合に限る)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **安全な反復クエリには、スコープを限定したキャッシュを実装する.** キャッシュ キーには、テナント、/ユーザー認可、モデルのデプロイ、指示、検索バージョンを含め、有効期限を設定してください。プロセス全体で共有されるクエリのみのキャッシュを介して、プライベートな会話の応答を共有しないでください。SDK のエージェント オブジェクトには汎用の `agent.run()` メソッドはありません。

3. <strong>実行ごとにトークン数の上限を設定する</strong>
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **使用していないときに、対象となる Container Apps をゼロにスケールする**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   次を使ってインフラストラクチャの変更を適用します。 `azd provision` または `azd up`。ゼロへのスケールには適切なトリガーが必要です。また、Search、ストレージ、モデルの/ツールの料金は停止しません。

---

## 🔧 エージェントのトラブルシューティング

### よくある問題と解決策

<details>
<summary><strong>❌ エージェントがツール呼び出しに応答しない</strong></summary>

```bash
# Inspect the application deployment (not the agent's registered tools)
azd show

# Verify OpenAI deployment
az cognitiveservices account deployment list \
  --name $AZURE_OPENAI_NAME \
  --resource-group $RG_NAME

# Check agent logs
azd monitor --logs
```

**よくある原因:**
- ツール関数のシグネチャが一致しない
- 必要なアクセス許可がない
- API エンドポイントにアクセスできない
</details>

<details>
<summary><strong>❌ エージェントの応答が遅い</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**最適化のヒント:**
- ストリーミング応答を使う
- 応答キャッシュを実装する
- コンテキスト ウィンドウのサイズを小さくする
</details>

<details>
<summary><strong>❌ エージェントが誤った情報や幻覚を含む情報を返す</strong></summary>

```python
# Improve with better system prompts
instructions = """
You are a helpful assistant. IMPORTANT:
- Only answer based on provided context
- If you don't know, say "I don't know"
- Always cite your sources
- Never make up information
"""

# Use these instructions in the agent definition.
# For classic file search, first upload/index documents in a vector store,
# then use FileSearchTool(vector_store_ids=[...]) and pass both its
# .definitions and .resources when creating the agent.
```
指示と検索はリスクを減らしますが、事実に基づいた回答を保証するものではありません。既知の回答と照らし合わせて、根拠のある質問と範囲外の質問を評価してください。
</details>

<details>
<summary><strong>❌ トークン上限超過エラー</strong></summary>

```python
# Implement context window management
def truncate_context(messages, max_tokens=8000, model="gpt-4.1"):
    """Approximate content-only budget for objects with .content strings."""
    import tiktoken
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    truncated = []
    
    for msg in reversed(messages):
        msg_tokens = len(encoding.encode(msg.content))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens
    
    return truncated
```
このヘルパーでは、ロール、/ツール スキーマ、システム指示、画像トークン、プロトコルのオーバーヘッドは考慮されません。それらと生成結果のための領域を確保してください。ツール呼び出しと/結果のペアを分割したり、必須のシステム指示を破棄したりしないでください。 `tiktoken` は別途インストールしてください。これは汎用のコンテキスト ウィンドウ検証ツールではありません。
</details>

---

## 🎓 実践演習

### 演習1：基本的なエージェントをデプロイする (20分)

**目標:** AZD を使って最初の AI エージェントをデプロイする

```bash
# Step 1: Initialize template
azd init --template get-started-with-ai-agents .

# Step 2: Login to Azure
azd auth login
# If you work across tenants, add --tenant-id <tenant-id>

# Step 3: Deploy
azd up

# Step 4: Test the agent
# Expected output after deployment:
#   Deployment Complete!
#   Endpoint: https://<app-name>.<region>.azurecontainerapps.io
# Open the URL shown in the output and try asking a question

# Step 5: View monitoring
azd monitor --overview

# Step 6: Review the listed resources and confirm cleanup
azd down
```

**成功基準:**
- [ ] エージェントが質問に応答する
- [ ] `azd monitor` を介して監視ダッシュボードにアクセスできる
- [ ] リソースが正常にクリーンアップされる

### 演習 2: カスタムツールを追加する (30 分)

**目標:** カスタムツールを使ってエージェントを拡張する

**開始点:** 異なる SDK 世代の任意のテンプレートではなく、[ツールの構成](#tool-configuration-in-foundry-agents)にあるクラシック SDK クライアントを使用します。

1. この決定論的なフィクスチャを `agent_config.py` に追加します:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. 検索ツールの登録および作成ブロックを次の内容に置き換えます:
   ```python
   weather_tool = FunctionTool(functions={get_weather})
   project_client.agents.enable_auto_function_calls(weather_tool)
   agent = project_client.agents.create_agent(
       model=os.environ["MODEL_DEPLOYMENT_NAME"],
       name="Weather Agent",
       instructions="Call get_weather for weather questions; explain that it returns demo data.",
       tools=weather_tool.definitions,
   )
   thread = project_client.agents.threads.create()
   try:
       project_client.agents.messages.create(
           thread_id=thread.id, role="user", content="Use get_weather for Seattle."
       )
       run = project_client.agents.runs.create_and_process(
           thread_id=thread.id, agent_id=agent.id
       )
       if run.status != "completed":
           raise RuntimeError(f"Run status: {run.status}; error: {run.last_error}")
       for message in project_client.agents.messages.list(thread_id=thread.id):
           for text in message.text_messages:
               print(text.text.value)
   finally:
       project_client.agents.threads.delete(thread.id)
       project_client.agents.delete_agent(agent.id)
       project_client.close()
   ```
3. ローカルで実行します (既存の Azure プロジェクトを呼び出し、モデルの利用料金が発生します):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**成功基準:**
- [ ] エージェントが天気に関するクエリを認識する
- [ ] ツールが正しく呼び出される
- [ ] 応答に天気情報が含まれる

### 演習 3: RAG エージェントを構築する (45 分)

**目標:** ドキュメントから質問に回答するエージェントを作成する

```bash
# Step 1: Deploy RAG template
azd init --template azure-search-openai-demo .
azd up

# Step 2: Upload your documents
# For the sample's local ingestion path, place supported files in data/.
# Run from the sample root after following its Python environment setup:
./scripts/prepdocs.sh
# Windows PowerShell equivalent: .\\scripts\\prepdocs.ps1

# Step 3: Test with domain-specific questions
# Open the web app URL from the azd up output
# Ask questions about your uploaded documents
# Responses should include citation references like [doc.pdf]
```

**成功基準:**
- [ ] エージェントがアップロードされたドキュメントに基づいて回答する
- [ ] 応答に引用が含まれる
- [ ] 範囲外のテスト質問に対し、裏付けのない主張をせずに対応できる (今後のすべての質問に対する保証ではありません)

`USE_CLOUD_INGESTION=true` の場合は、サンプルのクラウド取り込み/アップロードのワークフローを代わりに使用してください。ローカルのラッパーでは意図的に取り込みをスキップします。テスト後、RAG 環境で `azd down` を実行し、削除対象のリソースを確認してください。

---

## 📚 次のステップ

AI エージェントについて理解できたので、次の高度なトピックを確認してください:

| トピック | 説明 | リンク |
|-------|-------------|------|
| **マルチエージェント システム** | 複数のエージェントが連携するシステムを構築する | [小売マルチエージェントの例](../../examples/retail-scenario.md) |
| <strong>調整パターン</strong> | オーケストレーションと通信のパターンを学ぶ | [調整パターン](../chapter-06-pre-deployment/coordination-patterns.md) |
| <strong>本番環境へのデプロイ</strong> | エンタープライズ対応のエージェントのデプロイ | [本番環境での AI の実践](../chapter-08-production/production-ai-practices.md) |
| <strong>エージェントの評価</strong> | エージェントのパフォーマンスをテストして評価する | [AI のトラブルシューティング](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI ワークショップ ラボ** | 実践: AI ソリューションを AZD 対応にする | [AI ワークショップ ラボ](ai-workshop-lab.md) |

---

## 📖 その他のリソース

### 公式ドキュメント
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service クイックスタート](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### エージェント向け AZD テンプレート
- [AI エージェントを使い始める](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty を使ったクリエイティブ ライティング エージェント](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI デモ](https://github.com/Azure-Samples/azure-search-openai-demo)

### コミュニティ リソース
- [Awesome AZD - エージェント テンプレート](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### エディター向けエージェント スキル
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot、Cursor、またはサポート対象の任意のエージェントに、Azure 開発向けの再利用可能な AI エージェント スキルをインストールします。[Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai)、[Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry)、[デプロイ](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)、[診断](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics)向けのスキルが含まれます:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [Microsoft Foundry の統合](microsoft-foundry-integration.md)
- <strong>次のレッスン</strong>: [AI モデルのデプロイ](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->