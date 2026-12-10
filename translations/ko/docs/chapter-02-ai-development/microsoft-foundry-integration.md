# AZD와 Microsoft Foundry 통합

**챕터 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 2 - AI 우선 개발
- **⬅️ 이전 챕터**: [챕터 1: 첫 프로젝트](../chapter-01-foundation/first-project.md)
- **➡️ 다음**: [AI 에이전트](agents.md)
- **🚀 다음 챕터**: [챕터 3: 구성](../chapter-03-configuration/configuration.md)

## 개요

이 가이드에서는 Azure Developer CLI (AZD) 를 사용해 Microsoft Foundry 서비스를 통합하여 AI 애플리케이션을 간편하게 배포하는 방법을 보여 줍니다. Microsoft Foundry는 AI 애플리케이션을 빌드, 배포 및 관리하기 위한 포괄적인 플랫폼을 제공하며, AZD는 인프라 및 배포 프로세스를 간소화합니다.

## Microsoft Foundry란?

Microsoft Foundry는 다음 기능을 포함하는 Microsoft의 통합 AI 개발 플랫폼입니다.

- **모델 카탈로그**: 최첨단 AI 모델에 액세스
- **Prompt Flow**: AI 워크플로를 위한 시각적 디자이너
- **Microsoft Foundry 포털**: AI 애플리케이션을 위한 통합 개발 환경
- **배포 옵션**: 다양한 호스팅 및 확장 옵션
- **안전 및 보안**: 내장된 책임감 있는 AI 기능

## AZD + Microsoft Foundry: 함께할 때 더 강력합니다

| 기능 | Microsoft Foundry | AZD 통합의 이점 |
|---------|-----------------|------------------------|
| **모델 배포** | 포털에서 수동 배포 | 자동화되고 반복 가능한 배포 |
| <strong>인프라</strong> | 프로젝트 및 리소스 구성 | 다음에서 시작 `azure.yaml`; 필요하면 Bicep 또는 Terraform으로 내보내기 |
| **환경 관리** | 단일 환경 중심 | 다중 환경 (개발/스테이징/프로덕션) |
| **CI/CD 통합** | 배포 및 평가 서비스 | GitHub Actions 또는 Azure DevOps에서 구성 재사용 |
| **비용 관리** | 기본 모니터링 | 환경별 비용 최적화 |

## 사전 요구 사항

- 적절한 권한이 있는 Azure 구독
- GA Foundry 워크플로를 위한 Azure Developer CLI 1.37.0 이상
- Microsoft Foundry Models 서비스에 대한 액세스
- Microsoft Foundry에 대한 기본적인 이해

> **Foundry GA 업데이트 (2026-11-09):** 해당 `microsoft.foundry` 확장 번들이 1.0 버전에 도달하고 정식 출시된 날짜는 [2026년 11월 5일](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)입니다. 아래 안내는 해당 발표와 링크된 Microsoft Learn 빠른 시작을 따릅니다. 이는 문서 검토이며, 실제 배포를 검증한 것은 아닙니다. 선택적 미리 보기 기능과 별도로 출시되는 확장은 각각의 출시 상태를 유지합니다.

