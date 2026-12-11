# 4. 템플릿 구성

> [!TIP]
> **이 모듈을 마치면 다음을 할 수 있습니다:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. 실제 템플릿부터 시작하기

다음을 엽니다 [`azure.yaml` AI 에이전트 시작하기의](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) 초기화한 저장소에서. 업스트림 템플릿은 이 워크숍과 별개로 변경될 수 있습니다. 다음 **발췌 내용은** 2026년 11월 4일에 확인한 것입니다. 전체 파일을 대체하지는 않습니다:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD 프로젝트를 식별하고 `metadata.template` 템플릿 버전을 기록합니다.
- `requiredVersions.azd` 템플릿의 최소 요구 사항이지, 오래된 CLI를 계속 사용하라는 권장 사항은 아닙니다. 현재 지원되는 AZD 릴리스를 사용하세요.
- `services` 애플리케이션 배포 대상을 정의합니다. 이 템플릿은 Python API와 프런트엔드를 하나의 Container Apps 서비스로 배포합니다.
- `project` 을 기준으로 한 상대 경로이며 `azure.yaml`.
- `remoteBuild` 원격 컨테이너 빌드를 요청합니다. 사용자 ID에는 여전히 필수 Azure 권한이 필요합니다.

템플릿의 Bicep 파일은 `infra/`에 있으며, `services` 목록만으로는 Microsoft Foundry, 모델 배포, 스토리지, 선택적 AI Search와 같은 리소스를 모두 파악할 수 없습니다.

## 2. 수명 주기 후크 이해하기

의 `hooks` 섹션과 참조된 스크립트를 살펴본 후 템플릿을 실행하세요. 검토한 버전에는 다음이 포함됩니다:

| 후크 | 용도 | 중요 동작 |
|------|---------|--------------------|
| `preup` | 다음 단계 전에 템플릿 환경 입력을 검증합니다 `up` 워크플로 | 플랫폼별 셸 스크립트는 실패 시 워크플로를 중단할 수 있습니다 |
| `postdeploy` | 애플리케이션 배포 후 템플릿별 설정을 실행합니다 | 을 살펴보고 `continueOnError` 스크립트 출력을 확인하세요. 배포가 성공했다고 해서 모든 설정 작업이 성공한 것은 아닙니다 |

이 버전에는 이전 워크숍 자료에 나오는 오래된 <strong>이</strong> 포함되어 있지 `postprovision` / `write_env` 않습니다. 더는 존재하지 않는 스크립트에 대한 후크 참조를 복사하지 마세요.

후크 키는 수명 주기 이벤트를 선택하고, `posix` 및 `windows` 은 플랫폼별 구현을 선택합니다. `shell`, `run`, `interactive`, 그리고 `continueOnError` 는 실행을 제어합니다. 이 스크립트는 사용자 권한으로 실행되므로 애플리케이션 코드와 마찬가지로 검토하세요.

전체 수명 주기는 [AZD 후크 설명서](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) 를 참조하세요.

## 3. 환경 입력이 인프라에 전달되는 과정 추적하기

초기화된 샘플 저장소에서 다음 명령을 실행하세요:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

을 살펴보면 템플릿이 실제로 사용하는 환경 변수를 확인할 수 있습니다. `infra/main.parameters.json` 에 임의의 이름을 설정해도 `azd env set` Azure 리소스가 자동으로 변경되지는 않습니다.

검토한 기본값은 다음과 같습니다:

| 입력 | 기본값 / 용도 |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; 할당량 단위는 모델과 배포 유형에 따라 다릅니다 |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; 데이터 처리를 검토한 경우가 아니라면 비활성 상태로 두세요 |

이는 샘플별 입력값이지 전역 AZD 설정이 아닙니다. 모델, SKU, 용량 또는 위치를 선택하기 전에 [모델 및 지역 지원 설명서](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) 와 구독의 할당량을 확인하세요. 모든 용량 단위를 분당 1,000개 토큰으로 해석하지 마세요.

다른 채팅 모델을 선택하려면 호환되는 **이름, 버전, 형식, SKU, 용량을 함께 업데이트하세요**, 다음의 [샘플 사용자 지정 가이드에 따라](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)이름만 변경하면 호환되지 않는 버전이나 배포 유형이 남을 수 있습니다.

## 4. 실습: 선택적 검색 및 추적 사용 설정하기

> [!WARNING]
> **이 설정은 요금이 발생하는 리소스를 추가할 수 있습니다**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

인프라 변경에는 프로비저닝이 필요합니다. 애플리케이션 서비스만 배포하는 `azd deploy` 만으로는 충분하지 않습니다. 검색 인덱싱 및 지원되는 검색 옵션은 [AI Search 가이드](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)를 따르세요. 모니터링은 [관찰 가능성 가이드](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

를 따르세요. 필수 동의, 액세스 제어, 보존 정책, 비식별화 없이 실제 고객 데이터의 프롬프트/응답 내용 캡처를 사용 설정하지 마세요.

## 5. 기존 리소스 및 CI/CD

Foundry 프로젝트를 재사용하려면 샘플의 [기존 리소스 사용 안내](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)를 따르세요. 를 설정하면 `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` 배포 경로가 바뀝니다. 이 시나리오에서는 템플릿이 Application Insights나 AI Search를 만들지 않습니다. 종속성, 역할 할당, 모델 배포를 명시적으로 확인하세요.

의 `pipeline.variables` 섹션은 생성된 파이프라인에 전달되는 값을 제어합니다. 이는 비밀 저장소가 아니며 Azure 리소스를 만들지도 않습니다. 앱에서는 관리 ID를, CI/CD에서는 OIDC를 사용하는 것이 좋습니다. AZD 환경 파일은 일반 텍스트이므로 커밋하지 마세요.

AZD는 신뢰할 수 있도록 로컬에서 준비한 dotenv 파일을 가져올 수 있습니다:

```bash
azd env set --file .env
```

가져오기 전에 해당 파일을 검토하고, 비밀이 포함된 환경 파일을 공유 터미널이나 CI 로그에 출력하지 마세요.

## 6. 이해도 확인

- 어떤 `azure.yaml` 서비스가 애플리케이션을 배포하나요?
- 변경한 각 값을 사용하는 인프라 매개변수는 무엇인가요?
- 배포만으로는 안 되고 프로비저닝이 필요한 변경 사항은 무엇인가요?
- 선택한 지역과 구독에서 해당 모델 및 할당량을 지원하나요?
- 모든 설정 후크가 성공했나요? 배포된 애플리케이션의 동작을 확인할 수 있나요?

다음으로 이동: [템플릿 사용자 지정하기](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->