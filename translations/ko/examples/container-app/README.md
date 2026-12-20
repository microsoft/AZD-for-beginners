# AZD를 사용한 컨테이너 앱 배포 예제

이 디렉터리에는 소스 코드와 Dockerfile을 포함한 학습용 샘플 두 개가 있습니다.
Bicep 인프라와 `azure.yaml`가 포함됩니다. 두 샘플 모두 프로덕션 환경에 맞게 강화된 것은 아닙니다.

## 예제 선택

| 샘플 | 구현 내용 | 사전 요구 사항 |
|---|---|---|
| [간단한 Flask API](../../../../examples/container-app/simple-flask-api) | 단일 Python CRUD API, 메모리 내 항목, 상태 확인 프로브, HTTP 스케일링 | 기본적인 CLI 및 HTTP 지식 |
| [2개 서비스 마이크로서비스](../../../../examples/container-app/microservices) | Node.js 게이트웨이, 내부 전용 읽기 Python 제품 서비스, 원격 분석 및 스케일링 | 먼저 단일 서비스 샘플을 완료하세요 |

설정 및 검증을 포함해 30~60분이 걸립니다. Azure 프로비저닝 시간은 다를 수 있습니다.

## 사전 요구 사항

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 검증 명령에 사용
- 컨테이너 이미지를 빌드하기 위한 Docker와 실행 중인 데몬
- 리소스 생성 권한과 충분한 지역 할당량이 있는 Azure 구독
- 셸 예제용 Bash 또는 이에 상응하는 PowerShell 명령

```bash
azd version
az version
docker info
azd auth login
az login
```

두 도구의 로그인 세션은 서로 별개입니다. 최신 안정 버전의 azd를 사용하세요. 검토 시점의 최신
검증된 릴리스 (2026-12-10) 는 1.40.1입니다. 이전에 명시된 최소 버전은
호환성을 보장하지 않습니다.

## 빠른 시작

저장소 루트에서 실행합니다:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

예상 결과: HTTP 200 및 `"status": "healthy"`가 표시됩니다. 샘플 README를 따라 항목을 생성하고,
읽고, 업데이트하고, 삭제한 다음 로그를 확인하세요.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

초기 프로비저닝에서는 포트 80에서 공개 hello-world 이미지를 사용합니다. 서비스별
Bicep 매개 변수 파일을 사용하면 `azd deploy` 이를 빌드한 애플리케이션 이미지로 바꾸고
올바른 앱 포트와/프로브를 설정할 수 있습니다. (Flask는 8000/제품 서비스는 8080, 게이트웨이는 8080).
이 파일들을 해당 `azure.yaml` `module` 설정과 함께 유지하세요.

## 구성: 무엇이 무엇을 바꾸는가

`azure.yaml` 는 소스 디렉터리, 언어, 호스트 및 배포 모듈을 선택합니다.
컨테이너 CPU/메모리, 인그레스, 프로브, 복제본 수 및 스케일링 규칙은
에 정의됩니다. **Bicep**, 임의의 `resources`, `scale`항목이나 `regions` 서비스 속성이 아닙니다.

