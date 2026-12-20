# azd용 Dev Containers 및 GitHub Codespaces

**챕터 탐색:**
- **📚 강의 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 1 - 기초 및 빠른 시작
- **⬅️ 이전 챕터**: [자체 앱 가져오기](bring-your-own-app.md)
- **🚀 다음 챕터**: [챕터 2: AI 우선 개발](../chapter-02-ai-development/README.md)

> 명령 및 구성 검토 대상: `azd 1.37.2` (2026년 11월). 컨테이너 빌드와 Azure 배포는 이 검토의 일부로 실행하지 않았습니다.

## 소개

모든 컴퓨터에 azd, 적절한 언어 런타임, Docker, Azure CLI를 설치하는 일은 번거롭습니다. 그리고 튜토리얼이 "내 컴퓨터에서는 되는데" 다른 사람에게는 실패하는 가장 큰 원인이기도 합니다. **개발 컨테이너는** 전체 도구 체인을 하나의 파일에 설명하여 이 문제를 해결합니다. VS Code나 GitHub Codespaces에서 프로젝트를 여는 사람은 누구나 azd가 이미 설치된 동일한 환경을 사용하게 됩니다. 이 강의에서는 개발 컨테이너를 추가하는 방법을 알아봅니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:
- 개발 컨테이너가 무엇이며 azd에 왜 유용한지 이해하기
- 최소한의 `.devcontainer/devcontainer.json` 프로젝트에 추가하기
- Dev Container 기능을 통해 azd, Azure CLI, Docker 포함하기 <em>기능</em>
- GitHub Codespaces 또는 VS Code에서 프로젝트 열기

## 학습 성과

이 강의를 마치면 다음을 할 수 있습니다:
- azd 프로젝트용 `devcontainer.json` 작성하기
- 수동 설치 없이 azd 및 Azure 도구 추가하기
- 컨테이너 또는 Codespace 내부에서 `azd up` 실행하기

---

## 개발 컨테이너란?

개발 컨테이너는 저장소의 `.devcontainer/devcontainer.json` 파일에 정의된 Docker 기반 개발 환경입니다. 프로젝트를 열면 다음과 같이 됩니다:

- **VS Code** (Dev Containers 확장이 설치되어 있으면) 컨테이너를 빌드하고 연결합니다.
- **GitHub Codespaces** 클라우드에서 동일한 컨테이너를 빌드하고 브라우저 기반 편집기를 제공합니다.

어느 쪽이든 모든 기여자가 동일한 도구를 사용하므로 "azd를 설치했나요?" 같은 문제를 해결할 필요가 없습니다.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 1단계: devcontainer 파일 만들기

프로젝트 루트에 `.devcontainer/devcontainer.json` 를 만듭니다:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

각 항목의 역할:

| 키 | 용도 |
|-----|---------|
| `image` | 컨테이너의 기본 OS |
| `features` | 미리 빌드된 설치 프로그램—여기에는 Azure CLI, **azd**, Docker 및 Node.js가 포함됩니다 |
| `customizations.vscode.extensions` | azd 및 Bicep VS Code 확장을 자동으로 설치합니다 |
| `forwardPorts` | 앱의 포트를 브라우저에 공개합니다 |
| `postCreateCommand` | 컨테이너 빌드 후 한 번 실행됩니다 (여기서는 정상 작동 여부 확인용) |

> 기능 버전 (`azd:0`) 과 설치된 CLI 버전은 서로 다릅니다. CLI 버전을 고정하려면 기능의 `version` 옵션을 `"1.40.2"` 로 설정하고, CLI 버전을 기능 태그로 사용하지 마세요. 이 고정 버전은 2026년 12월 10일에 갱신했으며, 위의 11월 검토 내용은 당시 기록으로 유지됩니다.

강의 저장소에서는 게시된 Python 3.15/Debian Bookworm 개발
이미지와 Node.js 26 LTS를 사용합니다. 애플리케이션 이미지는 별도로 테스트했지만,
이것이 Codespaces 또는 Dev Containers 기능 전체 빌드의 정상 작동을 보증하지는 않습니다.

