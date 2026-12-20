# App Service에서 Flask와 Azure SQL 사용

**수준:** 중급 · **소요 시간:** 사전 요구 사항 준비 후 30~60분

Azure Developer CLI로 읽기 전용 Flask API 배포 (`azd`)입니다. 이 샘플은
Microsoft Entra 토큰을 SQL 암호 대신 사용합니다. 관리 ID는 애플리케이션에 할당되는 Azure
ID이며, Azure가 해당 ID의 자격 증명을 제공합니다.

이 **동일한 Dockerfile로 로컬과 Linux App Service에서 실행**. 할 수 있습니다. 소스/ZIP
배포와 달리 실제 Microsoft SQL ODBC 시스템 드라이버와
Python 패키지를 모두 설치합니다. 암호, API 키 또는 레지스트리 관리자 자격 증명은
필요하지 않습니다.

## 배울 내용

인프라를 프로비저닝하고, 배포 관리자 권한으로 데이터베이스를 초기화한 다음,
별도의 읽기 전용 ID로 API를 실행합니다.

또한 제품이 없는 경우와 데이터베이스 중단을 구분하고, (404) 제품 없음과 데이터베이스 중단 (준비 상태 엔드포인트에서 503
을 반환하는 경우)를 확인하며, Azure 구독 없이 로컬 테스트를 실행합니다.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

리소스: 전용 리소스 그룹, B1 Linux App Service 계획, 컨테이너 Web App,
Basic Azure Container Registry, 사용자 할당 관리 ID, Entra 전용 SQL
서버, Basic 2GB SQL 데이터베이스, Application Insights 및 Log Analytics.

## 사전 요구 사항

배포하려면 아래 도구를 설치합니다. Docker에서 Linux 컨테이너가 실행 중이어야 합니다.
호스트 Python은 표준 라이브러리 배포 후크만 실행하므로 Flask, pyodbc 또는
로컬에 설치된 ODBC 드라이버가 필요하지 않습니다.

배포와 **동일한 Azure 계정, 테넌트 및 구독** 을 `az` 사용하세요 `azd`.
기본 템플릿은 CI 서비스 주체가 아니라 사용자 배포 계정을 기준으로 합니다.

• **Azure Developer CLI:** 안정 버전 `azd` **1.40.1 이상**, 이며, App Service 컨테이너 배포를 지원해야 합니다.
• **Azure CLI:** SQL Entra 관리자가 될 수 있는 ID로 로그인합니다.
• **Docker:** Linux 컨테이너를 빌드하고 실행합니다. ARM 개발 머신에서도 `amd64` 사용할 수 있습니다.
• **Python:** 후크용 호스트에는 Python 3.10+가 필요하며, 애플리케이션 이미지는 **3.15.3**, 2026-12-10에 검증된 최신 안정 버전을 사용합니다.
• **PowerShell 7:** Windows azd 후크에 필요합니다. POSIX 후크는 `sh` 을 `python3`.
• **Azure 권한:** 리소스 생성 권한과 `Microsoft.Authorization/roleAssignments/write`가 필요합니다. 예를 들어 배포 범위에 Contributor 및 Role Based Access Control Administrator 권한이 필요합니다. 프로비저닝 시 앱에는 ACR 범위의 AcrPull을, 배포자에게는 AcrPush를 할당합니다.
• **네트워킹:** 컴퓨터의 공용 아웃바운드 IPv4 주소를 확인합니다. VPN이나 회사 프록시를 사용하면 SQL에서 확인되는 주소가 달라질 수 있습니다.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python 종속성은 2026-12-10에 확인된 안정 버전으로 고정되어 있습니다:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 및
microsoft-opentelemetry 1.6.0. 이미지는 Debian 13 (Trixie)를 사용하며, 이는
Microsoft ODBC Driver 18에서 지원됩니다. 또한 현재 버전의 `msodbcsql18` 패키지를
Microsoft의 Debian 13 리포지토리에서 설치합니다. 빌드 시 해당 드라이버의 EULA에 동의합니다.
Docker 빌드는 기본적으로 공개 PyPI 인덱스를 사용합니다. `PYTHON_PACKAGE_INDEX` 는
조직에서 신뢰하는 HTTPS 패키지 미러를 지정하는 선택적 빌드 인수입니다.
미러 자격 증명을 빌드 인수에 절대로 넣지 마세요.

## 배포 및 초기화

