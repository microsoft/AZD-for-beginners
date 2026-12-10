# 2. 템플릿 검증

> 2026년 11월 4일에 AZD 1.37.2 및 현재 샘플을 기준으로 소스 지침을 검토했습니다. 스크린샷은 예시이며, 포털 탐색 경로, 템플릿 기본값, 서비스 이용 가능 여부는 변경될 수 있습니다. 이 검토에서는 Azure에 실제로 배포하지 않았습니다.

> [!TIP]
> **이 모듈을 마치면 다음을 수행할 수 있습니다:**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. 사전 요구 사항 확인

다음 [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) 는 템플릿의 구성, 인프라 및 코드를 사용해 애플리케이션 배포를 관리합니다. 설치된 버전을 확인하세요:

```bash
azd version
```

필요한 경우 [최신 설치/업데이트 지침](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) 을 따르세요. 검토한 샘플은 AZD를 선언합니다 `>=1.14.0`, 하지만 현재 지원되는 릴리스를 사용하는 것이 좋습니다. 선택 사항인 AI 확장에는 별도의 버전 요구 사항이 있습니다. 이 샘플의 일반 `azd up` 워크플로에는 agents 확장이 필요하지 않습니다.

프로비저닝하기 전에 샘플의 [Azure 계정 설정](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) 및 [배포 가이드](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md)를 읽어 보세요. 구독, 권한, 모델 가용성, 지역 할당량 및 예상 요금을 확인하세요. Azure 무료 계정으로 모든 필수 서비스에 액세스하거나 무료로 사용할 수 있는 것은 아닙니다.

## 2. 선택한 샘플 열기

모듈 1에서 초기화한 [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) 리포지토리를 사용하세요. 초기화하지 않았다면 다음 대안 중 하나를 선택하세요:

