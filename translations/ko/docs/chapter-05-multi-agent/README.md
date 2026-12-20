# 5장: 멀티 에이전트 AI 솔루션

**📚 과정**: [초보자를 위한 AZD](../../README.md) | **⏱️ 소요 시간**: 2~3시간 | **⭐ 복잡도**: 고급

---

## 개요

이 장에서는 고급 멀티 에이전트 아키텍처 패턴, 에이전트 오케스트레이션, 프로덕션 배포에 필요한 설계 작업을 다룹니다.

> **검토 범위:** 이 장의 명령 안내는 다음을 기준으로 검토했습니다 `azd 1.37.2`
> 11월에. [12월 샘플 검증](../../examples/VALIDATION.md)
> 에서는 `azd 1.40.2`를 사용합니다. 소매 모델 호출은 작동하는 멀티 에이전트 애플리케이션을 입증하지 않습니다.

## 학습 목표

이 장을 마치면 다음을 수행할 수 있습니다.
- 멀티 에이전트 아키텍처 패턴 이해
- 협업하는 AI 에이전트 시스템 배포
- 에이전트 간 통신 구현
- 프로덕션 환경 이전에 구현 및 운영 요구 사항 파악

---

## 📚 강의

| # | 강의 | 설명 | 시간 |
|---|--------|-------------|------|
| 1 | [멀티 에이전트 기본](multi-agent-basics.md) | 실습: 다음을 사용해 작동하는 멀티 에이전트 앱 배포 `azd up` | 45분 |
| 2 | [조정 패턴](../chapter-06-pre-deployment/coordination-patterns.md) | 에이전트 오케스트레이션 전략 (은 6장에서 계속됩니다) | 30분 |
| 3 | [ARM 템플릿 배포](../../examples/retail-multiagent-arm-template/README.md) | 인프라 스캐폴드 및 합성 모델 검사; 에이전트 애플리케이션은 없음 | 계획에 따라 다름 |

> **1강부터 시작하세요.** 이 장에서 완전히 실습하며 배포할 수 있는 유일한 강의입니다. 2강은 6장 (에 있으며, 배포 전 계획과 공유됩니다), 그리고 [소매 멀티 에이전트 솔루션](../../examples/retail-scenario.md) 은 아키텍처 청사진, 즉 설계 참고 자료이지 한 번의 명령으로 실행되는 템플릿이 아닙니다.

---

## 🚀 빠른 시작

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **어떤 접근 방식?** 을 사용해 작동하는 샘플에서 시작하세요. 다음을 사용해 `azd init --template` 대화형으로 진행하거나, `azd ai agent init` 최신 에이전트 프로젝트를 채택하세요. 자세한 내용은 `azd ai agent init --template <path-to-azure.yaml>` 를 참조하세요. [AZD AI CLI 참조](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 버전 요구 사항 및 평가 마이그레이션에 대한 내용입니다.

이러한 대안은 각각 별도의 빈 폴더에서 실행하세요. GA Foundry 워크플로에는 다음이 필요합니다 `azd >= 1.37.0`; 대화형 흐름에서는 조정 강의의 사용자 지정 Service Bus 파이프라인을 생성하지 않습니다. 로컬 테스트, 코드 배포, 새 프로젝트와 재사용 프로젝트의 정리 방법은 다음을 따르세요 [호스팅 에이전트 안내](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 멀티 에이전트 아키텍처

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 주요 솔루션: 소매 멀티 에이전트

다음 [소매 멀티 에이전트 솔루션](../../examples/retail-scenario.md) 은 다음 아키텍처를 제안합니다. 이 에이전트들은 자리 표시자
컨테이너로 구현된 것이 아닙니다.
컨테이너:

- **고객 에이전트**: 사용자 상호 작용 및 선호 사항 처리
- **재고 에이전트**: 재고 및 주문 처리 관리
- <strong>오케스트레이터</strong>: 에이전트 간 조정
- **공유 메모리**: 에이전트 간 컨텍스트 관리

### 사용 서비스

| 서비스 | 용도 |
|---------|---------|
| Microsoft Foundry 모델 | 언어 이해 |
| Azure AI Search | 제품 카탈로그 |
| Cosmos DB | 에이전트 상태 및 메모리 |
| Container Apps | 에이전트 호스팅 |
| Application Insights | 모니터링 |

---

## 🔗 탐색

| 방향 | 장 |
|-----------|---------|
| <strong>이전</strong> | [4장: 인프라](../chapter-04-infrastructure/README.md) |
| <strong>다음</strong> | [6장: 배포 전](../chapter-06-pre-deployment/README.md) |

---

## 📖 관련 리소스

- [AI 에이전트 가이드](../chapter-02-ai-development/agents.md)
- [프로덕션 AI 실무](../chapter-08-production/production-ai-practices.md)
- [AI 문제 해결](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->