다음 명령은 리포지토리 루트에서 PowerShell을 사용합니다. 자신의
공용 IPv4 주소는 비공개로 입력하고 계정 정보나 토큰을
Git, 이슈 또는 로그에 붙여 넣지 마세요. `azd` 는 환경 값을 무시되는 `.azure`
디렉터리에 저장합니다.

프로비저닝은 Azure 리소스를 변경하고 문서화된 역할 할당을 생성합니다.
실행하기 전에 템플릿과 비용 영향을 검토하세요.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

메시지가 표시되면 지원되는 지역을 선택합니다. `AZURE_PRINCIPAL_ID`azd에서 제공하는 이 값은
SQL Entra 관리자가 됩니다. SQL 암호 인증은 비활성화됩니다.
프로비저닝을 마치면 컨테이너 이미지 참조가 보류 상태로 남습니다. 사이트는
가 `azd deploy` 이미지를 빌드하고 푸시한 다음 선택한 후에야 애플리케이션을 제공하기 시작합니다.

이 `postprovision` 후크는 다음 작업을 수행합니다:

1. 고유한 태그가 붙은 애플리케이션 이미지의 로컬 복사본을 빌드합니다.
2. 프로비저닝된 구독을 사용해 Azure CLI 세션에서 SQL 범위 액세스 토큰을
   가져옵니다.
3. 토큰을 수명이 짧은 컨테이너의 **표준 입력**, 으로 전달합니다. 명령 인수,
   환경 파일, 이미지 계층 또는 배포 출력으로 전달하지 않습니다.
4. 를 `dbo.products` 생성하고 테이블이 비어 있을 때만 행 5개를 채웁니다.
5. 앱의 관리 ID용 포함 데이터베이스 사용자를 생성하고 다음 권한을 부여합니다:
   **SELECT 권한은 `dbo.products` 에만**. 부여합니다. 명시적 SID 기반 생성 방식은 SQL 서버 ID에 디렉터리 읽기
   권한이 필요하지 않도록 합니다. 관리 ID의 경우, 이 SID는 해당 ID의 `TYPE = E`
   를 인코딩합니다. **클라이언트 ID**, 이며
   개체/보안 주체 ID가 아닙니다. 후크는 `WEB_IDENTITY_CLIENT_ID`를 읽고, 앱은
   을 통해 동일한 ID를 선택합니다. `AZURE_CLIENT_ID`Azure 역할 할당에는 보안 주체 ID가 여전히 올바르지만, 이 SQL SID에는
   사용하면 안 됩니다.
6. 원자적으로 커밋하거나 실패 시 롤백한 다음 컨테이너와 고유 태그 이미지
   를 제거합니다. 트랜잭션 애플리케이션 잠금으로 부트스트랩 실행을 직렬화합니다.
   트랜잭션 소유권은 ODBC (`autocommit=False` 와
   `commit()`/`rollback()`)에 맡기며, 명시적인 SQL `BEGIN TRANSACTION` 을 추가하지 않습니다.
   커밋과 연결 종료가 완료된 뒤에만 성공을 기록합니다.

앱은 시작 시 스키마를 초기화하거나 데이터를 채우지 않으며 DDL/쓰기
권한도 없습니다. Gunicorn은 요청을 처리하기만 합니다. 부트스트랩은 SQL
준비 상태가 될 때까지 잠시 재시도합니다. 실패하면 CLI ID, SQL Entra 관리자 및
방화벽 주소를 확인한 다음 다시 시도합니다:

```powershell
azd hooks run postprovision
azd deploy
```

애플리케이션 ID를 삭제하거나/교체해도 기존 SQL 사용자가 자동으로 다시 연결되지는 않습니다. 기존 사용자를
관리자가 먼저 검토할 수 있도록 부트스트랩이 실패합니다.
이 샘플의 이전 암호 기반 버전에서 마이그레이션할 때는
**새 azd 환경을 사용해야 합니다.**; 기존 서버의 인증 및 사용자를 변환하는 작업은
별도의 관리 마이그레이션입니다.

## 배포된 API 확인

배포 후 아래 엔드포인트를 호출합니다. API에는 브라우저 UI나 쓰기
경로가 없습니다. 테이블이 비어 있어도 유효하며, 데이터베이스를 변경하지 않았다면
제품 5개가 표시됩니다.

`/health` 는 앱이 **실제 products 테이블**, 을 조회하는지 확인합니다. 단순히
연결을 여는지만 확인하는 것은 아닙니다. 따라서 연결 실패뿐 아니라 스키마 누락 및 SELECT
권한 누락도 감지합니다.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

