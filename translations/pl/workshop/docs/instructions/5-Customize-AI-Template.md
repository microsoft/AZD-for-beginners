# 5. Dostosowywanie szablonu

[!TIP]
> **PO UKOŃCZENIU TEGO MODUŁU BĘDZIESZ UMIEĆ:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 Ustalenie punktu odniesienia

Użyj zainicjowanego [Rozpocznij pracę z agentami AI](https://github.com/Azure-Samples/get-started-with-ai-agents) repozytorium z poprzednich modułów. Zapisz wersję szablonu, wersję AZD, wybrane środowisko, wdrożony model oraz przykładowe pytania, na które aplikacja działa, zanim cokolwiek zmienisz.

Przykład implementuje aplikację czatu obsługiwaną przez agenta. Nie **staje się** systemem sprzedaży detalicznej z dwoma agentami tylko przez ustawienie zmiennych środowiskowych lub zapisanie dodatkowych plików z instrukcjami. Dodatkowi agenci, procedury obsługi narzędzi, routing, autoryzacja i dostęp do danych wymagają kodu aplikacji.

Sprawdź instrukcje i narzędzia obecnie wdrożonego agenta w Foundry. Zadaj jedno pytanie faktograficzne, jedno pytanie wymagające wyszukiwania oraz jedno pytanie, na które nie da się odpowiedzieć na podstawie przykładowych danych. Zweryfikuj cytowania w rzeczywistych dokumentach źródłowych, zamiast zakładać, że płynna odpowiedź jest poprawna.

## 5.2 Dostosowywanie wyszukiwania informacji

Szablon obsługuje wyszukiwanie oparte na plikach oraz opcjonalną integrację z Azure AI Search. Postępuj zgodnie z [aktualnym przewodnikiem AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) dotyczącym indeksowania i konfiguracji narzędzi.

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

Włączenie usługi to tylko jeden z elementów wyszukiwania. Zanim prześlesz własne dane:

1. Upewnij się, że masz prawo korzystać z dokumentów, i usuń z nich informacje wrażliwe.
2. Wybierz model osadzania obsługiwany w Twoim regionie i ustaw zgodną z nim wersję, typ wdrożenia oraz wymiary wektorów.
3. Utwórz/i wypełnij indeks zgodnie z udokumentowaną procedurą przykładowej aplikacji.
4. Skonfiguruj narzędzie wyszukiwania agenta tak, aby korzystało z tego indeksu.
5. Przetestuj wyszukiwanie, cytowania, autoryzację oraz zachowanie aplikacji, gdy nie ma żadnego pasującego dokumentu.

Nie zmieniaj `text-embedding-3-small` na inny model osadzania bez sprawdzenia wymiarów i ponownego tworzenia//indeksowania wektorów w razie potrzeby. Nazwa taka jak `retail-products` nie oznacza zaimplementowanego katalogu ani zasad kontroli dostępu.

## 5.3 Śledzenie i monitorowanie

Postępuj zgodnie z [przewodnikiem przykładowej aplikacji dotyczącym obserwowalności](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring). Upewnij się, że wymagany zasób Application Insights i połączenie już istnieją; w przypadku zmiany ustawień infrastruktury użyj `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

Wyślij żądanie testowe, a następnie sprawdź dzienniki aplikacji Container App oraz widok śledzenia agenta w Foundry. Sprawdź opóźnienia, wywołania narzędzi, błędy oraz korelację między żądaniem a śladem. Nie zakładaj, że telemetria jest podłączona tylko dlatego, że wdrożenie się powiodło.

Pozostaw `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` wyłączone, chyba że dokładnie sprawdzisz zgodę, redagowanie danych, ich przechowywanie oraz mechanizmy kontroli dostępu. Ślady mogą zawierać poufne argumenty narzędzi lub treść dokumentów, nawet jeśli zwykłe dzienniki aplikacji wydają się nieszkodliwe.

## 5.4 Ocena agenta

Punktem wejścia do oceny w przykładowej aplikacji jest teraz [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py), a nie katalog `evals/` . W katalogu głównym przykładowej aplikacji użyj środowiska Python spełniającego udokumentowane wymagania:

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

Przed uruchomieniem spełnij [wymagania wstępne dotyczące oceny](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md). Testy wczytują konfigurację z wybranego `.azure/<environment>/.env`; upewnij się, że wybrano właściwe środowisko. Ważne dane wejściowe obejmują:

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`, w formacie wymaganym przez aktualną wersję przykładowej aplikacji (w używanej wersji jest to `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`, używany jako wdrożenie modelu oceniającego

Sprawdź testy, aby poznać wybór ewaluatora, progi, wymagane role i koszty modeli. Zakończone uruchomienie nie oznacza automatycznie, że bramka jakości została zaliczona; sprawdź wyniki, przypadki zakończone niepowodzeniem lub/błędem oraz powiązane wyniki w Foundry.

### Osobne rozszerzenie AZD do ocen

Powyższy test Python to **procedura właściwa dla przykładowej aplikacji**. Opcjonalne `azure.ai.evaluations` rozszerzenie to odrębna procedura, z własną `evals/azure.eval.yaml` konfiguracją. Instaluje się je osobno; nie jest częścią ogólnie dostępnego pakietu `microsoft.foundry` 1.0:

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Kompletną konfigurację rozszerzenia opisano w [procedurach oceny i przewodniku migracji](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md). Od agents extension beta.22 nie używaj usuniętych `azd ai agent eval` poleceń. Zainstalowanie rozszerzenia evaluations nie przekształca testów Python przykładowej aplikacji ani nie tworzy automatycznie konfiguracji oceny.

W osobnym ćwiczeniu dotyczącym **hostowanego agenta w wersji GA**, użyj pustego folderu poza przykładową aplikacją z tego warsztatu i postępuj zgodnie z [przewodnikiem Foundry od środowiska lokalnego do chmury](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Wymaga ono AZD 1.37.0 lub nowszego, pakietu `microsoft.foundry` , Python 3.13 lub nowszego oraz aktualnej wersji uv. Sprawdzisz `azure.yaml`, przetestujesz lokalnie za pomocą Agent Inspector, wdrożysz kod źródłowy, aby zdalnie skompilować go w Foundry, oraz wygenerujesz/i sprawdzisz zestaw danych oraz rubrykę przed skonfigurowaniem `azd ai eval init --name quality`. Nie zastępuj tym testów tej przykładowej aplikacji ani nie zakładaj, że instalacja pakietu zmieni model hostingu.

## 5.5 Red teaming AI i ciągła ocena

Aktualna przykładowa aplikacja udostępnia [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py). Przed uruchomieniem spełnij wymagania wstępne i sprawdź zamierzony cel oraz koszty:

```bash
pytest tests/test_red_teaming.py -s
```

Użyj wdrożenia testowego, do którego masz upoważnienie, oraz danych syntetycznych. Sprawdź wygenerowane ataki i wyniki; skanowanie to nie dowodzi, że aplikacja jest bezpieczna ani zgodna z przepisami.

W [przewodniku dotyczącym obserwowalności](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) opisano również ciągłą ocenę konfigurowaną podczas uruchamiania kontenera. Ocenia ona rzeczywiste interakcje użytkowników, a nie wygenerowany ruch testowy, a obsługa ewaluatorów różni się w zależności od regionu. Brak interakcji oznacza brak wpisów oceny. Zamiast zakładać, że każde wdrożenie ma takie same ustawienia domyślne, sprawdź zainstalowaną wersję przykładowej aplikacji i konfigurację ewaluatora.

Uwierzytelnianie jest odrębne od oceny. Postępuj zgodnie z udokumentowaną w przykładowej aplikacji konfiguracją tożsamości i/dostępu. Nie ma udokumentowanego „zapasowego uwierzytelniania podstawowego”, na którym można polegać przy ochronie publicznego punktu końcowego.

## 5.6 Ćwiczenie projektowe: dostosowanie rozwiązania dla handlu detalicznego

> [!WARNING]
> **Ćwiczenie projektowe — nieukończone wdrożenie**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

Przygotuj krótki plan obejmujący:

| Obszar | Decyzja i dane do zebrania |
|------|----------------------------------|
| Obowiązki agenta | Zacznij od jednego agenta albo uzasadnij rozdzielenie na agentów Shopper i Loyalty oraz logikę routingu |
| Dane | Zdefiniuj syntetyczny katalog/i zestaw danych o nagrodach oraz określ, kto odpowiada za aktualizacje |
| Narzędzia | Najpierw zaimplementuj procedury obsługi tylko do odczytu; określ autoryzację i walidację dla operacji zapisu |
| Modele | Wybierz dostępny model/i wersję/SKU, sprawdź przydział limitu; nie udostępniaj nieużywanych modeli |
| Wyszukiwanie informacji | Określ zasady indeksowania, wymiary osadzeń, cytowania i kontroli dostępu na poziomie dokumentów |
| Ocena | Dodaj przypadki dotyczące oczekiwanych odpowiedzi, pytań bez obsługi, użycia narzędzi i bezpieczeństwa wraz z jawnymi progami |
| Operacje | Określ telemetrię, opóźnienia/budżety błędów, limity kosztów i odpowiedzialność za czyszczenie zasobów |

Zapisanie `custom-agents/shopper-agent-instructions.md` nie powoduje, że przykładowa aplikacja go wczyta. Znajdź kod aplikacji, który tworzy/i aktualizuje agenta, podłącz tam sprawdzone instrukcje i przed testowaniem zweryfikuj wersję wynikowego agenta. Instrukcje nie mogą przyznać dostępu do danych ani narzędzi, których nie zaimplementowano.

Wprowadzaj po jednej zmianie naraz, ponownie wdrażaj zmienione komponenty i powtarzaj pytania bazowe oraz oceny. Zachowaj działającą wersję do porównania. Inspiracji architektonicznych poszukaj w [projekcie referencyjnym dla handlu detalicznego](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md), który również nie jest kompletną aplikacją dla handlu detalicznego.

> [!NOTE]
> **PO UKOŃCZENIU TEGO LABORATORIUM POWINIENEŚ MIEĆ**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

Przejdź dalej do [Usuwanie infrastruktury](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->