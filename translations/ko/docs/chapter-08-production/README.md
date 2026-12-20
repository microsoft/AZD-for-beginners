# 8장: 프로덕션 및 엔터프라이즈 패턴

**📚 코스**: [초보자를 위한 AZD](../../README.md) | **⏱️ 소요 시간**: 2~3시간 | **⭐ 복잡도**: 고급

---

## 개요

이 장에서는 프로덕션 AI 워크로드를 위한 엔터프라이즈급 배포 패턴, 보안 강화, 모니터링 및 비용 최적화를 다룹니다.

이 자료는 아키텍처 참고 자료이며, 바로 배포할 수 있는 완전한 프로덕션 템플릿은 아닙니다. 예제에는 자체 애플리케이션에서 제공하고 테스트해야 하는 통합 세부 정보가 생략되어 있습니다. 체크리스트를 읽었다고 해서 프로덕션 준비가 인증되는 것은 아닙니다.

> **Foundry GA 업데이트 (2026-11-09):** 사용하고 `azd >= 1.37.0` 일반 공급되는 `microsoft.foundry` Foundry 워크플로용 1.0 번들을 사용하세요. 평가는 별도로 설치합니다. 다음을 참조하세요: [릴리스 범위 및 마이그레이션](production-ai-practices.md#recent-release-changes-and-fixes) 및 [인증된 파이프라인 예제](production-ai-practices.md#cicd-pipeline-configuration). 이는 문서 검토이며, 실제 배포를 검증하거나 선택적 프리뷰 기능의 GA 상태를 일괄적으로 보증하는 것은 아닙니다.

> **샘플 검증 자료 (2026-12-10):** 구체적인 라이브 애플리케이션 검사 및 남은 격차는 다음을 참조하세요: [azd 1.40.2 검증 기록](../../examples/VALIDATION.md)
> 해당 검사는
> 여기에 제시된 패턴의 프로덕션 준비 상태, 복원력 또는 배포를 입증하지 않습니다.

## 학습 목표

이 장을 마치면 다음을 수행할 수 있습니다.
- 다중 지역 복원력 애플리케이션 배포
- 엔터프라이즈 보안 패턴 구현
- 포괄적인 모니터링 구성
- 대규모 환경에서 비용 최적화
- AZD를 사용해 CI/CD 파이프라인 설정

---

## 📚 강의

| # | 강의 | 설명 | 시간 |
|---|--------|-------------|------|
| 1 | [프로덕션 AI 모범 사례](production-ai-practices.md) | 엔터프라이즈 배포 패턴 | 90분 |

---

## 🚀 프로덕션 체크리스트

- [ ] 복원력을 위한 다중 지역 배포
- [ ] 인증에 관리 ID 사용 (키 사용 안 함)
- [ ] 모니터링을 위한 Application Insights
- [ ] 비용 예산 및 알림 구성
- [ ] 보안 검사 활성화
- [ ] CI/CD 파이프라인 통합
- [ ] 재해 복구 계획

---

## 🏗️ 아키텍처 패턴

### 패턴 1: 마이크로서비스 AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### 패턴 2: 이벤트 기반 AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 보안 모범 사례

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 비용 최적화

| 전략 | 주요 제약 사항 |
|----------|---------|
| 0으로 스케일링 (Container Apps) | 적절한 트리거가 필요하며, 다른 서비스에는 계속 비용이 발생합니다 |
| 개발 환경에 사용량 기반 요금제를 사용하세요 | 선택한 서비스의 가격 및 워크로드를 비교하세요 |
| 예약된 스케일링 | 지원되는 인프라를 통해 스케일링/자동화 |
| 예약 구매/프로비저닝된 용량 | 지원되는 경우에만 사용하세요. 약정으로 인해 유휴 비용이 증가할 수 있습니다 |

다음을 사용하세요: [완전한 예산 리소스 패턴](production-ai-practices.md#2-cost-monitoring-and-budgets) 유효한 시작 날짜, 청구 범위, 수신자 및 권한을 설정하세요. 예산은 알림을 보내지만 지출 한도를 설정하지는 않습니다. 절감액은 측정된 사용률에 따라 달라지며, 특정 비율의 절감이 보장되지는 않습니다.

---

## 📊 모니터링 설정

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 탐색

| 방향 | 장 |
|-----------|---------|
| <strong>이전</strong> | [7장: 문제 해결](../chapter-07-troubleshooting/README.md) |
| **코스 완료** | [코스 홈](../../README.md) |

---

## 📖 관련 리소스

- [AI 에이전트 가이드](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [다중 에이전트 솔루션](../chapter-05-multi-agent/README.md)
- [마이크로서비스 예제](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->