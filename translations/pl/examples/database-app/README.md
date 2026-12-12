# Flask i Azure SQL na App Service

**Poziom:** Średniozaawansowany · **Czas:** 30–60 minut po spełnieniu wymagań wstępnych

Wdróż interfejs API Flask tylko do odczytu za pomocą Azure Developer CLI (`azd`). W tym przykładzie użyto
tokenów Microsoft Entra zamiast haseł SQL. Tożsamość zarządzana to tożsamość platformy Azure
przypisana do aplikacji; platforma Azure udostępnia jej poświadczenia.

Ten **sam plik Dockerfile działa lokalnie i w Linux App Service**. W przeciwieństwie do wdrożenia źródłowego/ZIP
, to instaluje rzeczywisty systemowy sterownik ODBC Microsoft SQL, a także
pakiety Pythona. Nie są wymagane żadne hasła, klucze API ani dane logowania administratora rejestru
.

## Czego się nauczysz

Przygotujesz infrastrukturę, zainicjujesz bazę danych jako administrator
wdrożenia, a następnie uruchomisz API jako oddzielną tożsamość tylko do odczytu.

Rozróżnisz również brakujący produkt (404) od awarii bazy danych (503 na
punkcie końcowym gotowości), a także uruchomisz lokalne testy bez subskrypcji Azure.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Zasoby: dedykowana grupa zasobów, plan usługi App Service B1 dla systemu Linux, aplikacja Web App w kontenerze,
podstawowy Azure Container Registry, tożsamość zarządzana przypisana przez użytkownika, SQL dostępny wyłącznie w Entra
serwer, podstawowa baza danych SQL o rozmiarze 2 GB, Application Insights i Log Analytics.

## Wymagania wstępne

Na potrzeby wdrożenia zainstaluj poniższe narzędzia. Docker musi działać w trybie kontenerów Linux.
Python hosta uruchamia wyłącznie skrypty wdrożeniowe korzystające ze standardowej biblioteki; nie wymaga
Flask, pyodbc ani lokalnie zainstalowanego sterownika ODBC.

Użyj **tego samego konta Azure, dzierżawy i subskrypcji** dla `az` i `azd`.
Domyślny szablon zakłada, że wdrożenia dokonuje użytkownik, a nie jednostka usługi CI.

• **Azure Developer CLI:** Stabilna `azd` **1.40.1 lub nowsza**, z obsługą wdrażania kontenerów App Service.
• **Azure CLI:** Zaloguj się przy użyciu tożsamości, która może zostać administratorem SQL Entra.
• **Docker:** Twórz i uruchamiaj kontenery dla systemu Linux `amd64` kontenery, także na maszynach deweloperskich ARM.
• **Python:** Python 3.10 lub nowszy na hoście na potrzeby hooków; obraz aplikacji używa **3.15.3**, najnowszego stabilnego wydania zweryfikowanego 2026-12-10.
• **PowerShell 7:** Wymagane w przypadku hooków azd w systemie Windows. Hooki POSIX używają `sh` i `python3`.
• **Uprawnienia platformy Azure:** Tworzenie zasobów oraz `Microsoft.Authorization/roleAssignments/write`, na przykład Contributor i Role Based Access Control Administrator w zakresie wdrożenia. Podczas aprowizacji aplikacji przypisywana jest rola AcrPull z zakresem ACR, a osobie wdrażającej — AcrPush.
• **Sieć:** Sprawdź publiczny wychodzący adres IPv4 swojej maszyny. VPN lub firmowy serwer proxy może zmienić adres widoczny dla SQL.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Zależności Pythona są przypięte do stabilnych wydań sprawdzonych 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 oraz
microsoft-opentelemetry 1.6.0. Obraz używa Debiana 13 (Trixie), obsługiwanego przez
Microsoft ODBC Driver 18 i instaluje bieżący `msodbcsql18` pakiet z
repozytorium Microsoftu dla Debiana 13. Kompilacja akceptuje umowę EULA tego sterownika.
Proces budowania obrazu Docker domyślnie korzysta z publicznego indeksu PyPI; `PYTHON_PACKAGE_INDEX` jest
opcjonalnym argumentem kompilacji dla zaufanego przez organizację serwera lustrzanego pakietów HTTPS.
Nigdy nie umieszczaj danych uwierzytelniających serwera lustrzanego w argumentach kompilacji.

## Wdróż i zainicjalizuj

