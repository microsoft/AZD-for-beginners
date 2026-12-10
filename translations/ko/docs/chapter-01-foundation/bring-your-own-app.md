# 내 앱 가져오기 - 기존 프로젝트에 azd 추가하기

**챕터 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 1 - 기초 및 빠른 시작
- **⬅️ 이전**: [첫 번째 프로젝트](first-project.md)
- **➡️ 다음**: [Dev Containers 및 Codespaces](dev-containers.md)

> 명령 및 구성 검토 기준: `azd 1.37.2` (2026년 11월). 생성된 파일은 감지된 애플리케이션에 따라 달라집니다. 이 검토에서는 Azure 배포를 실행하지 않았습니다.

## 소개

[첫 번째 프로젝트](first-project.md)에서는 템플릿에서 시작해 앱을 배포했습니다. 하지만 대부분의 경우에는 이미 컴퓨터의 폴더에 앱이 <em>있습니다</em>—Node.js API, Python Flask 서비스, .NET 웹 앱 등이죠. 이 강의에서는 기존 코드에 azd를 추가하여 템플릿 없이 `azd up`로 배포하는 방법을 설명합니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.
- azd 프로젝트를 시작하는 세 가지 방법 이해하기
- 기존 코드베이스에서 `azd init` 실행하기
- `azure.yaml`와 `infra/` 폴더가 앱에서 하는 역할 이해하기
- azd가 인프라를 생성하도록 할지 직접 작성할지 판단하기
- `azd up`로 기존 앱을 Azure에 배포하기

## 학습 성과

이 강의를 마치면 다음을 할 수 있습니다.
- 이미 보유한 프로젝트에서 azd 초기화하기
- 기본 `azure.yaml` 파일을 읽고 수정하기
- `azd infra generate`로 시작용 인프라 생성하기
- 앱에 적합한 Azure 호스트 선택하기
- 직접 만든 애플리케이션을 배포하고 정리하기

---

## azd 프로젝트를 시작하는 세 가지 방법

| 시작 지점 | 명령 | 사용 시기 |
|----------------|---------|-------------|
| **템플릿에서 시작** | `azd init --template <name> .` (빈 디렉터리에서) | 학습하거나 검증된 샘플을 바탕으로 새 앱을 시작할 때 |
| **기존 코드에서 시작** | `azd init` (프로젝트 폴더에서) | 이미 앱이 있고 배포하려는 경우 |
| **Git 리포지토리에서 시작** | `azd init --from-code` (복제한 리포지토리에서) | 기존 리포지토리에 azd를 도입할 때 |

첫 번째 방법은 이미 연습했습니다. 이 강의에서는 두 번째 방법, 즉 실제 환경에서 가장 흔한 시나리오를 다룹니다.

---

## 1단계: 프로젝트에서 `azd init` 실행하기

**기존 프로젝트 폴더 안에서** 터미널을 열고 다음을 실행합니다.

```bash
cd my-existing-app
azd init
```

azd에서 초기화 방법을 묻습니다. 다음을 선택합니다.

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

<strong>"현재 디렉터리의 코드 사용"</strong>을 선택합니다. 그러면 azd가 폴더를 검색하고 언어와 프레임워크를 감지한 뒤 호스트를 제안합니다.

### azd가 감지하는 항목

azd는 `package.json`, `requirements.txt`, `pom.xml`, `*.csproj` 또는 `Dockerfile` 같은 애플리케이션 신호를 찾습니다. 코드에서 시작하는 흐름은 지원되는 모든 배포 대상을 선택할 수 있는 일반적인 호스트 선택 마법사가 아닙니다.

| 앱 | 감지 가능성이 높은 호스트 |
|----------|----------------------|
| 지원되는 Node.js / Python / .NET 웹 앱 | 일반적으로 Azure Container Apps입니다. 생성된 정의를 확인하세요 |
| 컨테이너화된 앱(`Dockerfile`) | Azure Container Apps |
| Function 앱 또는 Static Web Apps 프로젝트 | 코드에서 시작하는 흐름이 레이아웃을 지원하지 않으면 일치하는 템플릿을 사용하거나 `azure.yaml` 및 인프라를 직접 작성하세요 |

감지된 서비스를 확인하면 azd가 필요한 파일을 스캐폴딩합니다.

---

## 2단계: azd에서 만든 항목 이해하기

초기화 후 `azure.yaml`를 확인합니다. 생성된 인프라 흐름은 `azd infra generate`를 실행할 때까지 인프라를 암시적인 상태로 유지할 수 있습니다. `infra/`가 이미 있다고 가정하지 마세요.

```
my-existing-app/
├── azure.yaml          # ← NEW: tells azd what to deploy and where
├── infra/              # Materialized with azd infra generate when using implicit infrastructure
│   ├── main.bicep
│   └── main.parameters.json
├── src/ (your code)    # unchanged
└── ...                 # your existing files, untouched
```

