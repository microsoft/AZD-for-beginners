# 변경 로그 - AZD For Beginners

## 소개

이 변경 로그에는 AZD For Beginners 리포지토리의 주요 변경 사항, 업데이트 및 개선 사항이 모두 기록되어 있습니다. 의미 체계 버전 관리 원칙을 따르며, 버전 간 변경 사항을 사용자가 파악할 수 있도록 이 로그를 유지합니다.

## 학습 목표

이 변경 로그를 검토하면 다음을 할 수 있습니다.
- 새로운 기능과 추가된 콘텐츠 파악
- 기존 문서의 개선 사항 이해
- 정확성을 위한 버그 수정 및 정정 사항 추적
- 시간의 흐름에 따른 학습 자료의 발전 과정 파악

## 학습 성과

변경 로그 항목을 검토한 후에는 다음을 할 수 있습니다.
- 학습에 사용할 수 있는 새 콘텐츠와 리소스 식별
- 업데이트되거나 개선된 섹션 파악
- 최신 자료를 바탕으로 학습 경로 계획
- 향후 개선을 위한 피드백과 제안 제공

## 버전 기록

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 확장 1.0 정식 출시 및 일반 공급 시작

해당 `microsoft.foundry` 1.0 번들은 **정식 출시되어 일반 공급 중입니다**, 발표한 바와 같이 [2026년 11월 5일](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). 이제 과정에서는 예정된 릴리스가 아닌 정식 GA 워크플로를 안내합니다. AZD 시작하기 **1.37.0 이상** 및 `azd ext install microsoft.foundry`.

