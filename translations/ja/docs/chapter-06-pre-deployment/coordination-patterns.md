# マルチエージェントの協調パターン

⏱️ <strong>所要時間</strong>: 読了まで60～75分、実装には数時間 | 💰 <strong>推定費用</strong>: ワークロードによって異なる | ⭐ <strong>難易度</strong>: 上級

**📚 学習の流れ:**
- ← 前へ： [キャパシティプランニング](capacity-planning.md) - リソースのサイジングとスケーリング戦略
- 🎯 <strong>現在の学習項目</strong>: マルチエージェントの協調パターン (オーケストレーション、通信、状態管理)
- 次へ： [SKUの選択](sku-selection.md) - 適切なAzureサービスの選択
- 🏠 [コースホーム](../../README.md)

---

## 学習内容

このレッスンを完了すると、次のことができるようになります。
- 理解する <strong>マルチエージェントアーキテクチャ</strong> のパターンと使いどころ
- 実装する <strong>オーケストレーションパターン</strong> (集中型、分散型、階層型)
- 設計する <strong>エージェント間通信</strong> 戦略 (同期型、非同期型、イベント駆動型)
- 管理する <strong>共有状態</strong> 分散エージェント間の
- デプロイする <strong>マルチエージェントシステム</strong> AZDを使用してAzureに
- 適用する <strong>協調パターン</strong> 実際のAIシナリオに
- 分散エージェントシステムを監視し、デバッグする

## マルチエージェントの協調が重要な理由

### 進化：単一エージェントからマルチエージェントへ

**単一エージェント (シンプル):**
```
User → Agent → Response
```
- ✅ 理解や実装が簡単
- ✅ 単純なタスクなら高速
- ❌ 単一モデルの能力に制限される
- ❌ 複雑なタスクを並列化できない
- ❌ 専門化できない

**マルチエージェントシステム (高度):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ 特定のタスクに特化したエージェント
- ✅ 並列実行による高速化
- ✅ モジュール化され、保守しやすい
- ✅ 複雑なワークフローにより適している
- ⚠️ 協調ロジックが必要

<strong>たとえ</strong>: 単一エージェントは、すべての作業を一人でこなす人のようなものです。マルチエージェントは、それぞれが専門スキルを持つメンバーで構成されたチームのようなものです (研究者、コーダー、レビュアー、ライターが) 協力して作業します。

---

## 主要な協調パターン

### パターン1：逐次協調 (責任連鎖)

<strong>使用する場面</strong>: 各エージェントが前の出力を基に作業し、タスクを特定の順序で完了する必要がある場合。

```mermaid
sequenceDiagram
    participant User
    participant Orchestrator
    participant Agent1 as Research Agent
    participant Agent2 as Writer Agent
    participant Agent3 as Editor Agent
    
    User->>Orchestrator: "Write article about AI"
    Orchestrator->>Agent1: Research topic
    Agent1-->>Orchestrator: Research results
    Orchestrator->>Agent2: Write draft (using research)
    Agent2-->>Orchestrator: Draft article
    Orchestrator->>Agent3: Edit and improve
    Agent3-->>Orchestrator: Final article
    Orchestrator-->>User: Polished article
    
    Note over User,Agent3: Sequential: Each step waits for previous
```

**メリット:**
- ✅ データフローが明確
- ✅ デバッグが容易
- ✅ 実行順序が予測可能

**制約:**
- ❌ 低速 (並列処理なし)
- ❌ 1つの障害で連鎖全体が停止する
- ❌ 相互依存するタスクを処理できない

**使用例:**
- コンテンツ作成パイプライン (調査 → 執筆 → 編集 → 公開)
- コード生成 (計画 → 実装 → テスト → デプロイ)
- レポート生成 (データ収集 → 分析 → 可視化 → 要約)

---

### パターン2：並列協調 (ファンアウト/ファンイン)

<strong>使用する場面</strong>: 独立したタスクを同時に実行でき、最後に結果をまとめる場合。

```mermaid
graph TB
    User[User Request]
    Orchestrator[Orchestrator]
    Agent1[Analysis Agent]
    Agent2[Research Agent]
    Agent3[Data Agent]
    Aggregator[Result Aggregator]
    Response[Combined Response]
    
    User --> Orchestrator
    Orchestrator --> Agent1
    Orchestrator --> Agent2
    Orchestrator --> Agent3
    Agent1 --> Aggregator
    Agent2 --> Aggregator
    Agent3 --> Aggregator
    Aggregator --> Response
    
    style Orchestrator fill:#2196F3,stroke:#1976D2,stroke-width:3px,color:#fff
    style Aggregator fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**メリット:**
- ✅ 高速 (並列実行)
- ✅ 耐障害性 (部分的な結果を許容できる)
- ✅ 水平方向にスケーリング可能

**制約:**
- ⚠️ 結果の到着順が前後する場合がある
- ⚠️ 集約ロジックが必要
- ⚠️ 状態管理が複雑

**使用例:**
- 複数の情報源からのデータ収集 (API + データベース + Webスクレイピング)
- 競合分析 (複数のモデルで解決策を生成し、最適なものを選択)
- 翻訳サービス (複数の言語に同時に翻訳)

---

### パターン3：階層型協調 (マネージャー・ワーカー)

<strong>使用する場面</strong>: サブタスクを含む複雑なワークフローで、作業の委任が必要な場合。

```mermaid
graph TB
    Master[Master Orchestrator]
    Manager1[Research Manager]
    Manager2[Content Manager]
    W1[Web Scraper]
    W2[Paper Analyzer]
    W3[Writer]
    W4[Editor]
    
    Master --> Manager1
    Master --> Manager2
    Manager1 --> W1
    Manager1 --> W2
    Manager2 --> W3
    Manager2 --> W4
    
    style Master fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style Manager1 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style Manager2 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