예상 결과: 홈 200, health 200 및 `status: healthy`; 제품 5개; 가격이 1299.99인 Laptop; 존재하지 않는 ID는 404. 데이터베이스 오류가 발생하면 health는 503, query는 500을 반환하며, 연결
계정 정보를 노출하지 않는 일반 오류 메시지를 표시합니다.
일반 오류는 연결/계정 정보를 그대로 표시하지 않습니다.

## Azure 없이 로컬에서 검증

이 명령은 실제 런타임을 빌드하고 표준 라이브러리 단위 테스트를 실행합니다.
테스트는 SQL 연결 및 자격 증명을 모의 처리하며, **Flask 라우팅이나** 응답
직렬화는 모의 처리하지 않습니다. Azure 로그인, SQL 서비스, 암호 또는 원격 분석 대상은
필요하지 않습니다.

아래 HTTP 픽스처는 명시적으로 **SQL을 모의 처리합니다.**: Gunicorn과
HTTP 계약을 검증할 뿐, Azure SQL 인증이나 SQL 구문은 검증하지 않습니다. 테스트 파일은 애플리케이션 이미지에서 제외됩니다.
입니다.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

실제 로컬 HTTP 스모크 테스트를 하려면 고유한 컨테이너 이름과 사용하지 않는 포트를 선택합니다:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

요청을 보내기 전에 Gunicorn이 시작될 때까지 잠시 기다립니다. 오류를 확인하려면
이미지를 일반적으로 실행하고 **SQL 설정을 지정하지 않습니다.**: `/` 는 200을 유지하고, `/health`
는 503을 반환합니다. 가짜 데이터베이스를 활성화하는 런타임 전환 기능은 의도적으로 제공하지 않습니다.

프로비저닝 없이 인프라를 컴파일합니다:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## 실제 SQL을 사용하는 로컬 개발

네이티브 개발에는 설치된 Python 3.15와 Microsoft ODBC Driver 18을 사용합니다.
가 설정되지 않은 경우 앱은 Azure CLI ID를 `AZURE_CLIENT_ID` 사용합니다. Azure는 배포된 컨테이너에서
해당 변수를 할당된 관리 ID로 설정합니다.

