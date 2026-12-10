# Retail 멀티 에이전트 인프라 스캐폴드

**고급 아키텍처 예시 — 작동하는 멀티 에이전트 애플리케이션이 아닙니다.**

[과정 홈](../../README.md) ·
[5장](../../docs/chapter-05-multi-agent/README.md) ·
[아키텍처 청사진](../retail-scenario.md)

## 배포되는 항목

이 디렉터리에는 ARM 템플릿, 매개 변수 및 Bash 배포 스크립트가 포함되어 있습니다.
포함되어 **있지 않으며 `azure.yaml` 소매 애플리케이션 소스 코드도**.

| 리소스 | 프로비저닝 후 실제 상태 |
|---|---|
| 기본 Azure OpenAI 계정 | `gpt-4.1-chat` 을 사용하는 배포 `gpt-4.1` 버전 `2025-04-14`, `GlobalStandard` |
| 보조 OpenAI 계정 (선택 사항) | `gpt-4.1-mini-inventory`, 모델 `gpt-4.1-mini` 버전 `2025-04-14`, `GlobalStandard` |
| 임베딩 계정 (선택 사항) | `text-embedding-ada-002` 버전 `2`, `Standard`; 인덱싱 파이프라인 없음 |
| 평가기 OpenAI 계정 | `gpt-4.1-grader`, 모델 `gpt-4.1` 버전 `2025-04-14`, `GlobalStandard`; 평가기 없음 |
| AI Search | 빈 서비스. 인덱스와 문서 없음 |
| Storage | 비어 있음 `documents` 및 `uploads` Blob 컨테이너 |
| Cosmos DB | 서버리스 계정, `chathistory` 데이터베이스, `conversations` 다음 기준으로 분할된 컨테이너 `/userId`, 항목 TTL 30일 |
| Container Apps | 라우터와 프런트엔드 모두 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 포트 80에서 실행 |
| Key Vault (선택 사항) | 비어 있는 RBAC 사용 설정 자격 증명 모음; **비밀 또는 역할 할당 없음** |
| Application Insights / Log Analytics (선택 사항) | 리소스 및 환경 로그 수집; 사용자 지정 앱 계측, 경고 또는 대시보드 없음 |
| Document Intelligence | S0 계정; 문서 처리 워크플로 없음 |

기존 Bing Search v7은 2025년 8월 11일에 서비스가 종료되었으며 **프로비저닝되지 않습니다**.
대체 웹 그라운딩 통합은 구현되어 있지 않습니다.

**포함되지 않음:** 고객/재고 에이전트, 라우터 `/chat` API, 프런트엔드 채팅 UI,
검색 스키마 또는 수집 스크립트, Azure Container Registry, 프라이빗 엔드포인트,
관리 ID, RBAC 할당, 자동 장애 조치, Front Door, 레드팀
스캐너, 평가 CLI, 인증 또는 CI/CD.

ARM 성공 메시지는 리소스 프로비저닝만 확인합니다. 다음을 인증하지는 않습니다.
애플리케이션 기능, 보안, 가용성 또는 프로덕션 준비 상태.

## 필수 조건 및 비용

