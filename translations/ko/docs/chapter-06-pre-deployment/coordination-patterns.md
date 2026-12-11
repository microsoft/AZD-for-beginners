# 다중 에이전트 조정 패턴

⏱️ **예상 소요 시간**: 읽는 데 60~75분, 구현하는 데 몇 시간 | 💰 **예상 비용**: 워크로드에 따라 다름 | ⭐ <strong>복잡도</strong>: 고급

**📚 학습 경로:**
- ← 이전: [용량 계획](capacity-planning.md) - 리소스 크기 조정 및 확장 전략
- 🎯 **현재 위치**: 다중 에이전트 조정 패턴 (오케스트레이션, 통신, 상태 관리)
- → 다음: [SKU 선택](sku-selection.md) - 적합한 Azure 서비스 선택
- 🏠 [과정 홈](../../README.md)

---

## 학습 내용

이 강의를 마치면 다음을 수행할 수 있습니다.
- 이해하기 **다중 에이전트 아키텍처** 패턴과 각 패턴을 사용해야 하는 경우
- 구현하기 **오케스트레이션 패턴** (중앙 집중형, 분산형, 계층형)
- 설계하기 **에이전트 통신** 전략 (동기식, 비동기식, 이벤트 기반)
- 관리하기 **공유 상태** 분산 에이전트 전반에서
- 배포하기 **다중 에이전트 시스템** AZD를 사용하여 Azure에
- 적용하기 **조정 패턴** 실제 AI 시나리오에
- 분산 에이전트 시스템 모니터링 및 디버깅

## 다중 에이전트 조정이 중요한 이유

### 발전 과정: 단일 에이전트에서 다중 에이전트로

**단일 에이전트 (간단함):**
```
User → Agent → Response
```
- ✅ 이해하고 구현하기 쉬움
- ✅ 간단한 작업에 빠름
- ❌ 단일 모델의 기능에 제한됨
- ❌ 복잡한 작업을 병렬화할 수 없음
- ❌ 전문화 기능이 없음

**다중 에이전트 시스템 (고급):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ 특정 작업을 위한 전문 에이전트
- ✅ 속도를 위한 병렬 실행
- ✅ 모듈식이며 유지 관리가 쉬움
- ✅ 복잡한 워크플로에 더 적합
- ⚠️ 조정 로직이 필요함

<strong>비유</strong>: 단일 에이전트는 한 사람이 모든 작업을 하는 것과 같습니다. 다중 에이전트는 각 구성원이 전문 기술을 갖춘 팀과 같습니다. (연구원, 코더, 검토자, 작성자가) 함께 작업합니다.

---

## 핵심 조정 패턴

### 패턴 1: 순차 조정 (책임 연쇄)

**사용 시기**: 작업을 특정 순서대로 완료해야 하고 각 에이전트가 이전 출력에 기반해 작업하는 경우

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

**장점:**
- ✅ 명확한 데이터 흐름
- ✅ 디버깅하기 쉬움
- ✅ 예측 가능한 실행 순서

**제한 사항:**
- ❌ 느림 (병렬 처리 없음)
- ❌ 한 번의 실패로 전체 체인이 중단됨
- ❌ 상호 의존적인 작업을 처리할 수 없음

**사용 사례 예시:**
- 콘텐츠 제작 파이프라인 (조사 → 작성 → 편집 → 게시)
- 코드 생성 (계획 → 구현 → 테스트 → 배포)
- 보고서 생성 (데이터 수집 → 분석 → 시각화 → 요약)

---

### 패턴 2: 병렬 조정 (분기/병합)

**사용 시기**: 독립적인 작업을 동시에 실행하고 마지막에 결과를 결합할 수 있는 경우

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

**장점:**
- ✅ 빠름 (병렬 실행)
- ✅ 내결함성 (부분 결과도 허용 가능)
- ✅ 수평 확장 가능

**제한 사항:**
- ⚠️ 결과가 순서와 다르게 도착할 수 있음
- ⚠️ 집계 로직이 필요함
- ⚠️ 상태 관리가 복잡함

**사용 사례 예시:**
- 여러 출처에서 데이터 수집 (API + 데이터베이스 + 웹 스크래핑)
- 경쟁 분석 (여러 모델이 해결책을 생성하고 가장 적합한 것을 선택)
- 번역 서비스 (여러 언어로 동시에 번역)

---

### 패턴 3: 계층형 조정 (관리자-작업자)

