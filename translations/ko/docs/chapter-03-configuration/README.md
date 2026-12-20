# 3장: 구성 및 인증

**📚 강좌**: [초보자를 위한 AZD](../../README.md) | **⏱️ 소요 시간**: 통합 실습 포함 90~150분 | **⭐ 난이도**: 중급

---

## 개요

이 장에서는 Azure Developer CLI 배포를 위한 환경 구성, 인증 패턴, 보안 모범 사례를 다룹니다.

> **검토 범위:** 이 장의 명령은 다음 버전을 기준으로 검토했습니다 `azd 1.37.2` 11월 기준입니다.
> 별도로 진행된 [12월 샘플 검증](../../examples/VALIDATION.md) 에서는
> `azd 1.40.2` 일부 라이브 Azure 검사를 포함하며, 모든 강의 조각을 대상으로 하지는 않습니다.

## 학습 목표

이 장을 완료하면 다음을 수행할 수 있습니다.
- AZD 구성 계층 구조 익히기
- 여러 환경 관리하기 (개발, 스테이징, 프로덕션)
- 관리형 ID를 사용해 안전한 인증 구현하기
- 환경별 설정 구성하기

---

## 📚 강의

| # | 강의 | 설명 | 시간 |
|---|--------|-------------|------|
| 1 | [구성 가이드](configuration.md) | 환경 설정 및 관리 | 30분 |
| 2 | [인증 및 보안](authsecurity.md) | 관리형 ID 및 RBAC 패턴 | 30분 |

---

## 🚀 빠른 시작

초기화가 이미 완료된 **azd 애플리케이션의 루트에서 실행하세요**, 강좌 저장소가 아닙니다. 해당 환경 이름이 이미 있다면 사용되지 않은 환경 이름을 사용하세요.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` 는 예시일 뿐입니다. 템플릿에서 명시적으로 사용하지 않는 한 인프라에 영향을 주지 않습니다. 일반 `azd env set` 값은 로컬에 일반 텍스트로 저장되며 안전한 비밀 저장소가 아닙니다.

---

## 🔧 구성 계층 구조

서로 다른 세 가지 구성 영역을 구분하세요. 전역 기본 설정 (`azd config`), 프로젝트 구조 (`azure.yaml`), 환경별 값 (`azd env`)입니다. 플래그는 실제로 지원하는 설정만 재정의합니다. 임의의 환경 변수를 `azure.yaml` 또는 Bicep에 일괄 적용하는 보편적인 오버레이는 없습니다.

---

## 🔐 보안 모범 사례

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 탐색

| 방향 | 장 |
|-----------|---------|
| <strong>이전</strong> | [2장: AI 개발](../chapter-02-ai-development/README.md) |
| <strong>다음</strong> | [4장: 인프라](../chapter-04-infrastructure/README.md) |

---

## 📖 관련 자료

- [배포 전 검사](../chapter-06-pre-deployment/README.md)
- [문제 해결](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->