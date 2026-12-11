# Azure OpenAI 채팅 — 로컬 CLI 및 AZD 인프라

**난이도:** 중급 · **소요 시간:** 설정 포함 35~60분

이 샘플은 **Azure OpenAI 리소스와 Key Vault를**, 프로비저닝한 다음
대화형 Python 채팅 CLI를 **로컬 컴퓨터에서 실행합니다**. 웹 애플리케이션을 호스팅하지 않습니다
또는 Container App을 프로비저닝하지 않습니다. 기본 모델은 `gpt-4.1`, 버전 `2025-04-14`,이며
`GlobalStandard` 배포 용량은 20입니다. 프로비저닝 전에 현재 가용성과 할당량을 확인하세요.
프로비저닝할 지역을 선택하기 전에 확인하세요. 모델 수명 주기 날짜는 변경될 수 있습니다.

## 학습 목표

- Bicep 및 azd를 사용해 모델 인프라를 프로비저닝합니다.
- 배포 출력에 API 키를 포함하지 않고 Key Vault에서 가져옵니다.
- Chat Completions 요청을 보내고 대화 기록을 유지합니다.
- 토큰 수와 비용 추정의 한계를 이해합니다.

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

이 샘플에는 관리 ID 런타임 통합, 다중 지역 장애 조치, 사용자 지정
속도 제한기, 스트리밍 모드 또는 호스팅 컴퓨팅이 없습니다. OpenAI SDK는
재시도 가능한 실패에 대해 최대 두 번 재시도하며, CLI는 계속되는 오류를 보고합니다.

## 필수 조건

- 최신 안정 버전의 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (검토 시점에 공개된 릴리스: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 권장) 및 가상 환경.
- Cognitive Services 및 Key Vault
  리소스를 만들고, 모델을 배포하고, Key Vault의 비밀을 읽을 권한이 있는 Azure 구독
- 지역별 가용성 및 `GlobalStandard` 할당량은 `gpt-4.1`에 따라 다릅니다. 액세스 요건
  은 구독 및 기능에 따라 달라지며, 승인에 걸리는 시간은 보장되지 않습니다.

```bash
azd version
az version
python --version
azd auth login
az login
```

이 인증 세션은 서로 별개입니다. 아래 명령을 실행하기 전에 두
도구에서 동일한 구독을 선택하세요.

## 빠른 시작 (Bash)

리포지토리 루트에서 실행합니다:

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

지원되는 지역을 선택합니다. 프로비저닝하면 리소스 그룹, OpenAI 계정,
모델 배포, Key Vault 및 `openai-endpoint`/`openai-api-key` 비밀이 생성됩니다.
배포할 서비스가 <strong>없습니다</strong> 에서 `azure.yaml`.

비밀이 아닌 출력을 불러오고 비밀을 현재 셸로 가져옵니다:

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

