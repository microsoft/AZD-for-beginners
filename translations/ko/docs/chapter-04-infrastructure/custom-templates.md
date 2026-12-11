# 나만의 azd 템플릿 만들기

**챕터 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 4 - 인프라를 코드로 관리하기 및 배포
- **⬅이전**: [배포 가이드](deployment-guide.md)
- **🚀 다음 챕터**: [챕터 5: 다중 에이전트 솔루션](../chapter-05-multi-agent/README.md)

> 검토 기준일: `azd 1.37.2` (2026년 11월)입니다. 이 문서는 **일부 파일만 다루는 템플릿 작성 안내서**, 이며 완전한 템플릿은 아닙니다. 배포하기 전에 애플리케이션 코드와 `modules/web.bicep` 환경, 레지스트리, Container App, 출력값을 직접 추가해야 합니다. 이번 검토에서는 Azure 프로비저닝을 실행하지 않았습니다.

## 소개

지금까지는 *사용해 왔습니다* 템플릿을 `azd init --template <name>`사용해 왔습니다. 하지만 팀이 선호하는 프로젝트 구조(예를 들어 Cosmos DB와 적절한 모니터링 기능을 갖춘 Container App)를 정했다면, 이를 직접 재사용 가능한 템플릿으로 만들고 싶을 것입니다. 템플릿은 azd가 읽을 수 있도록 정해진 구조를 갖춘 Git 리포지토리일 뿐입니다. 이 강의에서는 처음부터 템플릿을 만들고, 테스트하고, (원한다면) 커뮤니티 갤러리에 게시하는 방법을 알아봅니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.
- 폴더를 "azd 템플릿"으로 만드는 요소 이해하기
- 필수 파일과 폴더 구조 파악하기
- 추가하기 `azure.yaml` 및 `infra/` 다른 사람이 재사용할 수 있도록 하기
- 공유하기 전에 로컬에서 템플릿 테스트하기
- 템플릿을 게시하고 (원한다면) Awesome AZD에 제출하기

## 학습 성과

이 강의를 마치면 다음을 할 수 있습니다.
- 새 템플릿 리포지토리의 기본 구조 만들기
- 어떤 구독에서도 작동하도록 인프라 매개 변수화하기
- 다음을 사용해 템플릿 검증하기 `azd init` 및 `azd up`
- 커뮤니티 갤러리에 필요한 메타데이터 추가하기

---

## 템플릿이란 무엇인가요?

azd 템플릿은 **Git 리포지토리로,** 최소한 다음 항목을 포함합니다.

| 파일 / 폴더 | 용도 | 필수 여부 |
|---------------|---------|-----------|
| `azure.yaml` | 서비스, 호스트 및 인프라 공급자를 설명합니다 | ✅ 예 |
| `infra/` | Bicep 또는 Terraform 프로비저닝 정의 | 이 명시적 IaC 예제에는 필요하며, 생성된 인프라를 사용하는 프로젝트에서는 생략할 수 있습니다 |
| `src/` (또는 코드) | azd가 배포하는 애플리케이션 코드 | 소스 기반 서비스에는 필요하지만, 모든 템플릿에 애플리케이션 코드가 포함되는 것은 아닙니다 |
| `README.md` | 템플릿 사용 방법 | ✅ 적극 권장 |
| `.azdo/` 또는 `.github/` | CI/CD 파이프라인 정의 | 선택 사항 |
| `.devcontainer/` | 재현 가능한 개발 환경 | 선택 사항 |
| `azure.yaml` `metadata` | 템플릿 식별 정보/원격 분석 정보 | 권장 사항입니다. Git 리포지토리를 게시하는 데 꼭 필요하지는 않습니다 |

특별한 마법은 없습니다. 다음 명령을 실행하면 `azd init --template you/your-repo`, azd가 리포지토리를 복제하고 다음을 읽습니다. `azure.yaml`.

---

## 1단계: 리포지토리 기본 구조 만들기

폴더 구조를 직접 만들거나 최소 템플릿에서 시작해 수정합니다.

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

완성된 구조는 일반적으로 다음과 같습니다.

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## 2단계: 작성하기 `azure.yaml`

이 부분이 템플릿의 핵심입니다. azd에 무엇을 어떻게 배포할지 알려 줍니다.

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> 필드 `metadata.template` 는 갤러리 원격 분석에서 사용량을 집계하는 데 사용됩니다. 다음 규칙을 따르세요. `name@version` 규칙을 따르세요.

---

## 3단계: 인프라 매개 변수화하기

가장 중요한 규칙은 *재사용 가능한* 템플릿의 경우 다음과 같습니다. **이름, 리전 또는 구독별 값을 코드에 직접 지정하지 마세요.** 매개 변수와 리소스 토큰 패턴을 사용하면 누구의 구독에서도 동일한 템플릿이 작동합니다.

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

이 템플릿이 템플릿으로 사용하기에 적합한 이유는 두 가지입니다.

1. **`azd-env-name` 태그** — azd는 이를 사용해 환경별 리소스를 추적하고 정리합니다.
2. **`uniqueString(...)` 리소스 토큰** — 충돌을 줄이기 위해 안정적인 해시 접미사를 생성하지만, 전역 고유성을 보장하지는 않습니다.

