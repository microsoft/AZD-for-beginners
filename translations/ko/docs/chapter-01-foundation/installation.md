# 설치 및 설정 가이드

**장 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 1장 - 기초 및 빠른 시작
- **⬅️ 이전**: [AZD 기초](azd-basics.md)
- **➡️ 다음**: [첫 프로젝트](first-project.md)
- **🚀 다음 장**: [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 소개

이 종합 가이드에서는 Azure Developer CLI (azd) 를 시스템에 설치하고 구성하는 방법을 안내합니다. 다양한 운영 체제에 맞는 여러 설치 방법, 인증 설정, Azure 배포를 위한 개발 환경 준비에 필요한 초기 구성 방법을 알아봅니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.
- 운영 체제에 Azure Developer CLI를 성공적으로 설치하기
- 여러 방법으로 Azure 인증 구성하기
- 필수 사전 요구 사항에 맞게 개발 환경 설정하기
- 다양한 설치 옵션과 각 옵션의 사용 시점 이해하기
- 일반적인 설치 및 설정 문제 해결하기

## 학습 성과

이 강의를 마치면 다음을 할 수 있습니다.
- 플랫폼에 적합한 방법으로 azd 설치하기
- azd auth login을 사용하여 Azure에 인증하기
- 설치를 확인하고 기본 azd 명령 테스트하기
- 최적의 azd 사용을 위해 개발 환경 구성하기
- 일반적인 설치 문제를 직접 해결하기

이 가이드는 운영 체제나 개발 환경에 관계없이 시스템에 Azure Developer CLI를 설치하고 구성하는 데 도움을 줍니다.

## 사전 요구 사항

azd를 설치하기 전에 다음을 준비하세요.
- **Azure 구독** - [무료 계정 만들기](https://azure.microsoft.com/free/)
- **Azure CLI** (선택 사항) - 다음 명령을 명시적으로 실행하는 예제를 위한 도구 `az`; azd는 별도로 인증합니다
- **Git** - 템플릿 복제 및 버전 관리용
- **Docker** (선택 사항) - 컨테이너화된 애플리케이션용

**2장 Foundry GA 경로:** AZD **1.37.0 이상을 사용하고**, 번들을 설치한 다음 `azd ext install microsoft.foundry`을 사용하고 Python **3.13+** 및 최신 **uv** 를 사용하여 호스팅 에이전트 샘플을 실행하세요. 코드 배포 모드는 원격으로 빌드하므로 로컬 Docker 빌드가 필요하지 않습니다. Foundry 권한, 지역별 모델 사용 가능 여부 및 할당량은 여전히 필요합니다. 자세한 내용은 [호스팅 에이전트 설정](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## 설치 방법

### Windows

#### 옵션 1: Windows 패키지 관리자 (권장)
```cmd
winget install microsoft.azd
```

#### 옵션 2: PowerShell 설치 스크립트
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### 옵션 3: Chocolatey
```cmd
choco install azd
```

#### 옵션 4: 수동 설치
1. 최신 릴리스를 다운로드하세요: [GitHub](https://github.com/Azure/azure-dev/releases)
2. 다음 위치에 압축을 푸세요: `C:\Program Files\azd\`
3. PATH 환경 변수에 추가하세요

### macOS

#### 옵션 1: Homebrew (권장)
```bash
brew tap azure/azd
brew install azd
```

#### 옵션 2: 설치 스크립트
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 옵션 3: 수동 설치
macOS 아키텍처에 맞는 아카이브를 다운로드하세요: [릴리스 자산](https://github.com/Azure/azure-dev/releases)에서 압축을 푼 다음 `azd` 바이너리를 `PATH`.

### Linux

#### 옵션 1: 설치 스크립트 (권장)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 옵션 2: 패키지 관리자

**릴리스 자산에서 수동 설치:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

일부 Codespaces 및 개발 컨테이너 환경에는 이미 `azd`가 포함되어 있지만, 당연히 있다고 가정하지 말고 확인해야 합니다:

```bash
azd version
```

이 `azd` 없으면 해당 환경의 표준 스크립트로 설치하세요.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

이 임시 컨테이너는 실행 간 로그인 상태를 유지하지 않습니다. 반복 배포에는 [개발 컨테이너 설정](dev-containers.md)을 사용하세요. 컨테이너 빌드에는 컨테이너 내부에서 액세스할 수 있는 Docker 데몬도 필요합니다.

## ✅ 설치 확인

설치 후 azd가 정상적으로 작동하는지 확인하세요:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

예상 출력:
```
azd version 1.x.x (commit xxxxxx)
```

<strong>참고</strong>: 실제 버전 번호는 달라질 수 있습니다. 최신 버전은 [Azure Developer CLI 릴리스](https://github.com/Azure/azure-dev/releases) 를 확인하세요.

**✅ 설치 성공 체크리스트:**
- [ ] `azd version` 오류 없이 버전 번호가 표시됩니다
- [ ] `azd --help` 명령 문서가 표시됩니다
- [ ] `azd template list` 사용 가능한 템플릿이 표시됩니다
- [ ] 테스트 디렉터리를 만들고 다음을 실행할 수 있습니다: `azd init` 정상적으로

**모든 확인을 통과했다면 이제 다음 단계인 [첫 프로젝트](first-project.md)!**

## 인증 설정

### 초보자에게 권장하는 설정

AZD 우선 워크플로에서는 다음을 사용하여 로그인하세요: `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

강의 중에 직접 `az` 명령을 실행하려는 경우에만 Azure CLI 로그인을 사용하세요.

### Azure CLI 인증 (선택 사항)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### 어떤 로그인 흐름을 사용해야 하나요?

- 다음 사용: `azd auth login` 초보자용 AZD 경로를 따라 주로 `azd` 명령을 실행하는 경우
- 다음도 사용: `az login` 또한 `az account show` 같은 Azure CLI 명령을 실행하거나 리소스를 직접 검사하려는 경우
- 연습에 `azd` 및 `az` 명령이 모두 포함되어 있다면 시작할 때 두 로그인 명령을 모두 한 번씩 실행하세요.

### 디바이스 코드 인증
헤드리스 시스템을 사용하거나 브라우저에 문제가 있는 경우:
```bash
azd auth login --use-device-code
```

### 서비스 주체 (CI/CD)
자동화 환경의 경우:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### 전체 설정 확인

1장을 시작하기 전에 빠르게 준비 상태를 확인하려면:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## 구성

### 전역 구성
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### 환경 변수
셸 프로필에 추가 (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE 통합

### Visual Studio Code
Azure Developer CLI 확장을 설치하세요:
1. VS Code 열기
2. 확장으로 이동 (Ctrl+Shift+X)
3. "Azure Developer CLI" 검색
4. 확장 설치

기능:
- azure.yaml용 IntelliSense
- 통합 터미널 명령
- 템플릿 탐색
- 배포 모니터링

### GitHub Codespaces
만들기 `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Azure 플러그인 설치
2. Azure 자격 증명 구성
3. 통합 터미널에서 azd 명령 사용

## 🐛 설치 문제 해결

### 일반적인 문제

#### 권한 거부 (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH 문제
azd를 PATH에 수동으로 추가하세요:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### 네트워크/프록시 문제
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### 버전 충돌
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### 추가 도움말
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd 업데이트

### 업데이트 확인
azd는 새 릴리스가 있으면 알림을 표시합니다. 다음 명령으로 현재 빌드를 확인할 수도 있습니다:
```bash
azd version
```

### 수동 업데이트

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 자주 묻는 질문

<details>
<summary><strong>azd와 az CLI의 차이점은 무엇인가요?</strong></summary>

**Azure CLI (az)**: 개별 Azure 리소스를 관리하는 저수준 도구
- `az webapp create`, `az storage account create`
- 한 번에 하나의 리소스
- 인프라 관리 중심

**Azure Developer CLI (azd)**: 완전한 애플리케이션 배포를 위한 고수준 도구
- `azd up` 모든 리소스와 함께 전체 앱을 배포합니다
- 템플릿 기반 워크플로
- 개발자 생산성 중심

**두 도구는 서로 독립적입니다**: azd는 기본적으로 자체 인증을 사용합니다. 다음 명령을 위해서만 Azure CLI를 설치하고 로그인하거나 `az` 명령에 명시적으로 사용하도록 설정하세요. `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>기존 Azure 리소스에 azd를 사용할 수 있나요?</strong></summary>

예! 다음 작업을 할 수 있습니다:
1. 기존 리소스를 azd 환경으로 가져오기
2. Bicep 템플릿에서 기존 리소스 참조하기
3. 기존 인프라와 함께 새 배포에 azd 사용하기

자세한 내용은 [구성 가이드](../chapter-03-configuration/configuration.md) 를 참조하세요.
</details>

<details>
<summary><strong>Azure Government 또는 Azure China에서 azd를 사용할 수 있나요?</strong></summary>

예, 클라우드를 구성하세요:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

Azure CLI도 사용하는 경우에는 `az cloud set --name ...` 도 별도로 구성하세요. 템플릿 서비스 및 모델 사용 가능 여부는 클라우드마다 다릅니다.
</details>

<details>
<summary><strong>CI/CD 파이프라인에서 azd를 사용할 수 있나요?</strong></summary>

물론입니다! azd는 자동화를 위해 설계되었습니다:
- GitHub Actions 통합
- Azure DevOps 지원
- 서비스 주체 인증
- 비대화형 모드

CI [배포 가이드](../chapter-04-infrastructure/deployment-guide.md) 및/CD 패턴은 를 참조하세요.
</details>

<details>
<summary><strong>azd 사용 비용은 얼마인가요?</strong></summary>

azd 자체는 **완전히 무료이며** 오픈 소스입니다. 다음 항목에 대해서만 비용을 지불하면 됩니다:
- 배포하는 Azure 리소스
- Azure 사용 요금 (컴퓨팅, 저장소 등)

다음을 사용하여 `azd provision --preview` 제안된 리소스를 검사한 다음, [Azure 가격 계산기](https://azure.microsoft.com/pricing/calculator/)로 비용을 추정하세요. 미리 보기에서는 가격을 계산하지 않습니다.
</details>

## 다음 단계

1. **인증 완료**: Azure 구독에 액세스할 수 있는지 확인
2. **첫 배포 시도**: 다음 안내를 따르세요: [첫 프로젝트 가이드](first-project.md)
3. **템플릿 탐색**: 다음 명령으로 사용 가능한 템플릿을 찾아보세요: `azd template list`
4. **IDE 구성**: 개발 환경 설정

## 지원

문제가 발생하면 다음을 이용하세요:
- [공식 문서](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [문제 보고](https://github.com/Azure/azure-dev/issues)
- [커뮤니티 토론](https://github.com/Azure/azure-dev/discussions)
- [Azure 지원](https://azure.microsoft.com/support/)
- [**Azure 에이전트 기술**](https://skills.sh/microsoft/github-copilot-for-azure) - 편집기에서 바로 Azure 명령 안내 받기: `npx skills add microsoft/github-copilot-for-azure`

---

**장 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 장**: 1장 - 기초 및 빠른 시작
- **⬅️ 이전**: [AZD 기초](azd-basics.md) 
- **➡️ 다음**: [첫 프로젝트](first-project.md)
- **🚀 다음 장**: [2장: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ 설치 완료!** 계속 진행: [첫 프로젝트](first-project.md) azd로 빌드를 시작하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->