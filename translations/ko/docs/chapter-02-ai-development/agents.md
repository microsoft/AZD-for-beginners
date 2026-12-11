# Azure Developer CLI를 사용한 AI 에이전트

**챕터 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 2 - AI 우선 개발
- **⬅️ 이전**: [Microsoft Foundry 통합](microsoft-foundry-integration.md)
- **➡️ 다음**: [AI 모델 배포](ai-model-deployment.md)
- **🚀 고급**: [다중 에이전트 솔루션](../../examples/retail-scenario.md)

---

## 소개

AI 에이전트는 환경을 인식하고, 결정을 내리고, 특정 목표를 달성하기 위해 행동을 취할 수 있는 자율 프로그램입니다. 프롬프트에 응답하는 단순한 챗봇과 달리 에이전트는 다음을 수행할 수 있습니다.

- **도구 사용** - API 호출, 데이터베이스 검색, 코드 실행
- **계획 수립 및 추론** - 복잡한 작업을 여러 단계로 나누기
- **컨텍스트에서 학습** - 메모리를 유지하고 동작을 조정하기
- <strong>협업</strong> - 다른 에이전트와 함께 작업하기 (다중 에이전트 시스템)

이 가이드에서는 Azure Developer CLI를 사용하여 AI 에이전트를 Azure에 배포하는 방법을 보여 줍니다 (azd).

대화 컨텍스트를 사용하는 것은 모델 학습이 아닙니다. 영구 메모리, 액세스 제어 및 보존은 애플리케이션에서 구현해야 합니다/구성해야 합니다.

> **Foundry GA 업데이트 (2026-11-09):** 정식 출시된 `microsoft.foundry` 1.0 번들을 설치하세요. 번들을 사용하면 `azd >= 1.37.0`평가 기능은 별도로 설치해야 합니다. 선택적 미리 보기 기능과 아래의 클래식 SDK 조각은 번들 발표를 통해 GA로 승격된 것이 아닙니다. 이 지침은 실시간 Azure 배포가 아니라 [GA 발표](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) 및 문서를 기반으로 합니다.

## 학습 목표

이 가이드를 완료하면 다음을 수행할 수 있습니다.
- AI 에이전트가 무엇이며 챗봇과 어떻게 다른지 이해하기
- AZD를 사용하여 미리 빌드된 AI 에이전트 템플릿 배포하기
- 사용자 지정 에이전트를 위한 Foundry Agents 구성하기
- 기본 에이전트 패턴 구현하기 (도구 사용, RAG, 다중 에이전트)
- 배포된 에이전트 모니터링 및 디버그하기

## 학습 성과

이 과정을 마치면 다음을 수행할 수 있습니다.
- 단일 명령으로 AI 에이전트 애플리케이션을 Azure에 배포하기
- 에이전트 도구와 기능 구성하기
- 검색 증강 생성 구현하기 (RAG) 에이전트와 함께
- 복잡한 워크플로를 위한 다중 에이전트 아키텍처 설계하기
- 일반적인 에이전트 배포 문제 해결하기

---

## 🤖 에이전트는 챗봇과 어떻게 다른가요?

| 기능 | 챗봇 | AI 에이전트 |
|---------|---------|----------|
| <strong>동작</strong> | 프롬프트에 응답함 | 자율적으로 작업을 수행함 |
| <strong>도구</strong> | 검색 또는 도구를 사용할 수 있음 | 일반적으로 목표 지향적 반복 과정에서 도구를 사용함 |
| <strong>메모리</strong> | 애플리케이션에 따라 다름 | 명시적으로 구현한 경우에만 영구 메모리를 사용함 |
| <strong>계획</strong> | 단일 응답 | 다단계 추론 |
| <strong>협업</strong> | 단일 개체 | 다른 에이전트와 함께 작업할 수 있음 |

### 간단한 비유

- <strong>챗봇</strong> = 안내 데스크에서 질문에 답하는 친절한 직원
- **AI 에이전트** = 대신 전화를 걸고, 약속을 예약하고, 작업을 완료해 주는 개인 비서

---

## 🚀 빠른 시작: 첫 번째 에이전트 배포