`azd env set SOME_VALUE ...` 는 값을 로컬에 저장합니다. 매개 변수, 환경 매핑 또는 후크가 명시적으로 값을 사용하지 않는 한 배포된
리소스는 변경되지 않습니다.
이 예제에서는 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`또는 azd 환경 값의 사용자 지정 카나리 설정을 사용하지 않습니다.
관련 Bicep을 편집하고 `azd up` 를 실행해 다시 프로비저닝하고 배포하세요.

애플리케이션 소스를 `infra/`. `project` 아래에 두지 마세요. 는 Dockerfile과 종속성 매니페스트가 들어 있는 소스
디렉터리를 가리켜야 합니다.

## 모니터링 및 비용

- `azd monitor --logs` 은 포털 보기를 엽니다. 터미널 로그 스트림은 아닙니다.
  를 실제 리소스 이름과 함께 사용하세요. `az containerapp logs show --follow` 를 사용하세요.
- 간단한 API는 stdout 로그를 기록하고, 해당 로그는 Container Apps/Log Analytics를 통해 수집됩니다.
  프로비저닝된 Application Insights 리소스는 자동으로 계측되지 않습니다.
- 마이크로서비스 게이트웨이는 Node.js Application Insights SDK를 사용합니다. Python
  서비스는 연결 문자열이 설정되면 Flask 요청, 지원되는 종속성 및 애플리케이션 로그를 위한
  지원되는 Microsoft OpenTelemetry 배포판을 사용합니다.
- 0개까지 스케일링하면 컴퓨팅 요금을 줄일 수 있지만, 레지스트리 및 로그 수집/저장소에는
  여전히 비용이 발생할 수 있습니다. 마이크로서비스 기본값은 복제본을 계속 실행합니다.
  지역과 사용량을
  [Azure 가격 계산기에서](https://azure.microsoft.com/pricing/calculator/).

## 고급 패턴 — 구현에 포함되지 않음

다음은 설계 방향일 뿐, 추가 로컬 프로젝트나 복사 후 바로 실행할 수 있는 코드 조각이 아닙니다:

- **영구 데이터 및 인증:** 메모리 내 저장소를 대체하고
  Microsoft Entra ID 인증/및 권한 부여를 추가한 뒤 프로덕션에 적용하세요.
- **블루-그린/카나리:** 배포에는 Container Apps 다중 수정 버전 모드를 사용하고 수정 버전
  레이블, 트래픽 가중치, 상태 확인 및 롤백 절차를 구성하세요.
  이 샘플에는 `deploymentStrategy: canary` azd 구성이 없습니다.
  참조: [수정 버전 관리](https://learn.microsoft.com/azure/container-apps/revisions).
- **다중 지역:** 배포에서는 Bicep으로 별도의 환경과 앱을 만들고
  전역 라우팅과 데이터 일관성을 설계하세요. 서비스 `regions` 목록은 azd
  배포 메커니즘이 아닙니다.
- **큐 작업자:** 작업자 소스와 종속성, 큐 리소스, 데이터 평면 역할이 있는 관리
  ID 및 인증된 스케일링 규칙을 추가하세요. 빈
  경로를 복사하고 `src/worker` 실행 가능한 프로젝트가 되기를 기대하지 마세요.
- **Dapr:** 에서는 구성 요소를 프로비저닝하고, 사이드카를 구성하고, 일치하는 SDK를 설치하며,
  상태 및/게시/구독 오류 처리를 구현하세요.
- **비밀:** 을 사용할 때는 가능한 경우 관리 ID와 역할 할당을 사용하세요. 단순히
  Key Vault를 만드는 것만으로 애플리케이션에 액세스 권한이 부여되거나 비밀이 로드되지는 않습니다.

## 버전 및 로컬 회귀 검사

이미지는 Node.js 26 LTS와 Python 3.15를 사용합니다. Microsoft OpenTelemetry 1.6.0은
상한이 없는 버전을 `Python >=3.10` 선언합니다. PyPI 분류자는 현재
3.14까지의 버전을 나열하지만, 이것이 3.15를 명시적으로 제외한다는 뜻은 아닙니다.
종속성은 2026-12-10에 검증된 안정 릴리스로 고정되어 있습니다.

• **Python API**: Flask 3.1.3, Werkzeug 3.1.9 및 Gunicorn 27.0.1.
• <strong>게이트웨이</strong>: Express 5.3.0, Axios 1.22.0 및 Application Insights 3.17.1.
  `npm ci` 는 커밋된 무결성 검증 잠금 파일을 사용합니다.
  호환성 재정의는 exporter `1.0.0-beta.47` 및 OpenTelemetry API를 SDK의 OpenTelemetry 2.x 종속성 그래프에 맞게 유지합니다. exporter
  `1.9.1` 는 `beta.48` 호환되지 않는 3.x 종속성 그래프를 가져옵니다. 실제 활성화된 SDK 회귀 검사로 이 경계를 검증합니다.
  이 실제 활성화된 SDK 회귀 검사로 이 경계를 검증합니다.
• **Python 원격 분석**: `microsoft-opentelemetry` 1.6.0은 더 이상 사용되지 않는
  `opencensus-ext-azure`을 대체합니다. 안정 배포판에는 업스트림 사전 릴리스
  OpenTelemetry 계측/및 exporter가 포함됩니다. 이는 지원되는 패키지의
  종속성 집합을 의미하며, 모든 전이적 패키지가 GA라는 뜻은 아닙니다.
• **이미지 가져오기**: 에서는 각 앱에 자체 사용자 할당 관리 ID가 있으며, 이 ID에는
  레지스트리 범위의 `AcrPull`역할이 부여됩니다. 레지스트리 관리자 암호는 비활성화되어 있습니다. 배포
  주체에는 리소스 생성 권한뿐 아니라 역할 할당 생성 권한도 필요합니다.
  `LegacyRegistryPermissions` 는 ACR의 RBAC 모드를 명시적으로 선택합니다. ABAC로 `AcrPull`;
  전환하려면 다른 저장소 역할이 필요합니다.

먼저 각 샘플의 소스 테스트 명령을 실행하세요. 그런 다음 저장소 루트에서
공유 HTTP 스모크 테스트를 **로컬 컨테이너에만 대상으로 실행하세요**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

직접 제품 검사에는 제품 포트 8000을 호스트 포트 8001로 게시하세요.
URL을 설정하지 않으면 해당 샘플을 건너뜁니다. 제품 컨테이너만 중지한 다음
를 사용해 오류 `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
처리를 테스트하고 동일한 unittest 명령을 실행하세요. 그러면 (은 `PRODUCT_URL` 설정되지 않은 상태로)유지됩니다. 이후 컨테이너를 다시 시작하세요.
테스트는 실제 CRUD, 읽기 전용 제품 서비스, 게이트웨이 전달 및 정보가 정제된
503 오류를 검사합니다. Azure 작업이나 자격 증명은 필요하지 않습니다.

