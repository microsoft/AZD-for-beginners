# Mikrousługi z dwoma usługami — Azure Container Apps

**Poziom:** Średniozaawansowany · **Czas:** 45–60 minut włącznie z konfiguracją

Ten przykład nauki implementuje **Node.js API Gateway** oraz **tylko do odczytu usługę Python Product Service**.
Źródła, Dockerfiles, Bicep i konfiguracja azd są dołączone.
Nie jest to system przygotowany do produkcji.

## Czego się nauczysz

- Niezależnie wdrażać dwie usługi.
- Używać wewnętrznego backendowego FQDN przez HTTPS.
- Weryfikować odpowiedzi: sukces, nie znaleziono i niedostępna usługa.
- Rozumieć telemetrykę i niezależne granice skalowania.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Katalog produktów zawiera w pamięci pięć stałych produktów. Nie ma **obsługi POST,
PUT ani DELETE**, bazy danych, Service Bus, serwisu zamówień/użytkowników/powiadomień,
kodu C# ani Go. To są pomysły na przyszłe rozwinięcia, a nie uwzględnione funkcje.
Brama nie uwierzytelnia użytkowników; wewnętrzny dostęp nie zastępuje
autoryzacji aplikacji.

## Wymagania wstępne

Ukończ [pojedyncze API Flask](../../../../../examples/container-app/simple-flask-api) w pierwszej kolejności.
Zainstaluj aktualną stabilną wersję azd (zweryfikowane wydanie z 2026-12-10: 1.40.1), Azure CLI,
oraz Docker z uruchomionym demonem. Potrzebujesz subskrypcji platformy Azure oraz uprawnień do zarządzania zasobami,
ich tworzenia i przypisywania ról oraz regionalnego limitu przydziału dla Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Używaj tej samej subskrypcji w obu narzędziach CLI. Poniższe polecenia używają Basza.

## Wdrażanie i weryfikacja

Z katalogu głównego repozytorium:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Sukces:** health 200; lista 200 z **pięcioma** produktami; produkt 1 to Laptop
w cenie 999,99 i zapasie 50; nieznany produkt zwraca 404.
Opisy są dołączone w odpowiedziach; znaczniki czasu mogą się różnić.

Wstępna konfiguracja używa publicznych obrazów hello-world na porcie 80, więc nie próbuje
pobierać nieistniejących obrazów z pustego rejestru. Specyficzne dla usługi moduły Bicep
i pliki parametrów zastępują je zbudowanymi obrazami oraz portami/aplikacjami podczas
`azd deploy`. Główne parametry zachowują nazwy opublikowanych obrazów do późniejszej konfiguracji.

Na potrzeby integracji główne dane wejściowe pozostają `environmentName`, `location`,
`apiGatewayImage`, a `productServiceImage`. Wartości obrazów są przypisane do
`SERVICE_API_GATEWAY_IMAGE_NAME` oraz `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Parametry usługi wykorzystują `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, a `PRODUCT_SERVICE_HOST` dane wyjściowe. Punkt końcowy rejestru
to `AZURE_CONTAINER_REGISTRY_ENDPOINT`; publiczny punkt końcowy weryfikacji to
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` jest wewnętrznym adresem URL HTTPS.
Nie dodano żadnych nowych poświadczeń ani parametrów aprowizacji podawanych przez użytkownika.

## Usługi i sieć

| Usługa | Udostępnione punkty końcowe | Domyślne zasoby |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replik |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replik |

Ingress produktu ma `external: false` i `allowInsecure: false`. Bicep wstrzykuje
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` do bramy. HTTP by
przekierowanie; HTTPS pasuje do skonfigurowanego wejścia. Krótka nazwa DNS musi pasować do
**rzeczywistej nazwy Container App**, a nie logicznego klucza usługi `product-service`.
Nie próbuj wywoływać wewnętrznego URL bezpośrednio ze swojego laptopa.

