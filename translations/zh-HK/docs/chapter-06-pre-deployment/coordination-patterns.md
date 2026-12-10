# 多代理協調模式

⏱️ <strong>預計時間</strong>: 閱讀需時 60-75 分鐘；實作需時數小時 | 💰 <strong>預計費用</strong>: 視工作負載而定 | ⭐ <strong>複雜程度</strong>: 進階

**📚 學習路徑:**
- ← 上一課： [容量規劃](capacity-planning.md) - 資源配置大小及擴展策略
- 🎯 <strong>你目前所在位置</strong>: 多代理協調模式 (編排、通訊、狀態管理)
- → 下一課： [SKU 選擇](sku-selection.md) - 選擇合適的 Azure 服務
- 🏠 [課程首頁](../../README.md)

---

## 你將學到甚麼

完成本課後，你將能夠：
- 了解 <strong>多代理架構</strong> 模式及其適用時機
- 實作 <strong>編排模式</strong> (集中式、分散式、階層式)
- 設計 <strong>代理通訊</strong> 策略 (同步、非同步、事件驅動)
- 管理 <strong>共享狀態</strong> 跨分散式代理共享
- 使用 AZD 部署 <strong>多代理系統</strong> 至 Azure
- 將 <strong>協調模式</strong> 應用於真實世界的 AI 情境
- 監察及偵錯分散式代理系統

## 多代理協調為何重要

### 演進：由單一代理到多代理

**單一代理 (簡單):**
```
User → Agent → Response
```
- ✅ 容易理解及實作
- ✅ 處理簡單任務時速度快
- ❌ 受限於單一模型的能力
- ❌ 無法平行處理複雜任務
- ❌ 沒有專門分工

**多代理系統 (進階):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ 為特定任務配置專門代理
- ✅ 透過平行執行提升速度
- ✅ 模組化且易於維護
- ✅ 更擅長處理複雜工作流程
- ⚠️ 需要協調邏輯

<strong>類比</strong>: 單一代理就像一個人包辦所有工作。多代理則像一個團隊，每位成員都具備專門技能 (研究員、程式設計師、審閱者、撰稿人) 共同合作。

---

## 核心協調模式

### 模式 1：循序協調 (責任鏈)

<strong>適用時機</strong>: 任務必須按特定次序完成，每個代理都會以先前的輸出為基礎。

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

**優點:**
- ✅ 資料流程清晰
- ✅ 容易偵錯
- ✅ 執行次序可預測

**限制:**
- ❌ 速度較慢 (沒有平行處理)
- ❌ 一個步驟失敗就會阻塞整條鏈
- ❌ 無法處理相互依賴的任務

**使用案例:**
- 內容創作流程 (研究 → 撰寫 → 編輯 → 發佈)
- 程式碼生成 (規劃 → 實作 → 測試 → 部署)
- 報告生成 (收集資料 → 分析 → 視覺化 → 摘要)

---

### 模式 2：平行協調 (分流/匯流)

<strong>適用時機</strong>: 獨立任務可同時執行，並在最後合併結果。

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

**優點:**
- ✅ 快速 (平行執行)
- ✅ 容錯能力強 (可接受部分結果)
- ✅ 可橫向擴展

**限制:**
- ⚠️ 結果可能會亂序到達
- ⚠️ 需要彙總邏輯
- ⚠️ 狀態管理複雜

**使用案例:**
- 從多個來源收集資料 (API + 資料庫 + 網頁擷取)
- 競爭分析 (多個模型生成方案，再選出最佳方案)
- 翻譯服務 (同時翻譯成多種語言)

---

### 模式 3：階層式協調 (管理者－工作者)

<strong>適用時機</strong>: 複雜工作流程包含子任務，並需要委派工作。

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

**優點:**
- ✅ 能處理複雜工作流程
- ✅ 模組化且易於維護
- ✅ 職責界線清晰

**限制:**
- ⚠️ 架構較複雜
- ⚠️ 延遲較高 (多個協調層)
- ⚠️ 需要精密的編排

**使用案例:**
- 企業文件處理 (分類 → 路由 → 處理 → 封存)
- 多階段資料流程 (擷取 → 清理 → 轉換 → 分析 → 報告)
- 複雜自動化工作流程 (規劃 → 資源分配 → 執行 → 監察)

---

### 模式 4：事件驅動協調 (發佈－訂閱)

<strong>適用時機</strong>: 代理需要對事件作出反應，並希望保持鬆散耦合。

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

**優點:**
- ✅ 代理之間鬆散耦合
- ✅ 容易加入新代理 (只需訂閱)
- ✅ 非同步處理
- ✅ 具韌性 (訊息持久性)

