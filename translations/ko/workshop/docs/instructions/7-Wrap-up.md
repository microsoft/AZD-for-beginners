# 7. 마무리 및 다음 단계

> [!TIP]
> **핵심 요점은 다음과 같습니다**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. 달성한 내용

축하합니다! 이 워크숍에서 다음을 성공적으로 수행했습니다:

| 모듈 | 성과 |
|:---|:---|
| **모듈 1** | Azure Developer CLI를 알아보고 AI 템플릿을 선택했습니다 |
| **모듈 2** | 완전한 AI 에이전트 솔루션을 배포하고 검증했습니다 |
| **모듈 3** | 템플릿을 분석해 아키텍처를 이해했습니다 |
| **모듈 4** | 살펴본 `azure.yaml` 구성 및 수명 주기 후크 |
| **모듈 5** | 자신의 시나리오에 맞게 템플릿을 사용자 지정했습니다 |
| **모듈 6** | 인프라를 안전하게 해체하고 리소스를 관리했습니다 |

---

## 2. 숙달한 주요 개념

### Azure Developer CLI (azd)
- `azd init` - 템플릿에서 프로젝트 초기화
- `azd up` - 한 번의 명령으로 프로비저닝 및 배포
- `azd env` - 환경 변수 관리
- `azd down` - 리소스를 안전하게 정리

### AZD 템플릿 구조
- `azure.yaml` - 구성 및 배포 후크
- `infra/` - Bicep 인프라를 코드로 관리
- `src/` - 애플리케이션 소스 코드
- `scripts/` - 자동화 및 설정 스크립트

### Microsoft Foundry 기능
- 지능형 도우미를 위한 AI Agent Service
- 지식 검색을 위한 File Search 및 Azure AI Search
- 기본 제공 추적, 모니터링 및 평가
- AI 안전성 검증을 위한 레드팀 테스트

---

## 3. 학습 여정 이어가기

### 다음 단계 추천

| 경로 | 리소스 | 소요 시간 |
|:---|:---|:---|
| **전체 과정** | [초보자를 위한 AZD 커리큘럼](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | 자기 주도 학습 |
| **다른 템플릿 사용해 보기** | [Microsoft Foundry 템플릿](https://ai.azure.com/templates) | 1~2시간 |
| **심층 학습** | [Azure Developer CLI 설명서](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | 지속 진행 |
| <strong>커뮤니티</strong> | [Azure Discord](https://aka.ms/foundry/discord) | 지금 참여하기! |

### 다음에 사용해 볼 추천 템플릿

1. **[AI 채팅 시작하기](https://github.com/Azure-Samples/get-started-with-ai-chat)** - 데이터 기반 기본 채팅
2. **[Azure Search OpenAI 데모](https://github.com/Azure-Samples/azure-search-openai-demo)** - 고급 RAG 패턴
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - 엔터프라이즈 리테일 시나리오

---

## 4. 워크숍 도전 과제

실력을 시험해 볼 준비가 되셨나요? 다음 도전 과제를 시도해 보세요:

| 도전 과제 | 설명 | 난이도 |
|:---|:---|:---|
| **1. 다중 에이전트 시나리오** | 다른 산업 분야에 맞게 배포 및 사용자 지정 (예: 의료, 금융) | ⭐⭐ |
| **2. 사용자 지정 지식 베이스** | 자신의 데이터 파일을 추가하고 사용자 지정 검색 인덱스 만들기 | ⭐⭐⭐ |
| **3. 프로덕션 배포** | CI 설정/GitHub Actions를 사용한 CD `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. 피드백 공유하기

여러분의 피드백은 이 워크숍을 개선하는 데 도움이 됩니다!

- **GitHub Issues**: [피드백 게시](https://github.com/microsoft/azd-for-beginners/issues) - 다음 태그 추가 `Workshop`
- **Discord**: 참여하기 [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - 다음 채널에 게시 `#get-help`
- <strong>기여</strong>: 풀 리퀘스트를 제출해 워크숍 개선에 도움을 주세요!

---

## 감사합니다! 🎉

AZD for AI Developers 워크숍을 완료해 주셔서 감사합니다. 이번 경험을 통해 Azure에서 AI 애플리케이션을 빌드하고 배포하는 데 필요한 기술과 자신감을 얻으셨기를 바랍니다.

**계속 만들고, 계속 배우며, Azure AI 개발자 커뮤니티에 오신 것을 환영합니다!**

---

| | |
|:---|:---|
| **📚 과정 홈** | [초보자를 위한 AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 설명서** | [Azure Developer CLI 문서](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI 템플릿** | [Microsoft Foundry 템플릿](https://ai.azure.com/templates) |
| **💬 커뮤니티** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->