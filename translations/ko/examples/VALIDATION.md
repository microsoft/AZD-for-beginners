# 샘플 검증 기록

검토 날짜: **2026년 12월 10일**. 이 기록은 실행 가능한 로컬
애플리케이션과 인프라 스캐폴드, 예시용 강의 조각 및
외부 프로젝트를 구분합니다. 빌드나 모의 테스트의 성공이 배포를 입증하지는 않습니다.

## 계획 및 릴리스 기준선

1. 공개 릴리스 메타데이터와 지원 런타임/모델 수명 주기를 확인합니다.
2. 필요한 경우 로컬 애플리케이션 4개와 소매 인프라를 업데이트합니다.
3. 애플리케이션 집중 테스트, 컨테이너 빌드, 인프라 검증,
   영어 링크 검사 및 엄격한 워크숍 빌드를 실행합니다.
4. 인증, 지역 할당량 및 네트워크
   액세스가 허용되는 경우 격리된 Azure 테스트를 수행하고 차단 요인을 명시적으로 기록합니다.
5. 풀 리퀘스트를 제출하기 전에 diff에서 자격 증명을 검토합니다.

현재 안정 버전 azd 릴리스는
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
dev container는 이 핵심 CLI 버전을 고정합니다. 해당 `azd:0` 기능 태그는
별도의 버전입니다. Foundry 번들의 최소 핵심 버전인 **1.37.0**, 은
최신 릴리스라는 주장이 아니라 최소 버전입니다.

릴리스 1.40.2에서는 Bicep/Terraform
환경 대체 중 따옴표, 백슬래시 및 줄바꿈이 유지됩니다. 기존 파이프라인의 `azd pipeline config` 경우 다시 실행하고
생성된 변수 처리 방식을 검토하세요. 확장 공급자 지원은
`azd infra generate` 에서 **미리 보기**, 상태이며, 이 샘플의 요구 사항은 아닙니다.

