# 멀티 에이전트 기초 - 첫 번째 협업형 AI 시스템 배포하기

**챕터 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 5 - 멀티 에이전트 AI 솔루션
- **⬅️ 이전**: [챕터 4: 인프라](../chapter-04-infrastructure/README.md)
- **➡️ 다음**: [조정 패턴](../chapter-06-pre-deployment/coordination-patterns.md)

> 명령 안내는 릴리스된 `azd 1.37.2` 참조를 기준으로 검토했습니다. 클라우드 배포는 실행하지 않았습니다.

## 소개

앞선 챕터에서는 단일 애플리케이션을 배포했고, 챕터 2에서는 단일 AI 에이전트를 배포했습니다. 이번 강의에서는 한 단계 더 나아가 **멀티 에이전트 시스템**, 여러 전문 에이전트가 함께 작동해, 단일 에이전트로는 효과적으로 해결하기 어려운 문제를 해결합니다.

초보자에게 반가운 소식은 **새로운 명령을 배울 필요가 없다는 것입니다.** 멀티 에이전트 솔루션도 여전히 azd 프로젝트입니다. 기존에 알고 있는 워크플로 그대로 `azd init`, `azd up`테스트하고 `azd down`하면 됩니다. 달라지는 것은 앱 내부의 <em>구조</em> 뿐입니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.
- ‘멀티 에이전트’의 의미와 추가 복잡성을 감수할 만한 경우를 이해합니다
- 멀티 에이전트 시스템에서 흔히 볼 수 있는 역할을 알아봅니다 (오케스트레이터 + 전문 에이전트)
- 실제로 작동하는 멀티 에이전트 템플릿을 배포합니다: `azd up`
- 멀티 에이전트 앱을 구성하는 Azure 리소스를 이해합니다
- 솔루션을 안전하게 확인하고, 맞춤 설정하고, 삭제하는 방법을 익힙니다

## 학습 성과

이 강의를 마치면 다음을 할 수 있습니다.
- 단일 에이전트와 멀티 에이전트 시스템의 차이를 설명합니다
- 도구를 사용하는 단일 에이전트와 실제 멀티 에이전트 설계 중에서 선택합니다
- azd를 사용해 멀티 에이전트 템플릿을 처음부터 끝까지 배포하고 테스트합니다
- 각 에이전트가 어디서 실행되고 서로 어떻게 통신하는지 파악합니다
- 지속적인 요금이 발생하지 않도록 모든 리소스를 정리합니다

---

## 멀티 에이전트 시스템이란?

단일 AI 에이전트는 하나의 모델과 일련의 지침, 그리고 (필요에 따라) 몇 가지 도구로 구성됩니다. 집중된 작업에는 잘 작동하지만, 작업이 조사, 작성, 편집, 사실 확인으로 이어지는 것처럼 복잡해지면 모든 내용을 하나의 프롬프트에 넣을 경우 에이전트가 느려지고 신뢰성이 떨어지며 디버깅도 어려워집니다.

멀티 에이전트 시스템은 **작업을 전문 에이전트에게 나누어** 각 에이전트가 한 가지 일을 잘 수행하게 하고, 오케스트레이터가 이를 조정합니다.

```mermaid
graph TD
    User([User request]) --> Orchestrator[Orchestrator Agent<br/>Plans and routes the work]
    Orchestrator --> Researcher[Researcher Agent<br/>Gathers facts]
    Orchestrator --> Writer[Writer Agent<br/>Drafts content]
    Orchestrator --> Editor[Editor Agent<br/>Reviews and refines]
    Researcher --> Orchestrator
    Writer --> Orchestrator
    Editor --> Orchestrator
    Orchestrator --> Result([Final answer])
```

### 항상 볼 수 있는 두 가지 역할

| 역할 | 하는 일 | 예시 |
|------|-----|---------|
| <strong>오케스트레이터</strong> | 다음에 무엇을 할지 결정하고 *작업을 에이전트 간에 전달합니다* 에이전트 간에 작업을 전달합니다 | “먼저 조사하고, 다음에 작성한 뒤, 편집하기” |
| **전문 에이전트** | 한 가지 집중된 작업을 수행하고 결과를 반환합니다 | 사실 수집만 수행하는 ‘조사 담당자’ |

