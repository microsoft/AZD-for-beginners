# Przykłady wdrażania aplikacji kontenerowych z użyciem AZD

Ten katalog zawiera dwa przykłady edukacyjne z kodem źródłowym, plikami Dockerfile,
infrastrukturą Bicep oraz `azure.yaml`. Żaden z nich nie jest w pełni przygotowany do produkcji.

## Wybierz przykład

| Przykład | Co jest zaimplementowane | Wymagania wstępne |
|---|---|---|
| [Proste API Flask](../../../../examples/container-app/simple-flask-api) | Pojedyncze API CRUD w Pythonie, elementy w pamięci, sondy zdrowia, skalowanie HTTP | Podstawowa znajomość CLI i HTTP |
| [Mikrousługi dwusystemowe](../../../../examples/container-app/microservices) | Brama Node.js, wewnętrzna usługa produktowa Python tylko do odczytu, telemetria i skalowanie | Najpierw ukończ przykład z pojedynczą usługą |

Zaplanuj 30–60 minut, łącznie z konfiguracją i weryfikacją. Czas provisioningu w Azure może się różnić.

## Wymagania wstępne

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) do poleceń weryfikacyjnych
- Docker z działającym demonem do budowania tych obrazów kontenerowych
- Subskrypcja Azure z uprawnieniami do tworzenia zasobów i wystarczającym limitem regionalnym
- Bash dla przykładów w powłoce lub odpowiednie polecenia PowerShell

```bash
azd version
az version
docker info
azd auth login
az login
```

Te dwa narzędzia mają oddzielne sesje logowania. Używaj aktualnej stabilnej wersji azd; aktualna
zweryfikowana wersja w momencie przeglądu (2026-12-10) to 1.40.1. Twierdzenia o niższej minimalnej wymaganej wersji nie stanowią
gwarancji zgodności.

## Szybki start

Z katalogu głównego repozytorium:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Oczekiwane: HTTP 200 z `"status": "healthy"`. Postępuj zgodnie z przykładowym README, aby utworzyć,
odczytać, zaktualizować i usunąć element oraz sprawdzić logi.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Początkowe przygotowanie używa publicznego obrazu hello-world na porcie 80. Specyficzne dla usługi
pliki parametrów Bicep pozwalają `azd deploy` zastąpić go zbudowanym obrazem aplikacji
oraz prawidłowym portem aplikacji/probami (8000 dla Flask/produktu, 8080 dla bramy).
Zachowaj te pliki ze swoimi `azure.yaml` `module` ustawieniami.

## Konfiguracja: co zmienia co

`azure.yaml` wybiera katalogi źródłowe, języki, hosty i moduły wdrożeniowe.
CPU/pamięć kontenera, ingress, próby, liczba replik i zasady skalowania są definiowane
w **Bicep**, a nie w dowolnych właściwościach usługi `resources`, `scale` lub `regions`.

`azd env set SOME_VALUE ...` przechowuje wartość lokalnie. Zmienia wdrożony
zasób tylko wtedy, gdy parametr, mapowanie środowiska lub hook wyraźnie wykorzystują tę
wartość. Te przykłady nie wykorzystują `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` ani niestandardowych ustawień kanarek z wartości środowisk azd.
Edytuj odpowiedni Bicep i uruchom `azd up`, aby ponownie przygotować i wdrożyć.

Nie umieszczaj źródła aplikacji pod `infra/`. `project` musi wskazywać na katalog źródłowy
zawierający Dockerfile i manifest zależności.

## Monitorowanie i koszty

- `azd monitor --logs` otwiera widok portalu; nie jest strumieniem dziennika terminala.
  Użyj `az containerapp logs show --follow` z rzeczywistą nazwą zasobu.
- Proste API zapisuje dzienniki stdout zbierane za pośrednictwem usługi Container Apps/Log Analytics.
  Utworzony zasób Application Insights nie jest automatycznie instrumentowany.
- Brama mikrousług korzysta z zestawu SDK Application Insights dla Node.js; usługa Python
  korzysta z obsługiwanej dystrybucji Microsoft OpenTelemetry dla żądań Flask,
  obsługiwanych zależności i dzienników aplikacji, gdy ustawiony jest jej ciąg połączenia.