다음 중 하나의 옵션을 선택하세요: **비어 있는 새 작업 디렉터리**. 끝에 오는 `.` 명령은 해당 디렉터리에 초기화합니다. 대상을 명시하지 않으면 현재 AZD에서 템플릿 이름의 하위 디렉터리를 만들 수 있으며 셸의 디렉터리는 변경되지 않습니다. 각 템플릿은 별도의/디렉터리에 환경을 유지하세요.

아래의 시간 및/비용 범위는 예시일 뿐, 검증된 견적이 아닙니다. 배포 전에 각 샘플의 최신 필수 구성 요소, 가격, 모델 할당량 및 선택적 서비스를 확인하세요.

### 옵션 1: Foundry Agents 템플릿 (권장)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**배포되는 항목:** 샘플의 현재 인프라와 선택한 옵션에 따라 모델, 도구, 호스팅 및 모니터링 리소스가 결정됩니다. 프로비저닝하기 전에 README와 `infra/` 를 검토하세요. 모든 에이전트 템플릿에 Search 또는 웹 인터페이스가 포함된다고 가정하지 마세요.

**시간:** ~15~20분
**비용:** ~$100-150/월 (개발)

### 옵션 2: Prompty를 사용한 창작 글쓰기 에이전트

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**배포되는 항목:** FastAPI 기반/Azure OpenAI, Bing Grounding 및 Azure AI Search를 사용하는 Prompty 다중 에이전트 글쓰기 샘플입니다. 이전 `agent-openai-python-prompty` 리포지토리는 이곳으로 리디렉션됩니다. Azure Functions 기반의 최소 날씨 에이전트 템플릿이 아닙니다. 호스팅, 모델 할당량 및 Bing Grounding 필수 구성 요소는 최신 README의 안내를 따르세요.

**시간:** ~10~15분
**비용:** ~$50-100/월 (개발)

### 옵션 3: RAG 채팅 에이전트

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**배포되는 항목:**
- ✅ Microsoft Foundry Models
- ✅ 샘플 데이터가 포함된 Azure AI Search
- ✅ 문서 처리 파이프라인
- ✅ 인용이 포함된 채팅 인터페이스

**시간:** ~15~25분
**비용:** ~$80-150/월 (개발)

### 옵션 4: GA Foundry 번들을 사용한 호스팅 에이전트

