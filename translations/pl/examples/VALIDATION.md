# Przykładowy rekord walidacji

Data przeglądu: **10 grudnia 2026 r.**. Ten rekord odróżnia lokalne aplikacje
od szkieletów infrastruktury, przykładowych fragmentów lekcji i
projektów zewnętrznych. Udana kompilacja lub test z atrapami nie potwierdzają wdrożenia.

## Plan i punkt odniesienia dla wydania

1. Sprawdź publiczne metadane wydań i obsługiwane/cykle życia środowiska uruchomieniowego.
2. W razie potrzeby zaktualizuj cztery lokalne aplikacje i infrastrukturę retail.
3. Uruchom ukierunkowane testy aplikacji, kompilacje kontenerów, walidację infrastruktury,
   kontrole linków w języku angielskim i rygorystyczną kompilację warsztatu.
4. Przeprowadź odizolowane testy Azure, jeśli pozwalają na to uwierzytelnianie, limity regionalne i dostęp
   do sieci; jawnie odnotuj przeszkody.
5. Przed wysłaniem pull requestu sprawdź diff pod kątem danych uwierzytelniających.

Bieżącym stabilnym wydaniem azd jest
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Kontener deweloperski przypina tę wersję podstawowego interfejsu CLI; `azd:0` tag funkcji to
osobna wersja. Minimalna wersja podstawowa wymagana przez pakiet Foundry **1.37.0**, wynosi
jest to minimum, a nie deklaracja, że jest to najnowsze wydanie.

Wydanie 1.40.2 zachowuje cudzysłowy, ukośniki odwrotne i znaki nowej linii podczas podstawiania w Bicep/i Terraform
zmiennych środowiskowych. Ponownie uruchom `azd pipeline config` dla istniejących potoków
i sprawdź ponownie wygenerowaną obsługę zmiennych. Obsługa dostawcy rozszerzeń w
`azd infra generate` jest **w wersji zapoznawczej**, i nie jest wymagana w tych przykładach.

