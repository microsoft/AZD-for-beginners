# 배포 가이드 - AZD 배포 마스터하기

**장 탐색:**
- **📚 과정 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 4장 - 코드형 인프라 및 배포
- **⬅️ 이전 장**: [3장: 구성](../chapter-03-configuration/configuration.md)
- **➡️ 다음**: [리소스 프로비저닝](provisioning.md)
- **🧩 이 장의 다른 내용**: [직접 템플릿 작성하기](custom-templates.md)
- **🚀 다음 장**: [5장: 다중 에이전트 AI 솔루션](../../examples/retail-scenario.md)

## 소개

> 검토 기준 `azd 1.37.2` (2026년 11월). 명령은 Bash를 사용하며, JSON 예제에는 `jq`. 명시적으로 초기화된 할 일 연습을 제외한 고급 예제는 **통합 조각입니다**: 직접 소스, 인프라, 테스트, 스크립트를 준비해야 합니다. 이번 검토에서는 Azure 배포를 실행하지 않았습니다.

이 종합 가이드에서는 Azure Developer CLI를 사용하여 애플리케이션을 배포하는 데 필요한 모든 것을 다룹니다. 기본적인 단일 명령 배포부터 사용자 지정 훅, 여러 환경, CI/CD 통합을 활용하는 고급 프로덕션 시나리오까지 살펴봅니다. 실용적인 예제와 모범 사례를 통해 전체 배포 수명 주기를 익히세요.

## 학습 목표

이 가이드를 완료하면 다음을 할 수 있습니다.
- 모든 Azure Developer CLI 배포 명령과 워크플로를 능숙하게 사용
- 프로비저닝부터 모니터링까지 전체 배포 수명 주기 이해
- 배포 전후 자동화를 위한 사용자 지정 배포 훅 구현
- 환경별 매개 변수를 사용하도록 여러 환경 구성
- 블루-그린 및 카나리 배포를 포함한 고급 배포 전략 설정
- azd 배포를 CI/CD 파이프라인 및 DevOps 워크플로에 통합

## 학습 성과

완료 후에는 다음을 수행할 수 있습니다.
- 모든 azd 배포 워크플로를 독립적으로 실행하고 문제 해결
- 훅을 사용한 사용자 지정 배포 자동화 설계 및 구현
- 적절한 보안 및 모니터링을 갖춘 프로덕션급 배포 구성
- 복잡한 다중 환경 배포 시나리오 관리
- 배포 성능 최적화 및 롤백 전략 구현
- azd 배포를 엔터프라이즈 DevOps 관행에 통합

## 배포 개요

Azure Developer CLI는 다음과 같은 여러 배포 명령을 제공합니다.
- `azd up` - 전체 워크플로 (프로비저닝 + 배포)
- `azd provision` - 만들기/Azure 리소스만 업데이트
- `azd deploy` - 애플리케이션 코드만 배포
- `azd package` - 애플리케이션 빌드 및 패키징

## 기본 배포 워크플로

### 전체 배포 (azd up)
새 프로젝트에서 가장 일반적으로 사용하는 워크플로:
```bash
# Deploy everything from scratch
azd up

# Deploy with specific environment
azd up --environment production

# Configure a location for the selected environment before first provisioning
azd env set AZURE_LOCATION westus2
# SKU changes must be wired into your template's parameter file/Bicep.
azd up
```

### 인프라만 배포
Azure 리소스만 업데이트해야 할 때:
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### 코드만 배포
애플리케이션을 빠르게 업데이트할 때:
```bash
# Deploy all services
azd deploy

# Expected output:
# Deploying services (azd deploy)
# - web: Deploying... Done
# - api: Deploying... Done
# SUCCESS: Your deployment completed in 2 minutes 15 seconds

# Deploy specific service
azd deploy web
azd deploy api

# Docker build arguments belong in azure.yaml: services.api.docker.buildArgs
# They are not an azd deploy --build-arg flag.

# Verify deployment
azd show --output json | jq '.services'
```

### ✅ 배포 확인

배포 후에는 항상 성공 여부를 확인하세요.

