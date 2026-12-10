# 자주 묻는 질문 (FAQ)

**장별 도움말**
- **📚 강좌 홈**: [AZD For Beginners](../README.md)
- **🚆 설치 문제**: [1장: 설치 및 설정](../docs/chapter-01-foundation/installation.md)
- **🤖 AI 관련 질문**: [2장: AI 우선 개발](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 문제 해결**: [7장: 문제 해결 및 디버깅](../docs/chapter-07-troubleshooting/common-issues.md)

## 소개

이 종합 FAQ는 Azure Developer CLI (azd) 와 Azure 배포에 관해 가장 자주 묻는 질문에 답합니다. 일반적인 문제의 빠른 해결책을 찾고, 모범 사례를 이해하며, azd 개념과 워크플로에 관한 궁금증을 해소하세요.

## 학습 목표

이 FAQ를 살펴보면 다음을 수행할 수 있습니다.
- 일반적인 Azure Developer CLI 질문과 문제에 대한 답을 빠르게 찾기
- 실용적인 질의응답 형식으로 주요 개념과 용어 이해하기
- 자주 발생하는 문제와 오류 상황에 대한 해결책 찾기
- 최적화에 관해 자주 묻는 질문을 통해 모범 사례 배우기
- 전문가 수준의 질문을 통해 고급 기능과 역량 알아보기
- 비용, 보안 및 배포 전략 지침을 효율적으로 참조하기

## 학습 성과

이 FAQ를 정기적으로 참조하면 다음을 수행할 수 있습니다.
- 제공된 해결책을 사용하여 일반적인 Azure Developer CLI 문제를 독립적으로 해결하기
- 배포 전략과 구성에 관해 정보에 입각한 결정 내리기
- azd와 다른 Azure 도구 및 서비스 간의 관계 이해하기
- 커뮤니티 경험과 전문가 권장 사항에 기반한 모범 사례 적용하기
- 인증, 배포 및 구성 문제를 효과적으로 해결하기
- FAQ의 정보와 권장 사항을 활용하여 비용과 성능 최적화하기

## 목차

- [시작하기](#getting-started)
- [인증 및 액세스](#authentication--access)
- [템플릿 및 프로젝트](#templates--projects)
- [배포 및 인프라](#deployment--infrastructure)
- [구성 및 환경](#configuration--environments)
- [문제 해결](#troubleshooting)
- [비용 및 청구](#cost--billing)
- [모범 사례](#best-practices)
- [고급 주제](#advanced-topics)

---

## 시작하기

### 질문: Azure Developer CLI (azd)?
<strong>답변</strong>: Azure Developer CLI (azd) 는 로컬 개발 환경에서 Azure로 애플리케이션을 신속하게 이전할 수 있도록 지원하는 개발자 중심 명령줄 도구입니다. 템플릿을 통해 모범 사례를 제공하고 전체 배포 수명 주기를 지원합니다.

### 질문: azd는 Azure CLI와 어떻게 다른가요?
<strong>답변</strong>: 
- **Azure CLI**: Azure 리소스를 관리하는 범용 도구
- **azd**: 애플리케이션 배포 워크플로를 위한 개발자 중심 도구
- azd에는 자체 인증 및 배포 워크플로가 있으며, Azure CLI는 별도로 상호 보완적인 도구입니다.
- azd에는 템플릿, 환경 관리 및 배포 자동화가 포함됩니다.

### 질문: azd를 사용하려면 Azure CLI를 설치해야 하나요?
<strong>답변</strong>: 핵심 AZD 워크플로에는 필요하지 않습니다. 인증에는 `azd auth login`를 사용하세요. 템플릿 훅이나 실습에서 명시적으로 `az` 명령을 실행하는 경우 Azure CLI를 별도로 설치하세요.

### 질문: azd는 어떤 프로그래밍 언어를 지원하나요?
<strong>답변</strong>: azd는 언어에 구애받지 않습니다. 다음과 함께 사용할 수 있습니다.
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- 정적 웹사이트
- 컨테이너화된 애플리케이션

### 질문: 기존 프로젝트에서 azd를 사용할 수 있나요?
<strong>답변</strong>: 네! 다음 중 하나를 수행할 수 있습니다.
1. 기존 프로젝트에 azd 구성을 추가하려면 `azd init` 을 사용합니다.
2. 기존 프로젝트를 azd 템플릿 구조에 맞게 조정합니다.
3. 기존 아키텍처를 기반으로 사용자 지정 템플릿을 만듭니다.

### 질문: Foundry 확장의 정식 출시로 무엇이 바뀌었나요?
<strong>답변</strong>: 2026년 11월 5일에 `microsoft.foundry` 번들이 버전 1.0에 도달하고 정식 출시되었습니다. AZD 1.37.0 이상에서는 `azd ext install microsoft.foundry` 을 사용하여 에이전트, 연결, inspector, 프로젝트, 루틴, 스킬 및 도구 상자용 핵심 확장 7개를 설치합니다. 이는 새로운 명령 네임스페이스가 아니며 각 구성 요소의 버전은 독립적으로 관리됩니다. 평가, 데이터 세트, 미세 조정 및 사용자 지정 모델은 별도로 설치해야 합니다. 번들이 정식 출시되었다고 해서 선택적 미리 보기 기능도 정식 출시되는 것은 아닙니다.

다음 [호스팅 에이전트 연습](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 에서는 Python 3.13 이상과 최신 uv를 사용합니다. `azd ai agent run` 는 Agent Inspector를 로컬에서 열지만, 모델 호출은 여전히 Azure를 사용하므로 요금이 발생합니다. 코드 모드의 `azd deploy` 는 로컬 컨테이너 빌드 없이 원격 빌드를 위해 소스를 업로드합니다.

### 질문: `azd down` 는 기존 Foundry 프로젝트에서 호스팅 에이전트를 제거하나요?
<strong>답변</strong>: 호스팅 에이전트 빠른 시작에서 설명하는 기존 프로젝트 재사용 경로에서는 제거하지 않습니다. 프로젝트, 호스팅 에이전트 및 기타 리소스가 그대로 남습니다. 공유 리소스를 삭제하지 않도록 주의하면서 불필요한 리소스를 별도로 제거하세요. 환경에서 새 Foundry 프로젝트를 만든 경우 `azd down` 는 해당 리소스 그룹과 그 안의 모든 항목을 삭제합니다. 확인하기 전에 다음 [정리 지침](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) 과 삭제 확인 메시지를 검토하세요.

---

## 인증 및 액세스

### 질문: azd를 사용하여 Azure에 인증하려면 어떻게 하나요?
<strong>답변</strong>: 다음을 사용하세요. `azd auth login` Azure 인증을 위한 브라우저 창이 열립니다. CI/CD 시나리오에서는 서비스 주체 또는 관리 ID를 사용하세요.

### 질문: 여러 Azure 구독에서 azd를 사용할 수 있나요?
<strong>답변</strong>: 네. 다음을 사용하여 `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` 각 환경에서 사용할 구독을 지정하세요.

### 질문: azd로 배포하려면 어떤 권한이 필요한가요?
<strong>답변</strong>: 일반적으로 다음이 필요합니다.
- **Contributor** 리소스 그룹 또는 구독에 대한 역할
- **User Access Administrator** 역할 할당이 필요한 리소스를 배포하는 경우 필요한 역할
- 구체적인 권한은 템플릿과 배포할 리소스에 따라 다릅니다.

### 질문: CI/CD 파이프라인에서 azd를 사용할 수 있나요?
<strong>답변</strong>: 물론입니다! azd는 CI/CD 통합을 위해 설계되었습니다. 인증에는 서비스 주체를 사용하고 구성에는 환경 변수를 설정하세요.

### 질문: GitHub Actions에서 인증을 처리하려면 어떻게 하나요?
<strong>답변</strong>: 워크로드 ID 페더레이션 (OIDC)을 사용하는 것이 좋습니다. 구성에는 `azd pipeline config`을 사용하세요. 생성된 워크플로는 AZD를 설치하고 페더레이션 ID로 AZD를 직접 인증합니다. `azure/login` 단계만으로는 AZD 로그인이 설정되지 않습니다. 기존 작업 내의 로그인 단계는 다음과 같습니다.
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

로그인 후 사용할 AZD 환경, 구독 및 위치를 구성한 상태에서 프로비저닝하거나 배포하세요. ID의 페더레이션 자격 증명은 워크플로의 리포지토리/ref 또는 GitHub 환경을 신뢰해야 하며, 해당 Azure 역할은 요청된 작업을 허용해야 합니다.

---

## 템플릿 및 프로젝트

### 질문: azd 템플릿은 어디에서 찾을 수 있나요?
<strong>답변</strong>: 
- 공식 및 커뮤니티 템플릿: [Awesome AZD](https://azure.github.io/awesome-azd/)
- 커뮤니티 템플릿: GitHub에서 "azd-template" 검색
- 사용 가능한 템플릿을 살펴보려면 `azd template list` 을 사용하세요.

### 질문: 사용자 지정 템플릿을 만들려면 어떻게 하나요?
<strong>답변</strong>: 
1. 기존 템플릿 구조로 시작합니다.
2. 다음을 수정합니다. `azure.yaml`, 인프라 파일 및 애플리케이션 코드
3. 다음을 사용하여 철저히 테스트합니다. `azd up`
4. 적절한 태그를 지정하여 GitHub에 게시합니다.

### 질문: 템플릿 없이 azd를 사용할 수 있나요?
<strong>답변</strong>: 네. 필요한 구성 파일을 만들려면 기존 프로젝트에서 `azd init` 을 사용하세요. 다음을 수동으로 구성해야 합니다. `azure.yaml` 및 인프라 파일.

### 질문: 공식 템플릿과 커뮤니티 템플릿의 차이점은 무엇인가요?
<strong>답변</strong>: 
- **공식 템플릿**: Microsoft에서 유지 관리하며, 정기적으로 업데이트되고 포괄적인 문서가 제공됩니다.
- **커뮤니티 템플릿**: 개발자가 만들며, 특수한 사용 사례를 다룰 수 있고 품질과 유지 관리 수준이 다양합니다.

### 질문: 프로젝트의 템플릿을 업데이트하려면 어떻게 하나요?
<strong>답변</strong>: 템플릿은 자동으로 업데이트되지 않습니다. 다음을 수행할 수 있습니다.
1. 원본 템플릿의 변경 사항을 수동으로 비교하고 병합합니다.
2. 업데이트된 템플릿을 사용하여 다음으로 `azd init` 새로 시작합니다.
3. 업데이트된 템플릿에서 특정 개선 사항을 선별하여 적용합니다.

---

## 배포 및 인프라

### 질문: azd로 어떤 Azure 서비스를 배포할 수 있나요?
<strong>답변</strong>: azd는 Bicep/ARM 템플릿을 통해 다음을 비롯한 모든 Azure 서비스를 배포할 수 있습니다.
- App Services, Container Apps, Functions
- 데이터베이스 (SQL, PostgreSQL, Cosmos DB)
- Storage, Key Vault, Application Insights
- 네트워킹, 보안 및 모니터링 리소스

### 질문: 여러 지역에 배포할 수 있나요?
<strong>답변</strong>: 네. Bicep 템플릿에서 여러 지역을 구성하고 각 환경에 맞게 위치 매개 변수를 설정하세요.

### 질문: 데이터베이스 스키마 마이그레이션은 어떻게 처리하나요?
<strong>답변</strong>: 다음 파일의 배포 훅을 사용하세요. `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### 질문: 애플리케이션 없이 인프라만 배포할 수 있나요?
<strong>답변</strong>: 네. 다음을 사용하여 `azd provision` 템플릿에 정의된 인프라 구성 요소만 배포하세요.

### 질문: 기존 Azure 리소스에 배포하려면 어떻게 하나요?
<strong>답변</strong>: 템플릿이 지원하는 경우 가능합니다. Bicep의 다음 선언으로 `existing` 또는 템플릿에 문서화된 기존 리소스 매개 변수를 사용하여 기존 리소스를 참조하고, 애플리케이션 서비스를 의도한 대상에 매핑하세요. 이렇게 해도 소유권이 가져와지거나 누락된 권한이 자동으로 생성되지는 않습니다. 배포하기 전에 템플릿을 검토하세요.

### 질문: Bicep 대신 Terraform을 사용할 수 있나요?
<strong>답변</strong>: 네. AZD는 Bicep뿐 아니라 Terraform도 지원합니다. Terraform 기반 템플릿을 선택하거나 다음을 구성하세요. `infra.provider: terraform` 위치: `azure.yaml`. 적절한 Terraform 파일과 상태/백엔드 구성도 필요합니다. 다음을 참조하세요. [Terraform 워크플로](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## 구성 및 환경

### 질문: 서로 다른 환경을 어떻게 관리하나요 (개발, 스테이징, 프로덕션)?
<strong>답변</strong>: 다음으로 별도의 환경을 만들고 `azd env new <environment-name>` 각 환경에 서로 다른 설정을 구성하세요.
```bash
azd env new development
azd env new staging  
azd env new production
```

### 질문: 환경 구성은 어디에 저장되나요?
<strong>답변</strong>: 프로젝트 디렉터리의 다음 `.azure` 폴더에 저장됩니다. 각 환경에는 구성 파일이 들어 있는 자체 폴더가 있습니다.

### 질문: 환경별 구성을 설정하려면 어떻게 하나요?
<strong>답변</strong>: 다음을 사용하여 `azd env set` 환경 변수를 구성하세요.
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### 질문: 팀원 간에 환경 구성을 공유할 수 있나요?
<strong>답변</strong>: 다음 `.azure` 폴더에는 중요한 정보가 포함되어 있으므로 버전 관리에 커밋해서는 안 됩니다. 대신 다음을 수행하세요.
1. 필요한 환경 변수를 문서화합니다.
2. 배포 스크립트를 사용하여 환경을 설정합니다.
3. 중요한 구성에는 Azure Key Vault를 사용합니다.

### 질문: 템플릿 기본값을 재정의하려면 어떻게 하나요?
<strong>답변</strong>: 템플릿 매개 변수에 대응하는 환경 변수를 설정하세요.
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

템플릿에서 사용하는 변수만 배포에 영향을 미칩니다. `SKU_NAME` 위 항목은 사용자 지정 입력 예시이며 보편적인 AZD 설정이 아닙니다.

---

## 문제 해결

### 질문: `azd up` 이 실패하는 이유는 무엇인가요?
<strong>답변</strong>: 일반적인 원인은 다음과 같습니다.
1. **인증 문제**: 다음을 실행하세요. `azd auth login`
2. **권한 부족**: Azure 역할 할당을 확인하세요.
3. **리소스 이름 충돌**: 충돌하는 리소스와 템플릿의 이름 지정 입력을 검토하고, 격리가 필요한 경우 다음으로 `azd env new` 별도의 환경을 만드세요.
4. **할당량/용량 문제**: 지역별 가용성을 확인하세요.
5. **템플릿 오류**: Bicep 템플릿을 검증하세요.

### 질문: 배포 실패를 디버깅하려면 어떻게 하나요?
<strong>답변</strong>: 
1. 자세한 출력을 보려면 `azd deploy --debug` 을 사용하세요.
2. Azure 포털의 배포 기록을 확인하세요.
3. Azure 포털에서 Activity Log를 검토하세요.
4. 현재 환경 상태를 표시하려면 `azd show` 을 사용하세요.

### 질문: 환경 변수가 작동하지 않는 이유는 무엇인가요?
<strong>답변</strong>: 다음을 확인하세요.
1. 변수 이름이 템플릿 매개 변수와 정확히 일치하는지
2. 값에 공백이 있는 경우 따옴표로 올바르게 묶여 있는지
3. 환경이 선택되었는지: `azd env select <environment>`
4. 변수가 올바른 환경에 설정되어 있는지

### 질문: 실패한 배포를 정리하려면 어떻게 하나요?
<strong>답변</strong>: 
```bash
azd down
```
먼저 선택한 환경과 삭제 확인 내용을 검토하세요. 이 작업은 프로비저닝된 Azure 리소스를 삭제하며 로컬의 `.azure` 환경 구성은 삭제하지 않습니다. `--purge` 는 지원되는 일시 삭제 리소스의 영구 삭제도 요청하며, 보존 정책/제거 보호에 의해 차단될 수 있습니다. 이는 일상적인 복구 단계가 아닙니다.

### 질문: 배포 후 애플리케이션에 액세스할 수 없는 이유는 무엇인가요?
<strong>답변</strong>: 다음을 확인하세요.
1. 배포가 성공적으로 완료되었는지
2. 애플리케이션이 실행 중인지 (Azure 포털에서 로그 확인)
3. 네트워크 보안 그룹이 트래픽을 허용하는지
4. DNS/사용자 지정 도메인이 올바르게 구성되었는지

---

## 비용 및 청구

### 질문: azd 배포 비용은 얼마나 드나요?
<strong>답변</strong>: 비용은 다음에 따라 달라집니다.
- 배포된 Azure 서비스
- 서비스 계층/선택한 SKU
- 지역별 가격 차이
- 사용 패턴

예상 비용을 확인하려면 [Azure 요금 계산기](https://azure.microsoft.com/pricing/calculator/) 를 사용하세요.

### 질문: azd 배포 비용을 관리하려면 어떻게 하나요?
<strong>답변</strong>: 
1. 개발 환경에는 낮은 계층의 SKU를 사용하세요.
2. Azure 예산과 경고를 설정하세요.
3. 리소스가 필요하지 않을 때는 `azd down` 을 사용하여 제거하세요.
4. 적절한 지역을 선택하세요. (비용은 위치에 따라 다릅니다.)
5. Azure Cost Management 도구를 사용하세요.

### 질문: azd 템플릿에 무료 티어 옵션이 있나요?
<strong>답변</strong>: 일부 서비스에는 자격 요건, 호스팅 계획, 지역 및 구독 제한에 따라 무료 SKU 또는 월별 제공량이 있습니다. 그렇다고 템플릿 전체가 무료인 것은 아닙니다. 데이터베이스, 검색, 네트워킹, 레지스트리, 텔레메트리 및 모델 추론에는 각각 별도로 요금이 부과될 수 있습니다. 배포하기 전에 [Azure 무료 서비스 목록](https://azure.microsoft.com/free/)과 모든 리소스의 현재 가격을 확인하세요.

### 질문: 배포하기 전에 비용을 어떻게 추정하나요?
<strong>답변</strong>: 
1. 어떤 리소스가 생성되는지 확인하려면 템플릿의 `main.bicep`을 검토하세요
2. 특정 SKU를 사용하여 Azure 가격 계산기를 이용하세요
3. 실제 비용을 모니터링하려면 먼저 개발 환경에 배포하세요
4. 상세한 비용 분석에는 Azure Cost Management를 사용하세요

---

## 모범 사례

### 질문: azd 프로젝트 구조의 모범 사례는 무엇인가요?
<strong>답변</strong>: 
1. 애플리케이션 코드와 인프라를 분리하세요
2. `azure.yaml`에 의미 있는 서비스 이름을 사용하세요
3. 빌드 스크립트에서 적절한 오류 처리를 구현하세요
4. 환경별 구성을 사용하세요
5. 포괄적인 문서를 포함하세요

### 질문: azd에서 여러 서비스를 어떻게 구성해야 하나요?
<strong>답변</strong>: 권장 구조를 사용하세요:
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### 질문: `.azure` 폴더를 버전 제어에 커밋해야 하나요?
<strong>답변</strong>: **아니요!** `.azure` 폴더에는 민감한 정보가 포함되어 있습니다. `.gitignore`에 추가하세요:
```gitignore
.azure/
```

### 질문: 비밀 및 민감한 구성은 어떻게 처리하나요?
<strong>답변</strong>: 
1. 비밀에는 Azure Key Vault를 사용하세요
2. 애플리케이션 구성에서 Key Vault 비밀을 참조하세요
3. 비밀을 버전 제어에 절대 커밋하지 마세요
4. 서비스 간 인증에는 관리 ID를 사용하세요

### 질문: azd를 사용한 CI/CD의 권장 방식은 무엇인가요?
<strong>답변</strong>: 
1. 각 단계(dev/staging/prod)에 별도의 환경을 사용하세요
2. 배포 전에 자동화된 테스트를 구현하세요
3. 인증에는 서비스 주체를 사용하세요
4. 파이프라인 비밀/변수에 민감한 구성을 저장하세요
5. 프로덕션 배포에 승인 단계를 구현하세요

---

## 고급 주제

### 질문: 사용자 지정 기능으로 azd를 확장할 수 있나요?
<strong>답변</strong>: 예, `azure.yaml`의 배포 후크를 통해 가능합니다:
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### 질문: azd를 기존 DevOps 프로세스와 어떻게 통합하나요?
<strong>답변</strong>: 
1. 기존 파이프라인 스크립트에서 azd 명령을 사용하세요
2. 팀 전체에서 azd 템플릿을 표준화하세요
3. 기존 모니터링 및 경고와 통합하세요
4. 파이프라인 통합에 azd의 JSON 출력을 사용하세요

### 질문: Azure DevOps에서 azd를 사용할 수 있나요?
<strong>답변</strong>: 예, azd는 모든 CI/CD 시스템에서 작동합니다. azd 명령을 사용하는 Azure DevOps 파이프라인을 만드세요.

### 질문: azd에 기여하거나 커뮤니티 템플릿을 만들려면 어떻게 하나요?
<strong>답변</strong>: 
1. **azd 도구**: [Azure/azure-dev](https://github.com/Azure/azure-dev)에 기여하세요
2. <strong>템플릿</strong>: [Awesome AZD 갤러리 기여 지침](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)을 따르세요
3. <strong>문서</strong>: [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs)의 문서에 기여하세요

### 질문: azd의 로드맵은 무엇인가요?
<strong>답변</strong>: 계획된 기능과 개선 사항은 [공식 로드맵](https://github.com/Azure/azure-dev/projects)을 확인하세요.

### 질문: 다른 배포 도구에서 azd로 어떻게 마이그레이션하나요?
<strong>답변</strong>: 
1. 현재 배포 아키텍처를 분석하세요
2. 이에 상응하는 Bicep 템플릿을 만드세요
3. 현재 서비스에 맞게 `azure.yaml`을 구성하세요
4. 개발 환경에서 철저히 테스트하세요
5. 환경을 점진적으로 마이그레이션하세요

---

## 아직 궁금한 점이 있으신가요?

### **먼저 검색해 보세요**
- [공식 문서](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)를 확인하세요
- 비슷한 문제를 찾으려면 [GitHub 이슈](https://github.com/Azure/azure-dev/issues)를 검색하세요

### **도움 받기**
- [GitHub 토론](https://github.com/Azure/azure-dev/discussions) - 커뮤니티 지원
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - 기술 관련 질문
- [Azure Discord](https://discord.gg/azure) - 실시간 커뮤니티 채팅

### **문제 보고**
- [GitHub 이슈](https://github.com/Azure/azure-dev/issues/new) - 버그 보고 및 기능 요청
- 관련 로그, 오류 메시지 및 재현 단계를 포함하세요

### **자세히 알아보기**
- [Azure Developer CLI 문서](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 아키텍처 센터](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*기술 지침 검토일: 2026년 11월 4일. 클라우드 가용성과 가격은 구독 및 지역에 따라 확인해야 합니다.*

---

<strong>탐색</strong>
- **이전 강의**: [용어집](glossary.md)
- **다음 강의**: [학습 가이드](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->