- Skalowanie do zera może obniżyć koszty obliczeń, ale koszty rejestru i pozyskiwania dzienników/przechowywania
  nadal mogą generować koszty. Domyślna konfiguracja mikrousług utrzymuje repliki uruchomione.
  Oszacuj koszty dla swojego regionu i wykorzystania w
  [kalkulatorze cen platformy Azure](https://azure.microsoft.com/pricing/calculator/).

## Zaawansowane wzorce — implementacje nieujęte

To są wskazówki projektowe, a nie dodatkowe lokalne projekty ani fragmenty do skopiowania i uruchomienia:

- **Trwałe dane i uwierzytelnianie:** zastąp magazyny w pamięci i dodaj
  uwierzytelnianie/autoryzację Microsoft Entra ID przed produkcją.
- **Blue-green/canary:** użyj trybu wielowersyjnego Container Apps, etykiet rewizji,
  wag ruchu, weryfikacji stanu i procedur wycofania.
  W tych przykładach nie ma konfiguracji `deploymentStrategy: canary` azd.
  Zobacz [zarządzanie rewizjami](https://learn.microsoft.com/azure/container-apps/revisions).
- **Wieloregionalność:** utwórz oddzielne środowiska i aplikacje w Bicep oraz zaprojektuj
  globalne trasowanie i spójność danych. Lista usług `regions` nie jest mechanizmem wdrażania azd.

- **Pracownicy kolejek:** dodaj źródło pracownika, zależności, zasoby kolejki, zarządzaną
  tożsamość z rolami warstwy danych oraz uwierzytelnioną regułą skalowania. Nie kopiuj
  pustej ścieżki `src/worker` i nie oczekuj działającego projektu.
- **Dapr:** przygotuj komponenty, skonfiguruj sidecar, zainstaluj odpowiednie SDK,
  oraz zaimplementuj obsługę błędów w stanie/pub-sub.
- **Sekrety:** korzystaj z zarządzanej tożsamości i przydziałów ról, gdy to możliwe. Samo
  utworzenie Key Vault nie przyznaje aplikacjom dostępu ani nie ładuje sekretów.

## Wersje i lokalne testy regresyjne

Obrazy używają Node.js 26 LTS i Python 3.15. Microsoft OpenTelemetry 1.6.0
deklaruje `Python >=3.10` bez górnego limitu; jego klasyfikatory PyPI obecnie
wymieniają wersje do 3.14, co nie stanowi jawnego wykluczenia wersji 3.15.
Zależności są przypięte do stabilnych wydań zweryfikowanych 2026-12-10.

• **API języka Python**: Flask 3.1.3, Werkzeug 3.1.9 i Gunicorn 27.0.1.
• **Brama**: Express 5.3.0, Axios 1.22.0 i Application Insights 3.17.1.
  `npm ci` korzysta z zatwierdzonego pliku blokady o zweryfikowanej integralności.
  Nadpisania zgodności zachowują eksporter `1.0.0-beta.47` i API OpenTelemetry
  `1.9.1` dla grafu OpenTelemetry 2.x zestawu SDK; eksporter `beta.48` dociąga
  niezgodny graf 3.x. Rzeczywista regresja przy włączonym SDK zabezpiecza tę granicę.
• **Telemetria Pythona**: `microsoft-opentelemetry` 1.6.0 zastępuje wycofany
  `opencensus-ext-azure`. Jego stabilna dystrybucja zawiera przedpremierowe wersje upstreamowych
  instrumentacji OpenTelemetry/i eksporterów; to zestaw zależności obsługiwanego pakietu
  zależności, a nie twierdzenie, że każdy pakiet przechodni jest w wersji GA.
• **Pobieranie obrazów**: każda aplikacja ma własną tożsamość zarządzaną przypisaną przez użytkownika o zakresie
  ograniczonym do rejestru `AcrPull`; hasła administratora rejestru są wyłączone. Podmiot wdrażający
  musi mieć uprawnienia do tworzenia przypisań ról oraz zasobów.
  `LegacyRegistryPermissions` jawnie wybiera tryb RBAC usługi ACR, aby `AcrPull`;
  przejście na ABAC wymaga innych ról repozytorium.

Najpierw wykonaj polecenia testów źródłowych dla każdego przykładu. Następnie, z katalogu głównego repozytorium,
uruchom wspólne testy dymne HTTP **wyłącznie na własnych kontenerach lokalnych**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Udostępnij port produktu 8000 jako port hosta 8001 na potrzeby bezpośrednich testów produktu.
Niezdefiniowane adresy URL pomijają tę próbkę. Zatrzymaj tylko kontener produktu, a następnie przetestuj obsługę błędów
za pomocą `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
oraz tym samym poleceniem unittest (pozostaw `PRODUCT_URL` bez ustawienia). Uruchom go ponownie później.
Testy obejmują rzeczywiste operacje CRUD, produkty tylko do odczytu, przekazywanie żądań przez bramę oraz zanonimizowane
błędy 503. Nie są wymagane żadne operacje ani poświadczenia Azure.

Oficjalne materiały referencyjne: [Cykl życia Pythona](https://devguide.python.org/versions/),
[Wydania Node.js](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Obsługa API i środowisk uruchomieniowych Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[historia wydań projektu nadrzędnego](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
oraz [zalecenie Microsoft dotyczące wdrożenia](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Procesy budowania obrazów Docker domyślnie korzystają z publicznych repozytoriów PyPI/npm. Jeśli Twoje środowisko korzysta z zatwierdzonego
anonimowego serwera lustrzanego, przekaż `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` lub
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Nigdy nie umieszczaj danych uwierzytelniających w
argumentach kompilacji, plikach blokady, `.env` plikach ani zatwierdzonym kodzie źródłowym. Wygeneruj ponownie plik blokady npm
za pomocą `npm install --package-lock-only --omit-lockfile-registry-resolved` aby
adresy URL kanałów specyficznych dla środowiska/kont nie były zapisywane; hashe integralności pozostają.

Szablony Bicep korzystają ze stabilnych interfejsów API:
[Container Apps/środowiska 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Rejestr 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
oraz [grupy zasobów 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokalna kompilacja nie potwierdza powodzenia wdrożenia; starsze pakiety typów Bicep mogą
ostrzegać, że najnowszy schemat Registry jest niedostępny.

### Migawka walidacji — 2026-12-10

Obraz bramy został pomyślnie zbudowany w lokalnym silniku Docker dla ARM64
(Node.js 26.15.0). Oba obrazy Pythona zostały przebudowane i przetestowane z
`--platform linux/amd64`, działające w Pythonie 3.15.3. Wszystkie obrazy działają jako UID 1000. Użyto zatwierdzonego anonimowego
serwera lustrzanego pakietów, ponieważ uzgadnianie połączeń TLS z publicznymi sieciami CDN pakietów nie powiodło się w
środowisku testowym; nie wyłączono weryfikacji certyfikatów ani nie obniżono wersji.
`azd` domyślnie ustawia kompilowanie obrazów Container Apps na AMD64; lokalne testy obrazów nie stanowią
zamiennika weryfikacji wdrożenia i pobierania danych telemetrycznych na platformie Azure.

• **Testy kodu źródłowego**: Flask 5/5, produkt 6/6, brama 8/8 zaliczonych, w tym z rzeczywistym
  pięciosekundowym limitem czasu dla każdej trasy produktu bramy. Obrazy obu wersji Pythona przeszły
  `python -m pip check`; brama `npm ls --omit=dev` nie zgłosiła problemów.
• **Testy dymne HTTP**: wszystkie trzy zestawy przeszły na zbudowanych kontenerach z użyciem
  dynamicznie przypisanych portów interfejsu loopback. Zatrzymanie wyłącznie kontenera produktu
  spowodowało zwrócenie przez bramę oczyszczonych odpowiedzi 503; ponowne uruchomienie produktu przywróciło odpowiedzi 200.
  Przebiegi po zatrzymaniu/i ponownym uruchomieniu celowo pomijały dwa niezwiązane zestawy testów.
  Te pełne testy stosu początkowo korzystały z Pythona 3.14; po aktualizacji do wersji 3.15.3
  obrazy obu wersji Pythona ponownie przeszły testy kodu źródłowego, kontrole zależności i rzeczywiste
  testy CRUD HTTP z użyciem Gunicorn/oraz testy tylko do odczytu na AMD64.
• **Uruchamianie telemetrii**: konsolowy eksporter zainstalowanej dystrybucji Microsoftu
  w trybie offline wygenerował rzeczywisty span żądania Flask. Eksport i pobieranie danych przez Azure
  nie były testowane. Dalsze regresje przy włączonej telemetrii ponownie ujawniły brakujące spany
  SERVER przed naprawieniem kolejności importowania frameworków. Node wymagał też czystego,
  zgodnego grafu zależności OpenTelemetry: poprzednie, wymieszane wersje API
  powodowały użycie dostawcy no-op mimo pomyślnego przejścia testów obejmujących wyłącznie HTTP. Naprawiony plik blokad
  jest generowany bez wcześniejszych ostrzeżeń dotyczących rozwiązywania zależności peer, a rzeczywisty SDK
  eksportuje teraz lokalnie przechwycone spany żądań/i zależności ze wspólnym identyfikatorem śledzenia.
• **Infrastruktura**: te lokalne polecenia skompilowały oba główne szablony
  i ich moduły usług za pomocą Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompilator zgłosił ostrzeżenie `BCP081` dotyczące Registry API 2026-11-01 (typów, których nie ma jeszcze w
lokalnym pakiecie kompilatora) i zapowiedział nowszą wersję Bicep; żadne globalne narzędzia nie zostały
zaktualizowane. `git diff --check -- examples/container-app` zakończyło się powodzeniem. Repozytoryjny
weryfikator linków działający offline sprawdził wszystkie trzy zmodyfikowane pliki README: 15 lokalnych linków, zero
błędów (uruchomiony w jednorazowym kontenerze, ponieważ na hoście brakowało obsługi Markdown).
Nie przeprowadzono żadnych operacji na zasobach Azure
ani wdrożeń w chmurze, publikowania obrazów czy weryfikacji telemetrii na żywo
dla tych próbek. Aprowizowanie/wdrażanie i propagacja uprawnień Azure RBAC
pozostają osobnymi testami integracyjnymi.

## Czyszczenie

Z katalogu przykładowego:

```bash
azd down
```

Sprawdź monity usunięcia i potwierdź, że dedykowana grupa zasobów została usunięta.
Nie używaj tych przykładów jako podstawy produkcyjnej bez dodatkowego projektu i testów.

[Indeks przykładów](../README.md) · [Strona kursu](../../README.md) ·
[Dokumentacja Container Apps](https://learn.microsoft.com/azure/container-apps/) ·
[Zgłoś problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->