Poniższe polecenia używają programu PowerShell z katalogu głównego repozytorium. Podaj własny
prywatnie publiczny adres IPv4; nie wklejaj informacji o koncie ani tokenów do
Git, zgłoszeń ani dzienników. `azd` przechowuje wartości środowiskowe w ignorowanym `.azure`
katalogu.

Proces inicjowania obsługi zmienia zasoby Azure i tworzy udokumentowane przypisania ról.
Przed uruchomieniem przejrzyj szablon i związane z nim koszty.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Po wyświetleniu monitu wybierz obsługiwany region. `AZURE_PRINCIPAL_ID`, dostarczona przez azd,
zostaje administratorem SQL Entra. Uwierzytelnianie za pomocą hasła SQL jest wyłączone.
Inicjowanie obsługi pozostawia oczekujące odwołanie do obrazu kontenera; witryna zaczyna udostępniać
aplikację dopiero po `azd deploy` zbudowaniu, wypchnięciu i wybraniu jej obrazu.

Ten `postprovision` hook:

1. Tworzy lokalną kopię obrazu aplikacji z unikatowym tagiem.
2. Pobiera token dostępu o zakresie SQL z sesji Azure CLI, używając
   skonfigurowanej subskrypcji.
3. Przekazuje ten token do krótkotrwałego kontenera przez **stdin**, , a nie jako argumenty polecenia,
   plik środowiskowy, warstwę obrazu ani dane wyjściowe wdrożenia.
4. Tworzy `dbo.products` i wstawia pięć wierszy tylko wtedy, gdy tabela jest pusta.
5. Tworzy użytkownika zawartej bazy danych dla tożsamości zarządzanej aplikacji i przyznaje
   **SELECT na `dbo.products` wyłącznie**. Jawne tworzenie na podstawie SID pozwala uniknąć konieczności posiadania
   uprawnień do odczytu katalogu dla tożsamości serwera SQL. W przypadku `TYPE = E`
   tożsamości zarządzanych ten SID koduje **client ID**, jej
   object/principal ID. Hook odczytuje `WEB_IDENTITY_CLIENT_ID`; aplikacja wybiera
   tę samą tożsamość za pośrednictwem `AZURE_CLIENT_ID`. Identyfikatory podmiotów pozostają poprawne dla
   przypisań ról platformy Azure, ale nie należy ich używać jako tego identyfikatora SID SQL.
6. Zatwierdza zmiany atomowo lub wycofuje je w razie błędu, a następnie usuwa kontener i
   obraz z unikatowym tagiem. Transakcyjna blokada aplikacji szereguje przebiegi procesu inicjalizacji.
   Własność transakcji pozostaje po stronie ODBC (`autocommit=False` i
   `commit()`/`rollback()`); nie dodaje się jawnego polecenia SQL `BEGIN TRANSACTION` dodatkowo.
   Powodzenie jest rejestrowane dopiero po zatwierdzeniu zmian i zamknięciu połączenia.

Aplikacja nigdy nie inicjuje schematu ani nie wypełnia danych przy uruchomieniu i nie ma uprawnień do DDL/zapisu
uprawnień. Gunicorn po prostu obsługuje żądania. Bootstrap przez krótki czas ponawia próby, czekając, aż SQL osiągnie
gotowość. Jeśli to się nie powiedzie, sprawdź tożsamość używaną przez CLI, administratora SQL Entra i adres zapory sieciowej,
a następnie ponów próbę:

```powershell
azd hooks run postprovision
azd deploy
```

Usunięcie/zastąpienie tożsamości aplikacji nie powoduje cichego ponownego mapowania istniejącego
użytkownika SQL: proces inicjalizacji kończy się niepowodzeniem, aby administrator mógł najpierw sprawdzić tego użytkownika.
Migracja ze starszej wersji tego przykładu opartej na hasłach powinna korzystać z
**nowego środowiska azd**; konwersja uwierzytelniania i użytkowników istniejącego serwera
jest odrębną migracją administracyjną.

## Zweryfikuj wdrożone API

Po wdrożeniu wywołaj poniższe punkty końcowe. API nie ma interfejsu przeglądarkowego ani tras
do zapisu. Pusta tabela jest prawidłowa; w nietkniętej bazie danych powinno być widocznych pięć
produktów.

`/health` sprawdza, czy aplikacja może odpytywać **rzeczywistą tabelę produktów**, , a nie tylko
otwierać połączenie. Wykrywa zatem brak schematu i brak uprawnienia SELECT
oraz błędy połączenia.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Oczekiwane: home 200; health 200 z `status: healthy`; pięć produktów; Laptop w cenie
1299.99; nieistniejący identyfikator 404. Awaria bazy danych powoduje zwrócenie statusu 503 przez health i 500 przez query,
z ogólnymi błędami, które nie ujawniają szczegółów połączenia/danych konta.

