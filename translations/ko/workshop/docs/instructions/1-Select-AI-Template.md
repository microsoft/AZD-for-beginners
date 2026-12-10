# 1. 템플릿 선택

> [!TIP]
> **이 모듈을 마치면 다음을 할 수 있습니다:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. 건축에 비유해 보기

최신 엔터프라이즈용 AI 애플리케이션을 _처음부터_ 만드는 일은 벅찰 수 있습니다. 마치 벽돌을 하나씩 쌓아 혼자 새집을 짓는 것과 조금 비슷합니다. 물론 할 수는 있습니다! 하지만 원하는 결과를 얻는 가장 효율적인 방법은 아닙니다! 

대신 기존 _설계도_, 에서 시작하고 건축가와 함께 개인의 요구 사항에 맞게 수정하는 경우가 많습니다. 지능형 애플리케이션을 만들 때도 바로 이 접근 방식을 취하면 됩니다. 먼저 문제 영역에 적합한 설계 아키텍처를 찾습니다. 그런 다음 솔루션 아키텍트와 협력해 특정 시나리오에 맞게 솔루션을 수정하고 개발합니다.

그렇다면 이러한 설계도는 어디서 찾을 수 있을까요? 그리고 설계도를 직접 수정하고 배포하는 방법을 알려줄 건축가는 어떻게 찾을 수 있을까요? 이 워크숍에서는 다음 세 가지 기술을 소개하며 이러한 질문에 답합니다:

