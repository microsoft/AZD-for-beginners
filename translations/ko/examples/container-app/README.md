# AZD를 사용한 Container App 배포 예제

이 디렉터리에는 소스 코드와 Dockerfile이 포함된 두 가지 학습 샘플이 있습니다,
Bicep 인프라와 `azure.yaml`. 어느 것도 프로덕션 환경에 적합하도록 강화되지 않았습니다.

## 예제 선택

| 샘플 | 구현 내용 | 사전 요구 사항 |
|---|---|---|
| [간단한 Flask API](../../../../examples/container-app/simple-flask-api) | 단일 Python CRUD API, 메모리 내 항목, 상태 확인 프로브, HTTP 기반 스케일링 | 기본적인 CLI 및 HTTP 지식 |
| [2개 서비스 마이크로서비스](../../../../examples/container-app/microservices) | Node.js 게이트웨이, 내부 읽기 전용 Python 제품 서비스, 원격 분석 및 스케일링 | 먼저 단일 서비스 샘플을 완료하세요 |

설정 및 확인 시간을 포함해 30~60분 정도 걸립니다. Azure 프로비저닝 시간은 달라질 수 있습니다.

## 사전 요구 사항

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 확인 명령을 실행하기 위한
- 컨테이너 이미지를 빌드하려면 Docker와 실행 중인 데몬이 필요합니다
- 리소스 생성 권한과 충분한 지역별 할당량이 있는 Azure 구독
- 셸 예제에 사용할 Bash 또는 이에 상응하는 PowerShell 명령

```bash
azd version
az version
docker info
azd auth login
az login
```

두 도구의 로그인 세션은 서로 별개입니다. 최신 안정 버전 azd를 사용하세요. 현재
검토 시점에 게시된 릴리스는 1.37.2입니다. 이전에 명시된 최소 버전은
호환성을 보장하지 않습니다.

## 빠른 시작

저장소 루트에서 다음을 실행하세요:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

예상 결과: HTTP 200 및 `"status": "healthy"`가 표시됩니다. 샘플 README에 따라 항목을 생성하고,
읽고, 업데이트하고, 삭제한 다음 로그를 확인하세요.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

초기 프로비저닝에서는 포트 80을 사용하는 공개 hello-world 이미지를 사용합니다. 서비스별
Bicep 매개 변수 파일을 사용하면 `azd deploy` 이를 빌드된 애플리케이션 이미지로 바꿀 수 있습니다
그리고 올바른 앱 포트와/프로브를 지정할 수 있습니다 (Flask는 8000/제품 서비스는 8080, 게이트웨이는 8080입니다).
이 파일들을 해당 `azure.yaml` `module` 설정과 함께 보관하세요.

## 구성: 무엇을 바꾸면 무엇이 달라지나요

`azure.yaml` 소스 디렉터리, 언어, 호스트 및 배포 모듈을 선택합니다.
컨테이너 CPU/메모리, 인그레스, 프로브, 복제본 수 및 스케일링 규칙은
에서 정의하며, **Bicep**, 임의의 `resources`, `scale`또는 `regions` 서비스 속성으로 정의하지 않습니다.

`azd env set SOME_VALUE ...` 값을 로컬에 저장합니다. 매개 변수, 환경 매핑 또는 훅이 명시적으로 해당 값을
사용하는 경우에만 배포된 리소스가 변경됩니다.
이 예제에서는 azd 환경 값의 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`또는 사용자 지정 카나리 설정을 사용하지 않습니다.
관련 Bicep을 편집하고 `azd up` 를 실행해 다시 프로비저닝하고 배포하세요.

애플리케이션 소스를 `infra/`. `project` 아래에 두지 마세요. 해당 경로는
Dockerfile과 종속성 매니페스트가 있는 소스 디렉터리를 가리켜야 합니다.

## 모니터링 및 비용

- `azd monitor --logs` 포털 보기를 엽니다. 터미널 로그 스트림은 아닙니다.
  실제 리소스 이름과 함께 `az containerapp logs show --follow` 을 사용하세요.
- 간단한 API는 stdout 로그를 기록하며, 이 로그는 Container Apps/Log Analytics를 통해 수집됩니다.
  프로비저닝된 Application Insights 리소스는 자동으로 계측되지 않습니다.
- 마이크로서비스 게이트웨이는 Node.js Application Insights SDK를 사용하고, Python
  서비스는 애플리케이션 로그 추적을 내보냅니다. Python 요청의 전체/종속성 추적은
  구성되어 있지 않습니다.
- 0으로 축소하면 컴퓨팅 요금을 줄일 수 있지만, 레지스트리 및 로그 수집/저장소에는
  여전히 비용이 발생할 수 있습니다. 마이크로서비스의 기본 설정은 복제본을 계속 실행합니다.
  지역 및 사용량에 따른 비용은 다음에서 예상해 보세요:
  [Azure 가격 계산기](https://azure.microsoft.com/pricing/calculator/).

## 고급 패턴 — 구현 예제에는 포함되지 않음

다음은 설계 방향이며, 추가 로컬 프로젝트나 복사해 바로 실행할 수 있는 코드 조각이 아닙니다:

- **영구 데이터 및 인증:** 메모리 내 저장소를 바꾸고 다음을 추가하세요:
  Microsoft Entra ID 인증/프로덕션 환경에 적용하기 전 권한 부여를 구성하세요.
- **블루-그린/카나리:** Container Apps 다중 수정 버전 모드를 사용하고 다음을 구성하세요: 수정 버전
  레이블, 트래픽 가중치, 상태 확인 및 롤백 절차
  이 샘플에는 `deploymentStrategy: canary` azd 구성이 없습니다.
  자세한 내용은 [수정 버전 관리를 참조하세요](https://learn.microsoft.com/azure/container-apps/revisions).
- **다중 지역:** Bicep에서 별도의 환경과 앱을 만들고 다음을 설계하세요:
  전역 라우팅 및 데이터 일관성. 서비스 `regions` 목록은 azd
  배포 메커니즘이 아닙니다.
- **큐 작업자:** 작업자 소스, 종속성, 큐 리소스, 관리형
  데이터 평면 역할이 할당된 ID 및 인증된 스케일링 규칙을 추가하세요. 빈
  경로를 복사한 뒤 실행 가능한 `src/worker` 프로젝트가 되리라 기대하지 마세요.
- **Dapr:** 구성 요소를 프로비저닝하고, 사이드카를 구성하고, 호환되는 SDK를 설치한 다음,
  상태 관리 및/Pub/Sub 오류 처리를 구현하세요.
- **비밀:** 가능하면 관리 ID와 역할 할당을 사용하세요. 단순히
  Key Vault를 만드는 것만으로는 애플리케이션에 액세스 권한이 부여되거나 비밀이 로드되지 않습니다.

## 정리

샘플 디렉터리에서 다음을 실행하세요:

```bash
azd down
```

삭제 확인 메시지를 검토하고 전용 리소스 그룹이 삭제되는지 확인하세요.
추가 설계와 테스트 없이 이 샘플을 프로덕션 기준으로 사용하지 마세요.

[예제 색인](../README.md) · [과정 홈](../../README.md) ·
[Container Apps 설명서](https://learn.microsoft.com/azure/container-apps/) ·
[문제 신고](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->