```

**メリット:**
- ✅ 複雑なワークフローに対応
- ✅ モジュール化され、保守しやすい
- ✅ 責任範囲が明確

**制約:**
- ⚠️ アーキテクチャがより複雑
- ⚠️ レイテンシが増加 (複数の協調レイヤー)
- ⚠️ 高度なオーケストレーションが必要

**使用例:**
- エンタープライズ文書処理 (分類 → ルーティング → 処理 → アーカイブ)
- 多段階データパイプライン (取り込み → クレンジング → 変換 → 分析 → レポート)
- 複雑な自動化ワークフロー (計画 → リソース割り当て → 実行 → 監視)

---

### パターン4：イベント駆動型協調 (パブリッシュ／サブスクライブ)

<strong>使用する場面</strong>: エージェントがイベントに応じて動作する必要があり、疎結合が望ましい場合。

```mermaid
sequenceDiagram
    participant Agent1 as Data Collector
    participant EventBus as Azure Service Bus
    participant Agent2 as Analyzer
    participant Agent3 as Notifier
    participant Agent4 as Archiver
    
    Agent1->>EventBus: Publish "DataReceived" event
    EventBus->>Agent2: Subscribe: Analyze data
    EventBus->>Agent3: Subscribe: Send notification
    EventBus->>Agent4: Subscribe: Archive data
    
    Note over Agent1,Agent4: All subscribers process independently
    
    Agent2->>EventBus: Publish "AnalysisComplete" event
    EventBus->>Agent3: Subscribe: Send analysis report
```

**メリット:**
- ✅ エージェント間の疎結合
- ✅ 新しいエージェントを簡単に追加できる (サブスクライブするだけ)
- ✅ 非同期処理
- ✅ 回復性 (メッセージの永続化)

**制約:**
- ⚠️ 結果整合性
- ⚠️ デバッグが複雑
- ⚠️ メッセージ順序の課題

**使用例:**
- リアルタイム監視システム (アラート、ダッシュボード、ログ)
- マルチチャネル通知 (メール、SMS、プッシュ通知、Slack)
- データ処理パイプライン (同じデータを複数のコンシューマーが処理)

---

### パターン5：合意形成型協調 (投票/クォーラム)

<strong>使用する場面</strong>: 処理を進める前に複数のエージェントの合意が必要な場合。

```mermaid
graph TB
    Input[Input Task]
    Agent1[Agent 1: gpt-4.1]
    Agent2[Agent 2: Claude]
    Agent3[Agent 3: Gemini]
    Voter[Consensus Voter]
    Output[Agreed Output]
    
    Input --> Agent1
    Input --> Agent2
    Input --> Agent3
    Agent1 --> Voter
    Agent2 --> Voter
    Agent3 --> Voter
    Voter --> Output
    
    style Voter fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
```

**メリット:**
- ✅ 精度の向上 (複数の意見)
- ✅ 耐障害性 (少数の障害は許容可能)
- ✅ 品質保証を組み込み済み

**制約:**
- ❌ コストが高い (複数回のモデル呼び出し)
- ❌ 低速 (すべてのエージェントを待つ)
- ⚠️ 意見の不一致への対処が必要

**使用例:**
- コンテンツモデレーション (複数のモデルでコンテンツをレビュー)
- コードレビュー (複数のリンター/静的解析ツール)
- 医療診断 (複数のAIモデルと専門家による検証)

---

## アーキテクチャの概要

### Azure上の完全なマルチエージェントシステム

```mermaid
graph TB
    User[User/API Client]
    APIM[Azure API Management]
    Orchestrator[Orchestrator Service<br/>Container App]
    ServiceBus[Azure Service Bus<br/>Queues / Topics]
    
    Agent1[Research Agent<br/>Container App]
    Agent2[Writer Agent<br/>Container App]
    Agent3[Analyst Agent<br/>Container App]
    Agent4[Reviewer Agent<br/>Container App]
    
    CosmosDB[(Cosmos DB<br/>Shared State)]
    Storage[Azure Storage<br/>Artifacts]
    AppInsights[Application Insights<br/>Monitoring]
    
    User --> APIM
    APIM --> Orchestrator
    
    Orchestrator --> ServiceBus
    ServiceBus --> Agent1
    ServiceBus --> Agent2
    ServiceBus --> Agent3
    ServiceBus --> Agent4
    
    Agent1 --> CosmosDB
    Agent2 --> CosmosDB
    Agent3 --> CosmosDB
    Agent4 --> CosmosDB
    
    Agent1 --> Storage
    Agent2 --> Storage
    Agent3 --> Storage
    Agent4 --> Storage
    
    Orchestrator -.-> AppInsights
    Agent1 -.-> AppInsights
    Agent2 -.-> AppInsights
    Agent3 -.-> AppInsights
    Agent4 -.-> AppInsights
    
    style Orchestrator fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style ServiceBus fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
    style CosmosDB fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**主要コンポーネント:**

