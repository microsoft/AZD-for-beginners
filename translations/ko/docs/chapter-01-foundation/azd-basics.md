# AZD 기초 - 핵심 개념 및 기본 사항

**장 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 1장 - 기초 및 빠른 시작
- **⬅️ 이전**: [강좌 개요](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ 다음**: [설치 및 설정](installation.md)
- **🚀 다음 장**: [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 소개

> 기준 검토일 `azd 1.37.2` (2026년 11월). Bash 명령의 인용된 자리 표시자는 실제 값으로 바꿔야 합니다. 템플릿 워크플로에서는 `.` 를 사용해 현재 디렉터리를 초기화합니다. 디렉터리 인수가 없으면 템플릿 초기화 과정에서 하위 디렉터리가 생성되며 셸의 현재 작업 디렉터리는 변경되지 않습니다. 고급 코드 조각은 예시일 뿐, 완전한 프로젝트가 아닙니다.

이 강의에서는 Azure Developer CLI (azd)를 소개합니다. 이 강력한 명령줄 도구는 로컬 개발부터 Azure 배포까지의 여정을 빠르게 진행하도록 도와줍니다. 기본 개념과 핵심 기능을 배우고 azd가 클라우드 네이티브 애플리케이션 배포를 어떻게 간소화하는지 알아봅니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.
- Azure Developer CLI가 무엇이며 주된 용도가 무엇인지 이해하기
- 템플릿, 환경, 서비스의 핵심 개념 배우기
- 템플릿 기반 개발 및 코드형 인프라를 비롯한 주요 기능 살펴보기
- azd 프로젝트 구조와 워크플로 이해하기
- 개발 환경에 맞게 azd를 설치하고 구성할 준비하기

## 학습 성과

이 강의를 마치면 다음을 할 수 있습니다.
- 현대적인 클라우드 개발 워크플로에서 azd의 역할 설명하기
- azd 프로젝트 구조의 구성 요소 식별하기
- 템플릿, 환경, 서비스가 서로 어떻게 연동되는지 설명하기
- azd를 사용한 코드형 인프라의 이점 이해하기
- 여러 azd 명령과 그 용도 파악하기

## Azure Developer CLI란 무엇인가 (azd)?

Azure Developer CLI (azd) 는 로컬 개발부터 Azure 배포까지의 여정을 빠르게 진행하도록 설계된 명령줄 도구입니다. Azure에서 클라우드 네이티브 애플리케이션을 빌드, 배포, 관리하는 과정을 간소화합니다.

### azd로 무엇을 배포할 수 있나요?

azd는 다양한 워크로드를 지원하며, 지원 범위는 계속 늘어나고 있습니다. 현재 azd를 사용해 다음을 배포할 수 있습니다.

| 워크로드 유형 | 예시 | 동일한 워크플로? |
|---------------|----------|----------------|
| **기존 애플리케이션** | 웹 앱, REST API, 정적 사이트 | ✅ `azd up` |
| **서비스 및 마이크로서비스** | Container Apps, Function Apps, 다중 서비스 백엔드 | ✅ `azd up` |
| **AI 기반 애플리케이션** | Microsoft Foundry Models를 사용하는 채팅 앱, AI Search를 활용하는 RAG 솔루션 | ✅ `azd up` |
| **지능형 에이전트** | Foundry 호스팅 에이전트, 다중 에이전트 오케스트레이션 | ✅ `azd up` |

핵심은 **배포하는 대상에 관계없이 azd 수명 주기는 동일하다는 것입니다**. 간단한 웹사이트든 정교한 AI 에이전트든 프로젝트를 초기화하고, 인프라를 프로비저닝하고, 코드를 배포하고, 앱을 모니터링한 뒤 정리합니다.

이러한 일관성은 의도된 설계입니다. azd는 AI 기능을 애플리케이션이 사용할 수 있는 또 하나의 서비스로 취급하며, 근본적으로 다른 것으로 보지 않습니다. azd의 관점에서 Microsoft Foundry Models 기반 채팅 엔드포인트는 구성하고 배포할 또 하나의 서비스일 뿐입니다.

### 🎯 AZD를 사용해야 하는 이유: 실제 사례 비교

데이터베이스가 포함된 간단한 웹 앱의 배포를 비교해 보겠습니다.

#### ❌ AZD 미사용: 수동 Azure 배포 (30분 이상)

**실행 가능한 애플리케이션 시작 템플릿이 아닌 Bash 비교 예시.** 이 예시는 기존 애플리케이션 코드, 고유한 리소스 이름, Azure CLI 인증 및 필요한 CLI 확장이 있다고 가정합니다. 지원되는 종단 간 경로를 사용하려면 아래 템플릿 실습을 진행하세요.

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**문제점:**
- ❌ 기억하고 순서대로 실행해야 하는 명령이 15개 이상
- ❌ 30~45분의 수작업
- ❌ 실수하기 쉬움 (오타, 잘못된 매개 변수)
- ❌ 자격 증명을 명시적으로 처리해야 하며, 디버그 로그와 셸 추적에 노출될 수 있음
- ❌ 실패 시 자동 롤백 없음
- ❌ 팀원이 동일한 작업을 재현하기 어려움
- ❌ 실행할 때마다 결과가 다름 (재현 불가)

#### ✅ AZD 사용: 자동화된 배포 (명령 5개, 10~15분)

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**이점:**
- ✅ **명령 5개** 수동 단계 15개 이상과 비교
- ✅ **10~15분** 전체 소요 시간 (대부분 Azure 작업 대기 시간)
- ✅ **수동 작업으로 인한 실수 감소** - 일관된 템플릿 기반 워크플로
- ✅ **안전한 비밀 정보 처리** - 많은 템플릿에서 Azure 관리형 비밀 저장소 사용
- ✅ **반복 가능한 배포** - 매번 동일한 워크플로
- ✅ **반복 가능한 인프라 정의** - 할당량, 지역 가용성, 템플릿 버전에 따라 달라질 수 있음
- ✅ **팀에서 사용하기 편리** - 누구나 동일한 명령으로 배포 가능
- ✅ **코드형 인프라** - 버전 관리되는 Bicep 템플릿
- ✅ **템플릿에 정의된 모니터링** - 템플릿에 포함된 경우 Application Insights 사용

### 시간 및 안정성

위 소요 시간은 추정치이며 벤치마크 결과가 아닙니다. azd는 함께 조율해야 하는 명령 수를 줄여 주지만 배포 시간을 보장하거나 오류를 없애거나 애플리케이션/및 데이터베이스의 자동 롤백을 제공하지는 않습니다. 정상 작동하는 버전은 소스 제어에 보관하고 복구 절차를 테스트하세요.

## 핵심 개념

### 템플릿
템플릿은 azd의 기반입니다. 템플릿에는 다음이 포함됩니다.
- **애플리케이션 코드** - 소스 코드 및 종속성
- **인프라 정의** - Bicep 또는 Terraform으로 정의한 Azure 리소스
- **구성 파일** - 설정 및 환경 변수
- **배포 스크립트** - 자동화된 배포 워크플로

### 환경
환경은 서로 다른 배포 대상을 나타냅니다.
- <strong>개발</strong> - 테스트 및 개발용
- <strong>스테이징</strong> - 프로덕션 전 환경
- <strong>프로덕션</strong> - 실제 서비스 환경

각 환경은 자체적으로 다음을 유지합니다.
- 환경 이름 및 값. 리소스 격리는 인프라 템플릿에 따라 달라집니다
- 구성 설정
- 배포 상태

### 서비스
의 서비스는 `azure.yaml` 배포 가능한 애플리케이션 구성 요소를 나타냅니다.
- <strong>프런트엔드</strong> - 웹 애플리케이션, SPA
- <strong>백엔드</strong> - API, 마이크로서비스

데이터베이스와 스토리지는 일반적으로 인프라 리소스로 프로비저닝하며, 다음과 같은 `host: postgres`.

## 주요 기능

### 1. 템플릿 기반 개발
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. 코드형 인프라
- **Bicep** - Azure 전용 도메인 언어
- **Terraform** - 멀티 클라우드 인프라 도구
- Bicep은 ARM 템플릿으로 컴파일됩니다. 원시 ARM JSON은 별도로 내장된 기능이 아닙니다 `infra.provider`.

### 3. 통합 워크플로
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ 미리 보기로 안전하게 인프라 계획하기
이 `azd provision --preview` 명령은 안전한 배포에 큰 도움이 됩니다.
- **드라이 런 분석** - 생성, 수정 또는 삭제될 항목 표시
- **인프라 적용 없음** - 공급자 변경 사항을 검토합니다. 후크는 부작용이 있는 명령을 실행할 수 있으므로 먼저 프로젝트 후크를 확인하세요
- **팀 협업** - 배포 전에 미리 보기 결과 공유
- **비용 계획을 위한 입력 자료** - 제안된 SKU를 확인한 뒤 Azure 가격 계산기로 가격을 산정합니다. 미리 보기에서는 가격을 계산하지 않습니다

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 시각 자료: AZD 개발 워크플로

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**워크플로 설명:**
1. <strong>초기화</strong> - 템플릿 또는 새 프로젝트로 시작
2. <strong>인증</strong> - Azure 인증
3. <strong>환경</strong> - 격리된 배포 환경 생성
4. **미리 보기** - 🆕 항상 인프라 변경 사항을 먼저 미리 확인 (안전한 방법)
5. <strong>프로비저닝</strong> - Azure 리소스 생성/및 업데이트
6. <strong>배포</strong> - 애플리케이션 코드 푸시
7. <strong>모니터링</strong> - 애플리케이션 성능 관찰
8. <strong>반복</strong> - 변경 사항을 적용하고 코드를 다시 배포
9. <strong>정리</strong> - 작업을 마치면 리소스 제거

### 4. 환경 관리
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. 확장 및 AI 명령

azd는 확장 시스템을 사용해 핵심 CLI에 기능을 추가합니다. AI 워크로드에 특히 유용합니다.

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**에이전트의 전체 수명 주기.** GA `microsoft.foundry` 번들에는 `azure.ai.agents` 및 다른 핵심 확장 6개가 포함됩니다. 평가를 위해 `azure.ai.evaluations` 를 별도로 설치하세요. 이 워크플로에서는 `azd >= 1.37.0` 를 사용하세요. 처음부터 모두 설치할 필요는 없습니다.

| 단계 | 명령 | 기능 |
|-------|---------|--------------|
| **골격 생성** | `azd ai agent init --template <path-to-azure.yaml>` | 최신 에이전트 프로젝트 템플릿 사용 |
| **로컬 실행** | `azd ai agent run`, 다음으로 `azd ai agent invoke --local "Test prompt"` 를 다른 터미널에서 실행 | Agent Inspector에서 로컬 활동을 확인합니다. 모델 호출에는 여전히 Azure를 사용합니다 |
| <strong>배포</strong> | `azd deploy` | 코드 모드 호스팅 에이전트의 경우 원격 Foundry 빌드를 위해 소스 코드를 업로드 |
| <strong>테스트</strong> | `azd ai agent invoke` | 에이전트를 호출하고 응답 시간 확인 |
| <strong>측정</strong> | `azd ai eval init`, `generate`, `run start` | 별도 확장을 사용해 평가를 구성, 배포 및 실행 |
| <strong>개선</strong> | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 호환되는 평가를 재사용해 에이전트 최적화 |
| <strong>검사</strong> | `azd ai agent endpoint show` | 라이브 엔드포인트 구성 보기 |
| <strong>정리</strong> | `azd ai agent delete` | 호스팅된 에이전트와 모든 버전 삭제 |

> 먼저 [GA 호스팅 에이전트 안내](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)를 진행하세요. 여기서는 사전 요구 사항, 프로비저닝, 안전한 정리를 다룹니다. 확장에 관한 자세한 내용은 [AZD AI CLI 명령](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 참조를 확인하세요.

## 📁 프로젝트 구조

일반적인 azd 프로젝트 구조는 다음과 같습니다.
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 구성 파일

### azure.yaml
기본 프로젝트 구성 파일:
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
기본 환경을 프로젝트 로컬에서 지정 (예시이며 azd에서 관리):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 실습과 함께하는 일반적인 워크플로

> **💡 💡 학습 팁:** AZD 기술을 차근차근 익히려면 이 실습을 순서대로 진행하세요.

### 🎯 실습 1: 첫 프로젝트 초기화

**목표:** AZD 프로젝트를 만들고 구조 살펴보기

**단계:**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ 완료 기준:** azure.yaml, infra/및 src/ 디렉터리가 생성되었습니다

---

### 🎯 실습 2: Azure에 배포

**목표:** 종단 간 배포 완료

**단계:**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**예상 소요 시간:** 10~15분  
**✅ 완료 기준:** 브라우저에서 애플리케이션 URL 열기

---

### 🎯 실습 3: 여러 환경 사용

**목표:** dev 및 staging에 배포

**단계:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ 완료 기준:** Azure Portal에 별도의 리소스 그룹 2개가 표시됩니다

**정리:** 실습 3에서는 요금이 부과되는 두 번째 배포가 생성됩니다. 마치면 두 배포를 모두 삭제하세요.

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ 삭제 작업으로 정리: `azd down --force --purge`

선택한 환경의 Azure 리소스를 삭제하려는 경우에만 다음을 실행하세요.

```bash
azd down --force --purge
```

**수행 내용:**
- `--force`: 확인 메시지 없이 실행
- `--purge`: 지원되는 일시 삭제 리소스도 영구 삭제 (예: Key Vault)의 경우 제거 보호가 허용하는 범위에서 삭제됩니다. 로컬 `.azure/` 디렉터리는 삭제하지 않습니다.

**사용 시점:** 폐기 가능한 환경을 더 이상 사용하지 않을 때 실행하세요. 인증, 할당량 또는 구성 오류가 발생했을 때 삭제 작업을 첫 번째 해결 방법으로 사용하지 마세요.

---

## 🎪 기존 워크플로 참고 자료

### 새 프로젝트 시작하기
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### 개발 주기
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## 이해 `azd down --force --purge`
이 `azd down --force --purge` 명령은 azd 환경과 관련된 모든 리소스를 완전히 삭제하는 강력한 방법입니다. 각 플래그의 기능은 다음과 같습니다.
```
--force
```
- 확인 메시지를 생략합니다.
- 수동 입력이 불가능한 자동화 또는 스크립트 작업에 유용합니다.
- 권한, 제거 보호 또는 삭제 실패를 우회하지는 않습니다.

```
--purge
```
추가 확인 없이 지원되는 일시 삭제 Azure 리소스를 영구적으로 삭제합니다. 제거 보호와 권한은 계속 적용됩니다. 이 명령은 **하지 않습니다** 로컬 환경이나 `.azure/` 폴더를 삭제하지 않습니다.


### 둘 다 사용하는 이유는 무엇인가요?
선택한 환경의 Azure 리소스를 삭제하고 복구 가능한 리소스를 제거하려는 경우에만 두 옵션을 모두 사용하세요. 이는 파괴적인 정리 작업이며 일반적인 문제 해결이나 로컬 상태 초기화 방법이 아닙니다.

Azure Portal에서 리소스를 수동으로 삭제한 뒤나 템플릿, 환경 또는 리소스 그룹 이름 지정 규칙을 변경할 때 특히 유용합니다.


### 여러 환경 관리
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 인증 및 자격 증명

배포 인증 (`azd auth login`) 과 애플리케이션 SDK 인증 (`DefaultAzureCredential`)을 구분하세요. 두 가지는 별개입니다. azd는 기본적으로 Azure CLI 자격 증명을 사용하지 않습니다.

### Azure CLI 인증 (`az login`)

실행 `azd auth login` 하여 azd를 인증하세요. 다음 Azure CLI 명령은 선택 사항이며, `az` 명령을 별도로 인증합니다.

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### 인증 흐름
1. **대화형 로그인**: 기본 브라우저에서 인증을 시작합니다
2. **디바이스 코드 흐름**: 브라우저에 접근할 수 없는 환경용
3. **서비스 주체**: 자동화 및 CI/CD 시나리오용
4. **관리 ID**: Azure에서 호스팅되는 애플리케이션용

### DefaultAzureCredential 체인

`DefaultAzureCredential` 은 특정 순서에 따라 여러 자격 증명 소스를 자동으로 시도하여 간소화된 인증 환경을 제공하는 자격 증명 유형입니다:

#### 애플리케이션 SDK 자격 증명 체인

정확한 체인은 Azure Identity SDK의 언어, 버전, 설치된 플러그인 및 옵션에 따라 다릅니다. 이 다이어그램은 개념을 설명하기 위한 것이며, 고정된 azd 인증 순서를 나타내지 않습니다. 최신 SDK에는 Azure Developer CLI 자격 증명도 포함될 수 있습니다.
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### 1. 환경 변수
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. 워크로드 ID (Kubernetes/GitHub Actions)
다음 환경에서 자동으로 사용됩니다:
- Azure Kubernetes Service (AKS) 및 워크로드 ID
- OIDC 페더레이션을 사용하는 GitHub Actions
- 기타 페더레이션 ID 시나리오

#### 3. 관리 ID
다음과 같은 Azure 리소스용:
- 가상 머신
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. 개발자 도구 통합
- **Visual Studio**: 로그인한 계정을 자동으로 사용
- **VS Code**: 지원 여부는 SDK 및 지원되는 브로커에 따라 달라집니다/플러그인 설정
- **Azure CLI**: 사용 `az login` 자격 증명 (로컬 개발에서 가장 일반적으로 사용됨)

### AZD 인증 설정

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### 인증 모범 사례

#### 로컬 개발 환경
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI/CD 파이프라인
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### 프로덕션 환경
- 사용 **관리 ID** Azure 리소스에서 실행할 때
- 사용 **서비스 주체** 자동화 시나리오에 사용
- 코드나 구성 파일에 자격 증명을 저장하지 마세요
- 사용 **Azure Key Vault** 중요한 구성 정보를 위해

### 일반적인 인증 문제와 해결 방법

#### 문제: "구독을 찾을 수 없음"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### 문제: "권한이 부족함"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### 문제: "토큰 만료"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### 시나리오별 인증

#### 로컬 개발
```bash
# Personal development account
az login
azd auth login
```

#### 팀 개발
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### 다중 테넌트 시나리오
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### 보안 고려 사항

1. **자격 증명 저장**: 소스 코드에 자격 증명을 절대 저장하지 마세요
2. **범위 제한**: 서비스 주체에 최소 권한 원칙을 적용하세요
3. **토큰 교체**: 서비스 주체 암호를 정기적으로 교체하세요
4. **감사 추적**: 인증 및 배포 활동을 모니터링하세요
5. **네트워크 보안**: 가능하면 프라이빗 엔드포인트를 사용하세요

### 인증 문제 해결

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## 명령 검색

### 검색
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### 프로젝트 관리
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### 모니터링
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## 모범 사례

### 1. 의미 있는 이름 사용
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. 템플릿 활용
- 기존 템플릿으로 시작하세요
- 필요에 맞게 사용자 지정하세요
- 조직에서 재사용할 수 있는 템플릿을 만드세요

### 3. 환경 격리
- 개발 환경을 별도로 사용하세요/스테이징/프로덕션
- 로컬 컴퓨터에서 프로덕션 환경에 직접 배포하지 마세요
- CI/프로덕션 배포에 CD 파이프라인을 사용하세요

### 4. 구성 관리
- 비밀에는 관리 ID와 Key Vault를 사용하세요. 일반 `azd env set` 값은 로컬에 평문으로 저장됩니다
- 구성을 버전 관리에 보관하세요
- 환경별 설정을 문서화하세요

## 학습 단계

### 초급 (1~2주차)
1. azd를 설치하고 인증하세요
2. 간단한 템플릿을 배포하세요
3. 프로젝트 구조를 이해하세요
4. 기본 명령을 익히세요 (up, down, deploy)

### 중급 (3~4주차)
1. 템플릿을 사용자 지정하세요
2. 여러 환경을 관리하세요
3. 인프라 코드를 이해하세요
4. CI 설정/CD 파이프라인

### 고급 (5주차 이상)
1. 사용자 지정 템플릿을 만드세요
2. 고급 인프라 패턴
3. 다중 지역 배포
4. 엔터프라이즈급 구성

## 다음 단계

**📖 1장 학습 계속하기:**
- [설치 및 설정](installation.md) azd를 설치하고 구성하세요
- [첫 번째 프로젝트](first-project.md) 실습 튜토리얼을 완료하세요
- [구성 가이드](../chapter-03-configuration/configuration.md) 고급 구성 옵션

**🎯 다음 장으로 넘어갈 준비가 되었나요??**
- [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md) AI 애플리케이션 개발을 시작하세요

## 추가 리소스

- [Azure Developer CLI 개요](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [템플릿 갤러리](https://azure.github.io/awesome-azd/)
- [커뮤니티 샘플](https://github.com/Azure-Samples)

---

## 🙋 자주 묻는 질문

### 일반 질문

**질문: AZD와 Azure CLI의 차이점은 무엇인가요?**

답변: Azure CLI (`az`) 는 개별 Azure 리소스를 관리하는 도구입니다. AZD (`azd`) 는 전체 애플리케이션을 관리하는 도구입니다:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**다음과 같이 생각해 보세요:**
- `az` = 레고 블록 하나하나를 다루는 것
- `azd` = 완성된 레고 세트를 다루는 것

---

**질문: AZD를 사용하려면 Bicep이나 Terraform을 알아야 하나요?**

답변: 아니요! 템플릿으로 시작하세요:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

나중에 인프라를 사용자 지정하기 위해 Bicep을 배울 수 있습니다. 템플릿은 학습에 활용할 수 있는 작동 예제를 제공합니다.

---

**질문: AZD 템플릿을 실행하는 데 비용이 얼마나 드나요?**

답변: 비용은 지역, SKU, 가동 시간, 데이터베이스 모드 및 모델 사용량에 따라 달라집니다. 개발 환경도 유휴 상태에서 상당한 월별 요금이 발생할 수 있으므로, 보편적으로 적용되는 $50~150 범위라고 가정하지 마세요:

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**유용한 팁:** 가능한 경우 무료 티어를 사용하세요:
- App Service: F1 (무료) 티어
- Azure OpenAI: 일반적으로 보장되는 월별 무료 토큰 할당량은 없습니다. 현재 모델 및 요금제 가격을 확인하세요
- Cosmos DB: 자격 요건을 충족하는 프로비저닝 처리량 계정은 무료 티어를 선택할 수 있습니다. 서버리스 템플릿은 자동으로 무료 티어 자격을 갖추지 않습니다

---

**질문: 기존 Azure 리소스에 AZD를 사용할 수 있나요?**

답변: 네. 하지만 새로 시작하는 편이 더 쉽습니다. AZD는 전체 수명 주기를 관리할 때 가장 효과적입니다. 기존 리소스를 사용하는 경우:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**질문: 프로젝트를 팀원과 공유하려면 어떻게 해야 하나요?**

답변: AZD 프로젝트를 Git에 커밋하세요 (단, .azure 폴더는 커밋하지 마세요):

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

모든 팀원이 동일한 템플릿으로 똑같은 인프라를 사용할 수 있습니다.

---

### 문제 해결 질문

**질문: "azd up"이 중간에 실패했어요. 어떻게 해야 하나요?**

답변: 오류를 확인하고 수정한 다음 다시 시도하세요:

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

**가장 흔한 문제:** 잘못된 Azure 구독이 선택됨
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**질문: 리소스를 다시 프로비저닝하지 않고 코드 변경 사항만 배포하려면 어떻게 해야 하나요?**

답변: 다음을 사용하세요 `azd deploy` 대신 `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

속도 비교:
- `azd up`: 10~15분 (인프라 프로비저닝)
- `azd deploy`: 2~5분 (코드만)

---

**질문: 인프라 템플릿을 사용자 지정할 수 있나요?**

답변: 네! 의 Bicep 파일을 편집하세요 `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**팁:** 작은 변경부터 시작하세요. 먼저 SKU를 바꾸세요:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**질문: AZD가 만든 모든 항목을 삭제하려면 어떻게 해야 하나요?**

답변: 명령 하나로 모든 리소스를 제거할 수 있습니다:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**다음과 같은 경우에는 항상 이 명령을 실행하세요:**
- 템플릿 테스트를 마친 경우
- 다른 프로젝트로 전환하는 경우
- 새로 시작하려는 경우

**비용 확인:** Azure에서 삭제를 확인하고 남아 있는/공유 리소스가 있는지 확인하세요. 이미 발생한 요금은 계속 적용됩니다.

---

**질문: Azure Portal에서 실수로 리소스를 삭제하면 어떻게 되나요?**

답변: AZD 상태가 실제 리소스와 일치하지 않을 수 있습니다. 깨끗하게 다시 시작하려면:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### 고급 질문

**질문: CI/CD 파이프라인에서 AZD를 사용할 수 있나요?**

답변: 네! GitHub Actions 예시:

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**질문: 비밀 및 민감한 데이터를 어떻게 처리하나요?**

답변: Key Vault를 명시적으로 사용하세요. `azd env set` 는 일반 값을 로컬 환경 파일에 기록합니다. 볼트를 자동으로 만들거나, 역할을 할당하거나, 애플리케이션에 비밀을 주입하지는 않습니다.

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

적절한 볼트 권한이 필요합니다. 인프라/애플리케이션에서도 비밀을 소비자에게 연결하고 런타임 ID에 접근 권한을 부여해야 합니다. 확인된 비밀 값을 로그에 출력하지 마세요.

**절대 커밋하지 마세요:**
- `.azure/` 폴더에는 환경 데이터가 들어 있습니다 (파일)
- `.env` 로컬 비밀 정보 (연결 문자열)
- 연결 문자열

---

**질문: 여러 지역에 배포할 수 있나요?**

답변: 네. 지역별로 환경을 만드세요:

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

진정한 다중 지역 앱을 만들려면 여러 지역에 동시에 배포하도록 Bicep 템플릿을 사용자 지정하세요.

---

**질문: 막혔을 때 어디에서 도움을 받을 수 있나요?**

1. **AZD 설명서:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub 이슈:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli 채널
4. **Stack Overflow:** 태그 `azure-developer-cli`
5. **이 강좌:** [문제 해결 가이드](../chapter-07-troubleshooting/common-issues.md)

**유용한 팁:** 질문하기 전에 다음을 실행하세요:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
더 빠르게 도움을 받으려면 질문에 이 정보를 포함하세요.

---

## 🎓 다음은 무엇인가요?

이제 AZD의 기본 사항을 이해했습니다. 원하는 학습 경로를 선택하세요:

### 🎯 초보자용:
1. **다음:** [설치 및 설정](installation.md) 컴퓨터에 AZD를 설치하세요
2. **그런 다음:** [첫 번째 프로젝트](first-project.md) 첫 번째 앱을 배포하세요
3. **실습:** 이 강의의 연습 문제 3개를 모두 완료하세요

### 🚀 AI 개발자용:
1. **바로 이동:** [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **배포:** 빈 프로젝트 디렉터리에서 다음으로 시작하세요 `azd init --template get-started-with-ai-chat .`
3. **학습:** 배포하면서 빌드하세요

### 🏗️ 숙련된 개발자용:
1. **검토:** [구성 가이드](../chapter-03-configuration/configuration.md) 고급 설정
2. **살펴보기:** [코드형 인프라](../chapter-04-infrastructure/provisioning.md) Bicep 심층 학습
3. **빌드:** 기술 스택에 맞는 사용자 지정 템플릿을 만드세요

---

**장 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 1장 - 기초 및 빠른 시작  
- **⬅️ 이전**: [강좌 개요](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ 다음**: [설치 및 설정](installation.md)
- **🚀 다음 장**: [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->