PowerShell에서는 다음을 사용해 활성화하고 `.\.venv\Scripts\Activate.ps1` 환경
변수를 다음을 사용해 설정합니다. `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(모델도 마찬가지로 설정합니다)다음을 사용해 API 키를 가져옵니다
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
먼저 `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` 설정하세요.

API 키를 출력하거나 커밋하거나 이슈 보고서에 붙여 넣지 마세요. CLI는 프로세스
환경 변수를 읽지만 <strong>가져오지는</strong> Key Vault 비밀을 가져오거나 파일을 불러오지 않습니다. `.env` 파일을 불러옵니다.
`config.py` 시작할 때 엔드포인트, 토큰 한도 및 온도를 검증합니다.

예상 출력 (콘텐츠와 사용량은 달라집니다):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

명령: `stats` 총계를 표시하고, `clear` 대화 기록을 지우며,
`quit`/`exit` 세션을 `--stream`, `--show-tokens`, `tokens`,
또는 `cost` 명령으로 종료합니다.

## 배포 확인

위에서 셸 변수를 불러온 후:

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

성공: API가 HTTP 200을 반환하고 `choices[0].message.content` 를 포함하며 `usage`;
Key Vault에 `openai-api-key` 가 표시되고 `openai-endpoint`가 표시됩니다. ARM 배포가 성공한 것만으로는
추론이 검증되지 않습니다.

## 파일 및 구성

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

프로비저닝된 모델의/버전 또는/용량을 변경하려면 기본값을 편집하고
`infra/main.bicep` 실행합니다 `azd provision`. 설정하면 `AZURE_OPENAI_MODEL` 셸에서
기존 배포 이름을 선택할 뿐이며, **새 모델을 배포하는 것은 아닙니다**; 새 모델이 배포되지는 않습니다.

| 런타임 변수 | 기본값 / 출처 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | 필수; azd의 비밀이 아닌 출력값 |
| `AZURE_OPENAI_API_KEY` | 필수; Key Vault에서 가져오기 |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`; Azure 배포 이름 |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (유효 범위 1~4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (범위 0~2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 USD; 캐시되지 않은 입력에 대한 예시 요금 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 USD; 출력에 대한 예시 요금 |

## 비용 및 보안상의 한계

비용 표시는 <strong>추정치이지</strong>, Azure 청구 금액이 아닙니다. API 토큰
사용량에 설정된 요금을 곱하며, 캐시된 입력 할인,
지역별/SKU 차이, 세금, 가격 변경 또는 실패한/재시도 호출은 고려하지 않습니다.
다른 모델이나 SKU를 사용할 때는 **두 요금을 모두** 재정의하고 최신
[Azure OpenAI 가격을 확인하세요](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

예를 들어, 요청 100건마다 캐시되지 않은 입력 토큰 500개와 출력 토큰 200개를 사용하고
기본 요금을 적용하면 비용은 `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault 작업 및/저장소에는 별도 요금이 부과됩니다. 고정된 월 $50/요금은
이 로컬 CLI에 부과되지 않으며 템플릿에는 호스팅 컴퓨팅이 없습니다.

Key Vault는 배포 주체에 액세스 정책을 사용합니다. RBAC 또는
관리 ID 애플리케이션 예제는 아닙니다. 교육 목적으로 공용 엔드포인트와 API 키 인증을
사용합니다. 프로덕션에 적용하기 전에 권한을 제한하고 적절한 ID 및/네트워크
제어 기능을 추가하세요.

## 실습 과제

### 1. 컨텍스트를 확인하고 초기화하기

**시작:** CLI가 실행 중인 상태에서 **목표::** 대화 기록을 관찰합니다.
“cedar라는 단어를 기억해”라고 말한 다음 “내가 기억해 달라고 한 단어가 뭐였지?”라고 물어봅니다.
실행 `stats`; 성공적인 대화 두 번은 교환된 메시지 두 개로 계산되어야 합니다.
실행 `clear` 및 `stats`; 교환된 메시지 수는 0이어야 합니다 (토큰 합계는 그대로 유지됩니다).
모델의 정확한 표현은 결정적이지 않습니다.

### 2. 응답 한도 변경하기

**시작:** 동일한 셸을 유지한 채 CLI를 종료합니다.
실행 `export AZURE_OPENAI_MAX_TOKENS=100`, 다시 시작하고 `python src/chat.py`, 다음을 요청합니다:
azd에 대해 짧게 설명해 달라고 합니다. 배너에 100이 표시되는지 확인합니다.
다음으로 복원합니다 `unset AZURE_OPENAI_MAX_TOKENS`. 응답 한도를 줄여도 이미 전송된
대화 기록 토큰은 줄어들지 않습니다.

### 일반적인 문제

- **환경 변수 누락:** 프로비저닝은 셸 변수를 내보내지 않습니다.
  내보내기 단계를 반복하세요. 새 터미널에서는 변수를 다시 설정해야 합니다.
- **Key Vault 읽기 403 오류:** Azure CLI 구독을 확인하고/로그인 상태와 주체가
  Key Vault 액세스 정책에 포함되어 있는지 확인하세요. 정책 변경 사항이 적용되기까지 시간이 걸릴 수 있습니다.
- **추론 404 오류:** 배포 이름, 엔드포인트 및 배포 상태를 확인하세요.
- **추론 429 오류:** 속도 제한이 초기화될 때까지 기다리고 지역 모델 할당량을 확인하세요.
  CLI는 실패한 대화를 기록에서 제거하므로 재시도해도 대화가 중복되지 않습니다.
- **컨텍스트 길이:** 이 샘플은 긴 대화를 자르지 않습니다. 다음을 사용하세요: `clear`.
- **모델을 사용할 수 없음/또는 사용 중단됨:** 현재 모델 가용성을 확인하고
  모델/버전과/SKU를 함께 업데이트하세요. API 버전과 모델 버전은 서로 다른 설정입니다.

## 정리 및 다음 단계

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault의 소프트 삭제 보존 기간은 7일이며, 영구 삭제에는 별도의 권한이 필요합니다.
커밋된 테스트 스위트가 없습니다. 존재하지 않는 `pytest tests/` 명령을 실행하지 마세요.
코드를 확장하기 전에 모의 API 테스트를 추가하세요.

[컨테이너 예제](../../../../examples/container-app) · [리테일 아키텍처 청사진](../retail-scenario.md) ·
[강의 홈](../../README.md) · [문제 신고](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->