```bash
# Inspect configured service targets and ingress URLs (not a health check)
azd show

# Test health endpoints
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

curl -f "$WEB_URL" || { echo "❌ Web request failed"; exit 1; }
# For the todo-nodejs-mongo template, /lists exists; /health does not.
curl -f "$API_URL/lists" || { echo "❌ API request failed"; exit 1; }

# Monitor for errors (opens in browser by default)
azd monitor --logs
```

**성공 기준:**
- ✅ `azd show` 예상 서비스 대상 URL을 확인합니다/URL
- ✅ 실제 애플리케이션 경로에 대한 요청이 예상 상태 코드와 본문을 반환합니다
- ✅ 최근 5분 동안 오류 로그가 없습니다
- ✅ 애플리케이션이 테스트 요청에 응답합니다

## 🏗️ 배포 프로세스 이해하기

### 훅이 처음인가요? 여기서 시작하세요

A <strong>훅</strong> 은 배포 프로세스의 특정 시점, 즉 프로비저닝 전후 또는 코드 배포 전후에 azd가 자동으로 실행하는 명령입니다. 이를 통해 데이터베이스 시드 입력, 마이그레이션 실행, 자산 빌드, 라이브 앱 스모크 테스트 등 배포에 늘 수반되는 작은 작업을 자동화할 수 있습니다.

| 훅 | 실행 시점… | 일반적인 용도 |
|------|-------|------------|
| `preprovision` | 리소스 생성 전 | 필수 조건 확인, 레지스트리에 로그인 |
| `postprovision` | 리소스 생성 후 | 리소스 구성, 데이터베이스 설정 |
| `predeploy` | 코드 배포 전 | 프런트엔드 자산 빌드, 단위 테스트 실행 |
| `postdeploy` | 코드 배포 후 | DB 마이그레이션 실행, 엔드포인트 스모크 테스트 |

훅은 다음 위치에 있습니다. `azure.yaml`. 가능한 가장 간단한 예제입니다. 배포 후 메시지를 출력하기만 합니다.

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

이게 전부입니다. 다음에 `azd up`을 실행하면 메시지가 자동으로 출력됩니다. 전체 배포를 수행하지 않고 훅만 단독 실행할 수도 있어 테스트에 유용합니다.

```bash
azd hooks run postdeploy
```

아래 단계는 실제 환경에서 사용되는 훅을 보여 줍니다 (마이그레이션, 테스트, 유효성 검사) 를 각 단계에서 실행합니다.

### 1단계: 프로비저닝 전 훅
```yaml
# azure.yaml
hooks:
  preprovision:
    shell: sh
    run: |
      echo "Validating configuration..."
      ./scripts/validate-prereqs.sh
      
      echo "Setting up secrets..."
      ./scripts/setup-secrets.sh
```

### 2단계: 인프라 프로비저닝
- 인프라 템플릿 읽기 (Bicep/Terraform)
- Azure 리소스 생성 또는 업데이트
- 네트워킹 및 보안 구성
- 모니터링 및 로깅 설정

### 3단계: 프로비저닝 후 훅
```yaml
hooks:
  postprovision:
    shell: pwsh
    run: |
      Write-Host "Infrastructure ready, setting up databases..."
      ./scripts/setup-database.ps1
      
      Write-Host "Configuring application settings..."
      ./scripts/configure-app-settings.ps1
```

### 4단계: 애플리케이션 패키징
- 애플리케이션 코드 빌드
- 배포 아티팩트 생성
- 대상 플랫폼용 패키징 (컨테이너, ZIP 파일 등)

### 5단계: 배포 전 훅
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      echo "Running pre-deployment tests..."
      npm run test:unit
      
      echo "Database migrations..."
      npm run db:migrate
```

### 6단계: 애플리케이션 배포
- 패키징된 애플리케이션을 Azure 서비스에 배포
- 구성 설정 업데이트
- 서비스 시작/서비스 재시작

### 7단계: 배포 후 훅
```yaml
hooks:
  postdeploy:
    shell: sh
    run: |
      echo "Running integration tests..."
      npm run test:integration
      
      echo "Warming up applications..."
      curl --fail "$WEB_URL/health"