| 종속성 | 확인한 현재 릴리스 | 업스트림 소스 |
|---|---|---|
| Python | 테스트한 애플리케이션 이미지에서 3.15.3 | [Python 다운로드](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js 릴리스](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry 배포판 | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

레지스트리 메타데이터는 설치를 입증하지 않습니다. 첫 번째 종속성 설치에서는
최신 OpenAI 버전이 없는 인덱스를 사용했습니다. 공개 PyPI에는 3.66.0이 등록되어 있었지만 해당 휠의
메타데이터/다운로드 엔드포인트에서 검증 호스트의 TLS 핸드셰이크가 실패했습니다.
동일한 **공식 GitHub 릴리스 태그 3.66.0은** 성공적으로 설치되었으며 다음을 통과했습니다.
`pip check`, 모의 회귀 테스트 6개 및 실시간 추론. 인증서 검사는 비활성화하지
않았습니다. 표준 PyPI 설치 경로는 여전히 패키지 CDN에 대한 네트워크
액세스에 따라 달라집니다.

## 애플리케이션 및 인프라 매트릭스

| 샘플 | 범위 | 검증 상태 |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | 메모리 내 CRUD 애플리케이션 | Python 3.15 AMD64 이미지, 집중 CRUD 회귀 테스트, 실제 로컬 및 배포 CRUD HTTP, 종속성 일관성, Bicep, azd 미리 보기 및 전체 Azure 배포 통과 |
| [마이크로서비스](../../../examples/container-app/microservices) | 게이트웨이 및 읽기 전용 제품 API | Node 26/Python 3.15 이미지, 집중 회귀 테스트, 실제 HTTP/장애 복구, Bicep, Azure 미리 보기/배포, 실제 서버 요청 수집 및 서비스 간 상관관계가 있는 작업 3개 통과 |
| [데이터베이스](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 컨테이너 회귀 테스트 26개, 네이티브 ODBC 18, 비루트 Gunicorn, Bicep/스키마, Azure 미리 보기 및 West US 3 배포 통과. 부트스트랩 2회 실행, 유지된 제품 5개의 새 연결 검증 및 올바른 SQL ID 확인, 관리 ID를 통한 실제 HTTP 읽기 통과 |
| [채팅](../../../examples/azure-openai-chat) | 로컬 CLI, 암호 없는 Foundry 프로젝트/모델 | 회귀 테스트 6개, 종속성 일관성, Bicep, Azure 템플릿 검증, azd 1.40.2 미리 보기/패키지/프로비저닝, 실시간 추론 및 대화 기록 통과 |
| [소매](../../../examples/retail-multiagent-arm-template) | 인프라 및 hello-world 자리표시자 | 표준/단일 지역 West US 3 배포와 두 자리표시자 HTTP 검사 통과. 후속 작업: 모델/응답/개인정보 보호 회귀 테스트 11개 및 실제 재고/임베딩 추론 통과. 아래에 설명된 대로 완전한 다중 지역 프로비저닝은 여전히 차단됨 |

채팅 기본값 `gpt-6.1-sol` (`2026-09-29`) 및 소매 재고 기본값은
`gpt-5.4-mini` (`2026-03-17`) 다음 항목으로 등록되어 있었습니다. `GenerallyAvailable` East US 2
소매 임베딩은 `text-embedding-3-small` 버전을 사용합니다. `1`, 레거시
Ada 임베딩 모델이 아닙니다. 이는 특정 날짜의 관찰 결과이며 모든 지역이나 구독에서 사용 가능하다는 보장은 아닙니다.
각 지역을 개별적으로 확인하고
사용 중단된/버전을 프로비저닝 전에 제외하세요.

새 전용 Foundry 계정/프로젝트/모델이 성공적으로 프로비저닝되었습니다. 실제
암호 없는 v1 추론은 보고된 토큰 31개와 함께 요청한 단어를 반환했습니다.
두 번째 요청은 이전 대화 컨텍스트를 올바르게 사용했습니다. 계정에는
`disableLocalAuth: true`이 보고됩니다. API 키를 가져오거나 저장하지 않았습니다.

소매 테스트는 ARM 검증과 모델 할당량의 성공이 왜
용량 예약을 의미하지 않는지 보여줍니다. East US 2 Search에서 다음을 반환했습니다. `InsufficientResourcesAvailable`.
실패한 작업을 조사했습니다. 사용자의 명시적 승인에 따라 별도의
West US 3 표준/단일 지역 테스트를 실행해 성공적으로 프로비저닝했습니다. 두 테스트의
자리표시자 엔드포인트를 확인했으며, 전체 재시도에서 Search 리소스는
표준 계층 프로비저닝 성공을 보고했습니다. 초기 테스트는
다중 지역 프로비저닝, 재고/임베딩 추론 또는 정상 작동하는
에이전트 애플리케이션을 검증하지 않았습니다. 아래 후속 작업에는 실제 재고 및 임베딩 호출이 추가되었지만,
정상 작동하는 에이전트 애플리케이션이라고 주장하지는 않습니다.

전체 기본 모델 게이트에서도 실제 구성 결함이 발견되었습니다. 현재
재고 모델은 West US 2에 없었고 선택한 지역 임베딩 SKU는
France Central에 없었습니다. 이제 기본값은 재고에 West US 3을 사용하고 임베딩에는
`GlobalStandard` 을 사용합니다. 기본 모델 4개의/버전/SKU 및 전체
할당량 검사는 구성된 세 지역 모두에서 통과했습니다. 전역 처리가 계정 지역 내 데이터 상주를
의미하지는 않습니다.

텔레메트리 업데이트는 단순한 종속성 변경이 아니라 동작 변경입니다. SDK는
웹 프레임워크를 가져오기 전에 시작되어야 합니다. Node의 OpenTelemetry 전이 종속성 그래프에는
문서화된 호환 API/내보내기 도구 재정의도 필요했습니다. 공급자 세대를 무작정 혼합하면
추적이 작동하지 않았습니다. 이제 실제 SDK span 회귀 테스트가 이를 검사하며,
다시 빌드한 Azure 이미지에서 두 서비스의 서버 span이 공유
작업 ID와 함께 출력되었습니다. 간단한 Flask 샘플은 여전히 stdout만 사용합니다. Insights 리소스가
해당 애플리케이션을 자동으로 계측하지는 않습니다.

SQL 클라우드 테스트에서 모의 읽기로는 드러나지 않았던 결함 두 개를 발견했습니다. 데이터베이스 사용자는
관리 ID의 **클라이언트 ID**, 에 매핑되어야 하며 ODBC
연결은 명시적으로 커밋하는 단일 트랜잭션을 소유해야 합니다. 중첩 트랜잭션은 이전에
`BEGIN TRANSACTION` 성공을 기록했지만 스키마, 시드 행 또는 사용자를 영구 저장하지 않았습니다.
이제 상태 저장 회귀 테스트에서 커밋과 롤백을 검사합니다.
다시 빌드한 이미지에서 부트스트랩을 두 번 완료했습니다. 이후 새 관리자 연결로
영구 저장된 행이 정확히 5개이고 SQL 사용자가 클라이언트 ID인지 확인했습니다. 배포된 앱의
관리 ID는 예상된 상태 확인 응답과 제품 5개를 반환했습니다. 제품에는 정확한 JSON 필드와 가격이 포함되었으며,
제품 상세 정보가 일치하고 존재하지 않는 제품에는
올바른 404가 반환되었습니다. SQL Entra 전용 인증이 활성화되었고
레지스트리 관리자 인증은 비활성화되었습니다.

첫 SQL 지역은 다음을 반환했습니다. `ProvisioningDisabled`명시적으로 승인된
West US 3 재시도는 성공했습니다. 검증 호스트의 HTTPS 프록시 주소도 SQL 연결 주소와
달랐습니다. 부트스트랩에는 SQL에서 관찰한 정확한 클라이언트
주소만 허용했습니다. 토큰, 주소 또는 원시 연결 오류는 공개하지 않았습니다.
전용 Foundry 리소스는 사용자 요청에 따라 유지되며 계속 비용이 발생할 수 있습니다.

그 외 테스트 리소스 그룹 6개의 정리는 승인되어 요청되었습니다. 원래 임시 그룹 6개는 모두
현재 존재하지 않는 것으로 확인되었습니다.
여기에는 이전에 대기 중이던 마이크로서비스 그룹도 포함됩니다. 후속
소매 리소스는 처음에는 검토를 위해 유지되었지만, 별도로 승인된
정리는 이제 완료되었으며 해당 그룹이 없음을 확인했습니다. 사용하지 않은
대체 그룹도 존재하지 않는 것으로 확인되었습니다. 전용 채팅 Foundry 리소스는
계속 유지됩니다. 관련 없는 리소스 그룹은 대상으로 삼지 않았습니다.
후속 검증 범위 및 안전한 배포 계획

## 후속 작업에는 비공개

애플리케이션 데이터가 아니라 생성된 테스트 문구와 정제된 공개 소스를 사용합니다.
공개 증거에는 패키지 버전, 공개 커밋 ID,
검사 및 결과가 포함되며 자격 증명, 비공개 엔드포인트, 계정 및
리소스 식별자, 원시 환경 덤프, 모델 텍스트 및 벡터 값은 제외됩니다.

빌드와 로컬 테스트는 클라우드 배포와 별개입니다. 아래의 외부 배포 계획 5개는
실행되거나 프로비저닝 승인을 **받지 않았습니다.**; 각 계획은
서비스 가용성, 할당량, 권한 및 개인정보 보호에 대해 새로 확인해야 합니다.

### 실제 소매 재고 및 임베딩 호출

격리된 다중 지역 시도에서 West US 3에 재고 배포를, France Central에
임베딩 배포를 만들었습니다. 재고 모델은 지어낸 제품
SKU 질문에 완료된 응답과 양수의/토큰 사용량으로 올바르게 답변했습니다. 임베딩 모델은 고유 인덱스를 가진 유한하고 0이 아닌 벡터 2개를
반환했습니다. 두 벡터는
차원이 **1,536개였고**, 사용량도 양수였습니다. 두 호출 모두
프로세스 메모리에 보관되는 단기 Entra 토큰을 사용했으며 API 키는 가져오지 않았습니다.

표준 East US 2 스캐폴드에서는 ARM 검증 및 생성 전용 미리 보기가 성공한 뒤에도 Search 용량 오류가 발생했습니다.
명시적으로 승인된
West US 3 대체 시도는 이후 서비스 측 프로비저닝 제한에 막혔으며,
대체 그룹은 생성되지 않았습니다. 추가 프로비저닝 시도는 중단했습니다. Azure
지원팀에서 해당 제한을 해결해야 합니다. ID, 지역 또는 API를 바꾸는 것은
해결책이 아닙니다.

사용자 요청에 따라 원래 ARM 오케스트레이션 2개를 취소하고
취소 사실을 확인했습니다 `Canceled`. 완료된 후속 리소스는 처음에는 검토를 위해 유지했습니다.
이후 사용자는 남은 소매 검증 그룹만 삭제하도록 승인했고, 전용 채팅 Foundry 그룹은
명시적으로 유지했습니다. 소매 그룹 삭제가 완료되었으며 이후 명시적 존재 확인을 통해
그룹이 없음을 확인했습니다. 유지된 Foundry 그룹은 여전히 존재합니다. 원래 임시 그룹 6개와
사용하지 않은 대체 그룹도 존재 여부를 확인했으며 모두 존재하지 않습니다.
최종 확인은 읽기 전용이었습니다. 삭제 요청을 다시 제출하지 않았고, 소프트 삭제된 항목을
영구 삭제하지 않았으며, 추가 프로비저닝도 시도하지 않았습니다. 유지된 Foundry
리소스에는 계속 비용이 발생할 수 있으며, 삭제된 리소스의 청구 기록 반영은 지연될 수 있습니다.
새 기본

평가자 계정 생성 및 완전한 다중 지역 스캐폴드는/인증되지 않았습니다.
**유지된 채팅 Foundry 배포는 대상으로 삼지 않았습니다.**. 재사용 가능한

합성 데이터 스모크 검사기는 [배포 4개가 모두 필요하며 하나라도 없으면 실패합니다. 응답,](../../../examples/retail-multiagent-arm-template/verify_inference.py)
임베딩 형태, HTTPS 대상, 리디렉션 거부 및 오류 비식별화 검사는
소매 테스트 스위트에서 다룹니다. 예상 텍스트 완료, 양수 사용량 또는 필수 벡터 형태가 없는
HTTP 성공은 통과가 아닙니다.
완전한 dev-container 이미지 빌드

### 전체 기능 이미지가 다음 환경에서 성공적으로 빌드됩니다.

Python 3.15 Bookworm **Trixie 시도에서는 두 가지 설정 결함이 드러났습니다. Docker 기능에는**. Docker CE 선택이 필요했고,
배포판의 Azure CLI 패키지에는
문제가 있었습니다. (`moby: false`)또한 가져오기
가 `monitor` 손상되었습니다. Bookworm에서는 자체 Python 환경을 사용하는 Microsoft Azure CLI `rdbms` 패키지를 설치합니다.
CLI와 애플리케이션이 같은 인터프리터 버전을 사용할 필요는 없습니다. 선택적 Node 패키지 설치도
불필요하게 실패하는 npm 레지스트리 경로를 피하도록
조정했습니다.

완성된 이미지는
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
애플리케이션 Python 버전 **3.15.2**, Azure CLI 버전 **2.94.1**, 및 CLI의
패키지에 포함된 Python 버전을 보고합니다. **3.14.10**. dev-container 이미지의 Python 패치 버전은
별도로 테스트한 3.15.3 애플리케이션 이미지와 다릅니다. 같은 마이너 버전 태그가
동일한 패치 릴리스를 의미하지는 않습니다.

기본 **post-create 명령은 검증 네트워크에서 공개 PyPI 파일 호스트의
TLS 핸드셰이크가 실패하여 여전히 실패합니다.**. 인증서가 검증되는 공개 미러를
명시적으로 선택하면 post-create와 엄격한 워크숍 컴파일이
통과합니다. 해당 실행에서는 `az monitor --help`MySQL 도움말과 실제 Bicep 컴파일도
통과합니다. 미러는 선택적으로 사용하며 기본 구성에 포함되지 않습니다. 자세한 내용은
dev-container [가이드를 참조하세요.](../docs/chapter-01-foundation/dev-containers.md).
인증서 검증을 비활성화하지 않았습니다.

빌드에는 Git이 없는 내보낸 공개 체크아웃을 사용했으며/클라우드 상태, 사용자 프로필,
SSH 에이전트, 레지스트리 인증, 비공개 환경 파일 또는 마운트된
호스트 Docker 소켓은 포함되지 않았습니다. 권한 있는 컨테이너는 실행하지 않았습니다. Docker 기능 설치
및 클라이언트 도구는 검증 범위에 포함됩니다. 권한 있는 Docker-in-Docker 데몬 동작 및
VS Code/Codespaces 대화형 시작은 **이러한 검사로** 인증되지 않았습니다.

### 외부 소스 고정 및 검증 범위

외부 후속 작업에서는 변경될 수 있는 브랜치가 아니라 다음의 정확한 공개 커밋을 사용합니다.
분모는 **배포 가능한 애플리케이션 단위 20개**: 로 선언된
서비스는 각각 별도로 계산하며, 결합된 API/프런트엔드 이미지는 한 번만 계산합니다.
소스 컴파일, 컨테이너 이미지 생성, 로컬 HTTP 스모크 테스트 및 Azure
배포는 서로 다른 증거 수준이며, 어느 것도 다음 단계를 대신하지 않습니다.

| 외부 저장소 | 보관됨 | 단위 | 고정된 공개 커밋 |
|---|---|---:|---|
| todo-nodejs-mongo | 예 | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | 예 | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | 예 | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | 예 | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | 아니요 | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | 아니요 | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | 아니요 | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | 아니요 | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | 예 | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | 아니요 | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

빌드 성공 여부와 관계없이 보관된 소스는 과거 참조 자료로 남습니다.
아래의 다섯 가지 계획은 유지 관리되는 참조 자료에만 적용되며,
클라우드 실행이나 업스트림 코드 변경을 승인하는 것은 아닙니다.

**단위 수준 검사 20개 중 11개 완료:** 컨테이너 이미지 4개, C# API
릴리스 컴파일 2개, Java 모듈 빌드 5개/테스트 (테스트 7개 통과).
Go 이미지만 기본 패키지 경로를 사용했습니다. 성공한 나머지 이미지 3개는
명시적인 공개 Python 미러를 사용했습니다. 두 C# API 모두 대체 공식 NuGet v2 엔드포인트가
필요했습니다. 이는 애플리케이션 종단 간 검사나 Azure 배포 검사 11건을 의미하지 않습니다.
Search 결과는 백엔드 이미지에 관한 것이며,
프런트엔드 패키징이나 배포 후크는 포함하지 않습니다.

나머지 **9개 단위는 완료되지 않았습니다**. 기본 Python 다운로드에서
공개 파일 호스트 TLS 오류가 발생했습니다. npm은 내부 설치 오류가 계속 발생하거나 인증서 검증을 활성화하고 TLS 1.2를 선택한 상태에서 TLS에 실패했습니다.
필수 빌드 도구가 누락된 경우 npm 종료 코드가
0이어도 성공으로 인정하지 않았습니다.
보관된 Python todo API에는 별도의 테스트 종속성 결함도 있습니다.
선언된 requirements에는 `httpx`가 빠져 있어 테스트 수집이 어떤
테스트나 데이터베이스 작업보다 먼저 실패했습니다.

### 외부 단위 수준 빌드 증거

아래 소스 경로는 고정된 공개 저장소를 기준으로 합니다. 언어별
명령은 나열된 디렉터리에서 일회용 Linux 컨테이너 안에서 실행했고,
Java 명령은 저장소 루트에서 실행했습니다. 이미지 행은
`docker build -f Dockerfile .` 나열된 공개 컨텍스트에서 실행한 빌드를 가리키며, 인증 정보가 비어 있는 Docker 클라이언트 구성을 사용하고 해당 소켓을
컨테이너에 마운트하지 않았습니다. 업스트림 애플리케이션 코드는 변경하지 않았습니다. Python Dockerfile 복사에는
패키지 전송 방식만 조정했습니다.
오직 패키지 전송 방식만 조정했습니다.
외부 소스에서 선언한 SDK/기반/런타임 버전을 테스트했으며,
이 과정에서 이 과정의 현재 로컬 릴리스 기준에 맞게 현대화하거나 인증하지 않았습니다.

| 단위 | 소스 경로 | 명령 및 결과 |
|---|---|---|
| Node todo 웹 | `src/web` | `npm ci --include=dev`: npm 내부 exit-handler 오류와 함께 종료 코드 0; `npm run build`: 종료 코드 127, 누락됨 `tsc` |
| Node todo API | `src/api` | 설치 결과는 동일함; `npm run build`: 사전 빌드 항목 누락으로 종료 코드 127 `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` 및 `dotnet build Todo.Api.csproj -c Release --no-restore`: 둘 다 종료 코드 0, nullable 경고 2개 |
| C# SQL 웹 | `src/web` | `npm ci --include=dev`: 내부 오류와 함께 종료 코드 0; `npm run build`: 종료 코드 127, 누락됨 `tsc` |
| C# Function API | `src/api` | 동일한 명시적 구성 복원: 종료 코드 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: 종료 코드 0, 생성된 WorkerExtensions 복원 포함 |
| C# Function 웹 | `src/web` | `npm ci --include=dev`: 내부 오류와 함께 종료 코드 0; `npm run build`: 종료 코드 127, 누락됨 `tsc` |
| Python todo API | `src/api` | 기본 Docker 빌드: PyPI TLS 실패. 미러를 사용한 `pip install -r requirements.txt -r requirements-test.txt`: 종료 코드 0; `pytest -s -q tests`: 가져오기 중 종료 코드 4, 누락됨 `httpx`. 미러를 사용한 이미지 빌드 성공 없음 |
| Python todo 웹 | `src/web` | `npm ci --include=dev`: 내부 오류와 함께 종료 코드 0; `npm run build`: 종료 코드 127, 누락됨 `tsc` |
| Store Node | `node-service` | Dockerfile 빌드: `npm install`에서 종료 코드 1; 이미지 없음 |
| Store Python | `python-service` | 미러를 사용한 Dockerfile 복사 빌드: 종료 코드 0 |
| Store Go | `go-service` | 기본 Dockerfile 빌드: 종료 코드 0; 네트워크가 차단된 로컬 `GET /inventory?id=smoke` 에서 예상된 기본 응답을 반환함 |
| AI Chat 결합 이미지 | `src` | 미러를 사용한 Dockerfile 복사: NodeSource/에서 종료 코드 1. Python 종속성 설치 후 APT 설정 단계에서 실패했습니다. 별도 pnpm 부트스트랩도 엄격한 TLS 검사에서 실패했으며, 프런트엔드 빌드에는 도달하지 못했습니다 |
| AI Agents 결합 이미지 | `src` | 동일한 이미지 빌드 단계 및 pnpm 부트스트랩 실패; 프런트엔드 빌드에는 도달하지 못함 |
| Search 백엔드 이미지 | `app/backend` | 미러를 사용한 Dockerfile 복사 빌드: 종료 코드 0; 프런트엔드, 테스트, 후크 및 클라우드 스모크 테스트는 실행하지 않음 |
| Contoso Chat API 이미지 | `src/api` | 미러를 사용한 Dockerfile 복사 빌드: 종료 코드 0; 추론/평가는 실행하지 않음 |
| Java API 게이트웨이 | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: 종료 코드 0, 테스트 4개 |
| Java 고객 | `src/spring-petclinic-customers-service` | 동일한 Maven 명령, `-pl spring-petclinic-customers-service`: 종료 코드 0, 테스트 1개 |
| Java 수의사 | `src/spring-petclinic-vets-service` | 동일한 Maven 명령, `-pl spring-petclinic-vets-service`: 종료 코드 0, 테스트 1개 |
| Java 방문 | `src/spring-petclinic-visits-service` | 동일한 Maven 명령, `-pl spring-petclinic-visits-service`: 종료 코드 0, 테스트 1개 |
| Java 채팅 에이전트 | `src/spring-petclinic-chat-agent` | 동일한 Maven 명령, `-pl spring-petclinic-chat-agent`: 종료 코드 0; 테스트가 보고되지 않았고 모델도 호출되지 않음 |

실패한 npm 컴파일을 사용한 todo 프런트엔드 5개/API는
`npm ci --include=dev` 를 사용했고 `NODE_OPTIONS=--tls-max-v1.2` 엄격한 SSL을 계속
활성화했습니다. 공유된 `npm install -g pnpm@10.6.0` 두 AI 퀵스타트에 대한 시도는
TLS 핸드셰이크 경고로 종료 코드 1을 반환했습니다. 구문 검사와 완료된 종속성 설치는 성공한 애플리케이션 빌드로 간주하지 않습니다.
구문 검사와 종속성 설치 완료는 성공한 애플리케이션 빌드로 집계하지 않습니다.

대체 Python 소스는
`https://pypi.tuna.tsinghua.edu.cn/simple`였으며, 깨끗한 빌드 작업 공간에서 명시적으로
`--index-url` 를 선택했습니다. 호스트의 영구 설정은 변경하지 않았습니다.
인증서 검증은 계속 활성화했습니다. 공개 미러는 별도의
패키지 공급망 신뢰 결정이며, 비공개 종속성이나
애플리케이션 데이터를 전송하는 수단이 아닙니다. 직접 작업할 때는 조직에서 승인한 소스를 사용하세요.

두 C# 빌드 모두 .NET 8 SDK 컨테이너와 임시 `/workspace/NuGet.Config`
를 사용했으며, 해당 패키지 소스 목록에는 `https://www.nuget.org/api/v2/`.
Function 빌드에서도 생성된 WorkerExtensions 복원을 위해 해당 소스를 명시적으로 전달했습니다.
이러한 임시 설정은 업스트림에 커밋하지 않았습니다.
보관된 소스의 컴파일 성공이 런타임 지원을 보증하는 것은 아닙니다.

외부 AZD 후크, 클라우드 배포, 모델 호출, 공유 데이터베이스 변경
또는 권한이 높은 런타임 테스트는 실행하지 않았습니다. Java 컴파일/테스트는 해당
컨테이너 이미지나 서비스를 인증하지 않습니다. 여기서 Go HTTP 스모크 테스트만 외부 서비스
런타임 스모크 테스트이며, 나머지 성공한 검사는 빌드/및 테스트에만 해당합니다.

### 외부 배포 계획: Container Apps Store API

별도로 승인된 지역에 전용 새 리소스 그룹을 사용합니다. 기준 구성에는
프라이빗 레지스트리, Container Apps 환경 하나, 서비스 3개, Log Analytics,
Application Insights, Cosmos DB, 주문 데이터베이스/컨테이너 및 Dapr 상태 저장소가 필요합니다.
Cosmos 컨테이너의 자동 크기 조정 최대값은 4,000 RU/입니다. 첫 테스트에서는 선택 사항인 API
Management를 활성화하지 말고 Bicep 기본값을 그대로 허용하지 마세요.

프로비저닝 전에 업스트림 레지스트리 사용자 이름/및 암호 매개 변수를 해결하고
Cosmos 키 기반 상태 구성 요소도 확인합니다. 범위가 지정된 관리 ID 레지스트리
풀과 지원되는 Entra 기반 Dapr 상태 액세스를 우선 사용하세요. 자격 증명을
매개 변수 파일에 기록하거나 외부 템플릿을 조용히 수정한 뒤 검증 완료라고 하지 마세요.
이 계획은 승인 전에 별도로 검토된 암호 없는 구성이 필요합니다.
그런 다음 이미지를 빌드하고/세 이미지를 푸시하고, 검토된 템플릿과 미리 보기를 확인한 뒤
배포하고 테스트합니다. `/`, `/inventory?id=smoke`명시적으로 승인된 합성
주문 쓰기/및 읽기를 수행합니다. 사용자 검토가 완료될 때까지 모든 리소스를 유지하고, 별도의 정리 승인을 받은 후 정확히 지정된
전용 리소스 그룹만 삭제합니다.

### 외부 배포 계획: AI Chat 퀵스타트

보존된 과정 프로젝트가 아닌 새 리소스 그룹과 AI 프로젝트를 사용합니다. 업스트림
기준 구성에는 AI 계정,/프로젝트 및 채팅 배포, Storage, 레지스트리,
모니터링, Container Apps 환경,/앱, 워크로드 ID 및 역할 부여가 포함됩니다.
Search는 선택 사항이며 기본적으로 비활성화되어 있습니다. 업스트림 모델/버전과/용량을
현재 지역 카탈로그와 대조해 확인하고, 기본값이 계속 적절하다고 가정하지 마세요.
기본값이 여전히 적절하다고 가정하지 마세요.

실행 전에 `preup` 환경 검증 및 `postdeploy` 스크립트를 검토하세요.
`azd up`지역, 모델 할당량, 역할 할당 권한 및 키 없는 워크로드 액세스를 확인하고
GenAI 콘텐츠 기록을 비활성화 상태로 유지하세요. 템플릿
검증/및 명시적 배포 승인을 받은 뒤 UI 루트와
합성 `/chat` 요청을 테스트하고 출력이 완성되었는지 확인합니다. 검토가 끝날 때까지 새 리소스를 유지하고, 정리에는 소프트 삭제 동작을 포함해 정확한 리소스 그룹에 대한 승인이 필요합니다.
검토가 끝날 때까지 새 리소스를 유지하세요. 정리하려면 소프트 삭제 동작을 포함해 정확한 리소스 그룹에 대한 승인이 필요합니다.

### 외부 배포 계획: AI Agents 퀵스타트

다른 새 리소스 그룹과/고정된 Bicep에서 허용하는 지역의 프로젝트를 사용합니다.
(`eastus`, `eastus2`, `swedencentral`, `westus`또는 `westus3`)현재
에이전트/모델 가용성을 고려해야 합니다. 기준 구성에는 AI 계정,/프로젝트, 모델,
Storage, 레지스트리, 모니터링, Container Apps 환경 하나,/앱, 워크로드
ID 및 역할 부여가 포함됩니다. 선택 사항인 Search와 임베딩은 기본적으로 비활성화되어 있습니다.
매개 변수 파일과 Bicep 대체 모델 설정이 서로 다르므로 명시적으로 해결하세요.

모든 AZD 후크를 검토하고 메시지 콘텐츠 추적을 비활성화하며, 선택한
모델의/버전,/SKU,/용량을 검증하고 승인 전에 생성 전용 미리 보기를 준비합니다.
그런 다음 프로비저닝하고/검토된 `azd up` 흐름으로 배포하고 `/`테스트한 다음
샘플의 `/agent` 엔드포인트에 합성 입력을 넣어 실행해 봅니다. 에이전트 평가나
레드팀 워크플로는 별도의 과금 작업이며 자동 스모크
테스트가 아닙니다. 검토가 끝날 때까지 리소스와 합성 테스트 상태를 유지하고, 정리에는
정확한 리소스 그룹에 대한 별도 승인이 필요합니다.

### 외부 배포 계획: Search + OpenAI 데모

먼저 호스팅 대상을 선택합니다. 고정된 Bicep은 README에서 Container Apps를 언급하지만 기본적으로 App Service와
B1 계획을 사용합니다. 초기 계획에는 새 B1 계획 하나,
Web App 하나,/Basic Search, OpenAI 채팅 및/임베딩 배포, Storage 및
모니터링이 포함됩니다. 선택 사항인 Speech, Cosmos 기록, 평가 및 클라우드 수집은 비활성화 상태로 유지하세요.
현재 모델 이름, 버전, 배포 이름, SKU 및
용량을 명시적으로 선택하세요. 환경 대체 값은 검증된 배포 기본값이 아닙니다.

AZD 후크와 인덱싱 동작을 검토하고, 생성된 문서만 사용하며,
앱의 Search/OpenAI 및/Storage 액세스에 필요한 Entra 역할을 확인하세요. 지역을 확인한 뒤
검증과/미리 보기 및 배포 승인을 받고 검토된 `azd up`를 실행하고
`/`합성 `/chat` 응답에서 예상한 인용이 포함되는지 확인합니다. 절대로
비공개 문서를 시드 데이터 디렉터리에 넣지 마세요. 배포가 중단된 후에도 Search에서 비용이 발생할 수 있습니다.
검토를 위해 전용 리소스 그룹을 유지하고
나중에 정확한 범위의 정리 승인을 요청하세요.

### 외부 배포 계획: Container Apps의 Java

업스트림에서 허용하는 지역에 전용 새 리소스 그룹을 사용합니다. 기준 구성에는
레지스트리, ID, VNet/서브넷, Container Apps 환경, 관리형 Java 구성 요소 3개,
앱 서비스 5개, MySQL Flexible Server/데이터베이스, 모니터링 및
OpenAI가 포함됩니다. 데이터베이스 기본값은 Burstable B1ms, 20GB, 7일 백업, HA 비활성화입니다.
배포 구성을 선택하기 전에 기존 임베딩 기본값과 오래된 이미지를 현재 수명 주기
및 이미지 지원과 대조해 검토하세요.

먼저 두 번째 불일치를 해결하세요. 매개 변수는 날짜가 오래된 사전 빌드 MCR
이미지를 선택하지만, `azure.yaml` 는 소스 빌드를 설명하고 사용자 지정 `up` 워크플로는
프로비저닝만 합니다. 사전 빌드 이미지와 소스 빌드 이미지 중 하나를 명시적으로 선택하세요. Maven 빌드만으로는 어느 경로도 인증되지 않습니다. 또한 관리자 암호
부트스트랩과 범위가 넓은 Azure 서비스 데이터베이스 방화벽 규칙도
승인 전에 해결해야 합니다.
가능한 경우 비밀번호 없는 데이터베이스/부트스트랩 액세스를 우선하세요&#46; 암호
파일이나 비밀 정보가 포함된 명령줄은 이 계획에서 허용되지 않습니다&#46; 이러한
결정 후에는 훅을 검토하고, 검증/미리 보기를 수행하고, 선택한 이미지 경로를 배포한 다음
게이트웨이와 읽기 전용 Petclinic 경로를 테스트하세요&#46; 합성 채팅 에이전트 호출은
별도의 모델 점검입니다&#46; 검토를 위해 모든 자료를 보존하고, 이후 정리는
특별히 승인된 그룹으로 한정해야 하며, 재사용된 외부 리소스까지 포함해서는 안 됩니다&#46;

## 문서 및 테스트 범위

기존 링크 검사기 단위 테스트 모음은 통과하며, 엄격한 MkDocs 워크숍 빌드도
복원한 뒤 `requirements-dev.txt` 격리된 환경에서 통과합니다&#46;
최종 오프라인 영어 검사는 다음을 보고합니다&#46; **&#42;&#42;파일 67개, 로컬 링크 725개, 실패 0건&#42;&#42;**;
외부 URL 272개는 목록에 기록했지만 가져오지는 않았습니다&#46;

영문 장에는 일부 Bicep/YAML/및 Python 통합 코드 조각과 수동
명령이 포함되어 있으며, 외부 템플릿은 별도로 관리됩니다&#46; 이들은 **모두
독립 실행 가능한 애플리케이션은 아닙니다**. 모든 코드 블록을 스크립트처럼 실행하지 마세요&#46;
또한 외부 프로젝트가 이 로컬 테스트로 검증되었다고 설명하지 마세요&#46; 기존의 날짜가 표시된
11월 검토 기록은 과거의 증거이지, 12월에 새로 실행한 테스트가 아닙니다&#46;

초기 감사에서 루트 README, 영문 장, 리소스 및 워크숍의 코드 블록을 조사한 결과
다음이 확인되었습니다&#46; **Python 블록 42개**, 모두 Python 3&#46;13의
`ast.parse`&#46; 이는
구문만 검사하며, 가져오기, 서비스 호환성, 누락된 주변 애플리케이션 코드, 자격 증명 또는 런타임 동작은 검사하지 않습니다&#46; 동일한 조사에는 Bicep
코드 조각 105개, YAML 블록 59개, 일반 Bash 블록 474개도 포함되지만, 이를 일괄 실행하지는 않았습니다&#46;
Bash 설정
retail 스크립트와 PowerShell 설정 스크립트는 구문 검사를 통과합니다&#46;/초기 감사에서는 dev&#45;container 이미지
기능을 처음부터 끝까지 빌드하지 않았습니다&#46;/후속 결과에서는 이미지 빌드와 정상 작동하는 도구 및 생성 후
실행을 구분합니다&#46;
실행&#46;

생성된 `translations/` 및 `translated_images/` 은 수정하지 않았습니다&#46;
실제 자격 증명, 환경 덤프, 계정 식별자 또는 연결
문자열은 이 검증 기록에 포함하지 않습니다&#46;

예제 색인에서 연결된 외부 저장소 10곳은 모두 확인됩니다&#46; 그중 5곳은
보관 처리되었습니다&#46; 네 개의 `todo-*` 링크와 `contoso-chat`&#46; 이들은 이제 명시적으로
역사적 참고 자료로 표시됩니다&#46; 루트 빠른 시작에서는 유지 관리되는 로컬 Flask API를 사용합니다&#46;
위의 고정된 빌드 증거만으로는 유지 관리 중인 외부 애플리케이션 5개가
엔드 투 엔드로 배포되거나 실행된다고 입증할 수 없습니다&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->