---

## 2단계: 앱 언어에 맞는 기능 사용하기

앱에서 사용하는 기능으로 `node` 을 바꿉니다:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

로컬에서 이미지를 빌드할 때는 `docker-in-docker` 를 유지하세요. 원격 ACR 빌드를 구성하는 것도 대안이며, 호스트 유형만으로 로컬 Docker가 항상 필요한 것은 아닙니다. (`docker.remoteBuild: true`) 입니다.

---

## 3단계: 열기

**VS Code에서:**
1. 를 설치합니다 **Dev Containers** 확장.
2. 프로젝트 폴더를 엽니다.
3. 메시지가 표시되면 **컨테이너에서 다시 열기** 를 클릭하거나 (를 실행합니다 *Dev Containers: 컨테이너에서 다시 열기*).

**GitHub Codespaces에서:**
1. 저장소를 GitHub에 푸시합니다.
2. 를 클릭합니다 **Code → Codespaces → main에서 codespace 만들기**.
3. 컨테이너가 빌드될 때까지 기다립니다. 그러면 터미널에서 azd를 사용할 수 있습니다.

저장소의 사후 생성 명령이 TLS 핸드셰이크 오류로 인해 Python 패키지를 다운로드하지 못한다면,
먼저 네트워크와 조직의 지침을 확인하세요.
공개 Tsinghua PyPI 미러를 신뢰하고 사용 권한이 있다면,
컨테이너 구성을 변경하지 않고 컨테이너 터미널에서 명령을 한 번 다시 실행할 수 있습니다:
다음과 같이 실행합니다:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

이 명령은 패키지 요청을 해당 타사 미러로 보내며 TLS
검증은 계속 활성화합니다. 필수 사항이 아니라 선택적으로 사용할 수 있는 해결 방법입니다.

---

## 4단계: 컨테이너 내부에서 배포하기

컨테이너에는 azd가 미리 설치되어 있으므로 일반적인 작업 흐름을 그대로 사용할 수 있습니다:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **왜 `--use-device-code`?** 원격 컨테이너나 Codespace에는 리디렉션할 로컬 브라우저가 없으므로 디바이스 코드 로그인이 가장 안정적인 방법입니다. 브라우저 탭에 코드를 붙여 넣어 로그인을 완료합니다.

---

## 흔히 발생하는 문제

| 문제 | 해결 방법 |
|---------|-----|
| `azd up` 이미지를 빌드할 수 없음 | 기능을 `docker-in-docker` 추가하세요 |
| Codespaces에서 브라우저 로그인이 멈춤 | 를 사용하세요 `azd auth login --use-device-code` |
| 팀원마다 도구가 다름 | azd 기능의 `version` 옵션으로 CLI 버전을 고정하고 언어 런타임 버전도 고정하세요 |
| 브라우저에서 앱에 연결할 수 없음 | 포트를 `forwardPorts` |

---

## 요약

- 개발 컨테이너를 사용하면 모든 사람이 동일하게 재현할 수 있는 azd 도구 체인을 사용할 수 있습니다.
- Dev Container 기능을 통해 azd, Azure CLI, Docker를 추가하세요 <em>기능</em>.
- 앱에 맞는 언어 기능을 사용하고 컨테이너 호스트에는 `docker-in-docker` 를 유지하세요.
- Codespaces 내부에서 실행할 때는 디바이스 코드 로그인을 사용하세요.

---

## 🔗 탐색

| 방향 | 리소스 |
|-----------|----------|
| **이전 챕터** | [자체 앱 가져오기](bring-your-own-app.md) |
| **챕터 홈** | [챕터 1: 기초 및 빠른 시작](README.md) |
| **다음 챕터** | [챕터 2: AI 우선 개발](../chapter-02-ai-development/README.md) |

## 📖 관련 리소스

- [설치 및 설정](installation.md)
- [명령어 요약](../../resources/cheat-sheet.md)
- [공식 Dev Containers 사양](https://containers.dev/)
- [azd Dev Container 기능](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->