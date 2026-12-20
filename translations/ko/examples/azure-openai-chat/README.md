# 비밀번호 없는 Azure OpenAI 채팅

이 중급 샘플은 **전용 Microsoft Foundry 계정, 프로젝트,
및 모델 배포를 만들고**, 그런 다음
Microsoft Entra 로그인과 OpenAI **v1 Responses API를 사용합니다**. API 키, 암호,
Key Vault 비밀 또는 호스팅된 채팅 애플리케이션은 필요하지 않습니다.

기본값은 `gpt-6.1-sol`, 버전 `2026-09-29`, `GlobalStandard`, 용량 10입니다.
Azure 모델 카탈로그에 따르면 이 버전은 `GenerallyAvailable` East US 2에서
2026년 12월 10일 기준으로 제공되었습니다. 가용성과 할당량은 구독에 따라 다릅니다. 확인하세요
현재 카탈로그와 [모델 수명 주기 지침을](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
배포하기 전에 확인하고, 더 이상 사용되지 않거나 폐기된 버전은 선택하지 마세요.

## 배우게 될 내용

- azd로 격리된 Foundry 프로젝트와 모델 프로비저닝/Bicep.
- 로그인한 ID에 `Cognitive Services OpenAI User` 액세스 권한을 부여합니다.
- 애플리케이션에 자격 증명을 저장하지 않고 자동 토큰 새로 고침을 사용합니다.
- 대화 기록을 로컬에 보관하고 비용을 임의로 만들어내지 않고 사용량을 해석합니다.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## 필수 조건

현재 안정 버전의 [azd를 사용하세요](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(확인된 릴리스: **1.40.2**), Azure CLI 및 Python **3.11+**. 작업을 수행하는 계정에는
Foundry 리소스, 모델 배포 및 역할 할당을 만들 수 있는 권한이 있어야 합니다. 추론은 로그인한 ID를 사용하며 리소스 관리
권한만으로는 충분하지 않습니다.
각 도구에서 사용할 구독을 선택하세요. 토큰이나 계정

```bash
azd auth login
az login
azd version
az version
```

세부 정보를 소스 코드, 스크린샷, 이슈 보고서 또는 PR 설명에 복사하지 마세요.
각 도구에서 사용할 구독을 선택하세요. 토큰이나 계정

## 프로비저닝 및 실행

저장소 루트에서 샘플 환경을 초기화합니다:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

수락하기 전에 리소스 및 역할 할당 변경 사항을 검토하세요. 다음에는
애플리케이션 서비스가 없으며 `azure.yaml`; `azd provision` 인프라를 생성합니다.
프로젝트 이름은 `chat-learning` 새로 만든 계정 내에서 사용됩니다.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

예상 결과: 모델 이름과 토큰 한도가 표시된 다음 `You:`가 표시됩니다. 간단한
인사말을 요청하세요. 성공적인 응답에는 텍스트와 0이 아닌 토큰 수가 포함됩니다.
SDK는 `DefaultAzureCredential` 를 사용하며 토큰을 자동으로 새로 고칩니다.
계정에서 로컬 키 인증은 비활성화되어 있습니다.

명령: `stats`, `clear`및 `quit`/`exit`. `clear` 대화 기록을 삭제합니다
하지만 세션 사용량 합계는 유지합니다. 요청은 다음을 설정합니다 `store=False`; 애플리케이션은
기록을 메모리에만 보관합니다. 이것이 서비스 측
로깅이나 보존이 전혀 없음을 보장하지는 않습니다. 서비스의 데이터 처리 정책을 확인하세요.

## 구성 및 비용

| 런타임 변수 | 의미 |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | API 경로를 제외한 필수 HTTPS 리소스 엔드포인트 |
| `AZURE_OPENAI_MODEL` | 배포 이름; 기본값 `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | 추론을 포함한 출력 한도; 기본값 4096, 범위 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 선택 사항인 입력 토큰 1,000개당 USD 요금 |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 선택 사항인 출력 토큰 1,000개당 USD 요금 |

설정할 요금은 **둘 다** 설정하거나 둘 다 설정하지 마세요. 요금을 지정하지 않으면 CLI는 `not configured`,
오해를 부르는 0달러 추정치를 표시하지 않습니다. 요금은 배포
이름으로 추론하지 않습니다. 구성된 추정치에는 캐시된 입력 할인, SKU/지역
차이, 재시도 또는 세금이 반영되지 않습니다. 확인하세요 [현재 가격](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

다른 최신 모델을 선택하려면 `openAIModelName`, `openAIModelVersion`,
및 `openAICapacity` 을 변경하고 `infra/main.bicep`, 카탈로그의 수명 주기를 확인한 다음/SKU/할당량을 확인하고
다시 프로비저닝하세요. 런타임 모델 변수는 기존 배포만 선택합니다.
이 샘플은 모든
추론 모델에서 지원되지는 않는 temperature를 의도적으로 생략합니다. 대신 `max_output_tokens` 레거시 `max_tokens`.

## 검증 및 문제 해결

```bash
python -m unittest discover -s tests -p "test_*.py"
```

이 테스트는 모의 회귀 테스트이며 클라우드 추론을 입증하지 않습니다. 실제 추론은
프로비저닝한 뒤 CLI를 실행하여 확인하세요. 문맥을 테스트하려면 기억해 달라고 요청한 다음
`cedar`당신이 입력한 단어가 무엇인지 물어보세요. 정확한 모델 답변은 달라질 수 있습니다.

- **403:** 로그인한 테넌트와 `Cognitive Services OpenAI User` 역할을 확인하세요;
  새 역할 할당이 적용되기까지 몇 분 정도 걸릴 수 있습니다.
- **404:** 엔드포인트, 배포 이름, 모델 상태 및 선택한 환경을 확인하세요.
- **429:** 대기한 다음 지역 할당량을 확인하세요. 실패한 대화 차례는 로컬 기록에 추가되지 않습니다.
- **응답 불완전:** 출력 토큰 한도를 높이거나 콘텐츠 필터를 확인하세요.
- **긴 대화:** 를 사용하세요 `clear`; 이 샘플은 문맥을 줄이지 않습니다.

학습을 위해 공용 엔드포인트가 활성화되어 있습니다. 호스팅 서비스를 구축하기 전에 애플리케이션 인증, 네트워크
제어, 평가, 모니터링 및 영속성을 추가하세요.
이 프로젝트는 에이전트, 자동 장애 조치 또는 프로덕션 수준의 보안 강화를 배포하지 않습니다.

## 정리

이 샘플 디렉터리에서 확인을 진행하기 전에 정확한 리소스를 검토하세요:

```bash
azd down
```

**마이그레이션:** 이전 개정판에서는 API 키 기반 OpenAI 계정과 Key
Vault를 만들었습니다. 이번 개정판에서는 별도의 비밀번호 없는 계정/프로젝트 토폴로지를 생성합니다.
다음과 같이 **새 환경을**, 사용한 다음, 기존 환경을 별도로 검토하고 제거하세요;
증분 재배포로는 이전 Key Vault/비밀이 자동으로 삭제되지 않습니다.

[v1 API 및 인증](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [예제 색인](../README.md) · [강의 홈](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->