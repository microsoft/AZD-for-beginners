# Flask 및 App Service의 Azure SQL

**수준:** 중급 · **소요 시간:** 필수 조건 설정 시간을 포함해 30~60분

이 샘플은 Python Flask 읽기 API를 **Linux App Service** 및 Basic
Azure SQL 데이터베이스에 배포합니다. 소스, Bicep 및 azd 구성이 포함되어 있습니다. 이 애플리케이션은
학습용이며 프로덕션 환경에 바로 사용할 수 있는 데이터베이스 아키텍처가 아닙니다.

## 학습 내용

- Bicep을 사용해 App Service, SQL 및 모니터링 리소스를 프로비저닝합니다.
- 자격 증명을 커밋하지 않고 암호화된 SQL 연결을 구성합니다.
- Gunicorn 작업자를 시작하기 전에 스키마를 초기화합니다.
- 시드 데이터, 찾을 수 없는 리소스에 대한 응답 및 데이터베이스 상태를 확인합니다.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

리소스: 전용 리소스 그룹, B1 Linux App Service 플랜, Python 3.11 Web
앱, SQL 서버 및 Basic 2GB 데이터베이스, Application Insights, Log Analytics.
Web App은 **소스/ZIP 배포 및 Oryx 종속성 설치를 사용하며**;
`azd deploy` 선택적 Dockerfile을 빌드하거나 배포하지 않습니다.

## 필수 조건

