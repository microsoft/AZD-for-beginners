# 예시 — 영어 원본 및 Azure 샘플

이 자료는 학습용 샘플이며 프로덕션 인증을 받은 애플리케이션이 아닙니다. 각
예시를 실행하기 전에 사전 요구 사항, 제한 사항, 비용 및 정리 지침을
읽어 보세요. Azure 가용성 및 할당량은 구독에서 확인해야 합니다.

- [과정 홈](../README.md)
- [설치](../docs/chapter-01-foundation/installation.md)
- [문제 해결](../docs/chapter-07-troubleshooting/common-issues.md)

## 로컬에 실제로 있는 항목

다음이 있습니다. **애플리케이션 샘플 네 개** 및 **인프라 스캐폴드 하나**:

| 예시 | 로컬 구현 | 학습 중점 | 수준 |
|---|---|---|---|
| [간단한 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | 컨테이너 배포, 프로브, 로그 | 초급 |
| [2서비스 마이크로서비스](../../../examples/container-app/microservices) | Node.js 게이트웨이 및 읽기 전용 Python 제품 서비스, Dockerfile, Bicep, `azure.yaml` | 내부 HTTPS 통신, 독립적인 확장 | 중급 |
| [데이터베이스 앱](../../../examples/database-app) | Flask 읽기 API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL 연결, 초기화, 로그 | 중급 |
| [Azure OpenAI 채팅](../../../examples/azure-openai-chat) | 로컬 Python CLI, 암호 없는 Foundry 계정/프로젝트/모델용 Bicep, 인프라만 포함 `azure.yaml` | Entra 인증, v1 Responses, 채팅 기록 | 중급 |
| [Retail 인프라](../../../examples/retail-multiagent-arm-template) | ARM 템플릿, 매개 변수, Bash 배포 스크립트; **hello-world 컨테이너만 포함** | 향후 멀티 에이전트 애플리케이션을 위한 인프라 | 고급 |

해당 [retail 시나리오](retail-scenario.md) 는 **아키텍처 청사진**, 이지
완전한 멀티 에이전트 구현이 아닙니다. retail 에이전트 코드, 채팅 프런트엔드, 라우터
API, 검색 데이터 파이프라인, 평가 CLI, 자동 장애 조치 또는 프로덕션
강화 기능은 포함되어 있지 않습니다. 이러한 요소는 별도로 설계, 구축 및 테스트해야 합니다.

해당 [마이크로서비스 개요](microservices/README.md) 는 실행 가능한
2서비스 샘플을 가리키며, 별도의 배포 디렉터리가 아닙니다.

## 검증된 항목

다음은 [2026년 12월 10일 검증 기록](VALIDATION.md) 에 나열된 각 로컬 애플리케이션의 정확한 검사 항목입니다.
azd 1.40.2를 사용한 각 로컬 애플리케이션의 정확한 검사 항목입니다. 여기에는 실제 HTTP 검사,
암호 없는 모델 호출, SQL 지속성 및 관리 ID 검사,
그리고 구현된 경우 서비스 간 원격 분석이 포함됩니다. 채팅 애플리케이션은
호스팅된 웹 애플리케이션이 아니라 Azure를 호출하는 로컬 CLI입니다.

Retail은 인벤토리 및 임베딩 추론이 성공했다는 증거가 있지만,
전체 멀티 리전 스캐폴드는 여전히 차단되어 있으며 작동하는 에이전트 애플리케이션은
제공되지 않습니다. 전체 dev-container 이미지 빌드도 통과하지만,
기본 사후 생성 패키지 네트워크 제한 사항이 문서화되어 있습니다. 소스 빌드, 이미지
빌드, 라이브 서비스 검사, 전체 Azure 배포는 서로 다른 결과로 간주하세요.

## 권장 학습 경로

1. Flask API를 배포하고 `/health` 및 CRUD 작업을 확인합니다.
2. 데이터베이스 앱을 배포하고 시드된 제품 5개를 확인합니다.
3. 2서비스 예제를 배포하고 게이트웨이에서 제품 서비스로 요청이 전달되는지 확인합니다.
4. 채팅 리소스를 프로비저닝하고 대화형 CLI를 <strong>로컬에서</strong>.
5. 실행합니다. 작동하는 예제를 완료한 후 retail 청사진을 살펴보세요.

사전 요구 사항 및 검증을 포함해 애플리케이션 샘플당 대략 30~60분을
예상하세요. Retail 구현은 30분짜리 워크숍이 아니라 별도의 개발 프로젝트입니다.
아키텍처를 읽는 데는 약 2~3시간이 걸립니다. 구현 및 프로덕션 준비에는 가이드에 제시된
예시적 개발 시간인 80~120시간보다 훨씬 더 오랜 시간이 걸릴 수 있습니다.
입니다.

## 빠른 시작

저장소 루트에서 첫 번째 컨테이너 샘플을 실행합니다:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

예상 결과: HTTP 200 및 다음을 포함하는 JSON `"status": "healthy"`.
로컬 컨테이너를 빌드하려면 Docker가 실행 중이어야 합니다.

채팅의 경우 [채팅 README](azure-openai-chat/README.md)를 따르세요. 다음을 사용합니다:
`azd provision`, 비밀이 아닌 엔드포인트/및 배포 출력을 불러오고,
Azure CLI로 로그인하고, `src/requirements.txt`을 설치한 다음 실행합니다. `python src/chat.py`.
호스팅된 채팅 서비스가 없으며 가져올 API 키도 없습니다.

Retail의 경우 [ARM 가이드](retail-multiagent-arm-template/README.md).
를 참조하세요. 여기에 `azure.yaml` 는 없으며 **배포되거나 제거되지도** 않습니다. `azd up`/`azd down`.

## 비용 및 제한 사항

- 모든 배포에서 비용이 발생하는 Azure 리소스가 생성됩니다. 0으로 축소되는 것은
  앱 컴퓨팅에만 적용되며, 레지스트리, 데이터베이스, 스토리지, 검색 또는 로그 비용은 없어지지 않습니다.
- 정확한 가격은 지역, 통화, 트래픽, 모델/SKU 및 보존 기간에 따라 달라집니다.
  배포 전에 [Azure 가격 계산기](https://azure.microsoft.com/pricing/calculator/)
  를 사용하고 Azure Cost Management에서 예산을 설정하세요.
- Flask CRUD 데이터는 메모리에 저장되며 기본적으로 작업자 하나와 복제본 최대 하나로
  제한됩니다. 재시작하거나 0으로 축소하면 데이터가 사라집니다. 이는 영구 저장소가 아닙니다.
- 제품 마이크로서비스는 GET 엔드포인트만 노출합니다. 주문 서비스, 사용자
  서비스, 데이터베이스, Service Bus, C#, 또는 Go 구현은 포함되지 않습니다.
- Application Insights 리소스가 모든 애플리케이션을 자동으로 계측하지는 않습니다.
  실제로 전송되는 원격 분석은 각 예시의 설명을 참조하세요.
- 샘플에는 애플리케이션 인증이 구현되어 있지 않습니다. 프로덕션에 적용하기 전에 ID, 권한 부여,
  영구 저장소, 네트워크 제어, 테스트 및 운영 절차를 추가하세요.

## 외부 Azure Samples — 별도로 복제

이 링크는 별도 저장소를 가리키는 참조이며, **로컬 예제가 아닙니다**.
설정 지침, 구현, 종속성 및 비용은 해당 저장소의 유지 관리자가 담당합니다.

| 샘플 | 중점 |
|---|---|
| [Node.js + MongoDB 할 일 앱](https://github.com/Azure-Samples/todo-nodejs-mongo) | 데이터베이스를 사용하는 Node.js 애플리케이션 |
| [C# + SQL 할 일 앱](https://github.com/Azure-Samples/todo-csharp-sql) | C# 및 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C를 사용하는 정적 프런트엔드# Functions 및 SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 서버리스 애플리케이션 |
| [Container Apps 스토어 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 컨테이너화된 스토어 백엔드 |
| [AI 채팅 빠른 시작](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 채팅 애플리케이션 |
| [AI 에이전트 빠른 시작](https://github.com/Azure-Samples/get-started-with-ai-agents) | 에이전트 애플리케이션 |
| [Search + OpenAI 데모](https://github.com/Azure-Samples/azure-search-openai-demo) | 검색 및 인용을 사용한 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 대화형 AI 샘플 |
| [Container Apps의 Java](https://github.com/Azure-Samples/java-on-aca) | Java 마이크로서비스 |

**업스트림 상태 확인일: 2026년 12월 10일:** 네 개의 `todo-*` 저장소
중 `contoso-chat` 이 표에 있는 항목은 **보관 처리되었습니다**. 이를 과거의
참조 자료로만 유지하고, 현재 배포의 시작점으로 사용하지 마세요. 나머지 다섯 개 저장소는
보관 처리되지 않았습니다. [후속 기록](VALIDATION.md#external-source-pins-and-validation-scope)
에는 구성 요소 빌드 및/테스트 검사 20개 중 11개 완료가 기록되어 있으며, 대체
공개 패키지 전송 방식도 포함되어 있습니다. 9개 단위는 여전히 차단되어 있고, 이 외부
애플리케이션 중 이번 감사에서 새로 Azure에 배포된 것은 없습니다.

더 많은 프로젝트는 [AZD 템플릿 갤러리](https://azure.github.io/awesome-azd/).
에서 찾아보세요. 외부 프로젝트가 `azd` 를 지원한다고 가정하지 말고 최신 README에서 확인하세요.

## 저장소 구조

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

이 색인에서 공통 `configurations/`, `scripts/`또는 테스트 디렉터리를 약속하지 않으며,
실제 파일과 선택적인 확장 아이디어는 각 가이드에 명시되어 있습니다.

## 정리

네 가지 AZD 샘플의 경우 선택한 샘플 디렉터리에서 다음을 <strong>실행합니다</strong>:

```bash
azd down
```

삭제 확인 메시지를 검토하세요. Retail의 경우 ARM 가이드의 지침에 따라
직접 만든 전용 리소스 그룹만 삭제하세요. 정리 후 Azure Cost Management를 확인하세요.
청구 데이터가 나중에 도착할 수 있습니다. 삭제 요청을 제출하는 데 그치지 않고
삭제가 완료되었는지 확인하세요. 재사용한 Foundry 프로젝트를 제거하거나
별도의 소유권 검토 및 명시적 승인 없이 소프트 삭제된 항목을 영구 삭제하지 마세요.

## 기여

각 애플리케이션 샘플에 소스, 인프라, 배포 구성, 실행 가능한 설정 및
검증 단계, 제한 사항 및 정리 지침을 포함하세요.
아키텍처 전용 자료와 불완전한 코드 조각은 명확히 표시하세요.
배포, 기능 및 운영 테스트 없이 프로덕션 준비가 완료되었다고 주장하지 마세요.

[FAQ](../resources/faq.md) · [학습 가이드](../resources/study-guide.md) ·
[문제 신고](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->