### 정말 여러 에이전트가 필요한가요?

간단하게 시작하세요. 다음 중 하나에 해당할 때만 멀티 에이전트를 고려하세요. <strong>경우에만</strong> 다음 중 하나에 해당할 때만 멀티 에이전트를 고려하세요.

- ✅ 작업에 **서로 다른 단계가 있고** 각 단계에 다른 지침이 유용한 경우 (조사와 작성, 검토)
- ✅ 시간을 절약하기 위해 전문 에이전트를 <strong>병렬로</strong> 실행하려는 경우
- ✅ 단계마다 **서로 다른 도구나 데이터 원본이 필요한 경우**
- ✅ 각 단계를 **독립적으로 테스트하고 디버깅해야 하는 경우**

작업이 단일 질의응답이나 간단한 도구 호출이라면 **도구를 사용하는 단일 에이전트가** (챕터 2) 더 간단하고 저렴하며 운영하기 쉽습니다.

> **초보자를 위한 팁:** ‘에이전트가 많을수록’ ‘더 좋다’는 뜻은 아닙니다. 에이전트가 늘어날 때마다 지연 시간과 비용이 증가하고 모니터링할 대상도 하나씩 늘어납니다. 문제가 명확하게 여러 부분으로 나뉘는 경우에만 에이전트를 추가하세요.

---

## Azure에서 멀티 에이전트를 구축하는 두 가지 방법

| 접근 방식 | 설명 | 적합한 경우 |
|----------|-----------|----------|
| **단일 에이전트 + 도구** | 함수를 호출하는 단일 Foundry 에이전트/도구 | 간단한 워크플로, 시작 단계 |
| **여러 에이전트 간 조정** | 오케스트레이터와 여러 에이전트 | 서로 다른 단계, 병렬 작업, 전문화 |

이 강의에서는 **미리 준비된 템플릿**, 을 사용한 두 번째 접근 방식에 중점을 두어, 직접 구축하기 전에 실제 멀티 에이전트 시스템의 작동 모습을 확인할 수 있도록 합니다.

---

## 실습: 작동하는 멀티 에이전트 앱 배포

다음을 배포합니다. **Contoso Creative Writer**, 조사, 제품, 작성, 편집 에이전트를 조정해 기사를 작성하는 공식 Azure 샘플입니다. 계속하기 전에 [샘플의 사전 요구 사항과 비용](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements)을 확인하세요. 모델 할당량, Azure AI Search, Bing Grounding 액세스, Python, Docker, Bash 호환 훅이 필요합니다. 모델 및 지역 사용 가능 여부는 구독에 따라 달라지며, 특정 지역을 선택한다고 배포가 보장되는 것은 아닙니다.