**학습 목표:** GA 번들을 설치하고, 에이전트의 `azure.yaml`를 검토하고, 로컬 및 배포된 응답을 비교하고, 평가, CI/CD 및 정리 작업의 범위를 설명합니다. 에이전트 배포를 단계별로 알아보려면 [호스팅 에이전트 안내](#hosted-agent-walkthrough-ga)를 참조하세요. 아래 리소스 조각에서는 다른 통합 패턴을 다룹니다.

## 핵심 통합 패턴

**예제의 범위:** 아래 Bicep은 예시용 리소스 조각이며, 완전한 배포 가능 템플릿이 아닙니다. 이를 포함하는 템플릿에서 이름, `location`참조된 리소스, ID, 출력 및 애플리케이션 호스팅을 정의해야 합니다. 실행 가능한 시작점으로는 링크된 샘플을 사용하세요. Bash 예제의 경우 `azd auth login`.

### 패턴 1: Microsoft Foundry Models 통합

**사용 사례**: Microsoft Foundry의 Azure OpenAI 모델을 사용하는 채팅 애플리케이션 배포

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**인프라 (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

호출자에게는 연결된 관리 ID와 계정 범위의 `Cognitive Services OpenAI User` 가 필요합니다. 키를 사용하지 않도록 설정해도 액세스 권한이 부여되지는 않습니다. 배포 전에 지역/모델/SKU 사용 가능 여부와 할당량을 확인하세요.

### 패턴 2: AI Search + RAG 통합

**사용 사례**: 검색 증강 생성 (RAG) 애플리케이션 배포

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

이 통합에는 `Microsoft.Search/searchServices/dataConnections` ARM 리소스가 없습니다. 지원되는 Search 데이터 평면 API를 통해 Search 인덱스, 데이터 원본, 인덱서/스킬셋 또는 벡터라이저를 구성하세요. Search에서 임베딩 모델을 호출하는 경우 관리 ID를 사용하도록 설정하고, 관련 모델 역할을 부여한 다음, 임베딩 스킬을 구성하세요./벡터라이저는 [통합 벡터화](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### 를 참조하세요.

**패턴 3: Document Intelligence 통합**: 사용 사례

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 문서 처리 및 분석 워크플로

### 🔧 구성 패턴

와 같이 문서화된 AZD 설정을 제외하면, 여기에 나오는 설정 이름은 `AZURE_LOCATION`모두 **사용자 지정 템플릿 입력 이름**. 입니다. 템플릿/애플리케이션에서 매개 변수 및 호스트 환경 매핑을 통해 이를 사용하는 경우가 아니면 아무런 효과가 없습니다. `azure-search-openai-demo`의 경우 실제 이름인 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` 및 `AZURE_SEARCH_SERVICE_SKU` 을 대신 사용하세요. 모델 용량은 계정 SKU가 아닙니다.

**프로덕션 구성:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**개발 구성:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault를 사용한 보안 구성

로컬 키 인증을 사용하지 않도록 설정하고 Entra ID를 사용하는 것이 좋습니다. 다음은 **레거시 키 인증 대안** 으로, 키를 사용하는 애플리케이션을 위한 방법일 뿐입니다. 이 방법을 사용하려면 키 인증이 사용 설정된 계정, 호스트에 연결된 애플리케이션 ID, 정상 작동하는 Key Vault 액세스 및/네트워킹이 필요합니다. 키 검색과 `disableLocalAuth: true` 를 함께 사용하면서 키 기반 호출도 작동할 것으로 기대하지 마세요.

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## 배포 워크플로

### Foundry용 AZD 확장

GA 워크플로에서는 핵심 확장을 하나씩 조합하는 대신 `microsoft.foundry` 번들을 설치하세요.

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

번들은 agents, connections, inspector, projects, routines, skills 및 toolboxes를 설치합니다. 하지만 `microsoft.foundry` 명령 그룹은 추가하지 않습니다. 필요한 경우 평가, 데이터 세트, 미세 조정 및 사용자 지정 모델을 별도로 설치하세요. 자세한 내용은 [확장 패키징 참조](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### 호스팅 에이전트 안내 (GA)

이 **호스팅 에이전트는** Foundry에서 관리하는 컴퓨팅 환경에서 에이전트 코드를 실행합니다. 이 실습에서는 다른 단원의 클래식 Agent Service SDK 조각이 아니라, 업스트림의 기본 Python Agent Framework Responses API 샘플을 사용합니다.

#### 1. 준비 및 초기화

이 강좌 체크아웃 디렉터리 외부의 빈 디렉터리를 사용하세요. Python 3.13 이상과 최신 [uv 버전](https://docs.astral.sh/uv/getting-started/installation/)을 설치하세요. 독립형 uv 설치의 경우 `uv self update`를 사용할 수 있습니다. 프로비저닝하기 전에 구독과 지역에서 [호스팅 에이전트 권한](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)및 모델 사용 가능 여부와 할당량을 확인하세요. Azure 리소스와 로컬 모델 호출에는 요금이 부과됩니다.

위의 `azd auth login` 설치 및 번들 설치를 완료하세요. 로컬 샘플 코드는 `DefaultAzureCredential`을 사용합니다. Azure CLI 자격 증명을 사용할 경우 `az login` 을 사용해 AZD와 동일한 계정 및 테넌트로 로그인하세요. AZD 로그인만으로는 Azure CLI에 로그인되지 않습니다.

Bash 또는 PowerShell에서 다음 한 줄 명령을 실행하세요.

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

새 Foundry 프로젝트 또는 기존 프로젝트와 사용할 구독 및 지역을 선택하세요. 모델 배포를 재사용하려면 초기화 명령에 `--model-deployment <existing-deployment-name>` 을 추가하고 **실행하기 전에**, 기존 프로젝트를 선택하세요. 이후 명령은 생성된 `azure.yaml` 가 들어 있는 디렉터리에서 실행하세요.

#### 2. 배포 정의 검토

을 열고 `azure.yaml` 에서 다음 설정을 찾으세요. [업스트림 샘플](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| 설정 | 확인할 내용 |
|---------|---------------|
| `host: azure.ai.project` 및 `deployments` | 사용할 Foundry 프로젝트와 모델 이름, 버전, 배포 SKU 및 용량 |
| `host: azure.ai.agent` 및 `project` | 호스팅 에이전트와 소스가 들어 있는 디렉터리 |
| `codeConfiguration` | Python 런타임 및 진입점. 검토한 샘플에서는 `python_3_13` 및 `main.py` |
| `uses` | Foundry 프로젝트 서비스에 대한 종속성 |
| `container.resources` | 코드는 원격으로 빌드되지만 CPU 및 메모리 할당량 |
| `env` | 모델 배포 매핑 및 `PYTHONNOUSERSITE: "1"` 사용자 사이트 패키지 로드를 사용하지 않도록 설정하는 항목 |
| `infra.provider` | `microsoft.foundry`. 필요한 인프라를 생성합니다. |

검토한 `azure.yaml` 와 에이전트 코드를 함께 커밋하세요. 시작할 때는 직접 작성한 인프라가 필요하지 않습니다. 편집 가능한 프로비저닝 파일이 필요하면 [인프라 내보내기](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) 를 따라 Bicep 또는 Terraform을 사용하고 `azd provision`를 계속 사용하세요. 자격 증명이나 `.azure/` 환경 상태는 커밋하지 마세요.

#### 3. 프로비저닝 및 로컬 테스트

```bash
azd provision
azd ai agent run
```

프로비저닝 시 재사용하는 프로젝트에서도 누락된 모델 배포를 **만들 수 있습니다.**. 모델 프롬프트를 검토하고 Global Standard 또는 Data Zone Standard와 같이 사용 가능한 온라인 배포 유형을 선택하세요. 할당량과 지역 지원 여부는 다를 수 있습니다.

로컬 실행은 종속성을 준비하고 **Agent Inspector**, 를 엽니다. 여기에서 요청, 응답 및 도구/모델 활동을 확인할 수 있습니다. Inspector를 계속 실행하고 같은 프로젝트 디렉터리의 두 번째 터미널을 여세요.

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**확인 사항:** 관련성 있는 응답을 받았고 연결된 로컬 활동을 확인할 수 있는지 확인하세요. 로컬 실행도 여전히 Azure 모델 배포를 호출합니다. 오프라인 테스트나 무료 테스트가 아닙니다. 합성 프롬프트를 사용하고 Inspector 출력에 비밀 정보나 민감한 데이터를 노출하지 마세요.

#### 4. 배포 및 비교

로컬 실행이 끝나면 Ctrl+C를 눌러 중지하세요. 원격 호출 전에 프로젝트의 [Application Insights 연결 및 추적 읽기 액세스](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

를 구성하거나 확인하세요. 코드 배포 모드에서는 AZD가 소스를 업로드해 원격 Foundry 빌드를 수행합니다. 이 경로에는 로컬 컨테이너 빌드가 필요하지 않습니다. 배포 출력에 플레이그라운드와 엔드포인트 링크가 제공됩니다. 배포된 에이전트의 응답과 클라우드 추적을 확인하세요. 로컬 Inspector 이벤트만으로는 클라우드 추적이 작동한다는 것을 입증할 수 없습니다.

이후 변경 시에는 `azd deploy --preview`를 사용해 지원되는 호스팅 에이전트 구성을 검토하세요. `azd ai agent monitor --follow`로 로그를 스트리밍하거나 `azd ai agent doctor`로 설정 및 액세스 문제를 진단할 수 있습니다. 배포 미리 보기는 완전한 인프라 또는 보안 검토가 아닙니다.

#### 5. 반복 가능한 품질 검사 추가

별도로 출시된 평가 확장을 설치한 후 초안 테스트 자산을 생성하세요.

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

에이전트의 의도된 동작을 설명하고 **데이터 세트 및 평가기**, 를 선택한 다음 **을 설정하세요.**. 평가를 구성하기 전에 지원되지 않는 질문 사례를 포함해 생성된 사례와 채점 기준을 검토하고 수정하세요.

```bash
azd ai eval init --name quality
```

검토한 데이터 세트와 채점 기준을 선택하고 심사 모델 배포를 확인하세요. `evals/azure.eval.yaml` 및 `azure.yaml`에 있는 평가 서비스 참조를 확인한 다음, 자산을 등록하고 실행하세요.

```bash
azd up
azd ai eval run start --eval quality
```

점수와 실패하거나 오류가 발생한 사례를 확인하세요. 평가가 완료되었다고 해서 품질 검사를 통과한 것은 아닙니다. 생성과 채점에도 모델 요금이 부과됩니다. 팀원들이 변경 사항을 비교할 수 있도록 비밀이 아닌 구성, 데이터 세트 및 채점 기준을 커밋하세요. `azd ai agent optimize` 은 호환되는 평가를 기준으로 재사용할 수 있지만, 후보를 검토한 후 명시적으로 배포하세요. 자세한 내용은 [품질 게이트 및 마이그레이션](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 을 참조하세요. 이는 이전 프로젝트와 CI에 적용됩니다.

#### 6. CI/CD에서 워크플로 재사용

이 성공적으로 완료된 후 `azd up`을 실행하고 생성된 GitHub Actions 또는 Azure DevOps 워크플로를 검토하세요. 실행기에는 `azd pipeline config` 를 설치하고 평가를 실행하는 경우 `microsoft.foundry` 도 설치하세요. 생성된 체크아웃, 로그인 및 환경 설정을 유지하세요. 설치만으로는 파이프라인이 인증되지 않습니다. `azure.ai.evaluations` 를 실행하세요.

각 단계마다 별도의 AZD 환경을 사용하고, 파이프라인 ID에 필요한 리소스 및 Foundry 권한을 부여하세요. 자격 증명은 파이프라인 비밀에 보관하거나 페더레이션 ID를 사용하세요. 평가 자산을 커밋하고 ID가 참조된 데이터 세트 및/평가기에 액세스할 수 있는지 확인하세요. 자세한 내용은 [강좌 파이프라인 예제](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) 및 [Foundry CI/CD 가이드](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. 신중하게 정리

이 환경에서 만든 **새 프로젝트의 경우**, 에서 나열한 리소스를 검토한 `azd down` 다음 확인하세요. 리소스 그룹과 그 안의 모든 항목이 삭제됩니다.

기존 **프로젝트의 경우**, `azd down` 를 실행해도 프로젝트, 호스팅 에이전트 및 기타 리소스는 그대로 유지됩니다. 원하지 않는 리소스 중 본인이 소유한 것만 [빠른 시작의 정리 안내](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)에 따라 제거하세요. 실습 하나를 정리하려고 공유 리소스 그룹을 삭제하지 마세요.

**완료 확인:** 로컬 및 클라우드 동작을 제어하는 설정을 설명하고, 로컬 및 배포된 응답을 보여 주고, 평가 결과를 검토하고, 정리 후 어떤 리소스가 남는지 확인하세요.

### 선택 사항: Microsoft Foundry Skill로 스캐폴딩

를 설치한 다음 별도의 빈 폴더를 여세요. 코딩 에이전트 호스트에 [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) 기본 Python Agent Framework Responses API 샘플을 코드 배포 모드로 스캐폴딩하고, 생성된 `azure.yaml`를 설명한 뒤 구독, 지역, 프로젝트 및 모델 배포를 제안하도록 요청하세요. Azure 리소스를 만들기 **전에 승인을 요청하고, 로컬 테스트를 실행한 후 배포 직전에 멈추도록 하세요.**, 출력을 검토하고 준비가 된 경우에만 위의 배포 단계를 계속 진행하세요.

기존 프로젝트에서는 `--template`/`-t`가 더 이상 사용되지 않는 `--manifest`/`-m` 표기를 대체합니다. 플래그를 변경해도 레거시 매니페스트나 중첩된 에이전트 구성은 마이그레이션되지 않습니다. [AI CLI 참조](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init)를 확인하세요.

### 단일 명령 배포

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### 환경별 배포

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## 모니터링 및 관찰 가능성

### Application Insights 통합

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

이 작업은 원격 분석 계측이 아니라 Insights 리소스를 프로비저닝합니다. 앱에서 아웃바운드 모델 호출 스팬을 내보내면 Application Insights Logs에서 다음 예시 쿼리를 실행하세요(필터를 실제 스팬 이름에 맞게 조정).

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### 비용 모니터링

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

실제 수신자를 사용하고 청구 범위 권한을 확인하세요. 예산은 알림을 보내지만 지출 한도는 아닙니다.

## 🔐 보안 모범 사례

### 관리 ID 구성

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 네트워크 보안

이 엔드포인트 조각에는 프라이빗 DNS 영역/그룹, VNet 링크, 애플리케이션 VNet 연결, 명시적인 공용 액세스 정책도 필요합니다. 프라이빗 엔드포인트만 만드는 것으로 공용 액세스가 비활성화되지는 않습니다.

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## 성능 최적화

### 캐싱 전략

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium은 [서비스 종료 경로](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)에 있습니다. 새 배포에는 Azure Managed Redis를 사용하고 최신 템플릿/인증 지침을 따르세요. 캐시된 AI 응답의 범위를 권한, 모델/지침 및 데이터 버전별로 지정하고 만료 시간을 설정하세요. 쿼리 텍스트만으로 비공개 응답을 공유하지 마세요.

### 자동 크기 조정 구성

**부분 리소스:** 이 크기 조정/수신 설정을 관리형 환경, 컨테이너 이미지, 리소스 한도가 포함된 완전한 Container App에 병합하세요. 복제본을 늘려도 모델 할당량은 증가하지 않습니다.

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## 일반적인 문제 해결

### 문제 1: OpenAI 할당량 초과

**증상:**
- 할당량 오류로 배포 실패
- 애플리케이션 로그에 429 오류 표시

**해결 방법:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

위의 용량 변수는 이를 사용하도록 연결된 사용자 지정 템플릿에만 적용됩니다. RAG 샘플에는 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`를 사용하세요. 기존 리소스를 그대로 다른 지역으로 이동하기 위해 `AZURE_LOCATION`를 변경하지 마세요. 새 지역에는 별도의 환경을 만들고 마이그레이션/정리 계획을 세우세요.

### 문제 2: 인증 실패

**증상:**
- AI 서비스를 호출할 때 401/403 오류
- "액세스 거부" 메시지

**해결 방법:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### 문제 3: 모델 배포 문제

**증상:**
- 배포에서 모델을 사용할 수 없음
- 특정 모델 버전에서 오류 발생

**해결 방법:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## 템플릿 예제

다음은 순차적으로 실행하는 명령이 아니라 대안입니다. 각 템플릿은 별도의 빈 디렉터리에서 시작하세요. 명시적인 `.` 대상은 현재 디렉터리에서 초기화가 이루어지도록 합니다. 그렇지 않으면 최신 AZD가 템플릿 이름의 하위 디렉터리를 만들 수 있지만 셸의 작업 디렉터리는 변경되지 않습니다.

### RAG 채팅 애플리케이션(Python)

<strong>리포지토리</strong>: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

<strong>서비스</strong>: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

<strong>설명</strong>: Azure AI Search 검색 기능을 사용해 문서에 대한 질문에 답변하는 RAG 채팅 참조 애플리케이션입니다. 사용하기 전에 현재 샘플에서 지원하는 모델, 선택적 기능, 비용 지침 및 프로덕션 강화 방법을 검토하세요. 샘플을 배포한다고 해서 애플리케이션이 프로덕션 준비를 마치는 것은 아닙니다.

**빠른 시작**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG 채팅 애플리케이션(.NET)

<strong>리포지토리</strong>: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

<strong>서비스</strong>: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

<strong>설명</strong>: Python RAG 채팅 샘플의 .NET/C# 버전입니다. ASP.NET Core Minimal API와 Blazor WebAssembly 프런트엔드로 구축되었습니다. 음성 채팅, GPT-4o-mini 비전 지원, 함께 사용할 수 있는 .NET MAUI Blazor Hybrid 데스크톱/모바일 클라이언트가 포함되어 있습니다.

**빠른 시작**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG 채팅 애플리케이션(Java)

<strong>리포지토리</strong>: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

<strong>서비스</strong>: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

<strong>설명</strong>: AI 오케스트레이션에 Langchain4J를 사용하는 RAG 채팅 샘플의 Java 버전입니다. 마이크로서비스 이벤트 기반 아키텍처, 여러 검색 전략(텍스트, 벡터, 하이브리드), Azure Document Intelligence를 사용한 문서 업로드, Azure Container Apps 또는 Azure Kubernetes Service 배포를 지원합니다.

**빠른 시작**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry를 사용하는 엔터프라이즈 소매 코파일럿

<strong>리포지토리</strong>: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

<strong>서비스</strong>: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

<strong>설명</strong>: Microsoft Foundry와 Prompty를 사용하는 엔드투엔드 소매 RAG 코파일럿입니다. 제품 카탈로그 및 고객 주문 데이터를 기반으로 답변하는 Contoso Outdoor 소매업체 챗봇입니다. 전체 GenAIOps 워크플로를 보여 줍니다. Prompty로 프로토타입을 만들고, AI 지원 평가기로 평가한 다음, AZD를 통해 Container Apps에 배포합니다.

**빠른 시작**:
```bash
azd init --template contoso-chat .
azd up
```

### 창작 글쓰기 멀티 에이전트 애플리케이션

<strong>리포지토리</strong>: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

<strong>서비스</strong>: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

<strong>설명</strong>: Prompty를 사용한 AI 에이전트 오케스트레이션을 보여 주는 멀티 에이전트 샘플입니다. 조사 에이전트(Azure AI Agent Service의 Bing Grounding), 제품 에이전트(Azure AI Search), 작성 에이전트 및 편집 에이전트가 협업해 충분한 조사를 거친 기사를 작성합니다. GitHub Actions의 평가 기능을 포함한 CI/CD가 포함되어 있습니다.

**빠른 시작**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### 서버리스 RAG 채팅(JavaScript/TypeScript)

<strong>리포지토리</strong>: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

<strong>서비스</strong>: Azure OpenAI + Azure Functions + Azure Static Web Apps + NoSQL용 Azure Cosmos DB + LangChain.js

<strong>설명</strong>: API에는 Azure Functions를, 호스팅에는 Azure Static Web Apps를 사용하는 LangChain.js 기반의 완전한 서버리스 RAG 챗봇입니다. Azure Cosmos DB를 벡터 저장소와 채팅 기록 데이터베이스로 모두 사용합니다. 비용 없이 테스트할 수 있도록 Ollama를 사용한 로컬 개발을 지원합니다.

**빠른 시작**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### 데이터 기반 채팅 솔루션 액셀러레이터

<strong>리포지토리</strong>: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

<strong>서비스</strong>: Microsoft Foundry + Azure Container Apps(웹/API/수집) + Cosmos DB를 사용하는 Azure AI Search 또는 pgvector를 사용하는 PostgreSQL

<strong>설명</strong>: 인용이 포함된 문서 기반 채팅 액셀러레이터입니다. 현재 샘플은 Container Apps에서 React 프런트엔드, FastAPI 백엔드 및 Functions 수집 작업자를 호스팅합니다. 오케스트레이터 옵션으로 Agent Framework와 LangGraph를 사용할 수 있습니다. 데이터베이스/검색 옵션은 배포 시 선택합니다. 이는 시작점이지 바로 사용할 수 있는 프로덕션 시스템이 아닙니다. 이전 App Service, Semantic Kernel 또는 Prompt Flow 버전이 현재 기본값을 설명한다고 가정하지 마세요.

**빠른 시작**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI 여행 에이전트 — 멀티 에이전트 MCP 오케스트레이션

<strong>리포지토리</strong>: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

<strong>서비스</strong>: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP 서버(.NET, Python, Java, TypeScript)

<strong>설명</strong>: 세 가지 프레임워크(LangChain.js, LlamaIndex.TS 및 Microsoft Agent Framework)를 사용한 멀티 에이전트 AI 오케스트레이션 참조 애플리케이션입니다. OpenTelemetry 모니터링과 함께 서버리스 Azure Container Apps로 배포되는 네 가지 언어의 MCP(Model Context Protocol) 서버가 포함되어 있습니다.

**빠른 시작**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **더 많은 템플릿 둘러보기**: 현재 사용 가능한 언어 및 시나리오별 템플릿은 [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai)에서 확인하세요. 링크된 각 예제는 이 과정에서 제공하는 로컬 예제가 아니라 외부 리포지토리입니다. 배포 전에 최신 사전 요구 사항 및 프로덕션 지침을 확인하세요.

## 다음 단계

1. **예제 사용해 보기**: 사용 사례에 맞는 사전 제작 템플릿으로 시작합니다
2. **필요에 맞게 사용자 지정하기**: 인프라와 애플리케이션 코드를 수정합니다
3. **모니터링 추가하기**: 포괄적인 관찰 가능성을 구현합니다
4. **비용 최적화하기**: 예산에 맞게 구성을 세밀하게 조정합니다
5. **배포 보안 강화하기**: 엔터프라이즈 보안 패턴을 구현합니다
6. **프로덕션 규모로 확장하기**: 다중 지역 및 고가용성 기능을 추가합니다

## 🎯 실습 과제

### 과제 1: Microsoft Foundry Models 채팅 앱 배포(30분)
<strong>목표</strong>: AI 채팅 참조 애플리케이션을 배포하고 테스트합니다

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**성공 기준:**
- [ ] 할당량 오류 없이 배포 완료
- [ ] 브라우저에서 채팅 인터페이스에 액세스 가능
- [ ] 질문하고 AI 기반 응답을 받을 수 있음
- [ ] Application Insights에 원격 분석 데이터가 표시됨
- [ ] 리소스를 성공적으로 정리함

**비용:** 배포 전에 샘플의 최신 비용 가이드와 선택한 SKU를 확인하세요. 리소스를 삭제할 때까지 요금이 계속 청구되며, 모든 구성에 적용되는 고정된 30분 예상 비용은 없습니다.

### 과제 2: 다중 모델 배포 구성(45분)
<strong>목표</strong>: 서로 다른 구성으로 여러 AI 모델을 배포합니다

**시작 지점:** 기존 Azure OpenAI 계정과 이 파일을 호출할 수 있는 AZD 리소스 그룹 모듈입니다. 편집기를 사용해 다음 내용으로 `infra/ai-models.bicep`를 만드세요. `infra/` 아래에 있다는 이유만으로 자동 배포되지는 않습니다.

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

계정을 소유하는 리소스 그룹 범위 모듈에서 모듈 호출을 추가합니다(기호 이름을 실제 계정에 맞게 조정).

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

두 모듈 모두에 동일한 배포를 선언하지 마세요. AZD 진입점이 구독 범위라면 리소스 그룹 범위의 하위 모듈에서 이를 호출하고 상대 경로를 조정하세요. 해당 컨테이닝 모듈을 `az bicep build --file <path-to-containing-module>`로 빌드한 다음:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**성공 기준:**
- [ ] 여러 모델이 성공적으로 배포됨
- [ ] 서로 다른 용량 설정이 적용됨
- [ ] API를 통해 모델에 액세스 가능
- [ ] 애플리케이션에서 두 모델 모두 호출 가능

### 과제 3: 비용 모니터링 구현(20분)
<strong>목표</strong>: 예산 알림 및 비용 추적을 설정합니다

**시작 지점:** 위의 예산 패턴과 리소스 그룹 범위 인프라 모듈입니다. 편집기를 사용해 이 리소스를 추가하고 매개 변수 매핑에서 `budgetStartDate`를 전달하세요(이미 선언된 매개 변수라면 중복 선언하지 마세요). 수신자를 바꾸고 예산 쓰기 권한이 있는지 확인하세요.

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

예상 결과: 응답에 `amount: 200`, 두 임계값 및 수신자가 포함됩니다. 실제 요금은 포털의 Cost Management에서 확인하세요. 비용 데이터는 지연되어 표시되며 짧은 실습 중에는 알림이 발생하지 않을 수 있습니다.

**성공 기준:**
- [ ] Azure에 예산 알림이 생성됨
- [ ] 이메일 알림이 구성됨
- [ ] Azure Portal에서 비용 데이터를 볼 수 있음
- [ ] 예산 임계값이 적절하게 설정됨

## 💡 자주 묻는 질문

<details>
<summary><strong>개발 중 Microsoft Foundry Models 비용을 줄이려면 어떻게 해야 하나요?</strong></summary>

1. **가격 확인**: Azure OpenAI 모델에는 매월 50,000토큰을 무료로 제공하는 보편적인 무료 사용량이 없습니다
2. **용량 적정화**: 이러한 Standard 텍스트 모델에서 용량 `10`는 일반적으로 10 TPM이 아니라 10,000 TPM을 나타냅니다. 이 속도 제한을 낮춰도 토큰당 가격은 줄어들지 않습니다
3. **azd down 사용**: 개발에 사용하지 않을 때 임시 리소스를 삭제합니다(이는 할당 해제가 아닙니다)
4. **응답 캐시**: 반복되는 쿼리에 Redis 캐시를 구현합니다
5. **프롬프트 엔지니어링 사용**: 효율적인 프롬프트로 토큰 사용량을 줄입니다

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models와 OpenAI API의 차이점은 무엇인가요?</strong></summary>

**Microsoft Foundry Models**:
- 엔터프라이즈 보안 및 규정 준수
- 프라이빗 네트워크 통합
- SLA 보장
- 관리 ID 인증
- 더 높은 할당량 사용 가능

**OpenAI API**: 자체 모델 가용성, 가격, 인증 및 엔터프라이즈 연결 옵션을 갖춘 별도의 공급자/API 서비스입니다. 공용 인터넷만 사용하거나 항상 모델을 가장 먼저 제공한다고 가정하지 말고 최신 서비스를 비교하세요.

조직의 요구 사항에 따라 선택하세요. 이 과정의 Azure 전용 관리 ID 및 프라이빗 링크 예제는 Azure 호스팅 서비스에 적용되며 Foundry 카탈로그의 모든 모델/공급자에 적용되는 것은 아닙니다.
</details>

<details>
<summary><strong>Microsoft Foundry Models 할당량 초과 오류는 어떻게 처리하나요?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>Microsoft Foundry Models에서 자체 데이터를 사용할 수 있나요?</strong></summary>

네! RAG(검색 증강 생성)에는 <strong>Azure AI Search</strong>를 사용하세요.

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) 템플릿을 참조하세요.
</details>


<summary><strong>AI 모델 엔드포인트를 어떻게 보호하나요?</strong></summary>

**모범 사례**:
1. 관리 ID 사용(API 키 사용 안 함)
2. 프라이빗 엔드포인트 사용
3. 네트워크 보안 그룹 구성
4. 속도 제한 구현
5. 비밀 정보에 Azure Key Vault 사용

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## 커뮤니티 및 지원

- **Microsoft Foundry Discord**: [#Azure 채널](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [이슈 및 토론](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [공식 문서](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [skills.sh의 Microsoft Foundry 스킬](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - `npx skills add microsoft/github-copilot-for-azure`을 사용해 편집기에서 Azure + Foundry 에이전트 스킬 설치

---

**챕터 탐색:**
- **📚 과정 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 2장 - AI 우선 개발
- **⬅️ 이전 챕터**: [1장: 첫 프로젝트](../chapter-01-foundation/first-project.md)
- **➡️ 다음**: [AI 에이전트](agents.md)
- **🚀 다음 챕터**: [3장: 구성](../chapter-03-configuration/configuration.md)

**도움이 필요하신가요?** 커뮤니티 토론에 참여하거나 저장소에 이슈를 등록하세요. Azure AI + AZD 커뮤니티가 여러분의 성공을 도와드립니다!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->