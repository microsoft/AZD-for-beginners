# 1장: 기초 및 빠른 시작

**📚 강좌**: [초보자를 위한 AZD](../../README.md) | **⏱️ 소요 시간**: 첫 배포를 포함해 75~120분. 추가 실습에는 더 많은 시간이 걸립니다 | **⭐ 난이도**: 초급

---

## 개요

이 장에서는 Azure Developer CLI (azd) 의 기초를 소개합니다. 핵심 개념을 배우고 도구를 설치한 다음 첫 애플리케이션을 Azure에 배포합니다.

> **검토 범위:** 이 장의 명령은 다음을 기준으로 검토했습니다 `azd 1.37.2` 11월에.
> 별도로 진행된 [12월 샘플 검증](../../examples/VALIDATION.md) 에서는
> `azd 1.40.2` 를 사용하며, 모든 강의 조각이 아니라 일부 항목에 대해 선택적으로 Azure 실시간 검사를 수행합니다.

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.
- Azure Developer CLI가 무엇인지, Azure CLI와 어떻게 다른지 이해하기
- 사용 중인 플랫폼에 AZD 설치 및 구성하기
- 다음을 사용해 첫 애플리케이션을 Azure에 배포하기 `azd up`
- 다음을 사용해 리소스 정리하기 `azd down`

---

## 📚 강의

| # | 강의 | 설명 | 시간 |
|---|--------|-------------|------|
| 1 | [AZD 기초](azd-basics.md) | 핵심 개념, 용어 및 프로젝트 구조 | 15분 |
| 2 | [설치 및 설정](installation.md) | 플랫폼별 설치 가이드 | 10분 |
| 3 | [첫 프로젝트](first-project.md) | 실습: 웹 앱을 Azure에 배포 | 20분 |
| 4 | [기존 앱 가져오기](bring-your-own-app.md) | 이미 보유한 기존 프로젝트에 azd 추가 | 15분 |
| 5 | [개발 컨테이너 및 Codespaces](dev-containers.md) | 개발 컨테이너를 사용한 재현 가능한 azd 환경 | 15분 |

---

## ✅ 여기서 시작: 설정 확인

시작하기 전에 로컬 컴퓨터가 1장 템플릿을 사용할 준비가 되었는지 확인하세요.

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

스크립트에서 누락된 도구를 알리면 먼저 해당 도구를 설치한 후 이 장을 계속 진행하세요.

---

## 🚀 빠른 시작

Docker를 실행한 상태에서 저장소 루트에서 다음 Bash 명령을 실행하세요. 다음을 사용하세요.
관리되는 로컬 Flask 샘플. 이전 todo 템플릿은 보관 처리되었습니다.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

예상되는 상태 응답: HTTP 200과 `"status": "healthy"`를 확인하세요. CRUD 검사를 하려면
[샘플 가이드](../../../../examples/container-app/simple-flask-api) 를 따르세요.
Azure에서 리소스가 제거되었는지 확인하세요. 기본적으로 force나 purge를 사용하지 마세요.

---

## ✅ 성공 기준

이 장을 마치면 다음을 할 수 있어야 합니다.

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 탐색

| 방향 | 장 |
|-----------|---------|
| <strong>다음</strong> | [2장: AI 우선 개발](../chapter-02-ai-development/README.md) |
| <strong>건너뛰기</strong> | [3장: 구성](../chapter-03-configuration/README.md) |

---

## 📖 관련 자료

- [명령어 요약표](../../resources/cheat-sheet.md)
- [FAQ](../../resources/faq.md)
- [용어집](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->