| コンポーネント | 目的 | Azureサービス |
|-----------|---------|---------------|
| **APIゲートウェイ** | エントリポイント、レート制限、認証 | API Management |
| <strong>オーケストレーター</strong> | エージェントのワークフローを調整 | Container Apps |
| <strong>メッセージキュー</strong> | 非同期通信 | Service Bus / Event Hubs |
| <strong>エージェント</strong> | 専門化されたAIワーカー | Container Apps / Functions |
| <strong>状態ストア</strong> | 共有状態、タスク追跡 | Cosmos DB |
| <strong>成果物ストレージ</strong> | ドキュメント、結果、ログ | Blob Storage |
| <strong>監視</strong> | 分散トレース、ログ | Application Insights |

Service Busのキュー、/トピック、Event Hubsはそれぞれ異なる配信方式と/利用モデルを持つ別々のサービスです。Event Hubsは、以下のService Busワーカーコードの代替としてそのまま使えるものではありません。並列処理、永続化されたメッセージ、モデル投票だけでは、耐障害性や精度の向上は保証されません。

---

## 前提条件

### 必要なツール

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher

# Verify Docker (for local testing)
docker --version
# ✅ Expected: Docker version 20.10 or higher
```

### Azureの要件

- 有効なAzureサブスクリプション
- 次のリソースを作成する権限：
  - Container Apps
  - Service Bus名前空間
  - Cosmos DBアカウント
  - ストレージアカウント
  - Application Insights

### 必要な知識

次の項目を完了している必要があります：
- [構成管理](../chapter-03-configuration/configuration.md)
- [認証とセキュリティ](../chapter-03-configuration/authsecurity.md)
- [マイクロサービスの例](../../../../examples/microservices)

---

## 実装ガイド

> **デプロイ可能なラボではなく、設計の断片:** プロジェクトツリーと `File:` 以下のラベルは、自分のプロジェクトで作成するファイルを示しています。このリポジトリには、完全な `multi-agent-system` アプリケーションは含まれていません。不足しているものには、main、/パラメータテンプレート、Container Apps環境、/レジストリ、Dockerfileと依存関係ロックファイル、Cosmosデータベースの/コンテナー設定、モデルのデプロイ、ID/ロールの構成、スケーリング規則、並列ワーカー用/キューなどがあります。これらのファイルが `azd init` 生成されることや、スニペットを変更せずに `azd up` デプロイできることを期待しないでください。実行可能な出発点として、 [マルチエージェントの基礎](../chapter-05-multi-agent/multi-agent-basics.md).

**実行環境の前提:** Python 3.10以降、 `azure-servicebus`, `azure-cosmos`, `openai`、Flask、および (監視用) `azure-monitor-opentelemetry`を各サービスイメージのPythonインポートパスに含めてください。Cosmosの `shared` コンテナーは、パーティションキー `agent-state/tasks` を使ってあらかじめ作成しておく必要があります。キーを使った接続は、これらの断片を簡潔にするためのものであり、本番環境で推奨する方法ではありません。Service Busでは、適切な範囲に限定した `/id`、Cosmos、/OpenAIのデータプレーンロールを持つマネージドIDを優先してください。キーを出力やログに含めないでください。/OpenAIのデータプレーンロールを使ってください。キーを出力やログに含めないでください。

Service Busのメッセージ配信は **少なくとも1回**. タスクとステップごとに冪等性を永続化し、 <strong>状態には</strong>, 楽観的同時実行制御を使用してください。 (ETag) を使って状態を読み取り、/変更して/書き戻し、長時間の処理中はメッセージロックを更新します。以下の簡易状態マネージャーは逐次処理専用で、本番環境向けのこれらの保証は実装していません。

### プロジェクト構成

```
multi-agent-system/
├── azure.yaml                    # AZD configuration
├── infra/
│   ├── main.bicep               # Main infrastructure
│   ├── core/
│   │   ├── servicebus.bicep     # Message queue
│   │   ├── cosmos.bicep         # State store
│   │   ├── storage.bicep        # Artifact storage
│   │   └── monitoring.bicep     # Application Insights
│   └── app/
│       ├── orchestrator.bicep   # Orchestrator service
│       └── agent.bicep          # Agent template
└── src/
    ├── orchestrator/            # Orchestration logic
    │   ├── app.py
    │   ├── workflows.py
    │   └── Dockerfile
    ├── agents/
    │   ├── research/            # Research agent
    │   ├── writer/              # Writer agent
    │   ├── analyst/             # Analyst agent
    │   └── reviewer/            # Reviewer agent
    └── shared/
        ├── state_manager.py     # Shared state logic
        └── message_handler.py   # Message handling