### `azure.yaml` — 프로젝트 정의

이것은 azd 프로젝트의 핵심입니다. 다음 <strong>예시 App Service 정의</strong>에는 이에 맞는 App Service 인프라가 필요합니다. 인프라를 변경하지 않은 채 생성된 Container Apps 호스트를 바꾸라는 의미는 아닙니다.

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

`services` 블록이 핵심입니다. 각 항목은 코드 폴더를 Azure 호스트에 연결합니다. 앱에 프런트엔드와 API가 모두 있다면 서비스가 두 개 생깁니다.

### `infra/` — 코드로 관리하는 Azure 리소스

`infra/` 폴더에는 앱에 필요한 Azure 리소스(App Service, 데이터베이스 등)를 정의하는 Bicep 파일이 들어 있습니다. 직접 작성할 필요는 없습니다. azd가 작동하는 시작점을 생성합니다. 나중에 리소스를 추가하거나 보안을 강화하기 위해 직접 수정할 *수도 있습니다*([챕터 4](../chapter-04-infrastructure/README.md)에서 다룹니다).

> **팁:** 배포 전에 생성된 인프라를 확인하거나 사용자 지정하고 싶으신가요? `azd infra generate`를 실행하면 됩니다(또는 `azd infra synth` 사용). 그러면 IaC가 디스크에 기록되어 검토하고 버전 관리할 수 있습니다.

---

## 3단계: 필수 구성 설정하기

앱에 설정이나 비밀(연결 문자열, API 키 등)이 필요한 경우 코드에 하드코딩하지 마세요. 환경 값을 사용하세요.

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

이 설정은 로컬 값만 저장합니다. 앱에 적용하려면 인프라 매개변수, 지원되는 서비스 설정 또는 후크에서 명시적으로 사용해야 합니다. 임의의 변수를 설정하는 것만으로는 배포된 런타임이 구성되지 않습니다.

실제 비밀은 Key Vault에 저장하고 인프라에서 참조하세요. [챕터 3: 구성 및 인증](../chapter-03-configuration/authsecurity.md)을 참조하세요.

---

## 4단계: 배포하기

이제 이미 알고 있는 동일한 워크플로를 사용합니다.

```bash
# Authenticate (required for azd)
azd auth login

# Preview the resources that will be created
azd provision --preview

# Provision infrastructure and deploy your code
azd up
```

완료되면 azd가 앱의 URL을 출력합니다. 다른 azd 앱과 마찬가지로 확인하세요.

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## 처음 사용할 때 흔히 발생하는 문제

| 증상 | 가능한 원인 | 해결 방법 |
|---------|--------------|-----|
| azd가 앱을 감지하지 못함 | 매니페스트 누락(예: `package.json`) | 매니페스트를 추가하거나 `azd init` 중에 호스트를 직접 선택하세요 |
| `azd up` 중 빌드 실패 | 앱에 빌드 단계가 필요함 | 앱의 패키지 스크립트 또는 서비스 `prepackage` 후크를 구성하세요. 배포 출력에는 `dist`를 사용하고 `buildCommand`/`outputPath`는 사용하지 마세요 |
| 앱이 시작되지만 오류 반환 | 구성/비밀 누락 | 런타임 앱 설정 또는 Key Vault 참조에 값을 연결하세요. `azd env set`만으로는 충분하지 않습니다 |
| 잘못된 호스트 선택 | 자동 감지가 요구 사항과 일치하지 않음 | `host:`와 해당 인프라를 모두 변경하거나 일치하는 템플릿을 선택하세요 |

자세한 내용은 [챕터 7: 문제 해결](../chapter-07-troubleshooting/README.md)을 참조하세요.

---

## 정리

```bash
azd down --force --purge
```

---

## 요약

- `azd init` → <strong>"현재 디렉터리의 코드 사용"</strong>을 선택하면 이미 보유한 앱에 azd가 추가됩니다.
- `azure.yaml`은 코드 폴더를 Azure 호스트에 연결하고, `infra/`는 리소스를 Bicep으로 정의합니다.
- `azd infra generate`을 사용하면 생성된 인프라를 검토하거나 사용자 지정할 수 있습니다.
- 초기화가 끝나면 기존 앱도 템플릿 기반 앱과 똑같은 `azd up` / `azd down` 워크플로를 사용합니다.

---

## 🔗 탐색

| 방향 | 강의 |
|-----------|--------|
| <strong>이전</strong> | [첫 번째 프로젝트](first-project.md) |
| <strong>다음</strong> | [Dev Containers 및 Codespaces](dev-containers.md) |

## 📖 관련 자료

- [AZD 기초](azd-basics.md)
- [챕터 4: 코드형 인프라](../chapter-04-infrastructure/README.md)
- [구성 및 인증](../chapter-03-configuration/authsecurity.md)
- [명령어 요약표](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->