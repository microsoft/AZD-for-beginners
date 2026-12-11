# 명령어 요약표 - 필수 AZD 명령어

**전체 챕터 빠른 참조**
- **📚 강의 홈**: [AZD 초보자용](../README.md)
- **📖 빠른 시작**: [1장: 기초 및 빠른 시작](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI 명령어**: [2장: AI 우선 개발](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 고급**: [4장: 코드형 인프라](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## 소개

이 종합 요약표는 가장 자주 사용하는 Azure Developer CLI 명령어를 범주별로 정리하고 실용적인 예시와 함께 제공합니다. azd 프로젝트로 개발, 문제 해결, 일상적인 작업을 수행할 때 빠르게 찾아볼 수 있습니다.

## 학습 목표

이 요약표를 활용하면 다음을 할 수 있습니다:
- 필수 Azure Developer CLI 명령어와 구문을 바로 확인
- 기능 범주와 사용 사례별 명령어 구성 이해
- 일반적인 개발 및 배포 시나리오의 실용적인 예시 참조
- 문제를 신속하게 해결하기 위한 문제 해결 명령어 활용
- 고급 구성 및 사용자 지정 옵션을 효율적으로 찾기
- 환경 관리 및 다중 환경 워크플로 명령어 찾기

## 학습 성과

이 요약표를 정기적으로 참조하면 다음을 할 수 있습니다:
- 전체 문서를 참조하지 않고도 azd 명령어를 자신 있게 실행
- 적절한 진단 명령어를 사용해 일반적인 문제를 신속히 해결
- 여러 환경과 배포 시나리오를 효율적으로 관리
- 필요에 따라 고급 azd 기능과 구성 옵션 적용
- 체계적인 명령어 순서로 배포 문제 해결
- azd 단축키와 옵션을 효과적으로 활용해 워크플로 최적화

## 시작하기 명령어

### 인증
```bash
# Login to Azure via AZD
azd auth login

# Optional: login separately for exercises or hooks that run Azure CLI
az login

# Check Azure CLI's current account (not AZD's login)
az account show

# Set default subscription
az account set --subscription "your-subscription-id"
azd config set defaults.subscription "your-subscription-id"

# Logout from AZD
azd auth logout

# Logout from Azure CLI
az logout
```

### 프로젝트 초기화
```bash
# Browse available templates
azd template list

# Initialize from a template in the current empty directory (alternatives)
azd init --template todo-nodejs-mongo .
azd init --template <template-name> .

# Initialize in current directory
azd init .

# Initialize with custom name
azd init --template todo-nodejs-mongo my-awesome-app
cd my-awesome-app
```

## 핵심 배포 명령어

### 전체 배포 워크플로
```bash
# Deploy everything (provision + deploy)
azd up

# Deploy with confirmation prompts disabled
azd up --no-prompt

# Deploy to specific environment
azd up --environment production

# Persist the region before deployment
azd env set AZURE_LOCATION westus2
azd up
```

### 인프라만
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### 애플리케이션만
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### 빌드 및 패키징
```bash
# Restore (download) application dependencies
azd restore

# Restore a specific service
azd restore api

# Build a deployable artifact without deploying
azd package

# Build specific service
azd package api
```

> **`azd restore`** 앱의 종속성을 다운로드합니다 (npm, pip, NuGet, Maven 등). 자동으로 실행됩니다 `azd package` 및 `azd deploy`이므로 직접 호출하는 경우는 드뭅니다. 종속성을 미리 가져오려면 수동으로 실행하세요 (예를 들어 CI 캐시를 미리 채우거나 이후 오프라인으로 작업할 때).

> **`azd package`** 애플리케이션 서비스를 배포하지 않고 배포 가능한 아티팩트를 준비합니다. 동작은 언어와 호스트에 따라 다릅니다. 컨테이너 패키징은 Azure 원격 빌드를 사용하고 이미지를 레지스트리에 게시할 수 있으므로, 반드시 오프라인으로 실행되거나 Azure에 쓰기 작업을 하지 않는 것은 아닙니다. `azd deploy` 자동으로 패키징할 수 있습니다. 아티팩트나 빌드 확인이 필요하면 별도의 패키징 단계를 사용하세요.


## 🌍 환경 관리

### 환경 작업
```bash
# List all environments
azd env list

# Create new environment
azd env new development
azd env new staging --location westus2

# Select environment
azd env select production

# Show available environments
azd env list

# Refresh environment state
azd env refresh
```

### 환경 변수
```bash
# Set environment variable
azd env set LOG_LEVEL info
azd env set DEBUG true

# Get environment variable
azd env get-value LOG_LEVEL

# List all environment variables
azd env get-values

# Remove environment variable (beta in AZD 1.37.0+)
azd env unset DEBUG
```

환경 파일은 일반 텍스트입니다. 이것을 `azd env set` 비밀 정보 저장소로 취급하지 마세요. 적절한 경우 Key Vault 참조나 관리 ID를 사용하세요.

## ⚙️ 구성 명령어

### 전역 구성
```bash
# List all configuration
azd config show

# Set global defaults
azd config set defaults.location eastus2
azd config set defaults.subscription "sub-id"

# Remove configuration
azd config unset defaults.location

# Reset all configuration
azd config reset
```

### 프로젝트 구성
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 모니터링 및 진단

### 모니터링 대시보드
```bash
# Open Azure portal monitoring dashboard
azd monitor

# Open Application Insights live metrics
azd monitor --live

# Open Application Insights logs blade
azd monitor --logs

# Open Application Insights overview
azd monitor --overview
```

Application Insights는 템플릿에서 구성해야 합니다. AZD의 Live Metrics 옵션은 현재 Python 애플리케이션에서 지원되지 않습니다. 대신 개요, 로그 또는 샘플에 문서화된 추적 워크플로를 사용하세요.

### 컨테이너 로그 보기
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics 쿼리
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ 유지 관리 명령어

### 정리
```bash
# Remove all Azure resources
azd down

# Force delete without confirmation
azd down --force

# Purge soft-deleted resources
azd down --purge

# Complete cleanup
azd down --force --purge
```

### 업데이트
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 고급 명령어

### 파이프라인 및 CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### 인프라 관리
```bash
# Generate infrastructure templates
azd infra generate

# 🧪 Infrastructure Preview & Planning
azd provision --preview
# Simulates infrastructure provisioning without deploying
# Analyzes Bicep/Terraform templates and shows:
# - Resources to be added (green +)
# - Resources to be modified (yellow ~) 
# - Resources to be deleted (red -)
# Review provider behavior and configured hooks before treating preview as read-only

# Inspect supported infrastructure operations
azd infra --help
```

### 프로젝트 정보
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI 및 확장 명령어

### AZD 확장

Foundry GA 참조가 2026-11-09에 업데이트되었습니다: `microsoft.foundry` 발표된 bundle 1.0 [2026년 11월 5일](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). 사용하세요 `azd >= 1.37.0`구성 요소는 각각 독립적으로 버전이 관리되며 선택적 미리 보기 기능은 자체 상태를 유지합니다.

```bash
# List all available extensions (including AI)
azd extension list

# Check/update the core CLI before updating extensions
azd version
azd update

# Install the GA bundle (agents, connections, inspector, projects,
# routines, skills, and toolboxes)
azd ext install microsoft.foundry

# Install the separate evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Inspect installed versions and upgrade the bundle
azd ext list --installed
azd ext upgrade microsoft.foundry
```

이 번들에는 평가, 데이터 세트, 미세 조정 또는 사용자 지정 모델이 포함되지 않습니다. 개별 핵심 확장은 계속 설치할 수 있습니다. 다음을 참고하세요 [GA 호스팅 에이전트 안내](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Python 3.13 이상, 최신 uv, 권한 및 모델 할당량을 갖춘 실행 가능한 샘플입니다.

### AI 에이전트 명령어
```bash
# Initialize an agent project interactively
azd ai agent init

# Or adopt a current azure.yaml agent project template
azd ai agent init --template <path-to-azure.yaml>

# Target a specific Foundry project
azd ai agent init --template <path-to-azure.yaml> --project-id <foundry-project-id>

# Adopt into a specified directory, then follow the printed cd next step
azd ai agent init --template <path-to-azure.yaml> --src ./agents/my-agent

# For a code-based hosted agent, add --deploy-mode code during init
# Review azure.yaml, then provision before running locally
azd provision
azd ai agent run

# In a second terminal in the same project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Upload source for a remote Foundry build (code mode)
azd deploy

# Test a deployed agent (prints latency + time-to-first-byte)
azd ai agent invoke

# Show the live endpoint configuration
azd ai agent endpoint show

# Review hosted-agent changes, stream logs, or diagnose permissions
azd deploy --preview
azd ai agent monitor --follow
azd ai agent doctor

# Download the deployed source of a code-based hosted agent
azd ai agent code download

# Delete a hosted agent and all its versions (--force ends active sessions)
azd ai agent delete --force
```

`--template`/`-t` 더 이상 사용되지 않는 다음 표기를 대체합니다 `--manifest`/`-m` 기존 매니페스트는 마이그레이션해야 합니다. 현재 agent-init 옵션은 없습니다. 관리형 하네스, 음성 및 장기 실행 미리 보기 기능은 각각 별도의 셸 `--host containerapp` CI 환경 옵트인이 필요합니다. 다음을 참고하세요/참조 [AI CLI](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

로컬 테스트에서도 Azure 모델 배포를 사용하며 요금이 발생합니다. 정리할 때 `azd down` 새로 만든 Foundry 프로젝트의 리소스 그룹을 삭제하지만, 재사용한 프로젝트의 리소스는 그대로 둡니다. 별도로 직접 소유한 리소스 중 원치 않는 것만 제거하세요.

### AI 평가 및 최적화
```bash
# Generate and review a draft dataset and rubric (Dataset and evaluator / Turn)
azd ai eval generate

# In the initialized agent project, select those assets and a judge model
azd ai eval init --name quality

# Register datasets/evaluators/eval groups, then run and inspect results
azd up
azd ai eval run start --eval quality --wait
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>

# Reuse a compatible turn-level dataset evaluation for optimization
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

Agents beta.22에서는 기존 평가 명령어가 다음으로 대체되었습니다 `azd ai eval` 다음 출처에서 `azure.ai.evaluations`새 평가 구성에서는 camelCase 키를 사용합니다. 최적화는 `--config` 독립형 최적화 API 요청을 받으며, <strong>아닙니다</strong> 기존 `eval.yaml` 또는 새 `azure.eval.yaml`; 평가를 재사용하려면 다음을 사용하세요 `--eval`/`--eval-config` 평가 재사용을 위해. 다음을 참고하세요 [평가 설정](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 및 [최적화 마이그레이션](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### Foundry CI/CD
```bash
# After a successful local deployment, generate and review the pipeline
azd up
azd pipeline config

# Runner steps: install extensions, authenticate, then deploy
azd ext install microsoft.foundry azure.ai.evaluations
# Keep the generated OIDC sign-in and environment settings here
azd up --no-prompt
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

러너 조각은 완전한 워크플로가 아닙니다. 검토를 마친 평가 구성과 비밀이 아닌 자산을 커밋하고, 데이터 세트에 대한 권한을 부여하세요/평가자에게/모델 액세스 권한을 부여하고 각 단계마다 환경을 사용하세요. 다음을 참고하세요 [인증된 CI/CD 예시](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP 서버 (알파)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### 인프라 생성
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 빠른 워크플로

### 개발 워크플로
```bash
# Start a new project in an explicit directory
azd init --template todo-nodejs-mongo my-project
cd my-project

# Deploy to development
azd env new dev
azd up

# Make changes and redeploy
azd deploy

# Open monitoring dashboard
azd monitor --live
```

### 다중 환경 워크플로
```bash
# Set up environments
azd env new dev
azd env new staging  
azd env new production

# Deploy to dev
azd env select dev
azd up

# Test and promote to staging
azd env select staging
azd up

# Deploy to production
azd env select production
azd up
```

### 문제 해결 워크플로
```bash
# Check deployment status
azd show --debug

# Validate configuration
azd config show

# Open monitoring dashboard for logs
azd monitor --logs

# Check resource status
azd show --output json
```

## 🔍 디버깅 명령어

### 디버그 정보
```bash
# Enable debug output for a command
azd <command> --debug

# Disable telemetry for cleaner output
export AZURE_DEV_COLLECT_TELEMETRY=no

# Check current configuration
azd config show

# Reauthenticate AZD if needed (Azure CLI has a separate login)
azd auth login
```

### 템플릿 디버깅
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 파일 및 디렉터리 명령어

### 프로젝트 구조
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 출력 형식

### JSON 출력
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### 표 출력
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 자주 사용하는 명령어 조합

### 상태 확인 스크립트
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### 배포 검증
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### 환경 비교
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### 리소스 정리 스크립트
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 환경 변수

### 일반적인 환경 변수
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"
export AZURE_ENV_NAME="development"

# AZD configuration
export AZURE_DEV_COLLECT_TELEMETRY=no
export AZD_CONFIG_DIR="$HOME/.azd"

# Application configuration
export NODE_ENV="production"
export LOG_LEVEL="info"
```

## 🚨 긴급 명령어

### 빠른 수정
```bash
# Reauthenticate AZD without changing Azure CLI's account cache
azd auth login

# Force refresh environment
azd env refresh

# Redeploy all services
azd deploy

# Check deployment status
azd show --output json
```

### 복구 명령어
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 전문가 팁

### 더 빠른 워크플로를 위한 별칭
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### 함수 바로 가기
```bash
# Quick environment switching
azd-env() {
    azd env select "$1" && azd show
}

# Quick deployment with monitoring
azd-deploy-watch() {
    azd deploy "$1" && azd monitor --overview
}

# Environment status
azd-status() {
    echo "Current environment:"
    azd env get-values
    echo "Services:"
    azd show --output json | jq -r '.services | keys[]'
}
```

## 📖 도움말 및 문서

### 도움말 보기
```bash
# General help
azd --help
azd help

# Command-specific help
azd up --help
azd env --help
azd config --help

# Show version and build info
azd version
azd version --output json
```

### 문서 링크
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

<strong>팁</strong>: 이 요약표를 북마크하고 `Ctrl+F` 필요한 명령어를 빠르게 찾는 데 사용하세요!

---

<strong>탐색</strong>
- **이전 강의**: [사전 점검](../docs/chapter-06-pre-deployment/preflight-checks.md)
- **다음 강의**: [용어집](glossary.md)

---

> **💡 편집기에서 Azure 명령어 도움말을 보시겠어요?** 다음을 설치하세요 [Microsoft Azure 에이전트 스킬](https://skills.sh/microsoft/github-copilot-for-azure) 와 함께 `npx skills add microsoft/github-copilot-for-azure` — AI, Foundry, 배포, 진단 등을 위한 스킬 37개.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->