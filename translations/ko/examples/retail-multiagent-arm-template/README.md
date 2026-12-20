# 소매 멀티 에이전트 인프라 스캐폴드

**고급 아키텍처 예시 — 작동하는 멀티 에이전트 애플리케이션이 아닙니다.**

[과정 홈](../../README.md) ·
[5장](../../docs/chapter-05-multi-agent/README.md) ·
[아키텍처 청사진](../retail-scenario.md)

## 이 배포에서 생성되는 항목

이 디렉터리에는 ARM 템플릿, 매개 변수 및 Bash 배포 스크립트가 포함되어 있습니다.
다음은 포함되어 있지 않습니다: **작동하는 `azure.yaml` 또는 소매 애플리케이션 소스**.

| 리소스 | 프로비저닝 후 실제 상태 |
|---|---|
| 기본 Azure OpenAI 계정 | `chat` 을 사용하는 배포 `gpt-6.1-sol` 버전 `2026-09-29`, `GlobalStandard` |
| 보조 OpenAI 계정 (선택 사항) | `inventory` 배포, 모델 `gpt-5.4-mini` 버전 `2026-03-17`, `GlobalStandard` |
| 임베딩 계정 (선택 사항) | `embedding` 배포, `text-embedding-3-small` 버전 `1`, `GlobalStandard`; 인덱싱 파이프라인은 없음 |
| 평가자 OpenAI 계정 | `grader` 배포, 모델 `gpt-6.1-sol` 버전 `2026-09-29`, `GlobalStandard`; 평가기는 없음 |
| AI Search | 비어 있는 서비스이며 인덱스와 문서가 없습니다 |
| Storage | 비어 있음 `documents` 및 `uploads` Blob 컨테이너 |
| Cosmos DB | 서버리스 계정, `chathistory` 데이터베이스, `conversations` 다음으로 파티션된 컨테이너: `/userId`, 항목 TTL 30일 |
| Container Apps | 라우터와 프런트엔드 모두 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 포트 80에서 실행 |
| Key Vault (선택 사항) | 비어 있고 RBAC가 사용 설정된 자격 증명 모음; **비밀 또는 역할 할당 없음** |
| Application Insights / Log Analytics (선택 사항) | 리소스 및 환경 로그 수집; 사용자 지정 앱 계측, 경고 또는 대시보드 없음 |
| Document Intelligence | S0 계정; 문서 처리 워크플로 없음 |

기존 Bing Search v7은 2025년 8월 11일에 서비스가 종료되었으며 **프로비저닝되지 않습니다**.
대체 웹 기반 정보 검색 통합은 구현되지 않았습니다.

**포함되지 않음:** 고객/재고 에이전트, 라우터 `/chat` API, 프런트엔드 채팅 UI,
검색 스키마 또는 수집 스크립트, Azure Container Registry, 프라이빗 엔드포인트,
관리 ID, RBAC 할당, 자동 장애 조치, Front Door, 레드팀
스캐너, 평가 CLI, 인증 또는 CI/CD.

ARM 성공 메시지는 리소스 프로비저닝만 확인합니다. 이는 다음을 인증하지 않습니다:
애플리케이션 기능, 보안, 가용성 또는 프로덕션 준비 상태.

## 필수 구성 요소 및 비용

- Bash (Windows의 Git Bash/WSL) 및
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, 다음으로 사용할 수 있으며 `python3`, 읽기 전용 모델 수명 주기/SKU/할당량
  사전 확인에 사용됩니다. Python 표준 라이브러리만 사용합니다.
