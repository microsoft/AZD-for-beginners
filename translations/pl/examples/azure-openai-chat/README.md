# Czat Azure OpenAI bez hasła

Ten przykład dla średniozaawansowanych tworzy **dedykowane konto Microsoft Foundry, projekt,
i wdrożenie modelu**, a następnie uruchamia lokalnie interfejs CLI czatu w Pythonie. Korzysta z
logowania Microsoft Entra i interfejsu **Responses API w wersji v1**. Nie jest potrzebny klucz API, hasło,
sekret w Key Vault ani hostowana aplikacja czatu.

Wartością domyślną jest `gpt-6.1-sol`, wersja `2026-09-29`, `GlobalStandard`, pojemność 10.
Katalog modeli platformy Azure podawał tę wersję jako `GenerallyAvailable` w regionie East US 2
10 grudnia 2026 r. Dostępność i limity zależą od subskrypcji. Sprawdź
aktualny katalog oraz [wskazówki dotyczące cyklu życia modelu](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
przed wdrożeniem; nie wybieraj przestarzałych ani wycofanych wersji.

## Czego się nauczysz

- Utwórz odizolowany projekt Foundry i model za pomocą azd/Bicep.
- Przyznaj zalogowanej tożsamości `Cognitive Services OpenAI User` dostęp.
- Korzystaj z automatycznego odświeżania tokenu bez zapisywania danych uwierzytelniających w aplikacji.
- Przechowuj historię rozmów lokalnie i interpretuj użycie bez wymyślania kosztów.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Wymagania wstępne

Użyj aktualnej stabilnej wersji [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(sprawdzone wydanie: **1.40.2**), Azure CLI i Python **3.11+**. Konto wykonujące
wdrożenie musi mieć uprawnienia do tworzenia zasobów Foundry, wdrożeń modeli i
przypisań ról. Wnioskowanie korzysta z tożsamości zalogowanego użytkownika, a nie wyłącznie z uprawnień do zarządzania zasobami
samych uprawnień.

```bash
azd auth login
az login
azd version
az version
```

Wybierz odpowiednią subskrypcję dla każdego narzędzia. Nie kopiuj tokenów ani danych konta
do kodu źródłowego, zrzutów ekranu, zgłoszeń problemów ani opisów PR.

## Przygotuj i uruchom

Z poziomu głównego katalogu repozytorium zainicjuj środowisko przykładu:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Przed zaakceptowaniem sprawdź zmiany dotyczące zasobu i przypisania roli. Nie ma
usług aplikacyjnych w `azure.yaml`; `azd provision` tworzy infrastrukturę.
Projekt nosi nazwę `chat-learning` w nowo utworzonym koncie.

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

Oczekiwane: pojawiają się nazwa modelu i limit tokenów, po czym następuje `You:`. Poproś o
krótkie powitanie. Pomyślna odpowiedź zawiera tekst i niezerową liczbę tokenów.
Pakiet SDK używa `DefaultAzureCredential` i automatycznie odświeża tokeny.
Uwierzytelnianie za pomocą klucza lokalnego jest wyłączone na koncie.

Polecenia: `stats`, `clear`, i `quit`/`exit`. `clear` usuwa historię rozmowy
ale zachowuje łączne zużycie w sesji. Żądania ustawiają `store=False`; aplikacja
zachowuje historię wyłącznie w pamięci. Nie jest to gwarancja braku po stronie usługi
rejestrowania ani przechowywania danych: zapoznaj się z zasadami przetwarzania danych obowiązującymi u dostawcy usługi.

## Konfiguracja i koszty

| Zmienna czasu wykonywania | Znaczenie |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Wymagany punkt końcowy zasobu HTTPS, bez ścieżki API |
| `AZURE_OPENAI_MODEL` | Nazwa wdrożenia; wartość domyślna `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Limit wyjściowy obejmujący rozumowanie; domyślnie 4096, zakres 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Opcjonalna stawka w USD za 1000 tokenów wejściowych |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Opcjonalna stawka w USD za 1000 tokenów wyjściowych |

Ustaw **obie** ceny albo żadnej z nich. Bez nich CLI zgłasza `not configured`,
a nie mylącego oszacowania wynoszącego zero dolarów. Stawki nigdy nie są wywnioskowywane na podstawie wdrożenia
nazwy. Skonfigurowane szacunki nie uwzględniają zniżek za buforowane dane wejściowe ani różnic w SKU/regionie
ani ponownych prób, ani podatków; sprawdź [aktualne ceny](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Aby wybrać inny bieżący model, zmień `openAIModelName`, `openAIModelVersion`,
oraz `openAICapacity` w `infra/main.bicep`, sprawdź cykl życia katalogu/SKU/limit i
ponownie udostępnij. Zmienna modelu w czasie działania służy wyłącznie do wyboru istniejącego wdrożenia.
której nie obsługuje każdy
model rozumujący. Używa `max_output_tokens` zamiast starszego `max_tokens`.

## Weryfikacja i rozwiązywanie problemów

```bash
python -m unittest discover -s tests -p "test_*.py"
```

To są symulowane testy regresji, a nie dowód wnioskowania w chmurze. Zweryfikuj działanie wnioskowania na żywo
uruchamiając CLI po skonfigurowaniu. Sprawdź kontekst, prosząc je o zapamiętanie
`cedar`, a następnie pytając, jakie słowo podałeś. Dokładne sformułowanie odpowiedzi modelu może się różnić.

- **403:** sprawdź zalogowanego dzierżawcę i `Cognitive Services OpenAI User` rolę;
  propagacja nowych przypisań ról może potrwać kilka minut.
- **404:** sprawdź punkt końcowy, nazwę wdrożenia, stan modelu i wybrane środowisko.
- **429:** poczekaj i sprawdź limit przydziału dla regionu. Nieudane tury nie są zapisywane w lokalnej historii.
- **Niepełna odpowiedź:** zwiększ budżet tokenów wyjściowych lub sprawdź filtry treści.
- **Długa rozmowa:** użyj `clear`; przykład nie przycina kontekstu.

Publiczne punkty końcowe są włączone do celów edukacyjnych. Przed zbudowaniem hostowanej usługi dodaj uwierzytelnianie aplikacji oraz sieciowe
mechanizmy kontroli, ewaluację, monitorowanie i trwałe przechowywanie danych.
Ten projekt nie wdraża agentów, automatycznego przełączania awaryjnego ani zabezpieczeń wymaganych w środowisku produkcyjnym.

## Czyszczenie

W tym przykładowym katalogu przejrzyj konkretne zasoby przed potwierdzeniem:

```bash
azd down
```

**Migracja:** starsze rewizje tworzyły konto OpenAI oparte na kluczu API oraz Key
Vault. Ta rewizja tworzy inną, bezhasłową topologię konta/projektu.
Użyj **nowego środowiska**, a następnie osobno przejrzyj i usuń każde stare środowisko;
wdrożenie przyrostowe nie usuwa automatycznie starego magazynu/sekretów.

[API v1 i uwierzytelnianie](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Indeks przykładów](../README.md) · [Strona główna kursu](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->