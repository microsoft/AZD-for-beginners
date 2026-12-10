# Azure Developer CLI를 사용한 AI 모델 배포

**챕터 탐색:**
- **📚 코스 홈**: [AZD For Beginners](../../README.md)
- **📖 현재 챕터**: 챕터 2 - AI 우선 개발
- **⬅️ 이전**: [AI 에이전트](agents.md)
- **➡️ 다음**: [AI 워크숍 실습](ai-workshop-lab.md)
- **🚀 다음 챕터**: [챕터 3: 구성](../chapter-03-configuration/configuration.md)

이 가이드에서는 모델 선택부터 프로덕션 배포 패턴까지, AZD 템플릿을 사용해 AI 모델을 배포하는 방법을 자세히 설명합니다.

> **릴리스 검토 (2026-11-04):** 관련 CLI 변경 사항은 다음을 기준으로 검토했습니다 `azd` `1.37.2`; 모델 가용성, 버전 및 할당량은 지역 및 구독에 따라 달라집니다. `azd deploy --timeout <seconds>` 에이전트 활성화 보장이 아니라 서비스 배포 기간을 제어합니다. 자세한 내용은 [최신 릴리스 노트 및 AI 마이그레이션 가이드](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## 목차

- [모델 선택 전략](#model-selection-strategy)
- [AI 모델용 AZD 구성](#azd-configuration-for-ai-models)
- [배포 패턴](#deployment-patterns)
- [모델 관리](#model-management)
- [프로덕션 고려 사항](#production-considerations)
- [모니터링 및 관측 가능성](#monitoring-and-observability)

## 모델 선택 전략

### Microsoft Foundry의 Azure OpenAI 모델

사용 사례에 적합한 모델을 선택하세요:

모델 배포는 Bicep에서 선언하세요 (아래)에서 선언하고 임의의 `services.*.config.AZURE_OPENAI_MODELS` 설정에서는 선언하지 마세요. AZD는 이러한 설정을 모델 리소스 목록으로 해석하지 않습니다. 서비스의 `project` 는 애플리케이션 원본을 가리키며, `infra/` 디렉터리를 가리키지 않습니다.

예시에서는 게시된 `gpt-4.1-mini` 버전과 **`2025-04-14`** 임베딩 버전을 사용합니다 **`1`**. 프로비저닝하기 전에 대상 지역에서 모델 버전과 배포 SKU가 지원되는지 확인하세요/계정에서 확인하세요.

### 모델 용량 계획

| 모델 유형 | 사용 사례 | 예시 토큰 수요 | 비용 고려 사항 |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | 채팅, Q&A | 10,000-50,000 TPM | 워크로드의 비용과 품질을 벤치마킹하세요 |
| gpt-4.1 | 복잡한 작업 | 20,000-100,000 TPM | 토큰 비용 대비 품질 향상을 평가하세요 |
| text-embedding-3-large | 검색, RAG | 30,000-120,000 TPM | 쿼리 트래픽뿐 아니라 데이터 수집도 고려하세요 |
| Whisper | 음성-텍스트 변환 | 오디오 길이와 요청 제한을 기준으로 계획하세요 | 텍스트 모델의 TPM 용량 계산식을 적용하지 마세요 |

TPM은 분당 토큰 수를 의미합니다. 이러한 Standard 텍스트 배포의 경우 ARM `sku.capacity` 은 **1,000-TPM 단위**, 개별 TPM 용량이 아니라 (을 기준으로 하며, `10` 은 10,000 TPM을 의미합니다). RPM 대 TPM 비율은 모델과/배포 유형에 따라 달라집니다. 두 제한을 모두 확인하려면 [할당량 문서](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)를 참조하세요. 이 범위는 예시일 뿐, 용량 산정 권장 사항이 아닙니다.

## AI 모델용 AZD 구성

### Bicep 템플릿 구성

Bicep 템플릿을 통해 모델 배포를 만드세요:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-4.1-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
    sku: {
      name: 'Standard'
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

이 코드는 리소스 그룹 범위의 **개발 인프라 예시**, 이며, 완전한 AZD 애플리케이션 템플릿은 아닙니다. 계정은 공용 네트워크 액세스를 허용하며 호출자에게 Entra ID/RBAC 인증 (`Cognitive Services OpenAI User` 을 요구합니다). 프로덕션 환경에는 8장에서 설명하는 프라이빗 엔드포인트, DNS 및 애플리케이션 연결이 필요합니다. AZD에는 기본 템플릿의/매개 변수 매핑과 애플리케이션 호스트 리소스도 필요합니다. 전체 배포에는 작동하는 샘플을 사용하세요.

### 환경 변수

애플리케이션 환경을 구성하세요:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

이 이름들은 애플리케이션에서 정의한 이름입니다. 호스트 구성에 연결하세요. 아래 상태 검사에서 사용하는 Azure OpenAI v1 엔드포인트에는 날짜가 포함된 `api-version` 쿼리 매개 변수가 필요하지 않습니다. 이전 `AzureOpenAI` 클라이언트에는 필요하므로 애플리케이션에서 사용하는 API 세대에 맞추세요.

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
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-4.1-mini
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

생략된 계정 속성의/SKU를 지정해야 합니다. 이 조각은 현재 형태로는 배포할 수 없습니다. 각 계정에 모델을 배포하고 라우팅,/장애 조치 및 데이터 상주 제어를 별도로 구현하세요.

적합한 경우:
- 글로벌 애플리케이션
- 고가용성 요구 사항
- 부하 분산

### 패턴 3: 하이브리드 배포

Microsoft Foundry 모델을 다른 AI 서비스와 결합하세요:

다음 조각에서는 이름과 `location` 값이 포함 템플릿에 제공된다고 가정합니다.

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

애플리케이션 구성 또는 IaC에서 모델 버전을 추적하세요. 이 JSON은 **애플리케이션에서 정의한 예시**, 이며 기본 제공 AZD 모델 스키마가 아닙니다. 대체 기능은 명시적으로 구현하고 배포해야 합니다:

```json
{
  "models": {
    "chat": {
      "name": "gpt-4.1-mini",
      "version": "2025-04-14",
      "fallback": "gpt-4.1"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### 모델 업데이트

읽기 전용 가용성 확인에는 AZD 후크를 사용한 다음, IaC를 업데이트하고 프로비저닝하세요:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

실행 `azd up` <strong>외부에서</strong> 변경된 모델 인프라를 적용하고 코드를 배포하세요. 다음을 `azd deploy` 에서 호출하지 마세요 `predeploy` 후크: 동일한 후크가 재귀적으로 트리거됩니다. `azd deploy --timeout 1800` 애플리케이션 배포 시간 제한을 늘리는 기능이며 Bicep 리소스를 업데이트하지 않습니다.

### A/B 테스트

아래 리소스 예시는 배포 이름과 용량을 선택하지만 <strong>하나의</strong> 배포만 생성하며 A/B 테스트는 수행하지 않습니다. 실제 실험에서는 서로 다른 배포 리소스 두 개를 프로비저닝하고, 제어된 비율의 요청을 각각에 라우팅하여 품질, 지연 시간 및 비용을 비교하세요. 다음 값이 `openAi` 계정 예시에 있다고 가정합니다:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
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

예상 출력: `Required capacity: 9100 TPM`. 1,000-TPM 용량 단위를 기준으로 올림하여 최소 `10`으로 설정한 다음, 모델별 RPM과 서비스 속도 제한 추정값을 확인하세요 (요청된 출력 토큰 예산을 포함해). 이 토큰 수요 추정치는 제한을 피할 수 있다는 보장이 아닙니다.

### 자동 크기 조정 구성

Container Apps의 자동 크기 조정을 구성하세요:

**부분 리소스이므로:** 설정을 병합해 위치, 관리 환경, 컨테이너 이미지, 리소스 및 수신 트래픽 구성이 포함된 완전한 Container App을 만드세요. 복제본을 확장해도 모델 할당량은 늘어나지 않습니다. `template.scale` 설정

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

**예시 예산 리소스에서는:** 를 현재 월의 첫째 날(UTC)로 설정하고 `budgetStartDate` 를 (예를 들어 `2026-11-01T00:00:00Z` 이번 검토용으로)설정한 다음 연락처 주소를 바꾸세요. 시작일은 서비스의 현재 날짜 제약 조건을 충족해야 합니다. 예산은 지연된 청구 데이터를 기준으로 알림을 보낼 뿐, 지출을 중단하지 않습니다.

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

## 모니터링 및 관측 가능성

### Application Insights 통합

AI 워크로드의 모니터링을 구성하세요:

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

이 리소스 조각은 `applicationInsightsName`, `location`과 기존 `logAnalyticsWorkspace`가 있다고 가정합니다. 모니터링 리소스는 프로비저닝하지만 앱에 계측을 추가하거나 사용자 지정 메트릭을 만들지는 않습니다.

### 사용자 지정 메트릭

AI 관련 메트릭을 추적하세요:

지원되는 [Azure Monitor OpenTelemetry 배포판](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)을 사용하고, 레거시 `applicationinsights` Python SDK는 사용하지 마세요. 설치하고 `azure-monitor-opentelemetry`구성한 다음 `APPLICATIONINSIGHTS_CONNECTION_STRING`시작 시 한 번 초기화하세요:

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

이 예시는 속성 전송을 보여줄 뿐 실제 모델 호출 계측은 아닙니다. 요청의 소요 시간을 측정하려면 실제 요청을 스팬으로 감싸세요. Application Insights에서 `dependencies`/`traces` 을 확인하세요. 프롬프트, 응답, 키 또는 민감한 데이터가 포함된 원시 예외 메시지를 전송하지 마세요.

### 상태 검사

AI 서비스 상태 모니터링을 구현하세요:

을 설치하고 `fastapi`, `uvicorn`, `httpx`을 설정하세요 `azure-identity`엔드포인트는 위의 배포 변수로 설정하고 호출자에게/를 부여하세요 `Cognitive Services OpenAI User`. 이 **준비 상태 프로브** 는 Entra ID를 사용해 Azure OpenAI v1 데이터 플레인을 호출하며, 요금이 부과되는 모델 호출을 수행합니다. 다음을 사용해 실행하세요 `uvicorn health:app` 다음 이름으로 저장한 후 `health.py`. 별도의 경량 활성 상태 검사를 사용하고, 준비 상태 결과를 속도 제한 및/캐싱하세요. 액세스 제어 없이 이 경로를 공개적으로 노출하지 마세요.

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
                    "max_completion_tokens": 8,
                },
            )
        response.raise_for_status()
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

예상 결과: `GET /health/ai-models` 는 구성된 채팅 배포를 사용할 수 있으면 `200 {"status":"healthy"}` 을 반환하고, 그렇지 않으면 상위 서비스의 세부 정보를 공개하지 않은 채 `503` 을 반환합니다. 배포 목록 조회는 관리 플레인 작업이며 유효한 데이터 플레인 상태 프로브가 아닙니다.

## 다음 단계

1. **검토 [Microsoft Foundry 통합 가이드](microsoft-foundry-integration.md)** 에서 서비스 통합 패턴을 확인하세요
2. **완료 [AI 워크숍 실습](ai-workshop-lab.md)** 을 통해 직접 경험해 보세요
3. **구현 [프로덕션 AI 모범 사례](../chapter-08-production/production-ai-practices.md)** 로 엔터프라이즈 배포를 준비하세요
4. **살펴보기 [AI 문제 해결 가이드](../chapter-07-troubleshooting/ai-troubleshooting.md)** 에서 일반적인 문제를 확인하세요

## 리소스

- [Microsoft Foundry 모델 가용성](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI 설명서](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps 크기 조정](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI 모델 비용 최적화](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**챕터 탐색:**
- **📚 코스 홈**: [AZD For Beginners](../../README.md)
- **📖 현재 챕터**: 챕터 2 - AI 우선 개발
- **⬅️ 이전**: [AI 에이전트](agents.md)
- **➡️ 다음**: [AI 워크숍 실습](ai-workshop-lab.md)
- **🚀 다음 챕터**: [챕터 3: 구성](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->