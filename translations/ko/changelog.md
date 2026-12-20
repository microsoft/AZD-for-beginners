# 변경 기록 - AZD For Beginners

## 소개

이 변경 기록에는 AZD For Beginners 리포지토리의 주요 변경 사항, 업데이트 및 개선 사항이 모두 기록되어 있습니다. 시맨틱 버전 관리 원칙을 따르며, 버전 간 변경 내용을 사용자가 파악할 수 있도록 이 기록을 유지합니다.

## 학습 목표

이 변경 기록을 살펴보면 다음을 할 수 있습니다.
- 새로운 기능과 추가된 콘텐츠를 파악합니다
- 기존 문서의 개선 사항을 이해합니다
- 정확성을 보장하기 위한 버그 수정 및 정정 사항을 추적합니다
- 시간이 지나면서 학습 자료가 어떻게 발전했는지 살펴봅니다

## 학습 성과

변경 기록 항목을 살펴본 후에는 다음을 할 수 있습니다.
- 학습에 사용할 수 있는 새 콘텐츠와 리소스를 파악합니다
- 업데이트되거나 개선된 섹션을 이해합니다
- 최신 자료를 바탕으로 학습 경로를 계획합니다
- 향후 개선을 위한 피드백과 제안을 제공합니다

## 버전 기록

### [Unreleased] - 2026-12-10

#### 샘플 현대화 및 검증
- azd 기록 **1.40.2**, 현재 로컬 애플리케이션 종속성, 그리고 현재 핵심 릴리스와 Foundry 번들의 최소 버전 간 차이.
- 4개의 로컬 애플리케이션을 현대화하고 문서화된 Azure 기반 동작을 검증했습니다. Flask CRUD, 게이트웨이/제품 요청 및 상관관계가 설정된 원격 분석, 올바른 관리 ID를 사용한 SQL 지속성, 대화 기록이 포함된 암호 없는 채팅입니다.
- 소매 모델의/버전/SKU 기본값을 수정하고 완료된 응답, 정확한 답변, 임베딩 형식, 리디렉션 및 비공개 오류 보호 기능을 갖춘 합성 Entra 기반 추론 검사기를 추가했습니다. 문서 CI에서 Azure 자격 증명 없이 11개의 소매 회귀 테스트를 실행합니다.
- 전체 Bookworm dev-container 기능 이미지를 빌드하고 Docker 기능, 선택적 Node 패키지 설치 및 Azure CLI 패키징 문제를 수정했습니다.
- 외부 리포지토리 10개를 고정하고 구성 요소 20개의 결과를 문서화했습니다. 이미지 4개, C# API 컴파일 2개와 Java 모듈 빌드/테스트 검사 5개가 완료되었으며, 단위 테스트 9개는 차단된 상태입니다.

#### 문서 및 학습 경로
- 다음 항목을 연결했습니다. [샘플 검증 기록](examples/VALIDATION.md) 과정 및 장별 진입점에서 연결하되, 과거 장 검토와 새로 실행한 샘플 검사를 분리했습니다.
- 다음을 업데이트했습니다. [학습 가이드](resources/study-guide.md) 와 초보자용 빠른 시작에서 보관된 todo 템플릿 대신 유지 관리 중인 Flask 샘플을 사용하도록 했습니다.
- 실행 가능한 로컬 애플리케이션, 소매용 자리 표시자, 외부 소스 빌드, 모델 추론 및 프로덕션 준비 작업을 구분했습니다.
- 별도의 외부 배포 계획 5개, 합성 입력만 사용한다는 점, 암호 없는 인증 및 명시적인 정리 책임을 문서화했습니다.

#### 제한 사항 및 개인정보 보호
- 전체 다중 지역 소매 프로비저닝은 서비스 용량 및 서비스 측 프로비저닝 제한으로 인해 여전히 차단되어 있습니다. 인벤토리/임베딩 추론에 성공했다고 해서 전체 소매 애플리케이션이 인증되는 것은 아닙니다.
- 기본 dev-container 사후 생성 단계에서 공개 PyPI TLS 오류가 발생했습니다. 인증서를 검증하는 명시적 미러 경로는 통과했습니다. 권한 있는 Docker-in-Docker 런타임과 대화형 Codespaces 시작은 테스트하지 않았습니다.
- 외부 빌드 검사는 깨끗한 공개 소스를 사용했으며, 대체 공개 패키지 전송 방식은 명시적으로 표시했습니다. 외부 클라우드 배포, 비공개 데이터, 저장된 API 키 또는 암호는 사용하지 않았습니다.
- 공개 기록에는 비공개 계정/리소스 식별자, 엔드포인트 값, 환경 덤프, 토큰, 모델 출력 및 벡터가 포함되지 않습니다. 보관된 참조와 이전 변경 기록 항목은 과거 기록이며 현재 배포 권장 사항이 아닙니다.
- 별도로 승인된 소매 리소스 정리가 완료되었으며 리소스 그룹이 없음을 명시적으로 확인했습니다. 전용 채팅 Foundry 그룹은 남아 있으며 유지됩니다. 원래의 임시 그룹과 사용하지 않는 대체 그룹은 없습니다. 삭제 작업을 다시 제출하지 않았으며, 관련 없는 리소스 삭제나 소프트 삭제 제거도 수행하지 않았습니다.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 확장 1.0 정식 출시

이제 `microsoft.foundry` 1.0 번들은 **정식 출시되어 일반 공급됩니다**, 발표된 날짜는 [2026년 11월 5일](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)입니다. 이제 과정에서는 출시 예정 버전이 아닌 정식 출시된 GA 워크플로를 다룹니다. AZD 시작하기 **1.37.0 이상** 및 `azd ext install microsoft.foundry`.