- Bash (Windows의 Git Bash/WSL) 및
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- 나열된 모든 리소스를 만들 권한이 있는 구독.
- 각 모델의 **버전/및 SKU의 가용성을/선택한 각 지역에서** 확인하고
  구독의 할당량도 확인하세요. 기본값은 예시일 뿐 보장되지 않습니다.
  다음을 참조하세요: [모델 가용성](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 테스트 후 삭제할 수 있는 전용 리소스 그룹을 선택하세요.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

기본 위치: 기본 `eastus2`, 보조 `westus2`, 임베딩 `francecentral`;
값이 제공되지 않으면 평가기는 기본 지역을 사용합니다. `graderLocation` 이 제공된 경우
`--no-multi-region` 보조 및 임베딩 계정은 건너뛰지만
평가기 계정은 건너뛰지 않습니다.

Search는 비어 있어도 프로비저닝된 동안 요금이 부과됩니다. Container Apps 최소 복제본 수,
스토리지 중복성, Cosmos DB 요청/저장소, 모델 토큰, Document Intelligence
호출 및 로그 수집/저장소에는 요금이 추가될 수 있습니다. 다음은 **고정되거나 검증된
월간 총액이 아닙니다**. 정확한 SKU 비용은 다음에서 추정하고
[Azure 가격 계산기](https://azure.microsoft.com/pricing/calculator/) 에서
배포 전에 예산을 설정하세요.

### 배포 모드

이 설정은 리소스 크기를 나타내며, **프로덕션 또는 SLA 인증이 아닙니다**:

| 모드 | 채팅 / mini / 임베딩 / 평가기 용량 단위 | 라우터 복제본 | 프런트엔드 복제본 | Search 계층 | Storage |
|---|---|---|---|---|---|
| 최소 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | 기본, 복제본 1개 | Standard_LRS |
| 표준 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | 표준, 복제본 1개 | Standard_ZRS |
| 프리미엄 | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 복제본 2개 | Standard_GRS |

모델 용량 단위는 모델/SKU별로 다르므로 보편적인 TPM
보장으로 합산하지 마세요. 프리미엄은 Container Apps에 영역 중복성을 사용 설정하지 않습니다. 이를 위해서는
추가 네트워킹 설계가 필요합니다. Basic Search는 서비스 제한에 따라 벡터 검색을 지원합니다.
벡터와 본질적으로 호환되지 않는 것은 아닙니다.

## 🚀 빠른 배포

먼저 `azuredeploy.json` 및 `azuredeploy.parameters.json` 을 검토하세요. 다음 명령은
아래에 나와 있으며 **요금이 부과되는 Azure 리소스를 생성합니다**; 오프라인 검사가 아닙니다.

저장소 루트에서 실행하세요:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

스크립트는 자체 디렉터리를 기준으로 경로를 사용하고 로그인 상태와/도구/인수를 확인하며,
리소스 그룹이 없으면 생성하고, 배포를 검증한 후 프로비저닝하고
비밀이 아닌 출력을 표시합니다. 다음은 필요하지 않으며 수행되지 않습니다: `jq`, 데이터 채우기, 비밀 검색 또는
배포 후 애플리케이션 설정.

스크립트의 기본 명령줄 값은
매개 변수 파일의 해당 값을 재정의합니다. 보조/3차
지역과 같은 설정은 매개 변수 파일을 수정하세요. 임의의 매개 변수 재정의가 필요한 경우 직접 CLI 배포를 사용하세요:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

프로비저닝에는 15~45분 이상 걸릴 수 있으며 지역 할당량 또는
모델 수명 주기 제한으로 인해 실패할 수 있습니다. 무작정 다시 시도하지 말고 먼저 실패한 작업을 확인하세요.

## 구성 옵션

| 매개 변수 | 템플릿의 기본값 | 의미 |
|---|---|---|
| `projectName` | 필수 (`retail` 매개 변수 파일에서) | 소문자 3~10자/숫자 |
| `location` | 리소스 그룹 위치 | 기본 지역 (`eastus2` 매개 변수 파일에서) |
| `secondaryLocation` | `westus2` | Mini 모델 계정 지역 |
| `tertiaryLocation` | `francecentral` | 임베딩 계정 지역 |
| `graderLocation` | 기본 지역 | 독립 평가기 계정 지역 |
| `environmentName` | `dev` | `dev`, `staging`, 또는 `prod`; 이름만 지정하며 보안 강화 설정이 아닙니다 |
| `deploymentMode` | `standard` | SKU/용량 선택 |
| `enableMultiRegion` | `true` | 보조 및 임베딩 계정 추가 |
| `enableMonitoring` | `true` | Insights 추가/작업 영역 및 환경 로그 수집 |
| `enableSecurity` | `true` | 비어 있는 RBAC 사용 설정 자격 증명 모음만 생성 |

혼동을 유발하는 `openAiApiVersion` 매개 변수는 제거되었습니다. 데이터 평면 API 버전은
ARM 리소스 버전이나 모델 버전을 제어하지 않습니다. 모델 이름/버전 쌍은
에 있으며 `variables.modelDeployments`배포 SKU와 함께 확인하세요.

## 프로비저닝 확인

스크립트 출력에 표시된 배포 이름을 사용하거나 `az deployment group list`.
위의 직접 배포를 사용하는 경우:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

예상 상태: 배포 상태 `Succeeded`. 실패한 경우 작업 오류
세부 정보를 확인하세요. 리소스 목록 출력만으로는 프로비저닝 상태를 신뢰성 있게 확인할 수 없습니다.

자리 표시자 <strong>루트를</strong>, 존재하지 않는 에이전트 엔드포인트가 아닌 다음 항목을 테스트하세요:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

예상 결과: HTTP 200 hello-world 페이지, **채팅 응답이 아님**. HTTP 오류는
성공적인 확인으로 간주되지 않습니다.

기본 모델의 실제 추론을 테스트하려면 (요금이 부과됩니다):

```bash
OPENAI_ENDPOINT=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.openAiEndpointPrimary.value -o tsv)
OPENAI_NAME=$(az cognitiveservices account list -g "$RG" \
  --query "[?kind=='OpenAI' && contains(name, '-openai-primary-')].name | [0]" -o tsv)
OPENAI_KEY=$(az cognitiveservices account keys list -g "$RG" -n "$OPENAI_NAME" \
  --query key1 -o tsv)
curl --fail-with-body \
  "${OPENAI_ENDPOINT%/}/openai/deployments/gpt-4.1-chat/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" -H "api-key: $OPENAI_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello"}],"max_tokens":20}'
unset OPENAI_KEY
```

예상 결과: 다음 항목이 포함된 JSON `choices` 및 `usage`. 배포 이름은
`gpt-4.1-chat`이며 기본 모델 이름이 아닙니다 `gpt-4.1`.

## 🔧 배포 후: 다음 단계

이는 완성된 실습이 아니라 **개발 백로그이며,**, 미완성 상태입니다:

1. 인증된 고객 에이전트와/재고 에이전트 및 라우터 계약을 구현합니다.
2. 프런트엔드를 구현하고 해당 구성을 검증합니다.
3. 차원 프로필이/와 일치하는 검색 인덱스를 만들고 채웁니다.
   임베딩 모델을 사용하고 문서 오류와 업데이트를 처리합니다.
4. 레지스트리를 만들고 이미지 가져오기 ID/권한을 구성합니다.
5. 실제 이미지를 빌드하고 푸시합니다. 테스트 전에 해당 이미지에 맞게 Container App 수신 포트와 프로브를 변경하세요.
   여기서 포트 80은 자리 표시자용입니다.
6. 비밀 또는 관리 ID와 범위가 제한된 데이터 평면 역할을 구성합니다. 다음을
   참조하지 마세요: 이 템플릿은 애플리케이션 비밀을 만들지 않으므로 가상의 비밀 이름은 존재하지 않습니다.
7. 애플리케이션 계측을 구성하고 경고를 설정하며 장애/복구를 테스트하고
   대표적인 정답 데이터와 사람의 검토를 통해 결과를 평가합니다.

설계 경계는 [아키텍처 청사진](../retail-scenario.md) 을 참조하세요.

## 문제 해결 및 보안 경계

- **모델을 사용할 수 없음:** 모델/버전/SKU, 지역 및 구독 할당량을 확인하세요.
  스크립트는 모델 카탈로그를 사전 점검하지 않습니다.
- **모니터링 사용 안 함:** 환경 로그 대상은 `none`이며,
  잘못된 빈 Log Analytics 구성이 아닙니다.
- **자리 표시자만 있음:** `/chat`, 에이전트 평가 및 파일 수집은 구현되어 있지 않습니다.
- **네트워크/ID:** 공용 엔드포인트와 로컬 인증이 사용 설정되어 있습니다.
  Key Vault에서 RBAC를 사용 설정하는 것만으로는 역할 할당이나 ID가 생성되지 않습니다.
- **프로덕션 환경에서는:** 인증, 범위가 제한된 ID, 비밀 관리,
  적절한 경우 프라이빗 네트워킹, 가용성 설계 및 운영 테스트를 추가하세요.
  여러 지역의 모델 계정만으로는 장애 조치가 제공되지 않습니다.

## 정리

여기에는 AZD 프로젝트가 없으므로 `azd down` 은 정리 명령이 아닙니다.
그룹에 학습용 리소스만 포함되어 있는지 확인한 후:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

삭제 완료 후 예상 결과: `false`. Key Vault 및 Cognitive Services
삭제 후 보존된 리소스는 이름을 계속 점유할 수 있습니다. 제거하려면 적절한 권한이 필요합니다.
Cost Management에서 지연되어 반영되는 사용 요금을 확인하세요.

[문제 보고](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->