```

---

## レッスン1：逐次協調パターン

### 実装：コンテンツ作成パイプライン

逐次パイプラインを設計します。調査 → 執筆 → 編集。公開はこの例の対象外です。

### 1. AZDの構成

**ファイル： `azure.yaml`**

```yaml
name: content-pipeline
metadata:
  template: multi-agent-sequential@1.0.0

services:
  orchestrator:
    project: ./src/orchestrator
    language: python
    host: containerapp
  
  research-agent:
    project: ./src/agents/research
    language: python
    host: containerapp
  
  writer-agent:
    project: ./src/agents/writer
    language: python
    host: containerapp
  
  editor-agent:
    project: ./src/agents/editor
    language: python
    host: containerapp
```

### 2. インフラストラクチャ：協調用Service Bus

**ファイル： `infra/core/servicebus.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource serviceBusNamespace 'Microsoft.ServiceBus/namespaces@2022-10-01-preview' = {
  name: name
  location: location
  tags: tags
  sku: {
    name: 'Standard'
    tier: 'Standard'
  }
  properties: {
    minimumTlsVersion: '1.2'
  }
}

// Queue for orchestrator → research agent
resource researchQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'research-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
    deadLetteringOnMessageExpiration: true
  }
}

// Queue for research agent → writer agent
resource writerQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'writer-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

// Queue for writer agent → editor agent
resource editorQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'editor-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

output namespace string = serviceBusNamespace.name
// Do not output RootManageSharedAccessKey. Resolve scoped credentials
// securely or use managed identity in the application and scale rules.
```

### 3. 共有状態マネージャー

**ファイル： `src/shared/state_manager.py`**

```python
from azure.cosmos import CosmosClient, PartitionKey
from datetime import datetime, timezone
import os

class StateManager:
    """Manages shared state across agents using Cosmos DB"""
    
    def __init__(self):
        endpoint = os.environ['COSMOS_ENDPOINT']
        key = os.environ['COSMOS_KEY']
        
        self.client = CosmosClient(endpoint, key)
        self.database = self.client.get_database_client('agent-state')
        self.container = self.database.get_container_client('tasks')
    
    def create_task(self, task_id: str, task_type: str, input_data: dict):
        """Create a new task"""
        task = {
            'id': task_id,
            'type': task_type,
            'status': 'pending',
            'input': input_data,
            'created_at': datetime.now(timezone.utc).isoformat(),
            'steps': []
        }
        self.container.create_item(task)
        return task
    
    def update_task_step(self, task_id: str, step_name: str, result: dict):
        """Update task with completed step"""
        task = self.container.read_item(task_id, partition_key=task_id)
        
        task['steps'].append({
            'name': step_name,
            'completed_at': datetime.now(timezone.utc).isoformat(),
            'result': result
        })
        
        self.container.replace_item(task_id, task)
        return task
    
    def complete_task(self, task_id: str, final_result: dict):
        """Mark task as complete"""
        task = self.container.read_item(task_id, partition_key=task_id)
        task['status'] = 'completed'
        task['result'] = final_result
        task['completed_at'] = datetime.now(timezone.utc).isoformat()
        self.container.replace_item(task_id, task)
        return task
    
    def get_task(self, task_id: str):
        """Retrieve task state"""
        return self.container.read_item(task_id, partition_key=task_id)
```

### 4. オーケストレーターサービス

**ファイル： `src/orchestrator/app.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

# Service Bus connection
servicebus_connection_str = os.environ['SERVICEBUS_CONNECTION_STRING']
servicebus_client = ServiceBusClient.from_connection_string(servicebus_connection_str)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'orchestrator'})

@app.route('/create-content', methods=['POST'])
def create_content():
    """
    Sequential workflow: Research → Write → Edit (returns a draft; no publishing)
    """
    data = request.get_json(silent=True) or {}
    topic = data.get('topic')
    
    if not topic:
        return jsonify({'error': 'Topic required'}), 400
    
    # Create task in state store
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='content_creation',
        input_data={'topic': topic}
    )
    
    # Send message to research agent (first step)
    sender = servicebus_client.get_queue_sender('research-tasks')
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'next_queue': 'writer-tasks'  # Where to send results
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'sequential',
        'steps': ['research', 'write', 'edit'],
        'message': 'Content creation pipeline initiated'
    }), 202

@app.route('/task/<task_id>', methods=['GET'])
def get_task_status(task_id):
    """Check task status"""
    try:
        task = state_manager.get_task(task_id)
        return jsonify(task)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### 5. リサーチエージェント