**사용 시기**: 하위 작업이 있는 복잡한 워크플로에서 위임이 필요한 경우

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

**장점:**
- ✅ 복잡한 워크플로 처리
- ✅ 모듈식이며 유지 관리가 쉬움
- ✅ 명확한 책임 경계

**제한 사항:**
- ⚠️ 아키텍처가 더 복잡함
- ⚠️ 지연 시간이 더 길어짐 (여러 조정 계층)
- ⚠️ 정교한 오케스트레이션이 필요함

**사용 사례 예시:**
- 엔터프라이즈 문서 처리 (분류 → 라우팅 → 처리 → 보관)
- 다단계 데이터 파이프라인 (수집 → 정리 → 변환 → 분석 → 보고)
- 복잡한 자동화 워크플로 (계획 → 리소스 할당 → 실행 → 모니터링)

---

### 패턴 4: 이벤트 기반 조정 (게시-구독)

**사용 시기**: 에이전트가 이벤트에 반응해야 하고 느슨한 결합이 필요한 경우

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

**장점:**
- ✅ 에이전트 간 느슨한 결합
- ✅ 새 에이전트를 쉽게 추가 가능 (구독만 하면 됨)
- ✅ 비동기 처리
- ✅ 복원력 있음 (메시지 지속성)

**제한 사항:**
- ⚠️ 최종적 일관성
- ⚠️ 디버깅이 복잡함
- ⚠️ 메시지 순서 지정의 어려움

**사용 사례 예시:**
- 실시간 모니터링 시스템 (경고, 대시보드, 로그)
- 다중 채널 알림 (이메일, SMS, 푸시, Slack)
- 데이터 처리 파이프라인 (동일한 데이터를 사용하는 여러 소비자)

---

### 패턴 5: 합의 기반 조정 (투표/정족수)

**사용 시기**: 진행하기 전에 여러 에이전트의 합의가 필요한 경우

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

**장점:**
- ✅ 정확도 향상 (여러 의견)
- ✅ 내결함성 (일부 에이전트의 실패 허용)
- ✅ 품질 보증 기능 내장

**제한 사항:**
- ❌ 비용이 많이 듦 (여러 모델 호출)
- ❌ 느림 (모든 에이전트를 기다려야 함)
- ⚠️ 충돌 해결이 필요함

**사용 사례 예시:**
- 콘텐츠 검토 (여러 모델이 콘텐츠를 검토)
- 코드 검토 (여러 린터/분석기)
- 의학적 진단 (여러 AI 모델, 전문가 검증)

---

## 아키텍처 개요

### Azure의 완전한 다중 에이전트 시스템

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

**주요 구성 요소:**

| 구성 요소 | 용도 | Azure 서비스 |
|-----------|---------|---------------|
| **API 게이트웨이** | 진입점, 요청 속도 제한, 인증 | API Management |
| <strong>오케스트레이터</strong> | 에이전트 워크플로 조정 | Container Apps |
| **메시지 큐** | 비동기 통신 | Service Bus / Event Hubs |
| <strong>에이전트</strong> | 전문화된 AI 작업자 | Container Apps / Functions |
| **상태 저장소** | 공유 상태, 작업 추적 | Cosmos DB |
| **아티팩트 저장소** | 문서, 결과, 로그 | Blob Storage |
| <strong>모니터링</strong> | 분산 추적, 로그 | Application Insights |

Service Bus 큐/토픽과 Event Hubs는 전달 및/사용 모델이 서로 다른 별개의 서비스입니다. Event Hubs는 아래 Service Bus 작업자 코드의 대체품으로 바로 사용할 수 없습니다. 병렬 처리, 메시지 지속성, 모델 투표만으로는 내결함성이나 정확도 향상이 보장되지 않습니다.

---

## 사전 요구 사항

### 필수 도구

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

### Azure 요구 사항

- 활성 Azure 구독
- 다음을 만들 수 있는 권한:
  - Container Apps
  - Service Bus 네임스페이스
  - Cosmos DB 계정
  - Storage 계정
  - Application Insights

### 사전 지식

다음 항목을 완료했어야 합니다.
- [구성 관리](../chapter-03-configuration/configuration.md)
- [인증 및 보안](../chapter-03-configuration/authsecurity.md)
- [마이크로서비스 예제](../../../../examples/microservices)

---

## 구현 가이드

