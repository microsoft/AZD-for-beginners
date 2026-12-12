# Infrastruktura wieloagentowa dla handlu detalicznego

**Zaawansowany przykład architektury — nie jest to działająca aplikacja wieloagentowa.**

[Strona kursu](../../README.md) ·
[Rozdział 5](../../docs/chapter-05-multi-agent/README.md) ·
[Plan architektury](../retail-scenario.md)

## Co to wdraża

Ten katalog zawiera szablon ARM, parametry oraz skrypt wdrożeniowy w Bash.
Nie ma **kodów źródłowych aplikacji `azure.yaml` ani handlowej**.

| Zasób | Rzeczywisty stan po aprowizacji |
|---|---|
| Główne konto Azure OpenAI | `chat` wdrożenie przy użyciu `gpt-6.1-sol` wersji `2026-09-29`, `GlobalStandard` |
| Dodatkowe konto OpenAI (opcjonalne) | `inventory` wdrożenie, model `gpt-5.4-mini` wersja `2026-03-17`, `GlobalStandard` |
| Konto osadzeń (opcjonalne) | `embedding` wdrożenie, `text-embedding-3-small` wersja `1`, `GlobalStandard`; brak potoku indeksowania |
| Konto OpenAI do oceniania | `grader` wdrożenie, model `gpt-6.1-sol` wersja `2026-09-29`, `GlobalStandard`; brak ewaluatora |
| AI Search | Pusta usługa; brak indeksu i dokumentów |
| Storage | Puste `documents` i `uploads` kontenery obiektów blob |
| Cosmos DB | Konto bezserwerowe, `chathistory` baza danych, `conversations` kontener podzielony według `/userId`, 30-dniowy TTL elementów |
| Container Apps | Router i frontend działają oba `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` na porcie 80 |
| Key Vault (opcjonalny) | Pusty magazyn z włączonym RBAC; **brak sekretów i przypisań ról** |
| Application Insights / Log Analytics (opcjonalne) | Zasoby i zbieranie dzienników środowiska; brak niestandardowego instrumentowania aplikacji, alertów ani pulpitów nawigacyjnych |
| Document Intelligence | Konto S0; brak przepływu pracy przetwarzania dokumentów |

Wcześniejsza wersja Bing Search v7 została wycofana 11 sierpnia 2025 i **nie jest udostępniana**.
Nie wdrożono zamiennika integracji z wyszukiwaniem internetowym.

**Nie zawiera:** agentów klienta/inwentaryzacji, API routera `/chat`, interfejsu czatu frontend,
schematu wyszukiwania lub skryptów ingestii, Azure Container Registry, prywatnych punktów końcowych,
zarządzanych tożsamości, przypisań RBAC, automatycznego failover, Front Door, skanera red-team,
CLI oceny, uwierzytelniania ani CI/CD.

Komunikat sukcesu ARM potwierdza jedynie udostępnienie zasobów. Nie potwierdza
funkcjonalności aplikacji, bezpieczeństwa, dostępności czy gotowości do produkcji.

## Wymagania wstępne i koszty

- Bash (Git Bash/WSL w systemie Windows) i
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, dostępne jako `python3`, do wstępnego sprawdzania cyklu życia modelu w trybie tylko do odczytu/SKU/limitów
  kontrola wstępna. Wykorzystuje wyłącznie standardową bibliotekę Pythona.