**ファイル： `src/agents/research/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
import time
from shared.state_manager import StateManager

# Initialize clients
state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_research_task(message_data):
    """Process research request and pass to writer"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    next_queue = message_data['next_queue']
    
    print(f"🔬 Researching: {topic}")
    
    # Call Microsoft Foundry Models for research
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a research assistant. Provide comprehensive research on the given topic."},
            {"role": "user", "content": f"Research this topic thoroughly: {topic}"}
        ],
        max_tokens=1500
    )
    
    research_results = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='research',
        result={'research': research_results}
    )
    
    # Send to next agent (writer)
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'research': research_results,
            'next_queue': 'editor-tasks'
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Research complete for task {task_id}")

def main():
    """Listen to research queue"""
    receiver = servicebus_client.get_queue_receiver('research-tasks')
    
    print("🔬 Research Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_research_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error processing message: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### 6. ライターエージェント

**ファイル： `src/agents/writer/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_writing_task(message_data):
    """Write article based on research"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    research = message_data['research']
    next_queue = message_data['next_queue']
    
    print(f"✍️ Writing article: {topic}")
    
    # Call Microsoft Foundry Models to write article
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a professional writer. Write engaging, well-structured articles."},
            {"role": "user", "content": f"Based on this research:\n\n{research}\n\nWrite a comprehensive article about: {topic}"}
        ],
        max_tokens=2000
    )
    
    article_draft = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='writing',
        result={'draft': article_draft}
    )
    
    # Send to editor
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'draft': article_draft
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Article draft complete for task {task_id}")

def main():
    """Listen to writer queue"""
    receiver = servicebus_client.get_queue_receiver('writer-tasks')
    
    print("✍️ Writer Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_writing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### 7. 編集エージェント

**ファイル： `src/agents/editor/app.py`**

```python
from azure.servicebus import ServiceBusClient
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_editing_task(message_data):
    """Edit and finalize article"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    draft = message_data['draft']
    
    print(f"📝 Editing article: {topic}")
    
    # Call Microsoft Foundry Models to edit
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are an expert editor. Improve grammar, clarity, and structure."},
            {"role": "user", "content": f"Edit and improve this article:\n\n{draft}"}
        ],
        max_tokens=2000
    )
    
    final_article = response.choices[0].message.content
    
    # Mark task as complete
    state_manager.complete_task(
        task_id=task_id,
        final_result={
            'topic': topic,
            'final_article': final_article,
            'word_count': len(final_article.split())
        }
    )
    
    print(f"✅ Article finalized for task {task_id}")

