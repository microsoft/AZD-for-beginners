# 구성 가이드

**챕터 탐색:**
- **📚 과정 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 3 - 구성 및 인증
- **⬅이전**: [첫 번째 프로젝트](../chapter-01-foundation/first-project.md)
- **➡다음**: [배포 가이드](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 다음 챕터**: [챕터 4: 코드형 인프라](../chapter-04-infrastructure/deployment-guide.md)

## 소개

> 검토 기준: `azd 1.37.2` (2026년 11월). Bash 명령은 초기화된 azd 프로젝트를 전제로 합니다. 전체 파일이라고 명시하지 않은 YAML/Bicep 예제는 독립적으로 실행 가능한 프로젝트가 아니라 해당 프로젝트 파일에 병합할 코드 조각입니다.

이 종합 가이드는 최적의 개발 및 배포 워크플로를 위해 Azure Developer CLI를 구성하는 모든 측면을 다룹니다. 구성 계층, 환경 관리, 인증 방법과 효율적이고 안전한 Azure 배포를 지원하는 고급 구성 패턴을 배웁니다.

## 학습 목표

이 단원을 마치면 다음을 할 수 있습니다:
- azd 구성 계층을 숙지하고 설정의 우선순위를 이해합니다
- 전역 및 프로젝트별 설정을 효과적으로 구성합니다
- 서로 다른 구성을 사용하는 여러 환경을 관리합니다
- 안전한 인증 및 권한 부여 패턴을 구현합니다
- 복잡한 시나리오를 위한 고급 구성 패턴을 이해합니다

## 학습 성과

이 단원을 마치면 다음을 수행할 수 있습니다:
- 최적의 개발 워크플로를 위해 azd를 구성합니다
- 여러 배포 환경을 설정하고 관리합니다
- 안전한 구성 관리 관행을 구현합니다
- 구성 관련 문제를 해결합니다
- 특정 조직 요구 사항에 맞게 azd 동작을 사용자 지정합니다

이 종합 가이드는 최적의 개발 및 배포 워크플로를 위해 Azure Developer CLI를 구성하는 모든 측면을 다룹니다.

## azd 프로젝트의 AI 에이전트 이해하기

AI 에이전트가 처음이라면 azd 환경에서 다음과 같이 간단히 생각할 수 있습니다.

### 에이전트란?

에이전트는 요청을 받고, 이를 추론하며, 작업을 수행할 수 있는 소프트웨어입니다. 이러한 작업에는 주로 AI 모델 호출, 데이터 조회 또는 다른 서비스 호출이 포함됩니다. azd 프로젝트에서 에이전트는 웹 프런트엔드나 API 백엔드와 나란히 존재하는 또 하나의 <strong>서비스</strong> 입니다.

### 에이전트가 azd 프로젝트 구조에 포함되는 방식

azd 프로젝트는 세 계층으로 구성됩니다: <strong>인프라</strong>, <strong>코드</strong>, 그리고 <strong>구성</strong>. 에이전트는 다른 서비스와 같은 방식으로 이 계층에 연결됩니다:

| 계층 | 기존 앱에서의 역할 | 에이전트에서의 역할 |
|-------|-------------------------------------|---------------------------|
| <strong>인프라</strong> (`infra/`) | 웹앱과 데이터베이스를 프로비저닝합니다 | AI 모델 엔드포인트, 검색 인덱스 또는 에이전트 호스트를 프로비저닝합니다 |
| <strong>코드</strong> (`src/`) | 프런트엔드와 API 소스 코드를 포함합니다 | 에이전트 로직과 프롬프트 정의를 포함합니다 |
| <strong>구성</strong> (`azure.yaml`) | 서비스와 해당 호스팅 대상을 나열합니다 | 에이전트를 서비스로 나열하고 해당 코드와 호스트를 지정합니다 |

### 역할: `azure.yaml`

지금 당장 구문을 외울 필요는 없습니다. 개념적으로 `azure.yaml` 은 azd에 다음을 알려주는 파일입니다: *"내 애플리케이션을 구성하는 서비스와 해당 코드의 위치는 다음과 같습니다."*

프로젝트에 AI 에이전트가 포함되어 있으면 `azure.yaml` 은 해당 에이전트를 서비스 중 하나로 나열하기만 합니다. 그러면 azd는 적절한 인프라를 프로비저닝하고 (예: Microsoft Foundry Models 엔드포인트 또는 에이전트를 호스팅할 Container App) 웹앱이나 API와 마찬가지로 에이전트 코드를 배포합니다.

즉, 근본적으로 새로 배워야 할 것은 없습니다. azd가 웹 서비스를 관리하는 방식을 이해한다면 에이전트를 관리하는 방식도 이미 이해한 것입니다.

## 구성 계층

azd에는 하나의 통합 오버레이가 아니라 서로 다른 구성 영역이 있습니다:
- **전역 사용자 기본 설정**: `~/.azd/config.json`, 관리 명령: `azd config`.
- **프로젝트 정의**: `azure.yaml` 은 서비스, 인프라 및 훅을 지정합니다.
- **로컬 환경 선택**: `.azure/config.json`.
- **환경별 값**: `.azure/<name>/.env`, 관리 명령: `azd env`; 추가 설정은 해당 환경의 다음 파일에 저장됩니다: `config.json`.
- **플래그 및 프로세스 변수**: 특정 명령/공급자가 지원하는 설정만 재정의합니다.

임의의 `azd env set` 값이 자동으로 인프라 매개 변수나 배포된 애플리케이션 설정이 되지는 않습니다. 매개 변수 파일, 지원되는 서비스 구성 또는 훅에서 명시적으로 참조해야 합니다.

## 전역 구성

### 전역 기본값 설정
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### 일반적인 전역 설정
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ 프로젝트 구성

### azure.yaml 구조
다음 `azure.yaml` 파일은 azd 프로젝트의 핵심입니다:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

이는 **프로젝트 정의 예제**, 이며 제공되는 스타터가 아닙니다. 실행하기 전에 참조된 소스 디렉터리, 훅 스크립트, 패키지 스크립트 및 이에 맞는 다음 파일을 만드세요: `infra/main.bicep`/`main.parameters.json` . 데이터베이스는 인프라에 속하며, `postgres` 은 기본 제공 서비스 호스트가 아닙니다. 인프라 매개 변수는 다음이 아닌 공급자의 매개 변수 파일에 넣어야 합니다: `infra.parameters`.

### 서비스 구성 옵션

#### 호스트 유형
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### 언어별 빌드 훅

다음 서비스 코드 조각은 훅의 예시입니다. 각 서비스의 실제 다음 설정과 병합하세요: `project` 및 `host`. `buildCommand` 및 `startCommand` 은 일반적인 azd 서비스 속성이 아닙니다. 애플리케이션, Dockerfile 또는 호스트 인프라에서 시작 동작을 구성하세요.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 환경 관리

### 환경 만들기
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### 환경 구성
핵심 환경 값은 다음에 저장됩니다: `.azure/<env-name>/.env`. 여기에는 다음 값이 포함됩니다: `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`및 `AZURE_LOCATION`. 다음을 사용하세요: `azd env config get/set` . 추가 환경 JSON 설정을 위한 명령입니다. 다음 JSON은 **개념적인 애플리케이션 상태**, 이며 azd 구성 스키마가 아닙니다. azd 파일에 복사하지 마세요:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### 환경 변수

**평문 데모 전용.** 일반적인 `azd env set` 값은 다음에 기록됩니다: `.azure/<name>/.env` . 읽기 명령으로 출력될 수도 있습니다. 예제 API 키를 실제 자격 증명으로 사용하지 마세요. 비밀에는 다음을 사용하고 `azd env set-secret` 런타임에 명시적으로 연결하세요.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### 환경 템플릿
프로젝트 루트에 **비밀이 없고 수동으로 관리하는** `.env.example` 파일을 만들어 일관된 설정에 활용하세요. azd는 다음 이름의 파일을 자동으로 로드하지 않습니다: `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### 팀 간 환경 공유

여러 사람이 프로젝트에서 작업할 때는 다음에 합의해야 합니다: **리포지토리와 함께 공유할 항목과 로컬에 남겨 둘 항목**. azd는 각 환경을 다음 `.azure/` 폴더에 보관하며, 그 안의 모든 항목을 커밋해야 하는 것은 아닙니다.

**내부 항목: `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**gitignore에 추가할 항목.** azd의 기본 `.gitignore` 은 이미 다음을 제외합니다: `.azure/`. 이 상태를 유지하세요. 다음 `.env` 파일에는 비밀이 포함될 수 있으며 리소스 ID는 이를 프로비저닝한 사람에 따라 다릅니다. 각 팀원은 <strong>자신만의</strong> 환경을 로컬에 만듭니다:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**환경 간 전환.** 여러 환경을 관리하는 개발자는 명령을 실행하기 전에 활성 환경을 선택합니다:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**팀에 비밀이 아닌 기본값 제공.** 다음 파일을 커밋하세요: `.env.example` . 제외된 다음 디렉터리 밖에 두어야 합니다: `.azure/` . 새 팀원은 이를 무시되는 로컬 파일에 복사하고 값을 채운 다음 다음 명령으로 명시적으로 가져옵니다: `azd env set --file <local-file>`. 작동 중인 환경에 빈 자리 표시자를 덮어쓰도록 가져오지 마세요.

**CI/CD의 환경.** 파이프라인은 로컬의 다음 `.azure/` 폴더를 읽지 않습니다. 대신 환경 값을 파이프라인 변수/비밀로 제공하면 azd가 프로세스 환경에서 이를 읽습니다:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **경험칙:** 인프라 코드 (`infra/`, `azure.yaml`) 는 Git에서 공유하지만 환경 *상태와 비밀* (`.azure/`) 은 개발자와 파이프라인마다 별도로 관리합니다. `azd pipeline config` 은 파이프라인 변수를 자동으로 설정합니다.

## 🔐 인증 구성

### Azure CLI 통합
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### 서비스 주체 인증
CI/CD 파이프라인의 경우:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### 관리 ID
Azure에서 호스팅되는 환경의 경우:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ 인프라 구성

### Bicep 매개 변수
다음에서 인프라 매개 변수를 구성합니다: `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Terraform 구성
Terraform 프로젝트에서 azd는 다음 파일의 자리 표시자를 대체합니다: `infra/main.tfvars.json`. 이 이름은 선언된 Terraform 입력 변수와 일치해야 합니다:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 배포 구성

### 빌드 구성
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Docker 구성
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
경로는 서비스 프로젝트를 기준으로 합니다. Dockerfile은 사용하는 모든 다음 값을 `ARG` 선언해야 합니다. 다단계 빌드에서는 배포 가능한 단계를 마지막에 두거나 사용자 지정 패키징 워크플로를 사용하세요. `docker.target` 은 검토된 스키마에서 지원되는 속성이 아닙니다.

## 🔧 고급 구성

### 사용자 지정 리소스 이름 지정
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Bicep/Terraform에서 실제 리소스 이름을 정의하고 리소스 그룹 생성이 이 설정과 일치하도록 하세요. 일반적인 다음 구성 키는 없습니다: `naming.storageAccount` 또는 `naming.keyVault` .

### 네트워크 구성
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

다음 **예시 매개 변수 항목** 을 다음 파일에 병합하세요: `infra/main.parameters.json` . 해당 위치: `parameters`. 또한 Bicep에서 일치하는 매개 변수를 선언하고 사용하세요. 이 항목만으로는 아무 작업도 수행되지 않습니다.

### 모니터링 구성
Bicep/Terraform에서 Application Insights와 Log Analytics를 프로비저닝하고 SDK에서 애플리케이션 원격 분석을 구성하세요. 다음에 일반적인 최상위 `monitoring` 블록은 없습니다: `azure.yaml` . 이 블록으로 해당 리소스를 만들 수는 없습니다. 다음을 참조하세요: [모니터링 인프라](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 환경별 구성

### 개발 환경
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### 스테이징 환경
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### 프로덕션 환경
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 구성 유효성 검사

### 구성 유효성 검사
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### 구성 스크립트
다음에 유효성 검사 스크립트를 만드세요: `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 모범 사례

### 1. 환경 변수 사용
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

민감한 값을 하드코딩하지 마세요 (별도의 예시 구성으로, 같은 파일의 두 번째 `database` 키가 아닙니다):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. 구성 파일 정리
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. 버전 관리 고려 사항
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. 구성 문서화
다음에 구성을 문서화하세요: `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 실습 연습

### 연습 1: 다중 환경 구성 (15분)

<strong>목표</strong>: 서로 다른 값을 사용하는 세 개의 로컬 환경을 만들고 구성합니다. 초기화된 프로젝트에서 시작하고, 이름이 이미 존재하면 사용하지 않는 이름을 사용하세요. 이 애플리케이션별 값은 템플릿에서 사용하기 전까지 원격 분석/런타임 설정을 변경하지 않습니다.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**성공 기준:**
- [ ] 세 환경이 모두 성공적으로 생성됨
- [ ] 각 환경에 고유한 구성이 있음
- [ ] 오류 없이 환경 간 전환이 가능함
- [ ] `azd env list` 에 세 환경이 모두 표시됨

### 연습 2: Key Vault 비밀 참조 (10~20분)

<strong>목표</strong>: 평문 대신 Key Vault 참조를 저장합니다. **시작 조건:** 초기화된 환경, Azure 로그인 및 더미 비밀을 만들고/읽을 권한이 있는 Key Vault에 대한 액세스. 자격 증명 모음 작업에는 비용이 발생할 수 있습니다.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**성공 기준:**
- [ ] 대화형 명령이 선택한 자격 증명 모음과 비밀 참조를 표시함
- [ ] 로컬 `.env` 에 더미 비밀 대신 참조가 포함됨
- [ ] 런타임 ID/RBAC 및 사용 설정을 여전히 구성해야 함을 설명할 수 있음

**일반적인 문제:** 403 오류에는 올바른 자격 증명 모음 데이터 평면 역할과 전파 시간이 필요합니다. `azd env set ... --secret` 은 유효한 명령이 아닙니다. 일반적인 `get-values`/`get-value` 출력이 가려진다고 가정해서는 안 됩니다. 다음으로 학습용 참조를 제거하세요: `azd env unset TRAINING_API_KEY`; 이렇게 해도 자격 증명 모음의 비밀은 삭제되지 않으므로 직접 만들었다면 별도로 정리해야 합니다.

## 다음 단계

- [첫 번째 프로젝트](../chapter-01-foundation/first-project.md) - 구성을 실제로 적용합니다
- [배포 가이드](../chapter-04-infrastructure/deployment-guide.md) - 배포에 구성을 사용합니다
- [리소스 프로비저닝](../chapter-04-infrastructure/provisioning.md) - 프로덕션에 적합한 구성

## 참고 자료

- [azd 구성 참조](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml 스키마](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [환경 변수](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**챕터 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 3장 - 구성 및 인증
- **⬅️ 이전**: [첫 프로젝트](../chapter-01-foundation/first-project.md)
- **➡️ 다음 장**: [4장: 코드형 인프라](../chapter-04-infrastructure/deployment-guide.md)
- **다음 강의**: [인증 및 보안](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->