```

### 훅 오류 처리

기본적으로 **훅 명령이 0이 아닌 코드를 반환하면 azd가 전체 작업을 중단합니다.** 대개 바람직한 동작입니다. 마이그레이션이 실패하면 손상된 앱을 배포하지 말고 배포를 중단해야 합니다. 하지만 훅을 신중하게 작성해야 한다는 뜻이기도 합니다.

**1. 실패를 명확하고 의도적으로 처리하기.** 훅은 마지막 명령이 0이 아닌 종료 코드를 반환할 때 실패합니다. 셸 스크립트에 `set -e` 를 추가해 훅이 실패를 조용히 무시하고 계속 진행하지 않고, 처음 실패한 명령에서 중단되도록 하세요.

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. azd를 중단시키지 않고 훅 실패 허용하기.** 중요하지 않은 단계의 경우 (선택적 캐시 예열이나 최선의 노력으로 수행하는 알림 전송 등), `continueOnError: true`을 설정하세요. azd는 실패를 기록하지만 계속 진행합니다.

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. 전체 실행 전에 훅을 개별적으로 테스트하기.** 훅을 디버깅하려고 `azd up` 을 실행할 필요는 없습니다. 훅을 단독으로 실행하고 빠르게 반복 테스트하세요.

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. OS별 셸에 주의하기.** 을 사용하는 훅을 실행하려면 실행 머신에 PowerShell이 설치되어 있어야 합니다 `shell: pwsh` 실행하는 머신에 PowerShell이 필요합니다 (CI 에이전트 포함). 이식성을 최대화하려면 `shell: sh` 을 사용하거나 `windows` 및 `posix` 변형을 모두 제공하세요.

```yaml
hooks:
  postprovision:
    posix:
      shell: sh
      run: ./scripts/setup.sh
    windows:
      shell: pwsh
      run: ./scripts/setup.ps1
```

> **디버깅 팁:** 다음과 함께 azd 명령을 실행하면 `--debug` 정확한 훅 명령줄과 전체 출력을 확인할 수 있습니다. 훅이 로컬에서는 작동하지만 CI에서 실패할 때 특히 유용합니다.

## 🎛️ 배포 구성

### 서비스별 배포 설정
```yaml
# azure.yaml
services:
  web:
    project: ./src/web
    host: staticwebapp
    language: js
    dist: dist
    
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
    env:
      NODE_ENV: production
      API_VERSION: "1.0.0"
        
  worker:
    project: ./src/worker
    host: function
    language: js
```

### 환경별 구성

이 값은 로컬 azd 값일 뿐입니다. 이를 인프라/런타임 구성에 명시적으로 매핑하세요. `NODE_ENV` 일반적으로 `production` 스테이징 배포를 포함한 배포된 Node 앱에 사용됩니다. 배포 단계를 구분하려면 앱 전용 변수를 별도로 사용하세요.

```bash
# Development environment
azd env set NODE_ENV development
azd env set DEBUG true
azd env set LOG_LEVEL debug

# Staging environment
azd env new staging
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL info

# Production environment
azd env new production
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL error
```

## 🔧 고급 배포 시나리오

### 다중 서비스 애플리케이션
```yaml
# Complex application with multiple services
services:
  # Frontend applications
  web-app:
    project: ./src/web
    host: staticwebapp
  
  admin-portal:
    project: ./src/admin
    host: appservice
    
  # Backend services
  user-api:
    project: ./src/services/users
    host: containerapp
    
  order-api:
    project: ./src/services/orders
    host: containerapp
    
  payment-api:
    project: ./src/services/payments
    host: function
    
  # Background processing
  notification-worker:
    project: ./src/workers/notifications
    host: containerapp
    
  report-worker:
    project: ./src/workers/reports
    host: function
```

### 블루-그린 배포

**운영 구성 예시:** 두 환경과 공유 트래픽 라우팅 계층, 아래 두 스크립트를 모두 준비해야 합니다. azd는 트래픽을 전환하거나 롤백 준비 상태를 자동으로 검증하지 않습니다. 블루가 테스트를 통과하고 롤백이 더는 필요하지 않을 때까지 그린을 유지하세요.

```bash
# Create blue environment
azd env new production-blue
azd up --environment production-blue

