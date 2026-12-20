# 4장: 코드형 인프라 및 배포

**📚 강좌**: [초보자를 위한 AZD](../../README.md) | **⏱소요 시간**: 읽는 데 2~3시간; 배포 연습에는 추가 시간 필요 | **⭐ 난이도**: 중급

---

## 개요

이 장에서는 코드형 인프라 (IaC) 패턴, Bicep 템플릿, 리소스 프로비저닝, Azure Developer CLI를 사용한 배포 전략을 다룹니다.

> **검토 범위:** 이 장의 명령은 11월에 다음 항목을 기준으로 검토했습니다 `azd 1.37.2` 기준.
> 별도의 [12월 샘플 검증](../../examples/VALIDATION.md) 은 다음을 사용하며
> `azd 1.40.2` 모든 강의 단편이 아니라 일부를 대상으로 Azure에서 실시간 검사를 수행합니다.

## 학습 목표

이 장을 완료하면 다음을 할 수 있습니다.
- Bicep 템플릿 구조와 구문 이해
- 다음을 사용해 Azure 리소스 프로비저닝 `azd provision`
- 다음을 사용해 애플리케이션 배포 `azd deploy`
- 블루-그린 및 롤링 배포 전략 구현

---

## 📚 강의

| # | 강의 | 설명 | 시간 |
|---|--------|-------------|------|
| 1 | [리소스 프로비저닝](provisioning.md) | AZD를 사용한 Azure 리소스 관리 | 45분 |
| 2 | [배포 가이드](deployment-guide.md) | 애플리케이션 배포 전략 | 45분 |
| 3 | [직접 템플릿 작성](custom-templates.md) | 재사용 가능한 azd 템플릿 빌드 및 게시 | 30분 |

---

## 🚀 빠른 시작

저장소 루트에서 Docker를 실행한 상태로 관리되는 Flask 샘플을 사용하세요.
먼저 미리 보기를 실행한 다음, 선택한 학습 환경에서만 프로비저닝하고 배포하세요.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

또는, `azd up` 프로비저닝과 배포를 함께 수행합니다. 다음 명령으로
추가로 반드시 실행해야 하는 단계는 아닙니다. 확인한 후에는 `azd down` 을 검토하고 확인하세요
선택한 환경의 리소스를 제거합니다.

---

## 📁 AZD 프로젝트 구조

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 필수 명령

| 명령 | 설명 |
|---------|-------------|
| `azd init` | 프로젝트 초기화 |
| `azd provision` | Azure 리소스 생성 |
| `azd deploy` | 애플리케이션 코드 배포 |
| `azd up` | 프로비저닝 + 배포 |
| `azd down` | 선택한 환경에서 관리되는 리소스를 검토하고 삭제 |

---

## 🔗 탐색

| 방향 | 장 |
|-----------|---------|
| <strong>이전</strong> | [3장: 구성](../chapter-03-configuration/README.md) |
| <strong>다음</strong> | [5장: 다중 에이전트 솔루션](../chapter-05-multi-agent/README.md) |

---

## 📖 관련 리소스

- [배포 전 확인 사항](../chapter-06-pre-deployment/README.md)
- [컨테이너 앱 예제](../../examples/container-app/README.md)
- [데이터베이스 앱 예제](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->