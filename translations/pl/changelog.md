# Dziennik zmian — AZD dla początkujących

## Wprowadzenie

Ten dziennik zmian opisuje wszystkie istotne zmiany, aktualizacje i ulepszenia repozytorium AZD dla początkujących. Stosujemy zasady wersjonowania semantycznego i prowadzimy ten rejestr, aby ułatwić użytkownikom zrozumienie zmian wprowadzonych między wersjami.

## Cele nauki

Po zapoznaniu się z tym dziennikiem zmian:
- będziesz na bieżąco z nowymi funkcjami i dodaną zawartością
- poznasz ulepszenia istniejącej dokumentacji
- prześledzisz poprawki błędów i korekty zwiększające dokładność
- zobaczysz, jak materiały edukacyjne ewoluowały w czasie

## Efekty nauki

Po zapoznaniu się z wpisami w dzienniku zmian będziesz w stanie:
- wskazać nowe treści i zasoby dostępne do nauki
- zrozumieć, które sekcje zostały zaktualizowane lub ulepszone
- zaplanować ścieżkę nauki na podstawie najbardziej aktualnych materiałów
- przekazywać opinie i sugestie dotyczące przyszłych ulepszeń

## Historia wersji

### [Unreleased] - 2026-12-10

#### Modernizacja i weryfikacja przykładów
- Zarejestrowano wersję azd **1.40.2**, aktualne lokalne zależności aplikacji oraz różnicę między bieżącym wydaniem podstawowym a minimalną wersją wymaganą przez pakiet Foundry.
- Zmodernizowano cztery lokalne aplikacje i zweryfikowano udokumentowane zachowanie oparte na platformie Azure: operacje CRUD we Flask, żądania produktów przez bramę/oraz skorelowaną telemetrię, trwałość danych SQL z właściwą tożsamością zarządzaną i czat bez haseł z historią rozmów.
- Skorygowano model handlu detalicznego/wersję/domyślne wartości SKU oraz dodano syntetyczny weryfikator wnioskowania oparty na Entra z kontrolami kompletności odpowiedzi, dokładności odpowiedzi, kształtu embeddingów, przekierowań i błędów prywatnych. Jedenaście testów regresyjnych dla handlu detalicznego uruchamia się w CI dokumentacji bez poświadczeń platformy Azure.
- Zbudowano kompletny obraz funkcji kontenera deweloperskiego Bookworm i naprawiono problemy z funkcją Dockera, opcjonalną instalacją pakietów Node oraz pakowaniem Azure CLI.
- Przypięto dziesięć zewnętrznych repozytoriów i udokumentowano wyniki wszystkich 20 komponentów: cztery obrazy, dwie kompilacje C# API i pięć kompilacji modułów Java/zakończono testy weryfikacyjne; dziewięć jednostek nadal jest zablokowanych.

#### Dokumentacja i ścieżka nauki
- Dodano odnośnik do [przykładowego rekordu weryfikacji](examples/VALIDATION.md) z punktów wejścia kursu i rozdziałów, zachowując oddzielenie historycznych przeglądów rozdziałów od nowo przeprowadzonych kontroli przykładów.
- Zaktualizowano [przewodnik do nauki](resources/study-guide.md) i krótkie wprowadzenia dla początkujących, aby korzystały z utrzymywanego przykładu Flask zamiast zarchiwizowanych szablonów zadań do wykonania.
- Rozróżniono uruchamialne aplikacje lokalne, przykładowe elementy zastępcze dla handlu detalicznego, kompilacje zewnętrznych źródeł, wnioskowanie modelu i prace nad gotowością do użycia produkcyjnego.
- Udokumentowano pięć odrębnych zewnętrznych planów wdrożenia, wyłącznie syntetyczne dane wejściowe, uwierzytelnianie bez haseł i jasno określoną odpowiedzialność za czyszczenie zasobów.

#### Ograniczenia i prywatność
- Pełne, wieloregionowe udostępnianie zasobów handlu detalicznego pozostaje zablokowane z powodu ograniczeń pojemności usługi i ograniczenia po stronie usługi. Pomyślne wnioskowanie dotyczące osadzania w zasobach magazynowych/nie potwierdza działania całej aplikacji handlu detalicznego.
- Domyślne działanie po utworzeniu kontenera deweloperskiego napotkało błędy TLS publicznego PyPI; jawnie wskazana ścieżka z weryfikacją certyfikatu zakończyła się powodzeniem. Nie testowano uprzywilejowanego środowiska uruchomieniowego Docker-in-Docker ani interaktywnego uruchamiania Codespaces.
- Kontrole kompilacji zewnętrznych projektów korzystały z czystego publicznego kodu źródłowego, a alternatywne publiczne metody pobierania pakietów wyraźnie oznaczono; nie używano zewnętrznych wdrożeń w chmurze, danych prywatnych, zapisanych kluczy API ani haseł.
- Publiczne rekordy nie zawierają prywatnych identyfikatorów kont/ani zasobów, wartości punktów końcowych, zrzutów środowiska, tokenów, wyników modeli ani wektorów. Zarchiwizowane odwołania i starsze wpisy dziennika zmian mają charakter historyczny i nie są aktualnymi zaleceniami dotyczącymi wdrożenia.
- Osobno zatwierdzone czyszczenie zasobów handlu detalicznego zostało zakończone, a brak grupy zasobów wyraźnie zweryfikowano. Dedykowana grupa Foundry dla czatu nadal istnieje i jest zachowana; pierwotne grupy tymczasowe oraz nieużywana grupa awaryjna nie istnieją. Nie ponowiono żądania usunięcia i nie usunięto żadnych niezwiązanych zasobów ani nie przeprowadzono trwałego usuwania z zasobów soft-delete.

### [v3.25.0] - 2026-11-09

#### Rozszerzenie Microsoft Foundry 1.0 jest już ogólnie dostępne

