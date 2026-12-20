# 초보자를 위한 AZD: 체계적인 학습 여정

![AZD 초보자용](../../translated_images/ko/azdbeginners.5527441dd9f74068.webp) 

[![GitHub 감시자](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub 포크](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub 스타](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 자동 번역 (항상 최신 상태)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[아랍어](../ar/README.md) | [벵골어](../bn/README.md) | [불가리아어](../bg/README.md) | [버마어 (미얀마)](../my/README.md) | [중국어 (간체)](../zh-CN/README.md) | [중국어 (번체, 홍콩)](../zh-HK/README.md) | [중국어 (번체, 마카오)](../zh-MO/README.md) | [중국어 (번체, 대만)](../zh-TW/README.md) | [크로아티아어](../hr/README.md) | [체코어](../cs/README.md) | [덴마크어](../da/README.md) | [네덜란드어](../nl/README.md) | [에스토니아어](../et/README.md) | [핀란드어](../fi/README.md) | [프랑스어](../fr/README.md) | [독일어](../de/README.md) | [그리스어](../el/README.md) | [히브리어](../he/README.md) | [힌디어](../hi/README.md) | [헝가리어](../hu/README.md) | [인도네시아어](../id/README.md) | [이탈리아어](../it/README.md) | [일본어](../ja/README.md) | [칸나다어](../kn/README.md) | [크메르어](../km/README.md) | [한국어](./README.md) | [리투아니아어](../lt/README.md) | [말레이어](../ms/README.md) | [말라얄람어](../ml/README.md) | [마라티어](../mr/README.md) | [네팔어](../ne/README.md) | [나이지리아 피진어](../pcm/README.md) | [노르웨이어](../no/README.md) | [페르시아어 (페르시아어)](../fa/README.md) | [폴란드어](../pl/README.md) | [포르투갈어 (브라질)](../pt-BR/README.md) | [포르투갈어 (포르투갈)](../pt-PT/README.md) | [펀자브어 (구르무키)](../pa/README.md) | [루마니아어](../ro/README.md) | [러시아어](../ru/README.md) | [세르비아어 (키릴 문자)](../sr/README.md) | [슬로바키아어](../sk/README.md) | [슬로베니아어](../sl/README.md) | [스페인어](../es/README.md) | [스와힐리어](../sw/README.md) | [스웨덴어](../sv/README.md) | [타갈로그어 (필리핀어)](../tl/README.md) | [타밀어](../ta/README.md) | [텔루구어](../te/README.md) | [태국어](../th/README.md) | [터키어](../tr/README.md) | [우크라이나어](../uk/README.md) | [우르두어](../ur/README.md) | [베트남어](../vi/README.md)

> **로컬에서 복제하기?**
>
> 이 리포지토리에는 50개가 넘는 언어 번역이 포함되어 있어 다운로드 크기가 크게 늘어납니다. 번역 없이 복제하려면 sparse checkout을 사용하세요:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 이렇게 하면 훨씬 빠르게 다운로드하면서 과정을 완료하는 데 필요한 모든 항목을 가져옵니다.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 오늘의 azd 새로운 소식

> **샘플 검증 기준선 (2026-12-10):** 최신 안정 코어 릴리스는
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> 이번 릴리스에서는 환경 대체 시 따옴표, 백슬래시,
> Bicep의 줄바꿈/Terraform 매개변수를 보존하도록 변경되었습니다. 기존 파이프라인은 다시 실행하고
> `azd pipeline config` 생성된 변경 사항을 검토해야 합니다. 새로운
> `azd infra generate` 확장 공급자 지원은 계속 **미리 보기 상태입니다**.
> 실제로 [확인한 내용은 샘플 검증 기록](examples/VALIDATION.md) 에서 확인하세요
> 검토된 항목을 확인할 수 있습니다. 릴리스 검토가 클라우드 배포 성공을 입증하는 것은 아닙니다.

### 12월 샘플 검증 결과가 학습에 의미하는 것

먼저 [네 가지 로컬 애플리케이션 샘플](examples/README.md)부터 살펴보세요. 이 샘플에는 날짜가 명시된 Azure 기반 검증 근거가 있습니다.
Retail inventory 및 embedding 호출도 통과했지만
완전한 다중 지역 retail 배포는 여전히 차단된 상태입니다.
해당 컨테이너는 자리표시자일 뿐, 작동하는 다중 에이전트 애플리케이션이 아닙니다.

전체 Bookworm [개발 컨테이너 이미지는](docs/chapter-01-foundation/dev-containers.md)
빌드됩니다. 검증 네트워크에서 기본 post-create 단계는 공개 PyPI의 TLS 오류를 겪었지만, 인증서 검증을 거친 미러를 명시하자 설정이 완료되었습니다.
고정된 외부 리포지토리 10개에서
구성 요소 빌드 테스트 20개 중 11개가 완료되었고/9개는
여전히 차단된 상태입니다. 이러한 결과가 외부 Azure 배포를 인증하는 것은 아닙니다.
실습 경로는 [학습 가이드](resources/study-guide.md) 를, 정확한 증거와 제한 사항은
[검증 기록](examples/VALIDATION.md) 을 참고하세요.

> 📌 **Foundry GA 업데이트 (2026-11-09):** 의 **`microsoft.foundry` 1.0 번들이 정식 출시되었습니다**, 2026년 [11월 5일](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)에 발표되었습니다. 이를 사용하고 **`azd >= 1.37.0`** 다음을 사용해 설치하세요. `azd ext install microsoft.foundry`설정, 로컬 테스트 및 배포 방법은 [호스팅 에이전트 안내](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 를 따르세요. 이 업데이트는 게시된 지침을 바탕으로 하며 실제 Azure 배포를 통해 확인된 내용은 아닙니다. 번들의 GA가 모든 선택적 기능, 확장 또는 SDK의 정식 출시를 의미하지는 않습니다.

Azure Developer CLI는 지원되는 호스트, 템플릿 및 확장을 통해 웹 앱, API, AI 에이전트 등 다양한 애플리케이션 유형을 지원합니다.

이것이 여러분에게 어떤 의미인지 살펴보겠습니다:

- **Foundry 개발용 GA 번들입니다..** `microsoft.foundry` 에이전트, 프로젝트, Agent Inspector를 포함한 7개의 핵심 확장을 설치합니다. 에이전트 코드와 배포 설정은 함께 `azure.yaml`.
- **로컬에서 테스트한 다음 코드를 배포하세요..** 을 사용하고 `azd ai agent init --deploy-mode code`, `azd provision`및 `azd ai agent run` 을 사용해 로컬 요청과 응답을 검사하세요. 그런 다음 `azd deploy` 을 사용하면 로컬 컨테이너 빌드 없이 Foundry에서 원격 빌드를 수행할 수 있습니다.
- **품질은 별도로 측정하세요..** 을 설치해 **`azure.ai.evaluations`** 을 위한 `azd ai eval generate`, `init`및 `run start`를 사용하세요. 이 항목은 번들에 포함되지 않습니다. 검토된 데이터 세트와 루브릭을 코드와 함께 보관하세요. 이전 프로젝트는 [평가 및 최적화 마이그레이션 가이드](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **를 따르세요. CI에서 구성을 재사용하세요./CD.** 성공적으로 `azd up`한 후 `azd pipeline config`를 사용해 파이프라인을 구성하세요. 실행기에서 번들을 설치하고 생성된 인증 및 환경 설정을 유지하세요.
- **일상적인 기본 작업도 더 편리해졌습니다..** 최근 릴리스에서는 `azd init` 멱등성을 갖추어 (안전하게 다시 실행할 수 있게 했고)오래된 토큰을 자동으로 `azd auth login` 정리하도록 했으며 친절한 `azd tool` 최초 실행 설정 프롬프트를 추가했습니다.
- **핵심 워크플로는 바뀌지 않았습니다..** 할 일 앱, 마이크로서비스, 다중 에이전트 AI 솔루션 중 무엇을 배포하든 명령은 동일합니다.

> **Aspire 사용자 참고 사항::** Microsoft는 이제 제품을 간단히 **Aspire** ((이전 명칭 ".NET Aspire"))라고 부릅니다. azd의 Aspire 지원은 그대로이며 이름만 변경되었습니다.

이전에 azd를 사용해 봤다면 AI 지원은 별도의 도구나 고급 과정이 아니라 자연스러운 확장 기능입니다. 처음 시작하는 경우에는 모든 작업에 적용되는 하나의 워크플로를 배우게 됩니다.

---

## 🚀 Azure Developer CLI란 (azd)?

**Azure Developer CLI (azd)** 는 Azure에 애플리케이션을 간편하게 배포할 수 있도록 해 주는 개발자 친화적인 명령줄 도구입니다. 수십 개의 Azure 리소스를 수동으로 만들고 연결하는 대신, 단일 명령으로 애플리케이션 전체를 배포할 수 있습니다.

### 의 마법 `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

템플릿은 애플리케이션 및 인프라 구성을 제공합니다. 배포를 성공적으로 수행하려면 여전히 지원되는 서비스와/모델, 충분한 할당량 및 권한, 올바른 입력값, 배포된 애플리케이션의 검증이 필요합니다. `azd up` 템플릿이 자동으로 보안, 규정 준수 또는 프로덕션 준비 상태를 갖추게 해 주는 것은 아닙니다.

---

## ❓ Azure Developer CLI와 Azure CLI: 무엇이 다를까요?

초보자가 가장 자주 묻는 질문입니다. 간단히 답하면 다음과 같습니다:

| 기능 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>목적</strong> | 개별 Azure 리소스 관리 | 전체 애플리케이션 배포 |
| <strong>관점</strong> | 인프라 중심 | 애플리케이션 중심 |
| <strong>예시</strong> | `az webapp create --name myapp...` | `azd up` |
| **학습 곡선** | Azure 서비스에 대한 지식 필요 | 앱만 알면 됨 |
| **적합한 대상** | DevOps, 인프라 | 개발자, 프로토타이핑 |

### 간단한 비유

- **Azure CLI** 는 집을 짓는 데 필요한 망치, 톱, 못 같은 모든 도구를 갖춘 것과 같습니다. 무엇이든 지을 수 있지만 건축 지식이 필요합니다.
- **Azure Developer CLI** 는 시공업자를 고용하는 것과 같습니다. 원하는 것을 설명하면 시공업자가 대신 지어 줍니다.

### 각 도구를 사용할 때

| 상황 | 사용할 도구 |
|----------|----------|
| "웹 앱을 빠르게 배포하고 싶습니다" | `azd up` |
| "스토리지 계정만 만들고 싶습니다" | `az storage account create` |
| "완전한 AI 애플리케이션을 만들고 있습니다" | `azd init --template azure-search-openai-demo` |
| "특정 Azure 리소스를 디버그해야 합니다" | `az resource show` |
| "구성된 프로덕션 환경에 배포하고 싶습니다" | 배포하기 전에 구성, 액세스, 비용 및 운영 관련 조건을 검토하세요. `azd up --environment production` |

### 함께 사용할 수 있습니다!

AZD와 Azure CLI는 인증 및 구성이 서로 다릅니다. AZD에는 `azd auth login` 를 사용하고 `az login` 훅이나 진단 명령에서 Azure CLI가 명시적으로 필요한 경우에는 이를 사용하세요. 두 도구를 함께 사용할 수 있습니다:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## Awesome AZD에서 템플릿 찾기

처음부터 시작하지 마세요! **Awesome AZD** 는 바로 배포할 수 있는 템플릿을 모아 둔 커뮤니티 컬렉션입니다:

| 리소스 | 설명 |
|----------|-------------|
| 🔗 [**Awesome AZD 갤러리**](https://azure.github.io/awesome-azd/) | 클릭 한 번으로 배포할 수 있는 200개 이상의 템플릿을 둘러보세요 |
| 🔗 [**템플릿 제출**](https://github.com/Azure/awesome-azd/issues) | 나만의 템플릿을 커뮤니티에 기여하세요 |
| 🔗 [**GitHub 리포지토리**](https://github.com/Azure/awesome-azd) | 스타를 누르고 소스 코드를 살펴보세요 |

### Awesome AZD의 인기 AI 템플릿

각 템플릿은 비어 있는 별도의 디렉터리에서 선택하세요. 아래 명령은 서로 대안입니다. 끝에 붙는 `.` 는 해당 디렉터리를 초기화합니다.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 시작하기: 3단계

시작하기 전에 배포할 템플릿에 맞춰 컴퓨터가 준비되었는지 확인하세요:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

필수 확인 항목에 실패하면 먼저 문제를 해결한 다음 빠른 시작을 진행하세요.

### 1단계: AZD 설치 (2분)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### 2단계: AZD 인증

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

필요한 항목이 무엇인지 확실하지 않다면 다음에서 전체 설정 과정을 확인하세요: [설치 및 설정](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3단계: 첫 번째 앱 배포

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

예상 결과: HTTP 200 및 `"status": "healthy"`배포 완료 메시지
만으로는 애플리케이션이 작동한다는 증거가 되지 않습니다. 이전 `todo-nodejs-mongo`
템플릿은 보관 처리되었습니다. 이 빠른 시작에는 유지 관리되는 로컬 샘플을 사용하세요.

### 정리 (잊지 마세요!)

```bash
# Review the resources before confirming their removal
azd down
```

선택한 샘플 디렉터리에서 정리를 실행하고, 확인하기 전에 정확한 환경
과 리소스 그룹을 검토하세요. Azure에서 제거되었는지 확인하세요. 삭제 요청을 제출했다고 해서
삭제가 완료된 것은 아닙니다. 재사용된 Foundry 리소스와 retail ARM
배포는 별도로 [정리 여부를 검토해야 합니다](examples/README.md#cleanup).
자격 증명, 비공개 계정/리소스 식별자 및 환경 덤프를
커밋, 이슈, 풀 리퀘스트에 포함하지 마세요.

---

## 📚 이 과정 활용 방법

이 과정은 **단계별 학습** 을 위해 설계되었습니다. 편한 지점에서 시작해 차근차근 진행하세요:

| 경험 수준 | 여기서 시작 |
|-----------------|------------|
| **Azure를 처음 사용하는 경우** | [1장: 기초](#-chapter-1-foundation--quick-start) |
| **Azure는 알지만 AZD는 처음인 경우** | [1장: 기초](#-chapter-1-foundation--quick-start) |
| **AI 앱을 배포하고 싶은 경우** | [2장: AI 우선 개발](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **실습을 원하는 경우** | [🎓 대화형 워크숍](workshop/README.md) - 3~4시간의 안내형 실습 |
| **프로덕션 패턴이 필요한 경우** | [8장: 프로덕션 및 엔터프라이즈](#-chapter-8-production--enterprise-patterns) |

### 빠른 설정

1. **이 리포지토리 포크하기**: [![GitHub 포크](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>복제하기</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **도움 받기**: [Azure Discord 커뮤니티](https://discord.com/invite/ByRwuEEgH4)

> **로컬에 복제하고 싶으신가요??**

> 이 리포지토리에는 50개 이상의 언어 번역이 포함되어 있어 다운로드 크기가 크게 늘어납니다. 번역 파일 없이 복제하려면 sparse checkout을 사용하세요:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> 이렇게 하면 훨씬 빠르게 다운로드하면서 과정을 완료하는 데 필요한 모든 항목을 받을 수 있습니다.


## 과정 개요

Azure Developer CLI (azd) 를 단계별 학습에 맞춰 구성된 챕터를 통해 마스터하세요. **Microsoft Foundry 통합을 활용한 AI 애플리케이션 배포에 특히 중점을 둡니다..**

### 현대 개발자에게 이 과정이 필수적인 이유

AI 워크로드를 배포하는 개발자에게는 일반적으로 다음과 같은 지침이 필요합니다:
- 복잡한 다중 서비스 AI 아키텍처
- 프로덕션 AI 배포 모범 사례  
- Azure AI 서비스 통합 및 구성
- AI 워크로드 비용 최적화
- AI 관련 배포 문제 해결

### 학습 목표

이 체계적인 과정을 완료하면 다음을 수행할 수 있습니다:
- **AZD 기본 사항 마스터하기**: 핵심 개념, 설치 및 구성
- **AI 애플리케이션 배포**: Microsoft Foundry 서비스와 AZD 사용
- **코드형 인프라 구현**: Bicep 템플릿으로 Azure 리소스 관리
- **배포 문제 해결**: 일반적인 문제 해결 및 디버깅
- **프로덕션에 맞게 최적화**: 보안, 확장, 모니터링 및 비용 관리
- **다중 에이전트 솔루션 구축**: 복잡한 AI 아키텍처 배포

## 시작하기 전에: 계정, 액세스 및 전제 조건

1장을 시작하기 전에 다음 준비가 되어 있는지 확인하세요. 이 가이드의 뒷부분에 나오는 설치 단계는 이러한 기본 사항을 이미 처리했다고 가정합니다.

- **Azure 구독**: 회사 계정이나 개인 계정의 기존 구독을 사용하거나, 시작을 위해 [무료 체험](https://aka.ms/azurefreetrial) 을 만들 수 있습니다.
- **Azure 리소스를 만들 수 있는 권한**: 대부분의 실습에는 최소한 대상 구독 또는 리소스 그룹에 대한 <strong>기여자</strong> 액세스 권한이 있어야 합니다. 일부 챕터에서는 리소스 그룹, 관리 ID 및 RBAC 할당을 만들 수 있다고 가정할 수도 있습니다.
- [**GitHub 계정**](https://github.com): 리포지토리를 포크하고, 직접 변경 사항을 추적하며, 워크숍에서 GitHub Codespaces를 사용하는 데 유용합니다.
- **템플릿 런타임 사전 요구 사항**: 일부 템플릿에는 Node.js, Python, Java 또는 Docker와 같은 로컬 도구가 필요합니다. 누락된 도구를 미리 확인할 수 있도록 시작 전에 설정 검증기를 실행하세요.
- **기본적인 터미널 사용 경험**: 전문가일 필요는 없지만 다음과 같은 명령을 실행하는 데 익숙해야 합니다 `git clone`, `azd auth login`및 `azd up`.

> **엔터프라이즈 구독 사용?**
> Azure 환경을 관리자가 관리하는 경우, 사용할 구독 또는 리소스 그룹에 리소스를 배포할 수 있는지 미리 확인하세요. 그렇지 않다면 시작하기 전에 샌드박스 구독이나 기여자 액세스 권한을 요청하세요.

> **Azure를 처음 사용하는 경우?**
> 다음에서 개인 Azure 체험 구독 또는 종량제 구독으로 시작하세요 https://aka.ms/azurefreetrial 그러면 테넌트 수준의 승인을 기다리지 않고 실습을 처음부터 끝까지 완료할 수 있습니다.

## 🗺️ 과정 안내: 챕터별 빠른 탐색

각 챕터에는 학습 목표, 빠른 시작 및 실습이 담긴 전용 README가 있습니다:

| 챕터 | 주제 | 강의 | 소요 시간 | 난이도 |
|---------|-------|---------|----------|------------|
| **[1장: 기초](docs/chapter-01-foundation/README.md)** | 시작하기 | [AZD 기본 사항](docs/chapter-01-foundation/azd-basics.md) &#124; [설치](docs/chapter-01-foundation/installation.md) &#124; [첫 프로젝트](docs/chapter-01-foundation/first-project.md) | 30~45분 | ⭐ |
| **[2장: AI 개발](docs/chapter-02-ai-development/README.md)** | AI 우선 앱 | [Foundry 통합](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI 에이전트](docs/chapter-02-ai-development/agents.md) &#124; [모델 배포](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [워크숍](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1~2시간 | ⭐⭐ |
| **[3장: 구성](docs/chapter-03-configuration/README.md)** | 인증 및 보안 | [구성](docs/chapter-03-configuration/configuration.md) &#124; [인증 및 보안](docs/chapter-03-configuration/authsecurity.md) | 45~60분 | ⭐⭐ |
| **[4장: 인프라](docs/chapter-04-infrastructure/README.md)** | IaC 및 배포 | [배포 가이드](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [프로비저닝](docs/chapter-04-infrastructure/provisioning.md) | 1~1.5시간 | ⭐⭐⭐ |
| **[5장: 다중 에이전트](docs/chapter-05-multi-agent/README.md)** | AI 에이전트 솔루션 | [리테일 시나리오](examples/retail-scenario.md) &#124; [오케스트레이션 패턴](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2~3시간 | ⭐⭐⭐⭐ |
| **[6장: 배포 전](docs/chapter-06-pre-deployment/README.md)** | 계획 및 검증 | [사전 점검](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [용량 계획](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU 선택](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1시간 | ⭐⭐ |
| **[7장: 문제 해결](docs/chapter-07-troubleshooting/README.md)** | 디버그 및 수정 | [일반적인 문제](docs/chapter-07-troubleshooting/common-issues.md) &#124; [디버깅](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI 문제](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1~1.5시간 | ⭐⭐ |
| **[8장: 프로덕션](docs/chapter-08-production/README.md)** | 엔터프라이즈 패턴 | [프로덕션 모범 사례](docs/chapter-08-production/production-ai-practices.md) | 2~3시간 | ⭐⭐⭐⭐ |
| **[🎓 워크숍](workshop/README.md)** | 실습 | [소개](workshop/docs/instructions/0-Introduction.md) &#124; [선택](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [검증](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [분해](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [구성](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [사용자 지정](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [해체](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [마무리](workshop/docs/instructions/7-Wrap-up.md) | 3~4시간 | ⭐⭐ |

**총 과정 소요 시간:** ~10~14시간 | **기술 숙련도 향상:** 초보자 → 프로덕션 배포 준비 완료

---

## 📚 학습 챕터

*경험 수준과 목표에 따라 학습 경로를 선택하세요*

### 🚀 1장: 기초 및 빠른 시작
**사전 요구 사항**: Azure 구독, 기본적인 명령줄 사용 지식  
**소요 시간**: 30~45분  
<strong>난이도</strong>: ⭐

#### 배울 내용
- Azure Developer CLI 기본 사항 이해
- 사용 중인 플랫폼에 AZD 설치
- 첫 배포 성공

#### 학습 자료
- **🎯 여기서 시작**: [Azure Developer CLI란?](#-what-is-azure-developer-cli-azd)
- **📖 이론**: [AZD 기본 사항](docs/chapter-01-foundation/azd-basics.md) - 핵심 개념 및 용어
- **⚙️ 설정**: [설치 및 설정](docs/chapter-01-foundation/installation.md) - 플랫폼별 가이드
- **🛠️ 실습**: [첫 프로젝트](docs/chapter-01-foundation/first-project.md) - 단계별 튜토리얼
- **📋 빠른 참조**: [명령어 요약표](resources/cheat-sheet.md)

#### 실습 과제
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 챕터 학습 성과**: AZD를 사용해 간단한 웹 애플리케이션을 Azure에 성공적으로 배포

**✅ 성공 여부 확인:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 소요 시간:** 30~45분  
**📈 학습 후 숙련도:** 기본 애플리케이션을 독립적으로 배포할 수 있음

---

### 🤖 2장: AI 우선 개발 (AI 개발자에게 권장)
**사전 요구 사항**: 1장 완료  
**소요 시간**: 1~2시간  
<strong>난이도</strong>: ⭐⭐

#### 배울 내용
- AZD와 Microsoft Foundry 통합
- AI 기반 애플리케이션 배포
- AI 서비스 구성 이해

#### 학습 자료
- **🎯 여기서 시작**: [Microsoft Foundry 통합](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI 에이전트**: [AI 에이전트 가이드](docs/chapter-02-ai-development/agents.md) - AZD로 지능형 에이전트 배포
- **📖 패턴**: [AI 모델 배포](docs/chapter-02-ai-development/ai-model-deployment.md) - AI 모델 배포 및 관리
- **🛠️ 워크숍**: [AI 워크숍 실습](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI 솔루션을 AZD에 사용할 수 있도록 준비
- **🎥 대화형 가이드**: [워크숍 자료](workshop/README.md) - MkDocs를 활용한 브라우저 기반 학습 * DevContainer 환경
- **📋 템플릿**: [Microsoft Foundry 템플릿](#featured-microsoft-foundry-templates)
- **📝 예제**: [AZD 배포 예제](examples/README.md)

#### 실습 과제
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 챕터 학습 성과**: RAG 기능을 갖춘 AI 기반 채팅 애플리케이션 배포 및 구성

**✅ 성공 여부 확인:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 소요 시간:** 1~2시간  
**📈 학습 후 숙련도:** AI 학습 애플리케이션을 배포하고 추가적인 프로덕션 준비 요건을 파악할 수 있음
**💰 비용 고려:** 파악 $80-150/개발 비용/월, $300-3500/프로덕션 비용/월

#### 💰 AI 배포 비용 고려 사항

**개발 환경 (예상 비용 $80-150/개월):**
- Microsoft Foundry 모델 (종량제): $0-50/개월 (토큰 사용량 기준)
- AI Search (기본 계층): $75/개월
- Container Apps (사용량 기반): $0-20/개월
- 스토리지 (표준): $1-5/개월

**프로덕션 환경 (예상 비용 $300-3,500+/개월):**
- Microsoft Foundry 모델 (일관된 성능을 위한 PTU): $3,000+/개월 또는 사용량이 많은 경우 종량제
- AI Search (표준 계층): $250/개월
- Container Apps (전용): $50-100/개월
- Application Insights: $5-50/개월
- 스토리지 (프리미엄): $10-50/개월

**💡 비용 최적화 팁:**
- 모델 추론 가격과 계정별 크레딧을 확인하세요. Azure OpenAI에는 월 50,000토큰의 보편적인 무료 사용량이 제공되지 않습니다
- 실행 `azd down` 더 이상 필요하지 않을 때 선택한 환경을 검토한 뒤 리소스를 삭제하려면
- 사용량 기반 요금으로 시작하고, 프로덕션에서만 PTU로 업그레이드하세요
- 사용 `azd provision --preview` 계획된 인프라를 검사한 다음 Azure 가격 계산기로 생성된 리소스의 가격을 산정하세요
- 자동 크기 조정을 활성화하여 실제 사용량에 대해서만 비용을 지불하세요

**비용 모니터링:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 3장: 구성 및 인증
**사전 요구 사항**: 1장 완료  
**소요 시간**: 45~60분  
<strong>난이도</strong>: ⭐⭐

#### 배울 내용
- 환경 구성 및 관리
- 인증 및 보안 모범 사례
- 리소스 이름 지정 및 구성

#### 학습 자료
- **📖 구성**: [구성 가이드](docs/chapter-03-configuration/configuration.md) - 환경 설정
- **🔐 보안**: [인증 패턴 및 관리 ID](docs/chapter-03-configuration/authsecurity.md) - 인증 패턴
- **📝 예제**: [데이터베이스 앱 예제](examples/database-app/README.md) - AZD 데이터베이스 예제

#### 실습
- 여러 환경 구성 (dev, staging, prod)
- 관리 ID 인증 설정
- 환경별 구성 구현

**💡 장 마무리**: 적절한 인증 및 보안을 적용해 여러 환경 관리

---

### 🏗️ 4장: 코드형 인프라 및 배포
**선수 조건**: 1~3장 완료  
**소요 시간**: 1~1.5시간  
<strong>난이도</strong>: ⭐⭐⭐

#### 배울 내용
- 고급 배포 패턴
- Bicep를 사용한 코드형 인프라
- 리소스 프로비저닝 전략

#### 학습 자료
- **📖 배포**: [배포 가이드](docs/chapter-04-infrastructure/deployment-guide.md) - 전체 워크플로
- **🏗프로비저닝**: [리소스 프로비저닝](docs/chapter-04-infrastructure/provisioning.md) - Azure 리소스 관리
- **📝 예제**: [컨테이너 앱 예제](../../examples/container-app) - 컨테이너화된 배포

#### 실습
- 사용자 지정 Bicep 템플릿 만들기
- 다중 서비스 애플리케이션 배포
- 블루-그린 배포 전략 구현

**💡 장 마무리**: 사용자 지정 인프라 템플릿으로 복잡한 다중 서비스 애플리케이션 배포

---

### 🎯 5장: 다중 에이전트 AI 솔루션 (고급)
**선수 조건**: 1~2장 완료  
**소요 시간**: 2~3시간  
<strong>난이도</strong>: ⭐⭐⭐⭐

#### 배울 내용
- 다중 에이전트 아키텍처 패턴
- 에이전트 오케스트레이션 및 조정
- 프로덕션 환경에 적합한 AI 배포

#### 학습 자료
- **🤖 주요 설계**: [소매업 다중 에이전트 솔루션](examples/retail-scenario.md) - 아키텍처 청사진이며 완성된 애플리케이션은 아님
- **🛠ARM 템플릿**: [ARM 템플릿 패키지](../../examples/retail-multiagent-arm-template) - 인프라 기본 구조이며, 선수 조건과 누락된 애플리케이션 구성 요소를 검토하세요
- **📖 아키텍처**: [다중 에이전트 조정 패턴](docs/chapter-06-pre-deployment/coordination-patterns.md) - 패턴

#### 실습
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 장 마무리**: 다중 에이전트 설계를 이해하고 인프라 기본 구조를 넘어 필요한 구현, 검증 및 운영 작업을 파악합니다

---

### 🔍 6장: 배포 전 검증 및 계획
**선수 조건**: 4장 완료  
**소요 시간**: 1시간  
<strong>난이도</strong>: ⭐⭐

#### 배울 내용
- 용량 계획 및 리소스 검증
- SKU 선택 전략
- 사전 점검 및 자동화

#### 학습 자료
- **📊 계획**: [용량 계획](docs/chapter-06-pre-deployment/capacity-planning.md) - 리소스 검증
- **💰 선택**: [SKU 선택](docs/chapter-06-pre-deployment/sku-selection.md) - 비용 효율적인 선택
- **✅ 검증**: [사전 점검](docs/chapter-06-pre-deployment/preflight-checks.md) - 자동화 스크립트

#### 실습
- 용량 검증 스크립트 실행
- 비용에 맞게 SKU 선택 최적화
- 자동화된 배포 전 점검 구현

**💡 장 마무리**: 배포를 실행하기 전에 검증하고 최적화합니다

---

### 🚨 7장: 문제 해결 및 디버깅
**선수 조건**: 배포 관련 장을 하나 이상 완료  
**소요 시간**: 1~1.5시간  
<strong>난이도</strong>: ⭐⭐

#### 배울 내용
- 체계적인 디버깅 접근법
- 일반적인 문제와 해결 방법
- AI 관련 문제 해결

#### 학습 자료
- **🔧 일반적인 문제**: [일반적인 문제](docs/chapter-07-troubleshooting/common-issues.md) - FAQ 및 해결 방법
- **🕵디버깅**: [디버깅 가이드](docs/chapter-07-troubleshooting/debugging.md) - 단계별 전략
- **🤖 AI 문제**: [AI 관련 문제 해결](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI 서비스 문제

#### 실습
- 배포 실패 진단
- 인증 문제 해결
- AI 서비스 연결 문제 디버깅

**💡 장 마무리**: 일반적인 배포 문제를 독립적으로 진단하고 해결합니다

---

### 🏢 8장: 프로덕션 및 엔터프라이즈 패턴
**선수 조건**: 1~4장 완료  
**소요 시간**: 2~3시간  
<strong>난이도</strong>: ⭐⭐⭐⭐

#### 배울 내용
- 프로덕션 배포 전략
- 엔터프라이즈 보안 패턴
- 모니터링 및 비용 최적화

#### 학습 자료
- **🏭 프로덕션**: [프로덕션 AI 모범 사례](docs/chapter-08-production/production-ai-practices.md) - 엔터프라이즈 패턴
- **📝 예제**: [마이크로서비스 예제](../../examples/microservices) - 복잡한 아키텍처
- **📊 모니터링**: [Application Insights 통합](docs/chapter-06-pre-deployment/application-insights.md) - 모니터링

#### 실습
- 엔터프라이즈 보안 패턴 구현
- 포괄적인 모니터링 설정
- 적절한 거버넌스를 적용해 프로덕션에 배포

**💡 장 마무리**: 프로덕션 기능을 모두 갖춘 엔터프라이즈급 애플리케이션 배포

---

## 🎓 워크숍 개요: 실습 중심 학습 경험

> **⚠워크숍 상태: 개발 진행 중**  
> 현재 워크숍 자료를 개발하고 다듬고 있습니다. 핵심 모듈은 작동하지만 일부 고급 섹션은 아직 완성되지 않았습니다. 모든 콘텐츠를 완성하기 위해 계속 작업하고 있습니다. [진행 상황 보기 →](workshop/README.md)

### 대화형 워크숍 자료
**브라우저 기반 도구와 안내형 실습을 활용하는 포괄적인 실습 학습**

워크숍 자료는 위의 장별 교육 과정을 보완하는 체계적인 대화형 학습 경험을 제공합니다. 자기 주도 학습과 강사 주도 세션 모두에 적합하도록 설계되었습니다.

#### 🛠️ 워크숍 기능
- **브라우저 기반 인터페이스**: 검색, 복사 및 테마 기능을 갖춘 MkDocs 기반 워크숍 전체
- **GitHub Codespaces 통합**: 클릭 한 번으로 개발 환경 설정
- **체계적인 학습 경로**: 8개 모듈의 안내형 실습 (총 3~4시간)
- **점진적 방법론**: 소개 → 선택 → 검증 → 구조 분석 → 구성 → 사용자 지정 → 정리 → 마무리
- **대화형 DevContainer 환경**: 사전 구성된 도구 및 종속성

#### 📚 워크숍 모듈 구성
워크숍은 다음과 같은 **8개 모듈의 점진적 방법론** 을 따라 탐색부터 배포 숙련까지 안내합니다:

| 모듈 | 주제 | 실습 내용 | 소요 시간 |
|--------|-------|----------------|----------|
| **0. 소개** | 워크숍 개요 | 학습 목표, 선수 조건 및 워크숍 구성 이해 | 15분 |
| **1. 선택** | 템플릿 탐색 | AZD 템플릿을 살펴보고 시나리오에 적합한 AI 템플릿 선택 | 20분 |
| **2. 검증** | 배포 및 확인 | 다음 항목을 사용해 템플릿 배포 `azd up` 하고 인프라가 작동하는지 검증 | 30분 |
| **3. 구조 분석** | 구조 이해 | GitHub Copilot을 사용해 템플릿 아키텍처, Bicep 파일 및 코드 구성 살펴보기 | 30분 |
| **4. 구성** | azure.yaml 심층 분석 | 숙달 `azure.yaml` 구성, 수명 주기 후크 및 환경 변수 | 30분 |
| **5. 사용자 지정** | 내 환경에 맞게 조정 | AI Search, 추적 및 평가를 활성화하고 시나리오에 맞게 사용자 지정 | 45분 |
| **6. 정리** | 정리 | 다음을 사용해 리소스를 안전하게 프로비저닝 해제 `azd down --purge` | 15분 |
| **7. 마무리** | 다음 단계 | 성과와 핵심 개념을 검토하고 학습 여정 이어가기 | 15분 |

**워크숍 진행 순서:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 워크숍 시작하기
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 워크숍 학습 성과
워크숍을 완료하면 참가자는 다음을 할 수 있습니다:
- **프로덕션 AI 애플리케이션 배포**: AZD와 Microsoft Foundry 서비스를 사용합니다
- **다중 에이전트 아키텍처 숙달**: 협력하는 AI 에이전트 솔루션을 구현합니다
- **보안 모범 사례 구현**: 인증 및 액세스 제어를 구성합니다
- **규모에 맞게 최적화**: 비용 효율적이고 성능이 뛰어난 배포를 설계합니다
- **배포 문제 해결**: 일반적인 문제를 독립적으로 해결합니다

#### 📖 워크숍 자료
- **🎥 대화형 가이드**: [워크숍 자료](workshop/README.md) - 브라우저 기반 학습 환경
- **📋 모듈별 안내**:
  - [0. 소개](workshop/docs/instructions/0-Introduction.md) - 워크숍 개요 및 목표
  - [1. 선택](workshop/docs/instructions/1-Select-AI-Template.md) - AI 템플릿 찾기 및 선택
  - [2. 검증](workshop/docs/instructions/2-Validate-AI-Template.md) - 템플릿 배포 및 확인
  - [3. 구조 분석](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - 템플릿 아키텍처 살펴보기
  - [4. 구성](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml 숙달
  - [5. 사용자 지정](workshop/docs/instructions/5-Customize-AI-Template.md) - 시나리오에 맞게 사용자 지정
  - [6. 정리](workshop/docs/instructions/6-Teardown-Infrastructure.md) - 리소스 정리
  - [7. 마무리](workshop/docs/instructions/7-Wrap-up.md) - 검토 및 다음 단계
- **🛠AI 워크숍 실습실**: [AI 워크숍 실습실](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI 중심 실습
- **💡 빠른 시작**: [워크숍 설정 가이드](workshop/README.md#browser-based-guide) - 환경 구성

**적합한 대상**: 기업 교육, 대학 강의, 자기 주도 학습 및 개발자 부트캠프.

---

## 📖 심층 분석: AZD 기능

기본 기능 외에도 AZD는 프로덕션 배포를 위한 강력한 기능을 제공합니다:

- **템플릿 기반 배포** - 일반적인 애플리케이션 패턴에 사전 제작된 템플릿 사용
- **코드형 인프라** - Bicep 또는 Terraform을 사용해 Azure 리소스 관리  
- **통합 워크플로** - 애플리케이션을 원활하게 프로비저닝, 배포 및 모니터링
- **개발자 친화적** - 개발자 생산성과 경험을 최적화

### **AZD + Microsoft Foundry: AI 배포에 최적**

**AI 솔루션에 AZD를 사용하는 이유?** AZD는 AI 개발자가 마주하는 주요 과제를 해결합니다:

- **AI 지원 템플릿** - Microsoft Foundry 모델, Azure AI Services 및 ML 워크로드에 맞게 사전 구성된 템플릿
- **안전한 AI 배포** - AI 서비스, API 키 및 모델 엔드포인트를 위한 기본 제공 보안 패턴  
- **프로덕션 AI 패턴** - 확장 가능하고 비용 효율적인 AI 애플리케이션 배포를 위한 모범 사례
- **엔드투엔드 AI 워크플로** - 모델 개발부터 적절한 모니터링을 갖춘 프로덕션 배포까지
- **비용 최적화** - AI 워크로드를 위한 지능형 리소스 할당 및 확장 전략
- **Microsoft Foundry 통합** - Microsoft Foundry 모델 카탈로그 및 엔드포인트에 원활하게 연결

---

## 🎯 템플릿 및 예제 라이브러리

### 추천: Microsoft Foundry 템플릿
**AI 애플리케이션을 배포한다면 여기서 시작하세요!**

> **참고:** 이 템플릿은 다양한 AI 패턴을 보여 줍니다. 일부는 외부 Azure Samples이고 나머지는 로컬 구현입니다.

| 템플릿 | 장 | 난이도 | 서비스 | 유형 |
|----------|---------|------------|----------|------|
| [**AI 채팅 시작하기**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 2장 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 외부 |
| [**AI 에이전트 시작하기**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2장 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 외부 |
| [**Azure Search + OpenAI 데모**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2장 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (기본값) + Storage | 외부 |
| [**OpenAI 채팅 앱 빠른 시작**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2장 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 외부 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5장 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 외부 |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 8장 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 외부 |
| [**소매업 다중 에이전트 솔루션**](examples/retail-scenario.md) | 5장 | ⭐⭐⭐⭐ | 제안된 아키텍처 및 인프라 기본 구조; 애플리케이션 구현 필요 | **로컬 청사진** |

### 추천: 완전한 학습 시나리오
**각 장에 매핑된 학습 템플릿; 각 업스트림 프로젝트의 상태를 확인하세요**

다음 `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`및 `contoso-chat` 저장소는 **보관 처리되었습니다**
2026년 12월 10일에 확인했을 당시. 아래 링크는 과거 참고용이며
유지 관리되는 배포 권장 사항이 아닙니다. 사용하려면
[로컬 애플리케이션](examples/README.md) 또는 선수 조건을 검토한 활성 템플릿을 선택하세요
여기서는 외부 템플릿 중 프로덕션 준비가 완료되었다고 인증된 것이 없습니다.

| 템플릿 | 학습 장 | 난이도 | 핵심 학습 내용 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 챕터 2 | ⭐ | 기본 AI 배포 패턴 |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 챕터 2 | ⭐⭐ | Azure AI Search를 사용한 RAG 구현 |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 챕터 2 | ⭐⭐ | 에이전트 기반 채팅 및 샘플별 평가 테스트 |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 챕터 5 | ⭐⭐⭐ | 에이전트 프레임워크 및 함수 호출 |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 챕터 8 | ⭐⭐⭐ | 엔터프라이즈 AI 오케스트레이션 |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 챕터 5 | ⭐⭐⭐⭐ | Customer 및 Inventory 에이전트를 사용하는 다중 에이전트 아키텍처 |

### 예제를 통한 학습 유형

> **📌 로컬 예제와 외부 예제:**  
> **로컬 예제** (이 리포지토리에서) = 구현 상태 및 사전 요구 사항은 예제의 README를 확인하세요
> **외부 예제** (Azure 샘플) = 링크된 리포지토리를 복제하세요

#### 로컬 예제 (바로 사용 가능)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - ARM 인프라 스캐폴드가 포함된 아키텍처 청사진
  - Customer 및 Inventory 에이전트 역할 제안
  - 모니터링, 평가 및 애플리케이션 코드는 직접 구현하고 검증해야 합니다
  - 리소스 프로비저닝만으로는 작동하는 소매 애플리케이션이 만들어지지 않습니다

#### 로컬 예제 - 컨테이너 애플리케이션 (챕터 2~5)
**이 리포지토리의 포괄적인 컨테이너 배포 예제:**
- [**컨테이너 앱 예제**](examples/container-app/README.md) - 컨테이너화된 배포를 위한 완전한 가이드
  - [간단한 Flask API](../../examples/container-app/simple-flask-api) - 0으로 축소 가능한 기본 REST API
  - [마이크로서비스 아키텍처](../../examples/container-app/microservices) - 두 서비스로 구성된 학습용 샘플입니다. 프로덕션 강화 작업은 별도로 필요합니다
  - 빠른 시작, 프로덕션 및 고급 배포 패턴
  - 모니터링, 보안 및 비용 최적화 지침

#### 외부 예제 - 간단한 애플리케이션 (챕터 1~2)
**이전 참고 자료 및 현재 사용 가능한 컨테이너 예제 (사용 전에 상태를 확인하세요):**
- [간단한 웹 앱 - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 기본 배포 패턴
- [정적 웹 사이트 - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 정적 콘텐츠 배포
- [컨테이너 앱 - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API 배포

#### 외부 예제 - 데이터베이스 통합 (챕터 3~4)  
- [데이터베이스 앱 - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - 데이터베이스 연결 패턴
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - 서버리스 데이터 워크플로

#### 외부 예제 - 고급 패턴 (챕터 4~8)
- [Java 마이크로서비스](https://github.com/Azure-Samples/java-microservices-aca-lab) - 다중 서비스 아키텍처
- [Container Apps 작업](https://github.com/Azure-Samples/container-apps-jobs) - 백그라운드 처리  
- [엔터프라이즈 ML 파이프라인](https://github.com/Azure/mlops-v2) - MLOps 참고 패턴입니다. 바로 사용할 수 있는 AZD 템플릿은 아닙니다

### 외부 템플릿 모음
- [**공식 AZD 템플릿 갤러리**](https://azure.github.io/awesome-azd/) - 엄선된 공식 및 커뮤니티 템플릿 모음
- [**Azure Developer CLI 템플릿**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn 템플릿 문서
- [**예제 디렉터리**](examples/README.md) - 자세한 설명이 포함된 로컬 학습 예제

---

## 📚 학습 리소스 및 참고 자료

### 빠른 참고 자료
- [**명령어 요약표**](resources/cheat-sheet.md) - 챕터별로 정리한 필수 azd 명령
- [<strong>용어집</strong>](resources/glossary.md) - Azure 및 azd 용어  
- [**FAQ**](resources/faq.md) - 학습 챕터별로 정리한 자주 묻는 질문
- [**학습 가이드**](resources/study-guide.md) - 종합적인 연습 문제

### 실습 워크숍
- [**AI 워크숍 실습**](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI 솔루션을 AZD로 배포할 수 있도록 만드세요 (2~3시간)
- [**대화형 워크숍**](workshop/README.md) - MkDocs 및 GitHub Codespaces를 활용한 8개 모듈 안내형 실습
  - 진행 순서: 소개 → 선택 → 검증 → 분해 → 구성 → 사용자 지정 → 제거 → 마무리

### 외부 학습 리소스
- [Azure Developer CLI 문서](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 아키텍처 센터](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure 가격 계산기](https://azure.microsoft.com/pricing/calculator/)
- [Azure 상태](https://status.azure.com/)

### 편집기용 AI 에이전트 스킬
- [**skills.sh의 Microsoft Azure 스킬**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, 배포, 진단, 비용 최적화 등을 위한 37개의 공개 에이전트 스킬입니다. GitHub Copilot, Cursor, Claude Code 또는 지원되는 에이전트에 설치하세요:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 빠른 문제 해결 가이드

**초보자가 자주 겪는 문제와 즉각적인 해결 방법:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" 또는 "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" 또는 "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" 실행이 중간에 실패함</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" 또는 "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" 또는 이름 충돌</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ 템플릿 배포에 너무 오래 걸림</strong></summary>

**일반적인 대기 시간:**
- 간단한 웹 앱: 5~10분
- 데이터베이스가 있는 앱: 10~15분
- AI 애플리케이션: 15~25분 (OpenAI 프로비저닝은 느립니다)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" 또는 "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ 배포된 애플리케이션 URL을 찾을 수 없음</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 전체 문제 해결 리소스

- **일반적인 문제 가이드:** [자세한 해결 방법](docs/chapter-07-troubleshooting/common-issues.md)
- **AI 관련 문제:** [AI 문제 해결](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **디버깅 가이드:** [단계별 디버깅](docs/chapter-07-troubleshooting/debugging.md)
- **도움 받기:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 과정 수료 및 인증

### 진행 상황 추적
각 챕터를 학습하며 진행 상황을 추적하세요:

- [ ] **챕터 1**: 기초 및 빠른 시작 ✅
- [ ] **챕터 2**: AI 우선 개발 ✅  
- [ ] **챕터 3**: 구성 및 인증 ✅
- [ ] **챕터 4**: 코드형 인프라 및 배포 ✅
- [ ] **챕터 5**: 다중 에이전트 AI 솔루션 ✅
- [ ] **챕터 6**: 배포 전 검증 및 계획 ✅
- [ ] **챕터 7**: 문제 해결 및 디버깅 ✅
- [ ] **챕터 8**: 프로덕션 및 엔터프라이즈 패턴 ✅

### 학습 내용 확인
각 챕터를 완료한 후 다음 방법으로 지식을 확인하세요:
1. <strong>실습</strong>: 챕터의 배포 실습을 완료하세요
2. **지식 확인**: 해당 챕터의 FAQ 섹션을 살펴보세요
3. **커뮤니티 토론**: Azure Discord에서 경험을 공유하세요
4. **다음 챕터**: 다음 복잡도 수준으로 이동하세요

### 과정 수료 혜택
모든 챕터를 완료하면 다음과 같은 성과를 얻을 수 있습니다:
- **프로덕션 경험**: 실제 AI 애플리케이션을 Azure에 배포
- **전문 기술**: 엔터프라이즈급 배포 역량  
- **커뮤니티에서 인정받기**: Azure 개발자 커뮤니티의 적극적인 구성원
- **경력 발전**: 수요가 높은 AZD 및 AI 배포 전문 지식

---

## 🤝 커뮤니티 및 지원

### 도움 및 지원 받기
- **기술 문제**: [버그를 보고하고 기능을 요청하세요](https://github.com/microsoft/azd-for-beginners/issues)
- **학습 관련 질문**: [Microsoft Azure Discord 커뮤니티](https://discord.gg/microsoft-azure) 및 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI 관련 도움말**: 참여하기: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>문서</strong>: [Azure Developer CLI 공식 문서](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord 커뮤니티의 인사이트

**커뮤니티에서 논의되는 주제:**
- 다중 서비스 배포, 자격 증명 관리 및 프로덕션 준비
- AI 관련 템플릿, 문제 해결 가이드 및 모범 사례

**커뮤니티에 참여하여 다음을 할 수 있습니다:**
- AZD + AI 경험을 공유하고 도움을 받으세요
- 새 AI 템플릿의 얼리 프리뷰에 액세스하세요
- AI 배포 모범 사례에 기여하세요
- 향후 AI + AZD 기능 개발에 의견을 반영하세요

### 과정에 기여하기
기여를 환영합니다! 다음 내용을 자세히 알아보려면 [기여 가이드](CONTRIBUTING.md) 를 읽어 주세요:
- **콘텐츠 개선**: 기존 챕터와 예제를 개선하세요
- **새 예제**: 실제 시나리오와 템플릿을 추가하세요  
- <strong>번역</strong>: 다국어 지원을 유지하는 데 도움을 주세요
- **버그 보고**: 정확성과 명확성을 높이세요
- **커뮤니티 표준**: 포용적인 커뮤니티 지침을 준수하세요

---

## 📄 과정 정보

### 라이선스
이 프로젝트는 MIT License에 따라 사용이 허가됩니다. 자세한 내용은 [LICENSE](../../LICENSE) 파일을 참조하세요.

### 관련 Microsoft 학습 리소스

저희 팀은 다른 포괄적인 학습 과정도 제공합니다:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![초보자를 위한 LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![초보자를 위한 LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![초보자를 위한 LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 에이전트
[![초보자를 위한 AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 AI 에이전트](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 생성형 AI 시리즈
[![초보자를 위한 생성형 AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 핵심 학습
[![초보자를 위한 ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 데이터 과학](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 사이버 보안](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![초보자를 위한 웹 개발](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 XR 개발](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 시리즈
[![AI 페어 프로그래밍을 위한 Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C용 Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ 학습 과정 탐색

**🚀 학습을 시작할 준비가 되셨나요?**

<strong>초보자</strong>: 다음 장부터 시작하세요 [1장: 기초 및 빠른 시작](#-chapter-1-foundation--quick-start)  
**AI 개발자**: 다음으로 이동 [2장: AI 우선 개발](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**숙련된 개발자**: 다음부터 시작하세요 [3장: 구성 및 인증](#️-chapter-3-configuration--authentication)

**다음 단계**: [1장 시작 - AZD 기초](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->