다음 [전체 호스팅 에이전트 안내](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 에서 기본 Python Agent Framework Responses API 샘플을 확인하세요. 이 코드 배포 경로에는 Python 3.13 이상, 최신 uv, Foundry 권한 및 지역별 모델 할당량이 필요합니다. Azure CLI 자격 증명을 사용할 때는 로컬 SDK 호출을 별도로 인증하세요.

```bash
azd auth login
azd ext install microsoft.foundry
```

빈 디렉터리에서 샘플을 초기화합니다.

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

새 프로젝트 또는 기존 프로젝트를 선택하고 `azure.yaml`를 검토한 다음 실행하세요. `azd provision`를 사용하여 Agent Inspector를 열고, 같은 디렉터리의 다른 터미널에서 `azd ai agent run` 를 실행하세요. 로컬에서 확인한 후 `azd ai agent invoke --local "Explain how this agent is hosted."`및 `azd deploy` 를 사용하여 배포된 응답을 비교하세요. Foundry는 업로드된 소스를 원격으로 빌드하므로 로컬 컨테이너 빌드는 필요하지 않습니다. `azd ai agent invoke "Explain how this agent is hosted."` 를 실행하세요. Foundry는 업로드된 소스를 원격으로 빌드하므로 로컬 컨테이너 빌드는 필요하지 않습니다.

**사용 시기 `azd ai agent init` 와 `azd init --template`:**

| 접근 방식 | 가장 적합한 용도 | 작동 방식 |
|----------|----------|------|
| `azd init --template` | 작동하는 샘플 앱에서 시작 | 코드와 인프라가 포함된 전체 템플릿 리포지토리를 복제함 |
| `azd ai agent init --template` | 최신 Foundry 에이전트 프로젝트 채택 | 를 사용함 `azure.yaml` 프로젝트 문서 및 정의 |

> **팁:** 옵션 1~3은 전체 애플리케이션 템플릿에서 시작하고, 옵션 4에서는 GA 호스팅 에이전트 워크플로를 안내합니다. 두 초기화 명령 모두 레거시 에이전트 매니페스트를 자동으로 마이그레이션하지 않습니다. 기존 프로젝트에 에이전트 정의를 직접 추가하려면 다음을 참조하세요. [초기화 및 마이그레이션 안내](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

설치 `azure.ai.evaluations` 를 별도로 실행하여 테스트 데이터를 생성하고 검토하세요./평가를 구성하고 이를 실행하세요. `azd ai eval`최적화는 호환되는 평가를 다시 사용할 수 있습니다. 후보를 검토한 후 명시적으로 배포하세요. 다음 안내를 따르세요. [평가 워크플로](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 및 [최적화 마이그레이션](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) 을 참조하세요. 재사용한 Foundry 프로젝트의 리소스는 실행 후에도 남아 있습니다. `azd down`; 새로 만든 프로젝트의 리소스 그룹은 삭제됩니다. 다음을 참조하세요. [안내에 따른 정리](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ 에이전트 아키텍처 패턴

### 패턴 1: 도구를 사용하는 단일 에이전트

가장 간단한 에이전트 패턴으로, 하나의 에이전트가 여러 도구를 사용할 수 있습니다.

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**적합한 용도:**
- 고객 지원 봇
- 리서치 도우미
- 데이터 분석 에이전트

**관련 애플리케이션 샘플:** `azure-search-openai-demo` 은 일반적인 임의 도구 에이전트 반복 과정이 아니라 RAG를 보여 줍니다.

### 패턴 2: RAG 에이전트 (검색 증강 생성)

응답을 생성하기 전에 관련 문서를 검색하는 에이전트입니다.

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**적합한 용도:**
- 엔터프라이즈 지식 기반
- 문서 질의응답 시스템
- 규정 준수 및 법률 리서치

**AZD 템플릿:** `azure-search-openai-demo`

### 패턴 3: 다중 에이전트 시스템

여러 전문 에이전트가 복잡한 작업을 함께 수행합니다.

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**적합한 용도:**
- 복잡한 콘텐츠 생성
- 다단계 워크플로
- 다양한 전문성이 필요한 작업

**자세히 알아보기:** [다중 에이전트 조정 패턴](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ 에이전트 도구 구성

에이전트는 도구를 사용할 수 있을 때 강력해집니다. 일반적인 도구를 구성하는 방법은 다음과 같습니다.

### Foundry Agents의 도구 구성

이 **클래식 Agent Service SDK 조각** 은 `azure-ai-projects==1.0.0` 및 `azure-ai-agents==1.1.0` 를 대상으로 합니다 `azure-identity`. 이는 최신 Foundry 템플릿에서 사용하는 새로운 버전 관리 에이전트/Responses API도 아니며 `azure.ai.agents` AZD 확장 (서로 다른 패키지인)을 클래식 Foundry 프로젝트 엔드포인트로 설정하고 `PROJECT_ENDPOINT` 을 기존의 지원되는 모델 배포로 설정하세요. 다음을 사용하여 `MODEL_DEPLOYMENT_NAME` 로컬에서 인증하고 필요한 프로젝트 권한을 부여하세요. `az login` 로컬에서 인증하고 필요한 프로젝트 권한을 부여하세요.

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

함수 스키마를 등록해도 서비스에서 Python이 실행되는 것은 아닙니다. 이 SDK에서는 `enable_auto_function_calls` 와 `agents.runs.create_and_process(...)` 를 사용하여 등록된 콜백을 클라이언트 프로세스에서 실행합니다. 다음을 참조하세요. [릴리스된 SDK 예제](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py). 작업을 마치면 클라이언트를 닫고 데모 에이전트와/스레드를 삭제하세요.

### 환경 구성

다음 이름은 **사용자 지정 템플릿의 예시 입력값이지**, 기본 제공 AZD 스위치가 아닙니다. 먼저 각 값을 `infra/main.parameters.json`, 인프라 및 애플리케이션 코드에 연결하세요. `azd env set` 만으로는 에이전트의 도구나 지침이 변경되지 않습니다.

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

## 📊 에이전트 모니터링

### Application Insights 통합

선택한 템플릿이 Application Insights를 프로비저닝하고 계측을 구성하는 경우:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### 추적할 주요 메트릭

| 메트릭 | 설명 | 목표 |
|--------|-------------|--------|
| 응답 지연 시간 | 응답 생성 시간 | < 5초 |
| 토큰 사용량 | 요청당 토큰 수 | 비용 모니터링 |
| 도구 호출 성공률 | 성공한 도구 실행 비율 | > 95% |
| 오류율 | 실패한 에이전트 요청 | < 1% |
| 사용자 만족도 | 피드백 점수 | > 4.0/5.0 |

### 에이전트 사용자 지정 로깅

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

> **참고:** 필수 패키지를 설치하세요. `pip install azure-monitor-opentelemetry`. 이 패키지에는 OpenTelemetry 종속성이 포함됩니다. import 네임스페이스가 `opentelemetry`.

---

## 라는 이름의 패키지를 설치해야 한다는 뜻은 아닙니다.

### 💰 비용 고려 사항

패턴별 예상 월간 비용/이는 예시용 계획 범위이며 견적이나 지출 한도가 아닙니다. 지역, 모델 토큰, Search `azd up`.

| 컴퓨팅 SKU, 도구 세션, 스토리지 및 트래픽에 따라 이 범위를 초과할 수 있습니다. 샘플의 비용 안내와 Azure 가격을 배포 전에 확인하세요. | 패턴 | 개발 환경 |
|---------|-----------------|------------|
| 프로덕션 | $50-100 | $200-500 |
| 단일 에이전트 | $80-150 | $300-800 |
| RAG 에이전트 (다중 에이전트) | $150-300 | $500-1,500 |
| 에이전트 2~3개 | $300-500 | $1,500-5,000+ |

### 엔터프라이즈 다중 에이전트

1. **비용 최적화 팁** (간단한 작업에는 gpt-4.1-mini를 사용하세요)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **템플릿에서 이 입력값을 사용하는 경우에만.** 안전하고 반복적인 쿼리에 범위가 지정된 캐싱을 구현하세요/캐시 키에는 테넌트 `agent.run()` 사용자 권한 부여, 모델 배포, 지침 및 검색 버전을 포함하고 만료 시간을 설정하세요. 프로세스 전체에서 공유하는 쿼리만 사용하는 캐시에 비공개 대화 응답을 저장하지 마세요. SDK 에이전트 객체에는 일반적인

3. **메서드가 없습니다.**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **실행별 토큰 한도를 설정하세요**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   사용하지 않을 때는 해당하는 Container Apps를 0으로 축소하세요 `azd provision` 다음으로 인프라 변경을 적용하세요. `azd up`또는/. 0으로 축소하려면 적절한 트리거가 필요하며 Search, 스토리지 또는 모델 도구 요금은 중단되지 않습니다.

---

## 🔧 에이전트 문제 해결

### 일반적인 문제 및 해결 방법

<details>
<summary><strong>❌ 에이전트가 도구 호출에 응답하지 않음</strong></summary>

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

**일반적인 원인:**
- 도구 함수 시그니처 불일치
- 필수 권한 누락
- API 엔드포인트에 액세스할 수 없음
</details>

<details>
<summary><strong>❌ 에이전트 응답 지연 시간이 김</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**최적화 팁:**
- 스트리밍 응답 사용
- 응답 캐싱 구현
- 컨텍스트 창 크기 줄이기
</details>

<details>
<summary><strong>❌ 에이전트가 부정확하거나 환각된 정보를 반환함</strong></summary>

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
지침과 검색은 위험을 줄일 수 있지만 사실에 부합하는 답변을 보장하지는 않습니다. 정답이 알려진 질문을 사용해 근거에 부합하는 질문과 범위 밖 질문을 평가하세요.
</details>

<details>
<summary><strong>❌ 토큰 한도 초과 오류</strong></summary>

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
이 도우미는 역할,/도구 스키마, 시스템 지침, 이미지 토큰 및 프로토콜 오버헤드를 제외합니다. 이를 위한 공간과 완료 응답을 남겨 두세요. 도구 호출/결과 쌍을 분리하거나 필수 시스템 지침을 버리지 마세요. 다음을 설치하세요. `tiktoken` 별도로 설치하세요. 이 도구는 일반적인 컨텍스트 창 유효성 검사기가 아닙니다.
</details>

---

## 🎓 실습

### 실습 1: 기본 에이전트 배포 (20분)

**목표:** AZD를 사용하여 첫 번째 AI 에이전트를 배포합니다.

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

**성공 기준:**
- [ ] 에이전트가 질문에 응답함
- [ ] 다음을 통해 모니터링 대시보드에 액세스할 수 있음 `azd monitor`
- [ ] 리소스가 성공적으로 정리됨

### 실습 2: 사용자 지정 도구 추가 (30분)

**목표:** 사용자 지정 도구로 에이전트 확장하기

**시작점:** 다음의 클래식 SDK 클라이언트를 사용하세요 [도구 구성](#tool-configuration-in-foundry-agents)(다른 SDK 세대의 임의 템플릿이 아님)

1. 다음의 결정적 픽스처를 추가하세요 `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. 검색 도구 등록 및 생성 블록을 다음으로 바꾸세요:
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
3. 로컬에서 실행 (기존 Azure 프로젝트를 호출하므로 모델 사용 요금이 발생합니다):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**성공 기준:**
- [ ] 에이전트가 날씨 관련 질문을 인식함
- [ ] 도구가 올바르게 호출됨
- [ ] 응답에 날씨 정보가 포함됨

### 실습 3: RAG 에이전트 구축 (45분)

**목표:** 문서에서 질문에 답하는 에이전트 만들기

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

**성공 기준:**
- [ ] 에이전트가 업로드된 문서를 바탕으로 답변함
- [ ] 응답에 인용이 포함됨
- [ ] 범위를 벗어난 테스트 질문에 근거 없는 주장을 하지 않고 대응함 (향후 모든 질문에 대해 보장되는 것은 아닙니다)

만약 `USE_CLOUD_INGESTION=true`, 샘플의 클라우드 수집/업로드 워크플로를 대신 사용하세요. 로컬 래퍼는 의도적으로 수집을 건너뜁니다. 테스트 후에는 실행하세요 `azd down` RAG 환경에서 리소스를 검토하여 삭제할 항목을 확인하세요.

---

## 📚 다음 단계

AI 에이전트에 대해 알아보았으니, 다음 고급 주제를 살펴보세요:

| 주제 | 설명 | 링크 |
|-------|-------------|------|
| **다중 에이전트 시스템** | 여러 에이전트가 협업하는 시스템 구축 | [리테일 다중 에이전트 예제](../../examples/retail-scenario.md) |
| **조정 패턴** | 오케스트레이션 및 통신 패턴 알아보기 | [조정 패턴](../chapter-06-pre-deployment/coordination-patterns.md) |
| **프로덕션 배포** | 엔터프라이즈용 에이전트 배포 | [프로덕션 AI 모범 사례](../chapter-08-production/production-ai-practices.md) |
| **에이전트 평가** | 에이전트 성능 테스트 및 평가 | [AI 문제 해결](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI 워크숍 랩** | 실습: AI 솔루션을 AZD에 바로 배포할 수 있도록 준비 | [AI 워크숍 랩](ai-workshop-lab.md) |

---

## 📖 추가 리소스

### 공식 문서
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service 빠른 시작](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel 에이전트 프레임워크](https://learn.microsoft.com/semantic-kernel/)

### 에이전트용 AZD 템플릿
- [AI 에이전트 시작하기](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty를 활용한 창작 글쓰기 에이전트](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI 데모](https://github.com/Azure-Samples/azure-search-openai-demo)

### 커뮤니티 리소스
- [Awesome AZD - 에이전트 템플릿](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### 편집기용 에이전트 기술
- [**Microsoft Azure 에이전트 기술**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot, Cursor 또는 지원되는 모든 에이전트에서 Azure 개발을 위한 재사용 가능한 AI 에이전트 기술을 설치하세요. 다음 기술을 포함합니다: [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [배포](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy), 및 [진단](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

<strong>탐색</strong>
- **이전 강의**: [Microsoft Foundry 통합](microsoft-foundry-integration.md)
- **다음 강의**: [AI 모델 배포](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->