- 샘플용 [Codespace 열기](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- 샘플을 복제하고 로컬/dev-container 설정을 따르세요.
- 다음의 **빈 디렉터리**, 에서 실행하세요:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

기존 프로젝트 위에 두 번째 템플릿을 초기화하지 마세요. 이후 명령은 `azure.yaml`이 포함된 샘플 루트에서 실행하세요. 과정 리포지토리 루트에서 실행하면 안 됩니다.

이 샘플은 Container Apps에서 에이전트 기반 채팅 애플리케이션을 호스팅하고 지원 Foundry 리소스를 프로비저닝합니다. 오래된 스크린샷을 정확한 리소스 목록으로 간주하지 말고 현재 아키텍처와 선택적 서비스를 확인하세요.

![아키텍처 예시](../../../../../translated_images/ko/architecture.8cec470ec15c65c7.webp)

## 3. 신중하게 배포

```bash
azd auth login
azd up
```

프롬프트를 검토하세요:

1. 고유한 AZD 환경 이름을 선택합니다.
2. 처음 제시된 구독을 무조건 선택하지 말고 사용할 구독을 선택합니다.
3. 필수 모델에서 지원되는 지역을 선택합니다/버전/SKU 및 할당량을 확인합니다.
4. 프로비저닝, 배포 및 배포 후 후크의 출력을 읽습니다.

검토한 기본값에는 다음이 포함됩니다 `gpt-5-mini`, 버전 `2025-08-07`및 `GlobalStandard`입니다. 초기화한 템플릿과 [지원되는 모델/지역 조합을 확인하세요](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). 모든 상황에서 작동이 보장되는 지역은 없습니다.

배포 시간은 달라질 수 있습니다. 프로비저닝에 실패하면 오류를 보존하고 재시도하기 전에 원인을 해결하세요. 일반적인 문제 해결 단계로 배포를 삭제하거나 리소스를 영구 삭제하지 마세요.

## 4. 애플리케이션 검증

```bash
azd show
```

의 엔드포인트를 열거나 배포 리소스 그룹에서 Container App을 찾아 `api_and_frontend`Azure 포털 [에서 확인하세요](https://portal.azure.com/). 로그인이 필요한 경우 샘플의 액세스/인증 지침을 따르세요. 스모크 테스트를 통과시키려고 인증을 비활성화하지 마세요.

![애플리케이션 화면 예시](../../../../../translated_images/ko/03-test-application.471910da12c3038e.webp)

몇 가지 [샘플 질문](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- 일반적인 사실에 관한 질문.
- 샘플에 업로드된 문서에 답이 있어야 하는 질문.
- 해당 문서로는 답할 수 없는 질문.

UI가 로드되는지, API가 응답하는지, 검색이 예상 데이터를 사용하는지, 인용이 원본 콘텐츠와 일치하는지, 답할 수 없는 질문을 적절히 처리하는지 확인하세요. 성공적인 `azd up` 메시지만으로는 이러한 결과를 확인할 수 없습니다.

## 5. 배포된 에이전트 검사

에서 프로젝트를 여세요 [Foundry 포털](https://ai.azure.com/). 검토한 포털 흐름에서는 <strong>빌드</strong>, 를 선택한 다음 <strong>에이전트</strong>, 를 선택하고 샘플에서 만든 에이전트를 찾습니다. 탐색 메뉴의 레이블은 변경될 수 있습니다.

다음 사항을 기록하세요:

- 에이전트 이름 및 버전.
- 구성된 모델 배포.
- 실제 지침 및 활성화된 도구.
- 연결된 파일 또는 검색 인덱스와 설정의 정상 완료 여부.

검토한 샘플은 평가 테스트에서 다음 형식의 에이전트 식별자를 사용합니다 `agent_name:agent_version` . 이전 스크린샷에 나온 클래식 에이전트/스레드 식별자를 최신 API 워크플로에 복사하지 마세요.

업로드한 문서를 다음과 비교하세요 `src/files/` 초기화된 버전의 파일과 비교하세요. 이전 스크린샷에는 32개 파일이 표시되었지만, 현재 기본값도 반드시 그러리라는 보장은 없습니다. 샘플 고객/제품에 관한 답변은 실제 합성 원본 데이터를 기준으로 확인하고, 이 연습에 실제 고객 데이터를 업로드하지 마세요.

## 6. 플레이그라운드와 비교

Foundry에서 선택한 에이전트의 플레이그라운드를 열고 동일한 검색 질문을 하세요. 구성된 에이전트 버전, 도구, 인용 및 답변 품질을 배포된 애플리케이션과 비교하세요.

응답은 확률적이므로 문구가 완전히 일치하는지는 기준이 아닙니다. 결과가 크게 다르면 앱과 플레이그라운드가 동일한 프로젝트, 에이전트/버전 및 지식 소스를 대상으로 하는지 확인하세요.

## 7. 관찰 가능성의 사전 요구 사항 확인

샘플의 [관찰 가능성 가이드](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) 는 추적, 평가 및 레드팀 설정에 관한 기준 자료입니다.

검토한 인프라 기본값에서는 Application Insights가 활성화되어 있지만 **클라이언트 추적은 비활성화되어 있습니다** (`ENABLE_AZURE_MONITOR_TRACING=false`). 모니터링 리소스를 만들었다고 해서 애플리케이션에서 추적을 내보내고 있다는 뜻은 아닙니다. 모듈 5에서는 추적을 활성화하고 테스트 요청을 생성하는 방법을 다룹니다.

Container App의 애플리케이션 로그를 사용해 시작 오류와/API 오류를 조사하세요. Foundry에서 에이전트의 사용 가능한 추적 및 모니터링 보기를 확인하세요. 평가 항목이 표시되려면 관련 구성, 지원되는 평가기/지역 및 실제 요청이 필요합니다. 모든 실행에서 자동으로 표시되는 것은 아닙니다.

프롬프트/응답 콘텐츠 캡처는 개인정보 보호, 보존, 액세스 및 삭제 요구 사항을 검토하기 전까지 비활성화 상태로 두세요.

## 8. 환경 값 이해

AZD는 선택한 환경을 다음 위치에 저장합니다 `.azure/<environment-name>/`. 지속되는 입력 값과 배포 출력은 다음 명령으로 읽을 수 있습니다:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` 는 모든 값을 나열하며, 민감한 구성이 포함될 수 있습니다. 해당 출력을 공개 이슈나 로그에 붙여 넣지 마세요.

AZD는 명령을 실행할 때 선택한 환경을 사용합니다/후크에서 사용되며, 프로세스 환경 변수도 명령과 템플릿에 영향을 줄 수 있습니다. 하지만 이렇게 한다고 <strong>해서</strong> 상위 셸이나 별도로 시작한 모든 Python 프로세스로 값이 내보내지는 것은 아닙니다. 샘플의 [로컬 개발 지침](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

을 따르세요. 템플릿 기본값은 `infra/main.parameters.json` 에 명시적인 로컬 값으로 표시되지 않은 채 적용될 수 있습니다. 임의의 변수를 설정해도 템플릿에서 사용하지 않으면 인프라가 바뀌지 않습니다.

예를 들어 검토한 모델 기본값을 명시적으로 선택하려면 다음과 같이 합니다:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

먼저 호환성, 용량, 가용성 및 계획된 변경 사항을 검토하세요. 인프라 업데이트에는 프로비저닝이 필요합니다. `azd deploy` 만으로는 충분하지 않습니다. 지원되는 모델 변경에는 일반적으로 전체 애플리케이션을 해체할 필요가 없습니다.

`azd env refresh` 은 액세스 가능한 환경의 배포 출력을 가져옵니다. 모든 사용자 지정 입력을 복원하거나, 비밀을 동기화하거나, 구성 관리를 대체하지는 않습니다.

## 9. 기준 상태 기록

- [ ] 올바른 환경, 구독, 지역 및 모델을 확인했습니다.
- [ ] 프로비저닝, 배포 및 필수 설정 후크가 해결되지 않은 오류 없이 완료되었습니다.
- [ ] 애플리케이션 액세스, 채팅, 검색 및 인용을 확인했습니다.
- [ ] 에이전트/버전 및 지식 소스를 확인했습니다.
- [ ] 관찰 가능성의 사전 요구 사항과 남은 차단 요소를 기록했습니다.

다음으로 계속: [템플릿 분석](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->