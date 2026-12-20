# Azure Developer CLI를 사용한 AI 모델 배포

**장 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 2장 - AI 우선 개발
- **⬅️ 이전**: [AI 에이전트](agents.md)
- **➡️ 다음**: [AI 워크숍 실습](ai-workshop-lab.md)
- **🚀 다음 장**: [3장: 구성](../chapter-03-configuration/configuration.md)

이 가이드에서는 모델 선택부터 프로덕션 배포 패턴까지, AZD 템플릿을 사용하여 AI 모델을 배포하는 방법을 포괄적으로 안내합니다.

> **릴리스 검토 (2026-11-04):** 관련 CLI 변경 사항을 다음 항목과 대조하여 검토했습니다 `azd` `1.37.2`; 모델 가용성, 버전 및 할당량은 지역과 구독에 따라 다릅니다. `azd deploy --timeout <seconds>` 서비스 배포 기간을 제어하며, 에이전트 활성화를 보장하지는 않습니다. 다음을 참조하세요 [최신 릴리스 정보 및 AI 마이그레이션 가이드](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **모델 업데이트 (2026-12-10):** 아래 예제에서는 카탈로그에서 GA로 확인된 모델을 사용하며,
> 현재 GPT-4.1 버전으로 표시된 모델이 아닙니다 `Legacy`. 수명 주기 <strong>및</strong> SKU/배포 전에 할당량을 확인하세요
> 각 배포 전에 확인하고, 레거시, 사용 중단 예정 및 폐기된 버전은 제외하세요. 비밀번호 없는 프로젝트와 최신 v1 클라이언트 전체를 확인하려면
> 사용하세요
> [로컬 채팅 샘플](../../examples/azure-openai-chat/README.md).

## 목차

- [모델 선택 전략](#model-selection-strategy)
- [AI 모델을 위한 AZD 구성](#azd-configuration-for-ai-models)
- [배포 패턴](#deployment-patterns)
- [모델 관리](#model-management)
- [프로덕션 고려 사항](#production-considerations)
- [모니터링 및 관측성](#monitoring-and-observability)

## 모델 선택 전략

### Microsoft Foundry의 Azure OpenAI 모델

사용 사례에 적합한 모델을 선택하세요:

Bicep에서 모델 배포를 선언하세요 (아래에)임의의 `services.*.config.AZURE_OPENAI_MODELS` 설정은 사용하지 마세요. AZD는 해당 설정을 모델 리소스 목록으로 해석하지 않습니다. 서비스의 `project` 는 애플리케이션 소스를 가리키며, `infra/` 디렉터리를 가리키지 않습니다.

예제에서는 `gpt-5.4-mini` 버전을 사용합니다 **`2026-03-17`**, `gpt-6.1-sol` 버전
**`2026-09-29`**, 및 임베딩 버전 **`1`**. 검토 당시에는 다음과 같이 나열되어 있었습니다
`GenerallyAvailable` East US 2에서. 프로비저닝하기 전에 정확한 각 모델 버전을 확인하세요
및 배포 SKU를 해당 지역과/계정에서 확인하세요.

### 모델 용량 계획

| 모델 유형 | 사용 사례 | 예시 토큰 수요 | 비용 고려 사항 |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | 채팅, Q&A | 분당 10,000~50,000토큰 | 워크로드에 맞춰 비용과 품질을 벤치마킹하세요 |
| gpt-6.1-sol | 복잡한 작업 | 분당 20,000~100,000토큰 | 토큰 비용과 비교하여 품질 향상을 평가하세요 |
| text-embedding-3-large | 검색, RAG | 분당 30,000~120,000토큰 | 쿼리 트래픽뿐 아니라 데이터 수집량도 고려하세요 |
| Whisper | 음성-텍스트 변환 | 오디오 길이와 요청 한도를 기준으로 계획하세요 | 텍스트 모델의 TPM 용량 계산식을 적용하지 마세요 |

TPM은 분당 토큰 수를 의미합니다. ARM `sku.capacity` 은 **모델/SKU별 단위를 사용하며,**,
원시 TPM을 사용하지 않습니다. 최신 추론
모델에서 단위 하나가 항상 1,000 TPM을 의미한다고 가정하지 마세요. 단위당 TPM 및 단위당 RPM을
[할당량 설명서에서 확인하세요](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
이 범위는 수요 예시일 뿐이며, 용량 산정 권장 사항이 아닙니다.

## AI 모델을 위한 AZD 구성

### Bicep 템플릿 구성

Bicep 템플릿을 통해 모델 배포를 만드세요:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

이는 리소스 그룹 범위의 **개발 인프라 예제이며**, 완전한 AZD 애플리케이션 템플릿은 아닙니다. 계정은 공용 네트워크 액세스를 허용하며 호출자 인증에는 Entra ID/RBAC 인증이 필요합니다 (`Cognitive Services OpenAI User` 를 사용합니다). 프로덕션 환경에는 8장에서 설명하는 프라이빗 엔드포인트, DNS 및 애플리케이션 연결이 필요합니다. 또한 AZD에는 기본 템플릿/매개 변수 매핑과 애플리케이션 호스트 리소스가 필요합니다. 전체 배포에는 작동하는 샘플을 사용하세요.

### 환경 변수

애플리케이션 환경을 구성하세요:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

이 이름은 애플리케이션에서 정의한 이름입니다. 호스트 구성에 연결하세요. 아래 상태 확인에서 사용하는 Azure OpenAI v1 엔드포인트에는 날짜가 지정된 `api-version` 쿼리 매개 변수가 필요하지 않지만, 이전 `AzureOpenAI` 클라이언트에서는 필요하므로 애플리케이션에서 사용하는 API 세대에 맞추세요.

## 배포 패턴

### 패턴 1: 단일 지역 배포

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

적합한 경우:
- 개발 및 테스트
- 단일 시장 애플리케이션
- 비용 최적화

### 패턴 2: 다중 지역 배포

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

생략된 계정 속성에는/SKU를 지정해야 합니다. 이 조각은 작성된 그대로 배포할 수 없습니다. 각 계정에 모델을 배포하고 라우팅을 구현하세요/장애 조치 및 데이터 거주 관련 제어는 별도로 구현하세요.

적합한 경우:
- 글로벌 애플리케이션
- 고가용성 요구 사항
- 부하 분산

### 패턴 3: 하이브리드 배포

Microsoft Foundry 모델을 다른 AI 서비스와 결합하세요:

다음 조각에서는 이름과 `location` 이 포함 템플릿에 제공된다고 가정합니다.

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## 모델 관리

### 버전 제어

애플리케이션 구성 또는 IaC에서 모델 버전을 추적하세요. 이 JSON은 **애플리케이션에서 정의한 예제이며**, 기본 제공 AZD 모델 스키마가 아닙니다. 대체 모델은 명시적으로 구현하고 배포해야 합니다:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### 모델 업데이트

AZD 후크를 사용해 읽기 전용 가용성 검사를 수행한 다음 IaC를 업데이트하고 프로비저닝하세요:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

실행하세요 `azd up` **후크 외부에서** 변경된 모델 인프라를 적용하고 코드를 배포하세요. 절대로 호출하지 마세요 `azd deploy` 를 `predeploy` 후크 안에서 호출하면 같은 후크가 재귀적으로 트리거됩니다. `azd deploy --timeout 1800` 애플리케이션 배포 시간 제한을 연장할 뿐, Bicep 리소스를 업데이트하지는 않습니다.

### A/B 테스트

아래 예시 리소스는 배포 이름과 용량을 선택하며 <strong>하나의</strong> 배포를 만듭니다. A/B 테스트는 아닙니다. 실제 실험을 하려면 서로 다른 배포 리소스 두 개를 프로비저닝하고, 제어된 비율의 요청을 각각으로 라우팅한 다음 품질, 지연 시간 및 비용을 비교하세요. 이 예제에서는 계정 예제의 `openAi` 가 필요합니다:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## 프로덕션 고려 사항

### 용량 계획

사용 패턴을 바탕으로 필요한 용량을 계산하세요:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

예상 출력: `Required capacity: 9100 TPM`. 선택한 모델의/SKU에서
문서화된 단위당 TPM을 기준으로 나눈 뒤 올림하고, 요청된 출력 예산을 포함하여 RPM 및 서비스 속도 제한 추정치를 확인하세요.
이 추정치는 제한이 발생하지 않음을 보장하지 않습니다.

### 자동 크기 조정 구성

Container Apps의 자동 크기 조정을 구성하세요:

**부분 리소스입니다:** 다음 `template.scale` 설정을 위치, 관리형 환경, 컨테이너 이미지, 리소스 및 인그레스가 포함된 완전한 Container App에 병합하세요. 복제본을 확장해도 모델 할당량은 늘어나지 않습니다.

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### 비용 최적화

비용 제어를 구현하세요:

**예시 예산 리소스에서는:** 다음을 정의하세요 `budgetStartDate` 를 UTC 기준 현재 월의 첫째 날로 설정합니다 (예를 들어 `2026-11-01T00:00:00Z` 이번 검토에서는 다음 값을 사용하고), 연락처 주소를 바꾸세요. 시작일은 서비스의 현재 날짜 제약 조건을 충족해야 합니다. 예산은 지연된 청구 데이터에 따라 알림을 보내며, 지출을 중단시키지는 않습니다.

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## 모니터링 및 관측성

### Application Insights 통합

AI 워크로드 모니터링을 구성하세요:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

이 리소스 조각은 `applicationInsightsName`, `location`및 기존 `logAnalyticsWorkspace`이 있다고 가정합니다. 모니터링 리소스는 프로비저닝하지만, 앱을 계측하거나 사용자 지정 메트릭을 만들지는 않습니다.

### 사용자 지정 메트릭

AI 관련 메트릭을 추적하세요:

지원되는 [Azure Monitor OpenTelemetry 배포판을 사용하세요](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), 레거시 `applicationinsights` Python SDK가 아닌 것을 사용하세요. 설치하고 `azure-monitor-opentelemetry`구성한 다음 `APPLICATIONINSIGHTS_CONNECTION_STRING`시작 시 한 번 초기화하세요:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

이는 속성 내보내기를 보여 주는 예시일 뿐, 실제 모델 호출 계측은 아닙니다. 실제 요청을 스팬으로 감싸 지속 시간을 측정하고 `dependencies`/`traces` Application Insights에서 확인하세요. 프롬프트, 응답, 키 또는 민감한 정보가 포함된 원시 예외 메시지는 전송하지 마세요.

### 상태 확인

AI 서비스 상태 모니터링을 구현하세요:

설치하고 `fastapi`, `uvicorn`, `httpx`, 그리고 `azure-identity`를 설정하세요. 엔드포인트는/위의 배포 변수로 설정하고 호출자에게 `Cognitive Services OpenAI User`를 부여하세요. 이 **준비 상태 프로브는** Entra ID를 사용하는 Azure OpenAI v1 데이터 평면을 통해 청구 가능한 모델 호출을 수행합니다. 저장한 뒤 `uvicorn health:app` 로 실행하세요 `health.py`. 별도의 경량 라이브니스 확인을 사용하고, 준비 상태 결과를 캐시하며/액세스 제어 없이 이 경로를 공개하지 마세요.

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

예상 결과: `GET /health/ai-models` 는 구성된 채팅 배포를 사용할 수 있으면 `200 {"status":"healthy"}` 을 반환하고, 업스트림 세부 정보는 공개하지 않습니다. 배포 목록 조회는 관리 평면 작업이며 유효한 데이터 평면 상태 프로브가 아닙니다. `503` 를 반환합니다.

## 다음 단계

1. **다음을 검토하세요 [Microsoft Foundry 통합 가이드](microsoft-foundry-integration.md)** 서비스 통합 패턴을 확인하세요
2. **다음을 완료하세요 [AI 워크숍 실습](ai-workshop-lab.md)** 실습 경험을 쌓으세요
3. **다음을 구현하세요 [프로덕션 AI 모범 사례](../chapter-08-production/production-ai-practices.md)** 엔터프라이즈 배포에 적용하세요
4. **다음을 살펴보세요 [AI 문제 해결 가이드](../chapter-07-troubleshooting/ai-troubleshooting.md)** 일반적인 문제를 확인하세요

## 리소스

- [Microsoft Foundry 모델 가용성](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI 설명서](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps 크기 조정](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI 모델 비용 최적화](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**장 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 2장 - AI 우선 개발
- **⬅️ 이전**: [AI 에이전트](agents.md)
- **➡️ 다음**: [AI 워크숍 실습](ai-workshop-lab.md)
- **🚀 다음 장**: [3장: 구성](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->