| Zależność | Sprawdzone bieżące wydanie | Źródło nadrzędne |
|---|---|---|
| Python | 3.15.3 w testowanych obrazach aplikacji | [Pobieranie Python](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Wydania Node.js](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Dystrybucja Microsoft OpenTelemetry | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Metadane rejestru nie dowodzą, że instalacja się powiodła. Pierwsza instalacja zależności korzystała z
indeksu, w którym brakowało nowszych wersji OpenAI. Publiczny PyPI wymieniał wersję 3.66.0, ale punkt końcowy
pobierania metadanych/pakietu wheel nie przeszedł uzgadniania TLS z hosta walidacyjnego.
Ten sam **oficjalny tag wydania GitHub 3.66.0** został pomyślnie zainstalowany i przeszedł
`pip check`, sześć regresji z atrapami i testowanie wnioskowania na żywo. Nie wyłączono kontroli
certyfikatów. Standardowa ścieżka instalacji z PyPI nadal zależy od dostępu
sieci do CDN pakietów.

## Macierz aplikacji i infrastruktury

| Przykład | Zakres | Status walidacji |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Aplikacja CRUD działająca w pamięci | Obraz Python 3.15 AMD64, ukierunkowane testy regresyjne CRUD, rzeczywiste lokalne i wdrożone żądania HTTP CRUD, spójność zależności, Bicep, podgląd azd i pełne wdrożenie w Azure — wszystko zaliczone |
| [Mikrousługi](../../../examples/container-app/microservices) | Brama i tylko do odczytu API produktów | Obrazy Node 26/i Python 3.15, ukierunkowane testy regresyjne, rzeczywista obsługa błędów HTTP/i odzyskiwania, Bicep, podglądy Azure/wdrożenia, rzeczywiste przyjmowanie żądań serwera i trzy skorelowane operacje między usługami — wszystko zaliczone |
| [Baza danych](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 testów regresyjnych kontenera, natywny ODBC 18, Gunicorn bez uprawnień administratora, schemat/Bicep, podgląd Azure i wdrożenie w West US 3 — wszystko zaliczone. Dwa uruchomienia inicjalizacji, weryfikacja pięciu utrwalonych produktów i poprawnej tożsamości SQL z nowego połączenia oraz rzeczywiste odczyty HTTP z użyciem tożsamości zarządzanej — wszystko zaliczone |
| [Chat](../../../examples/azure-openai-chat) | Lokalny interfejs CLI, projekt Foundry bez hasła/modelu | Sześć testów regresyjnych, spójność zależności, Bicep, walidacja szablonu Azure, podgląd azd 1.40.2/pakietu/inicjowanie obsługi, wnioskowanie na żywo i historia konwersacji — wszystko zaliczone |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastruktura i przykładowe szablony hello-world | Standardowe/wdrożenie w pojedynczym regionie West US 3 i oba testy HTTP szablonów zaliczone. Dalsze prace: 11 testów regresyjnych prywatności/odpowiedzi modelu/i rzeczywiste wnioskowanie/embeddingów — zaliczone; kompletne inicjowanie obsługi w wielu regionach nadal jest zablokowane, jak opisano poniżej |

Domyślny model chat `gpt-6.1-sol` (`2026-09-29`) oraz domyślny model zapasów retail
`gpt-5.4-mini` (`2026-03-17`) były wymienione w `GenerallyAvailable` katalogu East US 2. Osadzanie danych retail korzysta z
wersji `text-embedding-3-small` , a nie z przestarzałego modelu osadzania `1`Ada
. To obserwacja dotycząca konkretnego momentu, a nie gwarancja dostępności
w każdym regionie lub subskrypcji. Sprawdź każdy region niezależnie i wyklucz
przestarzałe oraz/wycofane wersje przed inicjowaniem obsługi.

Nowe dedykowane konto Foundry/i projekt/modelu zostały pomyślnie zainicjowane. Rzeczywiste
wnioskowanie v1 bez hasła zwróciło żądane słowo i zgłosiło użycie 31 tokenów;
drugie żądanie prawidłowo wykorzystało kontekst poprzedniej konwersacji. Konto zgłasza
`disableLocalAuth: true`. Nie pobrano ani nie zapisano żadnego klucza API.

Test retail pokazuje, dlaczego pomyślna walidacja ARM i dostępny limit modelu nie są
rezerwacją pojemności: Azure Search w East US 2 zwrócił `InsufficientResourcesAvailable`.
Sprawdzono nieudaną operację. Za wyraźną zgodą użytkownika osobny test
standardowego wdrożenia w pojedynczym regionie West US 3/zakończył się powodzeniem. Sprawdzono punkty końcowe szablonów zastępczych obu testów, a zasób Azure Search w pełnej ponowionej próbie
zgłosił pomyślne inicjowanie obsługi w warstwie standardowej. Te początkowe testy nie
weryfikowały wdrażania w wielu regionach, wnioskowania
embeddingów zapasów ani działającej/aplikacji agenta. Dalsze testy opisane poniżej dodają rzeczywiste wywołania zapasów i embeddingów,
ale nie potwierdzają działania aplikacji agenta.
Pełna bramka modeli domyślnych wykryła również rzeczywiste błędy konfiguracji: bieżący

model zapasów nie był dostępny w West US 2, a wybrana regionalna jednostka SKU modelu embeddingów
nie była dostępna w France Central. Teraz wartości domyślne korzystają z West US 3 dla zapasów i
z
`GlobalStandard` dla embeddingów. Wszystkie cztery domyślne modele/wersje,/jednostki SKU i łączne kontrole limitów
przechodzą w trzech skonfigurowanych regionach. Przetwarzanie globalne nie
oznacza rezydencji danych w regionie konta.

Aktualizacja telemetrii zmienia zachowanie, a nie tylko podnosi wersje zależności: zestawy SDK muszą zostać uruchomione
przed zaimportowaniem ich platform webowych. Graf zależności przechodnich OpenTelemetry dla Node
wymagał również udokumentowanych, zgodnych nadpisań API/eksportera; bezrefleksyjne łączenie
generacji dostawców powodowało, że śledzenie nie działało. Rzeczywiste testy regresyjne śladów SDK obejmują teraz
ten przypadek, a przebudowane obrazy Azure emitowały ślady serwera obu usług ze wspólnymi
identyfikatorami operacji. Prosty przykład Flask zapisuje dane wyłącznie do stdout; zasób Insights
nie instrumentuje automatycznie tej aplikacji.

Test w chmurze SQL wykrył dwa błędy, których nie ujawniły odczyty z atrapami. Użytkownik
bazy danych musi być mapowany na identyfikator klienta **tożsamości zarządzanej,**, a połączenie ODBC
musi obsługiwać pojedynczą transakcję z jawnym zatwierdzeniem. Zagnieżdżona transakcja wcześniej
`BEGIN TRANSACTION` rejestrowała sukces bez utrwalania schematu,
wierszy początkowych ani użytkownika. Testy regresyjne stanu obejmują teraz zatwierdzanie i wycofywanie transakcji.
Przebudowany obraz dwukrotnie wykonał inicjalizację; następnie nowe połączenie administratora
potwierdziło dokładnie pięć utrwalonych wierszy i użytkownika SQL o identyfikatorze klienta. Aplikacja
wdrożona w chmurze, korzystając ze swojej tożsamości zarządzanej, zwróciła oczekiwaną odpowiedź kontroli kondycji, pięć
produktów z dokładnymi polami JSON i cenami, zgodne szczegóły produktu oraz
prawidłowy kod 404 dla brakującego produktu. Włączono uwierzytelnianie SQL wyłącznie przez Entra, a
uwierzytelnianie administratora rejestru wyłączono.

Pierwszy region SQL zwrócił `ProvisioningDisabled`; ponowiona próba w West US 3, zatwierdzona jawnie,
powiodła się. Adres serwera proxy HTTPS hosta walidacyjnego różnił się również od adresu połączenia SQL. Do inicjalizacji dopuszczono wyłącznie dokładny adres klienta zaobserwowany przez SQL; nie opublikowano tokenu, adresu ani surowego błędu połączenia.
Dedykowane zasoby Foundry pozostawiono na prośbę użytkownika; mogą nadal generować opłaty. Autoryzowano i wysłano żądanie usunięcia pozostałych sześciu testowych grup zasobów. Potwierdzono, że wszystkie sześć pierwotnych grup tymczasowych już nie istnieje, w tym wcześniej oczekująca grupa mikrousług. Dodatkowe zasoby retail początkowo pozostawiono do przeglądu; ich osobno zatwierdzone
usunięcie zostało teraz zakończone, a brak grupy zweryfikowano. Potwierdzono również brak nieużywanej grupy rezerwowej. Dedykowane zasoby Foundry dla chat
pozostają zachowane. Nie objęto działaniami żadnych niezwiązanych grup zasobów.

Dedykowane zasoby Foundry zachowano na prośbę użytkownika i mogą
nadal generować opłaty. Autoryzowano i zlecono usunięcie wszystkich sześciu pozostałych testowych grup zasobów.
Potwierdzono już brak wszystkich sześciu pierwotnych grup tymczasowych,
w tym wcześniej oczekującej grupy mikrousług. Zasoby retail z dalszych testów
początkowo pozostawiono do przeglądu; ich osobno zatwierdzone
usunięcie zostało zakończone, a brak grupy zweryfikowano. Potwierdzono również brak nieużywanej
grupy rezerwowej. Dedykowane zasoby Foundry dla chat
pozostają zachowane. Nie objęto działaniami żadnych niezwiązanych grup zasobów.

## Dalsze testy i bezpieczne plany wdrożenia

Dalsze testy korzystają z wygenerowanego tekstu testowego i czystego, publicznego kodu źródłowego, a nie z prywatnych danych
aplikacji. Publiczne dowody obejmują wersje pakietów, publiczne identyfikatory commitów,
kontrole i wyniki; nie obejmują danych uwierzytelniających, prywatnych punktów końcowych, identyfikatorów kont i
zasobów, surowych zrzutów środowiska, tekstu modelu ani wartości wektorów.

Kompilacje i testy lokalne są oddzielone od wdrożeń w chmurze. Pięć poniższych zewnętrznych
planów wdrożenia **nie zostało wykonanych ani zatwierdzonych do inicjowania obsługi**; każdy
wymaga ponownego sprawdzenia dostępności usług, limitów, uprawnień i prywatności.

### Rzeczywiste wywołania zapasów retail i embeddingów

W odizolowanej próbie wieloregionowej utworzono wdrożenie modelu zapasów w West US 3
oraz wdrożenie modelu embeddingów w France Central. Model zapasów prawidłowo
odpowiedział na wymyślone pytanie o produkt/SKU, zwracając kompletną odpowiedź i dodatnie
zużycie tokenów. Model embeddingów zwrócił dwa unikatowo indeksowane, skończone i niezerowe
wektory o **1536 wymiarach**, oraz dodatnie użycie. Oba wywołania korzystały z krótkotrwałych tokenów
Entra przechowywanych w pamięci procesu; nie pobrano żadnego klucza API.

Szkielet w standardowej warstwie East US 2 nadal napotykał błąd braku pojemności Azure Search po
pomyślnej walidacji ARM i podglądzie ograniczonym do tworzenia. Zatwierdzona jawnie
rezerwowa próba w West US 3 została następnie zablokowana ograniczeniem po stronie usługi;
nie utworzono grupy rezerwowej. Wstrzymano kolejne próby inicjowania obsługi. Zespół pomocy technicznej Azure
musi rozwiązać to ograniczenie; zmiana tożsamości, regionów lub interfejsów API
nie jest obejściem problemu.

Na prośbę użytkownika anulowano obie pierwotne orkiestracje ARM i
potwierdzono ich anulowanie `Canceled`. Zasoby utworzone podczas dalszych testów początkowo pozostawiono
do przeglądu. Użytkownik później zatwierdził usunięcie wyłącznie pozostałej
grupy walidacyjnej retail i wyraźnie postanowił zachować dedykowaną grupę Foundry dla chat.
Usuwanie zasobów retail zakończono, a późniejsze jawne sprawdzenie potwierdza
brak grupy. Zachowana grupa Foundry nadal istnieje; sprawdzono również wszystkie sześć pierwotnych
grup tymczasowych i nieużywaną grupę rezerwową — żadna z nich już nie istnieje.
Końcowe sprawdzenie miało wyłącznie charakter odczytu: nie ponowiono usuwania, nie usunięto trwale żadnych elementów
miękko usuniętych i nie podjęto dodatkowych prób inicjowania obsługi. Zachowane zasoby Foundry
mogą nadal generować opłaty; rozliczenia za usunięte zasoby mogą pojawić się z opóźnieniem.

Utworzenie nowego podstawowego/konta oceniającego i kompletnego szkieletu wieloregionowego nadal nie zostało
**certyfikowane**. Nie objęto działaniami wdrożenia Foundry dla chat, które pozostawiono.

Wielokrotnego użytku [syntetyczny program kontroli poprawności](../../../examples/retail-multiagent-arm-template/verify_inference.py)
wymaga wszystkich czterech wdrożeń i kończy się niepowodzeniem, jeśli któregoś brakuje. Testy odpowiedzi,
struktury embeddingów, docelowego adresu HTTPS, odmowy przekierowań i redagowania błędów
są objęte zestawem testów retail. Sukces HTTP bez oczekiwanego, kompletnego
tekstu, dodatniego użycia lub wymaganej struktury wektora nie oznacza zaliczenia.

### Pełna kompilacja obrazu kontenera deweloperskiego

Pełny obraz funkcji kompiluje się pomyślnie w systemie **Python 3.15 Bookworm**. Próba z
Trixie ujawniła dwa błędy konfiguracji: funkcja Docker wymagała
wyboru Docker CE (`moby: false`), a pakiet Azure CLI z tej dystrybucji miał
uszkodzone `monitor` importy. Bookworm instaluje pakiet Azure CLI firmy Microsoft `rdbms` we własnym środowisku Python; CLI i aplikacja nie muszą
korzystać z tej samej wersji interpretera. Zmieniono również sposób instalacji opcjonalnych
pakietów Node, aby uniknąć niepotrzebnej, zawodzącej ścieżki rejestru npm.
Ukończony obraz

zgłasza wersję Python aplikacji
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
3.15.2, wersję Azure CLI **3.15.2**, 2.94.1 **2.94.1**, oraz wersję
pakietu Python używanego przez CLI: 3.14.10. Wersja poprawkowa Python w obrazie **3.14.10**. kontenera deweloperskiego różni się od
osobno testowanych obrazów aplikacji 3.15.3; zgodny tag wersji pomocniczej
nie oznacza identycznej wersji poprawkowej.

Domyślne **polecenie post-create nadal kończy się niepowodzeniem z powodu uzgadniania TLS serwera plików
publicznego PyPI w tej sieci walidacyjnej.**. Po wybraniu jawnie
publicznego, zweryfikowanego certyfikatem serwera lustrzanego, polecenie post-create i rygorystyczna kompilacja warsztatu
zakończone są pomyślnie. W tym przebiegu `az monitor --help`pomoc MySQL i rzeczywista kompilacja Bicep
również kończą się pomyślnie. Serwer lustrzany jest opcjonalny i nie został wbudowany w konfigurację domyślną; zobacz
przewodnik [po kontenerze deweloperskim](../docs/chapter-01-foundation/dev-containers.md).
. Nie wyłączono weryfikacji certyfikatów.

Kompilacje korzystały z wyeksportowanej, publicznej kopii projektu bez stanu/chmury Git, profili użytkownika,
agentów SSH, uwierzytelniania rejestru, prywatnych plików środowiska ani zamontowanego
gniazda Docker hosta. Nie uruchomiono kontenera z podwyższonymi uprawnieniami. Instalacja funkcji Docker
i narzędzia klienta zostały objęte testami; działanie uprzywilejowanego demona Docker-in-Docker oraz
interaktywne uruchamianie VS Code/i Codespaces **nie zostały** certyfikowane w ramach tych kontroli.

### Piny zewnętrznych źródeł i zakres walidacji

Dalsze testy zewnętrzne korzystają z dokładnie tych publicznych commitów, a nie ze zmiennej gałęzi.
Mianownikiem jest **20 wdrażalnych jednostek aplikacji**: oddzielnie zadeklarowane
usługi liczą się osobno, natomiast połączony obraz API/i frontendu liczy się raz.
Kompilacja źródeł, tworzenie obrazu kontenera, lokalny test HTTP i wdrożenie na platformie Azure
to różne poziomy dowodów; żaden nie zastępuje kolejnego.

| Zewnętrzne repozytorium | Zarchiwizowane | Jednostki | Przypięty publiczny commit |
|---|---|---:|---|
| todo-nodejs-mongo | Tak | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Tak | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Tak | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Tak | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nie | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nie | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nie | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nie | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Tak | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nie | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Zarchiwizowane źródła pozostają odniesieniami historycznymi niezależnie od tego, czy kompilacja
kończy się powodzeniem. Poniższe pięć planów dotyczy wyłącznie utrzymywanych repozytoriów i nie
upoważnia do uruchamiania zasobów w chmurze ani do wprowadzania zmian w ich kodzie źródłowym.

**Ukończono jedenaście z 20 kontroli na poziomie jednostek:** cztery obrazy kontenerów, dwa interfejsy API C# API
kompilacje wydań i kompilacje pięciu modułów Java/testy (siedem testów zakończyło się powodzeniem).
Tylko obraz Go używał domyślnej ścieżki pakietów; pozostałe trzy pomyślnie zbudowane
obrazy używały jawnie wskazanego publicznego mirrora Pythona. Oba interfejsy API C# wymagały
alternatywnego oficjalnego punktu końcowego NuGet v2. To nie są pomyślne testy całej aplikacji
ani wdrożenia na platformie Azure. Wynik Search dotyczy obrazu backendu, a nie
pakowania frontendu ani haków wdrożeniowych.

Pozostałych **dziewięciu jednostek nie udało się ukończyć**. Domyślne pobieranie Pythona nie powiodło się z powodu problemów TLS certyfikatu
publicznego pliku; npm nadal zgłaszał wewnętrzne błędy instalacji lub błędy TLS
przy włączonej weryfikacji certyfikatów i wybranym TLS 1.2. Kod wyjścia npm równy
zero nie został uznany za sukces, gdy brakowało wymaganych narzędzi kompilacyjnych.
Zarchiwizowane API todo w Pythonie ma też niezależny problem z zależnościami testowymi:
w zadeklarowanym pliku requirements brakuje `httpx`, dlatego zbieranie testów nie powiodło się, zanim wykonano jakikolwiek
test lub operację na bazie danych.

### Zewnętrzne dowody kompilacji na poziomie jednostek

Poniższe ścieżki źródłowe są względne względem przypiętych publicznych repozytoriów. Polecenia
dla poszczególnych języków uruchamiano w tymczasowych kontenerach Linux, we wskazanych katalogach;
polecenia Java uruchamiano z katalogu głównego repozytorium. Wiersze dotyczące obrazów odnoszą się do
`docker build -f Dockerfile .` z podanego publicznego kontekstu, przy użyciu konfiguracji klienta Docker bez uwierzytelniania i bez montowania jego gniazda w
kontenerze. Nie zmieniono kodu aplikacji źródłowej. Kopie plików Dockerfile dla Pythona obejmowały
wyłącznie dostosowanie transportu pakietów.
Wersje bazowe SDK
i runtime zadeklarowane przez źródła zewnętrzne/zostały przetestowane, a nie/zmodernizowane ani certyfikowane pod kątem aktualnej lokalnej wersji bazowej tego kursu.
Źródła zewnętrzne

| Jednostka | Ścieżka źródłowa | Polecenie i wynik |
|---|---|---|
| Aplikacja webowa todo w Node | `src/web` | `npm ci --include=dev`: kod wyjścia 0 z wewnętrznym błędem npm w procedurze obsługi wyjścia; `npm run build`: kod wyjścia 127, brak `tsc` |
| API todo w Node | `src/api` | Ten sam wynik instalacji; `npm run build`: kod wyjścia 127, brak prebuild `eslint` |
| API C# SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` oraz `dotnet build Todo.Api.csproj -c Release --no-restore`: oba kody wyjścia 0, dwa ostrzeżenia dotyczące wartości null |
| Aplikacja webowa C# SQL | `src/web` | `npm ci --include=dev`: kod wyjścia 0 z wewnętrznym błędem; `npm run build`: kod wyjścia 127, brak `tsc` |
| API Function w C# To samo przywracanie z jawną konfiguracją: kod wyjścia 0; | `src/api` | : kod wyjścia 0, w tym przywracanie wygenerowanego WorkerExtensions `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`Aplikacja webowa Function w C |
| : kod wyjścia 0 z wewnętrznym błędem;# : kod wyjścia 127, brak | `src/web` | `npm ci --include=dev`API todo w Pythonie `npm run build`Domyślna kompilacja Docker nie powiodła się z powodu TLS PyPI. Kompilacja z użyciem mirrora `tsc` |
| : kod wyjścia 0; | `src/api` | : kod wyjścia 4 podczas importu, brak `pip install -r requirements.txt -r requirements-test.txt`. Nie udało się pomyślnie zbudować obrazu z użyciem mirrora `pytest -s -q tests`Aplikacja webowa todo w Pythonie `httpx`: kod wyjścia 0 z wewnętrznym błędem; |
| : kod wyjścia 127, brak | `src/web` | `npm ci --include=dev`Store w Node `npm run build`Kompilacja Dockerfile: kod wyjścia 1 w `tsc` |
| ; brak obrazu | `node-service` | Store w Pythonie `npm install`Kompilacja kopii Dockerfile z użyciem mirrora: kod wyjścia 0 |
| Store w Go | `python-service` | Domyślna kompilacja Dockerfile: kod wyjścia 0; lokalny test bez dostępu do sieci |
| zwrócił oczekiwaną standardową odpowiedź | `go-service` | Połączony obraz AI Chat `GET /inventory?id=smoke` Kompilacja kopii Dockerfile z użyciem mirrora: kod wyjścia 1 w konfiguracji APT NodeSource |
| po zależnościach Pythona. Oddzielna instalacja pnpm nie powiodła się z powodu rygorystycznej weryfikacji TLS; nie dotarto do kompilacji frontendu | `src` | Połączony obraz AI Agents/Ten sam etap kompilacji obrazu i błędy instalacji pnpm; nie dotarto do kompilacji frontendu |
| Obraz backendu Search | `src` | Kompilacja kopii Dockerfile z użyciem mirrora: kod wyjścia 0; nie uruchomiono frontendu, testów, haków ani testu działania w chmurze |
| Obraz API Contoso Chat | `app/backend` | Kompilacja kopii Dockerfile z użyciem mirrora: kod wyjścia 0; nie przeprowadzono ewaluacji wnioskowania |
| Brama API Java | `src/api` | : kod wyjścia 0, cztery testy/Klienci Java |
| To samo polecenie Maven z | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: kod wyjścia 0, jeden test |
| Weterynarze Java | `src/spring-petclinic-customers-service` | To samo polecenie Maven z `-pl spring-petclinic-customers-service`: kod wyjścia 0, jeden test |
| Wizyty Java | `src/spring-petclinic-vets-service` | To samo polecenie Maven z `-pl spring-petclinic-vets-service`: kod wyjścia 0, jeden test |
| Agent czatu Java | `src/spring-petclinic-visits-service` | To samo polecenie Maven z `-pl spring-petclinic-visits-service`: kod wyjścia 0; nie zgłoszono testów ani nie wywołano modelu |
| Pięć frontendów todo | `src/spring-petclinic-chat-agent` | interfejsy API, których kompilacja npm się nie powiodła, używały `-pl spring-petclinic-chat-agent`z |

i nadal włączoną rygorystyczną weryfikacją SSL. Wspólna/próba dotycząca dwóch szybkich przykładów AI zakończyła się kodem 1 z powodu alertu uzgadniania TLS. Kontrole składni i ukończone
`npm ci --include=dev` instalacje zależności nie są uznawane za pomyślne kompilacje aplikacji. `NODE_OPTIONS=--tls-max-v1.2` Alternatywnym źródłem Pythona był
, wybrane jawnie za pomocą `npm install -g pnpm@10.6.0` w czystych środowiskach kompilacji, nigdy jako stałe ustawienie hosta.
Weryfikacja certyfikatów pozostała włączona. Publiczny mirror to odrębna
decyzja dotycząca zaufania do źródła pakietów, a nie sposób na przesyłanie prywatnych zależności lub

danych aplikacji; we własnej pracy korzystaj ze źródła zatwierdzonego przez organizację.
`https://pypi.tuna.tsinghua.edu.cn/simple`Obie kompilacje C
`--index-url` używały kontenerów z zestawem SDK .NET 8 i tymczasowego
którego lista źródeł pakietów zawierała wyłącznie
Kompilacja Function jawnie przekazała też to źródło podczas przywracania wygenerowanego
WorkerExtensions. Te tymczasowe ustawienia nie zostały zatwierdzone w repozytorium źródłowym.

Pomyślna kompilacja zarchiwizowanych źródeł nie stanowi potwierdzenia obsługi środowiska uruchomieniowego.# Nie uruchamiano zewnętrznych haków AZD, wdrożeń w chmurze, wywołań modeli, modyfikacji współdzielonych baz danych `/workspace/NuGet.Config`
ani uprzywilejowanych testów środowiska uruchomieniowego. Kompilacja Java `https://www.nuget.org/api/v2/`.
i testy nie potwierdzają poprawności jego
obrazów kontenerów ani usług. Test HTTP Go to jedyny tutaj zewnętrzny test działania usługi; pozostałe pomyślne kontrole to wyłącznie
kompilacje

i testy.
Zewnętrzny plan wdrożenia: Container Apps Store API/Użyj nowej, dedykowanej grupy w osobnym, zatwierdzonym regionie. Konfiguracja bazowa wymaga
prywatnego rejestru, jednego środowiska Container Apps, trzech usług, Log Analytics,
Application Insights, bazy danych Cosmos DB/dla kontenera bazy zamówień i stanu Dapr.

### Kontener Cosmos ma maksymalną wartość skalowania automatycznego wynoszącą 4000 RU

s. Na potrzeby pierwszego testu wyłącz opcjonalne API
Management, zamiast akceptować jego domyślne ustawienie Bicep.
Przed udostępnieniem zasobów rozwiąż problem parametrów nazwy użytkownika i/hasła rejestru oraz komponentu stanu opartego na kluczu Cosmos. Preferuj pobieranie z rejestru przez tożsamość zarządzaną o ograniczonym zakresie i obsługiwany dostęp do stanu Dapr oparty na Entra. Nie zapisuj danych uwierzytelniających w pliku
parametrów ani po cichu nie modyfikuj zewnętrznego szablonu, twierdząc, że został zweryfikowany./Ten plan wymaga osobno sprawdzonej konfiguracji niewymagającej hasła przed zatwierdzeniem.
Następnie zbuduj

i wypchnij trzy obrazy, sprawdź zatwierdzony szablon i podgląd,/wdrożenie i przetestuj
, a także jawnie zatwierdzone syntetyczne
zapisy
i odczyty zamówień. Pozostaw wszystkie zasoby do czasu weryfikacji przez użytkownika; usuń wyłącznie tę konkretną
dedykowaną grupę po uzyskaniu osobnej zgody na czyszczenie.
Zewnętrzny plan wdrożenia: szybki przykład AI Chat/Użyj nowej grupy i projektu AI, a nie zachowanego projektu kursowego. Konfiguracja bazowa
źródła nadrzędnego obejmuje konto AI `/`, `/inventory?id=smoke`i projekt oraz wdrożenie czatu, Storage, rejestr,
monitorowanie, środowisko Container Apps,/aplikację, tożsamość obciążenia i przypisania ról.
Search jest opcjonalny i domyślnie wyłączony. Sprawdź wersję modelu źródła

### nadrzędnego,

jego
pojemność/w aktualnym katalogu regionalnym, zamiast zakładać, że wartości domyślne nadal są odpowiednie.
Przed uruchomieniem sprawdź/walidację środowiska i
skrypty./Potwierdź region, limit przydziału modelu, uprawnienia do przypisywania ról i dostęp obciążenia bez kluczy; pozostaw rejestrowanie treści GenAI wyłączone. Po walidacji szablonu,/podglądzie i jawnym zatwierdzeniu wdrożenia przetestuj główny adres URL interfejsu i
syntetyczne
żądanie z kompletnym wynikiem. Zachowaj nowe zasoby do czasu

weryfikacji; czyszczenie wymaga zgody dotyczącej dokładnej grupy, z uwzględnieniem zachowania usuwania miękkiego. `preup` Zewnętrzny plan wdrożenia: szybki przykład AI Agents `postdeploy` Użyj innej, nowej grupy
`azd up`i projektu w regionie dozwolonym przez przypięty plik Bicep
, lub
, z uwzględnieniem aktualnej/dostępności
modelu dla agentów. Konfiguracja bazowa obejmuje konto AI `/chat` i projekt, model,
Storage, rejestr, monitorowanie, jedno środowisko Container Apps,

### aplikację, tożsamość obciążenia

i przypisania ról. Opcjonalne Search i embeddings są domyślnie wyłączone./Ustawienia modelu w pliku parametrów i rezerwowym wariancie Bicep różnią się; rozstrzygnij to jawnie.
(`eastus`, `eastus2`, `swedencentral`, `westus`Sprawdź wszystkie haki AZD, wyłącz śledzenie treści wiadomości, zweryfikuj wybrany `westus3`)model,
wersję,/jednostkę SKU/i pojemność oraz przygotuj podgląd obejmujący wyłącznie tworzenie zasobów przed zatwierdzeniem.
Następnie udostępnij zasoby,/wdrożenie z użyciem sprawdzonego
przepływu, przetestuj
, a następnie wypróbuj

punkt końcowy przykładu, używając danych syntetycznych. Ewaluacja agentów lub
przepływy red team to oddzielne, płatne operacje, a nie automatyczne testy/działania. Zachowaj zasoby i wszelkie syntetyczne dane testowe do czasu weryfikacji; czyszczenie/wymaga osobnego upoważnienia dotyczącego dokładnej grupy./Zewnętrzny plan wdrożenia: demonstracja Search + OpenAI
Najpierw wybierz docelowe środowisko hostingu: domyślne ustawienia Bicep przypiętej wersji wskazują App Service z planem/B1, mimo że w README wspomniano Container Apps. Początkowy plan obejmuje jeden `azd up` nowy plan B1, `/`aplikację Web App, usługę Basic Search, wdrożenia czatu OpenAI
i embeddings, Storage oraz `/agent` monitorowanie. Pozostaw opcjonalne Speech, historię Cosmos, ewaluację i pobieranie danych z chmury
wyłączone. Jawnie wybierz aktualne nazwy modeli, wersje, nazwy wdrożeń, jednostki SKU i
pojemności; podstawienia w środowisku nie są zweryfikowanymi wartościami domyślnymi wdrożenia.
Sprawdź haki AZD i sposób indeksowania, używaj wyłącznie wygenerowanych dokumentów i potwierdź

### role Entra zapewniające aplikacji dostęp do Search,

OpenAI
i Storage. Po sprawdzeniu regionu,
walidacji,/podglądzie i zatwierdzeniu wdrożenia uruchom sprawdzony/, zweryfikuj
i sprawdź syntetyczną
odpowiedź z oczekiwanymi cytowaniami. Nigdy nie umieszczaj
prywatnych dokumentów w katalogu danych początkowych. Search może generować opłaty nawet

po przerwanym wdrożeniu. Zachowaj dedykowaną grupę do weryfikacji, a później
złóż wniosek o zgodę na czyszczenie dokładnie określonego zakresu./Zewnętrzny plan wdrożenia: Java w Container Apps/Użyj nowej, dedykowanej grupy w regionie dozwolonym przez repozytorium źródłowe. Konfiguracja bazowa obejmuje
rejestr, tożsamości, sieć VNet,/podsieć, środowisko Container Apps, trzy zarządzane `azd up`komponenty Java, pięć usług aplikacji, serwer MySQL Flexible Server,
`/`bazę danych, monitorowanie i `/chat` OpenAI. Domyślne ustawienia bazy danych to Burstable B1ms, 20 GB, siedmiodniowa kopia zapasowa i brak wysokiej dostępności.
Przed wyborem konfiguracji wdrożenia sprawdź starszą wartość domyślną embeddings oraz datowane obrazy pod kątem aktualnego cyklu życia
i obsługi obrazów.
Najpierw rozstrzygnij też drugą rozbieżność: parametry wskazują datowane, gotowe obrazy MCR,

### podczas gdy

opisuje kompilację ze źródeł, a jego niestandardowy
przepływ pracy/jedynie udostępnia zasoby. Jawnie wybierz obrazy gotowe lub budowane ze źródeł; żadna z tych
ścieżek nie jest potwierdzona kompilacją Maven. Przed zatwierdzeniem rozwiąż też kwestię inicjalizacji hasła administratora/i szeroko zakrojonej reguły zapory bazy danych dla usług Azure.
Użyj nowej, dedykowanej grupy w regionie dozwolonym przez repozytorium źródłowe. Konfiguracja bazowa obejmuje
rejestr, tożsamości, sieć VNet
i podsieć, środowisko Container Apps, trzy zarządzane komponenty Java, pięć usług aplikacji, bazę danych MySQL Flexible Server, monitorowanie i OpenAI.

Domyślne ustawienia bazy danych to Burstable B1ms, 20 GB, siedmiodniowa kopia zapasowa i brak wysokiej dostępności.
Przed wyborem konfiguracji wdrożenia sprawdź starszą wartość domyślną embeddings oraz datowane obrazy pod kątem aktualnego cyklu życia `azure.yaml` i obsługi obrazów. `up` Najpierw rozstrzygnij też drugą rozbieżność: parametry wskazują datowane, gotowe obrazy MCR,
podczas gdy
opisuje kompilację ze źródeł, a jego niestandardowy
przepływ pracy jedynie udostępnia zasoby. Jawnie wybierz obrazy gotowe lub budowane ze źródeł; żadna z tych ścieżek nie jest potwierdzona kompilacją Maven. Przed zatwierdzeniem rozwiąż też kwestię inicjalizacji hasła administratora i szeroko zakrojonej reguły zapory bazy danych dla usług Azure.
Preferuj dostęp inicjujący do bazy danych bez hasła/tam, gdzie jest obsługiwany; ten plan nie zezwala na plik z hasłem
ani wiersz poleceń zawierający sekret. Po podjęciu tych
decyzji przejrzyj hooki, zweryfikuj/podgląd, wdroż wybraną ścieżkę obrazu i
przetestuj bramę oraz tylko do odczytu trasy Petclinic. Syntetyczne wywołanie agenta czatu to
osobny test modelu. Zachowaj wszystko do wglądu; późniejsze porządki muszą być
ograniczone do konkretnie autoryzowanej grupy, a nie do ponownie użytych zasobów zewnętrznych.

## Granice dokumentacji i zakres testów

Istniejący zestaw testów jednostkowych modułu sprawdzającego linki przechodzi, a rygorystyczna kompilacja warsztatu MkDocs
przechodzi po przywróceniu `requirements-dev.txt` w izolowanym środowisku.
Końcowe sprawdzenie angielskiej wersji offline wykazuje **67 plików, 725 lokalnych linków i zero błędów**;
272 zewnętrzne adresy URL są zinwentaryzowane, a nie pobrane.

Angielskie rozdziały zawierają fragmenty Bicep/YAML/i Pythona do integracji, instrukcje ręczne
oraz niezależnie utrzymywane szablony zewnętrzne. Nie są one **wszystkie
samodzielnymi, uruchamialnymi aplikacjami**. Nie wykonuj każdego bloku kodu jako skryptu
ani nie przedstawiaj zewnętrznych projektów jako zweryfikowanych w tych lokalnych testach. Istniejące, datowane na
listopad recenzje pozostają historycznymi dowodami, a nie testami wykonanymi ponownie w grudniu.

W początkowym audycie inwentaryzacja bloków kodu w głównym pliku README, angielskich rozdziałach,
zasobach i warsztacie wykazała **42 bloki kodu w Pythonie**, wszystkie możliwe do sparsowania przez Pythona 3.13 za pomocą
`ast.parse`. Sprawdza to
wyłącznie składnię, a nie importy, zgodność usług, brakujący kod aplikacji w otoczeniu, dane uwierzytelniające ani zachowanie podczas działania. Ta sama inwentaryzacja obejmuje 105
fragmentów Bicep, 59 bloków YAML i 474 zwykłe bloki Bash; nie wykonywano ich masowo.
Skrypty konfiguracyjne Bash
dla środowiska Retail/oraz skrypt konfiguracyjny PowerShell przechodzą sprawdzanie składni.
Początkowy audyt nie obejmował kompleksowej kompilacji obrazu dev-container/ani jego funkcji;
wyniki dalszych testów rozróżniają kompilację obrazu od działania narzędzi i wykonania po utworzeniu
środowiska.

Wygenerowane pliki `translations/` oraz `translated_images/` nie są edytowane.
Dane uwierzytelniające, zrzuty środowiska, identyfikatory kont ani ciągi
połączeń nie powinny znaleźć się w tym raporcie z walidacji.

Wszystkie dziesięć zewnętrznych repozytoriów, do których prowadzą linki w indeksie przykładów, jest dostępnych. Pięć jest
zarchiwizowanych: cztery `todo-*` odnośniki `contoso-chat`oraz ten. Są teraz wyraźnie oznaczone jako
odniesienia historyczne; główny przewodnik szybkiego startu korzysta z lokalnego API Flask, które jest utrzymywane.
Przedstawione wyżej dowody dotyczące przypiętej kompilacji nie potwierdzają, że pięć utrzymywanych
aplikacji zewnętrznych wdraża się lub działa kompleksowo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->