## Lokalna walidacja bez platformy Azure

Te polecenia budują rzeczywiste środowisko uruchomieniowe i uruchamiają standardowe testy jednostkowe biblioteki.
Testy mockują połączenia SQL i dane uwierzytelniające, **a nie** routing Flaska ani serializację odpowiedzi
Nie są wymagane logowanie do Azure, usługa SQL, sekret ani miejsce docelowe telemetrii
do ich uruchomienia.

Poniższy fixture HTTP jest jawnie **zamockowany SQL**: weryfikuje Gunicorn i
kontrakt HTTP, a nie uwierzytelnianie Azure SQL ani składnię SQL. Pliki testowe są wykluczone
z obrazu aplikacji.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Aby przeprowadzić na żywo lokalny test HTTP, wybierz unikalną nazwę kontenera i nieużywany port:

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

Odczekaj chwilę, aż Gunicorn się uruchomi, zanim wyślesz żądania. Aby sprawdzić błędy,
uruchom obraz normalnie **bez ustawień SQL**: `/` nadal zwraca 200, a `/health`
zwraca 503. Celowo nie ma przełącznika dostępnego w czasie działania, który włączałby fałszywą bazę danych.

Kompiluj infrastrukturę bez jej aprowizowania:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokalne programowanie z prawdziwym SQL

Użyj zainstalowanej wersji Python 3.15 i sterownika Microsoft ODBC Driver 18 do programowania natywnego.
Aplikacja używa tożsamości Azure CLI, gdy `AZURE_CLIENT_ID` nie jest ustawiona. Azure ustawia
tę zmienną na przypisaną tożsamość zarządzaną w wdrożonym kontenerze.