Pakiet `microsoft.foundry` 1.0 jest **wydany i ogólnie dostępny**, zgodnie z komunikatem z [5 listopada 2026 r.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kurs opisuje teraz wydany przepływ pracy GA, a nie nadchodzące wydanie. Rozpocznij od AZD **1.37.0 lub nowszej** oraz `azd ext install microsoft.foundry`.

#### Dostępne w tej aktualizacji kursu
- Anglojęzyczne materiały zalecają pakiet GA jako domyślną ścieżkę instalacji i wyjaśniają, że jego siedem podstawowych rozszerzeń ma niezależne wersjonowanie.
- Przewodnik [po hostowanym agencie](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) obejmuje przykład upstreamu Python Agent Framework Responses API, aktualną wersję uv, Python 3.13 lub nowszy, nowy/i wybór istniejącego projektu, ponowne użycie modelu oraz przegląd `azure.yaml`.
- Przepływ pracy od środowiska lokalnego do chmury obejmuje testowanie za pomocą Agent Inspector, koszty wywołań modeli obsługiwanych przez platformę Azure, zdalne kompilacje kodu, wywoływanie wdrożonej aplikacji, śledzenie w chmurze, podgląd wdrożenia, dzienniki i diagnostykę.
- Osobne wskazówki dotyczące ewaluacji obejmują generowanie i przeglądanie zestawów danych/rubryk, konfigurowanie nazwanej ewaluacji, rejestrowanie zasobów i analizowanie wyników. Starsze instrukcje dotyczące optymalizacji ewaluacji/pozostają historią migracji, a nie podstawą bieżącego wydania.
- CI Foundry/Wskazówki CD obejmują instalację rozszerzenia w executorze, uwierzytelnione wdrażanie, dostęp do zasobów ewaluacyjnych/oraz jawny próg jakości.
- Wskazówki dotyczące czyszczenia zasobów rozróżniają nowo utworzone i ponownie używane projekty Foundry. Warsztat zawiera odnośnik do osobnego ćwiczenia GA, nie zastępując testów specyficznych dla przykładu.
- Nawigacja kursu, cele nauki, wymagania wstępne, ściągawka, FAQ i przewodnik do nauki odzwierciedlają przepływ pracy GA. Wygenerowane tłumaczenia nie są ręcznie edytowane.

#### Zakres przeglądu
- Na podstawie ogłoszenia GA, powiązanych wskazówek Microsoft Learn i konfiguracji przykładu upstreamu. Nie przeprowadzono rzeczywistego udostępniania zasobów na platformie Azure, wdrażania, wywoływania modeli ani ewaluacji.
- GA pakietu nie oznacza, że wszystkie opcjonalne funkcje, niezależne rozszerzenia ani zestawy SDK są ogólnie dostępne, ani nie potwierdza gotowości przykładów do użycia produkcyjnego.

### [v3.24.0]- 2026-11-04

#### Naprawiono
- Poprawiono angielską nawigację kursu, ścieżki do przeniesionych stron, brakujące kotwice i nieaktualne odnośniki zewnętrzne, w tym odnośnik z rozdziału 2 do przewodnika po produkcyjnej AI.
- Zweryfikowano aktualne wskazówki względem opublikowanych wersji AZD 1.37.2, agents 1.0.0-beta.23 i evaluations 1.0.0-beta.2. Udokumentowano odrębny przepływ pracy `azd ai eval` oraz migrację konfiguracji optymalizacji.
- Skorygowano nieobsługiwane flagi CLI, granice uwierzytelniania, wskazówki dotyczące sekretów w postaci jawnego tekstu w środowisku/oraz aktualizacje infrastruktury, konfigurację modeli i przykłady destrukcyjnego odzyskiwania.
- Zaktualizowano warsztat zgodnie z bieżącym przykładem AI Agents, uwzględniając rzeczywiste hooki, dane wejściowe konfiguracji, testy ewaluacyjne, punkty wejścia do red teamingu i obserwowalność.
- Skorygowano twierdzenia dotyczące implementacji przykładów i naprawiono powiązane problemy z/infrastrukturą/aplikacji. Materiały dotyczące architektury handlu detalicznego wyraźnie odróżniono od kompletnej, działającej aplikacji.
- Przywrócono macierz języków CodeQL, wybrano obsługiwany Node.js 24 dla kontenera deweloperskiego i skonfigurowano walidatory instalacji tak, aby zgłaszały niepowodzenia poleceń sprawdzających wersje.

#### Dodano
- narzędzie do sprawdzania odnośników działające offline i tylko w języku angielskim/, testy regresyjne oraz przepływ pracy dokumentacji, który buduje również warsztat w trybie ścisłym. Wygenerowane tłumaczenia i przetłumaczone obrazy są pomijane.

#### Zakres weryfikacji
- Kontrole źródeł, składni, konfiguracji, działania lokalnego i odnośników sieciowych nie potwierdzają możliwości wdrożenia na żywo na platformie Azure, limitów, RBAC, regionalnej dostępności modeli, rozliczeń, zgodności z wymogami bezpieczeństwa ani gotowości do użycia produkcyjnego.
- Poniższe starsze wpisy są zapisami historycznymi, a nie aktualnymi instrukcjami dotyczącymi poleceń ani wydań.

### [v3.23.0] - 2026-07-13

#### Odświeżenie AZD 1.27.1: aktualizacja zgodności wersji
**W tej wersji ponownie zweryfikowano kurs względem `azd` `1.27.1` (najnowszego stabilnego wydania z lipca 2026 r.) oraz aktualnego rozszerzenia AI agent w wersji zapoznawczej `azure.ai.agents` `1.0.0-beta.5`, aktualizując wszystkie banery „zweryfikowano względem” po wydaniach 1.26.0, 1.27.0 i 1.27.1.**

#### Zmieniono
- **✅ Zaktualizowano podstawę weryfikacji** z `azd 1.25.6` (czerwca 2026 r.) na `azd 1.27.1` (lipiec 2026 r.) w głównym pliku README, plikach README wszystkich rozdziałów, lekcji o kontenerze deweloperskim w rozdziale 1 (w tym przykładach z przypiętymi wersjami), lekcji o szablonach niestandardowych w rozdziale 4, lekcji o wielu agentach w rozdziale 5 oraz dokumentacji warsztatu
- **🤖 Zaktualizowano podstawę weryfikacji dla rozdziału 2** z `azd 1.23.12` (marca 2026 r.) na `azd 1.27.1` we wszystkich odpowiednich materiałach `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, a także `microsoft-foundry-integration.md`; daty not weryfikacyjnych zaktualizowano do 2026-07-13
- **🧩 Zaktualizowano rozszerzenie AI agent** z `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` do aktualnego `1.0.0-beta.5` wydania w pliku README rozdziału 2 oraz `agents.md`
- **🧪 przykład weryfikacji warsztatu** (`azd version` wynik) zaktualizowano do `1.27.1`

#### Uwagi dotyczące istotnych wydań azd (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Obsługa Go dla Azure Functions w planie Flex Consumption, `azd config sub-filter` filtry subskrypcji dla poszczególnych dzierżaw, samodzielne pakiety rozszerzeń (`azd x pack --bundle`)oraz `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Modelowanie projektów Azure AI Foundry/agentów bezpośrednio w `azure.yaml` (bez Bicep/inicjowanie bez Terraform), obsługa wdrażania kontenerów w App Service (`host: appservice` + `language: docker`), bezpośrednie `-s/--source` dla `azd extension` poleceń oraz `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flaga dla `azd extension install`, domyślne wykluczanie z katalogu przestarzałych modeli/z podpowiedziami dotyczącymi limitów oraz kilkoma poprawkami błędów

#### Zaktualizowane pliki
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Uzupełnienie braków dla początkujących #2: tworzenie szablonów, kontenery deweloperskie, Pulumi, Azure DevOps, jednostki usługi i nie tylko
**Ta wersja uzupełnia pozostałe braki na poziomie średniozaawansowanym wskazane w analizie azd-coverage: tworzenie i publikowanie własnego szablonu, powtarzalne środowiska deweloperskie w kontenerach/i Codespaces, dostawca infrastruktury Pulumi, samouczek CI/CD dla Azure DevOps, uwierzytelnianie jednostki usługi, wskazówki dotyczące wyboru hosta (AKS/Spring Apps), `azd restore`/`azd package` wyjaśnienia, obsługa błędów w hookach oraz praktyki dotyczące środowisk zespołowych/i współdzielonych.**

#### Dodano
- **🧱 Nowa lekcja w rozdziale 4** `docs/chapter-04-infrastructure/custom-templates.md` — tworzenie własnego szablonu azd: wymagana struktura (`azure.yaml`, `infra/`, `src/`), `metadata.template` pole `uniqueString()` token zasobu i `azd-env-name` tag `azd init --template <local-path>`, lokalne testowanie za pomocą oraz publikowanie w GitHub i przesyłanie do galerii Awesome AZD
- **📦 Nowa lekcja w rozdziale 1** `docs/chapter-01-foundation/dev-containers.md` — powtarzalne środowiska azd z Dev Containers i GitHub Codespaces: minimalna konfiguracja `.devcontainer/devcontainer.json` z użyciem oficjalnej funkcji `ghcr.io/azure/azure-dev/azd` , funkcje specyficzne dla języków, `docker-in-docker` dla hostów kontenerów oraz `azd auth login --use-device-code` do zdalnego logowania
- **🧩 Pulumi z azd** sekcja w `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, układ folderów Pulumi, stosy przypisane do środowisk azd, wymagane dane wyjściowe/tagowanie oraz identyczny przepływ pracy `azd up` / `azd down` przepływ pracy
- **🎯 Wskazówki dotyczące wyboru hosta** w `docs/chapter-04-infrastructure/provisioning.md` — porównanie dla początkujących obejmujące `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`oraz `springapp`, ze wskazówkami, kiedy wybrać AKS lub Azure Spring Apps
- **🛠️ Samouczek CI/CD dla Azure DevOps** w `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, połączenie usługi z federacją tożsamości obciążenia (OIDC), wygenerowany `azure-dev.yml`oraz konfiguracja grup zmiennych
- **🔑 Jednostki usługi (wzorzec 4)** dodano do `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, nieinteraktywne `azd auth login` z użyciem wpisu tajnego klienta lub federacyjnych/poświadczeń OIDC, wskazówki dotyczące wyboru metody i bezpiecznego przechowywania poświadczeń
- **🪝 Obsługa błędów w hookach** podsekcja w `docs/chapter-04-infrastructure/deployment-guide.md` — kody zakończenia i `set -e`, `continueOnError`, izolowane testowanie hooków za pomocą `azd hooks run`, powłoki specyficzne dla systemu operacyjnego oraz `--debug`
- **👥 Zespoły / i środowiska współdzielone** sekcja w `docs/chapter-03-configuration/configuration.md` — co znajduje się w `.azure/`, co należy umieścić w pliku gitignore, środowiska poszczególnych programistów, `azd env list`/`select`oraz przekazywanie wartości środowiskowych w CI/CD
- **🧰 `azd restore` i rozszerzono `azd package`** objaśnienia w `resources/cheat-sheet.md` — przywracając zależności i tworząc artefakt gotowy do wdrożenia bez jego wdrażania

#### Zmieniono
- **🧭 tabelę lekcji w rozdziale 4** zaktualizowano, dodając nową lekcję „Tworzenie własnego szablonu” (Lekcja 3)
- **🧭 tabelę lekcji w rozdziale 1** zaktualizowano, dodając nową lekcję „Dev Containers i Codespaces” (Lekcja 5); stopki nawigacyjne połączono między `bring-your-own-app.md` i `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Uzupełnienie braków dla początkujących: praktyczna lekcja o wielu agentach, „Użyj własnej aplikacji”, Terraform i CI/CD — przewodnik krok po kroku
**Ta wersja uzupełnia największe braki w kompletnym przewodniku dla początkujących, dodając dwie nowe praktyczne lekcje (praktyczny przewodnik po wdrażaniu wielu agentów oraz dodanie azd do istniejącej aplikacji), przystępne wprowadzenie do hooków, sekcję o Terraformie z azd, szczegółowy przewodnik po potoku GitHub Actions, wyjaśnienie nowych rozszerzeń w wersji zapoznawczej oraz jawną listę kontrolną weryfikacji wdrożenia.**

#### Dodano
- **🤝 Nowa lekcja w rozdziale 5** `docs/chapter-05-multi-agent/multi-agent-basics.md` — w pełni praktyczny przewodnik po wdrażaniu dwóch agentów (koordynatora i agentów specjalistycznych) z użyciem rzeczywistego szablonu (`contoso-creative-writer`), omawiający, kiedy stosować wielu agentów, `azd up` przepływ pracy, zrozumienie wdrożonych zasobów, śledzenie między agentami, dostosowywanie i czyszczenie
- **📦 Nowa lekcja w rozdziale 1** `docs/chapter-01-foundation/bring-your-own-app.md` — jak dodać azd do istniejącego projektu, używając opcji `azd init` („użyj kodu z bieżącego katalogu”), zrozumienie `azure.yaml` i `infra/`, `azd infra generate`, wykrywanie hosta oraz wdrażanie za pomocą `azd up`
- **🌐 Terraform z azd** dodana sekcja dotycząca `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguracji, `.tf` układu folderów, wymaganych `AZURE_*` danych wyjściowych i `azd-env-name` tagowania oraz identycznego `azd up` / `azd down` przepływu pracy (uzupełnia lukę: wcześniej deklarowano obsługę Terraforma, ale pokazywano tylko Bicep)
- **⚙️ Szczegółowy przewodnik po GitHub Actions** w `docs/chapter-08-production/production-ai-practices.md` — od repozytorium GitHub po automatyczne wdrożenia: `azd pipeline config`, federacyjne poświadczenia OIDC (brak zapisanych sekretów), wygenerowane `azure-dev.yml`oraz wskazówki dotyczące sekretów i zmiennych
- **🪝 Wprowadzenie dla początkujących „Nie znasz hooków?”** w `docs/chapter-04-infrastructure/deployment-guide.md` — czym jest hook, tabela etapów hooków, pierwszy minimalny hook oraz ręczne uruchamianie hooków za pomocą `azd hooks run`
- **✅ "lista kontrolna „Weryfikacja wdrożenia”** dodana do kroku 5 w `docs/chapter-01-foundation/first-project.md` — test dymny, sprawdzenie punktu końcowego kondycji i jawne kryteria powodzenia
- **🧩 Wyjaśnienie nowych rozszerzeń w wersji zapoznawczej** `azure.ai.skills` i `azure.ai.connections` (czym są i kiedy warto z nich skorzystać) w `docs/chapter-08-production/production-ai-practices.md`

#### Zmieniono
- **🧭 tabelę lekcji w rozdziale 5** poprawiono: `multi-agent-basics.md` jest teraz lekcją 1 (jedyną w pełni praktyczną lekcją), uczciwie zaznaczając, że lekcja 2 znajduje się w rozdziale 6, a scenariusz Retail to plan architektury, a nie szablon wdrażany jednym poleceniem
- **🧭 tabelę lekcji w rozdziale 1** teraz uwzględnia nową lekcję „Użyj własnej aplikacji” (Lekcja 4)
- **🔗 Stopki nawigacyjne** zaktualizowano: `first-project.md` teraz prowadzą dalej do `bring-your-own-app.md`

#### Naprawiono
- **🧱 Uzupełniono lukę dotyczącą deklarowanej, ale brakującej obsługi Terraforma** — wcześniej w kursie wspominano o obsłudze Terraforma, ale jej nie pokazywano
- **🔀 Poprawiono mylące odsyłacze w rozdziale 5** które sugerowały istnienie pełnej implementacji wielu agentów, choć dostępny był jedynie plan architektury

#### Zaktualizowane pliki
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(nowy)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(nowy)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### Odświeżenie AZD 1.25.6, pełny zestaw poleceń cyklu życia agenta i zmiana nazwy Aspire
**Ta wersja ponownie weryfikuje kurs pod kątem `azd` `1.25.6` (czerwca 2026 r.) oraz `azure.ai.agents` `0.1.40-preview` rozszerza wskazówki dotyczące AI od „utwórz szkielet agenta” po pełny cykl życia agenta (testowanie → ocena → optymalizacja → inspekcja → usunięcie), uwzględnia nowe rozszerzenia `azure.ai.skills` i `azure.ai.connections` w wersji zapoznawczej oraz odnotowuje zmianę nazwy produktu z „.NET Aspire” na „Aspire”.**

#### Dodano
- **🔁 Pełny zakres zagadnień dotyczących cyklu życia agenta** dla początkujących i inżynierów AI w całej dokumentacji:
  - `docs/chapter-01-foundation/azd-basics.md` — tabela cyklu życia (utworzenie szkieletu → testowanie → pomiar → ulepszanie → inspekcja → czyszczenie) dodana do sekcji Rozszerzenia i polecenia AI
  - `docs/chapter-08-production/production-ai-practices.md` — nowa sekcja „Zarządzanie cyklem życia agenta”, omawiająca `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, oraz `delete --force`
  - `resources/cheat-sheet.md` — rozszerzony zestaw poleceń AI Agent o `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`i `delete --force`
- **🧩 Nowe rozszerzenia w wersji zapoznawczej** opisane: `azure.ai.skills` (wielokrotnego użytku umiejętności agentów) i `azure.ai.connections` (połączenia Foundry) dodane do tabeli rozszerzeń i ściągawki
- **⏱️ Wskazówki dotyczące czasu odpowiedzi** — `azd ai agent invoke` przykłady informują teraz, że wyświetlane są całkowite opóźnienie i czas do pierwszego bajtu
- **📌 Baner wersji** w głównym pliku README, wskazujący uczącym się `azd version` i `azd upgrade`

#### Zmieniono
- **✅ Zaktualizowano punkt odniesienia dla weryfikacji** z `azd 1.23.12` (marca 2026 r.) na `azd 1.25.6` (czerwiec 2026 r.) we wszystkich plikach README rozdziałów i dokumentach warsztatowych
- **🤖 Informację o rozszerzeniu w rozdziale 2** zaktualizowano z `azure.ai.agents` `0.1.18-preview` na `0.1.40-preview`
- **🧪 Przykład weryfikacji warsztatu** (`azd version` danych wyjściowych) zaktualizowano, aby `1.25.6`
- **🧭 README „Co nowego w azd dzisiaj”"** odświeżono, aby podkreślić kompleksowy cykl życia agenta, nowe rozszerzenia AI oraz najnowsze usprawnienia (`azd init` idempotencję, `azd auth login` czyszczenie nieaktualnych tokenów `azd tool` i monit wyświetlany przy pierwszym uruchomieniu)
- **📖 Plik agents.md w rozdziale 2 (Opcja 4)** kieruje teraz uczących się do poleceń cyklu życia po wdrożeniu, zamiast kończyć się na `azd up`

#### Naprawiono
- **🏷️ Nazewnictwo produktów** — dodano informację o zmianie nazwy Aspire („.NET Aspire” to teraz po prostu „Aspire”); obsługa Aspire w azd pozostaje bez zmian
- **🔎 Weryfikacja bieżących wydań** potwierdzona na podstawie kanału wydań Azure Developer CLI: stabilny interfejs CLI `1.25.6` (2026-06-12) i `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Zaktualizowane pliki
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### Doprecyzowanie wprowadzenia dla początkujących, weryfikacja konfiguracji i końcowe porządki w poleceniach AZD
**Ta wersja jest kontynuacją przeglądu weryfikacyjnego AZD 1.23 i aktualizuje dokumentację z myślą o początkujących: doprecyzowuje zalecenia dotyczące uwierzytelniania w pierwszej kolejności za pomocą AZD, dodaje skrypty lokalnej weryfikacji konfiguracji, sprawdza kluczowe polecenia w bieżącym AZD CLI i usuwa ostatnie nieaktualne odwołania do poleceń z angielskiego źródła poza dziennikiem zmian.**

#### Dodano
- **🧪 Skrypty weryfikacji konfiguracji dla początkujących** z `validate-setup.ps1` i `validate-setup.sh` dzięki czemu uczący się mogą sprawdzić wymagane narzędzia przed rozpoczęciem rozdziału 1
- **✅ Wstępne kroki weryfikacji konfiguracji** w głównym pliku README i pliku README rozdziału 1, aby wykrywać brakujące wymagania wstępne przed `azd up`

#### Zmieniono
- **🔐 Wskazówki dotyczące uwierzytelniania dla początkujących** teraz konsekwentnie przedstawiają `azd auth login` jako podstawową ścieżkę pracy z AZD, a `az login` wskazują jako opcjonalne, chyba że polecenia Azure CLI są używane bezpośrednio
- **📚 Przebieg wprowadzenia w rozdziale 1** kieruje teraz uczących się do sprawdzenia konfiguracji lokalnej przed instalacją, uwierzytelnianiem i pierwszym wdrożeniem
- **🛠️ Komunikaty walidatora** teraz wyraźnie rozróżniają wymagania blokujące od opcjonalnych ostrzeżeń Azure CLI w ścieżce dla początkujących korzystających wyłącznie z AZD
- **📖 Dokumentacja konfiguracji, rozwiązywania problemów i przykłady** teraz rozróżniają wymagane uwierzytelnianie AZD od opcjonalnego logowania do Azure CLI, gdy wcześniej przedstawiano je bez kontekstu

#### Naprawiono
- **📋 Pozostałe odwołania do poleceń z angielskiego źródła** zaktualizowano do bieżących form AZD, w tym `azd config show` w ściądze i `azd monitor --overview` tam, gdzie chodziło o ogólne informacje w witrynie Azure Portal
- **🧭 Stwierdzenia dla początkujących w rozdziale 1** złagodzono, aby nie obiecywać bezbłędnego działania ani wycofania zmian we wszystkich szablonach i zasobach platformy Azure
- **🔎 Weryfikacja bieżącego CLI** potwierdziła aktualną obsługę `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`i `azd down --force --purge`

#### Zaktualizowane pliki
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### Weryfikacja AZD 1.23.12, rozszerzenie środowiska warsztatowego i aktualizacja modeli AI
**Ta wersja obejmuje przegląd dokumentacji w odniesieniu do `azd` `1.23.12`, aktualizuje nieaktualne przykłady poleceń AZD, odświeża wskazówki dotyczące modeli AI, dostosowując je do bieżących wartości domyślnych, oraz rozszerza instrukcje warsztatowe poza GitHub Codespaces, tak aby obsługiwały również kontenery deweloperskie i lokalne klony.**

#### Dodano
- **✅ Informacje o weryfikacji w głównych rozdziałach i dokumentach warsztatowych** aby jasno wskazać uczącym się, z jaką wersją AZD przeprowadzono testy, gdy korzystają z nowszych lub starszych kompilacji CLI
- **⏱️ Wskazówki dotyczące limitu czasu wdrażania** dla długo wdrażanych aplikacji AI korzystających z `azd deploy --timeout 1800`
- **🔎 Kroki inspekcji rozszerzeń** z `azd extension show azure.ai.agents` w dokumentacji przepływów pracy AI
- **🌐 Szersze wskazówki dotyczące środowiska warsztatowego** obejmujące GitHub Codespaces, kontenery deweloperskie i lokalne klony z MkDocs

#### Zmieniono
- **📚 Pliki README wprowadzające do rozdziałów** teraz konsekwentnie informują o weryfikacji względem `azd 1.23.12` w sekcjach dotyczących podstaw, konfiguracji, infrastruktury, wielu agentów, przygotowania do wdrożenia, rozwiązywania problemów i środowiska produkcyjnego
- **🛠️ Odwołania do poleceń AZD** zaktualizowano w całej dokumentacji do bieżących form:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` lub `azd env get-value(s)` w zależności od kontekstu
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` tam, gdzie chodziło o ogólne informacje o Application Insights
- **🧪 Przykłady przygotowywania wdrożeń w wersji zapoznawczej** uproszczono, dostosowując je do obecnie obsługiwanych zastosowań, takich jak `azd provision --preview` i `azd provision --preview -e production`
- **🧭 Przebieg warsztatu** zaktualizowano, aby uczący się mogli wykonać ćwiczenia w Codespaces, kontenerze deweloperskim lub lokalnym klonie, zamiast zakładać korzystanie wyłącznie z Codespaces
- **🔐 Wskazówki dotyczące uwierzytelniania** teraz zalecają `azd auth login` do pracy z AZD, a `az login` przedstawiają jako opcjonalne, gdy polecenia Azure CLI są używane bezpośrednio

#### Naprawiono
- **🪟 Polecenia instalacji w systemie Windows** ujednolicono z bieżącą `winget` wielkością liter w nazwie pakietu w przewodniku instalacji
- **🐧 Wskazówki dotyczące instalacji w systemie Linux** poprawiono, aby uniknąć nieobsługiwanych, specyficznych dla dystrybucji instrukcji użycia `azd` menedżera pakietów; zamiast tego, w stosownych przypadkach, odsyłają do plików wydania
- **📦 Przykłady modeli AI** zaktualizowano ze starszych wartości domyślnych, takich jak `gpt-35-turbo` i `text-embedding-ada-002` do aktualnych przykładów, takich jak `gpt-4.1-mini`, `gpt-4.1`, oraz `text-embedding-3-large`
- **📋 Fragmenty dotyczące wdrażania i diagnostyki** poprawiono, aby w logach, skryptach i instrukcjach rozwiązywania problemów używały aktualnych poleceń środowiska i stanu
- **⚙️ Wskazówki dotyczące GitHub Actions** zaktualizowano z `Azure/setup-azd@v1.0.0` do `Azure/setup-azd@v2`
- **🤖 MCP/wskazówki dotyczące zgody Copilot** zaktualizowano z `azd mcp consent` do `azd copilot consent list`

#### Ulepszono
- **🧠 wskazówki w rozdziale poświęconym AI** teraz lepiej wyjaśniają zachowanie `azd ai` zależne od wersji zapoznawczej, logowanie specyficzne dla dzierżawy, aktualne użycie rozszerzeń oraz zaktualizowane zalecenia dotyczące wdrażania modeli
- **🧪 Instrukcje warsztatowe** teraz zawierają bardziej realistyczne przykłady wersji i jaśniejsze wskazówki dotyczące konfiguracji środowiska na potrzeby laboratoriów praktycznych
- **📈 Dokumentacja produkcyjna i rozwiązywanie problemów** jest teraz lepiej dostosowana do aktualnych przykładów monitorowania, zapasowych modeli i poziomów kosztów

#### Zaktualizowane pliki
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### Polecenia AZD AI CLI, walidacja treści i rozszerzenie szablonów
**Ta wersja dodaje `azd ai`, `azd extension`, a także `azd mcp` obsługę poleceń w rozdziałach dotyczących AI, naprawia niedziałające linki i przestarzały kod w agents.md, aktualizuje ściągawkę oraz gruntownie przebudowuje sekcję Example Templates, dodając zweryfikowane opisy i nowe szablony Azure AI AZD.**

#### Dodano
- **🤖 obsługę poleceń AZD AI CLI** w 7 plikach (wcześniej tylko w rozdziale 8):
  - `docs/chapter-01-foundation/azd-basics.md` — Nowa sekcja „Rozszerzenia i polecenia AI”, wprowadzająca `azd extension`, `azd ai agent init`, a także `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — Opcja 4: `azd ai agent init` z tabelą porównawczą (podejścia opartego na szablonie i manifeście)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — Podsekcje „Rozszerzenia AZD dla Foundry” i „Wdrażanie z agentem na pierwszym miejscu”
  - `docs/chapter-05-multi-agent/README.md` — Szybki start pokazuje teraz ścieżki wdrażania oparte na szablonie i manifeście
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Sekcja wdrażania zawiera teraz opcję `azd ai agent init` —
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — Podsekcja „Polecenia rozszerzenia AZD AI do diagnostyki”
  - `resources/cheat-sheet.md` — Nowa sekcja „Polecenia AI i rozszerzeń” z poleceniami `azd extension`, `azd ai agent init`, `azd mcp`, a także `azd infra generate`
- **📦 Nowe przykładowe szablony AZD AI** w `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — czat RAG w .NET z Blazor WebAssembly, Semantic Kernel i obsługą czatu głosowego
  - **azure-search-openai-demo-java** — czat RAG w Javie korzystający z Langchain4J i ACA/oraz opcjami wdrażania w AKS
  - **contoso-creative-writer** — aplikacja do kreatywnego pisania z wieloma agentami, wykorzystująca Azure AI Agent Service, Bing Grounding i Prompty
  - **serverless-chat-langchainjs** — bezserwerowe RAG z Azure Functions, LangChain.js i Cosmos DB, z obsługą lokalnego środowiska programistycznego Ollama
  - **chat-with-your-data-solution-accelerator** — akcelerator korporacyjnego RAG z portalem administratora, integracją z Teams i PostgreSQL/oraz opcjami Cosmos DB
  - **azure-ai-travel-agents** — aplikacja referencyjna do orkiestracji MCP z wieloma agentami, z serwerami w .NET, Pythonie, Javie i TypeScript
  - **azd-ai-starter** — minimalny szablon startowy infrastruktury Azure AI w Bicep
  - **🔗 Link do galerii Awesome AZD AI** — odnośnik do galerii [awesome-azd AI](https://azure.github.io/awesome-azd/?tags=ai) (ponad 80 szablonów)

#### Naprawiono
- **🔗 nawigację w agents.md**: Poprzedni i/Następny link odpowiadają teraz kolejności lekcji w pliku README rozdziału 2 (Integracja z Microsoft Foundry → Agenci → Wdrażanie modeli AI)
- **🔗 niedziałające linki w agents.md**: `production-ai-practices.md` poprawiono `../chapter-08-production/production-ai-practices.md` (3 wystąpienia)
- **📦 przestarzały kod w agents.md**: Zastąpiono `opencensus` przez `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 nieprawidłowy interfejs API w agents.md**: Przeniesiono `max_tokens` z `create_agent()` do `create_run()` jako `max_completion_tokens`
- **🔢 zliczanie tokenów w agents.md**: Zastąpiono przybliżone `len//4` oszacowanie przez `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: Poprawiono opis usług z „Cognitive Search + App Service” na „Azure AI Search + Azure Container Apps” (domyślny host zmieniono w październiku 2024 r.)
- **contoso-chat**: Zaktualizowano opis, aby wskazywał Azure AI Foundry i Prompty, zgodnie z rzeczywistym tytułem i stosem technologicznym repozytorium

#### Usunięto
- **ai-document-processing**: Usunięto odwołanie do niefunkcjonalnego szablonu (repozytorium nie jest publicznie dostępne jako szablon AZD)

#### Ulepszono
- **📝 ćwiczenia w agents.md**: Ćwiczenie 1 zawiera teraz oczekiwane dane wyjściowe i `azd monitor` krok; ćwiczenie 2 zawiera pełny kod `FunctionTool` rejestracji; w ćwiczeniu 3 niejasne wskazówki zastąpiono konkretnymi `prepdocs.py` poleceniami
- **📚 zasoby w agents.md**: Zaktualizowano linki do dokumentacji, aby prowadziły do aktualnych dokumentów i przewodnika szybkiego startu usługi Azure AI Agent Service
- **📋 tabelę kolejnych kroków w agents.md**: Dodano link do laboratorium warsztatowego AI, aby zapewnić kompletne pokrycie rozdziału

#### Zaktualizowane pliki
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### Ulepszenie nawigacji kursu
**Ta wersja usprawnia nawigację między rozdziałami w pliku README.md, dodając ulepszony format tabeli.**

#### Zmieniono
- **Tabela mapy kursu**: Ulepszono, dodając bezpośrednie linki do lekcji, szacowany czas trwania i ocenę poziomu trudności
- **Porządkowanie folderów**: Usunięto zbędne stare foldery (wdrażanie/, wprowadzenie/, przed wdrożeniem/, rozwiązywanie problemów/)
- **Weryfikacja linków**: Zweryfikowano ponad 21 wewnętrznych linków w tabeli mapy kursu

### [v3.16.0] - 2026-02-05

#### Aktualizacje nazw produktów
**Ta wersja aktualizuje odniesienia do produktów, dostosowując je do aktualnego nazewnictwa Microsoft.**

#### Zmieniono
- **Microsoft Foundry → Microsoft Foundry**: Zaktualizowano wszystkie odniesienia w plikach innych niż tłumaczenia
- **Azure AI Agent Service → Foundry Agents**: Zaktualizowano nazwę usługi, aby odzwierciedlała aktualne nazewnictwo

#### Zaktualizowane pliki
- `README.md` - Główna strona kursu
- `changelog.md` - Historia wersji
- `course-outline.md` - Struktura kursu
- `docs/chapter-02-ai-development/agents.md` - Przewodnik po agentach AI
- `examples/README.md` - Dokumentacja przykładów
- `workshop/README.md` - Strona główna warsztatów
- `workshop/docs/index.md` - Indeks warsztatów
- `workshop/docs/instructions/*.md` - Wszystkie pliki z instrukcjami warsztatowymi

---

### [v3.15.0] - 2026-02-05

#### Gruntowna reorganizacja repozytorium: nazwy folderów oparte na rozdziałach
**Ta wersja porządkuje dokumentację w dedykowanych folderach rozdziałów, ułatwiając nawigację.**

#### Zmiany nazw folderów
Stare foldery zastąpiono folderami z numerami rozdziałów:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Dodano: `docs/chapter-05-multi-agent/`

#### Migracje plików
| Plik | Z | Do |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Wszystkie pliki dotyczące etapu przed wdrożeniem | pre-deployment/ | chapter-06-pre-deployment/ |
| Wszystkie pliki dotyczące rozwiązywania problemów | troubleshooting/ | chapter-07-troubleshooting/ |

#### Dodano
- **📚 Pliki README rozdziałów**: Utworzono plik README.md w każdym folderze rozdziału, zawierający:
  - Cele nauki i czas trwania
  - Tabelę lekcji z opisami
  - Polecenia szybkiego startu
  - Nawigację do innych rozdziałów

#### Zmieniono
- **🔗 Zaktualizowano wszystkie linki wewnętrzne**: Zaktualizowano ponad 78 ścieżek w całej dokumentacji
- **🗺️ Główny plik README.md**: Zaktualizowano mapę kursu, dodając nową strukturę rozdziałów
- **📝 examples/README.md**: Zaktualizowano odsyłacze do folderów rozdziałów

#### Usunięto
- Starą strukturę folderów (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Reorganizacja repozytorium: nawigacja między rozdziałami
**Ta wersja dodała pliki README do nawigacji między rozdziałami (zastąpione przez wersję v3.15.0).**

---

### [v3.13.0] - 2026-02-05

#### Nowy przewodnik po agentach AI
**Ta wersja dodaje kompleksowy przewodnik wdrażania agentów AI za pomocą Azure Developer CLI.**

#### Dodano
- **🤖 docs/microsoft-foundry/agents.md**: Kompleksowy przewodnik obejmujący:
  - Czym są agenci AI i czym różnią się od chatbotów
  - Trzy szablony agentów do szybkiego startu (Foundry Agents, Prompty, RAG)
  - Wzorce architektury agentów (pojedynczy agent, RAG, wielu agentów)
  - Konfiguracja i dostosowywanie narzędzi
  - Monitorowanie i śledzenie metryk
  - Koszty i ich optymalizacja
  - Typowe scenariusze rozwiązywania problemów
  - Trzy ćwiczenia praktyczne z kryteriami powodzenia

#### Struktura treści
- **Wprowadzenie**: Podstawowe pojęcia dotyczące agentów
- **Szybki start**: Wdrażanie agentów za pomocą `azd init --template get-started-with-ai-agents`
- **Wzorce architektury**: Diagramy wizualne wzorców agentów
- **Konfiguracja**: Konfiguracja narzędzi i zmiennych środowiskowych
- **Monitorowanie**: Integracja z Application Insights
- **Ćwiczenia**: Stopniowa nauka przez praktykę (po 20–45 minut każde)

---

### [v3.12.0] - 2026-02-05

#### Aktualizacja środowiska DevContainer
**Ta wersja aktualizuje konfigurację kontenera deweloperskiego, dodając nowoczesne narzędzia i lepsze ustawienia domyślne, które usprawniają naukę AZD.**

#### Zmieniono
- **🐳 Obraz bazowy**: Zaktualizowano z `python:3.12-bullseye` na `python:3.12-bookworm` (najnowszą stabilną wersję Debiana)
- **📛 Nazwa kontenera**: Zmieniono nazwę z „Python 3” na „AZD dla początkujących”, aby była bardziej zrozumiała

#### Dodano
- **🔧 Nowe funkcje kontenera deweloperskiego**:
  - `azure-cli` z włączoną obsługą Bicep
  - `node:20` (wersję LTS dla szablonów AZD)
  - `github-cli` do zarządzania szablonami
  - `docker-in-docker` do wdrażania aplikacji kontenerowych

- **🔌 Przekierowanie portów**: Wstępnie skonfigurowane porty do typowych zastosowań programistycznych:
  - 8000 (Podgląd MkDocs)
  - 3000 (Aplikacje internetowe)
  - 5000 (Python Flask)
  - 8080 (Interfejsy API)

- **🧩 Nowe rozszerzenia VS Code**:
  - `ms-python.vscode-pylance` - Ulepszone uzupełnianie kodu Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Obsługa Azure Functions
  - `ms-azuretools.vscode-docker` - Obsługa Dockera
  - `ms-azuretools.vscode-bicep` - Obsługa języka Bicep
  - `ms-azure-devtools.azure-resource-groups` - Zarządzanie zasobami Azure
  - `yzhang.markdown-all-in-one` - Edycja Markdown
  - `DavidAnson.vscode-markdownlint` - Lintowanie Markdown
  - `bierner.markdown-mermaid` - Obsługa diagramów Mermaid
  - `redhat.vscode-yaml` - Obsługa YAML (dla azure.yaml)
  - `eamodio.gitlens` - Wizualizacja Git
  - `mhutchie.git-graph` - Historia Git

- **⚙️ Ustawienia VS Code**: Dodano domyślne ustawienia interpretera Pythona, formatowania przy zapisie i usuwania końcowych białych znaków

- **📦 Zaktualizowano requirements-dev.txt**:
  - Dodano wtyczkę minify dla MkDocs
  - Dodano pre-commit na potrzeby jakości kodu
  - Dodano pakiety Azure SDK (azure-identity, azure-mgmt-resource)

#### Naprawiono
- **Polecenie po utworzeniu**: Teraz podczas uruchamiania kontenera weryfikuje instalację AZD i Azure CLI

---

### [v3.11.0] - 2026-02-05

#### Przebudowa pliku README z myślą o początkujących
**Ta wersja znacznie ulepsza plik README.md, aby był bardziej przystępny dla początkujących, i dodaje niezbędne zasoby dla programistów AI.**

#### Dodano
- **🆚 Porównanie Azure CLI i AZD**: Jasne wyjaśnienie, kiedy używać każdego narzędzia, wraz z praktycznymi przykładami
- **🌟 Przydatne linki AZD**: Bezpośrednie linki do galerii szablonów społeczności i zasobów dla współtwórców:
  - [Galeria Awesome AZD](https://azure.github.io/awesome-azd/) - Ponad 200 szablonów gotowych do wdrożenia
  - [Prześlij szablon](https://github.com/Azure/awesome-azd/issues) - Współtworzenie przez społeczność
- **🎯 Przewodnik szybkiego startu**: Uproszczona sekcja wprowadzająca w 3 krokach (Zainstaluj → Zaloguj się → Wdróż)
- **📊 Tabela nawigacji oparta na doświadczeniu**: Jasne wskazówki, od czego zacząć, zależnie od doświadczenia programisty

#### Zmieniono
- **Struktura pliku README**: Zmieniono kolejność treści, aby stopniowo wprowadzać czytelnika — najpierw przedstawiono najważniejsze informacje
- **Sekcja wprowadzająca**: Przepisano, aby wyjaśnić „Magię `azd up`” zupełnym początkującym
- **Usunięto zduplikowaną treść**: Usunięto zduplikowaną sekcję rozwiązywania problemów
- **Polecenia rozwiązywania problemów**: Poprawiono `azd logs` odwołanie, aby używać prawidłowego `azd monitor --logs`

#### Naprawiono
- **🔐 Polecenia uwierzytelniania**: Dodano `azd auth login` i `azd auth logout` do cheat-sheet.md
- **Nieprawidłowe odwołania do poleceń**: Usunięto pozostałe wystąpienia `azd logs` z sekcji rozwiązywania problemów w pliku README

#### Uwagi
- **Zakres**: Zmiany wprowadzono w głównym pliku README.md i w zasobach/cheat-sheet.md
- **Grupa docelowa**: Ulepszenia są przeznaczone w szczególności dla programistów, którzy dopiero poznają AZD

---

### [v3.10.0] - 2026-02-05

#### Aktualizacja poprawności poleceń Azure Developer CLI
**Ta wersja poprawia nieistniejące polecenia AZD w całej dokumentacji i zapewnia, że wszystkie przykłady kodu używają prawidłowej składni Azure Developer CLI.**

#### Naprawiono
- **🔧 Usunięto nieistniejące polecenia AZD**: Kompleksowy przegląd i poprawa nieprawidłowych poleceń:
  - `azd logs` (nie istnieje) → zastąpiono przez `azd monitor --logs` lub alternatywy Azure CLI
  - `azd service` podpolecenia (nie istnieją) → zastąpiono przez `azd show` i Azure CLI
  - `azd infra import/export/validate` (nie istnieją) → usunięto lub zastąpiono prawidłowymi alternatywami
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flagi (nie istnieją) → usunięto
  - `azd provision --what-if/--rollback` flagi (nie istnieją) → zaktualizowano, aby używały `--preview`
  - `azd config validate` (nie istnieje) → zastąpiono przez `azd config list`
  - `azd info`, `azd history`, `azd metrics` (nie istnieją) → usunięto

- **📚 Zaktualizowane pliki z poprawionymi poleceniami**:
  - `resources/cheat-sheet.md`: Znacznie poprawiono zestawienie poleceń
  - `docs/deployment/deployment-guide.md`: Poprawiono strategie przywracania i wdrażania
  - `docs/troubleshooting/debugging.md`: Skorygowano sekcje analizy dzienników
  - `docs/troubleshooting/common-issues.md`: Zaktualizowano polecenia rozwiązywania problemów
  - `docs/troubleshooting/ai-troubleshooting.md`: Poprawiono sekcję debugowania AZD
  - `docs/getting-started/azd-basics.md`: Skorygowano polecenia monitorowania
  - `docs/getting-started/first-project.md`: Zaktualizowano przykłady monitorowania i debugowania
  - `docs/getting-started/installation.md`: Poprawiono przykłady pomocy i wersji
  - `docs/pre-deployment/application-insights.md`: Skorygowano polecenia wyświetlania dzienników
  - `docs/pre-deployment/coordination-patterns.md`: Poprawiono polecenia debugowania agentów

- **📝 Zaktualizowano odwołanie do wersji**: 
  - `docs/getting-started/installation.md`: Zastąpiono wpisaną na stałe wersję `1.5.0` wersją ogólną `1.x.x` z linkiem do wydań

#### Zmieniono
- **Strategie przywracania**: Zaktualizowano dokumentację, aby opisywała przywracanie oparte na Git (AZD nie ma natywnej funkcji przywracania)
- **Wyświetlanie dzienników**: Zastąpiono odwołania do `azd logs` przez `azd monitor --logs`, `azd monitor --live`, a także polecenia Azure CLI
- **Sekcja dotycząca wydajności**: Usunięto nieistniejące flagi równoległego/i przyrostowego wdrażania oraz podano prawidłowe alternatywy

#### Szczegóły techniczne
- **Prawidłowe polecenia AZD**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Prawidłowe flagi azd monitor**: `--live`, `--logs`, `--overview`
- **Usunięte funkcje**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Uwagi
- **Weryfikacja**: Polecenia zweryfikowano dla Azure Developer CLI w wersji 1.23.x

---

### [v3.9.0] - 2026-02-05

#### Ukończenie warsztatów i aktualizacja jakości dokumentacji
**Ta wersja uzupełnia interaktywne moduły warsztatów, naprawia wszystkie niedziałające linki w dokumentacji i poprawia ogólną jakość treści dla programistów AI korzystających z Microsoft AZD.**

#### Dodano
- **📝 CONTRIBUTING.md**: Nowy dokument z wytycznymi dla współtwórców, zawierający:
  - Jasne instrukcje zgłaszania problemów i proponowania zmian
  - Standardy dokumentacji dla nowych treści
  - Wytyczne dotyczące przykładów kodu i konwencji komunikatów zatwierdzeń
  - Informacje o zaangażowaniu społeczności

#### Ukończono
- **🎯 Moduł warsztatów 7 (Podsumowanie)**: W pełni ukończony moduł podsumowujący, obejmujący:
  - Kompleksowe podsumowanie osiągnięć warsztatowych
  - Sekcję opanowanych kluczowych zagadnień obejmującą AZD, szablony i Microsoft Foundry
  - Zalecenia dotyczące dalszej ścieżki nauki
  - Ćwiczenia-wyzwania warsztatowe z oceną poziomu trudności
  - Linki do opinii i pomocy społeczności

- **📚 Moduł warsztatów 3 (Analiza składowych)**: Zaktualizowane cele nauki obejmują:
  - Wskazówki dotyczące aktywowania GitHub Copilot z serwerami MCP
  - Zrozumienie struktury folderów szablonu AZD
  - Infrastruktura jako kod (Bicep) wzorce organizacji
  - Instrukcje laboratorium praktycznego

- **🔧 Moduł warsztatów 6 (Usuwanie wdrożenia)**: Ukończono, uwzględniając:
  - Cele dotyczące czyszczenia zasobów i zarządzania kosztami
  - `azd down` użycie na potrzeby bezpiecznego wycofywania infrastruktury
  - Wskazówki dotyczące odzyskiwania usuniętych nietrwale usług kognitywnych
  - Dodatkowe propozycje eksploracji GitHub Copilot i Azure Portal

#### Naprawiono
- **🔗 Naprawione niedziałające linki**: Naprawiono ponad 15 niedziałających wewnętrznych linków do dokumentacji:
  - `docs/ai-foundry/ai-model-deployment.md`: Poprawiono ścieżki do microsoft-foundry-integration.md
  - `docs/troubleshooting/ai-troubleshooting.md`: Skorygowano ścieżki do ai-model-deployment.md i production-ai-practices.md
  - `docs/getting-started/first-project.md`: Zastąpiono nieistniejący plik cicd-integration.md plikiem deployment-guide.md
  - `examples/retail-scenario.md`: Poprawiono ścieżki do FAQ i przewodnika rozwiązywania problemów
  - `examples/container-app/microservices/README.md`: Skorygowano ścieżki do strony głównej kursu i przewodnika wdrażania
  - `resources/faq.md` i `resources/glossary.md`: Zaktualizowano odwołania do rozdziałów o AI
  - `course-outline.md`: Poprawiono odwołania do przewodnika dla instruktorów i laboratorium warsztatowego AI

- **📅 Baner statusu warsztatów**: Zmieniono status z „W budowie” na aktywne warsztaty z datą z lutego 2026 r.

- **🔗 Nawigacja po warsztatach**: Naprawiono niedziałające linki nawigacyjne w pliku README.md warsztatów, które prowadziły do nieistniejącego folderu lab-1-azd-basics

#### Zmieniono
- **Prezentacja warsztatów**: Usunięto ostrzeżenie „w budowie”; warsztaty są teraz ukończone i gotowe do użycia
- **Spójność nawigacji**: Zadbano o właściwą nawigację między modułami we wszystkich modułach warsztatów
- **Odwołania do ścieżki nauki**: Zaktualizowano odwołania między rozdziałami, aby używały prawidłowych ścieżek microsoft-foundry

#### Zweryfikowano
- ✅ Wszystkie angielskie pliki Markdown zawierają prawidłowe linki wewnętrzne
- ✅ Moduły warsztatów 0–7 są ukończone i zawierają cele nauki
- ✅ Nawigacja między rozdziałami i modułami działa prawidłowo
- ✅ Treści są odpowiednie dla programistów AI korzystających z Microsoft AZD
- ✅ W całym materiale zachowano język i strukturę przyjazne dla początkujących
- ✅ Plik CONTRIBUTING.md zawiera jasne wskazówki dla osób współtworzących projekt

#### Implementacja techniczna
- **Weryfikacja linków**: Zautomatyzowany skrypt PowerShell sprawdził wszystkie wewnętrzne linki do plików .md
- **Przegląd treści**: Ręcznie sprawdzono kompletność warsztatów i ich przystępność dla początkujących
- **System nawigacji**: Zastosowano spójne wzorce nawigacji między rozdziałami i modułami

#### Uwagi
- **Zakres**: Zmiany wprowadzono wyłącznie w dokumentacji angielskiej
- **Tłumaczenia**: Foldery z tłumaczeniami nie zostały zaktualizowane w tej wersji (automatyczna synchronizacja tłumaczeń nastąpi później)
- **Czas trwania warsztatów**: Ukończone warsztaty zapewniają teraz 3–4 godziny nauki praktycznej

---

### [v3.8.0] - 2025-11-19

#### Zaawansowana dokumentacja: monitorowanie, bezpieczeństwo i wzorce wieloagentowe
**Ta wersja dodaje kompleksowe lekcje na najwyższym poziomie dotyczące integracji Application Insights, wzorców uwierzytelniania i koordynacji wielu agentów na potrzeby wdrożeń produkcyjnych.**

#### Dodano
- **📊 Lekcja integracji Application Insights**: w `docs/pre-deployment/application-insights.md`:
  - wdrażanie ukierunkowane na AZD z automatycznym aprowizowaniem
  - Kompletne szablony Bicep dla Application Insights i Log Analytics
  - Działające aplikacje Python z niestandardową telemetrią (Ponad 1200 wierszy)
  - AI/wzorce monitorowania LLM (tokeny modeli Microsoft Foundry/śledzenie kosztów)
  - 6 diagramów Mermaid (architektura, śledzenie rozproszone, przepływ telemetrii)
  - 3 ćwiczenia praktyczne (alerty, pulpity nawigacyjne, monitorowanie AI)
  - Przykłady zapytań Kusto i strategie optymalizacji kosztów
  - Strumieniowanie metryk na żywo i debugowanie w czasie rzeczywistym
  - 40–50 minut nauki z wzorcami gotowymi do użycia w środowisku produkcyjnym

- **🔐 Lekcja dotycząca wzorców uwierzytelniania i bezpieczeństwa**: w `docs/getting-started/authsecurity.md`:
  - 3 wzorce uwierzytelniania (parametry połączenia, Key Vault, tożsamość zarządzana)
  - Kompletne szablony infrastruktury Bicep do bezpiecznych wdrożeń
  - Kod aplikacji Node.js z integracją Azure SDK
  - 3 kompletne ćwiczenia (włączanie tożsamości zarządzanej, tożsamości przypisanej przez użytkownika, rotacja Key Vault)
  - Najlepsze praktyki bezpieczeństwa i konfiguracje RBAC
  - Przewodnik rozwiązywania problemów i analiza kosztów
  - Gotowe do środowiska produkcyjnego wzorce uwierzytelniania bez haseł

- **🤖 Lekcja dotycząca wzorców koordynacji wielu agentów**: w `docs/pre-deployment/coordination-patterns.md`:
  - 5 wzorców koordynacji (sekwencyjny, równoległy, hierarchiczny, sterowany zdarzeniami, konsensus)
  - Kompletna implementacja usługi orkiestratora (Python/Flask, ponad 1500 wierszy)
  - 3 wyspecjalizowane implementacje agentów (Badacz, Autor, Redaktor)
  - Integracja z Service Bus do kolejkowania komunikatów
  - Zarządzanie stanem systemów rozproszonych za pomocą Cosmos DB
  - 6 diagramów Mermaid przedstawiających interakcje agentów
  - 3 zaawansowane ćwiczenia (obsługa limitu czasu, logika ponawiania prób, wyłącznik obwodu)
  - Zestawienie kosztów ($240-565/miesiąc) ze strategiami optymalizacji
  - Integracja Application Insights na potrzeby monitorowania

#### Ulepszono
- **Rozdział przygotowania do wdrożenia**: Zawiera teraz kompleksowe wzorce monitorowania i koordynacji
- **Rozdział wprowadzający**: Rozszerzono o profesjonalne wzorce uwierzytelniania
- **Gotowość do środowiska produkcyjnego**: Kompleksowe omówienie zagadnień od bezpieczeństwa po obserwowalność
- **Plan kursu**: Zaktualizowano, aby uwzględnić nowe lekcje w rozdziałach 3 i 6

#### Zmieniono
- **Postępy w nauce**: Lepsze uwzględnienie bezpieczeństwa i monitorowania w całym kursie
- **Jakość dokumentacji**: Spójne standardy najwyższej jakości (95-97%) w nowych lekcjach
- **Wzorce produkcyjne**: Kompleksowe omówienie wdrożeń korporacyjnych od początku do końca

#### Ulepszono
- **Doświadczenie programisty**: Jasna ścieżka od programowania do monitorowania produkcyjnego
- **Standardy bezpieczeństwa**: Profesjonalne wzorce uwierzytelniania i zarządzania wpisami tajnymi
- **Obserwowalność**: Kompletna integracja Application Insights z AZD
- **Obciążenia AI**: Wyspecjalizowane monitorowanie modeli Microsoft Foundry i systemów wieloagentowych

#### Zweryfikowano
- ✅ Wszystkie lekcje zawierają kompletny, działający kod (a nie fragmenty kodu)
- ✅ Diagramy Mermaid ułatwiające naukę wizualną (łącznie 19 w 3 lekcjach)
- ✅ Ćwiczenia praktyczne z etapami weryfikacji (łącznie 9)
- ✅ Gotowe do środowiska produkcyjnego szablony Bicep możliwe do wdrożenia za pomocą `azd up`
- ✅ Analiza kosztów i strategie optymalizacji
- ✅ Przewodniki rozwiązywania problemów i najlepsze praktyki
- ✅ Sprawdziany wiedzy z poleceniami weryfikacyjnymi

#### Wyniki oceny dokumentacji
- **docs/pre-deployment/application-insights.md**: - Kompleksowy przewodnik monitorowania
- **docs/getting-started/authsecurity.md**: - Profesjonalne wzorce bezpieczeństwa
- **docs/pre-deployment/coordination-patterns.md**: - Zaawansowane architektury wieloagentowe
- **Ogólnie: nowa zawartość**: - Spójne, wysokie standardy jakości

#### Implementacja techniczna
- **Application Insights**: Log Analytics + niestandardowa telemetria + śledzenie rozproszone
- **Uwierzytelnianie**: Tożsamość zarządzana + Key Vault + wzorce RBAC
- **Wielu agentów**: Service Bus + Cosmos DB + Container Apps + orkiestracja
- **Monitorowanie**: Metryki na żywo + zapytania Kusto + alerty + pulpity nawigacyjne
- **Zarządzanie kosztami**: Strategie próbkowania, zasady przechowywania, kontrola budżetu

### [v3.7.0] - 2025-11-19

#### Udoskonalenia jakości dokumentacji i przykład wykorzystujący nowe modele Microsoft Foundry
**Ta wersja poprawia jakość dokumentacji w całym repozytorium i dodaje kompletny przykład wdrożenia Microsoft Foundry Models z interfejsem czatu gpt-4.1.**

#### Dodano
- **🤖 Przykład czatu Microsoft Foundry Models**: Kompletne wdrożenie gpt-4.1 z działającą implementacją w `examples/azure-openai-chat/`:
  - Kompletna infrastruktura Microsoft Foundry Models (Wdrożenie modelu gpt-4.1)
  - Interfejs czatu wiersza poleceń w Pythonie z historią konwersacji
  - Integracja z Key Vault w celu bezpiecznego przechowywania klucza API
  - Śledzenie wykorzystania tokenów i szacowanie kosztów
  - Ograniczanie szybkości żądań i obsługa błędów
  - Kompleksowy plik README z przewodnikiem wdrożeniowym na 35–45 minut
  - 11 plików gotowych do użycia w środowisku produkcyjnym (Szablony Bicep, aplikacja w Pythonie, konfiguracja)
- **📚 Ćwiczenia dokumentacyjne**: Dodano praktyczne ćwiczenia do przewodnika konfiguracji:
  - Ćwiczenie 1: Konfiguracja wielu środowisk (15 minut)
  - Ćwiczenie 2: Praktyka zarządzania sekretami (10 minut)
  - Jasne kryteria powodzenia i kroki weryfikacji
- **✅ Weryfikacja wdrożenia**: Dodano sekcję weryfikacji do przewodnika wdrażania:
  - Procedury sprawdzania kondycji
  - Lista kontrolna kryteriów powodzenia
  - Oczekiwane wyniki wszystkich poleceń wdrażania
  - Skrócona instrukcja rozwiązywania problemów

#### Udoskonalono
- **Przykłady/README.md**: Zaktualizowano do jakości na poziomie A (93%):
  - Dodano azure-openai-chat do wszystkich odpowiednich sekcji
  - Zaktualizowano liczbę lokalnych przykładów z 3 do 4
  - Dodano do tabeli przykładów aplikacji AI
  - Zintegrowano z sekcją Szybki start dla użytkowników średnio zaawansowanych
  - Dodano do sekcji Szablony Microsoft Foundry
  - Zaktualizowano macierz porównawczą i sekcje dotyczące wyszukiwania technologii
- **Jakość dokumentacji**: Ulepszono z B+ (87%) → A- (92%) w folderze docs:
  - Dodano oczekiwane wyniki do przykładów najważniejszych poleceń
  - Uwzględniono kroki weryfikacji zmian konfiguracji
  - Ulepszono naukę przez praktyczne ćwiczenia

#### Zmieniono
- **Ścieżka nauki**: Lepsza integracja przykładów AI dla osób uczących się na poziomie średnio zaawansowanym
- **Struktura dokumentacji**: Bardziej praktyczne ćwiczenia z jasno określonymi rezultatami
- **Proces weryfikacji**: Dodano jawne kryteria powodzenia do kluczowych procesów

#### Udoskonalono
- **Doświadczenie dewelopera**: Wdrożenie Microsoft Foundry Models trwa teraz 35–45 minut (w porównaniu z 60–90 minutami w przypadku złożonych alternatyw)
- **Przejrzystość kosztów**: Jasne szacunki kosztów ($50-200/miesiąc) dla przykładu Microsoft Foundry Models
- **Ścieżka nauki**: Deweloperzy AI mają jasny punkt startowy dzięki azure-openai-chat
- **Standardy dokumentacji**: Spójne oczekiwane wyniki i kroki weryfikacji

#### Zweryfikowano
- ✅ Przykład Microsoft Foundry Models działa w pełni z `azd up`
- ✅ Wszystkie 11 plików implementacji jest poprawnych składniowo
- ✅ Instrukcje w pliku README odpowiadają rzeczywistemu przebiegowi wdrożenia
- ✅ Zaktualizowano odnośniki do dokumentacji w ponad 8 miejscach
- ✅ Indeks przykładów poprawnie odzwierciedla 4 lokalne przykłady
- ✅ W tabelach nie ma zduplikowanych zewnętrznych odnośników
- ✅ Wszystkie odnośniki nawigacyjne są poprawne

#### Implementacja techniczna
- **Architektura Microsoft Foundry Models**: Wzorzec gpt-4.1 + Key Vault + Container Apps
- **Zabezpieczenia**: Gotowość do użycia tożsamości zarządzanej, sekrety w Key Vault
- **Monitorowanie**: Integracja z Application Insights
- **Zarządzanie kosztami**: Śledzenie tokenów i optymalizacja wykorzystania
- **Wdrażanie**: Pojedyncze `azd up` polecenie do pełnej konfiguracji

### [v3.6.0] - 2025-11-19

#### Duża aktualizacja: przykłady wdrażania aplikacji kontenerowych
**Ta wersja wprowadza kompleksowe, gotowe do użycia w środowisku produkcyjnym przykłady wdrażania aplikacji kontenerowych za pomocą Azure Developer CLI (AZD), wraz z pełną dokumentacją i integracją ze ścieżką nauki.**

#### Dodano
- **🚀 Przykłady aplikacji kontenerowych**: Nowe lokalne przykłady w `examples/container-app/`:
  - [Główny przewodnik](examples/container-app/README.md): Kompleksowy przegląd wdrożeń konteneryzowanych, szybki start, wzorce produkcyjne i zaawansowane
  - [Proste API Flask](../../examples/container-app/simple-flask-api): Przyjazne dla początkujących REST API z możliwością skalowania do zera, sondami kondycji, monitorowaniem i rozwiązywaniem problemów
  - [Architektura mikrousług](../../examples/container-app/microservices): Wdrożenie wielu usług gotowe do użycia w środowisku produkcyjnym (brama API, Product, Order, User, Notification), komunikacja asynchroniczna, Service Bus, Cosmos DB, Azure SQL, śledzenie rozproszone, wdrożenia blue-green/kanarkowe
- **Najlepsze praktyki**: Zabezpieczenia, monitorowanie, optymalizacja kosztów oraz CI/CD dla obciążeń konteneryzowanych
- **Przykłady kodu**: Kompletne `azure.yaml`, szablony Bicep i implementacje usług w wielu językach (Python, Node.js, C#, Go)
- **Testowanie i rozwiązywanie problemów**: Scenariusze testów kompleksowych, polecenia monitorowania, wskazówki dotyczące rozwiązywania problemów

#### Zmieniono
- **README.md**: Zaktualizowano, aby uwzględnić nowe przykłady aplikacji kontenerowych i odsyłać do nich w sekcji „Przykłady lokalne — aplikacje kontenerowe”
- **Przykłady/README.md**: Zaktualizowano, aby wyróżnić przykłady aplikacji kontenerowych, dodać pozycje do macierzy porównawczej i zaktualizować informacje o technologiach/odnośniki do architektury
- **Konspekt kursu i przewodnik do nauki**: Zaktualizowano, aby odwoływać się do nowych przykładów aplikacji kontenerowych i wzorców wdrażania w odpowiednich rozdziałach

#### Zweryfikowano
- ✅ Wszystkie nowe przykłady można wdrożyć za pomocą `azd up` i są zgodne z najlepszymi praktykami
- ✅ Zaktualizowano odnośniki między dokumentami i nawigację
- ✅ Przykłady obejmują scenariusze od początkujących po zaawansowane, w tym produkcyjne mikrousługi

#### Uwagi
- **Zakres**: Tylko angielska dokumentacja i przykłady
- **Następne kroki**: Rozszerzenie o dodatkowe zaawansowane wzorce kontenerowe i automatyzację/CI/CD w przyszłych wydaniach

### [v3.5.0] - 2025-11-19

#### Zmiana nazwy produktu: Microsoft Foundry
**Ta wersja wprowadza kompleksową zmianę nazwy produktu z „Microsoft Foundry” na „Microsoft Foundry” w całej angielskiej dokumentacji, odzwierciedlając oficjalną zmianę nazwy wprowadzoną przez Microsoft.**

#### Zmieniono
- **🔄 Aktualizacja nazwy produktu**: Pełna zmiana nazwy z „Microsoft Foundry” na „Microsoft Foundry”
  - Zaktualizowano wszystkie odwołania w angielskiej dokumentacji w folderze `docs/` folderze
  - Zmieniono nazwę folderu: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Zmieniono nazwę pliku: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Łącznie: zaktualizowano 23 odwołania w treści w 7 plikach dokumentacji

- **📁 Zmiany w strukturze folderów**:
  - `docs/ai-foundry/` zmieniono nazwę na `docs/microsoft-foundry/`
  - Zaktualizowano wszystkie odnośniki między dokumentami, aby odzwierciedlały nową strukturę folderów
  - Zweryfikowano odnośniki nawigacyjne w całej dokumentacji

- **📄 Zmiany nazw plików**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Zaktualizowano wszystkie linki wewnętrzne, aby wskazywały nową nazwę pliku

#### Zaktualizowane pliki
- **Dokumentacja rozdziałów** (7 plików):
  - `docs/microsoft-foundry/ai-model-deployment.md` - Zaktualizowano 3 odnośniki nawigacyjne
  - `docs/microsoft-foundry/ai-workshop-lab.md` - Zaktualizowano 4 odwołania do nazwy produktu
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Już używa nazwy Microsoft Foundry (z poprzednich aktualizacji)
  - `docs/microsoft-foundry/production-ai-practices.md` - Zaktualizowano 3 odwołania (przegląd, opinie społeczności, dokumentacja)
  - `docs/getting-started/azd-basics.md` - Zaktualizowano 4 odnośniki między dokumentami
  - `docs/getting-started/first-project.md` - Zaktualizowano 2 odnośniki nawigacyjne do rozdziałów
  - `docs/getting-started/installation.md` - Zaktualizowano 2 odnośniki do kolejnego rozdziału
  - `docs/troubleshooting/ai-troubleshooting.md` - Zaktualizowano 3 odwołania (nawigacja, społeczność Discord)
  - `docs/troubleshooting/common-issues.md` - Zaktualizowano 1 odnośnik nawigacyjny
  - `docs/troubleshooting/debugging.md` - Zaktualizowano 1 odnośnik nawigacyjny

- **Pliki struktury kursu** (2 pliki):
  - `README.md` - Zaktualizowano 17 odwołań (przegląd kursu, tytuły rozdziałów, sekcja szablonów, informacje od społeczności)
  - `course-outline.md` - Zaktualizowano 14 odwołań (przegląd, cele nauki, materiały do rozdziałów)

#### Zweryfikowano
- ✅ W angielskiej dokumentacji nie pozostały żadne odwołania do ścieżki folderu „ai-foundry”
- ✅ W angielskiej dokumentacji nie pozostały żadne odwołania do nazwy produktu „Microsoft Foundry”
- ✅ Wszystkie odnośniki nawigacyjne działają z nową strukturą folderów
- ✅ Pomyślnie zmieniono nazwy plików i folderów
- ✅ Zweryfikowano odnośniki między rozdziałami

#### Uwagi
- **Zakres**: Zmiany zastosowano tylko w angielskiej dokumentacji w folderze `docs/` folderze
- **Tłumaczenia**: Foldery z tłumaczeniami (`translations/`) nie zostały zaktualizowane w tej wersji
- **Warsztaty**: Materiały warsztatowe (`workshop/`) nie zostały zaktualizowane w tej wersji
- **Przykłady**: Pliki przykładów mogą nadal zawierać poprzednie nazewnictwo (zostanie to uwzględnione w przyszłej aktualizacji)
- **Linki zewnętrzne**: Zewnętrzne adresy URL i odwołania do repozytorium GitHub pozostają bez zmian

#### Przewodnik migracji dla współtwórców
Jeśli masz lokalne gałęzie lub dokumentację odwołującą się do poprzedniej struktury:
1. Zaktualizuj odwołania do folderów: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Zaktualizuj odwołania do plików: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Zastąp nazwę produktu: „Microsoft Foundry” → „Microsoft Foundry”
4. Sprawdź, czy wszystkie wewnętrzne odnośniki do dokumentacji nadal działają

---

### [v3.4.0] - 2025-10-24

#### Udoskonalenia podglądu infrastruktury i weryfikacji
**Ta wersja wprowadza kompleksową obsługę nowej funkcji podglądu w Azure Developer CLI i poprawia komfort korzystania z warsztatów.**

#### Dodano
- **🧪 Dokumentacja funkcji azd provision --preview**: Kompleksowe omówienie nowej funkcji podglądu infrastruktury
  - Informacje o poleceniu i przykłady użycia w ściągawce
  - Szczegółowa integracja z przewodnikiem aprowizacji wraz z przypadkami użycia i korzyściami
  - Integracja kontroli przed wdrożeniem na potrzeby bezpieczniejszej weryfikacji wdrożenia
  - Aktualizacje przewodnika dla początkujących, obejmujące praktyki wdrażania stawiające bezpieczeństwo na pierwszym miejscu
- **🚧 Baner informujący o stanie warsztatów**: Profesjonalny baner HTML informujący o stanie prac nad warsztatami
  - Gradientowy projekt ze wskaźnikami prac, ułatwiający jasne przekazywanie informacji użytkownikom
  - Znacznik czasu ostatniej aktualizacji zapewniający przejrzystość
  - Responsywny projekt dostosowany do urządzeń mobilnych

#### Ulepszono
- **Bezpieczeństwo infrastruktury**: Funkcję podglądu zintegrowano z dokumentacją wdrażania
- **Weryfikacja przed wdrożeniem**: Zautomatyzowane skrypty obejmują teraz testowanie podglądu infrastruktury
- **Przepływ pracy dewelopera**: Zaktualizowano sekwencje poleceń, aby uwzględnić podgląd jako najlepszą praktykę
- **Korzystanie z warsztatów**: Jasno określono oczekiwania użytkowników dotyczące stanu prac nad materiałami

#### Zmieniono
- **Najlepsze praktyki wdrażania**: Zalecanym podejściem jest teraz przepływ pracy z podglądem na pierwszym miejscu
- **Przebieg dokumentacji**: Walidację infrastruktury przeniesiono na wcześniejszy etap nauki
- **Prezentacja warsztatów**: Profesjonalna informacja o stanie prac z jasno określonym harmonogramem

#### Udoskonalono
- **Podejście stawiające bezpieczeństwo na pierwszym miejscu**: Zmiany w infrastrukturze można teraz zweryfikować przed wdrożeniem
- **Współpraca zespołowa**: Można udostępniać wyniki podglądu do przeglądu i zatwierdzenia
- **Świadomość kosztów**: Lepsze zrozumienie kosztów zasobów przed ich aprowizacją
- **Ograniczanie ryzyka**: Mniej nieudanych wdrożeń dzięki wcześniejszej weryfikacji

#### Implementacja techniczna
- **Integracja z wieloma dokumentami**: Funkcję podglądu opisano w 4 kluczowych plikach
- **Wzorce poleceń**: Spójna składnia i przykłady w całej dokumentacji
- **Integracja najlepszych praktyk**: Podgląd uwzględniono w przepływach pracy i skryptach weryfikacyjnych
- **Wskaźniki wizualne**: Wyraźne oznaczenia NOWOŚCI ułatwiające odnalezienie funkcji

#### Infrastruktura warsztatów
- **Przekazywanie informacji o stanie**: Profesjonalny baner HTML ze stylizacją gradientową
- **Doświadczenie użytkownika**: Jasno przedstawiony stan prac zapobiega nieporozumieniom
- **Profesjonalna prezentacja**: Utrzymuje wiarygodność repozytorium, a zarazem jasno określa oczekiwania
- **Przejrzystość harmonogramu**: Znacznik ostatniej aktualizacji: październik 2025 r., zapewniający rozliczalność

### [v3.3.0] - 2025-09-24

#### Udoskonalone materiały warsztatowe i interaktywna nauka
**Ta wersja wprowadza kompleksowe materiały warsztatowe z interaktywnymi przewodnikami w przeglądarce i uporządkowanymi ścieżkami nauki.**

#### Dodano
- **🎥 Interaktywny przewodnik warsztatowy**: Warsztaty w przeglądarce z możliwością podglądu w MkDocs
- **📝 Uporządkowane instrukcje warsztatowe**: 7-etapowa ścieżka nauki, od poznawania po dostosowywanie
  - 0-Wprowadzenie: Omówienie warsztatów i konfiguracja
  - 1-Wybór-szablonu-AI: Wyszukiwanie i wybór szablonu
  - 2-Weryfikacja-szablonu-AI: Procedury wdrażania i weryfikacji
  - 3-Analiza-szablonu-AI: Poznawanie architektury szablonu
  - 4-Konfiguracja-szablonu-AI: Konfiguracja i dostosowywanie
  - 5-Dostosowywanie-szablonu-AI: Zaawansowane modyfikacje i iteracje
  - 6-Usuwanie-infrastruktury: Czyszczenie i zarządzanie zasobami
  - 7-Podsumowanie: Podsumowanie i kolejne kroki
- **🛠️ Narzędzia warsztatowe**: Konfiguracja MkDocs z motywem Material zapewniająca lepsze doświadczenie nauki
- **🎯 Praktyczna ścieżka nauki**: 3-etapowa metodyka (Poznawanie → Wdrażanie → Dostosowywanie)
- **📱 Integracja z GitHub Codespaces**: Bezproblemowa konfiguracja środowiska deweloperskiego

#### Ulepszono
- **Laboratorium warsztatowe AI**: Rozszerzono o kompleksową, uporządkowaną ścieżkę nauki trwającą 2–3 godziny
- **Dokumentacja warsztatów**: Profesjonalna prezentacja z nawigacją i materiałami wizualnymi
- **Postępy w nauce**: Jasne instrukcje krok po kroku — od wyboru szablonu po wdrożenie produkcyjne
- **Doświadczenie dewelopera**: Zintegrowane narzędzia usprawniające przepływy pracy deweloperskiej

#### Udoskonalono
- **Dostępność**: Interfejs w przeglądarce z wyszukiwaniem, funkcją kopiowania i przełączaniem motywu
- **Nauka we własnym tempie**: Elastyczna struktura warsztatów dostosowana do różnego tempa nauki
- **Zastosowanie praktyczne**: Scenariusze wdrażania szablonów AI z życia wzięte
- **Integracja ze społecznością**: Integracja z Discordem na potrzeby wsparcia i współpracy podczas warsztatów

#### Funkcje warsztatów
- **Wbudowane wyszukiwanie**: Szybkie wyszukiwanie słów kluczowych i lekcji
- **Kopiowanie bloków kodu**: Funkcja kopiowania po najechaniu kursorem dla wszystkich przykładów kodu
- **Przełączanie motywu**: Ciemny/obsługa trybu jasnego, dostosowana do różnych preferencji
- **Materiały wizualne**: Zrzuty ekranu i diagramy ułatwiające zrozumienie
- **Integracja pomocy**: Bezpośredni dostęp do Discorda, gdzie można uzyskać pomoc społeczności

### [v3.2.0] - 2025-09-17

#### Znacząca przebudowa nawigacji i system nauki oparty na rozdziałach
**Ta wersja wprowadza kompleksową strukturę nauki opartą na rozdziałach oraz usprawnioną nawigację w całym repozytorium.**

#### Dodano
- **📚 System nauki oparty na rozdziałach**: Przebudowano cały kurs, dzieląc go na 8 kolejnych rozdziałów nauki
  - Rozdział 1: Podstawy i szybki start (⭐ - 30–45 min)
  - Rozdział 2: Programowanie z podejściem AI-first (⭐⭐ - 1–2 godz.)
  - Rozdział 3: Konfiguracja i uwierzytelnianie (⭐⭐ - 45–60 min)
  - Rozdział 4: Infrastruktura jako kod i wdrażanie (⭐⭐⭐ - 1–1,5 godz.)
  - Rozdział 5: Rozwiązania wieloagentowe AI (⭐⭐⭐⭐ - 2–3 godz.)
  - Rozdział 6: Weryfikacja i planowanie przed wdrożeniem (⭐⭐ - 1 godz.)
  - Rozdział 7: Rozwiązywanie problemów i debugowanie (⭐⭐ - 1–1,5 godz.)
  - Rozdział 8: Wzorce produkcyjne i korporacyjne (⭐⭐⭐⭐ - 2–3 godz.)
- **📚 Kompleksowy system nawigacji**: Spójne nagłówki i stopki nawigacyjne w całej dokumentacji
- **🎯 Śledzenie postępów**: Lista kontrolna ukończenia kursu i system weryfikacji wiedzy
- **🗺Wskazówki dotyczące ścieżki nauki**: Jasno określone punkty rozpoczęcia dla różnych poziomów doświadczenia i celów
- **🔗 Nawigacja z odsyłaczami**: Powiązane rozdziały i wymagania wstępne są wyraźnie połączone

#### Ulepszono
- **Strukturę README**: Przekształcono w uporządkowaną platformę nauki z organizacją opartą na rozdziałach
- **Nawigację po dokumentacji**: Każda strona zawiera teraz informacje o rozdziale i wskazówki dotyczące dalszej nauki
- **Organizację szablonów**: Przykłady i szablony przypisano do odpowiednich rozdziałów nauki
- **Integrację zasobów**: Ściągi, często zadawane pytania i przewodniki do nauki powiązano z odpowiednimi rozdziałami
- **Integrację warsztatów**: Ćwiczenia praktyczne powiązano z celami nauki wielu rozdziałów

#### Zmieniono
- **Kolejność nauki**: Zamiast liniowej dokumentacji wprowadzono elastyczną naukę opartą na rozdziałach
- **Umiejscowienie konfiguracji**: Przeniesiono przewodnik konfiguracji do rozdziału 3, aby zapewnić lepszy tok nauki
- **Integrację treści AI**: Lepiej zintegrowano treści dotyczące AI w całym procesie nauki
- **Treści produkcyjne**: Zaawansowane wzorce zebrano w rozdziale 8 z myślą o osobach uczących się rozwiązań korporacyjnych

#### Ulepszono
- **Doświadczenie użytkownika**: Dodano czytelne ścieżki nawigacyjne i wskaźniki postępów w rozdziałach
- **Dostępność**: Ujednolicono wzorce nawigacji, aby ułatwić poruszanie się po kursie
- **Profesjonalną prezentację**: Wprowadzono strukturę kursu na wzór uniwersytecki, odpowiednią do szkoleń akademickich i korporacyjnych
- **Efektywność nauki**: Skrócono czas wyszukiwania odpowiednich treści dzięki lepszej organizacji

#### Implementacja techniczna
- **Nagłówki nawigacyjne**: Ujednolicono nawigację po rozdziałach w ponad 40 plikach dokumentacji
- **Nawigację w stopce**: Ujednolicono wskazówki dotyczące dalszej nauki i wskaźniki ukończenia rozdziałów
- **Linkowanie**: Wdrożono kompleksowy system linków wewnętrznych łączący powiązane zagadnienia
- **Mapowanie rozdziałów**: Szablony i przykłady wyraźnie powiązano z celami nauki

#### Ulepszenie przewodnika do nauki
- **📚 Kompleksowe cele nauki**: Przebudowano przewodnik do nauki, dostosowując go do systemu 8 rozdziałów
- **🎯 Ocena oparta na rozdziałach**: Każdy rozdział zawiera konkretne cele nauki i ćwiczenia praktyczne
- **📋 Śledzenie postępów**: Tygodniowy harmonogram nauki z mierzalnymi wynikami i listami kontrolnymi ukończenia
- **❓ Pytania sprawdzające**: Pytania sprawdzające wiedzę dla każdego rozdziału, powiązane z profesjonalnymi efektami nauki
- **🛠Ćwiczenia praktyczne**: Zajęcia praktyczne z rzeczywistymi scenariuszami wdrażania i rozwiązywania problemów
- **📊 Rozwój umiejętności**: Jasna ścieżka od podstawowych koncepcji do wzorców korporacyjnych, z naciskiem na rozwój kariery
- **🎓 System certyfikacji**: Efekty rozwoju zawodowego i system wyróżnień społeczności
- **⏱Zarządzanie harmonogramem**: Ustrukturyzowany, 10-tygodniowy plan nauki z weryfikacją kamieni milowych

### [v3.1.0] - 2025-09-17

#### Ulepszone rozwiązania wieloagentowe AI
**Ta wersja udoskonala wieloagentowe rozwiązanie dla handlu detalicznego, zapewniając lepsze nazewnictwo agentów i ulepszoną dokumentację.**

#### Zmieniono
- **Terminologię wieloagentową**: W całym wieloagentowym rozwiązaniu dla handlu detalicznego zastąpiono określenie „agent Cora” określeniem „agent Customer”, aby ułatwić zrozumienie
- **Architekturę agentów**: Zaktualizowano całą dokumentację, szablony ARM i przykłady kodu, aby stosowały spójne nazewnictwo „Customer agent”
- **Przykłady konfiguracji**: Unowocześniono wzorce konfiguracji agentów, stosując zaktualizowane konwencje nazewnictwa
- **Spójność dokumentacji**: Zadbano o to, aby we wszystkich odwołaniach stosowano profesjonalne i opisowe nazwy agentów

#### Ulepszono
- **Pakiet szablonów ARM**: Zaktualizowano retail-multiagent-arm-template, dodając odwołania do agenta Customer
- **Diagramy architektury**: Odświeżono diagramy Mermaid, aktualizując nazewnictwo agentów
- **Przykłady kodu**: Klasy Pythona i przykłady implementacji używają teraz nazwy CustomerAgent
- **Zmienne środowiskowe**: Zaktualizowano wszystkie skrypty wdrożeniowe, aby stosowały konwencje CUSTOMER_AGENT_NAME nazewnictwa

#### Ulepszono
- **Doświadczenie programisty**: Dokumentacja jaśniej opisuje role i zakresy odpowiedzialności agentów
- **Gotowość do wdrożeń produkcyjnych**: Lepsze dostosowanie do korporacyjnych konwencji nazewnictwa
- **Materiały edukacyjne**: Bardziej intuicyjne nazewnictwo agentów na potrzeby nauki
- **Użyteczność szablonów**: Uproszczono zrozumienie funkcji agentów i wzorców wdrażania

#### Szczegóły techniczne
- Zaktualizowano diagramy architektury Mermaid, dodając odwołania do CustomerAgent
- W przykładach w Pythonie zastąpiono nazwy klas CoraAgent nazwami CustomerAgent
- Zmieniono konfiguracje JSON szablonów ARM, aby używały typu agenta „customer”
- Zaktualizowano zmienne środowiskowe z CORA_AGENT_* na CUSTOMER_AGENT_* wzorce
- Odświeżono wszystkie polecenia wdrożeniowe i konfiguracje kontenerów

### [v3.0.0] - 2025-09-12

#### Najważniejsze zmiany — koncentracja na programistach AI i integracja z Microsoft Foundry
**Ta wersja przekształca repozytorium w kompleksowy zasób edukacyjny poświęcony AI, zintegrowany z Microsoft Foundry.**

#### Dodano
- **🤖 Ścieżkę nauki AI-first**: Całkowicie przebudowano, nadając priorytet programistom i inżynierom AI
- **Przewodnik integracji z Microsoft Foundry**: Kompleksowa dokumentacja dotycząca łączenia AZD z usługami Microsoft Foundry
- **Wzorce wdrażania modeli AI**: Szczegółowy przewodnik obejmujący wybór modeli, konfigurację i strategie wdrożeń produkcyjnych
- **Warsztat AI**: Praktyczne, 2–3-godzinne warsztaty dotyczące przekształcania aplikacji AI w rozwiązania gotowe do wdrożenia za pomocą AZD
- **Najlepsze praktyki dotyczące produkcyjnego AI**: Wzorce gotowe do zastosowań korporacyjnych, służące do skalowania, monitorowania i zabezpieczania obciążeń AI
- **Przewodnik rozwiązywania problemów dotyczących AI**: Kompleksowe wskazówki dotyczące rozwiązywania problemów z modelami Microsoft Foundry, Cognitive Services i wdrażaniem AI
- **Galeria szablonów AI**: Wyróżniona kolekcja szablonów Microsoft Foundry z ocenami złożoności
- **Materiały warsztatowe**: Kompletna struktura warsztatów z ćwiczeniami praktycznymi i materiałami referencyjnymi

#### Ulepszono
- **Strukturę README**: Skoncentrowano na programistach AI, uwzględniając dane o zainteresowaniu społeczności Microsoft Foundry na Discordzie, wynoszącym 45%
- **Ścieżki nauki**: Oprócz tradycyjnych ścieżek dla studentów i inżynierów DevOps dodano osobną ścieżkę dla programistów AI
- **Rekomendacje szablonów**: Wyróżniono szablony AI, w tym azure-search-openai-demo, contoso-chat i openai-chat-app-quickstart
- **Integrację ze społecznością**: Rozszerzono pomoc społeczności na Discordzie, dodając kanały i dyskusje poświęcone AI

#### Bezpieczeństwo i gotowość produkcyjna
- **Wzorce tożsamości zarządzanej**: Konfiguracje uwierzytelniania i zabezpieczeń specyficzne dla AI
- **Optymalizacja kosztów**: Śledzenie użycia tokenów i kontrola budżetu dla obciążeń AI
- **Wdrażanie w wielu regionach**: Strategie globalnego wdrażania aplikacji AI
- **Monitorowanie wydajności**: Metryki specyficzne dla AI i integracja z Application Insights

#### Jakość dokumentacji
- **Liniowa struktura kursu**: Logiczna kolejność nauki: od podstaw po zaawansowane wzorce wdrażania AI
- **Zweryfikowane adresy URL**: Sprawdzono, czy wszystkie linki do zewnętrznych repozytoriów są poprawne i dostępne
- **Kompletne materiały referencyjne**: Sprawdzono poprawność i działanie wszystkich linków do dokumentacji wewnętrznej
- **Gotowość produkcyjna**: Korporacyjne wzorce wdrażania wraz z przykładami z rzeczywistych zastosowań

### [v2.0.0] - 2025-09-09

#### Najważniejsze zmiany — przebudowa repozytorium i profesjonalne ulepszenia
**Ta wersja wprowadza znaczącą przebudowę struktury repozytorium i sposobu prezentacji treści.**

#### Dodano
- **Ustrukturyzowane ramy nauki**: Wszystkie strony dokumentacji zawierają teraz sekcje Wprowadzenie, Cele nauki i Efekty nauki
- **System nawigacji**: Dodano linki do poprzedniej/i następnej lekcji w całej dokumentacji, aby ułatwić naukę według wskazanej kolejności
- **Przewodnik do nauki**: Dodano kompleksowy plik study-guide.md z celami nauki, ćwiczeniami i materiałami do oceny
- **Profesjonalną prezentację**: Usunięto wszystkie ikony emoji, aby poprawić dostępność i profesjonalny wygląd
- **Ulepszoną strukturę treści**: Udoskonalono organizację i układ materiałów edukacyjnych

#### Zmieniono
- **Format dokumentacji**: Ujednolicono format całej dokumentacji, stosując spójną strukturę ukierunkowaną na naukę
- **Przebieg nawigacji**: Wprowadzono logiczną kolejność przechodzenia przez wszystkie materiały edukacyjne
- **Prezentację treści**: Zastąpiono elementy dekoracyjne przejrzystym, profesjonalnym formatowaniem
- **Strukturę linków**: Zaktualizowano wszystkie linki wewnętrzne, aby obsługiwały nowy system nawigacji

#### Ulepszono
- **Dostępność**: Usunięto zależność od emoji, aby poprawić zgodność z czytnikami ekranu
- **Profesjonalny wygląd**: Wprowadzono przejrzystą prezentację w stylu akademickim, odpowiednią do nauki w środowisku korporacyjnym
- **Doświadczenie edukacyjne**: Zastosowano ustrukturyzowane podejście z jasno określonymi celami i efektami każdej lekcji
- **Organizację treści**: Usprawniono logiczny układ i powiązania między pokrewnymi tematami

### [v1.0.0] - 2025-09-09

#### Pierwsze wydanie — kompleksowe repozytorium materiałów edukacyjnych AZD

#### Dodano
- **Podstawową strukturę dokumentacji**
  - Kompletną serię przewodników dla początkujących
  - Kompleksową dokumentację wdrażania i aprowizacji
  - Szczegółowe materiały dotyczące rozwiązywania problemów i debugowania
  - Narzędzia i procedury weryfikacji przed wdrożeniem

- **Moduł dla początkujących**
  - Podstawy AZD: kluczowe pojęcia i terminologia
  - Przewodnik instalacji: instrukcje konfiguracji właściwe dla danej platformy
  - Przewodnik konfiguracji: konfiguracja środowiska i uwierzytelnianie
  - Samouczek pierwszego projektu: praktyczna nauka krok po kroku

- **Moduł wdrażania i aprowizacji**
  - Przewodnik wdrażania: pełna dokumentacja przepływu pracy
  - Przewodnik aprowizacji: infrastruktura jako kod z użyciem Bicep
  - Najlepsze praktyki dotyczące wdrożeń produkcyjnych
  - Wzorce architektury wielousługowej

- **Moduł weryfikacji przed wdrożeniem**
  - Planowanie pojemności: weryfikacja dostępności zasobów platformy Azure
  - Wybór jednostki SKU: kompleksowe wskazówki dotyczące poziomów usług
  - Kontrole przed wdrożeniem: zautomatyzowane skrypty weryfikacyjne (PowerShell i Bash)
  - Narzędzia do szacowania kosztów i planowania budżetu

- **Moduł rozwiązywania problemów**
  - Typowe problemy: często napotykane trudności i ich rozwiązania
  - Przewodnik debugowania: systematyczne metody rozwiązywania problemów
  - Zaawansowane techniki i narzędzia diagnostyczne
  - Monitorowanie i optymalizacja wydajności

- **Materiały i źródła**
  - Ściąga poleceń: szybkie zestawienie najważniejszych poleceń
  - Słowniczek: kompleksowe definicje terminów i skrótów
  - Często zadawane pytania: szczegółowe odpowiedzi na typowe pytania
  - Linki do zewnętrznych zasobów i kontakty ze społecznością

- **Przykłady i szablony**
  - Przykładowa prosta aplikacja internetowa
  - Szablon wdrożenia witryny statycznej
  - Konfiguracja aplikacji kontenerowej
  - Wzorce integracji z bazą danych
  - Przykłady architektury mikrousług
  - Implementacje funkcji bezserwerowych

#### Funkcje
- **Obsługa wielu platform**: Przewodniki instalacji i konfiguracji dla systemów Windows, macOS i Linux
- **Różne poziomy umiejętności**: Treści przeznaczone dla odbiorców od studentów po zawodowych programistów
- **Praktyczne podejście**: Ćwiczenia praktyczne i scenariusze z rzeczywistego świata
- **Kompleksowy zakres**: Od podstawowych pojęć po zaawansowane wzorce korporacyjne
- **Podejście stawiające bezpieczeństwo na pierwszym miejscu**: Najlepsze praktyki dotyczące bezpieczeństwa uwzględniono w całym materiale
- **Optymalizacja kosztów**: Wskazówki dotyczące ekonomicznych wdrożeń i zarządzania zasobami

#### Jakość dokumentacji
- **Szczegółowe przykłady kodu**: Praktyczne, przetestowane przykłady kodu
- **Instrukcje krok po kroku**: Jasne, praktyczne wskazówki
- **Kompleksowa obsługa błędów**: Rozwiązywanie typowych problemów
- **Uwzględnienie najlepszych praktyk**: Standardy i zalecenia branżowe
- **Zgodność wersji**: Aktualne informacje o najnowszych usługach platformy Azure i funkcjach azd

## Planowane przyszłe ulepszenia

### Wersja 3.1.0 (Planowane)
#### Rozszerzenie platform AI
- **Obsługa wielu modeli**: Wzorce integracji z Hugging Face, Azure Machine Learning i modelami niestandardowymi
- **Platformy agentów AI**: Szablony wdrożeń LangChain, Semantic Kernel i AutoGen
- **Zaawansowane wzorce RAG**: Opcje baz danych wektorowych wykraczające poza Azure AI Search (Pinecone, Weaviate itp.)
- **Obserwowalność AI**: Ulepszone monitorowanie wydajności modeli, użycia tokenów i jakości odpowiedzi

#### Doświadczenie programisty
- **Rozszerzenie dla VS Code**: Zintegrowane środowisko programistyczne AZD i Microsoft Foundry
- **Integracja z GitHub Copilot**: Generowanie szablonów AZD wspomagane przez AI
- **Interaktywne samouczki**: Praktyczne ćwiczenia programistyczne ze zautomatyzowaną weryfikacją scenariuszy AI
- **Materiały wideo**: Uzupełniające samouczki wideo dla osób uczących się wizualnie, koncentrujące się na wdrażaniu AI

### Wersja 4.0.0 (Planowane)
#### Korporacyjne wzorce AI
- **Struktura zarządzania**: Zarządzanie modelami AI, zgodność z przepisami i ścieżki audytu
- **Wielodostępne AI**: Wzorce obsługi wielu klientów przy użyciu odizolowanych usług AI
- **Wdrażanie AI na brzegu sieci**: Integracja z Azure IoT Edge i wystąpieniami kontenerów
- **Hybrydowe AI w chmurze**: Wzorce wdrażania obciążeń AI w wielu chmurach i środowiskach hybrydowych

#### Zaawansowane funkcje
- **Automatyzacja potoków AI**: Integracja MLOps z potokami Azure Machine Learning
- **Zaawansowane zabezpieczenia**: Wzorce modelu zerowego zaufania, prywatne punkty końcowe i zaawansowana ochrona przed zagrożeniami
- **Optymalizacja wydajności**: Zaawansowane strategie dostrajania i skalowania aplikacji AI o dużej przepustowości
- **Globalna dystrybucja**: Wzorce dostarczania treści i buforowania na brzegu sieci dla aplikacji AI

### Wersja 3.0.0 (Planowane) — Zastąpione przez bieżące wydanie
#### Proponowane dodatki — wdrożone już w wersji v3.0.0
- ✅ **Treści poświęcone AI**: Kompleksowa integracja z Microsoft Foundry (Ukończono)
- ✅ **Interaktywne samouczki**: Praktyczny warsztat AI (Ukończono)
- ✅ **Moduł zaawansowanych zabezpieczeń**: Wzorce zabezpieczeń specyficzne dla AI (Ukończono)
- ✅ **Optymalizacja wydajności**: Strategie dostrajania obciążeń AI (Ukończono)

### Wersja 2.1.0 (Planowane) - Częściowo wdrożono w wersji 3.0.0
#### Drobne ulepszenia — część ukończona w bieżącym wydaniu
- ✅ **Dodatkowe przykłady**: Scenariusze wdrażania skoncentrowane na AI (Ukończono)
- ✅ **Rozszerzone FAQ**: Pytania dotyczące AI i rozwiązywanie problemów (Ukończono)
- **Integracja narzędzi**: Rozszerzone przewodniki dotyczące integracji z IDE i edytorami
- ✅ **Rozszerzenie monitorowania**: Wzorce monitorowania i alertów dotyczące AI (Ukończono)

#### Nadal planowane na przyszłe wydanie
- **Dokumentacja przyjazna urządzeniom mobilnym**: Responsywny projekt z myślą o nauce na urządzeniach mobilnych
- **Dostęp offline**: Pakiety dokumentacji do pobrania
- **Rozszerzona integracja z IDE**: Rozszerzenie VS Code do pracy z AZD + AI
- **Panel społeczności**: Bieżące statystyki społeczności i śledzenie wkładu

## Współtworzenie dziennika zmian

### Zgłaszanie zmian
Współtworząc to repozytorium, pamiętaj, aby wpisy w dzienniku zmian zawierały:

1. **Numer wersji**: Zgodny z semantycznym wersjonowaniem (major.minor.patch)
2. **Data**: Data wydania lub aktualizacji w formacie YYYY-MM-DD
3. **Kategoria**: Dodano, Zmieniono, Wycofano, Usunięto, Naprawiono, Bezpieczeństwo
4. **Jasny opis**: Zwięzły opis wprowadzonych zmian
5. **Ocena wpływu**: Wpływ zmian na dotychczasowych użytkowników

### Kategorie zmian

#### Dodano
- Nowe funkcje, sekcje dokumentacji lub możliwości
- Nowe przykłady, szablony lub materiały edukacyjne
- Dodatkowe narzędzia, skrypty lub programy użytkowe

#### Zmieniono
- Modyfikacje istniejących funkcji lub dokumentacji
- Aktualizacje poprawiające przejrzystość lub dokładność
- Zmiany struktury treści lub jej organizacji

#### Wycofano
- Funkcje lub podejścia stopniowo wycofywane z użycia
- Sekcje dokumentacji zaplanowane do usunięcia
- Metody, dla których istnieją lepsze alternatywy

#### Usunięto
- Funkcje, dokumentacja lub przykłady, które straciły aktualność
- Nieaktualne informacje lub wycofane podejścia
- Zduplikowane lub scalone treści

#### Naprawiono
- Poprawki błędów w dokumentacji lub kodzie
- Rozwiązanie zgłoszonych problemów i usterek
- Poprawa dokładności lub funkcjonalności

#### Bezpieczeństwo
- Ulepszenia lub poprawki związane z bezpieczeństwem
- Aktualizacje dotyczące najlepszych praktyk w zakresie bezpieczeństwa
- Usunięcie luk w zabezpieczeniach

### Wytyczne dotyczące semantycznego wersjonowania

#### Wersja główna (X.0.0)
- Zmiany niezgodne, które wymagają działania ze strony użytkownika
- Znaczące zmiany struktury treści lub jej organizacji
- Zmiany modyfikujące podstawowe podejście lub metodologię

#### Wersja pomniejsza (X.Y.0)
- Nowe funkcje lub dodatkowe treści
- Ulepszenia zachowujące zgodność wsteczną
- Dodatkowe przykłady, narzędzia lub zasoby

#### Wersja poprawkowa (X.Y.Z)
- Poprawki błędów i korekty
- Drobne ulepszenia istniejących treści
- Doprecyzowania i niewielkie ulepszenia

## Opinie i sugestie społeczności

Aktywnie zachęcamy społeczność do przekazywania opinii, które pomogą ulepszyć ten materiał edukacyjny:

### Jak przekazywać opinie
- **Zgłoszenia GitHub**: Zgłaszaj problemy lub proponuj ulepszenia (Zgłoszenia dotyczące AI mile widziane)
- **Dyskusje na Discordzie**: Dziel się pomysłami i angażuj się w życie społeczności Microsoft Foundry
- **Pull requesty**: Wprowadzaj bezpośrednie ulepszenia treści, zwłaszcza szablonów i przewodników dotyczących AI
- **Discord Microsoft Foundry**: Dołącz do #kanału Azure poświęconego dyskusjom o AZD + AI
- **Fora społeczności**: Bierz udział w szerszych dyskusjach dla deweloperów Azure

### Kategorie opinii
- **Poprawność treści dotyczących AI**: Korekty informacji o integracji usług AI i wdrażaniu
- **Doświadczenie edukacyjne**: Sugestie dotyczące ulepszenia ścieżki nauki dla deweloperów AI
- **Brakujące treści dotyczące AI**: Prośby o dodatkowe szablony, wzorce lub przykłady dotyczące AI
- **Dostępność**: Ulepszenia z myślą o zróżnicowanych potrzebach edukacyjnych
- **Integracja narzędzi AI**: Sugestie dotyczące lepszej integracji z przepływem pracy przy tworzeniu rozwiązań AI
- **Wzorce AI w środowisku produkcyjnym**: Prośby o wzorce wdrażania AI w przedsiębiorstwach

### Zobowiązania dotyczące odpowiedzi
- **Odpowiedź na zgłoszenie**: W ciągu 48 godzin w przypadku zgłoszonych problemów
- **Prośby o nowe funkcje**: Ocena w ciągu jednego tygodnia
- **Wkład społeczności**: Weryfikacja w ciągu jednego tygodnia
- **Problemy z bezpieczeństwem**: Natychmiastowy priorytet i przyspieszona odpowiedź

## Harmonogram konserwacji

### Regularne aktualizacje
- **Comiesięczne przeglądy**: Weryfikacja poprawności treści i linków
- **Aktualizacje kwartalne**: Znaczące uzupełnienia i ulepszenia treści
- **Przeglądy półroczne**: Kompleksowa reorganizacja i ulepszenia
- **Wydania roczne**: Aktualizacje wersji głównej z istotnymi ulepszeniami

### Monitorowanie i zapewnianie jakości
- **Testowanie automatyczne**: Regularna weryfikacja przykładów kodu i linków
- **Uwzględnianie opinii społeczności**: Regularne wprowadzanie sugestii użytkowników
- **Aktualizacje technologii**: Dostosowanie do najnowszych usług Azure i wydań azd
- **Audyty dostępności**: Regularny przegląd pod kątem zasad projektowania uwzględniającego różnorodność

## Zasady wsparcia wersji

### Wsparcie bieżącej wersji
- **Najnowsza wersja główna**: Pełne wsparcie i regularne aktualizacje
- **Poprzednia wersja główna**: Aktualizacje zabezpieczeń i krytyczne poprawki przez 12 miesięcy
- **Starsze wersje**: Wyłącznie wsparcie społeczności, bez oficjalnych aktualizacji

### Wskazówki dotyczące migracji
Wraz z wydaniem wersji głównych udostępniamy:
- **Przewodniki migracji**: Instrukcje przejścia krok po kroku
- **Uwagi dotyczące zgodności**: Szczegóły zmian niezgodnych
- **Wsparcie narzędzi**: Skrypty lub programy użytkowe ułatwiające migrację
- **Wsparcie społeczności**: Dedykowane fora z pytaniami dotyczącymi migracji

---

**Nawigacja**
- **Poprzednia lekcja**: [Przewodnik do nauki](resources/study-guide.md)
- **Następna lekcja**: Przejdź do [głównego pliku README](README.md)

**Bądź na bieżąco**: Obserwuj to repozytorium, aby otrzymywać powiadomienia o nowych wydaniach i ważnych aktualizacjach materiałów edukacyjnych.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->