# Test blue environment
./scripts/test-environment.sh production-blue

# Switch traffic to blue (manual DNS/load balancer update)
./scripts/switch-traffic.sh production-blue

# Clean up green environment
azd env select production-green
azd down --force
```

### 카나리 배포
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

트래픽 분할은 Container Apps 구성에 속합니다 (Bicep 또는 Azure CLI)이며 `azure.yaml` `trafficSplit` 속성이 아닙니다. 미리 보기/프로비저닝과 이후 배포에서도 선택한 리비전 모드와 라우팅 규칙을 유지해야 합니다.

### 단계적 배포
```bash
#!/bin/bash
# deploy-staged.sh
set -e

echo "Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
./scripts/test-environment.sh dev

echo "Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
./scripts/test-environment.sh staging

echo "Manual approval required for production..."
read -p "Deploy to production? (y/N): " confirm
if [[ $confirm == [yY] ]]; then
    echo "Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    ./scripts/test-environment.sh production
fi
```

## 🐳 컨테이너 배포

### 컨테이너 앱 배포
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - BUILD_VERSION=${BUILD_VERSION}
        - NODE_ENV=production
    env:
      NODE_ENV: production
```

다음으로 런타임 비밀을 구성하세요. `configuration.secrets`/`secretRef` (또는 Key Vault 참조) 및 다음을 사용한 스케일링 `template.scale` 을 Container App 인프라에 설정합니다. 서비스 수준의 `secrets` 또는 `scale` 속성을 임의로 만들지 마세요. `azure.yaml`.

### 다단계 Dockerfile 최적화
```dockerfile
# Dockerfile
FROM node:22-alpine AS base
WORKDIR /app
COPY package*.json ./

FROM base AS development
RUN npm ci
COPY . .
CMD ["npm", "run", "dev"]

FROM base AS build
RUN npm ci
COPY . .
RUN npm run build
RUN npm prune --omit=dev

FROM node:22-alpine AS production
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
COPY package*.json ./
EXPOSE 3000
CMD ["npm", "start"]
```

## ⚡ 성능 최적화

### 서비스별 배포
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### 빌드 캐싱
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

표준 Node 워크플로는 패키지 스크립트를 사용합니다. 서비스 `prepackage` 훅으로 필요한 단계를 추가할 수 있습니다. Docker 계층 캐싱은 서비스 빌드 명령을 정의하는 것과 별개입니다.

### 효율적인 코드 배포
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 배포 모니터링

### 실시간 배포 모니터링
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### 상태 검사
```bicep
// Partial Container App container definition:
// merge into properties.template.containers[] in your Bicep resource.
probes: [
  {
    type: 'Readiness'
    httpGet: {
      path: '/health'
      port: 3000
      scheme: 'HTTP'
    }
    initialDelaySeconds: 10
    periodSeconds: 30
    timeoutSeconds: 10
    failureThreshold: 3
  }
]
```

앱에서 다음을 구현해야 합니다. `/health`; azd가 이를 자동으로 제공하지 않습니다. 일반적인 `azure.yaml` `healthCheck` 서비스 속성은 없습니다.

### 배포 후 유효성 검사
```bash
#!/bin/bash
# scripts/validate-deployment.sh
set -e

echo "Validating deployment..."

# Check application health
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

echo "Testing web application..."
if curl -f "$WEB_URL"; then
    echo "✅ Web application is healthy"
else
    echo "❌ Web application health check failed"
    exit 1
fi

echo "Testing API..."
if curl -f "$API_URL/lists"; then
    echo "✅ API is healthy"
else
    echo "❌ API health check failed"
    exit 1
fi

echo "Running integration tests..."
npm run test:integration

echo "✅ Deployment validation completed successfully"
```

## 🔐 보안 고려 사항