Zaloguj się jako skonfigurowany administrator SQL Entra lub poproś administratora
o utworzenie oddzielnego użytkownika deweloperskiego z odpowiednimi uprawnieniami do bazy danych. Upewnij się
że reguła zapory dla dewelopera odpowiada Twojemu bieżącemu adresowi wychodzącemu.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` jest odwołaniem, **nie jest automatycznie ładowane**. Aplikacja tworzy
zaszyfrowany ciąg połączenia z oddzielnych ustawień nazwy hosta/ustawień bazy danych i przekazuje
nowy token dostępu Entra dla każdego połączenia. Pula połączeń ODBC jest wyłączona, aby
zamknięte połączenia uwierzytelnione tokenem nie były nieoczekiwanie ponownie używane.

## Monitorowanie i rozwiązywanie problemów

Aplikacja korzysta z dystrybucji **Microsoft OpenTelemetry Distro**, obecnie zalecanej przez
Microsoft Learn w przypadku nowej instrumentacji w języku Python i migracji z OpenCensus.
Inicjalizuje się przed Flaskiem i wybiera tylko wskazany `database_app` logger.
Ustawienia Application Insights są dostarczane przez infrastrukturę, a nie zatwierdzane w repozytorium jako
ciągi połączenia ani umieszczane w wynikach wdrożenia.

Automatyczna telemetria żądań Flask i nazwane dzienniki aplikacji są włączone, gdy
`APPLICATIONINSIGHTS_CONNECTION_STRING` jest obecne. To **nie** konfiguruje
audytu SQL, zakresów zależności SQL, alertów ani sieci prywatnej. Lokalne testy
pozostawiają telemetrię wyłączoną. Nie inicjalizuj jednocześnie dystrybucji Microsoft i Azure Monitor
w tym samym procesie ani nie włączaj zduplikowanej automatycznej instrumentacji App Service.

Po wysłaniu żądań sprawdź dzienniki usługi Application Insights, uwzględniając opóźnienie ingestii:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Wdrożenie obrazu kończy się niepowodzeniem:** Sprawdź wersję azd, Docker, wyjście endpointu ACR i propagację przypisania roli w rejestrze. Ponów próbę `azd deploy` po propagacji; nie włączaj haseł administratora rejestru.
• **Błędy ODBC:** Obraz instaluje Driver 18 oraz `libgssapi-krb5-2`. W środowisku programistycznym wymagany jest ten sam obsługiwany sterownik; sama instalacja pyodbc nie wystarczy.
• **Niepowodzenie inicjalizacji:** Upewnij się, że tożsamość CLI i subskrypcja są zgodne z azd, sprawdź `SQL_CLIENT_IP`, a następnie ponownie uruchom hook. Hook celowo pomija surowe dane uwierzytelniające/i wyjątki sterownika.
  Błędy zawierają wyłącznie SQLSTATE i numeryczne kody błędów SQL, nigdy komunikat sterownika. SQLSTATE
  SQLSTATE `42000` z kodem SQL `40615` wskazuje na odmowę dostępu przez zaporę SQL.
  Usługa HTTPS echo-IP używana przez serwer proxy może zwrócić inny publiczny adres IP
  niż adres wychodzący używany przez połączenie SQL/TDS. Zweryfikuj rzeczywisty adres
  wychodzący klienta SQL poza systemem i zezwól tylko na ten konkretny adres IPv4;
  nigdy nie rozszerzaj reguł zapory na wszystkie adresy klientów w celu rozwiązywania problemów.
• **Błąd 503 kontroli stanu:** Sprawdź schemat, SID użytkownika zawartego w bazie danych, uprawnienie SELECT i zaporę SQL. Nigdy nie wyłączaj weryfikacji TLS, aby obejść błąd połączenia.
  Dzienniki środowiska uruchomieniowego zawierają wyłącznie SQLSTATE i numeryczne kody SQL. W przypadku błędów logowania
  sprawdź, czy SID SQL zawiera **identyfikator klienta**.
  Wyjątkowo hook inicjalizacyjny odrzuca istniejącego użytkownika z innym SID;
  administrator musi sprawdzić i odtworzyć tego przykładowego użytkownika, zamiast po cichu
  zmieniać jego mapowanie.
• **Zmiany schematu:** Zaktualizuj administracyjne migracje inicjalizacyjne/i ponownie uruchom hook. `azd deploy` sam w sobie celowo nie może zmieniać schematu.

## Ćwiczenia, koszty i czyszczenie

Spróbuj użyć nieistniejącego identyfikatora produktu, a następnie ustawić cenę produktu na zero za pomocą zapytania SQL
Edytor jako administrator. `/products/1` powinno zwrócić `0.0`, a nie `null`.
Następnie przywróć pierwotną cenę. Nie wykonuj tych czynności na danych produkcyjnych.

B1 App Service, Basic SQL i Basic ACR wiążą się z bieżącymi opłatami; usługa Log Analytics
może generować dodatkowe koszty związane z pozyskiwaniem i przechowywaniem danych. Zatrzymanie aplikacji internetowej nie wstrzymuje naliczania opłat za App Service
w ramach planu. Skorzystaj z [kalkulatora cenowego](https://azure.microsoft.com/pricing/calculator/).

**Uproszczenia na potrzeby nauki:** Włączono publiczną łączność sieciową SQL. `AllowAzureServices`
zezwala na ruch pochodzący z platformy Azure z subskrypcji innych klientów, a także
tej aplikacji, nadal podlegający autoryzacji Entra. `DeveloperBootstrap` zezwala na dostęp z
jednego podanego adresu IP i pozostaje aktywna, dzięki czemu ponowne uruchomienie procesu bootstrap/umożliwia lokalną pracę.
Usuń tę regułę, gdy nie będzie już potrzebna, lub usuń cały przykład za pomocą azd.
Środowisko produkcyjne wymaga również uwierzytelniania API, prywatnej/sieci z ograniczonym zakresem, formalnych
migracji, przeglądu obserwowalności, testów kopii zapasowych/i odzyskiwania danych oraz aktualizacji zależności.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Zapoznaj się z komunikatem o usunięciu i usuń wyłącznie zasoby przeznaczone dla przykładu.
Usuń własny lokalny obraz testowy za pomocą `docker image rm database-app:local`.

## Oficjalne źródła

Implementację przeanalizowano w oparciu o następujące źródła w dniu **2026-12-10**.
Wdrożenie w chmurze, uwierzytelnianie Entra/uprawnienia i pozyskiwanie telemetrii nadal
wymagają rzeczywistej subskrypcji, aby je zweryfikować; lokalne makiety tego nie potwierdzają.

• [Stabilne wydania języka Python](https://www.python.org/downloads/)
• [Konfiguracja Microsoft OpenTelemetry dla języka Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Kod źródłowy dystrybucji Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Kontenery App Service z azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Hooki azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Sterownik ODBC 18 w systemie Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [Tokeny dostępu Entra dla ODBC](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [Polecenie CREATE USER z SID i TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Konfiguracja Entra w Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Przykłady kontenerów](../../../../examples/container-app) · [Strona główna kursu](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->