def main():
    """Listen to editor queue"""
    receiver = servicebus_client.get_queue_receiver('editor-tasks')
    
    print("📝 Editor Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_editing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### 8. デプロイとテスト

これらのコマンドを実行できるのは、 **不足しているプロジェクトファイルを実装した後に限られます。**. Foundryエージェントの対話型初期化は別のワークフローです。このService Bus設計は生成されません。

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> 「 [AZD AI CLIコマンド](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 」ですべての `azd ai` フラグとオプションを確認してください。

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ 想定される出力:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**タスクの進行状況を確認:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ 想定される出力 (完了):**
```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "type": "content_creation",
  "status": "completed",
  "steps": [
    {
      "name": "research",
      "completed_at": "2025-11-19T10:30:00Z",
      "result": {"research": "..."}
    },
    {
      "name": "writing",
      "completed_at": "2025-11-19T10:32:00Z",
      "result": {"draft": "..."}
    }
  ],
  "result": {
    "topic": "The Future of AI in Healthcare",
    "final_article": "...",
    "word_count": 1500
  }
}
```

---

## レッスン2：並列協調パターン

### 実装：複数ソースのリサーチ集約

複数の情報源から同時に情報を収集する並列システムを構築します。

### 並列オーケストレーター

**ファイル： `src/orchestrator/parallel_workflow.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

@app.route('/research-parallel', methods=['POST'])
def research_parallel():
    """
    Parallel workflow: Multiple agents work simultaneously
    """
    data = request.json
    query = data.get('query')
    
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='parallel_research',
        input_data={
            'query': query,
            'agents': ['web', 'academic', 'news', 'social']
        }
    )
    
    # Fan-out: publish sequentially; workers may process concurrently.
    agents = [
        ('web-research-queue', 'web'),
        ('academic-research-queue', 'academic'),
        ('news-research-queue', 'news'),
        ('social-research-queue', 'social')
    ]
    
    for queue_name, agent_type in agents:
        sender = servicebus_client.get_queue_sender(queue_name)
        message = ServiceBusMessage(
            body=json.dumps({
                'task_id': task_id,
                'query': query,
                'agent_type': agent_type,
                'result_queue': 'aggregation-queue'
            }),
            content_type='application/json'
        )
        
        with sender:
            sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'parallel',
        'agents_dispatched': 4,
        'message': 'Parallel research initiated'
    }), 202

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### 集約ロジック

**ファイル： `src/agents/aggregator/app.py`**

```python
from azure.servicebus import ServiceBusClient
import json
import os
from collections import defaultdict
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

# Single-process demo only: not durable or shared across replicas.
# Production: use durable unique (task_id, agent_type) result records.
task_results = defaultdict(dict)
expected_agents = 4  # web, academic, news, social

def process_result(message_data):
    """Aggregate results from parallel agents"""
    task_id = message_data['task_id']
    agent_type = message_data['agent_type']
    result = message_data['result']
    
    # Store result
    task_results[task_id][agent_type] = {
        'agent': agent_type,
        'data': result
    }
    
    print(f"📊 Received result from {agent_type} agent ({len(task_results[task_id])}/{expected_agents})")
    
    # Check if all agents completed (fan-in)
    if len(task_results[task_id]) == expected_agents:
        print(f"✅ All agents completed for task {task_id}. Aggregating...")
        
        # Combine results
        aggregated = {
            'query': message_data['query'],
            'sources': list(task_results[task_id].values()),
            'summary': generate_summary(list(task_results[task_id].values()))
        }
        
        # Mark complete
        state_manager.complete_task(task_id, aggregated)
        
        # Clean up
        del task_results[task_id]
        
        print(f"✅ Aggregation complete for task {task_id}")

def generate_summary(results):
    """Generate summary from all sources"""
    summaries = [r['data'].get('summary', '') for r in results]
    return '\n\n'.join(summaries)

def main():
    """Listen to aggregation queue"""
    receiver = servicebus_client.get_queue_receiver('aggregation-queue')
    
    print("📊 Aggregator started, listening for results...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_result(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

**並列パターンのメリット:**
- ⚡ <strong>レイテンシを短縮できる可能性</strong> (最も遅いワーカーの処理時間に、協調のオーバーヘッドを加えた時間が上限)
- 🔄 <strong>部分的な結果に対応可能</strong> 明示的な期限と障害時の方針が必要 (基本的な集約処理には実装されていません)
- 📈 <strong>スケーラブル</strong> (エージェントを簡単に追加可能)

---

## 実践演習

### 演習1：タイムアウト処理の追加 ⭐⭐ (中級)

<strong>目標</strong>: 集約処理が遅いエージェントを無期限に待たないよう、タイムアウトロジックを実装します。

**開始点:** キューワーカーに組み込む前に、このローカルの期限シミュレーションを実行してください。別のメッセージが到着したときにしか確認されないタイムアウトは、不足しているワーカーから何も送られてこなければ発生しません。

<strong>手順</strong>:

1. **集約処理にタイムアウト追跡を追加:**

```python
import asyncio

async def simulated_agent(name, delay):
    await asyncio.sleep(delay)
    return {'agent': name, 'result': 'done'}

async def main():
    tasks = [asyncio.create_task(simulated_agent(name, delay))
             for name, delay in [('web', 0.1), ('academic', 0.2),
                                 ('news', 0.3), ('social', 3)]]
    done, pending = await asyncio.wait(tasks, timeout=1)
    results = [task.result() for task in done]
    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)
    print({'completed_agents': len(results), 'timed_out': bool(pending)})
    assert len(results) == 3 and pending

asyncio.run(main())
```

2. **想定される出力:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **キューシステムへの統合 (設計タスク):** タスク作成時にディスパッチ期限と対象エージェントを永続化し、結果の受信とは独立した定期的な期限チェックを実行して、部分的な結果をアトミックに確定します。確定済みタスクに対する遅延メッセージや/重複メッセージは無視してください。ローカルのタイムアウトではリモートワーカーはキャンセルされません。

実装済みの自分のプロジェクトのみ対象：

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ 成功基準:**
- ✅ エージェントが未完了でも、ローカルテストが1秒の期限後に終了する
- ✅ 応答に部分的な結果が示される (`"timed_out": true`)
- ✅ 利用可能な結果が返される (4つのエージェントのうち3つ)

<strong>所要時間</strong>: 20～25分

---

### 演習2：再試行ロジックの実装 ⭐⭐⭐ (上級)

<strong>目標</strong>: 失敗したエージェントタスクを、処理を断念する前に自動で再試行します。

<strong>手順</strong>:

1. **独自の再試行カウンターを使って再エンキューするのではなく、Service Busの配信回数を使用する:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **エージェントに再試行ハンドラーを追加:**

```python
def process_with_retry(message, receiver, process_func):
    """Process message with automatic retry on failure"""
    try:
        message_data = json.loads(str(message))
        
        # Process the message
        process_func(message_data)
        
        # Success - complete
        receiver.complete_message(message)
        
    except Exception as e:
        if message.delivery_count < 4:
            # Bounded exponential delay: 5s, 10s, 20s.
            # Renew the lock if processing + waiting can exceed its duration.
            time.sleep(5 * 2 ** (message.delivery_count - 1))
            receiver.abandon_message(message)
        else:
            # Max retries exceeded - move to dead letter queue
            print(f"❌ Max attempts exceeded for message {message.message_id}")
            receiver.dead_letter_message(
                message,
                reason="MaxRetriesExceeded",
                error_description=str(e)
            )
```

3. **配信不能キューを監視:**

```python
def monitor_dead_letters():
    """Check dead letter queue for failed messages"""
    receiver = servicebus_client.get_queue_receiver(
        'research-tasks',
        sub_queue='deadletter'
    )
    
    with receiver:
        messages = receiver.receive_messages(max_wait_time=5)
        for message in messages:
            print(f"☠️ Dead letter: {message.message_id}")
            print(f"Reason: {message.dead_letter_reason}")
            print(f"Description: {message.dead_letter_error_description}")
```

**✅ 成功基準:**
- ✅ 失敗したタスクが自動で再試行される (最大3回)
- ✅ 再試行の間隔が指数バックオフになる (5秒、10秒、20秒)。必要に応じてメッセージロックを更新すること
- ✅ 最大再試行回数に達すると、メッセージが配信不能キューに送られる
- ✅ 配信不能メッセージを調査できる。再生には、別途、冪等性を備えた復旧ワークフローが必要

<strong>所要時間</strong>: 30～40分

---

### 演習3：サーキットブレーカーの実装 ⭐⭐⭐ (上級)

<strong>目標</strong>: 障害が発生しているエージェントへのリクエストを停止し、障害の連鎖を防ぎます。

<strong>手順</strong>:

1. **サーキットブレーカークラスを作成:**

```python
from enum import Enum
from datetime import datetime, timedelta, timezone

class CircuitState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if recovered

class CircuitBreaker:
    def __init__(self, failure_threshold=5, timeout_seconds=60):
        self.failure_threshold = failure_threshold
        self.timeout_seconds = timeout_seconds
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED
    
    def call(self, func):
        """Execute function with circuit breaker protection"""
        if self.state == CircuitState.OPEN:
            # Check if timeout expired
            if datetime.now(timezone.utc) - self.last_failure_time > timedelta(seconds=self.timeout_seconds):
                self.state = CircuitState.HALF_OPEN
                print("🔄 Circuit breaker: HALF_OPEN (testing)")
            else:
                raise Exception(f"Circuit breaker OPEN for agent. Try again in {self.timeout_seconds}s")
        
        try:
            result = func()
            
            # Success
            self.failure_count = 0 # Count consecutive failures only
            if self.state == CircuitState.HALF_OPEN:
                self.state = CircuitState.CLOSED
                self.failure_count = 0
                print("✅ Circuit breaker: CLOSED (recovered)")
            
            return result
            
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = datetime.now(timezone.utc)
            
            if self.failure_count >= self.failure_threshold:
                self.state = CircuitState.OPEN
                print(f"🔴 Circuit breaker: OPEN (too many failures)")
            
            raise
```

2. **エージェント呼び出しに適用:**

```python
# In orchestrator
agent_circuits = {
    'web': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'academic': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'news': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'social': CircuitBreaker(failure_threshold=5, timeout_seconds=60)
}

def send_to_agent(agent_type, message_data):
    """Send with circuit breaker protection"""
    circuit = agent_circuits[agent_type]
    
    try:
        circuit.call(lambda: send_message(agent_type, message_data))
    except Exception as e:
        print(f"⚠️ Skipping {agent_type} agent: {e}")
        # Continue with other agents
```

このサーキットブレーカーが保護するのは<strong>送信操作</strong>であり、リモートワーカーによる完了ではありません。メッセージのキューへの登録に成功しても、エージェントが稼働中かどうかは分かりません。`send_message` はアプリケーションの送信関数です。実行サーキットブレーカーでは、観測されたタスクの失敗やタイムアウトを永続的なコーディネーターに渡してください。このインメモリクラスは単一スレッドのデモであり、分散型サーキットブレーカーではありません。

3. **サーキットブレーカーをローカルでテストする:**

```python
# Run after the class definition; no Azure changes required.
circuit = CircuitBreaker(failure_threshold=5, timeout_seconds=0)
def fail():
    raise RuntimeError("simulated failure")
for _ in range(5):
    try:
        circuit.call(fail)
    except RuntimeError:
        pass
assert circuit.state == CircuitState.OPEN
assert circuit.call(lambda: "recovered") == "recovered"
assert circuit.state == CircuitState.CLOSED
print("Circuit breaker recovery verified")
```

**✅ 成功基準:**
- ✅ 5回失敗すると、サーキットが開く（リクエストを拒否する）
- ✅ 60秒後、サーキットが半開状態になる（復旧をテストする）
- ✅ 他のエージェントは通常どおり処理を続ける
- ✅ エージェントの復旧時にサーキットが自動的に閉じる

<strong>所要時間</strong>: 40～50分

---

## 監視とデバッグ

### Application Insights による分散トレース

**ファイル: `src/shared/tracing.py`**

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace
from opentelemetry.trace import SpanKind
import logging
import os

connection_string = os.environ.get('APPLICATIONINSIGHTS_CONNECTION_STRING')

# Configure once per process. Message send/receive trace-context propagation
# and agent attributes on exceptions need explicit instrumentation.
if connection_string:
    configure_azure_monitor(connection_string=connection_string, logger_name=__name__)
tracer = trace.get_tracer(__name__)

# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def trace_agent_call(agent_name, task_id, operation_name, operation):
    """Trace agent operations"""
    with tracer.start_as_current_span(f'agent.{agent_name}.{operation_name}', kind=SpanKind.CLIENT) as span:
        span.set_attribute('agent', agent_name)
        span.set_attribute('task_id', task_id)
        span.set_attribute('operation', operation_name)
        
        try:
            result = operation()
            span.set_attribute('status', 'success')
            logger.info('Agent operation completed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            return result
        except Exception as e:
            span.set_attribute('status', 'error')
            logger.exception('Agent operation failed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            raise
```

### Application Insights クエリ

**マルチエージェントのワークフローを追跡する:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**エージェントのパフォーマンスを比較する:**

```kusto
// Compare agent execution times
dependencies
| where name contains "agent"
| summarize 
    avg_duration = avg(duration),
    p95_duration = percentile(duration, 95),
    count = count()
  by agent = tostring(customDimensions.agent)
| order by avg_duration desc
```

**障害を分析する:**

```kusto
// Find which agents fail most
exceptions
| where customDimensions.agent != ""
| summarize 
    failure_count = count(),
    unique_errors = dcount(outerMessage)
  by agent = tostring(customDimensions.agent)
| order by failure_count desc
```

---

## コスト分析

### マルチエージェントシステムのコスト（月次見積もり）

参考用の計画数値であり、見積もりではありません。以下の合計は **$240-565/月** です。現在のリージョン別料金、レプリカの稼働時間とアイドル時間、入力/出力トークンの構成、ストレージ、テレメトリを確認してください。サーバーレスにはプロビジョニング済みスループットの最低料金はありませんが、リクエストとストレージには引き続き料金が発生します。

| コンポーネント | 構成 | コスト |
|-----------|--------------|------|
| <strong>オーケストレーター</strong> | 1 Container App (1 vCPU、2GB) | $30-50 |
| **4つのエージェント** | 4 Container Apps (各0.5 vCPU、1GB) | $60-120 |
| **Service Bus** | Standard レベル、1,000万メッセージ | $10-20 |
| **Cosmos DB** | サーバーレス、5GB ストレージ、100万 RU | $25-50 |
| **Blob Storage** | 10GB ストレージ、10万オペレーション | $5-10 |
| **Application Insights** | 5GB の取り込み | $10-15 |
| **Microsoft Foundry モデル** | gpt-4.1、1,000万トークン | $100-300 |
| <strong>合計</strong> | | **$240-565/月** |

### コスト最適化の戦略

1. **可能な場合はサーバーレスを使用する:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **アイドル時はエージェントをゼロにスケールする:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus ではバッチ処理を使用する:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **頻繁に使用する結果をキャッシュする:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## ベストプラクティス

### ✅ 推奨事項:

1. <strong>冪等な操作を使用する</strong>
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. <strong>包括的なログ記録を実装する</strong>
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **相関 ID を使用する**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **メッセージ TTL（有効期間）を設定する**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. <strong>配信不能メッセージキューを監視する</strong>
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ 禁止事項:

1. <strong>循環依存を作成しない</strong>
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. <strong>エージェントのスレッドをブロックしない</strong>
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. <strong>部分的な失敗を無視しない</strong>
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. <strong>無限リトライを使用しない</strong>
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## トラブルシューティングガイド

### 問題: キュー内でメッセージが滞留する

**症状:**
- キューにメッセージが蓄積する
- エージェントが処理しない
- タスクの状態が「pending」のままになる

**診断:**
```bash
# Check queue depth
az servicebus queue show \
  --resource-group "$RG_NAME" \
  --namespace-name mybus \
  --name research-tasks \
  --query "countDetails"

# Check agent logs using Azure CLI
az containerapp logs show --name research-agent --resource-group $RG_NAME --tail 50
```

**解決策:**

1. **エージェントのレプリカ数を増やす:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **配信不能メッセージキューを確認する:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### 問題: タスクがタイムアウトする/完了しない

**症状:**
- タスクの状態が「in_progress」のままになる
- 一部のエージェントは完了するが、他は完了しない
- エラーメッセージがない

**診断:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**解決策:**

1. **アグリゲーターにタイムアウトを実装する（演習 1）**

2. **Azure Monitor を使用してエージェントの障害を確認する:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **すべてのエージェントが実行中であることを確認する:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## 詳細情報

### 公式ドキュメント
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI エージェントのオーケストレーションパターン](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### このコースの次のステップ
- ← 前へ: [キャパシティ プランニング](capacity-planning.md)
- → 次へ: [SKU の選択](sku-selection.md)
- 🏠 [コースのホーム](../../README.md)

### 関連する例
- [マイクロサービスの例](../../../../examples/microservices) - サービス通信パターン
- [Microsoft Foundry モデルの例](../../../../examples/azure-openai-chat) - AI 統合

---

## まとめ

**学んだこと:**
- ✅ 5つの調整パターン（逐次、並列、階層型、イベント駆動型、コンセンサス）
- ✅ Azure 上のマルチエージェントアーキテクチャ（Service Bus、Cosmos DB、Container Apps）
- ✅ 分散エージェント間の状態管理
- ✅ タイムアウト処理、リトライ、サーキットブレーカー
- ✅ 分散システムの監視とデバッグ
- ✅ コスト最適化の戦略

**重要なポイント:**
1. <strong>適切なパターンを選ぶ</strong> - 順序が重要なワークフローには逐次、速度重視には並列、柔軟性重視にはイベント駆動型
2. <strong>状態を慎重に管理する</strong> - 共有状態には Cosmos DB などを使用する
3. <strong>障害に適切に対処する</strong> - タイムアウト、リトライ、サーキットブレーカー、配信不能メッセージキュー
4. <strong>すべてを監視する</strong> - 分散トレースはデバッグに不可欠
5. <strong>コストを最適化する</strong> - ゼロにスケールし、サーバーレスを使用し、キャッシュを実装する

**次のステップ:**
1. 実践演習を完了する
2. ユースケースに合わせてマルチエージェントシステムを構築する
3. パフォーマンスとコストを最適化するために [SKU の選択](sku-selection.md) を学ぶ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->