1. [Azure Developer CLI](https://aka.ms/azd) - 로컬 개발에서 (빌드) 클라우드 배포까지 (출시).
1. [Microsoft Foundry 템플릿](https://ai.azure.com/templates) - AI 솔루션 아키텍처를 배포하는 데 필요한 샘플 코드, 인프라 및 구성 파일을 포함한 표준화된 오픈 소스 리포지토리입니다.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) - Azure 지식을 기반으로 코드베이스를 탐색하고 자연어로 변경 사항을 적용하도록 안내하는 코딩 에이전트입니다.

이러한 도구를 활용하면 이제 _적합한 템플릿을_ 찾고, _배포하고_ 제대로 작동하는지 확인한 다음, _수정해_ 특정 시나리오에 맞게 조정할 수 있습니다. 이제 어떻게 작동하는지 살펴보겠습니다.


---

## 2. Azure Developer CLI

는 [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (또는 `azd`) 은 IDE와 개발, CI/CD 및 DevOps 환경 전반에서 일관되게 사용할 수 있는 개발자 친화적인 명령어를 제공하여 코드에서 클라우드까지의 여정을 단축해 주는 오픈 소스 명령줄 도구입니다. (개발) 및 CI/CD (DevOps) 환경 전반에서 사용할 수 있습니다.

를 사용하면 `azd`배포 과정은 다음처럼 간단할 수 있습니다:

- `azd init` - 기존 AZD 템플릿에서 새 AI 프로젝트를 초기화합니다.
- `azd up` - 인프라를 프로비저닝하고 애플리케이션을 한 번에 배포합니다.
- `azd monitor` - 배포된 애플리케이션의 실시간 모니터링 및 진단 정보를 확인합니다.
- `azd pipeline config` - Azure 배포를 자동화하는 CI/CD 파이프라인을 설정합니다.

**🎯 | 실습**: <br/> 지금 현재 워크숍 환경에서 `azd` 명령줄 도구를 살펴보세요. GitHub Codespaces, 개발 컨테이너 또는 필수 구성 요소가 설치된 로컬 복제본을 사용할 수 있습니다. 먼저 다음 명령어를 입력해 도구로 할 수 있는 작업을 확인하세요:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/ko/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD 템플릿

이를 수행하려면 `azd` 에는 프로비저닝할 인프라, 적용할 구성 설정, 배포할 애플리케이션에 대한 정보가 필요합니다. 이때 [AZD 템플릿](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) 이 유용합니다. 

AZD 템플릿은 솔루션 아키텍처를 배포하는 데 필요한 샘플 코드와 인프라 및 구성 파일을 결합한 오픈 소스 리포지토리입니다.
템플릿에서는 _코드형 인프라_ (IaC) 방식을 사용해 템플릿의 리소스 정의와 구성 설정을 버전 관리할 수 있습니다 (앱 소스 코드처럼) 이를 통해 프로젝트 사용자가 재사용할 수 있고 일관된 워크플로를 만들 수 있습니다.

다음 시나리오를 위한 _자신의_ AZD 템플릿을 만들거나 재사용할 때는 다음 질문을 고려하세요:

1. 무엇을 만들고 있나요? → 해당 시나리오의 시작 코드가 포함된 템플릿이 있나요?
1. 솔루션 아키텍처는 어떻게 구성되어 있나요? → 필요한 리소스가 포함된 템플릿이 있나요?
1. 솔루션은 어떻게 배포하나요? → 다음을 고려하세요 `azd deploy` 사전/사후 처리 후크!
1. 어떻게 더 최적화할 수 있나요? → 기본 제공 모니터링 및 자동화 파이프라인을 고려하세요!

**🎯 | 실습**: <br/> 
를 방문해 [Awesome AZD](https://azure.github.io/awesome-azd/) 갤러리에서 필터를 사용해 현재 제공되는 250개 이상의 템플릿을 살펴보세요. 자신의 _시나리오_ 요구 사항에 맞는 템플릿을 찾아보세요.

![Code](../../../../../translated_images/ko/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI 앱 템플릿

AI 기반 애플리케이션을 위해 Microsoft는 다음을 포함하는 특수 템플릿을 제공합니다: **Microsoft Foundry** 및 **Foundry Agents**. 이 템플릿을 사용하면 지능적이고 프로덕션 환경에 바로 사용할 수 있는 애플리케이션을 더 빠르게 만들 수 있습니다.

### Microsoft Foundry 및 Foundry Agents 템플릿

아래에서 템플릿을 선택해 배포하세요. 각 템플릿은 [Awesome AZD](https://azure.github.io/awesome-azd/) 에서 사용할 수 있으며 단일 명령어로 초기화할 수 있습니다.

| 템플릿 | 설명 | 배포 명령어 |
|----------|-------------|----------------|
| **[RAG를 활용한 AI 채팅](https://github.com/Azure-Samples/azure-search-openai-demo)** | 검색 기반 채팅 애플리케이션 | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[AI 에이전트 시작하기](https://github.com/Azure-Samples/get-started-with-ai-agents)** | 에이전트 기반 채팅 애플리케이션. 이 워크숍에서 사용합니다 | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[AI 채팅 시작하기](https://github.com/Azure-Samples/get-started-with-ai-chat)** | AI 채팅 시작 템플릿 | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

다음은 대안 템플릿입니다. 각각의 빈 디렉터리에서 <strong>하나의</strong> 템플릿을 초기화하세요. 끝에 붙는 `.` 은 해당 디렉터리를 선택합니다. 최신 AZD 버전에서는 이 옵션을 생략하면 템플릿 이름의 하위 디렉터리가 생성됩니다. 초기화하면 프로젝트가 다운로드됩니다. `azd up` 는 필수 구성 요소, 리소스, 지역 지원 및 할당량을 검토한 후 요금이 발생하는 배포를 수행합니다.

### 빠른 시작

1. **템플릿 찾아보기**: 다음을 방문하세요: [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) 를 선택하고 `AI`, `Agents`를 기준으로 필터링하거나 `Microsoft Foundry`
2. **템플릿 선택**: 사용 사례에 맞는 템플릿을 선택합니다
3. <strong>초기화</strong>: 선택한 템플릿의 `azd init` 명령어를 실행합니다
4. <strong>배포</strong>: 를 실행해 `azd up` 프로비저닝 및 배포를 수행합니다

**🎯 | 실습**: <br/>
시나리오에 맞는 위 템플릿 중 하나를 선택하세요:

- **이 워크숍을 계속 진행하려면?** → **Get Started with AI Agents**
- **검색 기반 채팅을 만들려면?** → **AI Chat with RAG** 을 별도로 살펴보세요
- **다른 아키텍처가 필요하다면?** → 갤러리에서 검색하고 실제 리포지토리, 구현 상태 및 필수 구성 요소를 확인하세요

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **더 많은 템플릿 살펴보기**
> 에는 [Awesome AZD 갤러리](https://azure.github.io/awesome-azd/) 에 250개 이상의 템플릿이 있습니다. 필터를 사용해 언어, 프레임워크 및 Azure 서비스에 대한 구체적인 요구 사항에 맞는 템플릿을 찾아보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->