프로비저닝된 SQL Entra 관리자로 로그인하거나, 관리자에게 적절한 데이터베이스 권한을 가진 별도의 개발자 사용자를
만들어 달라고 요청합니다. 개발자 방화벽 규칙이 현재 아웃바운드 주소와 일치하는지
확인합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` 는 참조용이며 **자동으로 로드되지 않습니다.**. 앱은
호스트 이름과 별도의/데이터베이스 설정으로부터 암호화된 연결 문자열을 구성하고
연결할 때마다 새 Entra 액세스 토큰을 제공합니다. ODBC 풀링을 비활성화하여
종료된 토큰 인증 연결이 예상치 않게 재사용되지 않도록 합니다.

## 모니터링 및 문제 해결

애플리케이션은 **Microsoft OpenTelemetry Distro**, 를 사용합니다. 이는
새 Python 계측 및 OpenCensus 마이그레이션에 Microsoft Learn이 현재 권장하는 배포판입니다.
Flask보다 먼저 초기화되며 이름이 지정된 `database_app` 로거만 선택합니다.
Application Insights 설정은 인프라를 통해 제공하며, 커밋된 연결 문자열로 저장하거나
배포 출력에 표시하지 않습니다.

가 있으면 자동 Flask 요청 원격 분석 및 이름이 지정된 애플리케이션 로그가
`APPLICATIONINSIGHTS_CONNECTION_STRING` 활성화됩니다. 이 설정은 **SQL 감사, SQL 종속성 추적, 경고 또는 프라이빗 네트워킹을** 구성하지
않습니다. 로컬 테스트에서는 원격 분석이 비활성화됩니다. 동일한 프로세스에서 Microsoft 및 Azure Monitor 배포판을 함께 초기화하거나 App Service 자동 계측을 중복 활성화하지 마세요.
두 배포판을 함께 초기화하거나 App Service 자동 계측을 중복 활성화하지 마세요.
합니다.

요청을 보낸 후 수집 지연 시간을 고려해 Application Insights Logs를 확인합니다:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **이미지 배포 실패:** azd 버전, Docker, ACR 엔드포인트 출력 및 레지스트리 역할 할당 전파를 확인합니다. 전파가 완료된 뒤 `azd deploy` 다시 시도하고 레지스트리 관리자 암호는 활성화하지 마세요.
• **ODBC 오류:** 이미지는 Driver 18과 `libgssapi-krb5-2`를 설치합니다. 네이티브 개발 환경에도 동일한 지원 드라이버가 필요합니다. pyodbc만 설치하는 것으로는 충분하지 않습니다.
• **부트스트랩 실패:** CLI ID와 구독이 azd와 일치하는지 확인하고, `SQL_CLIENT_IP`를 확인한 다음 후크를 다시 실행합니다. 후크는 의도적으로 원시 자격 증명/드라이버 예외를 표시하지 않습니다.
  실패 시 SQLSTATE와 숫자 SQL 오류 코드만 보고하며, 드라이버의
  메시지는 표시하지 않습니다. SQLSTATE `42000` 와 SQL 코드 `40615` 는 SQL 방화벽 거부를 나타냅니다.
  프록시를 통해 액세스하는 HTTPS IP 확인 서비스에서 보고하는 공용 IP가 SQL
  아웃바운드 주소와 다를 수 있습니다./TDS 연결의 실제 SQL 클라이언트 송신 주소를 비공개로 확인하고,
  해당 IPv4 주소만 허용합니다. 문제 해결을 위해 방화벽을 모든 클라이언트 주소에
  개방하지 마세요.
• **Health 503:** 스키마, 포함 사용자 SID, SELECT 권한 및 SQL 방화벽을 확인합니다. 연결 오류를 우회하기 위해 TLS 검증을 비활성화하지 마세요.
  런타임 로그에는 SQLSTATE와 숫자 SQL 코드만 포함됩니다. 로그인 오류가 발생하면
  SQL SID에 선택한 관리 ID의 **클라이언트 ID가 인코딩되어 있는지 확인합니다.**.
  부트스트랩은 SID가 다른 기존 사용자를 의도적으로 거부합니다. 관리자가 해당 사용자를
  조용히 다시 연결하는 대신 검토하고 다시 만들어야
  합니다.
• **스키마 변경:** 관리자 부트스트랩/마이그레이션을 업데이트하고 후크를 다시 실행합니다. `azd deploy` 만으로는 의도적으로 스키마를 변경할 수 없습니다.

## 실습, 비용 및 정리

제품 ID가 없는 경우를 테스트한 다음, 관리자로 SQL Query Editor에서 제품 가격을 0으로
설정합니다. `/products/1` 는 다음을 반환해야 합니다: `0.0`가 아니라 `null`.
이후 원래 가격으로 복원하세요. 프로덕션 데이터로 실습하지 마세요.

B1 App Service, Basic SQL 및 Basic ACR에는 지속적인 요금이 발생합니다. Log Analytics
수집 및 저장에도 추가 비용이 발생할 수 있습니다. 웹 앱을 중지해도 App Service
계획 요금은 계속 발생합니다. 다음에서 확인하세요: [가격 계산기](https://azure.microsoft.com/pricing/calculator/).

**교육용 간편 설정:** SQL 공용 네트워킹이 활성화되어 있습니다. `AllowAzureServices`
는 Entra 인증을 전제로 하면서도 다른 고객 구독에서 Azure를 통해 들어오는 트래픽을 허용합니다.
이 앱도 해당 범위에 포함됩니다. `DeveloperBootstrap` 는 제공한
단일 IP를 허용하고 저장하므로 부트스트랩을 다시 실행해도/로컬 개발이 가능합니다.
더 이상 필요하지 않으면 해당 규칙을 제거하거나 azd를 사용해 샘플 전체를 삭제하세요.
프로덕션에는 API 인증, 프라이빗/범위 지정 네트워킹, 정식
마이그레이션, 관측성 검토, 백업/복구 테스트 및 종속성 업데이트도 필요합니다.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

삭제 메시지를 검토하고 샘플 전용 리소스만 제거하세요.
다음 명령으로 자신의 로컬 테스트 이미지를 제거합니다: `docker image rm database-app:local`.

## 공식 참고 자료

구현은 다음 자료를 기준으로 **2026-12-10**.
2026-12-10에 검토했습니다. 클라우드 배포, Entra 인증/권한 및 원격 분석 수집은
실제 구독으로 검증해야 합니다. 로컬 모의 테스트로는 이를 입증할 수 없습니다.

• [Python 안정 버전](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python 설정](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro 소스](https://github.com/microsoft/opentelemetry-distro-python)
• [azd를 사용한 App Service 컨테이너](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd 후크](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux용 ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra 액세스 토큰](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID 및 TYPE을 사용하는 CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra 구성](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[컨테이너 예제](../../../../examples/container-app) · [강의 홈](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->