**限制:**
- ⚠️ 最終一致性
- ⚠️ 偵錯複雜
- ⚠️ 訊息排序方面的挑戰

**使用案例:**
- 即時監察系統 (警示、儀表板、記錄)
- 多渠道通知 (電郵、SMS、推送通知、Slack)
- 資料處理流程 (多個取用者使用相同資料)

---

### 模式 5：共識式協調 (投票/法定人數)

<strong>適用時機</strong>: 繼續執行前需要多個代理達成共識。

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

**優點:**
- ✅ 準確度較高 (多方意見)
- ✅ 容錯能力強 (可接受少數失敗)
- ✅ 內置品質保證

**限制:**
- ❌ 成本較高 (需要多次模型呼叫)
- ❌ 速度較慢 (需要等待所有代理)
- ⚠️ 需要解決衝突

**使用案例:**
- 內容審核 (多個模型審閱內容)
- 程式碼審查 (多個程式碼檢查工具/分析工具)
- 醫療診斷 (多個 AI 模型、專家驗證)

---

## 架構概覽

### Azure 上的完整多代理系統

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

**主要元件:**

| 元件 | 用途 | Azure 服務 |
|-----------|---------|---------------|
| **API 閘道** | 入口點、速率限制、驗證 | API Management |
| <strong>協調器</strong> | 協調代理工作流程 | Container Apps |
| <strong>訊息佇列</strong> | 非同步通訊 | Service Bus / Event Hubs |
| <strong>代理</strong> | 專門的 AI 工作者 | Container Apps / Functions |
| <strong>狀態儲存區</strong> | 共享狀態、任務追蹤 | Cosmos DB |
| <strong>成品儲存區</strong> | 文件、結果、記錄 | Blob Storage |
| <strong>監察</strong> | 分散式追蹤、記錄 | Application Insights |

Service Bus 佇列/主題和 Event Hubs 是不同的服務，具有不同的傳遞/與取用模式；Event Hubs 並非下方 Service Bus 工作者程式碼的直接替代品。平行處理、持久化訊息和模型投票本身並不能保證容錯能力或更高的準確度。

---

## 先決條件

### 所需工具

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

### Azure 要求

- 有效的 Azure 訂用帳戶
- 具備建立以下項目的權限：
  - Container Apps
  - Service Bus 命名空間
  - Cosmos DB 帳戶
  - 儲存體帳戶
  - Application Insights

### 先備知識

你應已完成：
- [設定管理](../chapter-03-configuration/configuration.md)
- [驗證與安全性](../chapter-03-configuration/authsecurity.md)
- [微服務範例](../../../../examples/microservices)

---

## 實作指南

> **設計片段，並非可部署的實驗:** 專案樹狀目錄和 `File:` 以下標籤說明你需要在自己的專案中建立的檔案；此存放庫並不包含完整的 `multi-agent-system` 應用程式。缺少的部分包括 main/參數範本、Container Apps 環境/登錄、Dockerfiles 和相依性鎖定檔、Cosmos 資料庫/容器設定、模型部署、身分識別/角色設定、擴展規則，以及平行工作者/佇列。請勿預期 `azd init` 會生成這些檔案，亦不要 `azd up` 原封不動地部署這些程式碼片段。如要取得可執行的起點，請完成 [多代理基礎](../chapter-05-multi-agent/multi-agent-basics.md).

**執行階段假設:** Python 3.10+、 `azure-servicebus`, `azure-cosmos`, `openai`、Flask，以及 (用於監察) `azure-monitor-opentelemetry`；請確保每個服務映像中的 Python 匯入路徑都包含 `shared` 。Cosmos `agent-state/tasks` 容器必須已存在，且分割區索引鍵為 `/id`。以金鑰為基礎的連線只為簡化這些程式碼片段，並非正式環境的建議做法：請優先使用具有限定範圍 Service Bus 權限的受控身分識別/Cosmos/OpenAI 資料平面角色。請勿在輸出或記錄中公開金鑰。

Service Bus 的訊息傳遞屬於 <strong>至少一次</strong>. 請按任務持久化冪等性資料 <strong>及步驟</strong>, 使用樂觀並行控制 (ETags) 以進行讀取/修改/寫入狀態，並在長時間處理期間續期訊息鎖定。以下簡單的狀態管理器只支援循序操作，並未實作這些正式環境保證。

### 專案結構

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

## 第 1 課：循序協調模式

### 實作：內容創作流程

讓我們設計一個循序流程：研究 → 撰寫 → 編輯。此範例不包括發佈。

