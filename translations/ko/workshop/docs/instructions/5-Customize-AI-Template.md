# 5. 템플릿 사용자 지정

[!TIP]
> **이 모듈을 마치면 다음을 할 수 있습니다:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 기준 상태 설정

초기화된 [AI 에이전트 시작하기](https://github.com/Azure-Samples/get-started-with-ai-agents) 이전 모듈에서 사용한 리포지토리를 활용하세요. 변경하기 전에 템플릿 리비전, AZD 버전, 선택한 환경, 모델 배포, 작동이 확인된 샘플 질문을 기록해 두세요.

샘플은 에이전트를 기반으로 한 채팅 애플리케이션을 구현합니다. 환경 변수를 설정하거나 지침 파일을 추가로 저장하는 것만으로 **두 개의 에이전트로 구성된** 리테일 시스템이 되지는 않습니다. 에이전트, 도구 처리기, 라우팅, 권한 부여, 데이터 액세스를 추가하려면 애플리케이션 코드가 필요합니다.

Foundry에서 현재 배포된 에이전트의 지침과 도구를 살펴보세요. 사실 확인 질문, 검색 질문, 샘플 데이터로 답할 수 없는 질문을 각각 하나씩 테스트하세요. 유창한 응답이라고 해서 정확하다고 가정하지 말고, 실제 원본 문서를 바탕으로 인용을 확인하세요.

## 5.2 지식 검색 사용자 지정

템플릿은 파일 기반 검색과 선택적 Azure AI Search 통합을 지원합니다. 인덱싱 및 도구 구성은 [최신 AI Search 가이드](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) 를 따르세요.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

서비스를 활성화하는 것은 검색 작업의 일부일 뿐입니다. 자체 데이터를 업로드하기 전에 다음을 수행하세요.

1. 문서 사용 권한이 있는지 확인하고 민감한 정보를 제거하세요.
2. 해당 지역에서 지원되는 임베딩 모델을 선택하고, 호환되는 버전, 배포 유형, 벡터 차원을 설정하세요.
3. 샘플에 문서화된 절차에 따라 인덱스를 생성하고/채우세요.
4. 에이전트의 검색 도구가 해당 인덱스를 사용하도록 구성하세요.
5. 검색, 인용, 권한 부여, 관련 문서가 없는 경우의 동작을 테스트하세요.

차원과 재구축을 확인하지 않은 채 `text-embedding-3-small` 다른 임베딩 모델로 전환하지 마세요. 필요에 따라 벡터를/다시 인덱싱해야 합니다. 다음과 같은 이름이 `retail-products` 구현된 카탈로그나 액세스 제어 정책을 의미하는 것은 아닙니다.

## 5.3 추적 및 모니터링

샘플의 [관측성 가이드](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring)를 따르세요. 필요한 Application Insights 리소스와 연결이 이미 있는지 확인하세요. 인프라 설정을 변경하는 경우에는 `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

테스트 요청을 보낸 다음 Container App의 애플리케이션 로그와 Foundry의 에이전트 추적 보기를 살펴보세요. 지연 시간, 도구 호출, 오류, 요청과 추적 간의 상관관계를 확인하세요. 배포에 성공했다는 이유만으로 원격 분석이 연결되었다고 가정하지 마세요.

동의, 마스킹, 보존, 액세스 제어를 명시적으로 검토하지 않았다면 `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 비활성화 상태로 두세요. 일반 애플리케이션 로그가 무해해 보여도 추적에는 민감한 도구 인수나 문서 콘텐츠가 포함될 수 있습니다.

## 5.4 에이전트 평가

이제 샘플의 평가 진입점은 [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)이며, `evals/` 디렉터리가 아닙니다. 샘플 루트에서 문서화된 요구 사항을 충족하는 Python 환경을 사용하세요.

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

실행하기 전에 [평가 사전 요구 사항](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)을 완료하세요. 테스트는 선택한 `.azure/<environment>/.env`에서 구성을 불러오므로, 원하는 환경이 선택되어 있는지 확인하세요. 주요 입력은 다음과 같습니다.

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`(현재 샘플에서 요구하는 형식 사용) (검토된 버전에서는 `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`을 심사 모델 배포로 사용합니다

평가자 선택, 임계값, 필요한 역할, 모델 비용을 파악하려면 테스트를 살펴보세요. 실행이 완료되었다고 해서 품질 게이트를 통과한 것은 아닙니다. 점수, 실패한/오류 사례, 연결된 Foundry 결과를 확인하세요.

### 별도의 AZD 평가 확장

위 Python 테스트는 **샘플 전용 워크플로입니다**. 선택 사항인 `azure.ai.evaluations` 확장은 별도의 워크플로이며 자체 `evals/azure.eval.yaml` 구성을 사용합니다. 일반 공급되는 `microsoft.foundry` 1.0 번들에는 포함되지 않으며 별도로 설치해야 합니다.

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

확장 기능을 완전히 설정하는 방법은 [평가 워크플로 및 마이그레이션](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)을 참조하세요. agents extension beta.22부터는 제거된 `azd ai agent eval` 명령을 사용하지 마세요. 평가 확장을 설치해도 샘플의 Python 테스트가 변환되거나 평가 구성이 자동으로 생성되지는 않습니다.

별도의 **GA 호스팅 에이전트 실습을**, 하려면 이 워크숍의 샘플이 아닌 빈 폴더를 사용하고 [Foundry 로컬-클라우드 안내서](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)를 따르세요. 이 안내서는 AZD 1.37.0 이상, `microsoft.foundry` 번들, Python 3.13 이상, 최신 uv를 사용합니다. 다음을 살펴보게 됩니다. `azure.yaml`원격 Foundry 빌드를 위해 소스를 배포하고/를 구성하기 전에 데이터 세트와 루브릭을 생성하고 검토합니다 `azd ai eval init --name quality`. 이 샘플의 테스트를 대체하거나 번들을 설치하면 호스팅 모델이 바뀐다고 가정하지 마세요.

## 5.5 AI 레드팀 테스트 및 지속적 평가

현재 샘플은 [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py)을 제공합니다. 실행하기 전에 사전 요구 사항을 완료하고 대상과 비용을 검토하세요.

```bash
pytest tests/test_red_teaming.py -s
```

승인된 테스트 배포와 합성 데이터를 사용하세요. 생성된 공격과 결과를 검토하세요. 이 검사는 애플리케이션이 안전하거나 규정을 준수한다는 것을 입증하지 않습니다.

또한 [관측성 가이드](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) 에서는 컨테이너 시작 시 구성하는 지속적 평가도 설명합니다. 이 평가는 생성된 테스트 트래픽이 아니라 실제 사용자 상호작용을 평가하며, 평가자 지원 여부는 지역에 따라 다릅니다. 상호작용이 없으면 평가 항목도 생성되지 않습니다. 모든 배포의 기본값이 같다고 가정하지 말고 설치된 샘플 버전과 평가자 구성을 확인하세요.

인증은 평가와 별개입니다. 샘플에 문서화된 ID 및/액세스 설정을 따르세요. 공개 엔드포인트를 보호하기 위해 의존할 수 있는, 문서화된 “기본 인증 대체 방식”은 없습니다.

## 5.6 설계 실습: 리테일 사용자 지정

> [!WARNING]
> **설계 실습이며, 배포가 완료된 것은 아닙니다**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

다음 항목을 다루는 짧은 계획을 작성하세요.

| 영역 | 수집할 결정 사항 및 근거 |
|------|----------------------------------|
| 에이전트 책임 | 에이전트 하나로 시작하거나, Shopper 및 Loyalty 에이전트를 분리하고 라우팅 로직을 두는 이유를 설명하세요 |
| 데이터 | 합성 카탈로그를 정의하세요/및 리워드 데이터 세트와 업데이트 책임자 |
| 도구 | 먼저 읽기 전용 처리기를 구현하고, 쓰기 작업에는 권한 부여 및 유효성 검사를 지정하세요 |
| 모델 | 사용 가능한 모델/버전을 선택하고/SKU 조합을 확인하여 할당량을 검증하세요. 사용하지 않을 모델은 프로비저닝하지 마세요 |
| 검색 | 인덱싱, 임베딩 차원, 인용, 문서 수준 액세스 제어를 정의하세요 |
| 평가 | 명시적 임계값과 함께 예상 답변, 지원되지 않는 질문, 도구 사용, 안전성 사례를 추가하세요 |
| 운영 | 원격 분석, 지연 시간/오류 예산, 비용 한도, 정리 책임자를 정의하세요 |

저장해도 `custom-agents/shopper-agent-instructions.md` 샘플이 이를 불러오지는 않습니다. 에이전트를 생성하는 애플리케이션 코드를 찾아/검토한 지침을 해당 코드에 연결하고, 테스트 전에 결과 에이전트 버전을 확인하세요. 지침만으로는 구현되지 않은 데이터나 도구에 대한 액세스 권한을 부여할 수 없습니다.

한 번에 하나씩 변경 사항을 적용하고, 영향을 받는 구성 요소를 재배포한 다음 기준 질문과 평가를 다시 실행하세요. 비교할 수 있도록 작동하는 리비전을 보관하세요. 아키텍처 아이디어는 [리테일 청사진](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)을 참고하세요. 이것 역시 완성된 리테일 애플리케이션은 아닙니다.

> [!NOTE]
> **이 실습을 마치면 다음을 갖추게 됩니다**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

다음으로 이동: [인프라 해체](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->