- Subskrypcja z uprawnieniami do tworzenia wszystkich wymienionych zasobów.
- Sprawdź dostępność **każdego modelu/wersji/SKU w każdym wybranym regionie** oraz
  limity dla Twojej subskrypcji. Wartości domyślne są przykładami, a nie gwarancją.
  Zapoznaj się z [dostępnością modeli](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Wybierz dedykowaną grupę zasobów, którą można usunąć po testach.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Domyślne lokalizacje: główna `eastus2`, dodatkowa `westus3`, embeddingi `francecentral`;
moduł oceniający domyślnie używa regionu głównego, chyba że `graderLocation` zostanie podane.
`--no-multi-region` pomija konta dodatkowe i konta embeddings; nie pomija konta
modułu oceniającego.

Search obciążany jest opłatą podczas udostępnienia, nawet jeśli jest pusty. Minimalna liczba replik kontenerów,
redundancja storage, żądania/prowizja Cosmos DB, tokeny modelu, wywołania Document Intelligence
oraz ingestia/przechowywanie logów mogą powodować dodatkowe opłaty. Nie ma **stałej lub potwierdzonej
miesięcznej kwoty całkowitej**. Oszacuj dokładne SKU w
[kalkulatorze cen Azure](https://azure.microsoft.com/pricing/calculator/) i
skonfiguruj budżet przed wdrożeniem.

### Tryby wdrożenia

Te ustawienia to rozmiary zasobów, **nie certyfikaty produkcyjne ani SLA**:

| Tryb | Jednostki pojemności chat / mini / embedding / grader | Repliki routera | Repliki frontendu | Poziom Search | Storage |
|---|---|---|---|---|---|
| minimalny | 10 / 10 / 20 / 5 | 0–3 | 1–2 | podstawowy, 1 replika | Standard_LRS |
| standardowy | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standardowy, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 repliki | Standard_GRS |

Jednostki pojemności modelu są specyficzne dla modelu/SKU; nie sumuj ich jako uniwersalnej gwarancji TPM.
Premium nie aktywuje strefowo-redundantnych aplikacji Container Apps: wymaga to
dodatkowego projektowania sieciowego. Podstawowy Search obsługuje wyszukiwanie wektorowe, podlega
limitom usługi; nie jest z natury niezgodny z wektorami.

`GlobalStandard` przetwarzanie nie jest ograniczone do regionu konta. Jeśli masz
wymagania dotyczące rezydencji danych, wybierz obsługiwany regionalny/SKU strefy danych i zaktualizuj
zarówno wdrożenie, jak i odpowiadające mu kontrole wstępne przed użyciem.

## 🚀 Szybkie wdrożenie

Najpierw zapoznaj się z `azuredeploy.json` i `azuredeploy.parameters.json`. Poniższe polecenia
**tworzą płatne zasoby Azure**; nie są to sprawdzenia offline.

Z katalogu głównego repozytorium:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skrypt używa ścieżek względem własnego katalogu, sprawdza logowanie/narzędzia/argumenty,
odrzuca modele, które nie są wymienione jako ogólnie dostępne dla ich regionu/SKU, sprawdza
łączną pojemność modelu w odniesieniu do dostępnego limitu przydziału, tworzy grupę zasobów, jeśli
nie istnieje, weryfikuje wdrożenie, aprowizuje i
wyświetla wyniki niezawierające sekretów. Nie `jq`, wypełnianie danych, pobieranie sekretów ani
konfiguracja aplikacji po wdrożeniu nie jest wymagana ani wykonywana.

Użyj `--subscription "$SUBSCRIPTION_ID"` aby wskazać subskrypcję bez zmieniania
wspólnych ustawień domyślnych Azure CLI. Aby przeprowadzić kontrolę modelu tylko do odczytu, uruchom
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Uruchom jego testy regresyjne w trybie offline za pomocą
`python3 -m unittest discover -s . -p "test_*.py"`.

Domyślne wartości wiersza poleceń skryptu nadpisują odpowiadające im wartości w
pliku parametrów. Edytuj plik parametrów dla ustawień takich jak regiony drugorzędne/trzeciorzędne;
użyj bezpośredniego wdrożenia CLI, jeśli potrzebujesz dowolnych nadpisań parametrów:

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

Provisioning może trwać 15–45 minut lub dłużej, i może zakończyć się niepowodzeniem ze względu na limity regionalne lub
ograniczenia cyklu życia modelu. Nie próbuj ponownie bezmyślnie: najpierw przeczytaj nieudaną operację.

## Opcje konfiguracji

| Parametr | Domyślnie w szablonie | Znaczenie |
|---|---|---|
| `projectName` | Wymagane (`retail` w pliku parametrów) | 3–10 małych liter/cyfr |
| `location` | Lokalizacja grupy zasobów | Region główny (`eastus2` w pliku parametrów) |
| `secondaryLocation` | `westus3` | Region konta mini modelu |
| `tertiaryLocation` | `francecentral` | Region konta embeddings |
| `graderLocation` | Region główny | Konto niezależnego weryfikatora — region |
| `environmentName` | `dev` | `dev`, `staging`, lub `prod`; tylko nazwa, nie przełącznik wzmacniania zabezpieczeń |
| `deploymentMode` | `standard` | SKU/wybór pojemności |
| `enableMultiRegion` | `true` | Dodaj konta pomocnicze i embeddings |
| `enableMonitoring` | `true` | Dodaj obszar roboczy Insights/i zbieranie dzienników środowiska |
| `enableSecurity` | `true` | Utwórz tylko pusty magazyn z włączonym RBAC |

Usunięto mylący parametr `openAiApiVersion`: wersja API data-plane
nie kontroluje wersji zasobów ARM ani wersji modeli. Pary nazwa/wersja modelu
znajdują się w `variables.modelDeployments`; sprawdzaj je razem z SKU wdrożenia.

## Weryfikacja provisioning

Użyj nazwy wdrożenia z wyniku skryptu lub `az deployment group list`.
Dla powyższego bezpośredniego wdrożenia:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Oczekiwany stan wdrożenia to `Succeeded`. W przypadku niepowodzenia sprawdź szczegóły błędu operacji.
Sam wynik listy zasobów nie jest wiarygodnym sposobem sprawdzenia stanu provisioning.

Przetestuj symbol zastępczy **root**, nie nieistniejący endpoint agenta:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Oczekiwany: strona hello-world HTTP 200, **nie odpowiedź czatu**. Błąd HTTP
nie jest traktowany jako pomyślna weryfikacja.

Aby przetestować wszystkie cztery wdrożenia modeli przy użyciu **wyłącznie danych syntetycznych** (płatnych),
użyj narzędzia do testów dymnych niewymagającego hasła. Tożsamość zalogowanego użytkownika musi mieć przypisaną rolę umożliwiającą inferencję
taką jak **Cognitive Services OpenAI User**, przypisaną do nowych kont lub
ich dedykowanej grupy. Same uprawnienia na płaszczyźnie zarządzania nie zapewniają dostępu do
inferencji modelu. Szablon nie przypisuje tej roli za Ciebie.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Uruchom to z katalogu tego przykładu po **wieloregionowym** wdrożeniu. Ten
przewodnik szybkiego startu dla jednego regionu celowo pomija inwentaryzację i wektory osadzeń, więc
nie przejdzie tego testu wymagającego czterech wdrożeń. Ustaw `SUBSCRIPTION_ID` oraz `RG` poufnie;
nie zapisuj ich wartości ani danych wyjściowych wdrożenia w repozytorium.

Oczekiwane: ukończona rozmowa/inwentarz/weryfikator sprawdza dodatnie zużycie tokenów oraz
dwa skończone, niezerowe wektory osadzeń o wymiarze 1 536. Kontrola inwentarza korzysta z
wymyślonego produktu i weryfikuje jego SKU. Weryfikator używa krótkotrwałych tokenów Entra
przechowywanych w pamięci, nigdy nie pobiera kluczy API, odmawia przekierowań i nie
wyświetla punktów końcowych, identyfikatorów zasobów, tekstu modelu ani wartości osadzeń.

Żądania Responses ustawiają `store: false`; nie wyłącza to obowiązujących w Azure zasad dotyczących
rejestrowania działań usługi ani monitorowania nadużyć. Azure otrzymuje syntetyczne żądania testowe, a
żądania, a `GlobalStandard` przetwarzanie może odbywać się poza regionem konta.
Tokeny rozumowania wliczają się do limitu wyjściowego; niekompletna odpowiedź oznacza
niezaliczoną kontrolę, a nie udany test ograniczony do HTTP. Są to testy dymne wdrożenia,
a nie dowód na zaimplementowanego agenta, integrację z zasobami, potok pobierania
ani przełączanie awaryjne między regionami.

## 🔧 Po wdrożeniu: następne kroki

To jest **lista zadań rozwojowych**, a nie gotowe ćwiczenie:

1. Zaimplementuj uwierzytelnionych agentów klienta/inwentarza oraz kontrakt routera.
2. Zaimplementuj frontend i zweryfikuj jego konfigurację.
3. Utwórz i zapełnij indeks wyszukiwania wymiarem/profiliem odpowiadającym twojemu
   modelowi embeddingowemu, i obsłuż błędy oraz aktualizacje dokumentów.
4. Utwórz rejestr i skonfiguruj tożsamość/uprawnienia do pobierania obrazów.
5. Zbuduj i wypchnij prawdziwe obrazy. Zmień porty i sondy ingress Container App, aby
   dopasować je do tych obrazów przed testowaniem; port 80 tutaj należy do symboli zastępczych.
6. Skonfiguruj sekrety lub zarządzane tożsamości i role scoped data-plane. Nie
   odwołuj się do fikcyjnych nazw sekretów: ten szablon nie tworzy sekretów aplikacji.
7. Instrumentuj aplikacje, skonfiguruj alerty, testuj awarie/odzyskiwanie i oceniaj
   wyniki przy użyciu reprezentatywnych danych rzeczywistych i przeglądu ludzkiego.

Zobacz [szkielet architektury](../retail-scenario.md) dla granic projektowych.

## Rozwiązywanie problemów i granice bezpieczeństwa

- **Model niedostępny:** zaktualizuj model/wersję/SKU i region jednocześnie. Skrypt
  zatrzymuje działanie przed utworzeniem zasobów, jeśli nie można potwierdzić cyklu życia, SKU lub limitu przydziału.
  Bezpośrednie `az deployment` polecenia omijają wstępną weryfikację modelu wykonywaną przez skrypt.
- **Sprawdź regionalną dostępność pojemności:** `InsufficientResourcesAvailable` może wystąpić nawet
  po pomyślnej walidacji ARM. Sprawdź nieudaną operację wdrożenia; kontrole modelu
  i limitu przydziału nie rezerwują pojemności Search. Użyj zatwierdzonego, obsługiwanego regionu
  lub ponów próbę dopiero po zmianie dostępności i usuń częściowo utworzone zasoby testowe.
- **Monitorowanie wyłączone:** miejscem docelowym dzienników środowiska jest `none`, a nie
  nieprawidłową pustą konfiguracją Log Analytics.
- **Tylko symbole zastępcze:** `/chat`, ocena agenta i pozyskiwanie plików nie są dostępne.
- **Sieć/tożsamość:** publiczne punkty końcowe i uwierzytelnianie lokalne są włączone.
  Samo włączenie RBAC w Key Vault nie tworzy przypisań ról ani tożsamości.
- **Produkcja:** dodaj uwierzytelnianie, tożsamości o ograniczonym zakresie, zarządzanie wpisami tajnymi,
  prywatną sieć w stosownych przypadkach, projekt zapewniający wysoką dostępność oraz testy operacyjne.
  Same konta modeli w wielu regionach nie zapewniają przełączania awaryjnego.

## Sprzątanie

Tu nie ma projektu AZD; `azd down` nie jest poleceniem do sprzątania.
Po sprawdzeniu, że grupa zawiera tylko twoje zasoby do nauki:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Oczekiwane po zakończeniu usuwania: `false`. Zasoby Key Vault i Cognitive Services
w trybie soft-delete mogą zachować nazwy; oczyszczenie wymaga odpowiednich uprawnień.
Sprawdź Cost Management pod kątem opóźnionych opłat za użycie.

[Zgłoś problem](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->