공식 참조: [Python 수명 주기](https://devguide.python.org/versions/),
[Node.js 릴리스](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API 및 런타임 지원](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[업스트림 릴리스 기록](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
및 [Microsoft의 온보딩 권장 사항](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker 빌드는 기본적으로 공개 PyPI/와 npm을 사용합니다. 환경에서 승인된
익명 미러를 사용한다면 `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` 또는
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`를 전달하세요. 자격 증명을 빌드
인수, 잠금 파일, `.env` 파일 또는 커밋된 소스에 넣지 마세요. npm 잠금 파일을
을 사용해 다시 생성하여 `npm install --package-lock-only --omit-lockfile-registry-resolved` 환경별 피드
계정 URL이 기록되지 않도록 하세요. 무결성 해시는 그대로 유지됩니다./계정 URL이 기록되지 않도록 하세요. 무결성 해시는 그대로 유지됩니다.

Bicep 템플릿은 안정 API를 사용합니다:
[Container Apps/환경 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[레지스트리 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
및 [리소스 그룹 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
로컬 컴파일만으로 배포 성공이 입증되지는 않습니다. 이전 Bicep 형식 번들은
최신 Registry 스키마를 사용할 수 없다고 경고할 수 있습니다.

### 검증 스냅샷 — 2026-12-10

게이트웨이 이미지는 로컬 ARM64 Docker 엔진에서 정상적으로 빌드되었습니다
(Node.js 26.15.0)로 다시 빌드하고 테스트한 두 Python 이미지 모두
`--platform linux/amd64`Python 3.15.3을 실행했습니다. 모든 이미지는 UID 1000으로 실행됩니다. 공개 패키지 CDN의 TLS 핸드셰이크가 테스트 환경에서 실패해 승인된 익명
패키지 미러를 사용했습니다. 인증서 검사는 비활성화하지 않았으며 버전을 낮추지도 않았습니다.
버전을 낮추지도 않았습니다.
`azd` 은 Container Apps 이미지 빌드 기본값으로 AMD64를 사용합니다. 로컬 이미지 테스트는
Azure에서 배포와 원격 분석 수집을 검증하는 것을 대신할 수 없습니다.

• **소스 테스트**: Flask 5개/5개, 제품 6개/6개, 게이트웨이 8개/8개가 통과했으며, 각 게이트웨이 제품 경로에 대해 실제
  5초 시간 초과 테스트도 포함했습니다. 두 Python 이미지 모두
  `python -m pip check`를 통과했습니다. 게이트웨이는 `npm ls --omit=dev` 문제를 보고하지 않았습니다.
• **HTTP 스모크 테스트**: 세 테스트 모음 모두 동적으로 할당된 루프백 포트에서 빌드된 컨테이너를 대상으로 통과했습니다. 제품 컨테이너만 중지하자
  게이트웨이에서 정보가 정제된 503 응답이 반환되었고, 컨테이너를 다시 시작하자 200 응답이 복구되었습니다.
  컨테이너를 다시 시작하자 200 응답이 복구되었습니다.
  중지 및/재시작 테스트에서는 의도적으로 관련 없는 두 테스트 모음을 건너뛰었습니다.
  이 전체 스택 검사는 처음에 Python 3.14를 사용했습니다. 3.15.3으로 업데이트한 뒤
  두 Python 이미지 모두 소스 테스트와 종속성 검사, 실제
  Gunicorn HTTP CRUD 및/읽기 전용 검사를 AMD64에서 다시 통과했습니다.
• **원격 분석 시작**: 설치된 Microsoft 배포판의 콘솔 exporter가
  오프라인에서 실제 Flask 요청 span을 내보냈습니다. Azure 내보내기와 수집은
  검증하지 않았습니다. 후속 활성화 원격 분석 회귀 검사에서 프레임워크 가져오기 순서를 수정하기 전에는
  SERVER span이 누락되는 것을 재현했습니다. Node.js에도 호환되는 OpenTelemetry 종속성 그래프가 필요했습니다. 이전의 혼합된 API 버전은
  HTTP 전용 테스트를 통과했음에도 무동작 공급자를 남겼습니다. 수정된 잠금 파일은
  이전의 피어 종속성 확인 경고 없이 생성되며, 실제 SDK는 이제 로컬에서 캡처한 요청
  및 종속성 span을 공유 추적 ID와 함께 내보냅니다.
  및 종속성 span을 공유 추적 ID와 함께/내보냅니다.
• <strong>인프라</strong>: 로컬 전용 명령으로 두 기본 템플릿과 서비스 모듈을 모두
  Bicep 0.48.1로 컴파일했습니다:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

컴파일러는 `BCP081` Registry API 2026-11-01의 (형식이 아직
로컬 컴파일러 번들에 포함되지 않았으며) 최신 Bicep이 공개되었다고 경고했습니다. 전역 도구는
업데이트하지 않았습니다. `git diff --check -- examples/container-app` 를 통과했습니다. 저장소의
오프라인 링크 검사기는 수정된 README 세 개에서 로컬 링크 15개를 검증했고, 실패는
없었습니다. (호스트에 Markdown이 없어 일회용 컨테이너에서 실행했습니다.).
이 샘플에서는 Azure 리소스
작업, 클라우드 배포, 이미지 게시 또는 실시간 원격 분석 검증을 수행하지 않았습니다. 프로비저닝,
배포 및 Azure RBAC 전파는/별도의 통합 검사입니다.
별도의 통합 검사입니다.

## 정리

샘플 디렉터리에서 실행합니다:

```bash
azd down
```

삭제 확인 메시지를 검토하고 전용 리소스 그룹이 제거되는지 확인하세요.
추가 설계와 테스트 없이는 이 샘플을 프로덕션 기준으로 사용하지 마세요.

[예제 색인](../README.md) · [과정 홈](../../README.md) ·
[Container Apps 설명서](https://learn.microsoft.com/azure/container-apps/) ·
[문제 보고](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->