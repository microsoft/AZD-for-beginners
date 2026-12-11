# 2장: AI 우선 개발

**📚 과정**: [초보자를 위한 AZD](../../README.md) | **⏱️ 소요 시간**: 워크숍 포함 4~5시간 | **⭐ ⭐ 난이도**: 중급

---

## 개요

이 장에서는 Azure Developer CLI와 Microsoft Foundry 서비스를 사용해 AI 기반 애플리케이션을 배포하는 방법을 다룹니다. 간단한 AI 채팅 앱부터 도구를 사용하는 지능형 에이전트까지 살펴봅니다.

> **Foundry GA 업데이트 (2026-11-09):** 해당 `microsoft.foundry` 1.0 번들은 [정식 출시되었습니다](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). 다음을 사용하세요 `azd >= 1.37.0`; 평가는 별도로 설치해야 합니다. [호스팅 에이전트 안내서](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 에서는 로컬 Agent Inspector 테스트와 원격 코드 배포를 다룹니다. 이는 문서 검토이며 실제 배포 검증은 아닙니다. 선택적 미리 보기 기능은 각각의 상태를 유지합니다.

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.
- 미리 빌드된 AZD 템플릿을 사용해 AI 애플리케이션 배포
- Microsoft Foundry와 AZD의 통합 이해
- GA 번들을 설치하고 호스팅 에이전트의 소스를 Foundry에 배포하기 전에 로컬에서 테스트
- 검토 `azure.yaml`, 평가 자산, 새 프로젝트와 기존 프로젝트의 정리 방법
- 도구를 사용하는 AI 에이전트 구성 및 사용자 지정
- RAG (검색 증강 생성) 애플리케이션 배포

---

## 📚 강의

| # | 강의 | 설명 | 시간 |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry 통합](microsoft-foundry-integration.md) | GA 번들, 호스팅 에이전트의 로컬-클라우드 워크플로 및 평가 | 60분 |
| 2 | [AI 에이전트 가이드](agents.md) | 도구를 사용하는 지능형 에이전트 배포 | 45분 |
| 3 | [AI 모델 배포](ai-model-deployment.md) | AI 모델 배포 및 구성 | 30분 |
| 4 | [AI 워크숍 실습](ai-workshop-lab.md) | 실습: 템플릿을 살펴보고 변환 계획 세우기 | 2~3시간 |

---

## 🚀 빠른 시작

새 빈 디렉터리에서 옵션 하나를 선택하세요. 뒤에 오는 `.` 은 현재 디렉터리를 초기화합니다. 그렇지 않으면 AZD는 셸의 작업 디렉터리를 변경하지 않고 하위 디렉터리를 만들 수 있습니다.

의 **GA 호스팅 에이전트 코드 배포 경로**, 는 [단계별 안내서](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)부터 시작하세요. AZD 1.37.0 이상, 최신 uv, Python 3.13 이상, Foundry 권한 및 모델 할당량이 필요합니다. 아래의 전체 애플리케이션 템플릿은 이 안내서의 필수 조건이 아니라 대안입니다.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 주요 AI 템플릿

| 템플릿 | 설명 | 서비스 |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | 인용을 포함한 RAG 채팅 | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | 도구를 사용하는 AI 에이전트 | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 기본 AI 채팅 | OpenAI + Container Apps |

---

## 💰 비용 고려 사항

다음은 예시 범위이며 견적이나 상한액이 아닙니다. 모델 트래픽, Search/컴퓨팅 SKU, 지역 및 선택적 기능에 따라 비용이 이 범위를 초과할 수 있습니다. 프로비저닝 전에 선택한 샘플의 최신 가격 안내를 확인하세요.

| 환경 | 월간 예상 비용 |
|-------------|----------------------|
| 개발 | $80-150 |
| 스테이징 | $150-300 |
| 프로덕션 | $300-3,500+ |

**정리:** 확인 `azd down` 한 후 진행하세요. 새로 만든 Foundry 프로젝트의 경우 리소스 그룹과 그 안의 모든 항목이 삭제됩니다. 기존 Foundry 프로젝트를 재사용하는 경우 프로젝트와 에이전트 리소스는 유지됩니다. 원치 않는 리소스를 별도로 제거하려면 [안내서의 정리 지침](microsoft-foundry-integration.md#7-clean-up-deliberately) 을 따르세요.

---

## 🔗 탐색

| 방향 | 장 |
|-----------|---------|
| <strong>이전</strong> | [1장: 기초](../chapter-01-foundation/README.md) |
| <strong>다음</strong> | [3장: 구성](../chapter-03-configuration/README.md) |
| <strong>건너뛰기</strong> | [8장: 프로덕션 패턴](../chapter-08-production/README.md) |

---

## 📖 관련 자료

- [AI 문제 해결](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [프로덕션 AI 모범 사례](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->