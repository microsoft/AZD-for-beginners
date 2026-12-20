# Chapter 6: 배포 전 계획 및 검증

**📚 강좌**: [초보자를 위한 AZD](../../README.md) | **⏱️ 소요 시간**: 읽는 데 2~4시간; 실습을 수정하는 데 추가 시간 필요 | **⭐ 복잡도**: 중급~고급

---

## 개요

이 장에서는 애플리케이션을 배포하기 전에 필요한 계획 및 검증 단계를 다룹니다. 적절한 용량 계획, SKU 선택, 사전 점검을 통해 비용이 많이 드는 실수를 방지하는 방법을 알아보세요.

> **검토 범위:** 이 장의 명령 지침은 다음을 기준으로 검토했습니다 `azd 1.37.2`
> 11월에. 별도의 [12월 샘플 검증](../../examples/VALIDATION.md)
> 은 다음을 사용하며 `azd 1.40.2` 미리 보기와 할당량은 용량 예약이 아님을 보여줍니다
> 분량이 더 긴 강의 자료가 완전한 배포 프로젝트인 것은 아닙니다.

## 학습 목표

이 장을 마치면 다음을 수행할 수 있습니다.
- 배포 전에 사전 점검 실행
- 용량 계획 수립 및 리소스 요구 사항 추정
- 비용 최적화를 위한 적절한 SKU 선택
- 모니터링을 위해 Application Insights 구성
- 다중 에이전트 조정 패턴과 배포 요구 사항 이해

---

## 📚 강의

| # | 강의 | 설명 | 시간 |
|---|--------|-------------|------|
| 1 | [사전 점검](preflight-checks.md) | 배포 전에 구성 유효성 검사 | 15분 |
| 2 | [용량 계획](capacity-planning.md) | 리소스 요구 사항 추정 | 20분 |
| 3 | [SKU 선택](sku-selection.md) | 적절한 가격 책정 계층 선택 | 15분 |
| 4 | [Application Insights](application-insights.md) | 모니터링 구성 | 20분 |
| 5 | [조정 패턴](coordination-patterns.md) | 고급 다중 에이전트 오케스트레이션 설계 | 60~75분 |

---

## 🚀 빠른 시작

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ 배포 전 체크리스트

### 이전에 `azd provision`

- [ ] 지역의 할당량 확인
- [ ] 적절한 SKU 선택
- [ ] 비용 추정 검토
- [ ] 명명 규칙 일관성 확인
- [ ] 보안/RBAC 구성

### 이전에 `azd deploy`

- [ ] 환경 변수 설정
- [ ] Key Vault에 비밀 저장
- [ ] 연결 문자열 확인
- [ ] 상태 확인 구성

---

## 💰 SKU 선택 가이드

| 워크로드 | 개발 | 프로덕션 |
|----------|-------------|------------|
| Container Apps | 사용량 기반 | 측정된 부하를 바탕으로 사용량 기반 또는 전용 워크로드 프로필 선택 |
| App Service | B1/B2 | P1v3 이상 |
| Azure OpenAI 모델 | 지원되는 종량제 배포 유형 | 종량제 또는 프로비저닝된 처리량; 모델/지역에 따라 다름 |
| AI Search | 무료/제한 내에서 Basic | 인덱스, 복제본 및 쿼리 부하에 맞게 크기를 조정한 Basic 또는 Standard 계층 |

---

## 🔗 탐색

| 방향 | 장 |
|-----------|---------|
| <strong>이전</strong> | [Chapter 5: 다중 에이전트](../chapter-05-multi-agent/README.md) |
| <strong>다음</strong> | [Chapter 7: 문제 해결](../chapter-07-troubleshooting/README.md) |

---

## 📖 관련 리소스

- [구성 가이드](../chapter-03-configuration/configuration.md)
- [배포 가이드](../chapter-04-infrastructure/deployment-guide.md)
- [일반적인 문제](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->