- 나열된 모든 리소스를 만들 수 있는 권한이 있는 구독.
- 다음의 가용성을 확인하세요: **각 모델/버전/각 선택 지역의 SKU** 및
  구독의 할당량. 기본값은 예시일 뿐 보장되지 않습니다.
  참조: [모델 가용성](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 테스트 후 삭제할 수 있는 전용 리소스 그룹을 선택하세요.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

기본 위치: 기본 `eastus2`, 보조 `westus3`, 임베딩 `francecentral`;
평가자 기본값은 다음이 제공되지 않는 한 기본 지역입니다: `graderLocation` 가 제공됩니다.
`--no-multi-region` 보조 및 임베딩 계정은 건너뛰지만
평가자 계정은 건너뛰지 않습니다.

Search는 비어 있어도 프로비저닝되어 있는 동안 요금이 청구됩니다. Container 최소 복제본 수,
Storage 중복성, Cosmos DB 요청/스토리지, 모델 토큰, Document Intelligence
호출 및 로그 수집/스토리지는 요금이 추가될 수 있습니다. 다음은 없습니다: **고정되었거나 검증된
월별 총액**. 정확한 SKU를 다음에서 예상하세요:
[Azure 가격 계산기](https://azure.microsoft.com/pricing/calculator/) 그리고
배포 전에 예산을 설정하세요.

### 배포 모드

이 설정은 리소스 크기이며, **프로덕션 또는 SLA 인증이 아닙니다**:

| 모드 | 채팅 / mini / 임베딩 / 평가자 용량 단위 | 라우터 복제본 | 프런트엔드 복제본 | Search 계층 | Storage |
|---|---|---|---|---|---|
| 최소 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | 기본, 복제본 1개 | Standard_LRS |
| 표준 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | 표준, 복제본 1개 | Standard_ZRS |
| 프리미엄 | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 복제본 2개 | Standard_GRS |

모델 용량 단위는 모델/SKU에 따라 다르므로 이를 보편적인 TPM
보장으로 합산하지 마세요. 프리미엄을 선택해도 Container Apps에서 영역 중복성이 사용 설정되지는 않습니다. 이를 위해서는
추가 네트워킹 설계가 필요합니다. Basic Search는 서비스 제한에 따라 벡터 검색을 지원하며,
벡터와 본질적으로 호환되지 않는 것은 아닙니다.

`GlobalStandard` 처리는 계정의 지역에 국한되지 않습니다. 다음과 같은 경우:
데이터 상주 요구 사항이 있다면 지원되는 지역/데이터 영역 SKU를 선택하고
사용하기 전에 배포와 이에 해당하는 사전 확인을 모두 업데이트하세요.

## 🚀 빠른 배포

다음을 먼저 검토하세요: `azuredeploy.json` 및 `azuredeploy.parameters.json` 먼저 검토하세요. 아래 명령은
다음과 같이 **요금이 청구되는 Azure 리소스를 생성합니다**; 오프라인 검사는 아닙니다.

리포지토리 루트에서 실행:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

스크립트는 자체 디렉터리를 기준으로 경로를 사용하고 로그인 상태와/도구/인수를 확인하며,
해당 지역에서 일반 공급으로 나열되지 않은 모델을 거부하고/SKU를 확인하며,
사용 가능한 할당량과 비교해 전체 모델 용량을 확인하고, 리소스 그룹이
없으면 생성하고, 배포를 검증하고, 프로비저닝한 다음
비밀이 아닌 출력 결과를 표시합니다. 다음은 필요하거나 수행되지 않습니다: `jq`데이터 채우기, 비밀 검색 또는
배포 후 애플리케이션 설정.

다음을 사용하여 `--subscription "$SUBSCRIPTION_ID"` 공유 Azure CLI 기본값을 변경하지 않고 구독을 지정하세요. 읽기 전용 모델 확인을 실행하려면
다음을 실행하세요:
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
오프라인 회귀 테스트는 다음으로 실행하세요:
`python3 -m unittest discover -s . -p "test_*.py"`.

스크립트의 기본 명령줄 값은 매개 변수 파일의 해당 값을 재정의합니다.
보조 등의 설정은 매개 변수 파일을 편집하세요:/3차
지역; 임의의 매개 변수 재정의가 필요하면 CLI를 직접 사용해 배포하세요:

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

프로비저닝에는 15~45분 이상이 걸릴 수 있으며, 지역 할당량 또는
모델 수명 주기 제한으로 실패할 수 있습니다. 무작정 재시도하지 말고 먼저 실패한 작업을 확인하세요.

## 구성 옵션

| 매개 변수 | 템플릿 기본값 | 의미 |
|---|---|---|
| `projectName` | 필수 (`retail` 매개 변수 파일에서) | 소문자 3~10자/숫자 |
| `location` | 리소스 그룹 위치 | 기본 지역 (`eastus2` 매개 변수 파일에서) |
| `secondaryLocation` | `westus3` | mini 모델 계정 지역 |
| `tertiaryLocation` | `francecentral` | 임베딩 계정 지역 |
| `graderLocation` | 기본 지역 | 독립 평가자 계정 지역 |
| `environmentName` | `dev` | `dev`, `staging`, 또는 `prod`; 이름만 지정하며 보안 강화 설정은 아님 |
| `deploymentMode` | `standard` | SKU/용량 선택 |
| `enableMultiRegion` | `true` | 보조 및 임베딩 계정 추가 |
| `enableMonitoring` | `true` | Insights 추가/작업 영역 및 환경 로그 수집 |
| `enableSecurity` | `true` | 비어 있고 RBAC가 사용 설정된 자격 증명 모음만 생성 |

오해의 소지가 있는 `openAiApiVersion` 매개 변수가 제거되었습니다. 데이터 평면 API 버전은
ARM 리소스 버전이나 모델 버전을 제어하지 않습니다. 모델 이름/버전 쌍은
다음에 있습니다: `variables.modelDeployments`; 배포 SKU와 함께 확인하세요.

## 프로비저닝 확인

스크립트 출력에서 배포 이름을 사용하거나 `az deployment group list`.
위에서 직접 배포한 경우:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

예상 결과: 배포 상태는 `Succeeded`입니다. 실패한 경우 작업 오류
세부 정보를 확인하세요. 리소스 목록 출력만으로는 프로비저닝 상태를 신뢰성 있게 확인할 수 없습니다.

자리 표시자 <strong>루트</strong>, 존재하지 않는 에이전트 엔드포인트가 아닌 다음을 테스트하세요:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

예상 결과: HTTP 200 hello-world 페이지이며, **채팅 응답이 아닙니다**. HTTP 오류는
성공적인 확인으로 간주되지 않습니다.

네 가지 모델 배포를 모두 테스트하려면 **합성 입력만 사용하여** (요금이 청구되는),
비밀번호 없는 스모크 검사기를 사용하세요. 로그인된 ID에는 새 계정 또는
다음과 같은 추론 **Cognitive Services OpenAI User**, 역할이 계정 또는
전용 그룹에 할당되어야 합니다. 관리 평면 권한만으로는 모델 추론 권한이 부여되지 않습니다.
템플릿은 해당 역할을 대신 할당하지 않습니다.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

다음을 수행한 후 이 샘플 디렉터리에서 실행하세요: **다중 지역** 배포. 다음
단일 지역 빠른 시작은 의도적으로 재고 및 임베딩을 건너뛰므로
네 가지 배포 확인을 통과할 수 없습니다. 다음을 설정하세요: `SUBSCRIPTION_ID` 및 `RG` 안전하게 설정하세요;
값이나 배포 출력을 커밋하지 마세요.

예상 결과: 완료된 채팅/재고/평가자 확인에서 양수의 토큰 사용량과
유한하고 0이 아닌 1,536차원 임베딩 벡터 두 개가 반환됩니다. 재고 확인은
가상의 제품을 사용해 SKU를 검증합니다. 검사기는 수명이 짧은 Entra
토큰을 메모리에만 사용하고 API 키를 검색하지 않으며 리디렉션을 거부하고
엔드포인트, 리소스 식별자, 모델 텍스트 또는 임베딩 값을 출력하지 않습니다.

응답 요청은 다음을 설정합니다: `store: false`; 이는 Azure에 적용되는
서비스 로깅 또는 남용 모니터링 정책을 비활성화하지 않습니다. Azure는 합성 테스트
요청을 수신하며, `GlobalStandard` 처리가 계정 지역 밖에서 수행될 수 있습니다.
추론 토큰도 출력 제한에 포함됩니다. 응답이 완료되지 않으면
검사 실패이며 HTTP만 확인한 성공 테스트가 아닙니다. 이는 배포 스모크 테스트이지,
구현된 에이전트, 재고 통합, 검색 파이프라인 또는
지역 간 장애 조치의 증거가 아닙니다.

## 🔧 배포 후: 다음 단계

이는 **개발 백로그이며**, 완성된 실습이 아닙니다:

1. 인증된 고객/재고 에이전트와 라우터 계약을 구현하세요.
2. 프런트엔드를 구현하고 구성을 검증하세요.
3. 차원/프로필이 다음과 일치하는 검색 인덱스를 만들고 데이터를 채우세요:
   임베딩 모델을 사용하고 문서 오류와 업데이트를 처리하세요.
4. 레지스트리를 만들고 이미지 가져오기 ID/권한을 구성하세요.
5. 실제 이미지를 빌드하고 푸시하세요. 테스트 전에 Container App의 수신 포트와 프로브를
   해당 이미지에 맞게 변경하세요. 여기의 포트 80은 자리 표시자용입니다.
6. 비밀 또는 관리 ID와 범위가 지정된 데이터 평면 역할을 구성하세요. 다음은
   가상의 비밀 이름을 참조하지 마세요. 이 템플릿은 애플리케이션 비밀을 생성하지 않습니다.
7. 애플리케이션을 계측하고, 경고를 구성하고, 장애/복구를 테스트하고,
   대표적인 정답 데이터와 사람의 검토를 통해 결과를 평가하세요.

설계 경계는 다음을 참조하세요: [아키텍처 청사진](../retail-scenario.md) 를 참조하세요.

## 문제 해결 및 보안 경계

- **모델을 사용할 수 없음:** 모델/버전/SKU와 지역을 함께 업데이트하세요. 스크립트는
  수명 주기, SKU 또는 할당량을 확인할 수 없으면 리소스를 만들기 전에 중단합니다.
  직접 `az deployment` 명령은 스크립트의 모델 사전 확인을 건너뜁니다.
- **Search 지역 용량:** `InsufficientResourcesAvailable` 문제가 발생할 수 있으며
  ARM 검증이 성공한 뒤에도 발생할 수 있습니다. 실패한 배포 작업을 확인하세요. 모델
  할당량 확인으로는 Search 용량이 예약되지 않습니다. 승인된 지원 지역을 사용하거나
  용량이 변경된 후에만 재시도하고, 부분적으로 생성된 테스트 리소스는 제거하세요.
- **모니터링 사용 안 함:** 환경 로그 대상은 `none`이며,
  잘못된 빈 Log Analytics 구성이라는 뜻은 아닙니다.
- **자리 표시자만 있음:** `/chat`에이전트 평가와 파일 수집은 구현되어 있지 않습니다.
- **네트워크/ID:** 공개 엔드포인트와 로컬 인증이 사용 설정되어 있습니다.
  Key Vault에서 RBAC를 사용 설정하는 것만으로는 역할 할당이나 ID가 생성되지 않습니다.
- **프로덕션:** 인증, 범위가 지정된 ID, 비밀 관리,
  필요에 따른 프라이빗 네트워킹, 가용성 설계 및 운영 테스트를 추가하세요.
  다중 지역 모델 계정만으로는 장애 조치가 제공되지 않습니다.

## 정리

여기에는 AZD 프로젝트가 없습니다. `azd down` 는 정리 명령이 아닙니다.
그룹에 학습용 리소스만 포함되어 있는지 확인한 후:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

삭제가 완료된 후 예상 결과: `false`입니다. Key Vault 및 Cognitive Services
삭제 유예된 리소스는 이름을 계속 점유할 수 있으며, 영구 삭제에는 적절한 권한이 필요합니다.
Cost Management에서 지연 반영되는 사용 요금을 확인하세요.

[문제 보고](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->