### 비밀 관리
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` 은 유효하지 않습니다. 일반 환경 값은 로컬에 평문으로 저장되므로 읽기 명령이 이를 숨겨 준다고 가정하지 마세요. 위 명령은 Key Vault 참조를 저장하지만 인프라/애플리케이션은 여전히 비밀을 사용하고 런타임 ID에 대한 액세스 권한을 부여해야 합니다.

### 네트워크 보안
Bicep에서 네트워크 매개 변수를 선언하고 사용한 다음 `infra/main.parameters.json`에 매핑하세요. 일반적인 `infra.parameters` 오버레이는 `azure.yaml`에 없습니다. 예시 문서용 IP 범위인 `203.0.113.0/24` 및 `198.51.100.0/24` 은 실제 사무실/VPN 네트워크가 아닙니다. 승인된 네트워크 범위로 교체하세요.

### ID 및 액세스 관리
Bicep에서 Container App의 `identity` 을 활성화하고 볼트 범위에서 필요한 Key Vault 데이터 평면 역할을 할당하세요. 해당 리소스에서 이름이 지정된 Key Vault 기반 비밀과 런타임 참조를 구성하세요. `identity` 및 `keyVault` 은 일반적인 azd 서비스 속성이 아닙니다. 자세한 내용은 다음을 참조하세요. [인증 및 관리 ID](../chapter-03-configuration/authsecurity.md).

## 🚨 롤백 전략

### 빠른 롤백
```bash
# AZD doesn't have built-in rollback. Recommended approaches:

# Option 1: Redeploy from Git (recommended)
git revert HEAD  # Revert the problematic commit
git push
azd deploy

# Option 2: Redeploy specific commit
git checkout "<previous-commit-hash>"
azd deploy
git checkout main
```

### 인프라 롤백
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### 데이터베이스 마이그레이션 롤백
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 배포 지표

### 배포 성능 추적
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### 사용자 지정 지표 수집
```yaml
# azure.yaml - Configure custom metrics
hooks:
  postdeploy:
    shell: sh
    run: |
      # Record deployment metrics
      DEPLOY_TIME=$(date +%s)
      SERVICE_COUNT=$(azd show --output json | jq '.services | length')
      
      # Send to monitoring system
      curl -X POST "https://metrics.company.com/deployments" \
        -H "Content-Type: application/json" \
        -d "{\"timestamp\": $DEPLOY_TIME, \"service_count\": $SERVICE_COUNT}"
```

## 🎯 모범 사례

### 1. 환경 일관성
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. 인프라 유효성 검사
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. 테스트 통합
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      # Unit tests
      npm run test:unit
      
      # Security scanning
      npm audit
      
      # Code quality checks
      npm run lint
      npm run type-check
      
  postdeploy:
    shell: sh
    run: |
      # Integration tests
      npm run test:integration
      
      # Performance tests
      npm run test:performance
      
      # Smoke tests
      npm run test:smoke
```

### 4. 문서화 및 로깅
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## 다음 단계

- [리소스 프로비저닝](provisioning.md) - 인프라 관리 자세히 알아보기
- [배포 전 계획](../chapter-06-pre-deployment/capacity-planning.md) - 배포 전략 계획하기
- [일반적인 문제](../chapter-07-troubleshooting/common-issues.md) - 배포 문제 해결하기
- [모범 사례](../chapter-07-troubleshooting/debugging.md) - 프로덕션에 적합한 배포 전략

## 🎯 실습 배포 연습

### 연습 1: 점진적 배포 워크플로 (20분)
<strong>목표</strong>: 전체 배포와 점진적 배포의 차이 익히기

**시작 조건:** Bash, Node.js 22, Git, azd 로그인, 배포 권한이 있는 Azure 구독이 필요합니다. 새 디렉터리에서 실행하세요. 요금이 발생하는 App Service/및 Cosmos DB 리소스가 생성될 수 있습니다. 소요 시간은 지역과 템플릿에 따라 다릅니다.

```bash
# Initial deployment
mkdir deployment-practice && cd deployment-practice
azd init --template todo-nodejs-mongo .
time azd up

# Record initial deployment time
echo "Full deployment: $(date)" > deployment-log.txt

# Make a code change
echo "// Updated $(date)" >> src/api/src/index.ts

# Deploy only code (fast)
time azd deploy
echo "Code-only deployment: $(date)" >> deployment-log.txt

# Compare times
cat deployment-log.txt

# Clean up
azd down --force --purge
```