- 현재 안정 버전 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (검토 시점에 공개된 릴리스: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 확인용.
- Azure 구독, 나열된 리소스를 만들 권한 및 지역별 할당량.
- Python **3.11** 로컬 개발용. 커밋된 `pyodbc==5.0.1` 에는
  최신 Python 버전에서 네이티브 빌드 도구가 필요할 수 있습니다.
- Microsoft ODBC Driver 18 (또는 17) 로컬 컴퓨터에서 SQL Server를 사용하기 위한 드라이버. `pip install
  pyodbc` 는 시스템 드라이버를 설치하지 않습니다. 다음을 참조하세요:
  [ODBC 설치](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- 선택적 컨테이너를 로컬에서 테스트하는 경우에만 Docker가 필요합니다.

```bash
azd version
az version
azd auth login
az login
```

두 도구에서 동일한 구독을 사용하세요. 아래 명령은 Bash를 사용합니다.

## 배포

리포지토리 루트에서 다음을 실행합니다:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

지원되는 지역을 선택합니다. `sqlAdminLogin` 의 기본값은 `sqladmin`입니다. 필수 항목인
`sqlAdminPassword` 은(는) 보안 매개 변수입니다. 메시지가 표시되면 강력한 암호를 입력하세요.
배포 자격 증명을 Git 및 이슈 보고서에 포함하지 마세요. 현재 연결
문자열 보간은 다음과 같은 연결 문자열 구분 기호가 없는 암호를 전제로 합니다:
예: `;`이와 같은 값을 사용하려면 이스케이프 처리를 조정하세요.

Bicep은 다음을 실행하는 시작 명령을 설정합니다: `init_database()` **실행한 후** Gunicorn
작업자가 시작됩니다. 이 작업은 `app:app` 가 실행되지 않기 때문에 필요합니다.
Python의 `if __name__ == '__main__'` 블록을 가져오는 것만으로는 실행되지 않습니다. 새 데이터베이스에서는 초기화가
테이블을 만들고 `products` 다섯 개의 행을 삽입합니다. 이는 학습용 간단한 시드 데이터일 뿐
동시 마이그레이션 프레임워크가 아닙니다. 인스턴스를 확장하기 전에 적절한 마이그레이션을 사용하세요.

연결 문자열에 드라이버가 명시되지 않은 경우 앱은 설치된 Microsoft ODBC Driver 18을 선택하고, 없으면 17을 선택합니다.
둘 다 없으면 시작 시 실행 가능한 설치 오류가 발생합니다.
선택한 App Service 런타임에서 드라이버를 사용할 수 있는지 확인하고, 있다고 가정하지 마세요.
런타임에서 드라이버를 사용할 수 있는지 확인하세요.

## 확인

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

예상 결과:

- `/` 는 엔드포인트 정보를 반환합니다.
- `/health` 는 200과 함께 `{"status":"healthy","database":"connected"}`.
- `/products` 를 반환하며, 새 데이터베이스에서는 시드 데이터로 생성된 제품 다섯 개를 반환합니다.
- `/products/1` 는 가격이 1299.99인 Laptop을 반환합니다.
- 존재하지 않는 제품은 404와 함께 다음을 반환합니다: `{"error":"Product not found"}`.

API는 읽기 전용입니다. POST/PUT/DELETE 경로와 브라우저 UI는 없습니다.
데이터베이스 연결 실패 시 `/health`에서 503을 반환하며, 이는 성공이 아닙니다.

## 파일 및 구성

```text
azure.yaml                         # Python App Service source deployment
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/resources/sql-server.bicep
infra/resources/sql-database.bicep
infra/resources/app-service-plan.bicep
infra/resources/web-app.bicep       # Settings + initialization/startup command
infra/resources/app-insights.bicep
src/web/app.py
src/web/requirements.txt
src/web/Dockerfile                 # Optional local container, not the azd target
.env.sample
```

`SQL_CONNECTION_STRING` 은(는) 보안 Bicep 매개 변수로 Web App 모듈에 전달됩니다
그리고 배포 출력이 아닌 App Service 설정에 저장됩니다.
`APPLICATIONINSIGHTS_CONNECTION_STRING` 은(는) 로그 내보내기를 구성합니다.
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` 은(는) 서버 측 종속성 설치를 활성화합니다.
임의의 `azd env` 값을 설정해도 앱 설정이 자동으로 변경되지는 않습니다.

SQL 방화벽의 `0.0.0.0` 규칙은 다음에서 오는 연결을 허용합니다: **Azure 서비스,
다른 고객의 구독을 포함하며**, SQL 인증이 적용됩니다. 이 규칙은
이 앱이나 구독으로 제한되지 않습니다. SQL 공용 네트워크 액세스가 활성화되어 있습니다.
프로덕션 환경에 배포하기 전에 범위가 제한된 네트워킹과 관리자 권한이 없는 애플리케이션 ID를 사용하세요.

## 로컬 개발

Python 3.11 및 Microsoft SQL ODBC 드라이버를 설치해 사용하세요:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

자리 표시자를 안전하게 바꾸세요. 복사한 `.env` 파일은 **이 애플리케이션에서 자동으로 로드되지 않습니다.**
대신 현재 셸에서 변수를 내보내세요.
노트북에서 Azure SQL에 연결하려면 내 공용 IP만 임시로 허용하세요:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

테스트 후 규칙을 제거하세요:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

이 예제 디렉터리에서 선택적으로 컨테이너를 테스트하려면 다음을 실행하세요:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

이 이미지는 Debian 12 패키지 리포지토리에서 Bookworm 기반 이미지에 맞는 Driver 18을 설치하고, 데이터베이스를 한 번 초기화한 후 Gunicorn을 시작합니다.
데이터베이스를 한 번 초기화한 다음 Gunicorn을 시작합니다.

## 모니터링 및 문제 해결

활성화한 다음/시작 문제를 진단할 때 App Service 파일 시스템 애플리케이션 로그를 tail로 확인합니다:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

이 코드는 애플리케이션 **로그 추적을** 레거시 OpenCensus 핸들러를 통해 내보냅니다.
자동 Flask 요청/종속성 추적, Live Metrics,
SQL 감사, 진단 설정 또는 경고는 구성하지 않습니다. 이러한 항목은 별도로 설정해야 합니다.
새 계측에는 Azure Monitor OpenTelemetry를 사용하는 것이 좋습니다.

API 요청을 보낸 후 Application Insights Logs에서 다음을 확인합니다:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

수집 지연을 감안하세요. 이 로그 전용 계측에서는 Request 테이블이나 Live Metrics 활동이 완료 기준이 아닙니다.
완료 기준이 아닙니다.

- **드라이버가 없음:** 런타임에서 `pyodbc.drivers()` 을(를) 확인하고
  지원되는 Microsoft ODBC 드라이버를 설치하세요. Python 패키지만으로는 충분하지 않습니다.
- **연결 실패:** SQL 설정, 자격 증명, 방화벽 및 선택한
  구독을 확인하세요. 오류를 우회하기 위해 암호화를 비활성화하지 마세요.
- **Products 테이블이 없음:** Bicep 시작 명령이 배포되었는지 확인하세요.
  만 `gunicorn app:app` 시작하면 초기화가 생략됩니다.
- **패키지 빌드 실패:** Python 3.11을 사용하거나 네이티브 빌드 필수 요소를 제공하세요.
- **가격이 0인 데이터:** 0은 유효한 소수 가격이므로 0.0으로 직렬화해야 합니다.
  가 아니라 `null`.

## 실습

### 실습 1: 제품을 찾을 수 없는 경우의 동작 확인

**시작 조건:** 배포된 API와 위의 `WEB_URL` 를 사용합니다.
**목표:** 행이 없는 경우와 데이터베이스가 고장 난 경우를 구분합니다.
다음에 요청을 보냅니다: `/health` 및 `/products/999` 위의 명령을 사용합니다.
**성공 기준 / 응답은:** health 200, 존재하지 않는 제품은 404 (이어야 하며 500 또는 503이 아니어야 합니다).
**흔한 문제:** 찾을 수 없음 응답이 SQL 연결이 고장 났다는 뜻이라고 생각하는 것.

### 실습 2: 시드 데이터 값 변경

**시작 조건:** 샘플 데이터베이스에 연결된 Azure SQL Query Editor.
**목표:** API 데이터가 프로세스 메모리가 아닌 SQL에 저장되어 있음을 확인합니다.

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

다음을 요청합니다: `${WEB_URL}/products/1`. **성공 기준:** 가격이 `0.0`이며, `null`.
이(가) 아니라는 점을 확인합니다.

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**값을 복원합니다::** 흔한 문제
Python 시드 목록을 수정해도 SQL에 이미 있는 행은 갱신되지 않습니다./프로덕션 데이터베이스에서 스키마 또는

### 데이터 실습을 실행하지 마세요.

**실습 3: 읽기 전용 개수 엔드포인트 추가:** `src/web/app.py`.
**시작 조건:** 목표
매개 변수 없는 집계 쿼리를 사용해 API를 확장합니다. `if __name__ == '__main__':` 블록 앞에 다음을 추가합니다:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

를 실행한 다음 `azd deploy web`을 요청합니다: `${WEB_URL}/product-count`.
**성공 기준:** 200과 함께 `{"count":5}` 변경하지 않은 시드 데이터베이스의 결과가 반환됩니다.
**흔한 문제:** 경로를 변경하고 재배포를 잊는 것.
프로덕션 환경에서는 오류 처리와/테스트를 추가하세요. 이 짧은 실습은 쿼리에 초점을 맞춥니다.

## 비용, 프로덕션 환경의 미비점 및 정리

B1 App Service와 Basic 데이터베이스는 프로비저닝되어 있는 동안 요금이 부과됩니다. 중지해도
Web App은 **App Service 플랜의** 요금 부과를 중단하지 않습니다. 로그와 스토리지에도 비용이 추가될 수 있습니다.
현재 지역별 가격은 [Azure 가격 계산기](https://azure.microsoft.com/pricing/calculator/)
에서 확인하세요. F1으로 전환하려면 `alwaysOn`;
도 비활성화해야 하며, 한 줄만 바꾸면 대체되는 것은 아닙니다. SQL 서버리스가 자동으로 무료가 되는 것도 아닙니다.

프로덕션 환경에 필요한 작업에는 최소 권한의 앱 ID 사용이 포함됩니다 ((SQL 관리자 인증이 아님),),
인증 및/권한 부여, 프라이빗 네트워킹, 안전한 마이그레이션, 연결
풀링,/수명 주기 검토, 원격 분석, 감사, 경고, 테스트 및 복구 절차도 필요합니다.
Redis 캐싱과 추가 테이블은 개발 아이디어이며, 구현된 실습은 아닙니다.

이 예제 디렉터리에서 다음을 실행합니다:

```bash
azd down
```

삭제 확인 메시지를 검토하고 전용 리소스 그룹이 제거되었는지 확인하세요.
관련 없는 데이터가 포함된 그룹은 삭제하지 마세요.

[컨테이너 예제](../../../../examples/container-app) ·
[AI 개발](../../docs/chapter-02-ai-development/README.md) ·
[강좌 홈](../../README.md) · [문제 신고](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->