#### 이번 과정 업데이트에서 제공되는 내용
- 영문 안내에서는 GA 번들을 기본 설치 경로로 사용하며, 독립적으로 버전이 관리되는 7개의 핵심 확장을 설명합니다.
- 다음 [호스팅 에이전트 안내](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 에서는 업스트림 Python Agent Framework Responses API 샘플, 최신 uv, Python 3.13 이상, 새/기존 프로젝트 선택, 모델 재사용 및 검토를 다룹니다. `azure.yaml`.
- 로컬에서 클라우드로 이어지는 워크플로에서는 Agent Inspector 테스트, Azure 기반 모델 호출 비용, 원격 코드 빌드, 배포된 앱 호출, 클라우드 추적, 배포 미리 보기, 로그 및 진단을 다룹니다.
- 별도의 평가 안내에서는 데이터 세트 생성 및 검토,/루브릭, 명명된 평가 구성, 자산 등록 및 결과 검사를 다룹니다. 이전 평가/최적화 안내는 현재 릴리스 기준이 아니라 마이그레이션 기록으로 남아 있습니다.
- Foundry CI/CD 안내에는 러너 확장 설치, 인증된 배포, 평가 자산/액세스 및 명시적 품질 게이트가 포함됩니다.
- 정리 안내에서는 새로 만든 Foundry 프로젝트와 재사용한 Foundry 프로젝트를 구분합니다. 워크숍은 샘플별 테스트를 대체하지 않고 별도의 GA 실습으로 연결됩니다.
- 과정 탐색, 학습 목표, 설정 사전 요구 사항, 치트 시트, FAQ 및 학습 가이드는 GA 워크플로에 맞춰 업데이트되었습니다. 생성된 번역은 수동으로 편집하지 않았습니다.

#### 검토 범위
- GA 발표, 연결된 Microsoft Learn 안내 및 업스트림 샘플 구성을 바탕으로 했습니다. 실제 Azure 프로비저닝, 배포, 모델 호출 또는 평가는 수행하지 않았습니다.
- 번들 GA가 모든 선택적 기능, 독립 확장 또는 SDK의 GA를 의미하거나 예제가 프로덕션용으로 인증되었음을 뜻하지는 않습니다.

### [v3.24.0]- 2026-11-04

#### 수정 사항
- 영문 과정 탐색, 이동된 페이지 경로, 누락된 앵커 및 오래된 외부 참조를 수정했습니다. 여기에는 프로덕션 AI 가이드로 연결되는 Chapter 2 링크도 포함됩니다.
- 게시된 AZD 1.37.2, agents 1.0.0-beta.23 및 evaluations 1.0.0-beta.2를 기준으로 최신 안내를 검토했습니다. 별도의 `azd ai eval` 워크플로 및 최적화 구성 마이그레이션을 문서화했습니다.
- 지원되지 않는 CLI 플래그, 인증 경계, 평문 환경 변수의/비밀 정보 안내, 인프라 업데이트, 모델 구성 및 복구 시 데이터가 삭제되는 예제를 수정했습니다.
- 실제 훅, 구성 입력, 평가 테스트, 레드팀 진입점 및 관찰 가능성을 포함하도록 현재 AI Agents 샘플에 맞춰 워크숍을 새로 정비했습니다.
- 예제 구현에 대한 설명을 바로잡고 관련 애플리케이션/인프라/구성 문제를 수정했습니다. Retail 아키텍처 자료는 완전히 작동하는 애플리케이션과 명확히 구분됩니다.
- CodeQL 언어 매트릭스를 복원하고, dev container에 지원되는 Node.js 24를 선택했으며, 설정 유효성 검사기에서 버전 명령 실패를 보고하도록 했습니다.

#### 추가 사항
- 영어 전용 오프라인 링크/앵커 검사기, 회귀 테스트 및 엄격 모드로 워크숍도 빌드하는 문서 워크플로를 추가했습니다. 생성된 번역과 번역된 이미지는 제외됩니다.

#### 유효성 검사 범위
- 소스, 구문, 구성, 로컬 동작 및 네트워크 링크 검사는 실제 Azure 배포 가능성, 할당량, RBAC, 지역별 모델 사용 가능성, 청구, 보안 규정 준수 또는 프로덕션 준비 상태를 입증하지 않습니다.
- 아래의 이전 항목은 기록용이며 현재 명령이나 릴리스 안내가 아닙니다.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 업데이트: 버전 최신성 갱신
**이번 버전에서는 다음을 기준으로 과정을 다시 검증하고 `azd` `1.27.1` (2026년 7월 최신 안정 릴리스) 및 현재 미리 보기 AI 에이전트 확장을 확인하여 `azure.ai.agents` `1.0.0-beta.5`1.26.0, 1.27.0 및 1.27.1 릴리스 이후 모든 "validated against" 배너를 최신 상태로 업데이트했습니다..**

#### 변경 사항
- **✅ 검증 기준 업데이트** 기준 `azd 1.25.6` (2026년 6월) 에서 `azd 1.27.1` (2026년 7월) 로 루트 README, 모든 챕터 README, Chapter 1 dev container 강의 (고정 버전 예제 포함), Chapter 4 사용자 지정 템플릿 강의, Chapter 5 다중 에이전트 강의 및 워크숍 문서 전반을 업데이트했습니다.
- **🤖 Chapter 2 기준 갱신** 기준 `azd 1.23.12` (2026년 3월) 에서 `azd 1.27.1` 로 업데이트했으며 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, 그리고 `microsoft-foundry-integration.md`검증 참고 날짜를 2026-07-13으로 업데이트했습니다.
- **🧩 AI 에이전트 확장 업데이트** 에서 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 최신 `1.0.0-beta.5` 릴리스로 Chapter 2 README 및 `agents.md`
- **🧪 워크숍 검증 예제** (`azd version` 출력) 을 업데이트하여 `1.27.1`

#### 관련 azd 릴리스 참고 사항 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption의 Azure Functions에 대한 Go 지원, `azd config sub-filter` 테넌트별 구독 필터 및 자체 포함 확장 번들 (`azd x pack --bundle`)과 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry 프로젝트 모델링,/에서 직접 에이전트 사용 `azure.yaml` (Bicep 없이/Terraform 없이 초기화), App Service의 컨테이너 배포 지원 (`host: appservice` + `language: docker`), 직접 `-s/--source` 명령 `azd extension` 및 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 플래그, `azd extension install`카탈로그에서 사용 중단된 모델 제외/기본 할당량 안내 및 여러 버그 수정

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

#### 초급자 가이드의 공백 보완 #2: 템플릿 제작, Dev Containers, Pulumi, Azure DevOps, 서비스 주체 등
**이번 버전에서는 azd-coverage 분석에서 확인된 나머지 중급 수준의 공백을 보완합니다. 직접 템플릿을 제작하고 게시하는 방법, 재현 가능한 dev container/Codespaces 환경, Pulumi 인프라 공급자, Azure DevOps CI/CD 안내, 서비스 주체 인증, 호스트 선택 안내, (AKS/Spring Apps), `azd restore`/`azd package` 설명, 훅 오류 처리 및 팀/공유 환경 모범 사례.**

#### 추가 사항
- **🧱 새 Chapter 4 강의** `docs/chapter-04-infrastructure/custom-templates.md` — 자체 azd 템플릿 제작: 필수 구조 (`azure.yaml`, `infra/`, `src/`), `metadata.template` 필드, 다음을 사용한 인프라 매개 변수화 `uniqueString()` 리소스 토큰 및 `azd-env-name` 태그, 로컬 테스트 `azd init --template <local-path>`, GitHub에 게시 및 Awesome AZD 갤러리에 제출
- **📦 새 Chapter 1 강의** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers 및 GitHub Codespaces를 사용한 재현 가능한 azd 환경: 최소 `.devcontainer/devcontainer.json` 공식 `ghcr.io/azure/azure-dev/azd` 기능, 언어별 기능, `docker-in-docker` 컨테이너 호스트용 `azd auth login --use-device-code` 원격 로그인용
- **🧩 Pulumi와 azd** 의 섹션 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi 폴더 레이아웃, azd 환경에 매핑된 스택, 필수 출력/태그 지정 및 동일한 `azd up` / `azd down` 워크플로
- **🎯 호스트 선택 안내** 섹션의 `docs/chapter-04-infrastructure/provisioning.md` — 초보자가 이해하기 쉬운 비교 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`및 `springapp`, AKS 또는 Azure Spring Apps를 선택할 시기에 대한 안내
- **🛠️ Azure DevOps CI/CD 안내** 의 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, 워크로드 ID 페더레이션을 사용한 서비스 연결 (OIDC), 생성된 `azure-dev.yml`및 변수 그룹 설정
- **🔑 서비스 주체 (패턴 4)** 에 추가 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, 비대화형 `azd auth login` 클라이언트 암호와 페더레이션 방식 비교/OIDC 자격 증명, 사용 시기 및 안전한 자격 증명 저장 방법
- **🪝 훅 오류 처리** 하위 섹션을 `docs/chapter-04-infrastructure/deployment-guide.md` 에 추가했습니다. 종료 코드 및 `set -e`, `continueOnError`, 다음을 사용한 격리된 훅 테스트 `azd hooks run`, OS별 셸 및 `--debug`
- **👥 팀 / 공유 환경** 섹션 `docs/chapter-03-configuration/configuration.md` 에 추가했습니다. 다음을 설명합니다. `.azure/`의 항목, gitignore 대상, 개발자별 환경, `azd env list`/`select`및 CI에서 환경 값 제공/CD
- **🧰 `azd restore` 및 확장된 `azd package`** 설명을 `resources/cheat-sheet.md` 에 추가했습니다. 배포하지 않고 종속성을 복원하고 배포 가능한 아티팩트를 빌드하는 방법을 다룹니다.

#### 변경 사항
- **🧭 Chapter 4 강의 표** 새 "자체 템플릿 제작" 강의를 포함하도록 업데이트했습니다. (강의 3)
- **🧭 Chapter 1 강의 표** 새 "Dev Containers 및 Codespaces" 강의를 포함하도록 업데이트했습니다. (강의 5); 탐색 바닥글을 연결했습니다. `bring-your-own-app.md` 및 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 초급자 가이드의 공백 보완: 실습형 다중 에이전트 강의, "자체 앱 가져오기", Terraform 및 CI/CD 안내
**이번 버전에서는 두 개의 새 실습 강의를 추가하여 초보자용 완전한 가이드의 가장 큰 공백을 보완합니다. (배포 가능한 다중 에이전트 안내와 기존 앱에 azd 추가), 초보자용 훅 소개, Terraform과 azd 섹션, 단계별 GitHub Actions 파이프라인 안내, 새로운 미리 보기 확장 설명 및 명시적인 배포 확인 체크리스트도 추가했습니다..**

#### 추가 사항
- **🤝 새 Chapter 5 강의** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 완전한 실습형 배포 가능 2개 에이전트 안내 (오케스트레이터 + 전문가 에이전트) 실제 템플릿 사용 (`contoso-creative-writer`), 다중 에이전트를 사용하는 시기, `azd up` 워크플로, 배포된 리소스 이해, 에이전트 간 추적, 사용자 지정 및 정리를 다룹니다.
- **📦 새 Chapter 1 강의** `docs/chapter-01-foundation/bring-your-own-app.md` — 다음을 사용하여 기존 프로젝트에 azd를 추가하는 방법 `azd init` ("현재 디렉터리의 코드 사용"), 다음 이해 `azure.yaml` 및 `infra/`, `azd infra generate`, 호스트 감지 및 다음을 사용한 배포 `azd up`
- **🌐 Terraform과 azd** 섹션을 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 구성, `.tf` 폴더 레이아웃, 필수 `AZURE_*` 출력 및 `azd-env-name` 태그 지정, 그리고 동일한 `azd up` / `azd down` 워크플로 (Terraform 지원을 언급했지만 Bicep만 보여 주던 공백을 해소합니다.)
- **⚙️ GitHub Actions 단계별 안내** 에 있는 `docs/chapter-08-production/production-ai-practices.md` — GitHub 저장소에서 자동 배포까지: `azd pipeline config`, OIDC 페더레이션 자격 증명 (저장된 비밀 값 없이)생성된 `azure-dev.yml`, 비밀 값과 변수에 대한 안내
- **🪝 훅이 처음이신가요? 입문 소개** 에 있는 `docs/chapter-04-infrastructure/deployment-guide.md` — 훅이란 무엇인지, 훅 단계 표, 첫 번째 최소 훅, 수동으로 훅을 실행하는 방법 `azd hooks run`
- **✅ "배포 확인** 의 5단계에 추가된 `docs/chapter-01-foundation/first-project.md` — 스모크 테스트, 상태 엔드포인트 확인, 명확한 성공 기준
- **🧩 새 미리 보기 확장에 대한 설명** `azure.ai.skills` 및 `azure.ai.connections` (확장이 무엇이며 언제 사용하면 좋은지) 에 추가 `docs/chapter-08-production/production-ai-practices.md`

#### 변경 사항
- **🧭 5장 강의 표** 수정: `multi-agent-basics.md` 이제 1강입니다 (완전한 실습형 강의는 이것뿐입니다), 2강은 6장에 있으며 Retail 시나리오는 한 번의 명령으로 실행하는 템플릿이 아니라 아키텍처 청사진임을 명확히 표기했습니다
- **🧭 1장 강의 표** 이제 새로운 "자체 앱 가져오기" 강의가 포함됩니다 (4강)
- **🔗 탐색 푸터** 업데이트: `first-project.md` 이제 다음 항목으로 연결됩니다 `bring-your-own-app.md`

#### 수정 사항
- **🧱 Terraform이 있다고만 언급하고 실제 내용은 없던 공백을 해소했습니다** — 이전 강의에서는 Terraform 지원을 언급했지만 이를 보여 주지 않았습니다
- **🔀 5장의 오해를 부르는 상호 참조를 수정했습니다** 실제로는 아키텍처 청사진만 있는데도 완전한 다중 에이전트 구현이 있는 것처럼 암시하던 부분입니다

#### 수정된 파일
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(신규)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(신규)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 업데이트, 전체 에이전트 수명 주기 명령 및 Aspire 리브랜딩
**이번 버전에서는 강의 내용을 다음 기준으로 다시 검증하고 `azd` `1.25.6` (2026년 6월) 의 `azure.ai.agents` `0.1.40-preview` 확장을 반영했으며, AI 안내를 "에이전트 뼈대 만들기"에서 전체 에이전트 수명 주기로 확장했습니다 (테스트 → 평가 → 최적화 → 검사 → 삭제), 새로 나온 `azure.ai.skills` 및 `azure.ai.connections` 미리 보기 확장을 소개하고, 제품명이 ".NET Aspire"에서 "Aspire"로 바뀐 점을 안내합니다..**

#### 추가
- **🔁 전체 에이전트 수명 주기 안내** 초보자와 AI 엔지니어를 위해 문서 전반에 다음 내용을 추가했습니다:
  - `docs/chapter-01-foundation/azd-basics.md` — 수명 주기 표 (뼈대 만들기 → 테스트 → 측정 → 개선 → 검사 → 정리) 확장 및 AI 명령 섹션에 추가
  - `docs/chapter-08-production/production-ai-practices.md` — 에이전트 수명 주기 관리 섹션 신설. 여기서는 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`및 `delete --force`
  - `resources/cheat-sheet.md` — 다음을 포함하도록 AI 에이전트 명령 확장 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`및 `delete --force`
- **🧩 새 미리 보기 확장** 문서화: `azure.ai.skills` (재사용 가능한 에이전트 기술) 및 `azure.ai.connections` (Foundry 연결) 을 확장 표와 요약 안내에 추가했습니다
- **⏱️ 응답 시간 안내** — `azd ai agent invoke` 예시에 총 지연 시간과 첫 바이트까지 걸린 시간이 출력됨을 명시했습니다
- **📌 버전 배너** 루트 README에 추가하여 학습자가 다음을 확인할 수 있도록 했습니다 `azd version` 및 `azd upgrade`

#### 변경 사항
- **✅ 검증 기준을 업데이트했습니다** 에서 `azd 1.23.12` (2026년 3월) 로 `azd 1.25.6` (2026년 6월) 모든 장별 README와 워크숍 문서에 반영했습니다
- **🤖 2장의 확장 관련 설명** 다음에서 업데이트했습니다 `azure.ai.agents` `0.1.18-preview` 다음으로 `0.1.40-preview`
- **🧪 워크숍 검증 예시** (`azd version` 출력) 다음 내용으로 업데이트했습니다 `1.25.6`
- **🧭 README의 "오늘의 azd 새 소식"** 에이전트 수명 주기 전체 과정, 새로운 AI 확장 및 최근의 사용성 개선 사항을 강조하도록 새로 고쳤습니다 (`azd init` 멱등성, `azd auth login` 오래된 토큰 제거, `azd tool` 최초 실행 프롬프트)
- **📖 2장의 agents.md (옵션 4)** 이제 배포 후 수명 주기 명령을 안내하며, 다음에서 끝나지 않습니다 `azd up`

#### 수정 사항
- **🏷️ 제품명** — Aspire 리브랜딩 안내를 추가했습니다 (이제 ".NET Aspire"는 "Aspire"로 표기합니다); azd의 Aspire 지원에는 변경이 없습니다
- **🔎 실시간 릴리스 검증** Azure Developer CLI 릴리스 피드에서 확인했습니다: 안정화 CLI `1.25.6` (2026-06-12) 및 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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
**이번 버전에서는 AZD 1.23 검증 작업에 이어 초보자를 중심으로 문서를 정비했습니다. AZD 우선 인증 안내를 명확히 하고, 로컬 설정 검증 스크립트를 추가하고, 주요 명령을 실제 AZD CLI로 확인했으며, 변경 기록을 제외한 영문 원본의 오래된 명령 참조를 모두 제거했습니다.**

#### 추가
- **🧪 초보자용 설정 검증 스크립트** 다음 항목 포함: `validate-setup.ps1` 및 `validate-setup.sh` 학습자는 1장을 시작하기 전에 필요한 도구가 있는지 확인할 수 있습니다
- **✅ 사전 설정 검증 단계** 루트 README와 1장 README에 추가하여 필수 구성 요소 누락을 미리 확인할 수 있습니다 `azd up`

#### 변경 사항
- **🔐 초보자를 위한 인증 안내** 이제 일관되게 다음을 `azd auth login` AZD 워크플로의 기본 경로로 안내하며, `az login` Azure CLI 명령을 직접 사용하는 경우가 아니면 선택 사항이라고 명시합니다
- **📚 1장 온보딩 흐름** 이제 설치, 인증, 첫 배포를 진행하기 전에 로컬 설정을 검증하도록 안내합니다
- **🛠️ 검증 도구 메시지** 이제 AZD만 사용하는 초보자 경로에서 필수 차단 요건과 선택적 Azure CLI 경고를 명확히 구분합니다
- **📖 구성, 문제 해결 및 예제 문서** 이전에는 별도의 설명 없이 함께 안내되던 필수 AZD 인증과 선택적 Azure CLI 로그인을 이제 구분합니다

#### 수정 사항
- **📋 영문 원본에 남아 있던 명령 참조** 요약 안내의 항목을 포함해 최신 AZD 형식으로 업데이트했습니다: `azd config show` 및 `azd monitor --overview` Azure Portal 개요 안내가 필요한 부분
- **🧭 1장의 초보자 대상 설명** 모든 템플릿과 Azure 리소스에서 오류가 전혀 발생하지 않거나 롤백이 보장된다는 과장된 약속을 피하도록 완화했습니다
- **🔎 실시간 CLI 검증** 현재 다음 항목을 지원하는지 확인했습니다 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`및 `azd down --force --purge`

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
**이번 버전에서는 문서를 다음 기준으로 검증하고 `azd` `1.23.12`오래된 AZD 명령 예제를 업데이트했으며, AI 모델 안내를 현재 기본값에 맞게 새로 고쳤습니다. 또한 워크숍 안내를 GitHub Codespaces뿐 아니라 개발 컨테이너와 로컬 복제본도 지원하도록 확장했습니다.**

#### 추가
- **✅ 핵심 장과 워크숍 문서에 검증 정보** 를 추가하여 최신 또는 이전 CLI 빌드를 사용하는 학습자가 테스트된 AZD 기준을 명확히 알 수 있도록 했습니다
- **⏱️ 배포 시간 초과 안내** 을 사용하는 장시간 실행 AI 앱 배포에 대한 `azd deploy --timeout 1800`
- **🔎 확장 검사 단계** 다음과 함께 `azd extension show azure.ai.agents` AI 워크플로 문서에 추가
- **🌐 더 폭넓은 워크숍 환경 안내** MkDocs를 사용한 GitHub Codespaces, 개발 컨테이너 및 로컬 복제본 지원 내용

#### 변경 사항
- **📚 장 소개 README** 이제 일관되게 다음 기준으로 검증했다고 안내합니다 `azd 1.23.12` 기초, 구성, 인프라, 다중 에이전트, 배포 전, 문제 해결 및 프로덕션 섹션 전반에 적용했습니다
- **🛠️ AZD 명령 참조** 문서 전반에서 최신 형식으로 업데이트했습니다:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 또는 `azd env get-value(s)` 상황에 따라
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights 개요가 필요한 곳
- **🧪 프로비저닝 미리 보기 예제** 및 `azd provision --preview` 등 현재 지원되는 사용 방식에 맞춰 간소화했습니다 `azd provision --preview -e production`
- **🧭 워크숍 흐름** Codespaces 전용 실행을 전제하지 않고 Codespaces, 개발 컨테이너 또는 로컬 복제본에서 실습을 완료할 수 있도록 업데이트했습니다
- **🔐 인증 안내** 이제 다음을 우선 안내합니다 `azd auth login` AZD 워크플로에 사용하며, `az login` Azure CLI 명령을 직접 사용하는 경우에는 선택 사항으로 안내합니다

#### 수정 사항
- **🪟 Windows 설치 명령** 최신 기준으로 통일했습니다 `winget` 설치 안내에서 패키지 대소문자 표기
- **🐧 Linux 설치 안내** 지원되지 않는 배포판별 `azd` 패키지 관리자 안내를 제거하고 적절한 경우 릴리스 파일을 안내하도록 수정했습니다
- **📦 AI 모델 예제** 다음과 같은 오래된 기본값에서 업데이트했습니다 `gpt-35-turbo` 및 `text-embedding-ada-002` 다음과 같은 최신 예제로 `gpt-4.1-mini`, `gpt-4.1`및 `text-embedding-3-large`
- **📋 배포 및 진단 코드 조각** 로그, 스크립트 및 문제 해결 단계에서 최신 환경 및 상태 명령을 사용하도록 수정했습니다
- **⚙️ GitHub Actions 안내** 다음에서 업데이트했습니다 `Azure/setup-azd@v1.0.0` 다음으로 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 동의 안내** 다음에서 업데이트했습니다 `azd mcp consent` 다음으로 `azd copilot consent list`

#### 개선 사항
- **🧠 AI 장 안내** 이제 미리 보기 상태에 따라 달라질 수 있는 동작을 더 명확히 설명합니다 `azd ai` 동작, 테넌트별 로그인, 최신 확장 사용법 및 업데이트된 모델 배포 권장 사항
- **🧪 워크숍 안내** 실습을 위해 더 현실적인 버전 예시와 명확한 환경 설정 설명을 사용합니다
- **📈 프로덕션 및 문제 해결 문서** 이제 현재 모니터링, 대체 모델 및 비용 계층 예시와 더욱 일치합니다

#### 수정된 파일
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
**이번 버전에서는 `azd ai`, `azd extension`및 `azd mcp` 모든 AI 관련 챕터의 명령어 범위를 확장하고, agents.md의 끊어진 링크와 더 이상 사용되지 않는 코드를 수정하고, 치트 시트를 업데이트하고, 검증된 설명과 새로운 Azure AI AZD 템플릿으로 Example Templates 섹션을 전면 개편했습니다.**

#### 추가됨
- **🤖 AZD AI CLI 지원** 7개 파일 전반에 (이전에는 Chapter 8에만 있었음):
  - `docs/chapter-01-foundation/azd-basics.md` — 다음을 소개하는 새로운 "확장 및 AI 명령어" 섹션 `azd extension`, `azd ai agent init`및 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 옵션 4: `azd ai agent init` 비교 표 포함 (템플릿 접근 방식과 매니페스트 접근 방식)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry용 AZD 확장" 및 "에이전트 우선 배포" 하위 섹션
  - `docs/chapter-05-multi-agent/README.md` — 빠른 시작에서 템플릿 기반 및 매니페스트 기반 배포 경로 모두 표시
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 배포 섹션에 이제 다음 옵션 포함 `azd ai agent init` 옵션
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "진단을 위한 AZD AI 확장 명령어" 하위 섹션
  - `resources/cheat-sheet.md` — 다음을 포함하는 새로운 "AI 및 확장 명령어" 섹션 `azd extension`, `azd ai agent init`, `azd mcp`및 `azd infra generate`
- **📦 새로운 AZD AI 예제 템플릿** 위치: `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel 및 음성 채팅을 지원하는 .NET RAG 채팅
  - **azure-search-openai-demo-java** — ACA를 사용하는 Langchain4J 기반 Java RAG 채팅, 다음 배포 옵션 지원/AKS
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding 및 Prompty를 사용하는 다중 에이전트 창작 앱
  - **serverless-chat-langchainjs** — Azure Functions + LangChain.js + Cosmos DB를 사용하는 서버리스 RAG, Ollama 로컬 개발 지원
  - **chat-with-your-data-solution-accelerator** — 관리자 포털, Teams 통합 및 PostgreSQL을 갖춘 엔터프라이즈 RAG 가속기/Cosmos DB 옵션
  - **azure-ai-travel-agents** — .NET, Python, Java 및 TypeScript 서버를 사용하는 다중 에이전트 MCP 오케스트레이션 참조 앱
  - **azd-ai-starter** — 최소 구성의 Azure AI 인프라 Bicep 스타터 템플릿
  - **🔗 Awesome AZD AI 갤러리 링크** — 다음을 참조 [awesome-azd AI 갤러리](https://azure.github.io/awesome-azd/?tags=ai) (80개 이상의 템플릿)

#### 수정됨
- **🔗 agents.md 탐색**: 이전/다음 링크가 이제 Chapter 2 README의 강의 순서와 일치 (Microsoft Foundry 통합 → 에이전트 → AI 모델 배포)
- **🔗 agents.md의 끊어진 링크**: `production-ai-practices.md` 다음과 같이 수정 `../chapter-08-production/production-ai-practices.md` (3곳)
- **📦 agents.md의 더 이상 사용되지 않는 코드**: 다음을 다음으로 교체 `opencensus` 와 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md의 잘못된 API**: 다음을 `max_tokens` 에서 `create_agent()` 로 `create_run()` 로 이동 `max_completion_tokens`
- **🔢 agents.md 토큰 계산**: 대략적인 `len//4` 추정치를 다음으로 교체 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 서비스를 "Cognitive Search + App Service"에서 "Azure AI Search + Azure Container Apps"로 수정 (기본 호스트가 2024년 10월에 변경됨)
- **contoso-chat**: 리포지토리의 실제 제목과 기술 스택에 맞게 Azure AI Foundry + Prompty를 참조하도록 설명 업데이트

#### 제거됨
- **ai-document-processing**: 기능하지 않는 템플릿 참조 제거 (리포지토리를 AZD 템플릿으로 공개적으로 이용할 수 없음)

#### 개선됨
- **📝 agents.md 연습 문제**: 연습 문제 1에 예상 출력과 `azd monitor` 단계 표시; 연습 문제 2에 전체 `FunctionTool` 등록 코드 포함; 연습 문제 3의 모호한 안내를 구체적인 `prepdocs.py` 명령어로 대체
- **📚 agents.md 리소스**: 문서 링크를 최신 Azure AI Agent Service 문서 및 빠른 시작으로 업데이트
- **📋 agents.md 다음 단계 표**: 전체 챕터 내용을 다루는 AI Workshop Lab 링크 추가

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

#### 과정 탐색 기능 개선
**이번 버전에서는 개선된 표 형식으로 README.md 챕터 탐색 기능을 개선했습니다.**

#### 변경됨
- **과정 맵 표**: 직접 연결되는 강의 링크, 예상 소요 시간 및 난이도 등급을 추가해 개선
- **폴더 정리**: 중복된 기존 폴더 제거 (배포/, 시작하기/, 배포 전/, 문제 해결/)
- **링크 검증**: 과정 맵 표의 내부 링크 21개 이상을 모두 확인

### [v3.16.0] - 2026-02-05

#### 제품 이름 업데이트
**이번 버전에서는 제품 참조를 현재 Microsoft 브랜드에 맞게 업데이트했습니다.**

#### 변경됨
- **Microsoft Foundry → Microsoft Foundry**: 번역 파일이 아닌 모든 파일의 참조 업데이트
- **Azure AI Agent Service → Foundry Agents**: 현재 브랜드에 맞게 서비스 이름 업데이트

#### 업데이트된 파일
- `README.md` - 메인 과정 랜딩 페이지
- `changelog.md` - 버전 기록
- `course-outline.md` - 과정 구조
- `docs/chapter-02-ai-development/agents.md` - AI 에이전트 가이드
- `examples/README.md` - 예제 문서
- `workshop/README.md` - 워크숍 랜딩 페이지
- `workshop/docs/index.md` - 워크숍 색인
- `workshop/docs/instructions/*.md` - 모든 워크숍 지침 파일

---

### [v3.15.0] - 2026-02-05

#### 주요 리포지토리 구조 개편: 챕터 기반 폴더 이름
**이번 버전에서는 탐색을 더 명확하게 하기 위해 문서를 전용 챕터 폴더로 재구성했습니다.**

#### 폴더 이름 변경
기존 폴더를 챕터 번호가 포함된 폴더로 대체했습니다:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 새로 추가됨: `docs/chapter-05-multi-agent/`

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

#### 추가됨
- **📚 챕터 README 파일**: 각 챕터 폴더에 README.md 생성. 다음 내용 포함:
  - 학습 목표 및 소요 시간
  - 설명이 포함된 강의 표
  - 빠른 시작 명령어
  - 다른 챕터로 이동하는 링크

#### 변경됨
- **🔗 모든 내부 링크 업데이트**: 모든 문서 파일에서 78개 이상의 경로 업데이트
- **🗺️ 메인 README.md**: 새로운 챕터 구조로 과정 맵 업데이트
- **📝 examples/README.md**: 챕터 폴더를 가리키도록 상호 참조 업데이트

#### 제거됨
- 기존 폴더 구조 (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 리포지토리 구조 개편: 챕터 탐색
**이번 버전에서는 챕터 탐색 README 파일을 추가했습니다 (v3.15.0에서 대체됨).**

---

### [v3.13.0] - 2026-02-05

#### 새로운 AI 에이전트 가이드
**이번 버전에서는 Azure Developer CLI로 AI 에이전트를 배포하는 종합 가이드를 추가했습니다.**

#### 추가됨
- **🤖 docs/microsoft-foundry/agents.md**: 다음 내용을 다루는 종합 가이드:
  - AI 에이전트란 무엇이며 챗봇과 어떻게 다른지
  - 빠른 시작용 에이전트 템플릿 3개 (Foundry Agents, Prompty, RAG)
  - 에이전트 아키텍처 패턴 (단일 에이전트, RAG, 다중 에이전트)
  - 도구 구성 및 사용자 지정
  - 모니터링 및 메트릭 추적
  - 비용 고려 사항 및 최적화
  - 일반적인 문제 해결 시나리오
  - 성공 기준이 포함된 실습 3개

#### 콘텐츠 구조
- <strong>소개</strong>: 초보자를 위한 에이전트 개념
- **빠른 시작**: 다음을 사용한 에이전트 배포 `azd init --template get-started-with-ai-agents`
- **아키텍처 패턴**: 에이전트 패턴의 시각적 다이어그램
- <strong>구성</strong>: 도구 설정 및 환경 변수
- <strong>모니터링</strong>: Application Insights 통합
- **연습 문제**: 단계별 실습 학습 (각 20~45분)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 환경 업데이트
**이번 버전에서는 AZD 학습 환경에 최신 도구와 더 나은 기본값을 적용하도록 개발 컨테이너 구성을 업데이트했습니다.**

#### 변경됨
- **🐳 기본 이미지**: 다음에서 업데이트됨 `python:3.12-bullseye` 다음으로 `python:3.12-bookworm` (최신 Debian 안정 버전)
- **📛 컨테이너 이름**: 명확성을 위해 "Python 3"에서 "AZD for Beginners"로 이름 변경

#### 추가됨
- **🔧 새로운 Dev Container 기능**:
  - `azure-cli` Bicep 지원이 활성화된 상태로
  - `node:20` (AZD 템플릿용 LTS 버전)
  - `github-cli` 템플릿 관리용
  - `docker-in-docker` 컨테이너 앱 배포용

- **🔌 포트 전달**: 일반적인 개발 작업을 위한 사전 구성 포트:
  - 8000 (MkDocs 미리 보기)
  - 3000 (웹 앱)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 새로운 VS Code 확장**:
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

- **📦 업데이트된 requirements-dev.txt**:
  - MkDocs minify 플러그인 추가
  - 코드 품질을 위해 pre-commit 추가
  - Azure SDK 패키지 추가 (azure-identity, azure-mgmt-resource)

#### 수정됨
- **생성 후 명령**: 이제 컨테이너 시작 시 AZD 및 Azure CLI 설치 여부를 확인

---

### [v3.11.0] - 2026-02-05

#### 초보자 친화적인 README 전면 개편
**이번 버전에서는 초보자가 더 쉽게 이해할 수 있도록 README.md를 대폭 개선하고 AI 개발자를 위한 필수 리소스를 추가했습니다.**

#### 추가됨
- **🆚 Azure CLI와 AZD 비교**: 각 도구를 언제 사용할지 실용적인 예시와 함께 명확하게 설명
- **🌟 Awesome AZD 링크**: 커뮤니티 템플릿 갤러리 및 기여 리소스로 바로 연결되는 링크:
  - [Awesome AZD 갤러리](https://azure.github.io/awesome-azd/) - 바로 배포할 수 있는 템플릿 200개 이상
  - [템플릿 제출](https://github.com/Azure/awesome-azd/issues) - 커뮤니티 기여
- **🎯 빠른 시작 가이드**: 3단계로 간소화된 시작 안내 (설치 → 로그인 → 배포)
- **📊 경험 기반 탐색 표**: 개발자 경험에 따라 어디서 시작할지 명확하게 안내

#### 변경됨
- **README 구조**: 점진적으로 정보를 제공하도록 재구성 - 핵심 정보를 먼저 배치
- **소개 섹션**: 초보자를 위해 "The Magic of `azd up`"를 설명하도록 다시 작성
- **중복 콘텐츠 제거**: 중복된 문제 해결 섹션 제거
- **문제 해결 명령**: 수정 `azd logs` 유효한 명령어를 사용하도록 참조 수정 `azd monitor --logs`

#### 수정
- **🔐 인증 명령**: 추가 `azd auth login` 및 `azd auth logout` 을 cheat-sheet.md에 추가
- **잘못된 명령 참조**: README 문제 해결 섹션에서 나머지 `azd logs` 참조 제거

#### 참고
- <strong>범위</strong>: README.md와 resources/cheat-sheet.md에 변경 사항 적용
- **대상 독자**: AZD를 처음 사용하는 개발자를 위한 개선 사항

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 명령 정확도 업데이트
**이번 버전에서는 문서 전반에 걸쳐 존재하지 않는 AZD 명령을 수정하여 모든 코드 예제가 유효한 Azure Developer CLI 구문을 사용하도록 했습니다.**

#### 수정
- **🔧 존재하지 않는 AZD 명령 제거**: 잘못된 명령을 포괄적으로 점검하고 수정했습니다:
  - `azd logs` (존재하지 않음) → 다음으로 대체 `azd monitor --logs` 또는 Azure CLI 대안
  - `azd service` 하위 명령 (존재하지 않음) → 다음으로 대체 `azd show` 및 Azure CLI
  - `azd infra import/export/validate` (존재하지 않음) → 제거하거나 유효한 대안으로 대체
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 플래그 (존재하지 않음) → 제거
  - `azd provision --what-if/--rollback` 플래그 (존재하지 않음) → 다음을 사용하도록 업데이트 `--preview`
  - `azd config validate` (존재하지 않음) → 다음으로 대체 `azd config list`
  - `azd info`, `azd history`, `azd metrics` (존재하지 않음) → 제거

- **📚 명령 수정 사항이 반영된 파일**:
  - `resources/cheat-sheet.md`: 명령 참조를 대대적으로 개편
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
  - `docs/getting-started/installation.md`: 고정된 `1.5.0` 버전을 일반적인 버전 표기로 변경하고 `1.x.x` 릴리스 링크 추가

#### 변경 사항
- **롤백 전략**: Git 기반 롤백을 사용하도록 문서 업데이트 (AZD에는 기본 롤백 기능이 없음)
- **로그 보기**: 참조를 `azd logs` 로 대체 `azd monitor --logs`, `azd monitor --live`, Azure CLI 명령도 추가
- **성능 섹션**: 존재하지 않는 병렬/및 증분 배포 플래그를 제거하고 유효한 대안 제공

#### 기술 세부 정보
- **유효한 AZD 명령**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **유효한 azd monitor 플래그**: `--live`, `--logs`, `--overview`
- **제거된 기능**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 참고
- <strong>검증</strong>: Azure Developer CLI v1.23.x에서 명령을 검증했습니다

---

### [v3.9.0] - 2026-02-05

#### 워크숍 완료 및 문서 품질 업데이트
**이번 버전에서는 대화형 워크숍 모듈을 완성하고, 손상된 문서 링크를 모두 수정했으며, Microsoft AZD를 사용하는 AI 개발자를 위해 전반적인 콘텐츠 품질을 개선했습니다.**

#### 추가
- **📝 CONTRIBUTING.md**: 다음 내용을 담은 새로운 기여 지침 문서:
  - 문제 보고 및 변경 제안에 관한 명확한 안내
  - 새 콘텐츠를 위한 문서 작성 표준
  - 코드 예제 지침 및 커밋 메시지 규칙
  - 커뮤니티 참여 정보

#### 완료
- **🎯 워크숍 모듈 7 (마무리)**: 다음 내용을 포함하는 마무리 모듈을 완성했습니다:
  - 워크숍에서 달성한 내용을 종합적으로 요약
  - AZD, 템플릿 및 Microsoft Foundry 관련 핵심 개념 숙달 섹션
  - 학습 여정을 이어 가기 위한 권장 사항
  - 난이도별 워크숍 도전 과제
  - 커뮤니티 피드백 및 지원 링크

- **📚 워크숍 모듈 3 (구조 분석)**: 다음 내용을 반영해 학습 목표를 업데이트했습니다:
  - MCP 서버와 함께 GitHub Copilot을 활성화하는 안내
  - AZD 템플릿 폴더 구조 이해
  - 코드형 인프라 (Bicep) 구성 패턴
  - 실습 안내

- **🔧 워크숍 모듈 6 (리소스 삭제)**: 다음 내용을 포함해 완료했습니다:
  - 리소스 정리 및 비용 관리 목표
  - `azd down` 안전한 인프라 프로비저닝 해제에 사용
  - 소프트 삭제된 Cognitive Services 복구 안내
  - GitHub Copilot 및 Azure Portal을 활용한 추가 탐구 프롬프트

#### 수정
- **🔗 손상된 링크 수정**: 손상된 내부 문서 링크 15개 이상을 수정했습니다:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md 경로 수정
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md 및 production-ai-practices.md 경로 수정
  - `docs/getting-started/first-project.md`: 존재하지 않는 cicd-integration.md를 deployment-guide.md로 대체
  - `examples/retail-scenario.md`: FAQ 및 문제 해결 가이드 경로 수정
  - `examples/container-app/microservices/README.md`: 강의 홈 및 배포 가이드 경로 수정
  - `resources/faq.md` 및 `resources/glossary.md`: AI 장 참조 업데이트
  - `course-outline.md`: 강사 안내서 및 AI 워크숍 실습 참조 수정

- **📅 워크숍 상태 배너**: "공사 중"에서 2026년 2월 날짜가 표시된 진행 중 워크숍 상태로 업데이트

- **🔗 워크숍 탐색**: 존재하지 않는 lab-1-azd-basics 폴더를 가리키던 워크숍 README.md의 손상된 탐색 링크 수정

#### 변경
- **워크숍 프레젠테이션**: "공사 중" 경고를 제거했습니다. 이제 워크숍이 완료되어 바로 사용할 수 있습니다
- **탐색 일관성**: 모든 워크숍 모듈에 모듈 간 탐색 기능이 올바르게 적용되었는지 확인
- **학습 경로 참조**: 장 간 상호 참조가 올바른 microsoft-foundry 경로를 사용하도록 업데이트

#### 검증 완료
- ✅ 모든 영어 Markdown 파일의 내부 링크가 유효함
- ✅ 워크숍 모듈 0~7이 학습 목표와 함께 완성됨
- ✅ 장과 모듈 간 탐색이 올바르게 작동함
- ✅ Microsoft AZD를 사용하는 AI 개발자에게 적합한 콘텐츠
- ✅ 전체적으로 초보자에게 친숙한 언어와 구조 유지
- ✅ CONTRIBUTING.md에서 커뮤니티 기여자를 위한 명확한 지침 제공

#### 기술 구현
- **링크 검증**: 자동화된 PowerShell 스크립트로 모든 .md 내부 링크를 확인했습니다
- **콘텐츠 검토**: 워크숍의 완성도와 초보자 적합성을 수동으로 검토
- **탐색 시스템**: 장과 모듈에 일관된 탐색 패턴 적용

#### 참고
- <strong>범위</strong>: 영어 문서에만 변경 사항 적용
- <strong>번역</strong>: 이번 버전에서는 번역 폴더를 업데이트하지 않음 (자동 번역은 나중에 동기화될 예정)
- **워크숍 소요 시간**: 이제 완성된 워크숍은 3~4시간의 실습 학습을 제공합니다

---

### [v3.8.0] - 2025-11-19

#### 고급 문서: 모니터링, 보안 및 멀티 에이전트 패턴
**이번 버전에서는 Application Insights 통합, 인증 패턴 및 프로덕션 배포를 위한 멀티 에이전트 조정에 관한 종합적인 A등급 강의를 추가했습니다.**

#### 추가
- **📊 Application Insights 통합 강의**: 의 `docs/pre-deployment/application-insights.md`:
  - 자동 프로비저닝을 포함한 AZD 중심 배포
  - Application Insights 및 Log Analytics용 완전한 Bicep 템플릿
  - 사용자 지정 원격 분석 기능을 갖춘 동작 가능한 Python 애플리케이션 (1,200줄 이상)
  - AI/LLM 모니터링 패턴 (Microsoft Foundry Models 토큰/비용 추적)
  - Mermaid 다이어그램 6개 (아키텍처, 분산 추적, 원격 분석 흐름)
  - 실습 3개 (경고, 대시보드, AI 모니터링)
  - Kusto 쿼리 예제 및 비용 최적화 전략
  - 실시간 메트릭 스트리밍 및 실시간 디버깅
  - 프로덕션에 바로 적용 가능한 패턴을 40~50분 동안 학습

- **🔐 인증 및 보안 패턴 강의**: 의 `docs/getting-started/authsecurity.md`:
  - 인증 패턴 3가지 (연결 문자열, Key Vault, 관리 ID)
  - 보안 배포를 위한 완전한 Bicep 인프라 템플릿
  - Azure SDK 통합 기능을 갖춘 Node.js 애플리케이션 코드
  - 완성된 실습 3개 (관리 ID 활성화, 사용자 할당 ID, Key Vault 순환)
  - 보안 모범 사례 및 RBAC 구성
  - 문제 해결 가이드 및 비용 분석
  - 프로덕션에 바로 적용 가능한 비밀번호 없는 인증 패턴

- **🤖 멀티 에이전트 조정 패턴 강의**: 의 `docs/pre-deployment/coordination-patterns.md`:
  - 조정 패턴 5가지 (순차, 병렬, 계층형, 이벤트 기반, 합의)
  - 완전한 오케스트레이터 서비스 구현 (Python/Flask, 1,500줄 이상)
  - 전문화된 에이전트 구현 3개 (Research, Writer, Editor)
  - 메시지 큐잉을 위한 Service Bus 통합
  - 분산 시스템을 위한 Cosmos DB 상태 관리
  - 에이전트 상호 작용을 보여 주는 Mermaid 다이어그램 6개
  - 고급 실습 3개 (시간 초과 처리, 재시도 로직, 회로 차단기)
  - 비용 내역 ($240-565/월) 최적화 전략 포함
  - 모니터링을 위한 Application Insights 통합

#### 개선
- **배포 전 장**: 이제 종합적인 모니터링 및 조정 패턴 포함
- **시작하기 장**: 전문적인 인증 패턴으로 강화
- **프로덕션 준비**: 보안부터 관찰 가능성까지 완벽하게 다룸
- **강의 개요**: 3장과 6장의 새 강의를 참조하도록 업데이트

#### 변경
- **학습 진행 과정**: 강의 전반에서 보안과 모니터링의 통합 개선
- **문서 품질**: 일관된 A등급 표준 (95-97%) 새 강의 전반에 적용
- **프로덕션 패턴**: 엔터프라이즈 배포를 위한 완전한 엔드투엔드 범위

#### 개선
- **개발자 경험**: 개발에서 프로덕션 모니터링까지 명확한 경로 제공
- **보안 표준**: 인증 및 비밀 관리에 적용하는 전문적인 패턴
- **관찰 가능성**: AZD와 Application Insights의 완전한 통합
- **AI 워크로드**: Microsoft Foundry Models 및 멀티 에이전트 시스템을 위한 전문 모니터링

#### 검증 완료
- ✅ 모든 강의에 완전하고 작동하는 코드 포함 (코드 조각이 아님)
- ✅ 시각적 학습을 위한 Mermaid 다이어그램 (세 강의에 총 19개)
- ✅ 검증 단계가 포함된 실습 (총 9개)
- ✅ 를 통해 배포할 수 있는 프로덕션용 Bicep 템플릿 `azd up`
- ✅ 비용 분석 및 최적화 전략
- ✅ 문제 해결 가이드 및 모범 사례
- ✅ 검증 명령이 포함된 지식 점검

#### 문서 등급 결과
- **docs/pre-deployment/application-insights.md**: - 종합 모니터링 가이드
- **docs/getting-started/authsecurity.md**: - 전문적인 보안 패턴
- **docs/pre-deployment/coordination-patterns.md**: - 고급 멀티 에이전트 아키텍처
- **새 콘텐츠 전체**: - 일관되고 높은 품질 기준

#### 기술 구현
- **Application Insights**: Log Analytics + 사용자 지정 원격 분석 + 분산 추적
- <strong>인증</strong>: 관리 ID + Key Vault + RBAC 패턴
- **멀티 에이전트**: Service Bus + Cosmos DB + Container Apps + 오케스트레이션
- <strong>모니터링</strong>: 실시간 메트릭 + Kusto 쿼리 + 경고 + 대시보드
- **비용 관리**: 샘플링 전략, 보존 정책, 예산 제어

### [v3.7.0] - 2025-11-19

#### 문서 품질 개선 및 새로운 Microsoft Foundry Models 예제
**이번 버전에서는 리포지토리 전반의 문서 품질을 개선하고 gpt-4.1 채팅 인터페이스를 갖춘 완전한 Microsoft Foundry Models 배포 예제를 추가했습니다.**

#### 추가
- **🤖 Microsoft Foundry Models 채팅 예제**: 에서 작동하는 구현을 포함한 완전한 gpt-4.1 배포 `examples/azure-openai-chat/`:
  - 완전한 Microsoft Foundry Models 인프라 (gpt-4.1 모델 배포)
  - 대화 기록을 지원하는 Python 명령줄 채팅 인터페이스
  - API 키를 안전하게 저장하는 Key Vault 통합
  - 토큰 사용량 추적 및 비용 추산
  - 속도 제한 및 오류 처리
  - 35~45분 배포 가이드가 포함된 종합 README
  - 프로덕션에 바로 사용할 수 있는 파일 11개 (Bicep 템플릿, Python 앱, 구성)
- **📚 문서 실습**: 구성 가이드에 실습을 추가했습니다:
  - 실습 1: 다중 환경 구성 (15분)
  - 실습 2: 비밀 관리 연습 (10분)
  - 명확한 성공 기준 및 검증 단계
- **✅ 배포 검증**: 배포 가이드에 검증 섹션 추가:
  - 상태 확인 절차
  - 성공 기준 체크리스트
  - 모든 배포 명령의 예상 출력
  - 빠른 문제 해결 참고 자료

#### 개선
- **예제/README.md**: A등급 품질 기준에 맞게 업데이트 (93%):
  - 관련된 모든 섹션에 azure-openai-chat 추가
  - 로컬 예제 수를 3개에서 4개로 업데이트
  - AI 애플리케이션 예제 표에 추가
  - 중급 사용자용 빠른 시작에 통합
  - Microsoft Foundry 템플릿 섹션에 추가
  - 비교 매트릭스 및 기술 탐색 섹션 업데이트
- **문서 품질**: 문서 폴더 전체의 품질이 B+ (87%)에서 A- (92%)로 향상:
  - 주요 명령 예시에 예상 출력 추가
  - 구성 변경을 위한 확인 단계 포함
  - 실습을 통해 직접 해보는 학습 강화

#### 변경 사항
- **학습 단계**: 중급 학습자를 위한 AI 예제 통합 개선
- **문서 구조**: 명확한 결과를 제공하는 더욱 실행 가능한 실습
- **확인 프로세스**: 주요 워크플로에 명시적인 성공 기준 추가

#### 개선 사항
- **개발자 경험**: Microsoft Foundry Models 배포에 이제 35~45분 소요(복잡한 대안은 60~90분)
- **비용 투명성**: Microsoft Foundry Models 예제의 명확한 비용 추정치($50-200/월)
- **학습 경로**: AI 개발자가 azure-openai-chat을 통해 명확하게 시작할 수 있음
- **문서 표준**: 일관된 예상 출력 및 확인 단계

#### 검증 완료
- ✅ `azd up`를 사용한 Microsoft Foundry Models 예제의 전체 기능 확인
- ✅ 구현 파일 11개 모두 구문상 올바름
- ✅ README 지침이 실제 배포 경험과 일치
- ✅ 8곳 이상의 위치에서 문서 링크 업데이트
- ✅ 예제 색인에 로컬 예제 4개가 정확히 반영됨
- ✅ 표에 중복된 외부 링크 없음
- ✅ 모든 탐색 참조가 올바름

#### 기술 구현
- **Microsoft Foundry Models 아키텍처**: gpt-4.1 + Key Vault + Container Apps 패턴
- <strong>보안</strong>: 관리 ID 사용 준비 완료, Key Vault에 비밀 저장
- <strong>모니터링</strong>: Application Insights 통합
- **비용 관리**: 토큰 추적 및 사용 최적화
- <strong>배포</strong>: 전체 설정을 위한 단일 `azd up` 명령

### [v3.6.0] - 2025-11-19

#### 주요 업데이트: Container App 배포 예제
**이번 버전에서는 Azure Developer CLI(AZD)를 사용한 포괄적인 프로덕션 준비 완료 컨테이너 애플리케이션 배포 예제를 전체 문서 및 학습 경로 통합과 함께 제공합니다.**

#### 추가 사항
- **🚀 Container App 예제**: `examples/container-app/`에 새로운 로컬 예제 추가:
  - [종합 가이드](examples/container-app/README.md): 컨테이너화된 배포, 빠른 시작, 프로덕션 및 고급 패턴에 대한 전체 개요
  - [간단한 Flask API](../../examples/container-app/simple-flask-api): 스케일 투 제로, 상태 프로브, 모니터링 및 문제 해결 기능을 갖춘 초보자 친화적인 REST API
  - [마이크로서비스 아키텍처](../../examples/container-app/microservices): 프로덕션 준비 완료 다중 서비스 배포(API Gateway, Product, Order, User, Notification), 비동기 메시징, Service Bus, Cosmos DB, Azure SQL, 분산 추적, 블루-그린/카나리 배포
- **모범 사례**: 컨테이너화된 워크로드를 위한 보안, 모니터링, 비용 최적화 및 CI/CD 지침
- **코드 샘플**: 완전한 `azure.yaml`, Bicep 템플릿 및 다중 언어 서비스 구현(Python, Node.js, C#, Go)
- **테스트 및 문제 해결**: 엔드투엔드 테스트 시나리오, 모니터링 명령, 문제 해결 지침

#### 변경 사항
- **README.md**: "로컬 예제 - 컨테이너 애플리케이션" 아래에 새로운 Container App 예제를 소개하고 링크하도록 업데이트
- **examples/README.md**: Container App 예제를 강조하고, 비교 매트릭스 항목을 추가하며, 기술/아키텍처 참조를 업데이트하도록 수정
- **강의 개요 및 학습 가이드**: 관련 장에서 새로운 Container App 예제 및 배포 패턴을 참조하도록 업데이트

#### 검증 완료
- ✅ 모든 새 예제는 `azd up`로 배포 가능하며 모범 사례를 따름
- ✅ 문서 간 링크와 탐색 기능 업데이트
- ✅ 예제에 초급부터 고급까지의 시나리오와 프로덕션 마이크로서비스가 포함됨

#### 참고
- <strong>범위</strong>: 영어 문서 및 예제만
- **다음 단계**: 향후 릴리스에서 고급 컨테이너 패턴과 CI/CD 자동화를 추가로 확장

### [v3.5.0] - 2025-11-19

#### 제품 리브랜딩: Microsoft Foundry
**이번 버전에서는 Microsoft의 공식 리브랜딩을 반영하여 모든 영어 문서에서 "Microsoft Foundry"를 "Microsoft Foundry"로 변경하는 포괄적인 제품명 변경을 적용합니다.**

#### 변경 사항
- **🔄 제품명 업데이트**: "Microsoft Foundry"에서 "Microsoft Foundry"로 전체 리브랜딩
  - `docs/` 폴더의 영어 문서 전반에 걸쳐 모든 참조 업데이트
  - 폴더 이름 변경: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 파일 이름 변경: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 총계: 문서 파일 7개에서 콘텐츠 참조 23개 업데이트

- **📁 폴더 구조 변경**:
  - `docs/ai-foundry/`의 이름을 `docs/microsoft-foundry/`으로 변경
  - 새 폴더 구조를 반영하도록 모든 상호 참조 업데이트
  - 모든 문서의 탐색 링크 검증

- **📄 파일 이름 변경**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 새 파일 이름을 참조하도록 모든 내부 링크 업데이트

#### 업데이트된 파일
- **장별 문서** (7개 파일):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 탐색 링크 3개 업데이트
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 제품명 참조 4개 업데이트
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 이미 Microsoft Foundry 사용 중(이전 업데이트 적용)
  - `docs/microsoft-foundry/production-ai-practices.md` - 참조 3개 업데이트(개요, 커뮤니티 피드백, 문서)
  - `docs/getting-started/azd-basics.md` - 상호 참조 링크 4개 업데이트
  - `docs/getting-started/first-project.md` - 장 탐색 링크 2개 업데이트
  - `docs/getting-started/installation.md` - 다음 장 링크 2개 업데이트
  - `docs/troubleshooting/ai-troubleshooting.md` - 참조 3개 업데이트(탐색, Discord 커뮤니티)
  - `docs/troubleshooting/common-issues.md` - 탐색 링크 1개 업데이트
  - `docs/troubleshooting/debugging.md` - 탐색 링크 1개 업데이트

- **강의 구조 파일** (2개 파일):
  - `README.md` - 참조 17개 업데이트(강의 개요, 장 제목, 템플릿 섹션, 커뮤니티 인사이트)
  - `course-outline.md` - 참조 14개 업데이트(개요, 학습 목표, 장별 리소스)

#### 검증 완료
- ✅ 영어 문서에 남아 있는 "ai-foundry" 폴더 경로 참조 없음
- ✅ 영어 문서에 남아 있는 "Microsoft Foundry" 제품명 참조 없음
- ✅ 새 폴더 구조에서 모든 탐색 링크 작동
- ✅ 파일 및 폴더 이름 변경 완료
- ✅ 장 간 상호 참조 검증 완료

#### 참고
- <strong>범위</strong>: 변경 사항은 `docs/` 폴더의 영어 문서에만 적용
- <strong>번역</strong>: 이번 버전에서는 번역 폴더(`translations/`)를 업데이트하지 않음
- <strong>워크숍</strong>: 이번 버전에서는 워크숍 자료(`workshop/`)를 업데이트하지 않음
- <strong>예제</strong>: 예제 파일에는 이전 명칭이 남아 있을 수 있음(향후 업데이트에서 처리 예정)
- **외부 링크**: 외부 URL 및 GitHub 리포지토리 참조는 변경되지 않음

#### 기여자를 위한 마이그레이션 가이드
로컬 브랜치나 문서에서 이전 구조를 참조하는 경우:
1. 폴더 참조 업데이트: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 파일 참조 업데이트: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 제품명 바꾸기: "Microsoft Foundry" → "Microsoft Foundry"
4. 모든 내부 문서 링크가 계속 작동하는지 확인

---

### [v3.4.0] - 2025-10-24

#### 인프라 미리 보기 및 검증 기능 개선
**이번 버전에서는 새로운 Azure Developer CLI 미리 보기 기능을 포괄적으로 지원하고 워크숍 사용자 경험을 개선합니다.**

#### 추가 사항
- **🧪 azd provision --preview 기능 문서**: 새로운 인프라 미리 보기 기능을 포괄적으로 다룸
  - 치트 시트에 명령 참조 및 사용 예제 추가
  - 사용 사례와 이점을 포함해 프로비저닝 가이드에 상세히 통합
  - 더욱 안전한 배포 검증을 위한 배포 전 점검 통합
  - 안전 우선 배포 방식에 맞춰 시작 가이드 업데이트
- **🚧 워크숍 상태 배너**: 워크숍 개발 상태를 알리는 전문적인 HTML 배너
  - 사용자에게 명확하게 안내하기 위한 공사 표시가 포함된 그라데이션 디자인
  - 투명성을 위한 마지막 업데이트 타임스탬프
  - 모든 기기 유형에 대응하는 모바일 반응형 디자인

#### 개선 사항
- **인프라 안전성**: 배포 문서 전반에 미리 보기 기능 통합
- **배포 전 검증**: 자동화 스크립트에 이제 인프라 미리 보기 테스트 포함
- **개발자 워크플로**: 모범 사례로 미리 보기를 포함하도록 명령 순서 업데이트
- **워크숍 경험**: 콘텐츠 개발 상태에 대한 사용자 기대를 명확히 설정

#### 변경 사항
- **배포 모범 사례**: 이제 미리 보기 우선 워크플로를 권장 방식으로 안내
- **문서 흐름**: 학습 과정의 앞부분으로 인프라 검증 이동
- **워크숍 안내**: 명확한 개발 일정에 기반한 전문적인 상태 전달

#### 개선 사항
- **안전 우선 접근 방식**: 이제 배포 전에 인프라 변경 사항 검증 가능
- **팀 협업**: 검토 및 승인을 위해 미리 보기 결과 공유 가능
- **비용 인식**: 프로비저닝 전에 리소스 비용을 더 잘 이해
- **위험 완화**: 사전 검증을 통해 배포 실패 감소

#### 기술 구현
- **다중 문서 통합**: 주요 파일 4개에 미리 보기 기능 문서화
- **명령 패턴**: 문서 전반에 일관된 구문 및 예제 적용
- **모범 사례 통합**: 검증 워크플로와 스크립트에 미리 보기 포함
- **시각적 표시**: 쉽게 찾을 수 있도록 새로운 기능을 명확히 표시

#### 워크숍 인프라
- **상태 안내**: 그라데이션 스타일이 적용된 전문적인 HTML 배너
- **사용자 경험**: 명확한 개발 상태 안내로 혼란 방지
- **전문적인 표현**: 기대치를 설정하면서 리포지토리의 신뢰도 유지
- **일정 투명성**: 책임성을 위한 2025년 10월 마지막 업데이트 타임스탬프

### [v3.3.0] - 2025-09-24

#### 개선된 워크숍 자료 및 대화형 학습 경험
**이번 버전에서는 브라우저 기반 대화형 가이드와 체계적인 학습 경로를 갖춘 포괄적인 워크숍 자료를 제공합니다.**

#### 추가 사항
- **🎥 대화형 워크숍 가이드**: MkDocs 미리 보기 기능을 갖춘 브라우저 기반 워크숍 경험
- **📝 체계적인 워크숍 지침**: 탐색부터 사용자 지정까지 7단계 안내형 학습 경로
  - 0-Introduction: 워크숍 개요 및 설정
  - 1-Select-AI-Template: 템플릿 탐색 및 선택 과정
  - 2-Validate-AI-Template: 배포 및 검증 절차
  - 3-Deconstruct-AI-Template: 템플릿 아키텍처 이해
  - 4-Configure-AI-Template: 구성 및 사용자 지정
  - 5-Customize-AI-Template: 고급 수정 및 반복 작업
  - 6-Teardown-Infrastructure: 정리 및 리소스 관리
  - 7-Wrap-up: 요약 및 다음 단계
- **🛠️ 워크숍 도구**: 학습 경험 향상을 위한 Material 테마 기반 MkDocs 구성
- **🎯 실습 학습 경로**: 3단계 방법론(탐색 → 배포 → 사용자 지정)
- **📱 GitHub Codespaces 통합**: 원활한 개발 환경 설정

#### 개선 사항
- **AI 워크숍 실습실**: 2~3시간 분량의 체계적인 종합 학습 경험으로 확장
- **워크숍 문서**: 탐색 기능과 시각 자료를 갖춘 전문적인 구성
- **학습 단계**: 템플릿 선택부터 프로덕션 배포까지 명확한 단계별 안내
- **개발자 경험**: 간소화된 개발 워크플로를 위한 통합 도구

#### 개선 사항
- <strong>접근성</strong>: 검색, 복사 기능 및 테마 전환을 지원하는 브라우저 기반 인터페이스
- **자기 주도 학습**: 다양한 학습 속도에 맞출 수 있는 유연한 워크숍 구조
- **실제 적용**: 실제 AI 템플릿 배포 시나리오
- **커뮤니티 통합**: 워크숍 지원 및 협업을 위한 Discord 통합

#### 워크숍 기능
- **내장 검색**: 키워드 및 강의를 빠르게 찾기
- **코드 블록 복사**: 모든 코드 예제에 마우스를 올려 복사하는 기능
- **테마 전환**: 다양한 선호도를 위한 다크/라이트 모드 지원
- **시각 자료**: 이해를 돕는 스크린샷과 다이어그램
- **도움말 통합**: 커뮤니티 지원을 위한 Discord 바로가기

### [v3.2.0] - 2025-09-17

#### 주요 탐색 기능 재구성 및 장 기반 학습 시스템
**이번 버전에서는 리포지토리 전체의 탐색 기능을 개선하고 포괄적인 장 기반 학습 구조를 도입합니다.**

#### 추가 사항
- **📚 장 기반 학습 시스템**: 전체 강의를 8개의 단계별 학습 장으로 재구성
  - 1장: 기초 및 빠른 시작 (⭐ - 30~45분)
  - 2장: AI 우선 개발 (⭐⭐ - 1~2시간)
  - 3장: 구성 및 인증 (⭐⭐ - 45~60분)
  - 4장: 코드형 인프라 및 배포 (⭐⭐⭐ - 1~1.5시간)
  - 5장: 다중 에이전트 AI 솔루션 (⭐⭐⭐⭐ - 2~3시간)
  - 6장: 배포 전 검증 및 계획 (⭐⭐ - 1시간)
  - 7장: 문제 해결 및 디버깅 (⭐⭐ - 1~1.5시간)
  - 8장: 프로덕션 및 엔터프라이즈 패턴 (⭐⭐⭐⭐ - 2~3시간)
- **📚 포괄적인 탐색 시스템**: 모든 문서에 일관된 탐색 머리글 및 바닥글 적용
- **🎯 진행 상황 추적**: 강의 완료 체크리스트 및 학습 검증 시스템
- **🗺️ 학습 경로 안내**: 다양한 경험 수준과 목표에 맞는 명확한 시작점
- **🔗 상호 참조 탐색**: 관련 장과 선수 조건을 명확하게 연결

#### 개선 사항
- **README 구조**: 장 기반 구성의 체계적인 학습 플랫폼으로 개편
- **문서 탐색**: 이제 모든 페이지에 장의 맥락과 학습 단계 안내 포함
- **템플릿 구성**: 적절한 학습 장에 예제와 템플릿 배치
- **리소스 통합**: 치트 시트, FAQ 및 학습 가이드를 관련 장과 연결
- **워크숍 통합**: 실습 랩을 여러 장의 학습 목표와 연결

#### 변경 사항
- **학습 진행 과정**: 선형 문서에서 유연한 챕터 기반 학습으로 전환
- **구성 배치**: 학습 흐름을 개선하기 위해 구성 가이드를 3장으로 재배치
- **AI 콘텐츠 통합**: 학습 여정 전반에 AI 관련 콘텐츠를 더욱 효과적으로 통합
- **프로덕션 콘텐츠**: 엔터프라이즈 학습자를 위해 고급 패턴을 8장으로 통합

#### 개선 사항
- **사용자 경험**: 명확한 탐색 경로 표시와 챕터 진행률 표시기
- <strong>접근성</strong>: 강좌를 더 쉽게 탐색할 수 있도록 일관된 탐색 패턴 적용
- **전문적인 구성**: 학술 및 기업 교육에 적합한 대학 강좌 스타일의 구조
- **학습 효율성**: 구성 개선을 통해 관련 콘텐츠를 찾는 데 필요한 시간 단축

#### 기술 구현
- **탐색 헤더**: 40개 이상의 문서 파일에서 챕터 탐색을 표준화
- **바닥글 탐색**: 일관된 진행 안내 및 챕터 완료 표시기
- **상호 연결**: 관련 개념을 연결하는 포괄적인 내부 링크 시스템
- **챕터 매핑**: 템플릿과 예제를 학습 목표와 명확하게 연결

#### 학습 가이드 개선
- **📚 포괄적인 학습 목표**: 8개 챕터 체계에 맞춰 학습 가이드를 재구성
- **🎯 챕터 기반 평가**: 각 챕터에 구체적인 학습 목표와 실습 포함
- **📋 진행 상황 추적**: 측정 가능한 성과와 완료 체크리스트를 포함한 주간 학습 일정
- **❓ 평가 질문**: 전문적인 성과를 위한 각 챕터별 지식 확인 질문
- **🛠️ 실습**: 실제 배포 시나리오와 문제 해결을 활용한 실습 활동
- **📊 기술 역량 발전**: 경력 개발에 중점을 두고 기초 개념에서 엔터프라이즈 패턴으로 나아가는 명확한 발전 경로
- **🎓 인증 프레임워크**: 전문성 개발 성과 및 커뮤니티 인정 시스템
- **⏱️ 일정 관리**: 마일스톤 검증을 포함한 체계적인 10주 학습 계획

### [v3.1.0] - 2025-09-17

#### 다중 에이전트 AI 솔루션 개선
**이 버전은 더 나은 에이전트 이름과 향상된 문서로 다중 에이전트 소매 솔루션을 개선합니다.**

#### 변경 사항
- **다중 에이전트 용어**: 이해를 돕기 위해 소매 다중 에이전트 솔루션 전반에서 "Cora agent"를 "Customer agent"로 변경
- **에이전트 아키텍처**: 일관된 "Customer agent" 명칭을 사용하도록 모든 문서, ARM 템플릿 및 코드 예제를 업데이트
- **구성 예제**: 업데이트된 명명 규칙을 반영해 에이전트 구성 패턴을 현대화
- **문서 일관성**: 모든 참조에서 전문적이고 설명적인 에이전트 이름을 사용하도록 보장

#### 개선 사항
- **ARM 템플릿 패키지**: Customer agent 참조를 사용하도록 retail-multiagent-arm-template 업데이트
- **아키텍처 다이어그램**: 업데이트된 에이전트 명칭을 반영해 Mermaid 다이어그램 새로 고침
- **코드 예제**: Python 클래스와 구현 예제에서 이제 CustomerAgent 명칭 사용
- **환경 변수**: 모든 배포 스크립트를 CUSTOMER_AGENT_NAME 규칙을 사용하도록 업데이트

#### 개선 사항
- **개발자 경험**: 문서에서 더 명확하게 설명하는 에이전트 역할 및 책임
- **프로덕션 준비 상태**: 엔터프라이즈 명명 규칙과의 정렬 개선
- **학습 자료**: 교육 목적으로 더욱 직관적인 에이전트 명칭 사용
- **템플릿 사용성**: 에이전트 기능과 배포 패턴을 더 쉽게 이해하도록 간소화

#### 기술 세부 정보
- Mermaid 아키텍처 다이어그램의 CustomerAgent 참조 업데이트
- Python 예제에서 CoraAgent 클래스 이름을 CustomerAgent로 변경
- ARM 템플릿 JSON 구성을 수정하여 "customer" 에이전트 유형 사용
- 환경 변수를 CORA_AGENT_*에서 CUSTOMER_AGENT_* 패턴으로 업데이트
- 모든 배포 명령 및 컨테이너 구성 새로 고침

### [v3.0.0] - 2025-09-12

#### 주요 변경 사항 - AI 개발자 중심 및 Microsoft Foundry 통합
**이 버전은 저장소를 Microsoft Foundry 통합을 포함하는 포괄적인 AI 중심 학습 자료로 전환합니다.**

#### 추가 사항
- **🤖 AI 우선 학습 경로**: AI 개발자와 엔지니어를 우선하는 전면적인 재구성
- **Microsoft Foundry 통합 가이드**: AZD를 Microsoft Foundry 서비스에 연결하는 포괄적인 문서
- **AI 모델 배포 패턴**: 모델 선택, 구성 및 프로덕션 배포 전략을 다루는 상세 가이드
- **AI 워크숍 실습**: AI 애플리케이션을 AZD 배포 가능 솔루션으로 전환하는 2~3시간 실습 워크숍
- **프로덕션 AI 모범 사례**: AI 워크로드의 확장, 모니터링 및 보안을 위한 엔터프라이즈급 패턴
- **AI 전용 문제 해결 가이드**: Microsoft Foundry Models, Cognitive Services 및 AI 배포 문제에 대한 포괄적인 문제 해결
- **AI 템플릿 갤러리**: 복잡도 평가가 포함된 Microsoft Foundry 템플릿 추천 모음
- **워크숍 자료**: 실습과 참조 자료를 포함한 완전한 워크숍 구성

#### 개선 사항
- **README 구조**: Microsoft Foundry Discord의 커뮤니티 관심도 데이터 45%를 반영한 AI 개발자 중심 구성
- **학습 경로**: 학생 및 DevOps 엔지니어를 위한 기존 경로와 함께 AI 개발자 전용 학습 여정 제공
- **템플릿 추천**: azure-search-openai-demo, contoso-chat 및 openai-chat-app-quickstart를 포함한 추천 AI 템플릿
- **커뮤니티 통합**: AI 전용 채널 및 토론을 통해 Discord 커뮤니티 지원 강화

#### 보안 및 프로덕션 중점 사항
- **관리 ID 패턴**: AI 전용 인증 및 보안 구성
- **비용 최적화**: AI 워크로드의 토큰 사용량 추적 및 예산 제어
- **다중 지역 배포**: 글로벌 AI 애플리케이션 배포 전략
- **성능 모니터링**: AI 전용 메트릭 및 Application Insights 통합

#### 문서 품질
- **선형 강좌 구조**: 초보자부터 고급 AI 배포 패턴까지 논리적으로 진행
- **검증된 URL**: 모든 외부 저장소 링크를 확인하여 접근 가능하도록 보장
- **완전한 참조 자료**: 모든 내부 문서 링크를 검증하여 정상 작동 확인
- **프로덕션 준비 완료**: 실제 사례를 포함한 엔터프라이즈 배포 패턴

### [v2.0.0] - 2025-09-09

#### 주요 변경 사항 - 저장소 재구성 및 전문성 강화
**이 버전은 저장소 구조와 콘텐츠 표현 방식을 대대적으로 개편했습니다.**

#### 추가 사항
- **체계적인 학습 프레임워크**: 이제 모든 문서 페이지에 소개, 학습 목표 및 학습 성과 섹션 포함
- **탐색 시스템**: 학습을 안내하는 이전/다음 강의 링크를 모든 문서에 추가
- **학습 가이드**: 학습 목표, 연습 문제 및 평가 자료를 포함하는 포괄적인 study-guide.md
- **전문적인 구성**: 접근성과 전문적인 외관을 개선하기 위해 모든 이모지 아이콘 제거
- **개선된 콘텐츠 구조**: 학습 자료의 구성과 흐름 개선

#### 변경 사항
- **문서 형식**: 학습 중심의 일관된 구조로 모든 문서를 표준화
- **탐색 흐름**: 모든 학습 자료를 논리적으로 진행하도록 구성
- **콘텐츠 표현**: 명확하고 전문적인 서식을 위해 장식 요소 제거
- **링크 구조**: 새 탐색 시스템을 지원하도록 모든 내부 링크 업데이트

#### 개선 사항
- <strong>접근성</strong>: 스크린 리더 호환성을 개선하기 위해 이모지 의존성 제거
- **전문적인 외관**: 엔터프라이즈 학습에 적합한 깔끔한 학술 스타일 표현
- **학습 경험**: 각 강의의 명확한 목표와 성과를 갖춘 체계적인 접근 방식
- **콘텐츠 구성**: 관련 주제 간 논리적 흐름과 연결성 개선

### [v1.0.0] - 2025-09-09

#### 최초 릴리스 - 포괄적인 AZD 학습 저장소

#### 추가 사항
- **핵심 문서 구조**
  - 시작하기 가이드 전체 시리즈
  - 포괄적인 배포 및 프로비저닝 문서
  - 상세한 문제 해결 자료 및 디버깅 가이드
  - 배포 전 검증 도구 및 절차

- **시작하기 모듈**
  - AZD 기본 사항: 핵심 개념 및 용어
  - 설치 가이드: 플랫폼별 설정 지침
  - 구성 가이드: 환경 설정 및 인증
  - 첫 프로젝트 튜토리얼: 단계별 실습 학습

- **배포 및 프로비저닝 모듈**
  - 배포 가이드: 전체 워크플로 문서
  - 프로비저닝 가이드: Bicep을 사용한 코드형 인프라
  - 프로덕션 배포 모범 사례
  - 다중 서비스 아키텍처 패턴

- **배포 전 검증 모듈**
  - 용량 계획: Azure 리소스 가용성 검증
  - SKU 선택: 포괄적인 서비스 계층 안내
  - 사전 점검: 자동화된 검증 스크립트(PowerShell 및 Bash)
  - 비용 추정 및 예산 계획 도구

- **문제 해결 모듈**
  - 일반적인 문제: 자주 발생하는 문제 및 해결 방법
  - 디버깅 가이드: 체계적인 문제 해결 방법론
  - 고급 진단 기법 및 도구
  - 성능 모니터링 및 최적화

- **리소스 및 참조 자료**
  - 명령어 요약표: 필수 명령어 빠른 참조
  - 용어집: 포괄적인 용어 및 약어 정의
  - FAQ: 자주 묻는 질문에 대한 자세한 답변
  - 외부 리소스 링크 및 커뮤니티 연결

- **예제 및 템플릿**
  - 간단한 웹 애플리케이션 예제
  - 정적 웹 사이트 배포 템플릿
  - 컨테이너 애플리케이션 구성
  - 데이터베이스 통합 패턴
  - 마이크로서비스 아키텍처 예제
  - 서버리스 함수 구현

#### 기능
- **다중 플랫폼 지원**: Windows, macOS 및 Linux용 설치 및 구성 가이드
- **다양한 기술 수준**: 학생부터 전문 개발자까지를 위한 콘텐츠
- **실용성 중점**: 실습 예제 및 실제 시나리오
- **포괄적인 내용**: 기본 개념부터 고급 엔터프라이즈 패턴까지
- **보안 우선 접근 방식**: 전 과정에 보안 모범 사례 통합
- **비용 최적화**: 비용 효율적인 배포 및 리소스 관리 안내

#### 문서 품질
- **상세한 코드 예제**: 실용적이고 테스트를 거친 코드 샘플
- **단계별 지침**: 명확하고 실행 가능한 안내
- **포괄적인 오류 처리**: 일반적인 문제 해결 안내
- **모범 사례 통합**: 업계 표준 및 권장 사항
- **버전 호환성**: 최신 Azure 서비스 및 azd 기능을 반영한 최신 내용

## 향후 계획된 개선 사항

### 버전 3.1.0 (계획됨)
#### AI 플랫폼 확장
- **다중 모델 지원**: Hugging Face, Azure Machine Learning 및 사용자 지정 모델을 위한 통합 패턴
- **AI 에이전트 프레임워크**: LangChain, Semantic Kernel 및 AutoGen 배포용 템플릿
- **고급 RAG 패턴**: Azure AI Search 외의 벡터 데이터베이스 옵션(Pinecone, Weaviate 등)
- **AI 관측 가능성**: 모델 성능, 토큰 사용량 및 응답 품질 모니터링 강화

#### 개발자 경험
- **VS Code 확장**: AZD + Microsoft Foundry 통합 개발 경험
- **GitHub Copilot 통합**: AI 지원 AZD 템플릿 생성
- **대화형 튜토리얼**: AI 시나리오를 위한 자동 검증 기능이 포함된 실습 코딩 연습
- **동영상 콘텐츠**: AI 배포에 중점을 둔 시각 학습자용 보충 동영상 튜토리얼

### 버전 4.0.0 (계획됨)
#### 엔터프라이즈 AI 패턴
- **거버넌스 프레임워크**: AI 모델 거버넌스, 규정 준수 및 감사 추적
- **다중 테넌트 AI**: 격리된 AI 서비스를 통해 여러 고객에게 서비스를 제공하는 패턴
- **에지 AI 배포**: Azure IoT Edge 및 컨테이너 인스턴스와의 통합
- **하이브리드 클라우드 AI**: AI 워크로드를 위한 멀티 클라우드 및 하이브리드 배포 패턴

#### 고급 기능
- **AI 파이프라인 자동화**: Azure Machine Learning 파이프라인을 통한 MLOps 통합
- **고급 보안**: 제로 트러스트 패턴, 프라이빗 엔드포인트 및 고급 위협 방지
- **성능 최적화**: 처리량이 높은 AI 애플리케이션을 위한 고급 튜닝 및 확장 전략
- **글로벌 배포**: AI 애플리케이션을 위한 콘텐츠 전송 및 에지 캐싱 패턴

### 버전 3.0.0 (계획됨) - 현재 릴리스로 대체됨
#### 제안된 추가 사항 - 현재 v3.0.0에서 구현됨
- ✅ **AI 중심 콘텐츠**: 포괄적인 Microsoft Foundry 통합(완료)
- ✅ **대화형 튜토리얼**: 실습형 AI 워크숍(완료)
- ✅ **고급 보안 모듈**: AI 전용 보안 패턴(완료)
- ✅ **성능 최적화**: AI 워크로드 튜닝 전략(완료)

### 버전 2.1.0 (계획됨) - v3.0.0에서 일부 구현됨
#### 마이너 개선 사항 - 일부는 현재 릴리스에서 완료됨
- ✅ **추가 예제**: AI 중심 배포 시나리오(완료)
- ✅ **확장된 FAQ**: AI 관련 질문 및 문제 해결(완료)
- **도구 통합**: IDE 및 편집기 통합 가이드 강화
- ✅ **모니터링 확장**: AI 전용 모니터링 및 경고 패턴(완료)

#### 향후 릴리스에 계속 계획된 항목
- **모바일 친화적인 문서**: 모바일 학습을 위한 반응형 디자인
- **오프라인 액세스**: 다운로드 가능한 문서 패키지
- **향상된 IDE 통합**: AZD + AI 워크플로를 위한 VS Code 확장
- **커뮤니티 대시보드**: 실시간 커뮤니티 지표 및 기여 추적

## 변경 로그에 기여하기

### 변경 사항 보고
이 저장소에 기여할 때 변경 로그 항목에 다음 내용이 포함되도록 해 주세요:

1. **버전 번호**: 시맨틱 버전 관리(major.minor.patch) 준수
2. <strong>날짜</strong>: YYYY-MM-DD 형식의 릴리스 또는 업데이트 날짜
3. <strong>범주</strong>: 추가됨, 변경됨, 사용 중단됨, 제거됨, 수정됨, 보안
4. **명확한 설명**: 변경된 내용을 간결하게 설명
5. **영향 평가**: 변경 사항이 기존 사용자에게 미치는 영향

### 변경 범주

#### 추가됨
- 새로운 기능, 문서 섹션 또는 역량
- 새로운 예제, 템플릿 또는 학습 리소스
- 추가 도구, 스크립트 또는 유틸리티

#### 변경됨
- 기존 기능 또는 문서 수정
- 명확성 또는 정확도 개선을 위한 업데이트
- 콘텐츠 또는 구성의 재구성

#### 사용 중단됨
- 단계적으로 폐지될 기능 또는 접근 방식
- 제거 예정인 문서 섹션
- 더 나은 대안이 있는 방법

#### 제거됨
- 더 이상 관련이 없는 기능, 문서 또는 예제
- 오래된 정보 또는 사용 중단된 접근 방식
- 중복되거나 통합된 콘텐츠

#### 수정됨
- 문서 또는 코드의 오류 수정
- 보고된 문제 또는 이슈 해결
- 정확성 또는 기능 개선

#### 보안
- 보안 관련 개선 또는 수정
- 보안 모범 사례 업데이트
- 보안 취약성 해결

### 시맨틱 버전 관리 지침

#### 메이저 버전 (X.0.0)
- 사용자 조치가 필요한 주요 변경 사항
- 콘텐츠 또는 구성의 대대적인 재편
- 기본적인 접근 방식이나 방법론을 바꾸는 변경 사항

#### 마이너 버전 (X.Y.0)
- 새로운 기능 또는 콘텐츠 추가
- 이전 버전과의 호환성을 유지하는 개선 사항
- 추가 예제, 도구 또는 리소스

#### 패치 버전 (X.Y.Z)
- 버그 수정 및 오류 정정
- 기존 콘텐츠의 사소한 개선
- 명확한 설명 및 소규모 개선 사항

## 커뮤니티 피드백 및 제안

이 학습 리소스를 개선하기 위해 커뮤니티의 피드백을 적극 권장합니다:

### 피드백 제공 방법
- **GitHub 이슈**: 문제를 보고하거나 개선 사항을 제안하세요(AI 관련 문제도 환영합니다)
- **Discord 토론**: 아이디어를 공유하고 Microsoft Foundry 커뮤니티에 참여하세요
- **Pull Request**: 특히 AI 템플릿과 가이드 등 콘텐츠를 직접 개선하는 데 기여하세요
- **Microsoft Foundry Discord**: #Azure 채널에서 AZD + AI 토론에 참여하세요
- **커뮤니티 포럼**: 더 폭넓은 Azure 개발자 토론에 참여하세요

### 피드백 범주
- **AI 콘텐츠 정확성**: AI 서비스 통합 및 배포 정보에 대한 수정 사항
- **학습 경험**: AI 개발자 학습 흐름을 개선하기 위한 제안
- **누락된 AI 콘텐츠**: 추가 AI 템플릿, 패턴 또는 예제 요청
- <strong>접근성</strong>: 다양한 학습 요구에 맞춘 개선 사항
- **AI 도구 통합**: AI 개발 워크플로 통합을 개선하기 위한 제안
- **프로덕션 AI 패턴**: 엔터프라이즈 AI 배포 패턴 요청

### 응답 약속
- **이슈 응답**: 보고된 문제에 대해 48시간 이내
- **기능 요청**: 1주일 이내 평가
- **커뮤니티 기여**: 1주일 이내 검토
- **보안 문제**: 신속한 응답과 함께 즉시 우선 처리

## 유지 관리 일정

### 정기 업데이트
- **월간 검토**: 콘텐츠 정확성 및 링크 유효성 검사
- **분기별 업데이트**: 주요 콘텐츠 추가 및 개선
- **반기별 검토**: 종합적인 재구성 및 개선
- **연간 릴리스**: 주요 개선 사항을 포함한 메이저 버전 업데이트

### 모니터링 및 품질 보증
- **자동 테스트**: 코드 예제 및 링크 정기 검증
- **커뮤니티 피드백 반영**: 사용자 제안 정기 반영
- **기술 업데이트**: 최신 Azure 서비스 및 azd 릴리스에 맞게 조정
- **접근성 감사**: 포용적 디자인 원칙에 대한 정기 검토

## 버전 지원 정책

### 현재 버전 지원
- **최신 메이저 버전**: 정기 업데이트를 포함한 전체 지원
- **이전 메이저 버전**: 12개월간 보안 업데이트 및 중요 수정 사항 제공
- **레거시 버전**: 커뮤니티 지원만 제공하며 공식 업데이트는 없음

### 마이그레이션 안내
메이저 버전이 출시되면 다음을 제공합니다:
- **마이그레이션 가이드**: 단계별 전환 안내
- **호환성 참고 사항**: 주요 변경 사항에 대한 세부 정보
- **도구 지원**: 마이그레이션을 지원하는 스크립트 또는 유틸리티
- **커뮤니티 지원**: 마이그레이션 관련 질문을 위한 전용 포럼

---

<strong>탐색</strong>
- **이전 강의**: [학습 가이드](resources/study-guide.md)
- **다음 강의**: [메인 README](README.md)로 돌아가기

**최신 정보 받기**: 새 릴리스 및 학습 자료의 중요 업데이트 알림을 받으려면 이 저장소를 지켜보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->