**성공 기준:**
- [ ] 두 명령의 소요 시간을 기록합니다 (시간은 보장되지 않습니다)
- [ ] 두 명령이 모두 성공적으로 완료됩니다
- [ ] API가 계속 정상 작동합니다. 주석만 수정해도 UI에는 변화가 표시되지 않습니다
- [ ] 이후 인프라가 변경되지 않았습니다 `azd deploy`

**학습 성과**: `azd deploy` 는 인프라 프로비저닝을 건너뜁니다. 고정된 속도 향상을 가정하지 말고 측정한 시간을 비교하세요.

### 연습 2: 사용자 지정 배포 훅 (30분)
<strong>목표</strong>: 배포 전후 자동화 구현

**시작 조건:** 초기화된 `deployment-practice` 위 프로젝트입니다. 정리한 경우 코드만 배포를 테스트하기 전에 다시 실행하세요. `azd up` 아래 유효성 검사에서는 존재하지 않는 루트 스크립트가 아니라 API의 실제 빌드 스크립트를 사용합니다. `test:unit` 템플릿의 API 테스트에는 구성된 데이터베이스 액세스가 필요하므로 격리된 단위 테스트가 아닙니다.

```bash
# Create pre-deploy validation script
mkdir -p scripts
cat > scripts/pre-deploy-check.sh << 'EOF'
#!/bin/bash
set -e
echo "⚠️ Running pre-deployment checks..."

# Install API dependencies and check its actual lint/TypeScript build
npm --prefix src/api ci
if ! npm --prefix src/api run build; then
    echo "❌ Build validation failed! Aborting deployment."
    exit 1
fi

# Check for uncommitted changes
if [[ -n $(git status -s) ]]; then
    echo "⚠️ Warning: Uncommitted changes detected"
fi

echo "✅ Pre-deployment checks passed!"
EOF

chmod +x scripts/pre-deploy-check.sh

# Create post-deploy smoke test
cat > scripts/post-deploy-test.sh << 'EOF'
#!/bin/bash
set -e
echo "💨 Running smoke tests..."

WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')

if curl -f "$WEB_URL"; then
    echo "✅ Health check passed!"
else
    echo "❌ Health check failed!"
    exit 1
fi

echo "✅ Smoke tests completed!"
EOF

chmod +x scripts/post-deploy-test.sh

# Merge the following into the EXISTING azure.yaml using your editor.
# If hooks already exists, merge its children; never append a duplicate YAML key.
```

```yaml

hooks:
  predeploy:
    shell: sh
    run: ./scripts/pre-deploy-check.sh
    
  postdeploy:
    shell: sh
    run: ./scripts/post-deploy-test.sh
```

```bash
# Test deployment with hooks
azd deploy
```

**성공 기준:**
- [ ] 배포 전 스크립트가 배포 전에 실행됩니다
- [ ] 빌드 유효성 검사에 실패하면 배포가 중단됩니다
- [ ] 배포 후 스모크 테스트가 상태를 확인합니다
- [ ] 훅이 올바른 순서로 실행됩니다

### 연습 3: 다중 환경 배포 전략 (45분)
<strong>목표</strong>: 단계적 배포 워크플로 구현 (개발 → 스테이징 → 프로덕션)

**시작점:** 동일하게 초기화된 todo 프로젝트에 `jq`. 아래 환경을 실제 구독/위치 값으로 생성 (또는 각 환경에서 `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` 설정) <strong>전에</strong> 프롬프트 없이 실행되는 워크플로를 호출하세요. 누락된 값을 임의로 만들어 내는 대신 의도적으로 실패합니다. 실제 프로덕션 구독이 아닌 폐기 가능한 교육용 환경만 사용하세요.