#### 이번 과정 업데이트에서 제공되는 내용
- 영어 가이드에서는 GA 번들을 기본 설치 경로로 사용하고, 독립적으로 버전이 관리되는 핵심 확장 7개를 설명합니다.
- 다음 [호스팅 에이전트 안내](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 에서는 업스트림 Python Agent Framework Responses API 샘플, 최신 uv, Python 3.13 이상, 새/기존 프로젝트 선택, 모델 재사용 및 검토를 다룹니다. `azure.yaml`.
- 로컬에서 클라우드로 이어지는 워크플로에서는 Agent Inspector 테스트, Azure 기반 모델 호출 비용, 원격 코드 빌드, 배포된 애플리케이션 호출, 클라우드 추적, 배포 미리 보기, 로그 및 진단을 다룹니다.
- 별도의 평가 가이드에서는 데이터 세트 생성 및 검토/루브릭, 이름이 지정된 평가 구성, 자산 등록 및 결과 검사를 다룹니다. 이전 평가/최적화 지침은 현재 릴리스 기준이 아니라 마이그레이션 기록으로 남아 있습니다.
- Foundry CI/CD 가이드에서는 러너 확장 설치, 인증된 배포, 평가 자산/액세스 및 명시적인 품질 게이트를 다룹니다.
- 정리 가이드에서는 새로 생성한 Foundry 프로젝트와 재사용한 프로젝트를 구분합니다. 워크숍은 샘플별 테스트를 대체하지 않고 별도의 GA 실습으로 연결됩니다.
- 과정 탐색, 학습 목표, 설정 사전 요구 사항, 요약 참고 자료, FAQ 및 학습 가이드가 GA 워크플로를 반영합니다. 생성된 번역은 수동으로 편집하지 않습니다.

#### 검토 범위
- GA 발표, 연결된 Microsoft Learn 가이드 및 업스트림 샘플 구성을 기준으로 합니다. 실제 Azure 프로비저닝, 배포, 모델 호출 또는 평가는 수행하지 않았습니다.
- 번들의 GA 출시는 모든 선택적 기능, 독립 확장 또는 SDK의 GA를 의미하지 않으며, 예제가 프로덕션에 적합하다는 것을 인증하지도 않습니다.

### [v3.24.0]- 2026-11-04

#### 수정 사항
- 영어 과정 탐색, 이동된 페이지 경로, 누락된 앵커 및 오래된 외부 참조를 수정했습니다. 여기에는 프로덕션 AI 가이드로 연결되는 2장의 링크도 포함됩니다.
- 게시된 AZD 1.37.2, agents 1.0.0-beta.23 및 evaluations 1.0.0-beta.2를 기준으로 최신 가이드를 검토했습니다. 별도의 `azd ai eval` 워크플로 및 최적화 구성 마이그레이션을 문서화했습니다.
- 지원되지 않는 CLI 플래그, 인증 경계, 평문 환경/비밀 정보 가이드, 인프라 업데이트, 모델 구성 및 파괴적인 복구 예제를 수정했습니다.
- 실제 후크, 구성 입력, 평가 테스트, 레드팀 진입점 및 관찰 가능성을 포함해 현재 AI Agents 샘플을 기준으로 워크숍을 새로 정비했습니다.
- 예제 구현에 대한 주장을 바로잡고 관련 애플리케이션/인프라/구성 문제를 수정했습니다. 소매 아키텍처 자료는 완전히 작동하는 애플리케이션과 명확히 구분됩니다.
- CodeQL 언어 매트릭스를 복원하고 dev container에서 지원되는 Node.js 24를 선택했으며, 설정 검사기가 버전 명령 실패를 보고하도록 했습니다.

#### 추가 사항
- 영어 전용 오프라인 링크/앵커 검사기, 회귀 테스트 및 엄격 모드에서 워크숍도 빌드하는 문서 워크플로를 추가했습니다. 생성된 번역과 번역된 이미지는 제외됩니다.

#### 검증 범위
- 소스, 구문, 구성, 로컬 동작 및 네트워크 링크 검사는 실제 Azure 배포 가능성, 할당량, RBAC, 지역별 모델 가용성, 청구, 보안 규정 준수 또는 프로덕션 준비 상태를 입증하지 않습니다.
- 아래의 이전 항목은 과거 기록이며 현재 명령이나 릴리스 지침이 아닙니다.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 새로 고침: 버전 최신화
**이 버전에서는 과정을 다음 기준으로 다시 검증합니다. `azd` `1.27.1` (2026년 7월 최신 안정 릴리스) 및 현재 미리 보기 AI 에이전트 확장 `azure.ai.agents` `1.0.0-beta.5`을 기준으로 하여 1.26.0, 1.27.0 및 1.27.1 릴리스 이후 모든 "검증 기준" 배너를 최신 상태로 업데이트합니다..**

#### 변경 사항
- **✅ 검증 기준 업데이트** 다음 기간을 `azd 1.25.6` (2026년 6월) 에서 `azd 1.27.1` (2026년 7월) 로 변경했습니다. 루트 README, 모든 장별 README, 1장 dev-container 강의 (버전 고정 예제 포함)4장 사용자 지정 템플릿 강의, 5장 다중 에이전트 강의 및 워크숍 문서 전반에 적용했습니다.
- **🤖 2장 기준 업데이트** 다음 기간을 `azd 1.23.12` (2026년 3월) 에서 `azd 1.27.1` 다음 항목 전반에 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`로 변경했으며, `microsoft-foundry-integration.md`검증 메모 날짜를 2026-07-13으로 업데이트했습니다.
- **🧩 AI 에이전트 확장 업데이트** 다음 버전에서 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 현재 버전으로 `1.0.0-beta.5` 2장 README 및 `agents.md`
- **🧪 워크숍 검증 예제** (`azd version` 출력) 을 업데이트했습니다. `1.27.1`

#### 관련 azd 릴리스 참고 사항 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption의 Azure Functions에 대한 Go 지원, `azd config sub-filter` 테넌트별 구독 필터, 독립형 확장 번들 (`azd x pack --bundle`)등이 추가되었습니다. `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry 프로젝트 모델링/에서 에이전트를 직접 `azure.yaml` (Bicep 없이/Terraform 없이 초기화)하고, App Service에 컨테이너를 배포하는 기능 (`host: appservice` + `language: docker`)및 직접 `-s/--source` 명령 지원, `azd extension` 카탈로그에서 사용 중단된 모델 제외, `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 플래그 `azd extension install`기본적으로 할당량 안내에서 제외되는 모델 및 여러 버그 수정/등이 추가되었습니다.

#### 업데이트된 파일
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### 초보자 학습 격차 보완 #2: 템플릿 작성, Dev Containers, Pulumi, Azure DevOps, 서비스 주체 등
**이 버전에서는 azd-coverage 분석에서 드러난 나머지 중급 주제 공백을 메웁니다. 즉, 자체 템플릿 작성 및 게시, 재현 가능한 dev-container/Codespaces 환경, Pulumi 인프라 공급자, Azure DevOps CI/CD 안내, 서비스 주체 인증, 호스트 선택 가이드 (AKS/Spring Apps), `azd restore`/`azd package` 설명, 후크 오류 처리 및 팀/공유 환경 관행을 다룹니다..**

#### 추가 사항
- **🧱 새로운 4장 강의** `docs/chapter-04-infrastructure/custom-templates.md` — 자체 azd 템플릿 작성: 필수 구조 (`azure.yaml`, `infra/`, `src/`)및 `metadata.template` 필드, 다음을 사용한 인프라 매개 변수화 `uniqueString()` 리소스 토큰 및 `azd-env-name` 태그, 다음을 사용한 로컬 테스트 `azd init --template <local-path>`GitHub에 게시하고 Awesome AZD 갤러리에 제출하기
- **📦 새로운 1장 강의** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers 및 GitHub Codespaces를 사용한 재현 가능한 azd 환경: 최소 `.devcontainer/devcontainer.json` 공식 기능 사용 `ghcr.io/azure/azure-dev/azd` 기능, 언어별 기능, `docker-in-docker` 컨테이너 호스트용 `azd auth login --use-device-code` 원격 로그인용
- **🧩 azd와 함께하는 Pulumi** 섹션을 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`에 추가하고, Pulumi 폴더 레이아웃, azd 환경에 매핑된 스택 및 필수 출력/태그 지정 및 동일한 `azd up` / `azd down` 워크플로를 다룹니다.
- **🎯 호스트 선택 가이드** 를 `docs/chapter-04-infrastructure/provisioning.md` 에서 제공하며, 초보자가 이해하기 쉬운 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`비교와 `springapp`를 포함해 AKS 또는 Azure Spring Apps를 선택할 시점에 관한 지침을 제공합니다.
- **🛠️ Azure DevOps CI/CD 안내** 를 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`에 추가하고, 워크로드 ID 페더레이션을 사용하는 서비스 연결 ((OIDC))및 생성된 `azure-dev.yml`설정, 변수 그룹 설정을 다룹니다.
- **🔑 서비스 주체 (패턴 4)** 를 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`에 추가했습니다. 비대화형 `azd auth login` 클라이언트 암호와 페더레이션/OIDC 자격 증명의 사용 시점 및 안전한 자격 증명 저장 방법을 다룹니다.
- **🪝 후크 오류 처리** 하위 섹션을 `docs/chapter-04-infrastructure/deployment-guide.md` 에 추가하고, 종료 코드와 `set -e`, `continueOnError`를 다루며, 다음을 사용해 후크를 격리하여 테스트하는 방법을 설명합니다. `azd hooks run`OS별 셸 및 `--debug`
- **👥 팀 / 공유 환경** 섹션을 `docs/chapter-03-configuration/configuration.md` 에 추가하고, 다음 위치에 저장할 항목 `.azure/`과 gitignore할 항목, 개발자별 환경 `azd env list`/`select`및 CI에서 환경 값을 제공하는 방법/CD를 다룹니다.
- **🧰 `azd restore` 및 확장된 `azd package`** 설명 `resources/cheat-sheet.md` — 배포하지 않고 종속성을 복원하고 배포 가능한 아티팩트를 빌드

#### 변경 사항
- **🧭 4장 강의 표** 새로운 "나만의 템플릿 작성" 강의를 포함하도록 업데이트됨 (3강)
- **🧭 1장 강의 표** 새로운 "Dev Containers 및 Codespaces" 강의를 포함하도록 업데이트됨 (5강); 다음으로 연결되도록 내비게이션 푸터를 연결 `bring-your-own-app.md` 및 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 초급자 빈틈 메우기: 실습형 멀티 에이전트 강의, "기존 앱 활용하기", Terraform 및 CI/CD 안내
**이 버전에서는 초보자용 가이드를 완성하는 데 가장 큰 빈틈을 메우기 위해 실습형 강의 두 개를 추가합니다 (배포 가능한 멀티 에이전트 안내와 기존 앱에 azd 추가하기)에 더해, 초보자 친화적인 hooks 소개, azd를 사용하는 Terraform 섹션, 단계별 GitHub Actions 파이프라인 안내, 새로운 미리 보기 확장 기능에 대한 설명, 명시적인 배포 검증 체크리스트를 추가합니다.**

#### 추가됨
- **🤝 새로운 5장 강의** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 배포 가능한 두 에이전트 안내를 처음부터 끝까지 직접 실습 (오케스트레이터 + 전문가 에이전트) 실제 템플릿 사용 (`contoso-creative-writer`)로 멀티 에이전트를 사용할 시점, `azd up` 워크플로, 배포된 리소스 이해, 에이전트 간 추적, 사용자 지정 및 정리 방법을 다룹니다
- **📦 새로운 1장 강의** `docs/chapter-01-foundation/bring-your-own-app.md` — 기존 프로젝트에 azd를 추가하는 방법 `azd init` ("현재 디렉터리의 코드 사용")이해 `azure.yaml` 및 `infra/`, `azd infra generate`호스트 감지, 그리고 다음을 사용한 배포 `azd up`
- **🌐 azd를 사용하는 Terraform** 섹션을 추가함 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 구성, `.tf` 폴더 레이아웃, 필수 `AZURE_*` 출력 및 `azd-env-name` 태그 지정, 그리고 동일한 `azd up` / `azd down` 워크플로 (Terraform 지원을 언급했지만 Bicep만 보여 주던 빈틈을 메웁니다)
- **⚙️ 단계별 GitHub Actions 안내** 의 `docs/chapter-08-production/production-ai-practices.md` — GitHub 저장소부터 자동 배포까지: `azd pipeline config`, OIDC 페더레이션 자격 증명 (저장된 비밀 없음), 생성된 `azure-dev.yml`및 비밀과 변수에 대한 안내
- **🪝 초보자를 위한 "hooks가 처음이신가요?" 소개** 에서 `docs/chapter-04-infrastructure/deployment-guide.md` — hook이란 무엇인지, hook 단계 표, 최소한의 첫 hook, 그리고 다음을 사용하여 수동으로 hook을 실행하는 방법 `azd hooks run`
- **✅ "배포 확인" 체크리스트** 5단계에 추가됨 `docs/chapter-01-foundation/first-project.md` — 스모크 테스트, 상태 엔드포인트 확인, 명확한 성공 기준
- **🧩 새로운 미리 보기 확장 기능에 대한 설명** `azure.ai.skills` 및 `azure.ai.connections` (확장 기능이 무엇이고 언제 사용하면 좋은지) 에 포함 `docs/chapter-08-production/production-ai-practices.md`

#### 변경 사항
- **🧭 5장 강의 표** 수정됨: `multi-agent-basics.md` 이제 1강입니다 (완전히 실습형으로 진행되는 유일한 강의), 2강은 6장에 있고 Retail 시나리오는 한 번의 명령으로 사용할 수 있는 템플릿이 아니라 아키텍처 청사진임을 명확히 표시했습니다
- **🧭 1장 강의 표** 새로운 "기존 앱 활용하기" 강의를 포함하도록 업데이트됨 (4강)
- **🔗 내비게이션 푸터** 업데이트됨: `first-project.md` 이제 다음으로 연결됩니다 `bring-your-own-app.md`

#### 수정됨
- **🧱 Terraform이 있다고 했지만 내용이 없는 빈틈을 메웠습니다** — 이전에는 Terraform 지원을 언급하면서도 이를 보여 주지 않았습니다
- **🔀 오해를 부르는 5장 상호 참조를 수정했습니다** 아키텍처 청사진만 있는데도 완전한 멀티 에이전트 구현이 있는 것처럼 암시하던 부분

#### 수정된 파일
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(새로 추가)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(새로 추가)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 업데이트, 전체 에이전트 수명 주기 명령 및 Aspire 리브랜딩
**이 버전에서는 다음을 기준으로 강의 내용을 다시 검증하고 `azd` `1.25.6` (2026년 6월) 그리고 `azure.ai.agents` `0.1.40-preview` 확장 기능에 따라 AI 안내를 "에이전트 스캐폴딩"에서 전체 에이전트 수명 주기로 확장합니다 (테스트 → 평가 → 최적화 → 검사 → 삭제), 새로운 `azure.ai.skills` 및 `azure.ai.connections` 미리 보기 확장 기능을 소개하고 ".NET Aspire" → "Aspire" 제품명 변경을 반영합니다.**

#### 추가됨
- **🔁 전체 에이전트 수명 주기 안내** 초보자와 AI 엔지니어를 위한 문서 전반의 내용:
  - `docs/chapter-01-foundation/azd-basics.md` — 수명 주기 표 (스캐폴딩 → 테스트 → 측정 → 개선 → 검사 → 정리) 확장 기능 및 AI 명령 섹션에 추가됨
  - `docs/chapter-08-production/production-ai-practices.md` 다음을 다루는 새로운 "에이전트 수명 주기 관리" 섹션 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, 그리고 `delete --force`
  - `resources/cheat-sheet.md` 다음을 포함하도록 확장된 AI 에이전트 명령 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, 그리고 `delete --force`
- **🧩 새로운 미리 보기 확장 기능** 문서화됨: `azure.ai.skills` (재사용 가능한 에이전트 기술) 및 `azure.ai.connections` (Foundry 연결) 확장 기능 표와 요약표에 추가됨
- **⏱️ 응답 시간 안내** — `azd ai agent invoke` 예제에 전체 지연 시간과 첫 바이트 도달 시간이 출력된다는 설명을 추가
- **📌 버전 배너** 학습자가 다음 내용을 확인할 수 있도록 루트 README에 추가 `azd version` 및 `azd upgrade`

#### 변경 사항
- **✅ 검증 기준 업데이트** 기준을 `azd 1.23.12` (2026년 3월) 에서 `azd 1.25.6` (2026년 6월) 로 모든 장의 README와 워크숍 문서에서 업데이트됨
- **🤖 2장 확장 기능 안내** 다음 기준으로 업데이트됨 `azure.ai.agents` `0.1.18-preview` 에서 `0.1.40-preview`
- **🧪 워크숍 검증 예제** (`azd version` 출력) 다음과 같이 업데이트됨 `1.25.6`
- **🧭 README의 "What's New in azd Today""** 전체 에이전트 수명 주기, 새로운 AI 확장 기능 및 최근의 편의성 개선 사항을 강조하도록 새로 단장 (`azd init` 멱등성, `azd auth login` 오래된 토큰 지우기, `azd tool` 최초 실행 프롬프트)
- **📖 2장 agents.md (옵션 4)** 학습자가 배포 후 수명 주기 명령을 확인하도록 안내하도록 변경했으며, 이전에는 다음 내용에서 끝났습니다 `azd up`

#### 수정됨
- **🏷️ 제품명** — Aspire 리브랜딩 안내 추가 (".NET Aspire"는 이제 간단히 "Aspire"로 표기); azd의 Aspire 지원은 변경되지 않음
- **🔎 실시간 릴리스 검증** Azure Developer CLI 릴리스 피드를 기준으로 확인됨: 안정 버전 CLI `1.25.6` (2026-06-12) 및 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 수정된 파일
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### 초보자 온보딩 명확화, 설정 검증 및 AZD 명령 최종 정리
**이 버전에서는 AZD 1.23 검증 작업을 이어 초보자 중심으로 문서를 정비합니다. AZD 우선 인증 안내를 명확히 하고, 로컬 설정 검증 스크립트를 추가하며, 주요 명령을 실제 AZD CLI에서 확인하고, 변경 기록 이외의 영어 원본에 남아 있던 오래된 명령 참조를 모두 제거합니다.**

#### 추가됨
- **🧪 초보자용 설정 검증 스크립트** 포함 `validate-setup.ps1` 및 `validate-setup.sh` 학습자가 1장을 시작하기 전에 필수 도구를 확인할 수 있도록 함
- **✅ 사전 설정 검증 단계** 루트 README와 1장 README에 추가하여 누락된 필수 조건을 다음 단계 전에 확인 `azd up`

#### 변경 사항
- **🔐 초보자를 위한 인증 안내** 이제 일관되게 다음을 `azd auth login` AZD 워크플로의 기본 경로로 취급하며, `az login` Azure CLI 명령을 직접 사용하는 경우가 아니라면 선택 사항으로 안내
- **📚 1장 온보딩 흐름** 설치, 인증 및 최초 배포를 시작하기 전에 로컬 설정을 검증하도록 학습자를 안내
- **🛠️ 검증기 메시지** 이제 AZD만 사용하는 초보자 경로에서 차단 요건과 선택적인 Azure CLI 경고를 명확히 구분
- **📖 구성, 문제 해결 및 예제 문서** 이전에는 맥락 없이 함께 제시되던 필수 AZD 인증과 선택적 Azure CLI 로그인을 이제 구분

#### 수정됨
- **📋 영어 원본에 남아 있던 명령 참조** 요약표의 명령을 포함하여 최신 AZD 형식으로 업데이트 `azd config show` 요약표에 포함된 `azd monitor --overview` Azure Portal 개요 안내가 의도된 위치
- **🧭 1장의 초보자용 주장** 모든 템플릿과 Azure 리소스에서 오류가 전혀 없거나 롤백이 보장된다고 과도하게 약속하지 않도록 완화
- **🔎 실시간 CLI 검증** 다음 기능에 대한 현재 지원을 확인 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, 그리고 `azd down --force --purge`

#### 수정된 파일
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 검증, 워크숍 환경 확장 및 AI 모델 업데이트
**이 버전에서는 다음을 기준으로 문서를 검증하고 `azd` `1.23.12`오래된 AZD 명령 예제를 업데이트하며, AI 모델 안내를 현재 기본값에 맞게 새로 고치고, 워크숍 안내를 GitHub Codespaces뿐 아니라 dev containers와 로컬 클론도 지원하도록 확장합니다.**

#### 추가됨
- **✅ 핵심 장과 워크숍 문서 전반의 검증 참고 사항** 최신 또는 이전 CLI 빌드를 사용하는 학습자가 테스트된 AZD 기준을 명확히 알 수 있도록 추가
- **⏱️ 배포 시간 제한 안내** 다음을 사용하는 장시간 실행 AI 앱 배포 `azd deploy --timeout 1800`
- **🔎 확장 기능 검사 단계** 다음을 사용한 `azd extension show azure.ai.agents` AI 워크플로 문서
- **🌐 확장된 워크숍 환경 안내** MkDocs를 사용한 GitHub Codespaces, dev containers 및 로컬 클론을 다룸

#### 변경 사항
- **📚 장 소개 README** 이제 다음을 기준으로 검증했음을 일관되게 안내 `azd 1.23.12` 기초, 구성, 인프라, 멀티 에이전트, 배포 전, 문제 해결 및 프로덕션 섹션 전반에 걸쳐
- **🛠️ AZD 명령 참조** 문서 전반의 명령을 최신 형식으로 업데이트:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 또는 `azd env get-value(s)` 상황에 따라
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights 개요가 필요한 경우
- **🧪 프로비저닝 미리 보기 예제** 다음과 같이 현재 지원되는 용법을 중심으로 단순화 `azd provision --preview` 및 `azd provision --preview -e production`
- **🧭 워크숍 흐름** Codespaces 전용 실행을 가정하지 않고 Codespaces, dev container 또는 로컬 클론에서 실습을 완료할 수 있도록 업데이트
- **🔐 인증 안내** 이제 AZD 워크플로에 다음을 우선 사용 `azd auth login` Azure CLI 명령을 직접 사용하는 경우에는 선택 사항으로 안내 `az login` Azure CLI 명령을 직접 사용하는 경우 선택 사항으로 제시

#### 수정됨
- **🪟 Windows 설치 명령** 최신 설치 명령에 맞춰 통일 `winget` 설치 안내의 패키지 대소문자 표기
- **🐧 Linux 설치 안내** 지원되지 않는 배포판별 `azd` 패키지 관리자 안내를 사용하지 않도록 수정하고, 적절한 경우 릴리스 자산을 안내하도록 변경
- **📦 AI 모델 예시** 등 기존 기본값에서 업데이트했습니다 `gpt-35-turbo` 및 `text-embedding-ada-002` 등 최신 예시로 `gpt-4.1-mini`, `gpt-4.1`그리고 `text-embedding-3-large`
- **📋 배포 및 진단 코드 조각** 로그, 스크립트, 문제 해결 단계에서 최신 환경 및 상태 명령을 사용하도록 수정했습니다
- **⚙GitHub Actions 지침** 에서 `Azure/setup-azd@v1.0.0` (으)로 업데이트했습니다 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 동의 지침** 에서 `azd mcp consent` (으)로 업데이트했습니다 `azd copilot consent list`

#### 개선 사항
- **🧠 AI 장 안내** 미리보기 버전에 민감한 동작, `azd ai` 동작, 테넌트별 로그인, 최신 확장 사용법, 업데이트된 모델 배포 권장 사항을 더 명확하게 설명합니다
- **🧪 워크숍 안내** 실습에서 더 현실적인 버전 예시와 명확한 환경 설정 설명을 사용합니다
- **📈 프로덕션 및 문제 해결 문서** 최신 모니터링, 대체 모델, 비용 계층 예시에 더 잘 부합하도록 업데이트했습니다

#### 업데이트된 파일
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI 명령, 콘텐츠 검증 및 템플릿 확장
**이번 버전에는 `azd ai`, `azd extension`및 `azd mcp` 모든 AI 관련 장에 걸친 명령 설명이 추가되었으며, agents.md의 끊어진 링크와 더 이상 사용되지 않는 코드가 수정되고, 치트 시트가 업데이트되었으며, 검증된 설명과 새로운 Azure AI AZD 템플릿을 포함하도록 예제 템플릿 섹션이 전면 개편되었습니다.**

#### 추가 사항
- **🤖 AZD AI CLI 설명** 7개 파일 전반에 추가 (이전에는 8장에만 있었습니다):
  - `docs/chapter-01-foundation/azd-basics.md` — 다음을 소개하는 새로운 "확장 및 AI 명령" 섹션: `azd extension`, `azd ai agent init`및 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 옵션 4: `azd ai agent init` 비교 표 포함 (템플릿과 매니페스트 방식)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry용 AZD 확장" 및 "에이전트 우선 배포" 하위 섹션
  - `docs/chapter-05-multi-agent/README.md` — 빠른 시작에서 템플릿 기반 및 매니페스트 기반 배포 경로를 모두 소개
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 배포 섹션에 다음 옵션 포함: `azd ai agent init` 옵션
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "진단을 위한 AZD AI 확장 명령" 하위 섹션
  - `resources/cheat-sheet.md` — 다음이 포함된 새로운 "AI 및 확장 명령" 섹션: `azd extension`, `azd ai agent init`, `azd mcp`및 `azd infra generate`
- **📦 새 AZD AI 예제 템플릿** 에 추가 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel 및 음성 채팅 지원을 포함한 .NET RAG 채팅
  - **azure-search-openai-demo-java** — ACA를 사용하여 Langchain4J로 구현한 Java RAG 채팅/AKS 배포 옵션
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding 및 Prompty를 사용하는 멀티 에이전트 창작 글쓰기 앱
  - **serverless-chat-langchainjs** — Ollama 로컬 개발 지원을 포함하여 Azure Functions + LangChain.js + Cosmos DB를 사용하는 서버리스 RAG
  - **chat-with-your-data-solution-accelerator** — 관리 포털, Teams 통합 및 PostgreSQL을 포함하는 엔터프라이즈 RAG 가속기/Cosmos DB 옵션
  - **azure-ai-travel-agents** — .NET, Python, Java 및 TypeScript 서버를 포함하는 멀티 에이전트 MCP 오케스트레이션 참조 앱
  - **azd-ai-starter** — 최소 구성의 Azure AI 인프라 Bicep 시작 템플릿
  - **🔗 Awesome AZD AI 갤러리 링크** — 다음 갤러리 참조: [awesome-azd AI 갤러리](https://azure.github.io/awesome-azd/?tags=ai) (80개 이상의 템플릿)

#### 수정 사항
- **🔗 agents.md 탐색**: 이전 및/다음 링크가 이제 2장 README의 강의 순서와 일치합니다 (Microsoft Foundry 통합 → 에이전트 → AI 모델 배포)
- **🔗 agents.md의 끊어진 링크**: `production-ai-practices.md` 를 수정했습니다 `../chapter-08-production/production-ai-practices.md` (3곳)
- **📦 agents.md의 더 이상 사용되지 않는 코드**: 을 다음으로 대체했습니다 `opencensus` 로 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md의 잘못된 API**: 을 다음에서 `max_tokens` 에서 옮겨 `create_agent()` (으)로 `create_run()` 으로 지정했습니다 `max_completion_tokens`
- **🔢 agents.md의 토큰 수 계산**: 대략적인 `len//4` 추정값을 다음으로 대체했습니다 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 서비스를 "Cognitive Search + App Service"에서 "Azure AI Search + Azure Container Apps"로 수정했습니다 (기본 호스트가 2024년 10월에 변경됨)
- **contoso-chat**: 설명을 Azure AI Foundry + Prompty로 업데이트하여 저장소의 실제 제목 및 기술 스택과 일치시켰습니다

#### 제거
- **ai-document-processing**: 작동하지 않는 템플릿 참조를 제거했습니다 (저장소는 AZD 템플릿으로 공개적으로 접근할 수 없습니다)

#### 개선 사항
- **📝 agents.md 연습 문제**: 연습 문제 1에 예상 출력과 `azd monitor` 단계가 추가되었고, 연습 문제 2에는 전체 `FunctionTool` 등록 코드가 포함되었으며, 연습 문제 3에서는 모호한 안내를 구체적인 `prepdocs.py` 명령으로 대체했습니다
- **📚 agents.md 리소스**: 문서 링크를 최신 Azure AI Agent Service 문서 및 빠른 시작으로 업데이트했습니다
- **📋 agents.md 다음 단계 표**: 전체 장 내용을 다루도록 AI Workshop Lab 링크를 추가했습니다

#### 업데이트된 파일
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### 과정 탐색 개선
**이번 버전에서는 표 형식을 개선하여 README.md의 장 탐색 기능을 향상했습니다.**

#### 변경 사항
- **과정 맵 표**: 직접 연결되는 강의 링크, 예상 소요 시간 및 난이도 평가를 추가했습니다
- **폴더 정리**: 중복된 이전 폴더를 제거했습니다 (배포/, 시작하기/, 배포 전/, 문제 해결/)
- **링크 검증**: 과정 맵 표의 내부 링크 21개 이상을 모두 확인했습니다

### [v3.16.0] - 2026-02-05

#### 제품 이름 업데이트
**이번 버전에서는 제품 관련 표현을 최신 Microsoft 브랜드에 맞게 업데이트했습니다.**

#### 변경 사항
- **Microsoft Foundry → Microsoft Foundry**: 번역 파일을 제외한 모든 파일의 참조를 업데이트했습니다
- **Azure AI Agent Service → Foundry Agents**: 현재 브랜드에 맞게 서비스 이름을 업데이트했습니다

#### 업데이트된 파일
- `README.md` - 기본 과정 랜딩 페이지
- `changelog.md` - 버전 기록
- `course-outline.md` - 과정 구조
- `docs/chapter-02-ai-development/agents.md` - AI 에이전트 가이드
- `examples/README.md` - 예제 문서
- `workshop/README.md` - 워크숍 랜딩 페이지
- `workshop/docs/index.md` - 워크숍 색인
- `workshop/docs/instructions/*.md` - 모든 워크숍 안내 파일

---

### [v3.15.0] - 2026-02-05

#### 주요 저장소 구조 개편: 장별 폴더 이름
**이번 버전에서는 더 명확한 탐색을 위해 문서를 전용 장별 폴더로 재구성했습니다.**

#### 폴더 이름 변경
기존 폴더를 장 번호가 포함된 폴더로 대체했습니다:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 새로 추가: `docs/chapter-05-multi-agent/`

#### 파일 이동
| 파일 | 기존 위치 | 새 위치 |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| 모든 배포 전 파일 | pre-deployment/ | chapter-06-pre-deployment/ |
| 모든 문제 해결 파일 | troubleshooting/ | chapter-07-troubleshooting/ |

#### 추가 사항
- **📚 장별 README 파일**: 각 장 폴더에 다음 내용을 담은 README.md를 만들었습니다:
  - 학습 목표 및 소요 시간
  - 설명이 포함된 강의 표
  - 빠른 시작 명령
  - 다른 장으로 이동하는 탐색 링크

#### 변경 사항
- **🔗 모든 내부 링크 업데이트**: 모든 문서 파일에서 경로 78개 이상을 업데이트했습니다
- **🗺기본 README.md**: 새로운 장 구조에 맞게 과정 맵을 업데이트했습니다
- **📝 예제/README.md**: 장 폴더를 참조하도록 상호 참조를 업데이트했습니다

#### 제거
- 이전 폴더 구조 (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 저장소 구조 개편: 장 탐색
**이번 버전에서는 장 탐색용 README 파일을 추가했습니다 (v3.15.0에서 대체됨).**

---

### [v3.13.0] - 2026-02-05

#### 새 AI 에이전트 가이드
**이번 버전에서는 Azure Developer CLI를 사용하여 AI 에이전트를 배포하는 종합 가이드를 추가했습니다.**

#### 추가 사항
- **🤖 문서/microsoft-foundry/agents.md**: 다음 내용을 다루는 종합 가이드:
  - AI 에이전트의 정의와 챗봇과의 차이점
  - 빠른 시작 에이전트 템플릿 3종 (Foundry Agents, Prompty, RAG)
  - 에이전트 아키텍처 패턴 (단일 에이전트, RAG, 멀티 에이전트)
  - 도구 구성 및 사용자 지정
  - 모니터링 및 메트릭 추적
  - 비용 고려 사항 및 최적화
  - 일반적인 문제 해결 시나리오
  - 성공 기준이 포함된 실습 연습 문제 3개

#### 콘텐츠 구조
- <strong>소개</strong>: 초보자를 위한 에이전트 개념
- **빠른 시작**: 다음을 사용하여 에이전트 배포: `azd init --template get-started-with-ai-agents`
- **아키텍처 패턴**: 에이전트 패턴의 시각적 다이어그램
- <strong>구성</strong>: 도구 설정 및 환경 변수
- <strong>모니터링</strong>: Application Insights 통합
- **연습 문제**: 단계별 실습 학습 (각 20~45분)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 환경 업데이트
**이번 버전에서는 최신 도구와 더 나은 기본값을 적용하여 AZD 학습 환경의 개발 컨테이너 구성을 업데이트했습니다.**

#### 변경 사항
- **🐳 기본 이미지**: 다음에서 업데이트했습니다 `python:3.12-bullseye` 다음으로 `python:3.12-bookworm` (최신 Debian 안정 버전)
- **📛 컨테이너 이름**: 명확성을 위해 "Python 3"에서 "AZD for Beginners"로 이름을 변경했습니다

#### 추가 사항
- **🔧 새 Dev Container 기능**:
  - `azure-cli` Bicep 지원이 활성화된
  - `node:20` (AZD 템플릿용 LTS 버전)
  - `github-cli` 템플릿 관리용
  - `docker-in-docker` 컨테이너 앱 배포용

- **🔌 포트 전달**: 일반적인 개발 환경에 사용할 포트를 미리 구성했습니다:
  - 8000 (MkDocs 미리 보기)
  - 3000 (웹 앱)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 새 VS Code 확장**:
  - `ms-python.vscode-pylance` - 향상된 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions 지원
  - `ms-azuretools.vscode-docker` - Docker 지원
  - `ms-azuretools.vscode-bicep` - Bicep 언어 지원
  - `ms-azure-devtools.azure-resource-groups` - Azure 리소스 관리
  - `yzhang.markdown-all-in-one` - Markdown 편집
  - `DavidAnson.vscode-markdownlint` - Markdown 린트
  - `bierner.markdown-mermaid` - Mermaid 다이어그램 지원
  - `redhat.vscode-yaml` - YAML 지원 (azure.yaml용)
  - `eamodio.gitlens` - Git 시각화
  - `mhutchie.git-graph` - Git 기록

- **⚙️ VS Code 설정**: Python 인터프리터, 저장 시 서식 지정 및 공백 제거를 위한 기본 설정 추가

- **📦 requirements-dev.txt 업데이트**:
  - MkDocs minify 플러그인 추가
  - 코드 품질 관리를 위한 pre-commit 추가
  - Azure SDK 패키지 추가 (azure-identity, azure-mgmt-resource)

#### 수정
- **생성 후 명령**: 이제 컨테이너 시작 시 AZD 및 Azure CLI 설치 여부를 확인합니다

---

### [v3.11.0] - 2026-02-05

#### 초보자 친화적인 README 전면 개편
**이번 버전에서는 README.md를 대폭 개선해 초보자가 더 쉽게 이해할 수 있도록 했으며, AI 개발자를 위한 필수 리소스를 추가했습니다.**

#### 추가
- **🆚 Azure CLI와 AZD 비교**: 실용적인 예시를 통해 각 도구를 언제 사용해야 하는지 명확하게 설명
- **🌟 Awesome AZD 링크**: 커뮤니티 템플릿 갤러리 및 기여 리소스로 바로 연결되는 링크:
  - [Awesome AZD 갤러리](https://azure.github.io/awesome-azd/) - 바로 배포할 수 있는 템플릿 200개 이상
  - [템플릿 제출](https://github.com/Azure/awesome-azd/issues) - 커뮤니티 기여
- **🎯 빠른 시작 가이드**: 간소화된 3단계 시작하기 섹션 (설치 → 로그인 → 배포)
- **📊 경험 수준별 탐색 표**: 개발 경험에 따라 어디서 시작해야 하는지 명확하게 안내

#### 변경
- **README 구조**: 핵심 정보를 먼저 배치하도록 단계별 정보 공개 방식으로 재구성
- **소개 섹션**: 완전 초보자도 이해할 수 있도록 "The Magic of `azd up`"에 대한 설명을 다시 작성
- **중복 콘텐츠 제거**: 중복된 문제 해결 섹션 제거
- **문제 해결 명령**: 수정 `azd logs` 유효한 참조를 사용하도록 `azd monitor --logs`

#### 수정
- **🔐 인증 명령**: 추가 `azd auth login` 및 `azd auth logout` cheat-sheet.md에 추가
- **잘못된 명령 참조**: README 문제 해결 섹션에서 남아 있던 `azd logs` 제거

#### 참고
- <strong>범위</strong>: 기본 README.md 및 리소스에 변경 사항 적용/cheat-sheet.md
- **대상 독자**: AZD를 처음 사용하는 개발자를 위해 특별히 개선

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 명령 정확성 업데이트
**이번 버전에서는 문서 전체에서 존재하지 않는 AZD 명령을 수정해 모든 코드 예제가 유효한 Azure Developer CLI 구문을 사용하도록 했습니다.**

#### 수정
- **🔧 존재하지 않는 AZD 명령 제거**: 잘못된 명령을 종합적으로 점검하고 수정:
  - `azd logs` (존재하지 않음) → 다음으로 대체 `azd monitor --logs` 또는 Azure CLI 대안
  - `azd service` 하위 명령 (존재하지 않음) → 다음으로 대체 `azd show` 및 Azure CLI
  - `azd infra import/export/validate` (존재하지 않음) → 제거하거나 유효한 대안으로 대체
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 플래그 (존재하지 않음) → 제거
  - `azd provision --what-if/--rollback` 플래그 (존재하지 않음) → 다음을 사용하도록 업데이트 `--preview`
  - `azd config validate` (존재하지 않음) → 다음으로 대체 `azd config list`
  - `azd info`, `azd history`, `azd metrics` (존재하지 않음) → 제거

- **📚 명령 수정 사항이 반영된 파일**:
  - `resources/cheat-sheet.md`: 명령 참조 대폭 개편
  - `docs/deployment/deployment-guide.md`: 롤백 및 배포 전략 수정
  - `docs/troubleshooting/debugging.md`: 로그 분석 섹션 수정
  - `docs/troubleshooting/common-issues.md`: 문제 해결 명령 업데이트
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD 디버깅 섹션 수정
  - `docs/getting-started/azd-basics.md`: 모니터링 명령 수정
  - `docs/getting-started/first-project.md`: 모니터링 및 디버깅 예제 업데이트
  - `docs/getting-started/installation.md`: 도움말 및 버전 예제 수정
  - `docs/pre-deployment/application-insights.md`: 로그 보기 명령 수정
  - `docs/pre-deployment/coordination-patterns.md`: 에이전트 디버깅 명령 수정

- **📝 버전 참조 업데이트**: 
  - `docs/getting-started/installation.md`: 하드코딩된 `1.5.0` 버전을 일반적인 버전으로 변경 `1.x.x` 릴리스 링크 포함

#### 변경
- **롤백 전략**: Git 기반 롤백을 사용하도록 문서 업데이트 (AZD에는 기본 롤백 기능이 없습니다)
- **로그 보기**: 참조를 `azd logs` 및 Azure CLI 명령으로 대체 `azd monitor --logs`, `azd monitor --live`, 및 Azure CLI 명령
- **성능 섹션**: 존재하지 않는 병렬/증분 배포 플래그를 제거하고 유효한 대안 제공

#### 기술 세부 정보
- **유효한 AZD 명령**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **유효한 azd monitor 플래그**: `--live`, `--logs`, `--overview`
- **제거된 기능**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 참고
- <strong>검증</strong>: Azure Developer CLI v1.23.x에서 명령 유효성 확인

---

### [v3.9.0] - 2026-02-05

#### 워크숍 완료 및 문서 품질 업데이트
**이번 버전에서는 대화형 워크숍 모듈을 완성하고 깨진 문서 링크를 모두 수정했으며, Microsoft AZD를 사용하는 AI 개발자를 위해 전반적인 콘텐츠 품질을 개선했습니다.**

#### 추가
- **📝 CONTRIBUTING.md**: 다음 내용을 담은 새로운 기여 가이드라인 문서:
  - 문제 보고 및 변경 제안에 대한 명확한 안내
  - 새 콘텐츠를 위한 문서 작성 표준
  - 코드 예제 가이드라인 및 커밋 메시지 규칙
  - 커뮤니티 참여 정보

#### 완료
- **🎯 워크숍 모듈 7 (마무리)**: 다음 내용을 포함한 마무리 모듈을 완전히 작성했습니다:
  - 워크숍 성과 종합 요약
  - AZD, 템플릿 및 Microsoft Foundry를 다루는 핵심 개념 숙달 섹션
  - 학습 여정을 이어가기 위한 권장 사항
  - 난이도 등급이 포함된 워크숍 챌린지 연습
  - 커뮤니티 피드백 및 지원 링크

- **📚 워크숍 모듈 3 (구성 요소 분석)**: 다음 내용을 포함하도록 학습 목표 업데이트:
  - MCP 서버와 함께 GitHub Copilot을 활성화하는 안내
  - AZD 템플릿 폴더 구조 이해
  - 코드형 인프라 (Bicep) 구성 패턴
  - 실습 안내

- **🔧 워크숍 모듈 6 (리소스 제거)**: 다음 내용을 포함해 완료:
  - 리소스 정리 및 비용 관리 목표
  - `azd down` 안전한 인프라 프로비저닝 해제에 사용하는 방법
  - 소프트 삭제된 인지 서비스 복구 안내
  - GitHub Copilot 및 Azure Portal을 탐색하는 보너스 프롬프트

#### 수정
- **🔗 깨진 링크 수정**: 내부 문서의 깨진 링크 15개 이상 수정:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md 경로 수정
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md 및 production-ai-practices.md 경로 수정
  - `docs/getting-started/first-project.md`: 존재하지 않는 cicd-integration.md를 deployment-guide.md로 대체
  - `examples/retail-scenario.md`: FAQ 및 문제 해결 가이드 경로 수정
  - `examples/container-app/microservices/README.md`: 강의 홈 및 배포 가이드 경로 수정
  - `resources/faq.md` 및 `resources/glossary.md`: AI 장 참조 업데이트
  - `course-outline.md`: 강사 가이드 및 AI 워크숍 실습 참조 수정

- **📅 워크숍 상태 배너**: 상태를 "공사 중"에서 2026년 2월 날짜가 포함된 진행 중 상태로 업데이트

- **🔗 워크숍 탐색**: 존재하지 않는 lab-1-azd-basics 폴더를 가리키던 워크숍 README.md의 깨진 탐색 링크 수정

#### 변경
- **워크숍 프레젠테이션**: "공사 중" 경고 제거, 이제 워크숍이 완료되어 바로 사용할 수 있습니다
- **탐색 일관성**: 모든 워크숍 모듈에 올바른 모듈 간 탐색 기능이 있는지 확인
- **학습 경로 참조**: 올바른 microsoft-foundry 경로를 사용하도록 장 간 상호 참조 업데이트

#### 검증 완료
- ✅ 모든 영어 Markdown 파일의 내부 링크가 유효함
- ✅ 워크숍 모듈 0~7이 학습 목표와 함께 완성됨
- ✅ 장 및 모듈 간 탐색이 올바르게 작동함
- ✅ Microsoft AZD를 사용하는 AI 개발자에게 적합한 콘텐츠
- ✅ 전체적으로 초보자 친화적인 언어와 구조 유지
- ✅ CONTRIBUTING.md에 커뮤니티 기여자를 위한 명확한 안내 포함

#### 기술 구현
- **링크 검증**: 자동화된 PowerShell 스크립트로 모든 .md 내부 링크 검증
- **콘텐츠 감사**: 워크숍의 완성도와 초보자 적합성 수동 검토
- **탐색 시스템**: 일관된 장 및 모듈 탐색 패턴 적용

#### 참고
- <strong>범위</strong>: 영어 문서에만 변경 사항 적용
- <strong>번역</strong>: 이번 버전에서는 번역 폴더를 업데이트하지 않았습니다 (자동 번역은 나중에 동기화됩니다)
- **워크숍 소요 시간**: 이제 전체 워크숍에서 3~4시간의 실습 학습을 제공합니다

---

### [v3.8.0] - 2025-11-19

#### 고급 문서: 모니터링, 보안 및 다중 에이전트 패턴
**이번 버전에는 Application Insights 통합, 인증 패턴 및 프로덕션 배포를 위한 다중 에이전트 조정에 관한 종합적인 A등급 강의가 추가되었습니다.**

#### 추가
- **📊 Application Insights 통합 강의**: 의 `docs/pre-deployment/application-insights.md`:
  - 자동 프로비저닝을 포함한 AZD 중심 배포
  - Application Insights 및 Log Analytics용 완전한 Bicep 템플릿
  - 사용자 지정 원격 분석 기능이 포함된 작동하는 Python 애플리케이션 (1,200줄 이상)
  - AI/LLM 모니터링 패턴 (Microsoft Foundry Models 토큰/비용 추적)
  - Mermaid 다이어그램 6개 (아키텍처, 분산 추적, 원격 분석 흐름)
  - 실습 3개 (경고, 대시보드, AI 모니터링)
  - Kusto 쿼리 예제 및 비용 최적화 전략
  - 실시간 메트릭 스트리밍 및 디버깅
  - 프로덕션에 바로 적용 가능한 패턴을 40~50분 동안 학습

- **🔐 인증 및 보안 패턴 강의**: 의 `docs/getting-started/authsecurity.md`:
  - 인증 패턴 3가지 (연결 문자열, Key Vault, 관리 ID)
  - 보안 배포를 위한 완전한 Bicep 인프라 템플릿
  - Azure SDK 통합을 적용한 Node.js 애플리케이션 코드
  - 완성된 실습 3개 (관리 ID 활성화, 사용자 할당 ID, Key Vault 순환)
  - 보안 모범 사례 및 RBAC 구성
  - 문제 해결 가이드 및 비용 분석
  - 프로덕션에 바로 적용 가능한 암호 없는 인증 패턴

- **🤖 다중 에이전트 조정 패턴 강의**: 의 `docs/pre-deployment/coordination-patterns.md`:
  - 조정 패턴 5가지 (순차, 병렬, 계층적, 이벤트 기반, 합의)
  - 완전한 오케스트레이터 서비스 구현 (Python/Flask, 1,500줄 이상)
  - 특화된 에이전트 구현 3개 (리서처, 작성자, 편집자)
  - 메시지 큐잉을 위한 Service Bus 통합
  - 분산 시스템을 위한 Cosmos DB 상태 관리
  - 에이전트 상호 작용을 보여주는 Mermaid 다이어그램 6개
  - 고급 실습 3개 (시간 초과 처리, 재시도 로직, 회로 차단기)
  - 비용 내역 ($240-565/월) 최적화 전략 포함
  - 모니터링을 위한 Application Insights 통합

#### 개선
- **배포 전 장**: 이제 종합적인 모니터링 및 조정 패턴을 포함합니다
- **시작하기 장**: 전문적인 인증 패턴으로 강화
- **프로덕션 준비**: 보안부터 관찰 가능성까지 완벽하게 다룹니다
- **강의 개요**: 3장 및 6장의 새 강의를 반영하도록 업데이트

#### 변경
- **학습 단계**: 강의 전반에 보안 및 모니터링을 더 효과적으로 통합
- **문서 품질**: 일관된 A등급 표준 (95-97%) 새 강의 전반에 적용
- **프로덕션 패턴**: 엔터프라이즈 배포를 위한 완전한 엔드투엔드 범위

#### 개선
- **개발자 경험**: 개발부터 프로덕션 모니터링까지 명확한 경로
- **보안 표준**: 인증 및 비밀 관리에 관한 전문적인 패턴
- **관찰 가능성**: AZD와 Application Insights의 완전한 통합
- **AI 워크로드**: Microsoft Foundry Models 및 다중 에이전트 시스템을 위한 특화된 모니터링

#### 검증 완료
- ✅ 모든 강의에 완전히 작동하는 코드 포함 (코드 조각이 아님)
- ✅ 시각적 학습을 위한 Mermaid 다이어그램 (3개 강의에 총 19개)
- ✅ 검증 단계가 포함된 실습 (총 9개)
- ✅ 를 통해 배포 가능한 프로덕션용 Bicep 템플릿 `azd up`
- ✅ 비용 분석 및 최적화 전략
- ✅ 문제 해결 가이드 및 모범 사례
- ✅ 검증 명령을 포함한 지식 점검

#### 문서 등급 평가 결과
- **docs/pre-deployment/application-insights.md**: - 종합적인 모니터링 가이드
- **docs/getting-started/authsecurity.md**: - 전문적인 보안 패턴
- **docs/pre-deployment/coordination-patterns.md**: - 고급 다중 에이전트 아키텍처
- **전반적인 신규 콘텐츠**: - 일관된 고품질 기준

#### 기술 구현
- **Application Insights**: Log Analytics + 사용자 지정 원격 분석 + 분산 추적
- <strong>인증</strong>: Managed Identity + Key Vault + RBAC 패턴
- **멀티 에이전트**: Service Bus + Cosmos DB + Container Apps + 오케스트레이션
- <strong>모니터링</strong>: 실시간 메트릭 + Kusto 쿼리 + 경고 + 대시보드
- **비용 관리**: 샘플링 전략, 보존 정책, 예산 제어

### [v3.7.0] - 2025-11-19

#### 문서 품질 개선 및 새로운 Microsoft Foundry Models 예제
**이번 버전에서는 저장소 전반의 문서 품질을 높이고 gpt-4.1 채팅 인터페이스를 포함한 완전한 Microsoft Foundry Models 배포 예제를 추가합니다.**

#### 추가됨
- **🤖 Microsoft Foundry Models 채팅 예제**: 다음 위치에 작동하는 구현이 포함된 완전한 gpt-4.1 배포 `examples/azure-openai-chat/`:
  - 완전한 Microsoft Foundry Models 인프라 (gpt-4.1 모델 배포)
  - 대화 기록이 포함된 Python 명령줄 채팅 인터페이스
  - API 키를 안전하게 저장하기 위한 Key Vault 통합
  - 토큰 사용량 추적 및 비용 추정
  - 속도 제한 및 오류 처리
  - 35~45분 배포 안내가 포함된 종합 README
  - 프로덕션에 바로 사용할 수 있는 11개 파일 (Bicep 템플릿, Python 앱, 구성)
- **📚 문서 실습**: 구성 가이드에 실습을 추가했습니다:
  - 실습 1: 다중 환경 구성 (15분)
  - 실습 2: 비밀 관리 연습 (10분)
  - 명확한 성공 기준 및 확인 단계
- **✅ 배포 확인**: 배포 가이드에 확인 섹션을 추가했습니다:
  - 상태 확인 절차
  - 성공 기준 체크리스트
  - 모든 배포 명령의 예상 출력
  - 문제 해결 빠른 참조

#### 개선됨
- **예제/README.md**: A등급 품질로 업데이트 (93%):
  - 관련된 모든 섹션에 azure-openai-chat 추가
  - 로컬 예제 수를 3개에서 4개로 업데이트
  - AI 애플리케이션 예제 표에 추가
  - 중급 사용자용 빠른 시작에 통합
  - Microsoft Foundry 템플릿 섹션에 추가
  - 비교 매트릭스 및 기술 검색 섹션 업데이트
- **문서 품질**: B+에서 개선 (87%) → A- (92%) docs 폴더 전반에서:
  - 중요 명령 예제에 예상 출력 추가
  - 구성 변경에 대한 확인 단계 포함
  - 실습으로 직접 해보는 학습 강화

#### 변경됨
- **학습 과정**: 중급 학습자를 위한 AI 예제 통합 개선
- **문서 구조**: 명확한 결과가 있는 더욱 실용적인 연습
- **확인 절차**: 주요 워크플로에 명시적 성공 기준 추가

#### 개선됨
- **개발자 경험**: Microsoft Foundry Models 배포 시간이 이제 35~45분으로 단축 (복잡한 대안의 60~90분과 비교)
- **비용 투명성**: 명확한 비용 추정 ($50-200/월) Microsoft Foundry Models 예제의 경우
- **학습 경로**: AI 개발자가 azure-openai-chat을 통해 명확한 시작점을 확보
- **문서 표준**: 예상 출력 및 확인 단계의 일관성

#### 검증 완료
- ✅ Microsoft Foundry Models 예제가 다음을 사용하여 완전히 작동함 `azd up`
- ✅ 구현 파일 11개 모두 구문상 오류 없음
- ✅ README 안내가 실제 배포 경험과 일치함
- ✅ 8곳 이상의 위치에서 문서 링크 업데이트
- ✅ 예제 색인에 로컬 예제 4개가 정확하게 반영됨
- ✅ 표에 중복된 외부 링크가 없음
- ✅ 모든 탐색 참조가 올바름

#### 기술 구현
- **Microsoft Foundry Models 아키텍처**: gpt-4.1 + Key Vault + Container Apps 패턴
- <strong>보안</strong>: Managed Identity를 사용할 수 있으며 비밀은 Key Vault에 저장
- <strong>모니터링</strong>: Application Insights 통합
- **비용 관리**: 토큰 추적 및 사용량 최적화
- <strong>배포</strong>: 단일 `azd up` 전체 설정을 위한 명령

### [v3.6.0] - 2025-11-19

#### 주요 업데이트: Container App 배포 예제
**이번 버전에서는 Azure Developer CLI를 사용하여 포괄적이고 프로덕션에 바로 사용할 수 있는 컨테이너 애플리케이션 배포 예제를 소개합니다 (AZD)와 함께 전체 문서 및 학습 경로 통합을 제공합니다.**

#### 추가됨
- **🚀 Container App 예제**: 새 로컬 예제 위치: `examples/container-app/`:
  - [마스터 가이드](examples/container-app/README.md): 컨테이너 배포, 빠른 시작, 프로덕션 및 고급 패턴에 대한 전체 개요
  - [간단한 Flask API](../../examples/container-app/simple-flask-api): 초보자에게 적합한 REST API로, 0까지 축소, 상태 프로브, 모니터링 및 문제 해결 포함
  - [마이크로서비스 아키텍처](../../examples/container-app/microservices): 프로덕션에 바로 사용할 수 있는 다중 서비스 배포 (API Gateway, Product, Order, User, Notification), 비동기 메시징, Service Bus, Cosmos DB, Azure SQL, 분산 추적, 블루-그린/카나리아 배포
- **모범 사례**: 보안, 모니터링, 비용 최적화 및 CI/컨테이너 워크로드용 CD 지침
- **코드 샘플**: 완전한 `azure.yaml`, Bicep 템플릿 및 다중 언어 서비스 구현 (Python, Node.js, C#, Go)
- **테스트 및 문제 해결**: 종단 간 테스트 시나리오, 모니터링 명령, 문제 해결 안내

#### 변경됨
- **README.md**: "로컬 예제 - 컨테이너 애플리케이션" 아래에 새 컨테이너 앱 예제를 소개하고 링크하도록 업데이트
- **예제/README.md**: 컨테이너 앱 예제를 강조하고, 비교 매트릭스 항목을 추가하고, 기술/아키텍처 참조를 업데이트하도록 수정
- **강의 개요 및 학습 가이드**: 관련 장에서 새 컨테이너 앱 예제 및 배포 패턴을 참조하도록 업데이트

#### 검증 완료
- ✅ 모든 새 예제는 다음을 사용해 배포할 수 있으며 `azd up` 모범 사례를 따름
- ✅ 문서 상호 링크 및 탐색 기능 업데이트
- ✅ 예제에서 프로덕션 마이크로서비스를 포함한 초급부터 고급까지의 시나리오 다룸

#### 참고
- <strong>범위</strong>: 영어 문서 및 예제만 해당
- **다음 단계**: 향후 릴리스에서 추가 고급 컨테이너 패턴과 CI/CD 자동화로 확장

### [v3.5.0] - 2025-11-19

#### 제품 리브랜딩: Microsoft Foundry
**이번 버전에서는 Microsoft의 공식 리브랜딩을 반영해 모든 영어 문서에서 제품 이름을 "Microsoft Foundry"에서 "Microsoft Foundry"로 전면 변경합니다.**

#### 변경됨
- **🔄 제품 이름 업데이트**: "Microsoft Foundry"에서 "Microsoft Foundry"로 전면 리브랜딩
  - 영어 문서의 모든 참조 업데이트 위치: `docs/` 폴더
  - 폴더 이름 변경: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 파일 이름 변경: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 문서 파일 7개에서 총 23개의 콘텐츠 참조 업데이트

- **📁 폴더 구조 변경**:
  - `docs/ai-foundry/` 이름을 다음으로 변경 `docs/microsoft-foundry/`
  - 새 폴더 구조를 반영하도록 모든 상호 참조 업데이트
  - 모든 문서의 탐색 링크 검증

- **📄 파일 이름 변경**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 새 파일 이름을 참조하도록 모든 내부 링크 업데이트

#### 업데이트된 파일
- **장 문서** (파일 7개):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 탐색 링크 3개 업데이트
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 제품 이름 참조 4개 업데이트
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 이전 업데이트에서 이미 Microsoft Foundry 사용 (에서 변경)
  - `docs/microsoft-foundry/production-ai-practices.md` - 참조 3개 업데이트 (개요, 커뮤니티 피드백, 문서)
  - `docs/getting-started/azd-basics.md` - 상호 참조 링크 4개 업데이트
  - `docs/getting-started/first-project.md` - 장 탐색 링크 2개 업데이트
  - `docs/getting-started/installation.md` - 다음 장 링크 2개 업데이트
  - `docs/troubleshooting/ai-troubleshooting.md` - 참조 3개 업데이트 (탐색, Discord 커뮤니티)
  - `docs/troubleshooting/common-issues.md` - 탐색 링크 1개 업데이트
  - `docs/troubleshooting/debugging.md` - 탐색 링크 1개 업데이트

- **강의 구조 파일** (파일 2개):
  - `README.md` - 참조 17개 업데이트 (강의 개요, 장 제목, 템플릿 섹션, 커뮤니티 인사이트)
  - `course-outline.md` - 참조 14개 업데이트 (개요, 학습 목표, 장 리소스)

#### 검증 완료
- ✅ 영어 문서에 "ai-foundry" 폴더 경로 참조가 더 이상 없음
- ✅ 영어 문서에 "Microsoft Foundry" 제품 이름 참조가 더 이상 없음
- ✅ 새 폴더 구조에서 모든 탐색 링크가 정상 작동
- ✅ 파일 및 폴더 이름 변경 완료
- ✅ 장 간 상호 참조 검증

#### 참고
- <strong>범위</strong>: 다음 위치의 영어 문서에 변경 사항 적용 `docs/` 폴더만
- <strong>번역</strong>: 번역 폴더 (`translations/`) 이번 버전에서는 업데이트하지 않음
- <strong>워크숍</strong>: 워크숍 자료 (`workshop/`) 이번 버전에서는 업데이트하지 않음
- <strong>예제</strong>: 예제 파일에는 이전 이름이 여전히 사용될 수 있으며 (향후 업데이트에서 수정 예정)
- **외부 링크**: 외부 URL 및 GitHub 저장소 참조는 변경되지 않음

#### 기여자를 위한 마이그레이션 가이드
이전 구조를 참조하는 로컬 브랜치 또는 문서가 있는 경우:
1. 폴더 참조 업데이트: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 파일 참조 업데이트: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 제품 이름 바꾸기: "Microsoft Foundry" → "Microsoft Foundry"
4. 모든 내부 문서 링크가 여전히 작동하는지 확인

---

### [v3.4.0] - 2025-10-24

#### 인프라 미리 보기 및 유효성 검사 개선
**이번 버전에서는 새로운 Azure Developer CLI 미리 보기 기능을 포괄적으로 지원하고 워크숍 사용자 경험을 개선합니다.**

#### 추가됨
- **🧪 azd provision --preview 기능 문서**: 새로운 인프라 미리 보기 기능에 대한 포괄적인 설명
  - 치트 시트의 명령 참조 및 사용 예제
  - 사용 사례 및 이점과 함께 프로비저닝 가이드에 상세히 통합
  - 더 안전한 배포 유효성 검사를 위한 배포 전 점검 통합
  - 안전을 우선시하는 배포 방식으로 시작 가이드 업데이트
- **🚧 워크숍 상태 배너**: 워크숍 개발 상태를 표시하는 전문적인 HTML 배너
  - 명확한 사용자 안내를 위한 그라데이션 디자인과 공사 표시
  - 투명성을 위한 마지막 업데이트 타임스탬프
  - 모든 기기 유형에 맞춘 모바일 반응형 디자인

#### 개선됨
- **인프라 안전**: 배포 문서 전반에 미리 보기 기능 통합
- **배포 전 유효성 검사**: 자동화 스크립트에 인프라 미리 보기 테스트 추가
- **개발자 워크플로**: 모범 사례로 미리 보기를 포함하도록 명령 순서 업데이트
- **워크숍 경험**: 콘텐츠 개발 상태에 대한 명확한 사용자 기대치 설정

#### 변경됨
- **배포 모범 사례**: 미리 보기 우선 워크플로를 권장 방식으로 지정
- **문서 흐름**: 학습 과정의 앞부분으로 인프라 유효성 검사 이동
- **워크숍 프레젠테이션**: 명확한 개발 일정에 따른 전문적인 상태 안내

#### 개선됨
- **안전 우선 접근 방식**: 이제 배포 전에 인프라 변경 사항을 검증할 수 있음
- **팀 협업**: 검토 및 승인을 위해 미리 보기 결과를 공유할 수 있음
- **비용 인식**: 프로비저닝 전에 리소스 비용을 더 잘 파악
- **위험 완화**: 사전 유효성 검사를 통해 배포 실패 감소

#### 기술 구현
- **다중 문서 통합**: 주요 파일 4개에 미리 보기 기능 문서화
- **명령 패턴**: 문서 전반에서 구문 및 예제 일관성 유지
- **모범 사례 통합**: 유효성 검사 워크플로 및 스크립트에 미리 보기 포함
- **시각적 표시**: 쉽게 찾을 수 있도록 새로운 기능을 명확히 표시

#### 워크숍 인프라
- **상태 안내**: 그라데이션 스타일의 전문적인 HTML 배너
- **사용자 경험**: 명확한 개발 상태 안내로 혼란 방지
- **전문적인 프레젠테이션**: 기대치를 설정하면서 저장소의 신뢰성 유지
- **일정 투명성**: 책임성을 위한 2025년 10월 마지막 업데이트 타임스탬프

### [v3.3.0] - 2025-09-24

#### 개선된 워크숍 자료 및 대화형 학습 경험
**이번 버전에서는 브라우저 기반 대화형 가이드와 체계적인 학습 경로를 갖춘 포괄적인 워크숍 자료를 제공합니다.**

#### 추가됨
- **🎥 대화형 워크숍 가이드**: MkDocs 미리 보기 기능을 갖춘 브라우저 기반 워크숍 경험
- **📝 체계적인 워크숍 안내**: 탐색부터 사용자 지정까지 7단계 안내 학습 경로
  - 0-소개: 워크숍 개요 및 설정
  - 1-AI-템플릿-선택: 템플릿 탐색 및 선택 절차
  - 2-AI-템플릿-검증: 배포 및 유효성 검사 절차
  - 3-AI-템플릿-분석: 템플릿 아키텍처 이해
  - 4-AI-템플릿-구성: 구성 및 사용자 지정
  - 5-AI-템플릿-사용자-지정: 고급 수정 및 반복 작업
  - 6-인프라-해체: 정리 및 리소스 관리
  - 7-마무리: 요약 및 다음 단계
- **🛠️ 워크숍 도구**: 향상된 학습 경험을 위한 Material 테마 기반 MkDocs 구성
- **🎯 실습 중심 학습 경로**: 3단계 방법론 (탐색 → 배포 → 사용자 지정)
- **📱 GitHub Codespaces 통합**: 원활한 개발 환경 설정

#### 개선됨
- **AI 워크숍 실습 환경**: 포괄적인 2~3시간 분량의 체계적인 학습 경험으로 확장
- **워크숍 문서**: 탐색 기능 및 시각 자료를 갖춘 전문적인 구성
- **학습 진행 과정**: 템플릿 선택부터 프로덕션 배포까지 명확한 단계별 안내
- **개발자 경험**: 간소화된 개발 워크플로를 위한 통합 도구

#### 개선됨
- <strong>접근성</strong>: 검색, 복사 기능 및 테마 전환을 지원하는 브라우저 기반 인터페이스
- **자기 주도 학습**: 다양한 학습 속도에 맞는 유연한 워크숍 구조
- **실제 적용**: 실제 AI 템플릿 배포 시나리오
- **커뮤니티 통합**: 워크숍 지원 및 협업을 위한 Discord 통합

#### 워크숍 기능
- **내장 검색**: 키워드 및 강의를 빠르게 검색
- **코드 블록 복사**: 모든 코드 예제를 마우스 오버하여 복사하는 기능
- **테마 전환**: 다크/다양한 선호도에 맞춘 라이트 모드 지원
- **시각 자료**: 이해를 돕는 스크린샷과 다이어그램
- **도움말 통합**: 커뮤니티 지원을 위한 Discord 바로가기

### [v3.2.0] - 2025-09-17

#### 주요 탐색 구조 개편 및 챕터 기반 학습 시스템
**이번 버전에서는 저장소 전체의 탐색 기능을 개선하고 포괄적인 챕터 기반 학습 구조를 도입했습니다.**

#### 추가됨
- **📚 챕터 기반 학습 시스템**: 전체 과정을 8개의 단계별 학습 챕터로 재구성
  - 1장: 기초 및 빠른 시작 (⭐ - 30~45분)
  - 2장: AI 우선 개발 (⭐⭐ - 1~2시간)
  - 3장: 구성 및 인증 (⭐⭐ - 45~60분)
  - 4장: 코드형 인프라 및 배포 (⭐⭐⭐ - 1~1.5시간)
  - 5장: 멀티 에이전트 AI 솔루션 (⭐⭐⭐⭐ - 2~3시간)
  - 6장: 배포 전 검증 및 계획 (⭐⭐ - 1시간)
  - 7장: 문제 해결 및 디버깅 (⭐⭐ - 1~1.5시간)
  - 8장: 프로덕션 및 엔터프라이즈 패턴 (⭐⭐⭐⭐ - 2~3시간)
- **📚 종합 탐색 시스템**: 모든 문서에 일관된 탐색 헤더와 푸터 제공
- **🎯 진행 상황 추적**: 과정 완료 체크리스트 및 학습 검증 시스템
- **🗺학습 경로 안내**: 경험 수준과 목표에 맞는 명확한 시작점
- **🔗 상호 참조 탐색**: 관련 챕터와 선수 학습 항목을 명확하게 연결

#### 개선됨
- **README 구조**: 챕터 기반 구성의 체계적인 학습 플랫폼으로 전환
- **문서 탐색**: 이제 모든 페이지에 챕터 정보와 학습 진행 안내가 포함됩니다
- **템플릿 구성**: 예제와 템플릿을 적절한 학습 챕터에 연결
- **자료 통합**: 요약 자료, FAQ, 학습 안내서를 관련 챕터와 연결
- **워크숍 통합**: 실습 랩을 여러 챕터의 학습 목표에 연결

#### 변경됨
- **학습 진행 순서**: 선형 문서에서 유연한 챕터 기반 학습으로 전환
- **구성 가이드 배치**: 더 나은 학습 흐름을 위해 구성 가이드를 3장으로 이동
- **AI 콘텐츠 통합**: 학습 과정 전반에 AI 관련 콘텐츠를 더 효과적으로 통합
- **프로덕션 콘텐츠**: 엔터프라이즈 학습자를 위해 고급 패턴을 8장에 통합

#### 개선됨
- **사용자 경험**: 명확한 탐색 경로와 챕터 진행 표시
- <strong>접근성</strong>: 과정을 더 쉽게 탐색할 수 있도록 일관된 탐색 패턴 제공
- **전문적인 구성**: 학술 및 기업 교육에 적합한 대학식 과정 구조
- **학습 효율**: 구성을 개선해 관련 콘텐츠를 찾는 시간 단축

#### 기술 구현
- **탐색 헤더**: 40개 이상의 문서 파일에서 챕터 탐색 방식을 표준화
- **푸터 탐색**: 일관된 학습 진행 안내 및 챕터 완료 표시
- **상호 연결**: 관련 개념을 연결하는 포괄적인 내부 링크 시스템
- **챕터 매핑**: 학습 목표와 템플릿 및 예제를 명확하게 연결

#### 학습 안내서 개선
- **📚 포괄적인 학습 목표**: 8개 챕터 체계에 맞게 학습 안내서 재구성
- **🎯 챕터 기반 평가**: 각 챕터에 구체적인 학습 목표와 실습 포함
- **📋 진행 상황 추적**: 측정 가능한 성과와 완료 체크리스트가 포함된 주간 학습 일정
- **❓ 평가 질문**: 전문적인 성과를 위한 챕터별 지식 검증 질문
- **🛠실습 과제**: 실제 배포 시나리오와 문제 해결을 활용한 실습 활동
- **📊 기술 역량 발전**: 기초 개념부터 엔터프라이즈 패턴까지 명확한 단계별 발전 경로와 경력 개발 중점
- **🎓 인증 체계**: 전문성 개발 성과 및 커뮤니티 인정 시스템
- **⏱일정 관리**: 마일스톤 검증이 포함된 체계적인 10주 학습 계획

### [v3.1.0] - 2025-09-17

#### 멀티 에이전트 AI 솔루션 개선
**이번 버전에서는 에이전트 이름을 개선하고 문서를 보강하여 멀티 에이전트 리테일 솔루션을 향상했습니다.**

#### 변경됨
- **멀티 에이전트 용어**: 명확한 이해를 위해 리테일 멀티 에이전트 솔루션 전반의 "Cora agent"를 "Customer agent"로 변경
- **에이전트 아키텍처**: 모든 문서, ARM 템플릿, 코드 예제의 이름을 일관된 "Customer agent"로 업데이트
- **구성 예제**: 업데이트된 명명 규칙을 적용해 에이전트 구성 패턴 현대화
- **문서 일관성**: 모든 참조에서 전문적이고 설명적인 에이전트 이름을 사용하도록 정비

#### 개선됨
- **ARM 템플릿 패키지**: retail-multiagent-arm-template의 Customer agent 참조 업데이트
- **아키텍처 다이어그램**: 업데이트된 에이전트 이름에 맞춰 Mermaid 다이어그램 새로 정비
- **코드 예제**: Python 클래스와 구현 예제에서 이제 CustomerAgent 이름 사용
- **환경 변수**: 모든 배포 스크립트를 업데이트하여 다음을 사용 CUSTOMER_AGENT_NAME 규칙

#### 개선됨
- **개발자 경험**: 문서에서 에이전트의 역할과 책임을 더 명확하게 설명
- **프로덕션 준비**: 엔터프라이즈 명명 규칙과 더욱 잘 부합
- **학습 자료**: 교육 목적에 더 직관적인 에이전트 이름 사용
- **템플릿 사용성**: 에이전트 기능과 배포 패턴을 더 쉽게 이해할 수 있도록 개선

#### 기술 세부 정보
- CustomerAgent 참조를 반영해 Mermaid 아키텍처 다이어그램 업데이트
- Python 예제의 CoraAgent 클래스 이름을 CustomerAgent로 변경
- ARM 템플릿 JSON 구성을 수정해 "customer" 에이전트 유형 사용
- 환경 변수 CORA에서_AGENT_* 를 CUSTOMER로_AGENT_* 패턴
- 모든 배포 명령과 컨테이너 구성을 새로 정비

### [v3.0.0] - 2025-09-12

#### 주요 변경 사항 - AI 개발자 중심 및 Microsoft Foundry 통합
**이번 버전에서는 Microsoft Foundry 통합을 통해 저장소를 AI 중심의 종합 학습 자료로 전환합니다.**

#### 추가됨
- **🤖 AI 우선 학습 경로**: AI 개발자와 엔지니어를 우선하는 전면적인 재구성
- **Microsoft Foundry 통합 가이드**: AZD를 Microsoft Foundry 서비스에 연결하는 포괄적인 문서
- **AI 모델 배포 패턴**: 모델 선택, 구성 및 프로덕션 배포 전략을 다루는 상세 가이드
- **AI 워크숍 랩**: AI 애플리케이션을 AZD 배포 가능 솔루션으로 전환하는 2~3시간 실습 워크숍
- **프로덕션 AI 모범 사례**: AI 워크로드 확장, 모니터링 및 보안을 위한 엔터프라이즈급 패턴
- **AI 전용 문제 해결 가이드**: Microsoft Foundry Models, Cognitive Services 및 AI 배포 문제를 위한 포괄적인 문제 해결 안내
- **AI 템플릿 갤러리**: 복잡도 평가가 포함된 Microsoft Foundry 템플릿 추천 모음
- **워크숍 자료**: 실습 랩과 참고 자료를 포함한 완전한 워크숍 구성

#### 개선됨
- **README 구조**: Microsoft Foundry Discord의 커뮤니티 관심 데이터 45%를 반영한 AI 개발자 중심 구성
- **학습 경로**: 학생 및 DevOps 엔지니어를 위한 기존 경로와 함께 AI 개발자 전용 학습 경로 제공
- **템플릿 추천**: azure-search-openai-demo, contoso-chat, openai-chat-app-quickstart 등 추천 AI 템플릿
- **커뮤니티 통합**: AI 전용 채널과 토론을 통해 Discord 커뮤니티 지원 강화

#### 보안 및 프로덕션 중점
- **관리형 ID 패턴**: AI 전용 인증 및 보안 구성
- **비용 최적화**: AI 워크로드의 토큰 사용량 추적 및 예산 제어
- **다중 지역 배포**: 전 세계 AI 애플리케이션 배포 전략
- **성능 모니터링**: AI 전용 메트릭 및 Application Insights 통합

#### 문서 품질
- **선형 과정 구조**: 초급부터 고급 AI 배포 패턴까지 논리적으로 진행
- **검증된 URL**: 모든 외부 저장소 링크를 확인하여 접근 가능한지 검증
- **완전한 참고 자료**: 모든 내부 문서 링크의 유효성과 작동 여부 검증
- **프로덕션 준비 완료**: 실제 사례를 포함한 엔터프라이즈 배포 패턴

### [v2.0.0] - 2025-09-09

#### 주요 변경 사항 - 저장소 재구성 및 전문성 강화
**이번 버전에서는 저장소 구조와 콘텐츠 표현을 대폭 개편했습니다.**

#### 추가됨
- **체계적인 학습 프레임워크**: 이제 모든 문서 페이지에 소개, 학습 목표, 학습 성과 섹션 포함
- **탐색 시스템**: 추가됨: 이전/모든 문서에 다음 강의 링크를 추가해 학습 진행을 안내
- **학습 안내서**: 학습 목표, 연습 과제, 평가 자료를 포함한 포괄적인 study-guide.md
- **전문적인 구성**: 접근성과 전문적인 외관을 개선하기 위해 모든 이모지 아이콘 제거
- **개선된 콘텐츠 구조**: 학습 자료의 구성과 흐름 개선

#### 변경됨
- **문서 형식**: 학습 중심의 일관된 구조로 모든 문서를 표준화
- **탐색 흐름**: 모든 학습 자료에 논리적인 진행 순서 적용
- **콘텐츠 표현**: 명확하고 전문적인 서식을 위해 장식 요소 제거
- **링크 구조**: 새 탐색 시스템을 지원하도록 모든 내부 링크 업데이트

#### 개선됨
- <strong>접근성</strong>: 스크린 리더 호환성을 높이기 위해 이모지 의존성 제거
- **전문적인 외관**: 엔터프라이즈 학습에 적합한 깔끔한 학술 스타일 구성
- **학습 경험**: 각 강의의 명확한 목표와 성과를 포함한 체계적인 접근 방식
- **콘텐츠 구성**: 관련 주제 간 논리적 흐름과 연결성 개선

### [v1.0.0] - 2025-09-09

#### 최초 릴리스 - AZD 종합 학습 저장소

#### 추가됨
- **핵심 문서 구조**
  - 완전한 시작 가이드 시리즈
  - 포괄적인 배포 및 프로비저닝 문서
  - 상세한 문제 해결 자료 및 디버깅 가이드
  - 배포 전 검증 도구 및 절차

- **시작하기 모듈**
  - AZD 기초: 핵심 개념 및 용어
  - 설치 가이드: 플랫폼별 설정 안내
  - 구성 가이드: 환경 설정 및 인증
  - 첫 프로젝트 튜토리얼: 단계별 실습 학습

- **배포 및 프로비저닝 모듈**
  - 배포 가이드: 전체 워크플로 문서
  - 프로비저닝 가이드: Bicep을 사용한 코드형 인프라
  - 프로덕션 배포 모범 사례
  - 다중 서비스 아키텍처 패턴

- **배포 전 검증 모듈**
  - 용량 계획: Azure 리소스 가용성 검증
  - SKU 선택: 서비스 계층에 대한 종합 안내
  - 사전 점검: 자동화된 검증 스크립트 (PowerShell 및 Bash)
  - 비용 추산 및 예산 계획 도구

- **문제 해결 모듈**
  - 일반적인 문제: 자주 발생하는 문제와 해결 방법
  - 디버깅 가이드: 체계적인 문제 해결 방법론
  - 고급 진단 기술 및 도구
  - 성능 모니터링 및 최적화

- **자료 및 참고 문헌**
  - 명령어 요약표: 필수 명령의 빠른 참조
  - 용어집: 용어 및 약어에 대한 포괄적인 정의
  - FAQ: 자주 묻는 질문에 대한 상세 답변
  - 외부 자료 링크 및 커뮤니티 연결

- **예제 및 템플릿**
  - 간단한 웹 애플리케이션 예제
  - 정적 웹 사이트 배포 템플릿
  - 컨테이너 애플리케이션 구성
  - 데이터베이스 통합 패턴
  - 마이크로서비스 아키텍처 예제
  - 서버리스 함수 구현

#### 기능
- **다중 플랫폼 지원**: Windows, macOS, Linux용 설치 및 구성 가이드
- **다양한 숙련도 지원**: 학생부터 전문 개발자까지를 위한 콘텐츠
- **실용성 중점**: 실습 예제와 실제 시나리오
- **포괄적인 범위**: 기초 개념부터 고급 엔터프라이즈 패턴까지
- **보안 우선 접근 방식**: 전 과정에 보안 모범 사례 통합
- **비용 최적화**: 비용 효율적인 배포 및 리소스 관리 안내

#### 문서 품질
- **상세한 코드 예제**: 실용적이고 검증된 코드 샘플
- **단계별 지침**: 명확하고 실행 가능한 안내
- **포괄적인 오류 처리**: 일반적인 문제에 대한 문제 해결 안내
- **모범 사례 통합**: 업계 표준 및 권장 사항
- **버전 호환성**: 최신 Azure 서비스 및 azd 기능을 반영

## 향후 개선 계획

### 버전 3.1.0 (계획됨)
#### AI 플랫폼 확장
- **다중 모델 지원**: Hugging Face, Azure Machine Learning 및 사용자 지정 모델을 위한 통합 패턴
- **AI 에이전트 프레임워크**: LangChain, Semantic Kernel, AutoGen 배포용 템플릿
- **고급 RAG 패턴**: Azure AI Search 외의 벡터 데이터베이스 옵션 (Pinecone, Weaviate 등)
- **AI 관측성**: 모델 성능, 토큰 사용량 및 응답 품질에 대한 모니터링 강화

#### 개발자 경험
- **VS Code 확장**: AZD와 Microsoft Foundry를 통합한 개발 환경
- **GitHub Copilot 통합**: AI 지원 AZD 템플릿 생성
- **대화형 튜토리얼**: AI 시나리오를 위한 자동 검증 기능이 포함된 실습 코딩 과제
- **동영상 콘텐츠**: AI 배포에 중점을 둔 시각 학습자용 보충 동영상 튜토리얼

### 버전 4.0.0 (계획됨)
#### 엔터프라이즈 AI 패턴
- **거버넌스 프레임워크**: AI 모델 거버넌스, 규정 준수 및 감사 추적
- **다중 테넌트 AI**: 격리된 AI 서비스로 여러 고객을 지원하는 패턴
- **엣지 AI 배포**: Azure IoT Edge 및 컨테이너 인스턴스와의 통합
- **하이브리드 클라우드 AI**: AI 워크로드를 위한 멀티 클라우드 및 하이브리드 배포 패턴

#### 고급 기능
- **AI 파이프라인 자동화**: Azure Machine Learning 파이프라인과 MLOps 통합
- **고급 보안**: 제로 트러스트 패턴, 프라이빗 엔드포인트 및 고급 위협 방지
- **성능 최적화**: 처리량이 높은 AI 애플리케이션을 위한 고급 튜닝 및 확장 전략
- **전 세계 배포**: AI 애플리케이션을 위한 콘텐츠 전송 및 엣지 캐싱 패턴

### 버전 3.0.0 (계획됨) - 현재 릴리스로 대체됨
#### 제안된 추가 사항 - v3.0.0에서 구현 완료
- ✅ **AI 중심 콘텐츠**: 포괄적인 Microsoft Foundry 통합 (완료)
- ✅ **대화형 튜토리얼**: 실습 AI 워크숍 랩 (완료)
- ✅ **고급 보안 모듈**: AI 전용 보안 패턴 (완료)
- ✅ **성능 최적화**: AI 워크로드 튜닝 전략 (완료)

### 버전 2.1.0 (계획됨) - v3.0.0에서 일부 구현
#### 사소한 개선 사항 - 일부는 현재 릴리스에서 완료
- ✅ **추가 예제**: AI 중심 배포 시나리오 (완료)
- ✅ **확장 FAQ**: AI 관련 질문 및 문제 해결 (완료)
- **도구 통합**: 향상된 IDE 및 편집기 통합 가이드
- ✅ **모니터링 확장**: AI 관련 모니터링 및 경고 패턴 (완료)

#### 향후 릴리스로 예정된 항목
- **모바일 친화적 문서**: 모바일 학습을 위한 반응형 디자인
- **오프라인 액세스**: 다운로드 가능한 문서 패키지
- **향상된 IDE 통합**: AZD + AI 워크플로를 위한 VS Code 확장
- **커뮤니티 대시보드**: 실시간 커뮤니티 지표 및 기여 추적

## 변경 로그에 기여하기

### 변경 사항 보고
이 저장소에 기여할 때는 변경 로그 항목에 다음 내용을 포함해 주세요:

1. **버전 번호**: 시맨틱 버저닝 준수 (major.minor.patch)
2. <strong>날짜</strong>: YYYY-MM-DD 형식의 릴리스 또는 업데이트 날짜
3. <strong>범주</strong>: 추가됨, 변경됨, 사용 중단됨, 제거됨, 수정됨, 보안
4. **명확한 설명**: 변경된 내용을 간결하게 설명
5. **영향 평가**: 변경 사항이 기존 사용자에게 미치는 영향

### 변경 범주

#### 추가됨
- 새로운 기능, 문서 섹션 또는 역량
- 새로운 예제, 템플릿 또는 학습 자료
- 추가 도구, 스크립트 또는 유틸리티

#### 변경됨
- 기존 기능 또는 문서 수정
- 명확성 또는 정확성을 높이기 위한 업데이트
- 콘텐츠 또는 구성의 재편

#### 사용 중단됨
- 단계적으로 폐지되는 기능 또는 접근 방식
- 제거 예정인 문서 섹션
- 더 나은 대안이 있는 방법

#### 제거됨
- 더 이상 관련이 없는 기능, 문서 또는 예제
- 오래된 정보 또는 사용이 중단된 접근 방식
- 중복되거나 통합된 콘텐츠

#### 수정됨
- 문서 또는 코드의 오류 수정
- 보고된 문제 해결
- 정확성 또는 기능 개선

#### 보안
- 보안 관련 개선 또는 수정
- 보안 모범 사례 업데이트
- 보안 취약성 해결

### 시맨틱 버저닝 가이드라인

#### 메이저 버전 (X.0.0)
- 사용자의 조치가 필요한 호환성이 깨지는 변경 사항
- 콘텐츠 또는 구성의 대대적인 재편
- 기본 접근 방식이나 방법론을 바꾸는 변경 사항

#### 마이너 버전 (X.Y.0)
- 새로운 기능 또는 콘텐츠 추가
- 이전 버전과의 호환성을 유지하는 개선 사항
- 추가 예제, 도구 또는 자료

#### 패치 버전 (X.Y.Z)
- 버그 수정 및 오류 정정
- 기존 콘텐츠의 사소한 개선
- 명확한 설명 및 소규모 개선

## 커뮤니티 피드백 및 제안

이 학습 자료를 개선하기 위한 커뮤니티의 피드백을 적극적으로 환영합니다:

### 피드백 제공 방법
- **GitHub 이슈**: 문제를 보고하거나 개선 사항 제안 (AI 관련 이슈도 환영합니다)
- **Discord 토론**: 아이디어를 공유하고 Microsoft Foundry 커뮤니티에 참여하세요
- **풀 리퀘스트**: 콘텐츠, 특히 AI 템플릿과 가이드의 직접적인 개선에 기여하세요
- **Microsoft Foundry Discord**: 참여하세요 #AZD + AI 토론을 위한 Azure 채널
- **커뮤니티 포럼**: 더 폭넓은 Azure 개발자 토론에 참여하세요

### 피드백 범주
- **AI 콘텐츠 정확성**: AI 서비스 통합 및 배포 정보에 대한 수정
- **학습 경험**: AI 개발자 학습 흐름 개선 제안
- **누락된 AI 콘텐츠**: 추가 AI 템플릿, 패턴 또는 예제 요청
- <strong>접근성</strong>: 다양한 학습 요구를 위한 개선
- **AI 도구 통합**: AI 개발 워크플로 통합 개선 제안
- **프로덕션 AI 패턴**: 엔터프라이즈 AI 배포 패턴 요청

### 응답 약속
- **이슈 응답**: 보고된 문제에 대해 48시간 이내
- **기능 요청**: 1주일 이내 평가
- **커뮤니티 기여**: 1주일 이내 검토
- **보안 문제**: 신속한 응답으로 최우선 처리

## 유지 관리 일정

### 정기 업데이트
- **월간 검토**: 콘텐츠 정확성 및 링크 검증
- **분기별 업데이트**: 주요 콘텐츠 추가 및 개선
- **반기별 검토**: 종합적인 재편 및 개선
- **연간 릴리스**: 주요 개선 사항이 포함된 메이저 버전 업데이트

### 모니터링 및 품질 보증
- **자동 테스트**: 코드 예제 및 링크 정기 검증
- **커뮤니티 피드백 반영**: 사용자 제안을 정기적으로 반영
- **기술 업데이트**: 최신 Azure 서비스 및 azd 릴리스에 맞춰 조정
- **접근성 감사**: 포용적 디자인 원칙에 대한 정기 검토

## 버전 지원 정책

### 현재 버전 지원
- **최신 메이저 버전**: 정기 업데이트를 포함한 전체 지원
- **이전 메이저 버전**: 12개월 동안 보안 업데이트 및 중요 수정 제공
- **레거시 버전**: 커뮤니티 지원만 제공하며 공식 업데이트는 없음

### 마이그레이션 안내
메이저 버전이 출시되면 다음을 제공합니다:
- **마이그레이션 가이드**: 단계별 전환 안내
- **호환성 참고 사항**: 호환성이 깨지는 변경 사항에 대한 세부 정보
- **도구 지원**: 마이그레이션을 지원하는 스크립트 또는 유틸리티
- **커뮤니티 지원**: 마이그레이션 관련 질문을 위한 전용 포럼

---

<strong>탐색</strong>
- **이전 강의**: [학습 가이드](resources/study-guide.md)
- **다음 강의**: 돌아가기: [기본 README](README.md)

**최신 소식 받기**: 학습 자료의 새 릴리스와 중요 업데이트 알림을 받으려면 이 저장소를 지켜보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->