### 1. AZD 設定

**檔案： `azure.yaml`**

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

### 2. 基礎結構：使用 Service Bus 進行協調

**檔案： `infra/core/servicebus.bicep`**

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

### 3. 共享狀態管理器

**檔案： `src/shared/state_manager.py`**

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

### 4. 協調器服務

**檔案： `src/orchestrator/app.py`**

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

### 5. 研究代理

**檔案： `src/agents/research/app.py`**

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

### 6. 撰稿代理

**檔案： `src/agents/writer/app.py`**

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

### 7. 編輯代理

**檔案： `src/agents/editor/app.py`**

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

### 8. 部署及測試

這些命令只適用於 <strong>你已實作缺少的專案檔案之後</strong>. 互動式 Foundry 代理初始化是另一個獨立工作流程；它不會生成這個 Service Bus 設計。

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> 請參閱 [AZD AI CLI 命令](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 了解所有 `azd ai` 旗標和選項。

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ 預期輸出:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**檢查任務進度:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ 預期輸出 (已完成):**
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

## 第 2 課：平行協調模式

### 實作：多來源研究彙總器

讓我們建構一個平行系統，同時從多個來源收集資訊。

### 平行協調器

**檔案： `src/orchestrator/parallel_workflow.py`**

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

### 彙總邏輯

**檔案： `src/agents/aggregator/app.py`**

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

**平行模式的優點:**
- ⚡ <strong>可能降低延遲</strong> (延遲受最慢的工作者及協調開銷所限)
- 🔄 <strong>可支援部分結果</strong> 需明確設定期限及失敗處理策略 (基本彙總器並未實作)
- 📈 <strong>可擴展</strong> (可輕鬆新增代理)

---

## 實作練習

### 練習 1：加入逾時處理 ⭐⭐ (中級)

<strong>目標</strong>: 實作逾時邏輯，避免彙總器無限期等待回應緩慢的代理。

**起點:** 在將此邏輯整合至佇列工作者之前，先執行這項本機期限模擬。若只在另一則訊息到達時才檢查逾時，而缺少的工作者又沒有傳送任何訊息，逾時就永遠不會觸發。

<strong>步驟</strong>:

1. **在彙總器中加入逾時追蹤:**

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

2. **預期輸出:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **佇列系統整合 (設計任務):** 建立任務時，請持久化派送期限和預期代理；執行獨立於傳入結果的定期期限掃描；以原子方式完成部分結果，並忽略已完成任務的遲到/重複訊息。本機逾時不會取消遠端工作者。

僅適用於你已實作的專案：

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ 成功準則:**
- ✅ 即使有代理尚未完成，本機測試仍會在一秒期限後返回
- ✅ 回應會指出結果不完整 (`"timed_out": true`)
- ✅ 傳回可用的結果 (4 個代理中的 3 個)

<strong>所需時間</strong>: 20-25 分鐘

---

### 練習 2：實作重試邏輯 ⭐⭐⭐ (進階)

<strong>目標</strong>: 在放棄前自動重試失敗的代理任務。

<strong>步驟</strong>:

1. **使用 Service Bus 傳遞次數，而非重新排入自訂重試計數器:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **為代理加入重試處理常式:**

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

3. **監察死信佇列:**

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

**✅ 成功準則:**
- ✅ 失敗的任務會自動重試 (最多 3 次)
- ✅ 重試之間採用指數退避 (5 秒、10 秒、20 秒)；有需要時續期訊息鎖定
- ✅ 達到最大重試次數後，訊息會進入死信佇列
- ✅ 可以檢查死信訊息；重新播放訊息則需要獨立的冪等復原工作流程

<strong>所需時間</strong>: 30-40 分鐘

---

### 練習 3：實作斷路器 ⭐⭐⭐ (進階)

<strong>目標</strong>: 停止向失效的代理傳送請求，以防止故障級聯。

<strong>步驟</strong>:

1. **建立斷路器類別:**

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

2. **將斷路器套用於代理呼叫:**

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

此電路保護的是<strong>傳送操作</strong>，而非遠端工作者是否完成工作：成功將訊息加入佇列，並不代表代理程式仍在運作。`send_message` 是應用程式的傳送函式。對於執行電路，請將觀察到的工作失敗／逾時情況輸入持久性協調器。此記憶體內類別是單執行緒示範，並非分散式斷路器。

3. **在本機測試斷路器：**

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

**✅ 成功準則：**
- ✅ 失敗 5 次後，電路會開啟（拒絕要求）
- ✅ 60 秒後，電路會進入半開狀態（測試復原情況）
- ✅ 其他代理程式繼續正常運作
- ✅ 代理程式復原後，電路會自動關閉

<strong>時間</strong>：40-50 分鐘

---

## 監視和偵錯

### 使用 Application Insights 進行分散式追蹤

**檔案：`src/shared/tracing.py`**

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

### Application Insights 查詢

**追蹤多代理程式工作流程：**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**代理程式效能比較：**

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

**失敗分析：**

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

## 成本分析

### 多代理程式系統成本（每月估算）

僅供說明的規劃數字，並非報價：以下總額為 **$240-565/月**。請核實目前的區域費率、作用中／閒置複本時數、輸入／輸出 Token 組合、儲存空間及遙測資料。無伺服器方案沒有佈建輸送量最低收費，但要求和儲存空間仍會產生費用。

| 元件 | 組態 | 成本 |
|-----------|--------------|------|
| <strong>協調器</strong> | 1 個 Container App（1 vCPU、2GB） | $30-50 |
| **4 個代理程式** | 4 個 Container App（每個 0.5 vCPU、1GB） | $60-120 |
| **Service Bus** | 標準層，10M 則訊息 | $10-20 |
| **Cosmos DB** | 無伺服器，5GB 儲存空間，1M RUs | $25-50 |
| **Blob Storage** | 10GB 儲存空間，100K 次操作 | $5-10 |
| **Application Insights** | 擷取 5GB | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1，10M 個 Token | $100-300 |
| <strong>總計</strong> | | **$240-565/月** |

### 成本最佳化策略

1. **盡可能使用無伺服器服務：**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **閒置時將代理程式縮減至零：**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **使用批次處理傳送至 Service Bus：**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **快取常用結果：**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## 最佳做法

### ✅ 應做事項：

1. <strong>使用冪等操作</strong>
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. <strong>實作完整的記錄</strong>
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. <strong>使用關聯識別碼</strong>
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **設定訊息 TTL（存留時間）**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. <strong>監視無法傳遞訊息佇列</strong>
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ 不應做事項：

1. <strong>不要建立循環相依性</strong>
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. <strong>不要封鎖代理程式執行緒</strong>
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. <strong>不要忽略部分失敗</strong>
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. <strong>不要使用無限次重試</strong>
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## 疑難排解指南

### 問題：訊息卡在佇列中

**徵狀：**
- 訊息在佇列中不斷累積
- 代理程式沒有處理訊息
- 工作狀態一直停留在「pending」

**診斷：**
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

**解決方案：**

1. **增加代理程式複本數目：**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **檢查無法傳遞訊息佇列：**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### 問題：工作逾時／永遠無法完成

**徵狀：**
- 工作狀態一直停留在「in_progress」
- 部分代理程式完成工作，其他則沒有
- 沒有錯誤訊息

**診斷：**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**解決方案：**

1. **在彙總器中實作逾時處理（練習 1）**

2. **使用 Azure Monitor 檢查代理程式是否失敗：**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **確認所有代理程式均正在執行：**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## 了解更多

### 官方文件
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI Agent Orchestration Patterns](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### 本課程的下一步
- ← 上一節：[容量規劃](capacity-planning.md)
- → 下一節：[SKU 選擇](sku-selection.md)
- 🏠 [課程首頁](../../README.md)

### 相關範例
- [微服務範例](../../../../examples/microservices) - 服務通訊模式
- [Microsoft Foundry Models 範例](../../../../examples/azure-openai-chat) - AI 整合

---

## 摘要

**你已學會：**
- ✅ 五種協調模式（循序、平行、階層式、事件驅動、共識）
- ✅ Azure 上的多代理程式架構（Service Bus、Cosmos DB、Container Apps）
- ✅ 分散式代理程式之間的狀態管理
- ✅ 逾時處理、重試和斷路器
- ✅ 分散式系統的監視和偵錯
- ✅ 成本最佳化策略

**重點摘要：**
1. <strong>選擇合適的模式</strong> - 有序工作流程採用循序模式，追求速度採用平行模式，靈活處理則採用事件驅動模式
2. <strong>謹慎管理狀態</strong> - 使用 Cosmos DB 或類似服務來管理共用狀態
3. <strong>妥善處理失敗</strong> - 逾時、重試、斷路器、無法傳遞訊息佇列
4. <strong>監視所有項目</strong> - 分散式追蹤對偵錯至關重要
5. <strong>最佳化成本</strong> - 縮減至零、使用無伺服器服務、實作快取

**下一步：**
1. 完成實作練習
2. 為你的使用案例建置多代理程式系統
3. 研習 [SKU 選擇](sku-selection.md)，以最佳化效能和成本

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->