### 1단계: 템플릿 초기화

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> 더 많은 멀티 에이전트 템플릿은 언제든지 다음에서 둘러볼 수 있습니다. [Awesome AZD AI 갤러리](https://azure.github.io/awesome-azd/?tags=ai). 초보자에게 적합한 다른 옵션으로는 `get-started-with-ai-agents` 및 `azure-ai-travel-agents`.

### 2단계: 인증

```bash
# Required for azd workflows
azd auth login

# Also required by this sample's Azure CLI hooks
az login
```

### 3단계: 환경 확인

```bash
# init normally creates/selects an environment; confirm it before proceeding
azd env list
# Only if you need an additional environment:
# azd env new dev
```

### 4단계: 미리 보기 후 배포

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` 은 누락된 구독 및 지역 설정을 묻고 리소스를 프로비저닝한 다음 애플리케이션을 배포합니다. 미리 보기로 할당량이 확보되거나 성공이 보장되지는 않습니다. 템플릿 훅은 프로비저닝 미리 보기 중에도 실행될 수 있으므로 먼저 내용을 확인하세요. 각 **서비스 배포를** (모델 프로비저닝이 아니라):

```bash
azd deploy --timeout 1800
```

기다리는 azd의 시간을 늘리려면 다음을 사용하세요. 시간 초과가 발생해도 azd의 대기만 중단될 뿐 Azure 배포가 취소되는 것은 아닙니다. 재시도하기 전에 리소스 상태를 확인하세요.

> **비용 및 용량 관련 안내:** 멀티 에이전트 앱은 할당량을 사용하고 비용이 발생하는 AI 모델을 배포합니다. 만약 `azd up` 이 모델 할당량 오류로 실패하면 [AI 문제 해결](../chapter-07-troubleshooting/ai-troubleshooting.md) 에서 지역 및 할당량 문제를 해결하는 방법을 확인하고, 챕터 6의 [용량 계획](../chapter-06-pre-deployment/capacity-planning.md).

---

## 배포한 항목 이해하기

이와 같은 일반적인 멀티 에이전트 앱은 위 다이어그램의 역할에 직접 대응하는 Azure 리소스 집합을 프로비저닝합니다.

| 리소스 | 용도 |
|----------|----------------|
| **Microsoft Foundry / 모델** | 각 에이전트가 사용하는 언어 모델을 호스팅합니다 |
| **Azure AI Search** | 조사 에이전트가 검색할 근거 데이터에 액세스할 수 있도록 합니다 |
| **Container Apps** (또는 App Service) | 오케스트레이터 및 에이전트 코드를 호스팅합니다 |
| **Cosmos DB** (일부 샘플에서) | 공유 상태를 저장합니다/에이전트 간에 전달되는 메모리 |
| **Application Insights** | 요청을 추적하고 *에이전트 전반의 흐름을* 디버깅할 수 있도록 합니다 |

### 에이전트 간 통신 방식

대부분의 azd 멀티 에이전트 샘플에서는 **오케스트레이터가 애플리케이션 코드에서 실행됩니다** (예를 들어 Semantic Kernel이나 Microsoft Agent Framework와 같은 프레임워크를 사용합니다). 오케스트레이터는 각 전문 에이전트를 차례로 호출하고, 결과를 전달한 뒤, 최종 답변을 구성합니다. 에이전트는 다음과 같은 방식으로 컨텍스트를 공유합니다.

- **함수/도구 호출** — 오케스트레이터가 전문 에이전트를 호출하고 결과를 받습니다
- **공유 메모리** — 데이터베이스가 (대개 Cosmos DB가) 두 에이전트가 모두 읽을 수 있는 상태를 보관합니다
- **메시지/이벤트** — 결합도를 낮추려면 에이전트가 큐나 Service Bus를 통해 통신합니다

> **디버깅에 중요한 이유:** 각 단계가 분리되어 있으므로 Application Insights를 보면 <em>어느</em> 에이전트가 느리거나 실패했는지 확인할 수 있습니다. 애초에 작업을 에이전트 여러 개로 나누는 주요 이유 중 하나가 바로 이것입니다.

---

## 배포 확인

계속하기 전에 시스템이 실제로 작동하는지 확인하세요.

```bash
# Show the deployed endpoints
azd show

# Open the app's monitoring dashboard
azd monitor

# Open Application Insights Logs (not a terminal log stream)
azd monitor --logs
```

그런 다음 `azd show` 에서 앱 URL을 열고 짧은 기사를 요청하세요. 샘플의 디버그 보기를 사용해 에이전트 워크플로를 살펴보세요. Application Insights 트랜잭션 검색에 개별 단계가 표시되려면 샘플이 해당 단계를 계측하고 상관관계를 설정해야 합니다. azd는 에이전트 범위를 자동으로 추가하지 않습니다.

**성공 기준:**
- ✅ `azd show` 에 도달 가능한 엔드포인트가 표시됩니다
- ✅ 요청을 보내면 여러 단계를 거친 것이 분명한 결과가 반환됩니다
- ✅ 디버그 보기에 여러 에이전트 단계가 표시됩니다. 추적이 사용 설정된 경우 데이터가 수집된 후 해당 원격 분석 데이터도 확인하세요

---

## 맞춤 설정: 에이전트 추가 또는 조정

각 에이전트는 지침과 도구로 구성되므로 손쉽게 맞춤 설정할 수 있습니다.

1. **에이전트 정의를 찾습니다** 템플릿에서 (대개 `prompts/`, `agents/`또는 `*.prompty` 여러 파일로 구성되어 있습니다).
2. **에이전트의 지침을 조정합니다** 예를 들어 편집 에이전트에 특정 어조나 단어 수를 적용하도록 지시할 수 있습니다.
3. **코드만 다시 배포합니다** (인프라는 변경되지 않습니다):

   ```bash
   azd deploy
   ```

더 나아가 *직접 만든* Foundry 에이전트 프로젝트를 사용하려면 별도의 빈 디렉터리에서 AZD 1.37.0+와 GA 번들을 사용하세요.

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

다음을 참조하세요: [GA 호스팅 에이전트 안내](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 에서 Agent Inspector를 사용한 로컬 테스트, 원격 코드 배포, 정리 책임을 알아보세요. 또한 [AZD AI CLI 참조](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 에서는 별도의 평가 확장, 최적화, 에이전트 삭제도 다룹니다.

---

## 정리

멀티 에이전트 앱은 요금이 부과되는 여러 서비스를 실행합니다. 작업이 끝나면 모두 삭제하세요.

```bash
# Review the resources and confirm deletion interactively
azd down
```

삭제는 되돌릴 수 없습니다. 일회용 실습 환경이라면 `azd down --force --purge` 를 사용하면 삭제와 지원되는 소프트 삭제 제거 확인을 건너뜁니다. 지원되는 경우 제거는 되돌릴 수 없으며 제거 보호 기능으로 차단될 수 있습니다. 소프트 삭제는 이름 재사용과 관련된 문제이지, 그 자체로 지속적인 요금이 발생한다는 증거는 아닙니다. 정리 후에도 남아 있는 리소스와 청구 내역을 확인하세요./이름 재사용 문제이지 지속적인 요금 발생의 증거는 아닙니다. 정리 후에도 남아 있는 리소스와 청구 내역을 확인하세요.

기존 Foundry 프로젝트에 호스팅 에이전트도 초기화했다면, `azd down` 은 해당 프로젝트의 에이전트와 다른 리소스를 그대로 둡니다. 원치 않는 리소스 중 직접 소유한 것만 별도로 제거하세요. AZD 환경에서 새 Foundry 프로젝트를 만든 경우에는 `azd down` 가 리소스 그룹과 그 안의 모든 항목을 삭제합니다.

---

## 프로덕션 멀티 에이전트 시스템에 관한 참고 사항

이 저장소의 [Retail Multi-Agent Solution](../../examples/retail-scenario.md) 은 **아키텍처 청사진**, 이며, 한 번의 명령으로 배포하는 템플릿이 아닙니다. 프로덕션 소매 시스템을 어떻게 *구축할 수 있는지* 문서화하고 있으며, (전체 구축에는 상당한 노력이 필요하다고 명시합니다). 설계 참고 자료로 활용하세요 <em>이후에</em> 여기서 작동하는 샘플을 배포한 다음 활용하세요. 프로덕션 고려 사항인 (복원력, 비용, 모니터링, 거버넌스)은 계속해서 [챕터 8: 프로덕션 AI 실무](../chapter-08-production/production-ai-practices.md).

---

## 요약

- 멀티 에이전트 시스템은 오케스트레이터가 조정하는 전문 에이전트에 작업을 나누어 맡깁니다.
- 작업에 명확히 구분되는 단계, 병렬 처리 또는 단계마다 다른 도구가 필요한 경우에만 사용하세요. 그렇지 않다면 단일 에이전트를 선택하는 것이 좋습니다.
- azd 워크플로는 바뀌지 않습니다: `azd init` → `azd up` → 테스트 → `azd down`.
- 와 같은 실제 템플릿을 사용하면 `contoso-creative-writer` 오늘 바로 작동하는 멀티 에이전트 앱을 확인하고 맞춤 설정할 수 있습니다.
- 에이전트 전반의 Application Insights 추적은 멀티 에이전트 설계의 가장 실용적인 장점 중 하나입니다.

---

## 🔗 탐색

| 방향 | 강의 |
|-----------|--------|
| <strong>이전</strong> | [챕터 4: 인프라](../chapter-04-infrastructure/README.md) |
| <strong>다음</strong> | [조정 패턴](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 관련 자료

- [AI 에이전트 가이드](../chapter-02-ai-development/agents.md)
- [조정 패턴](../chapter-06-pre-deployment/coordination-patterns.md)
- [프로덕션 AI 실무](../chapter-08-production/production-ai-practices.md)
- [AI 문제 해결](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->