> **배포 가능한 실습이 아닌 설계 조각:** 프로젝트 트리와 `File:` 아래 레이블은 사용자 프로젝트에서 만들 파일을 설명합니다. 이 리포지토리에는 완성된 애플리케이션이 포함되어 있지 않습니다. 누락된 항목에는 main `multi-agent-system` 매개 변수 템플릿, Container Apps 환경,/레지스트리, Dockerfile 및 종속성 잠금 파일, Cosmos 데이터베이스/컨테이너 설정, 모델 배포, ID/역할 구성, 확장 규칙, 병렬 작업자/큐 등이 있습니다. 아래 조각만으로/이 파일들을 생성하거나 `azd init` 수정 없이 배포할 수 있다고 `azd up` 기대하지 마세요. 실행 가능한 시작점을 원한다면 [다중 에이전트 기본 사항](../chapter-05-multi-agent/multi-agent-basics.md).

**런타임 요구 사항:** Python 3.10 이상, `azure-servicebus`, `azure-cosmos`, `openai`, Flask 및 (모니터링용) `azure-monitor-opentelemetry`을 사용합니다. 각 서비스 이미지에서 Python 가져오기 경로에 `shared` 를 포함하세요. Cosmos `agent-state/tasks` 컨테이너는 파티션 키를 사용해 미리 만들어져 있어야 합니다. `/id`키 기반 연결은 이 예제 조각을 단순화하기 위한 것이며, 프로덕션 권장 사항이 아닙니다. 범위가 지정된 Service Bus 관리 ID를 사용하는 것이 좋습니다./Cosmos/OpenAI 데이터 평면 역할. 출력이나 로그에 키를 노출하지 마세요.

Service Bus 전달은 **최소 한 번 전달됩니다.**. 작업별 멱등성을 유지하고 <strong>단계별로</strong>, 낙관적 동시성 제어를 사용하세요. (ETag를 사용하여) 상태를 읽고/수정한 다음/기록하고, 처리가 오래 걸리는 동안 메시지 잠금을 갱신하세요. 아래의 간단한 상태 관리자는 순차 처리 전용이며 이러한 프로덕션 보장을 구현하지 않습니다.

### 프로젝트 구조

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

## 강의 1: 순차 조정 패턴

### 구현: 콘텐츠 제작 파이프라인

순차 파이프라인을 설계해 보겠습니다. 조사 → 작성 → 편집 순서입니다. 게시 기능은 이 예제의 범위 밖입니다.

### 1. AZD 구성

**파일: `azure.yaml`**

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

### 2. 인프라: 조정용 Service Bus

**파일: `infra/core/servicebus.bicep`**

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

### 3. 공유 상태 관리자

**파일: `src/shared/state_manager.py`**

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

### 4. 오케스트레이터 서비스

**파일: `src/orchestrator/app.py`**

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

### 5. 조사 에이전트

**파일: `src/agents/research/app.py`**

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

### 6. 작성 에이전트

**파일: `src/agents/writer/app.py`**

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

### 7. 편집 에이전트

**파일: `src/agents/editor/app.py`**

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

### 8. 배포 및 테스트