누락된 `modules/web.bicep` 은 다음을 입력으로 받아야 합니다. `name`, `location`, 그리고 `tags`, Container Apps 환경을 프로비저닝해야 합니다./레지스트리와 앱을 만들고, 앱에 다음 태그를 지정해야 합니다. `azd-service-name: web`, 그리고 다음을 내보내야 합니다. `uri`. 또한 선택한 빌드 및/배포 흐름 (예를 들어 `AZURE_CONTAINER_REGISTRY_ENDPOINT` 루트 모듈에서)도 제공해야 합니다. 엔드포인트 출력값만으로는 서비스 검색, 애플리케이션 설정 또는 레지스트리 인증이 연결되지 않습니다.

azd가 환경에서 주입하는 값을 읽는 일치하는 매개 변수 파일을 제공합니다.

다음 내용을 파일로 저장합니다. `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd는 `${AZURE_ENV_NAME}` 및 `${AZURE_LOCATION}` 을 현재 환경에서 자동으로 대체합니다.

---

## 4단계: 로컬에서 템플릿 테스트하기

공유하기 전에 깨끗한 상태에서 템플릿이 작동하는지 확인하세요.

**로컬 폴더에서 테스트** (Git에 푸시할 필요 없음):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**그런 다음 해체를 테스트합니다**—좋은 템플릿은 모든 리소스를 완전히 정리합니다.

```bash
azd down --force --purge
```

이 `azd down` 리소스를 남긴다면 환경,/리소스 그룹 검색, 외부/공유 리소스, 권한, 잠금 및 삭제 보호를 확인하세요. `--purge` 는 로컬 `.azure/` 상태를 삭제하지 않습니다.

> **팁:** 누락된 파일을 모두 추가한 후 먼저 다음을 실행하세요. `azd provision --preview` . 미리 보기 전에 후크를 확인하세요. 후크가 부작용을 일으키는 명령을 실행할 수 있습니다. 미리 보기는 비용 견적도 아니며 프로비저닝 성공을 보장하지도 않습니다.

---

## 5단계: 템플릿 게시하기

리포지토리를 GitHub에 푸시합니다 (다른 사람이 사용하도록 하려면 공개로 설정하세요):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

이제 누구나 사용할 수 있습니다.

```bash
azd init --template your-github-username/my-azd-template .
```

---

## 6단계 (선택 사항): Awesome AZD에 제출하기

은 [Awesome AZD 갤러리](https://azure.github.io/awesome-azd/) 에서 커뮤니티 템플릿을 소개합니다. 등록되려면 리포지토리에 다음이 포함되어야 합니다.

- ✅ 명확한 `README.md` 필수 조건, 아키텍처 다이어그램 및 비용 정보를 포함한 문서
- ✅ 작동하는 `azure.yaml` 와 함께 `metadata.template`
- ✅ 새 구독에서 문제없이 프로비저닝되는 인프라
- ✅ `LICENSE` 파일
- ✅ (권장) 원클릭 Codespaces 실행을 위한 `.devcontainer/` 파일

기여 가이드에 따라 템플릿을 갤러리의 데이터 파일에 추가하는 풀 리퀘스트를 열어 제출합니다. 자세한 내용은 다음을 참조하세요. [Awesome AZD 리포지토리](https://github.com/Azure/awesome-azd).

---

## 자주 발생하는 문제

| 문제 | 해결 방법 |
|---------|-----|
| 리소스 이름을 코드에 직접 지정함 | 다음을 사용하세요. `uniqueString()` 리소스 토큰 |
| `azd down` 에서 리소스가 남음 | 모든 리소스에 태그를 지정하세요 (또는 리소스 그룹) 에 `azd-env-name` |
| 내 환경에서는 작동하지만 다른 사람의 환경에서는 작동하지 않음 | 구독 ID, 테넌트 ID 및 리전 가정을 제거하세요 |
| 출력값이 앱에 연결되지 않음 | 다음과 일치시키고 `azd-service-name`/`resourceName` 배포에 사용한 뒤 출력값을 앱 설정에 명시적으로 매핑하세요 |
| 갤러리 제출이 거부됨 | 다음을 추가하세요. `README.md`, `LICENSE`, 그리고 `metadata.template` |

---

## 요약

- 템플릿은 다음이 포함된 Git 리포지토리일 뿐입니다. `azure.yaml`, `infra/`, 그리고 코드.
- 이름, 리전, ID 등 모든 항목을 매개 변수화하여 어디서나 실행되도록 하세요.
- 항상 다음을 사용해 리소스에 태그를 지정하세요. `azd-env-name` 그래야 `azd down` 이 작동합니다.
- 게시 전에 다음을 사용해 로컬에서 테스트하세요. `azd init --template <local-path>` 게시하기 전에
- 메타데이터와 README를 추가해 Awesome AZD에 제출하세요.

---

## 🔗 탐색

| 방향 | 리소스 |
|-----------|----------|
| <strong>이전</strong> | [배포 가이드](deployment-guide.md) |
| **챕터 홈** | [챕터 4: 인프라를 코드로 관리하기](README.md) |
| **다음 챕터** | [챕터 5: 다중 에이전트 솔루션](../chapter-05-multi-agent/README.md) |

## 📖 관련 자료

- [리소스 프로비저닝](provisioning.md)
- [Awesome AZD 갤러리](https://azure.github.io/awesome-azd/)
- [공식 azd 템플릿 문서](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->