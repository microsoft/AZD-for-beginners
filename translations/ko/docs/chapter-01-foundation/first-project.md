# 첫 프로젝트 - 실습 튜토리얼

**장 탐색:**
- **📚 과정 홈**: [AZD 초보자 과정](../../README.md)
- **📖 현재 장**: 1장 - 기초 및 빠른 시작
- **⬅️ 이전**: [설치 및 설정](installation.md)
- **➡️ 다음**: [자체 앱 가져오기](bring-your-own-app.md)
- **🚀 다음 장**: [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 소개

첫 번째 Azure Developer CLI 프로젝트에 오신 것을 환영합니다! React 프런트엔드, Node.js API, Azure Cosmos DB를 사용하는 할 일 애플리케이션을 배포합니다. 템플릿은 기존 이름을 유지합니다 `todo-nodejs-mongo`; 현재 인프라는 NoSQL용 Cosmos DB를 사용하므로 다운로드한 README와 `infra/` 를 살펴보고 이름만으로 데이터베이스 API를 추측하지 마세요.

> 다음 내용을 기준으로 검토했습니다: `azd 1.37.2` 및 2026년 11월 공개 템플릿. 아래 예제는 Bash를 사용하며, JSON 추출에는 또한 다음이 필요합니다 `jq`. Azure 배포에는 비용이 발생하며 이번 검토 중에는 실행하지 않았습니다.

> **보관된 템플릿 안내 (2026-12-10):** 외부 `todo-*` 저장소
> 이 과거 안내에서 사용된 항목은 현재 보관 처리되었습니다. 해당 종속성/런타임
> 호환성은 이 과정의 현재 샘플 테스트로 검증되지 않았습니다. 처음 배포를 유지 관리되는 방식으로 수행하려면
> 을 따르세요
> [로컬 Flask API 안내](../../examples/container-app/simple-flask-api/README.md).
> 아래의 이전 템플릿 명령을 현재 권장 경로로 간주하지 마세요.

## 학습 목표

이 튜토리얼을 완료하면 다음을 수행할 수 있습니다.
- 템플릿을 사용한 azd 프로젝트 초기화 워크플로를 익힙니다
- Azure Developer CLI 프로젝트 구조와 구성 파일을 이해합니다
- 인프라 프로비저닝을 포함한 애플리케이션 전체 배포를 Azure에 수행합니다
- 애플리케이션 업데이트 및 재배포 전략을 구현합니다
- 개발 및 스테이징을 위한 여러 환경을 관리합니다
- 리소스 정리 및 비용 관리 방법을 적용합니다

## 학습 성과

완료 후 다음을 수행할 수 있습니다.
- 템플릿에서 azd 프로젝트를 독립적으로 초기화하고 구성합니다
- azd 프로젝트 구조를 효과적으로 탐색하고 수정합니다
- 단일 명령으로 풀스택 애플리케이션을 Azure에 배포합니다
- 일반적인 배포 문제와 인증 문제를 해결합니다
- 서로 다른 배포 단계에 사용할 여러 Azure 환경을 관리합니다
- 애플리케이션 업데이트를 위한 지속적 배포 워크플로를 구현합니다

## 시작하기

### 사전 요구 사항 체크리스트
- ✅ Azure Developer CLI가 설치되어 있음 ([설치 가이드](installation.md))
- ✅ 다음을 사용해 AZD 인증을 완료함 `azd auth login`
- ✅ 시스템에 Git이 설치되어 있음
- ✅ Node.js 22 LTS (또는 다운로드한 템플릿에서 요구하는 지원 버전)
- ✅ Visual Studio Code (권장)

계속하기 전에 저장소 루트에서 설정 검사기를 실행하세요.

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### 설정 확인
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### 선택 사항인 Azure CLI 인증 확인

```bash
az account show
```

### Node.js 버전 확인
```bash
node --version
```

## 1단계: 템플릿 선택 및 초기화

React 프런트엔드와 Node.js API 백엔드가 포함된 인기 할 일 애플리케이션 템플릿으로 시작해 보겠습니다.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### 방금 수행한 작업
- 템플릿 코드를 로컬 디렉터리에 다운로드했습니다
- 서비스 정의가 포함된 `azure.yaml` 파일을 만들었습니다
- 디렉터리에 인프라 코드를 설정했습니다 `infra/` 디렉터리
- 환경 구성을 만들었습니다

## 2단계: 프로젝트 구조 살펴보기

azd가 만든 항목을 살펴보겠습니다.

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

다음 항목이 표시됩니다.
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### 이해해야 할 주요 파일

**azure.yaml** - azd 프로젝트의 핵심:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - 인프라 정의:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 3단계: 프로젝트 사용자 지정 (선택 사항)

배포하기 전에 애플리케이션을 사용자 지정할 수 있습니다.

### 프런트엔드 수정
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

간단히 변경해 보세요.
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### 환경 변수 구성
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

이 두 사용자 지정 값은 로컬 저장소만 보여 줍니다. 기본 템플릿은 다음을 사용하지 않으므로 `WEBSITE_TITLE` 또는 `API_VERSION`를 사용하지 않으므로 앱에는 영향을 주지 않습니다. 위에서 명시적으로 소스 코드를 수정했기 때문에 표시되는 제목이 바뀝니다.

## 4단계: Azure에 배포

이제 가장 흥미로운 단계입니다. 모든 항목을 Azure에 배포합니다!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### 배포 중에는 어떤 작업이 진행되나요?

워크플로에서 인프라를 프로비저닝하고 패키징한 다음/코드를 배포합니다. 정확한 순서는 다음을 통해 사용자 지정할 수 있습니다 `workflows.up` 의 `azure.yaml`; 이 템플릿은 프로비저닝 후 배포를 지정합니다. 모든 템플릿에 보편적으로 적용되는 단계 순서가 있다고 가정하지 마세요.

### 예상 출력
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 5단계: 애플리케이션 테스트

### 애플리케이션에 액세스
배포 출력에 제공된 URL을 클릭하거나 언제든지 다음 명령으로 확인하세요.
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### 할 일 앱 테스트
1. **할 일 항목 추가** - "할 일 추가"를 클릭하고 작업을 입력합니다
2. **완료로 표시** - 완료된 항목에 체크 표시를 합니다
3. **항목 삭제** - 더 이상 필요하지 않은 할 일을 삭제합니다

### 애플리케이션 모니터링
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ 배포 확인

계속하기 전에 이 간단한 체크리스트를 따라 모든 항목이 실제로 작동하는지 확인하세요. "배포 성공"이 "앱 작동"을 의미한다고 가정하지 마세요.

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**다음 항목이 확인되면 배포가 검증된 것입니다:**
- ✅ `azd show` 에 연결 가능한 엔드포인트 URL이 표시됨
- ✅ URL을 브라우저에서 오류 없이 열 수 있음
- ✅ 핵심 기능이 작동함 (추가/완료/할 일 삭제)
- ✅ `azd monitor --logs` 예기치 않은 오류 없이 요청이 들어오는 것을 표시함

검사 항목 중 실패한 것이 있다면 다음으로 이동하세요. [7장: 문제 해결](../chapter-07-troubleshooting/README.md).

## 6단계: 변경 후 재배포

변경을 적용하고 업데이트가 얼마나 쉬운지 확인해 보겠습니다.

### API 수정
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

사용자 지정 응답 헤더를 추가합니다.
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### 코드 변경 사항만 배포
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 7단계: 여러 환경 관리

프로덕션 전에 변경 사항을 테스트할 스테이징 환경을 만듭니다.

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### 환경 비교
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 8단계: 리소스 정리

실험을 마쳤으면 지속적인 비용이 발생하지 않도록 리소스를 정리하세요.

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## 기존 앱과 AI 기반 앱: 동일한 워크플로

방금 기존 웹 애플리케이션을 배포했습니다. 그렇다면 Microsoft Foundry Models를 기반으로 하는 채팅 애플리케이션 같은 AI 기반 앱을 배포하려면 어떨까요?

좋은 소식은 다음과 같습니다. **워크플로가 동일합니다.**

| 단계 | 기존 할 일 앱 | AI 채팅 앱 |
|------|-----------------|-------------|
| 초기화 (빈 디렉터리) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| 인증 | `azd auth login` | `azd auth login` |
| 배포 | `azd up` | `azd up` |
| 모니터링 | `azd monitor` | `azd monitor` |
| 정리 | `azd down --force --purge` | `azd down --force --purge` |

수명 주기 명령은 동일하지만 사전 요구 사항은 다릅니다. AI 템플릿에는 모델 액세스, 지역별 할당량, 데이터 수집 및 추가 구성이 필요할 수 있습니다. 배포하기 전에 README를 읽으세요. `azd up` 로는 누락된 권한이나 할당량을 제공할 수 없습니다.

이것이 azd의 핵심 원칙입니다. **하나의 워크플로, 모든 워크로드.** 이 튜토리얼에서 연습한 초기화, 배포, 모니터링, 재배포 및 정리 기술은 AI 애플리케이션과 에이전트에도 똑같이 적용됩니다.

---

## 배운 내용

축하합니다! 다음 작업을 성공적으로 완료했습니다.
- ✅ 템플릿에서 azd 프로젝트 초기화
- ✅ 프로젝트 구조와 주요 파일 살펴보기
- ✅ 풀스택 애플리케이션을 Azure에 배포
- ✅ 코드를 변경하고 재배포
- ✅ 여러 환경 관리
- ✅ 리소스 정리

## 🎯 기술 검증 연습

### 연습 1: 다른 템플릿 배포 (15분)
<strong>목표</strong>: azd init 및 배포 워크플로에 대한 숙련도 입증

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**성공 기준:**
- [ ] 오류 없이 애플리케이션이 배포됨
- [ ] 브라우저에서 애플리케이션 URL에 액세스할 수 있음
- [ ] 애플리케이션이 정상적으로 작동함 (추가/할 일 삭제)
- [ ] 모든 리소스를 성공적으로 정리함

### 연습 2: 구성 사용자 지정 (20분)
<strong>목표</strong>: 로컬 환경 값 저장을 연습하되 이를 런타임 구성으로 혼동하지 않기

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**성공 기준:**
- [ ] 사용자 지정 환경을 성공적으로 만듦
- [ ] 환경 변수를 설정하고 가져올 수 있음
- [ ] `azd env get-value APP_TITLE` 다음을 출력함 `My Custom Todo App`
- [ ] 코드가 값을 사용하지 않는 한 이러한 값이 기본 앱을 변경하지 않는 이유를 설명할 수 있음/인프라에서 값을 사용함

### 연습 3: 다중 환경 워크플로 (25분)
<strong>목표</strong>: 환경 관리 및 배포 전략 숙달

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**성공 기준:**
- [ ] 구성이 서로 다른 두 환경을 만듦
- [ ] 두 환경 모두 성공적으로 배포됨
- [ ] 다음을 사용하여 환경 간에 전환할 수 있음 `azd env select`
- [ ] 환경 간에 환경 변수가 다름
- [ ] 두 환경을 모두 성공적으로 정리함

## 📊 진행 상황

**투자한 시간**: ~60~90분  
**습득한 기술**:
- ✅ 템플릿 기반 프로젝트 초기화
- ✅ Azure 리소스 프로비저닝
- ✅ 애플리케이션 배포 워크플로
- ✅ 환경 관리
- ✅ 구성 관리
- ✅ 리소스 정리 및 비용 관리

**다음 단계**: 이제 다음 내용을 배울 준비가 되었습니다. [구성 가이드](../chapter-03-configuration/configuration.md) 고급 구성 패턴!

## 일반적인 문제 해결

### 인증 오류
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### 배포 실패
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### 리소스 이름 충돌
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### 포트/네트워크 문제
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## 다음 단계

첫 프로젝트를 완료했으니 다음 고급 주제를 살펴보세요.

### 1. 인프라 사용자 지정
- [코드형 인프라](../chapter-04-infrastructure/provisioning.md)
- [데이터베이스 인프라 추가](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI 설정/CD
- [배포 가이드](../chapter-04-infrastructure/deployment-guide.md) - 전체 CI/CD 워크플로
- [Azure Developer CLI 문서](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - 파이프라인 구성

### 3. 프로덕션 모범 사례
- [배포 가이드](../chapter-04-infrastructure/deployment-guide.md) - 보안, 성능 및 모니터링

### 4. 더 많은 템플릿 살펴보기
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## 추가 리소스

### 학습 자료
- [Azure Developer CLI 문서](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 아키텍처 센터](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### 커뮤니티 및 지원
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure 개발자 커뮤니티](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### 템플릿 및 예제
- [공식 템플릿 갤러리](https://azure.github.io/awesome-azd/)
- [커뮤니티 템플릿 기여](https://github.com/Azure/awesome-azd)
- [할 일 템플릿 소스](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**첫 azd 프로젝트를 완료하신 것을 축하합니다!** 이제 자신 있게 Azure에서 멋진 애플리케이션을 빌드하고 배포할 준비가 되었습니다.

---

**장 탐색:**
- **📚 과정 홈**: [AZD 초보자 과정](../../README.md)
- **📖 현재 장**: 1장 - 기초 및 빠른 시작
- **⬅️ 이전**: [설치 및 설정](installation.md)
- **➡️ 다음**: [자체 앱 가져오기](bring-your-own-app.md)
- **🚀 다음 장**: [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->