Brama ma pięciosekundowy limit czasu dla wywołań dotyczących produktów. Brakujące identyfikatory produktów
skutkują kodem 404; błędy transportu/pozostałe błędy zaplecza zwracają 503. Brama
`/health` sprawdza tylko bramę, a nie dostępność zaplecza.
Odpowiedzi nie ujawniają adresów zaplecza ani szczegółów wyjątków. Nieprawidłowy JSON
zwraca 400, zbyt duże ciało żądania JSON zwraca 413, a nieznane trasy zwracają JSON 404.

## Pliki i konfiguracja

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Skalowanie, CPU/pamięć, porty i sondy ustawiane są w `infra/app/*.bicep`. Zmodyfikuj te
pliki i uruchom `azd up`, aby zastosować infrastrukturę i ponownie wdrożyć. W tym przykładzie nie ma
parametru zmiennej środowiskowej `GATEWAY_MAX_REPLICAS`.

Dla zmian tylko w kodzie:

```bash
azd deploy product-service
azd deploy api-gateway
```

Obraz Node używa Node 26 LTS; obraz Python używa Python 3.15, co spełnia
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` wymaganie. Oba działają jako użytkownicy bez uprawnień root i nasłuchują na
`0.0.0.0`. Ingress/sondy używają portu 8080 (gateway) i 8000 (produkt), odpowiednio.
Prywatne pobieranie obrazów korzysta z oddzielnych tożsamości zarządzanych z zakresem ograniczonym do rejestru `AcrPull`,
a nie z haseł administratora rejestru. Konto administratora rejestru jest wyłączone.

Do testów regresji kodu źródłowego używaj lokalnie Pythona 3.15 i Node.js 26.12.1 lub nowszej wersji 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Oczekiwane: sześć testów produktu i osiem testów Node zakończonych powodzeniem. Testy bramy
sprawdzają lokalny backend testowy, w tym przekroczenie limitu czasu, rozłączenie, błąd 500 backendu,
błąd 404, nieprawidłowe identyfikatory, niepoprawny JSON i zbyt duże dane wejściowe. Nie wymagają poświadczeń
Azure. Testy regresyjne z włączoną telemetrią sprawdzają również rzeczywiste zestawy SDK w świeżych
procesach, przechwytując lokalnie ślady zamiast wysyłać je do Azure.
Zobacz [przewodnik dotyczący wersji i testów HTTP](../README.md#versions-and-local-regression-checks)
aby poznać dokładne stabilne wersje, oficjalne źródła i opcjonalne argumenty kompilacji korzystającej z mirrora pakietów.

## Lokalny rozwój z Dockerem

Uruchom z tego katalogu przykładu. Użyj sieci zdefiniowanej przez użytkownika, **nie `localhost`
aby jeden kontener mógł się połączyć z drugim**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Oczekiwane: pięć produktów. HTTP jest używany tylko dla tej lokalnej sieci Docker.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitorowanie

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` otwiera widok portalu; nie przesyła strumieniowo dzienników terminala.
SDK Node musi zostać uruchomione **przed załadowaniem Express i Axios**. Application
Insights 3.17.1 obsługuje testowane środowisko uruchomieniowe Node.js 26.15.0 (zakres jego silnika Node 26
wynosi `^26.12.1`). Zależności npm overrides celowo utrzymują jego eksporter na
`1.0.0-beta.47`, zgodnie z zależnością Azure Monitor 1.21.0, a API OpenTelemetry
na `1.9.1`, w zakresie zgodności równorzędnej SDK 2.x. Eksporter `beta.48` wprowadza zależności SDK 3.x
zależności; dopuszczenie obu generacji API w tym grafie powodowało błędy rejestracji
i dostawcę tracerów no-op. Zachowaj te ograniczenia zgodności, dopóki
aktualizacja SDK nie przejdzie testu regresji włączonej telemetrii.
Nadpisanie instrumentacji HTTP przypina `@opentelemetry/instrumentation-http` do
`0.222.0` aby naprawić [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
To wydanie redaguje znane poufne parametry zapytań, takie jak poświadczenia
podpisanego adresu URL, z zakresów żądań przychodzących. Test regresji telemetrii sprawdza to
redagowanie, zachowując jednocześnie niesensytywne parametry zapytań.

SDK Node zbiera żądania bramy/zależności. Python używa obsługiwanej
`microsoft-opentelemetry` dystrybucji, a nie wycofanego OpenCensus. Zanim zostanie utworzona aplikacja Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
konfiguruje automatyczne instrumentowanie żądań Flask, instrumentowanie obsługiwanych zależności
i dzienniki aplikacji. Zaimportuj `Flask` **po** tym wywołaniu: instrumentor
zastępuje `flask.Flask`, więc wcześniejszy `from flask import Flask`
import pozostawia klasę bez instrumentacji, nawet jeśli dzienniki i zależności HTTP działają.
Dystrybucja odczytuje
`APPLICATIONINSIGHTS_CONNECTION_STRING` ze środowiska, wstrzykniętej jako
sekret usługi Container Apps przez Bicep. Eksporter telemetrii nie jest uruchamiany, gdy ta wartość
jest nieobecna, więc lokalne testy działają offline. Instrumentacja Node i Pythona powinna
propagować standardowy kontekst śledzenia; pozyskiwanie danych przez Azure i korelacja między usługami
nadal wymagają weryfikacji wdrożenia.

Przychodzące spany HTTP SERVER powinny trafiać do `requests`; wychodzące HTTP CLIENT
spany trafiają do `dependencies`. Komunikaty Pythona `logger.info` trafiają do `traces`,
nie `requests`, nawet jeśli ich tekst zawiera „Request”. Komunikaty Gateway `console.log`
pozostają logami stdout; telemetry konsoli nie jest włączona. Próbkowanie i
opóźnienie pozyskiwania oznaczają, że te tabele niekoniecznie mają taką samą liczbę wierszy.
Nieustawiona zmienna środowiska uruchomieniowego `OTEL_SERVICE_NAME` powoduje użycie roli zastępczej, takiej jak
`unknown_service:python3.15`; samo to nie oznacza, że śledzenie żądań jest uszkodzone.
Ta zmienna środowiskowa czasu działania nie jest obecnie wstrzykiwana przez Bicep ani mapowana z azd env.

W Application Insights Logs generuj żądania i sprawdź:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Dla komunikatów aplikacji Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Uwzględnij opóźnienie ingestii i próbkowanie; nie oczekuj dokładnej liczby żądań ani
gwarantowanej latencji. Nie skonfigurowano żadnych niestandardowych alertów ani pulpitów.

## Ćwiczenia praktyczne

### Ćwiczenie 1: Modyfikacja katalogu

**Punkt startowy:** `src/product-service/main.py`.
**Cel:** zweryfikować niezależne wdrożenie usługi.
Zmień zapas Laptopa z 50 na 49 w stałej liście `products`, uruchom
`azd deploy product-service`, a następnie wykonaj żądanie `${GATEWAY_URL}/api/products/1`.

**Kryteria sukcesu / rozwiązanie:** HTTP 200 z `"stock":49`. Przywróć 50 i ponownie wdroż.
**Typowy problem:** edycja bramy zamiast usługi posiadającej katalog.
To zmienia dane źródłowe, nie trwałą bazę zapasów.

### Ćwiczenie 2: Weryfikacja konfiguracji replik

**Punkt startowy:** `infra/app/product-service.bicep`.
**Cel:** zaobserwować zmianę infrastruktury bez zgadywania autoskalowania.
Zmień `minReplicas: 1` na `minReplicas: 2`, uruchom `azd up`, następnie:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Kryteria sukcesu:** minimalna wartość ustawiona na 2, a maksymalna pozostaje 10.
Przywróć minimalną 1 i uruchom ponownie `azd up`.
**Typowy problem:** `azd deploy` samodzielnie nie wprowadza zmian w niepowiązanej współdzielonej
infrastrukturze. Nie ustawiaj `maxReplicas` na zero jako symulacji awarii.
To weryfikuje konfigurację, a nie test obciążeniowy ani gwarantowaną natychmiastową liczbę replik.

### Ćwiczenie 3: Test obsługi niedostępnej usługi lokalnie

**Punkt startowy:** oba lokalne kontenery Docker powyżej działają.
**Cel:** rozróżnić awarię backendu od brakującego produktu.
Zatrzymaj tylko kontener produktu:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Kryteria sukcesu:** podczas zatrzymania brama zwraca 503 z
`"error":"Product service unavailable"`; po restarcie lista zwraca 200.
W razie potrzeby ponów próbę po krótkim opóźnieniu startu.
**Typowy problem:** zatrzymanie bramy testuje inny rodzaj awarii (brak odpowiedzi HTTP).

## Koszty i luki produkcyjne

Domyślne minimalne repliki utrzymują działanie obliczeń. Rejestr i monitorowanie również generują
koszty. Nie ma zweryfikowanej stałej sumy 50 USD/miesiąc: oszacuj regionalne CPU/pamięć,
godziny replik, żądania, rejestr i retencję logów w
[kalkulatorze cen Azure](https://azure.microsoft.com/pricing/calculator/).
Usuwaj zasoby edukacyjne natychmiast.

Prace produkcyjne obejmują uwierzytelnianie/autoryzację, zarządzane tożsamości o ograniczonym zakresie,
trwałe dane, walidację wejścia i/odpowiedzi, weryfikację obserwowalności,
obciążeniowe/i awaryjne, CI/CD, alerty i procedury odzyskiwania. Dodanie obsługującej zamówienia
usługi, kolejki lub bazy danych to odrębne zadanie implementacyjne, a nie ukończone
ćwiczenie ani funkcja już tutaj dostępna.

## Rozwiązywanie problemów i sprzątanie

- **Obraz nie został znaleziony podczas pierwszego provisioningu:** bootstrap powinien używać publicznego obrazu;
  sprawdź domyślne wartości parametru głównego obrazu i mapowania modułów wdrożeniowych.
- **Produkty 503:** sprawdź logi produktu, rewizję obrazu i wstrzyknięty wewnętrzny adres URL HTTPS.
- **404 — nieoczekiwana ścieżka:** API produktu udostępnia tylko odczyt; sprawdź trasę, a nie nieistniejący handler CRUD.
- **Brak telemetrii:** sprawdź parametry połączenia w czasie działania, nie ujawniając ich, i
  uwzględnij opóźnienie w odbieraniu danych. Potwierdź, że zmienna środowiskowa z parametrem połączenia jest
  ustawiona przed uruchomieniem; lokalne uruchomienia celowo pozostawiają telemetrię wyłączoną.
  Uruchom SDK przed zaimportowaniem frameworka i zainstaluj zatwierdzony plik blokady
  przy użyciu `npm ci`; różne generacje API OpenTelemetry mogą po cichu wyłączyć dostawcę
  Node. Same logi śladów nie dowodzą, że instrumentacja żądań Flask działa.

Z tego katalogu przykładu:

```bash
azd down
```

Sprawdź potwierdzenia usunięcia i zweryfikuj usunięcie dedykowanej grupy zasobów.

[Poprzedni: Flask API](../../../../../examples/container-app/simple-flask-api) · [Następny: Aplikacja bazy danych](../../../../../examples/database-app) ·
[Rozwój AI](../../../docs/chapter-02-ai-development/README.md) ·
[Strona kursu](../../../README.md) · [Zgłoś problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->