```bash
# Create deployment script
cat > deploy-staged.sh << 'EOF'
#!/bin/bash
set -e

echo "🚀 Staged Deployment Workflow"
echo "=============================="

# Step 1: Deploy to dev
echo "
🛠️ Step 1: Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 2: Deploy to staging
echo "
🔍 Step 2: Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 3: Manual approval for production
echo "
✅ Dev and staging deployments successful!"
read -p "Deploy to production? (yes/no): " confirm

if [[ $confirm == "yes" ]]; then
    echo "
🎉 Step 3: Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"
    
    echo "
✅ Production deployment completed!"
else
    echo "❌ Production deployment cancelled"
fi
EOF

chmod +x deploy-staged.sh

# Create environments
# Reuse existing dev if you completed Exercise 1; create unused environments
azd env select dev
azd env new staging --subscription "<subscription-id>" --location eastus2
azd env new production --subscription "<subscription-id>" --location eastus2

# Run staged deployment
./deploy-staged.sh

# After verification, delete each disposable deployment (review prompts)
azd down --environment dev
azd down --environment staging
azd down --environment production
```

**성공 기준:**
- [ ] Dev 환경이 성공적으로 배포됨
- [ ] Staging 환경이 성공적으로 배포됨
- [ ] 프로덕션 환경에 수동 승인이 필요함
- [ ] 모든 환경에서 상태 확인이 정상적으로 작동함
- [ ] 필요한 경우 롤백할 수 있음

### 연습 4: 롤백 전략 (25분)
<strong>목표</strong>: Git을 사용하여 배포 롤백을 구현하고 테스트합니다

**시작점:** 기준 소스가 모두 커밋되어 있고 Git 작업 트리가 깨끗하며, 폐기 가능한 구성 환경이 마련된 todo 템플릿의 격리된 교육용 체크아웃입니다. 실제 프로덕션 프로젝트에서는 의도적으로 오류를 발생시키지 마세요. `APP_VERSION` 아래 내용은 앱에 명시적으로 연결하지 않는 한 기록 관리용일 뿐입니다.

```bash
# Deploy v1
azd env set APP_VERSION "1.0.0"
azd up

# Save v1 commit hash
V1_COMMIT=$(git rev-parse HEAD)
echo "v1 commit: $V1_COMMIT"

# Deploy v2 with breaking change
echo "throw new Error('Intentional break');" >> src/api/src/index.ts
git add src/api/src/index.ts
git commit -m "v2 with intentional break"
azd env set APP_VERSION "2.0.0"
DEPLOY_FAILED=false
azd deploy api || DEPLOY_FAILED=true

# Detect failure and rollback
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
if [ "$DEPLOY_FAILED" = true ] || ! curl -f "$API_URL/lists"; then
    echo "❌ v2 deployment failed! Rolling back..."
    
    # Rollback using git
    git revert HEAD --no-edit
    
    # Rollback environment
    azd env set APP_VERSION "1.0.0"
    
    # Redeploy v1
    azd deploy api
    curl --fail "$API_URL/lists"
    
    echo "✅ Rolled back to v1.0.0"
fi

# Clean up the disposable deployment when finished
azd down
```

**성공 기준:**
- [ ] 배포 실패를 감지할 수 있음
- [ ] 롤백 스크립트가 자동으로 실행됨
- [ ] 애플리케이션이 정상 작동 상태로 복구됨
- [ ] 롤백 후 상태 확인이 통과함

## 📊 배포 메트릭 추적

### 배포 성능 추적

```bash
# Create deployment metrics script
cat > track-deployment.sh << 'EOF'
#!/bin/bash
START_TIME=$(date +%s)

azd deploy "$@"
DEPLOY_STATUS=$?

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "
📊 Deployment Metrics:"
echo "Duration: ${DURATION}s"
echo "Timestamp: $(date)"
echo "Environment: $(azd env get-value AZURE_ENV_NAME)"
echo "Services: $(azd show --output json | jq -r '.services | keys | join(", ")')"

# Log to file
echo "$(date +%Y-%m-%dT%H:%M:%S),$DURATION,$(azd env get-value AZURE_ENV_NAME)" >> deployment-metrics.csv
exit "$DEPLOY_STATUS"
EOF

chmod +x track-deployment.sh

# Use it
./track-deployment.sh
```

**메트릭 분석:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## 추가 자료

- [Azure Developer CLI 배포 참조](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service 배포](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps 배포](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions 배포](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

<strong>탐색</strong>
- **이전 강의**: [첫 프로젝트](../chapter-01-foundation/first-project.md)
- **다음 강의**: [리소스 프로비저닝](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->