이 명령은 **누락된 프로젝트 파일을 구현한 후에만 적용됩니다.**. Foundry 에이전트의 대화형 초기화는 별도의 워크플로이며, 이 Service Bus 설계를 생성하지 않습니다.

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> 모든 플래그와 옵션은 [AZD AI CLI 명령](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 을 참조하세요. `azd ai` 를 확인하세요.

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ 예상 출력:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**작업 진행률 확인:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ 예상 출력 (완료):**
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

## 강의 2: 병렬 조정 패턴

### 구현: 다중 출처 조사 집계기

여러 출처에서 동시에 정보를 수집하는 병렬 시스템을 만들어 보겠습니다.

### 병렬 오케스트레이터

**파일: `src/orchestrator/parallel_workflow.py`**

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

### 집계 로직

**파일: `src/agents/aggregator/app.py`**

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

**병렬 패턴의 장점:**
- ⚡ **잠재적으로 지연 시간을 줄일 수 있음** (가장 느린 작업자의 처리 시간에 조정 오버헤드를 더한 값으로 제한됨)
- 🔄 **부분 결과를 지원할 수 있음** 명시적인 기한 및 실패 정책을 사용하면 가능 (기본 집계기에는 구현되어 있지 않음)
- 📈 **확장 가능** (에이전트를 쉽게 추가)

---

## 실습 과제

### 실습 1: 시간 초과 처리 추가 ⭐⭐ (중급)

<strong>목표</strong>: 집계기가 느린 에이전트를 무한정 기다리지 않도록 시간 초과 로직을 구현합니다.

**시작점:** 큐 작업자에 통합하기 전에 이 로컬 기한 시뮬레이션을 실행하세요. 다른 메시지가 도착했을 때만 시간 초과를 확인하면, 응답하지 않는 작업자가 있을 경우 시간 초과가 발생하지 않습니다.

<strong>단계</strong>:

1. **집계기에 시간 초과 추적 추가:**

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

2. **예상 출력:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **큐 시스템 통합 (설계 작업):** 작업을 만들 때 전달 기한과 예상 에이전트를 저장하고, 수신 결과와 독립적으로 주기적인 기한 검사를 실행하며, 부분 결과를 원자적으로 확정하고, 완료된 작업에 대한 늦게 도착한/중복 메시지는 무시합니다. 로컬 시간 초과는 원격 작업자를 취소하지 않습니다.

직접 구현한 프로젝트에서만:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ 성공 기준:**
- ✅ 에이전트 하나가 미완료 상태여도 로컬 테스트가 1초 기한 후 반환됨
- ✅ 응답에 부분 결과가 표시됨 (`"timed_out": true`)
- ✅ 사용 가능한 결과가 반환됨 (에이전트 4개 중 3개)

**소요 시간**: 20~25분

---

### 실습 2: 재시도 로직 구현 ⭐⭐⭐ (고급)

<strong>목표</strong>: 포기하기 전에 실패한 에이전트 작업을 자동으로 재시도합니다.

<strong>단계</strong>:

1. **사용자 지정 재시도 카운터를 다시 큐에 넣는 대신 Service Bus 전달 횟수를 사용합니다.:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **에이전트에 재시도 처리기 추가:**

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

3. **배달 못한 편지 큐 모니터링:**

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

**✅ 성공 기준:**
- ✅ 실패한 작업이 자동으로 재시도됨 (최대 3회)
- ✅ 재시도 사이에 지수 백오프 적용 (5초, 10초, 20초), 필요한 경우 메시지 잠금 갱신
- ✅ 최대 재시도 횟수에 도달하면 메시지가 배달 못한 편지 큐로 이동
- ✅ 배달 못한 편지 메시지를 검사할 수 있음. 재생에는 별도의 멱등 복구 워크플로가 필요함

**소요 시간**: 30~40분

---

### 실습 3: 회로 차단기 구현 ⭐⭐⭐ (고급)

<strong>목표</strong>: 실패하는 에이전트에 대한 요청을 중단하여 연쇄 장애를 방지합니다.

<strong>단계</strong>:

1. **회로 차단기 클래스 만들기:**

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

2. **에이전트 호출에 적용하기:**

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

이 회로는 **전송 작업을**, 보호하며, 원격 작업자가 완료했는지는 보호하지 않습니다. 메시지를 성공적으로 큐에 넣었다고 해서 에이전트가 살아 있다는 뜻은 아닙니다. `send_message` 는 애플리케이션의 전송 함수입니다. 실행 회로의 경우 관찰된 작업 실패를/타임아웃과 함께 내구성 있는 코디네이터에 전달하세요. 이 메모리 내 클래스는 단일 스레드 데모일 뿐, 분산 회로 차단기가 아닙니다.

3. **회로 차단기를 로컬에서 테스트하기:**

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

**✅ 성공 기준:**
- ✅ 실패 5회 후 회로가 열리고 (요청을 거부함)
- ✅ 60초 후 회로가 반개방 상태가 되어 (복구를 테스트함)
- ✅ 다른 에이전트는 정상적으로 계속 작동함
- ✅ 에이전트가 복구되면 회로가 자동으로 닫힘

**소요 시간**: 40~50분

---

## 모니터링 및 디버깅

### Application Insights를 사용한 분산 추적

**파일: `src/shared/tracing.py`**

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

### Application Insights 쿼리

**다중 에이전트 워크플로 추적:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**에이전트 성능 비교:**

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

**실패 분석:**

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

## 비용 분석

### 다중 에이전트 시스템 비용 (월간 추정치)

예시용 계획 수치이며 견적이 아닙니다. 아래 합계는 **$240-565/월**. 현재 지역별 요금, 활성 상태 및/유휴 복제본 시간, 입력 및/출력 토큰 구성, 스토리지, 원격 분석을 확인하세요. 서버리스에는 프로비저닝된 처리량의 최소 요금은 없지만 요청 및 스토리지 요금은 계속 부과됩니다.

| 구성 요소 | 구성 | 비용 |
|-----------|--------------|------|
| <strong>오케스트레이터</strong> | 컨테이너 앱 1개 (vCPU 1개, 메모리 2GB) | $30-50 |
| **에이전트 4개** | 컨테이너 앱 4개 (각각 vCPU 0.5개, 메모리 1GB) | $60-120 |
| **Service Bus** | Standard 계층, 메시지 1,000만 개 | $10-20 |
| **Cosmos DB** | 서버리스, 스토리지 5GB, RU 100만 개 | $25-50 |
| **Blob Storage** | 스토리지 10GB, 작업 10만 회 | $5-10 |
| **Application Insights** | 수집량 5GB | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 토큰 1,000만 개 | $100-300 |
| <strong>합계</strong> | | **$240-565/월** |

### 비용 최적화 전략

1. **가능하면 서버리스 사용:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **유휴 상태일 때 에이전트를 0으로 축소:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus에 일괄 처리 사용:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **자주 사용하는 결과 캐시:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## 모범 사례

### ✅ 해야 할 일:

1. **멱등성 작업 사용**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **포괄적인 로깅 구현**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **상관관계 ID 사용**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **메시지 TTL 설정 (수명)**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **배달 못한 편지 큐 모니터링**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ 하지 말아야 할 일:

1. **순환 종속성을 만들지 마세요**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **에이전트 스레드를 차단하지 마세요**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **부분 실패를 무시하지 마세요**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **무한 재시도를 사용하지 마세요**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## 문제 해결 가이드

### 문제: 메시지가 큐에 걸려 있음

**증상:**
- 큐에 메시지가 쌓임
- 에이전트가 처리하지 않음
- 작업 상태가 "pending"으로 멈춰 있음

**진단:**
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

**해결 방법:**

1. **에이전트 복제본 수 늘리기:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **배달 못한 편지 큐 확인:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### 문제: 작업 시간 초과/완료되지 않음

**증상:**
- 작업 상태가 "in_progress"
- 일부 에이전트는 완료하지만 다른 에이전트는 완료하지 않음
- 오류 메시지가 없음

**진단:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**해결 방법:**

1. **집계기에 타임아웃 구현 (연습 1)**

2. **Azure Monitor를 사용해 에이전트 실패 여부 확인:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **모든 에이전트가 실행 중인지 확인:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## 더 알아보기

### 공식 문서
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI 에이전트 오케스트레이션 패턴](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### 이 과정의 다음 단계
- ← 이전: [용량 계획](capacity-planning.md)
- → 다음: [SKU 선택](sku-selection.md)
- 🏠 [과정 홈](../../README.md)

### 관련 예제
- [마이크로서비스 예제](../../../../examples/microservices) - 서비스 통신 패턴
- [Microsoft Foundry Models 예제](../../../../examples/azure-openai-chat) - AI 통합

---

## 요약

**학습한 내용:**
- ✅ 다섯 가지 조정 패턴 (순차, 병렬, 계층형, 이벤트 기반, 합의)
- ✅ Azure의 다중 에이전트 아키텍처 (Service Bus, Cosmos DB, Container Apps)
- ✅ 분산 에이전트 전반의 상태 관리
- ✅ 타임아웃 처리, 재시도, 회로 차단기
- ✅ 분산 시스템 모니터링 및 디버깅
- ✅ 비용 최적화 전략

**핵심 요점:**
1. **적절한 패턴 선택** - 순서가 있는 워크플로에는 순차 패턴, 속도에는 병렬 패턴, 유연성에는 이벤트 기반 패턴
2. **상태를 신중하게 관리** - 공유 상태에는 Cosmos DB 또는 유사한 서비스 사용
3. **실패를 우아하게 처리** - 타임아웃, 재시도, 회로 차단기, 배달 못한 편지 큐
4. **모든 것을 모니터링** - 분산 추적은 디버깅에 필수적
5. **비용 최적화** - 0으로 축소하고, 서버리스를 사용하고, 캐싱 구현

**다음 단계:**
1. 실습을 완료하세요
2. 사용 사례에 맞는 다중 에이전트 시스템을 구축하세요
3. 다음 항목 학습: [SKU 선택](sku-selection.md) 을 통해 성능과 비용을 최적화하세요

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->