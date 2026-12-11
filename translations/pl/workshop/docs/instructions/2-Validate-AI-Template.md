# 2. Weryfikacja szablonu

> Wytyczne źródłowe zweryfikowano na podstawie AZD 1.37.2 i bieżącego przykładu 4 listopada 2026 r. Zrzuty ekranu mają charakter poglądowy; nawigacja w portalu, wartości domyślne szablonów i dostępność usług mogą się zmieniać. W ramach tej weryfikacji nie przeprowadzono wdrożenia na żywo w Azure.

> [!TIP]
> **Po ukończeniu tego modułu będzie można::**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. Sprawdź wymagania wstępne

Narzędzie [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) zarządza wdrażaniem aplikacji na podstawie konfiguracji, infrastruktury i kodu szablonu. Sprawdź zainstalowaną wersję:

```bash
azd version
```

W razie potrzeby skorzystaj z [bieżących instrukcji instalacji/lub aktualizacji](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) zweryfikowany przykład deklaruje AZD `>=1.14.0`, ale zalecana jest aktualna, obsługiwana wersja. Opcjonalne rozszerzenia AI mają osobne wymagania dotyczące wersji; zwykły `azd up` przepływ pracy tego przykładu nie wymaga rozszerzenia agents.

Przed aprowizacją przeczytaj [instrukcje konfiguracji konta Azure](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md) oraz [przewodnik wdrażania](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md). Sprawdź subskrypcję, uprawnienia, dostępność modelu, limity regionalne i przewidywane opłaty. Bezpłatne konto Azure nie gwarantuje dostępu do każdej wymaganej usługi ani bezpłatnego korzystania z niej.

## 2. Otwórz wybrany przykład

Skorzystaj z repozytorium [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) zainicjowanego w module 1. Jeśli nie zostało zainicjowane, wybierz jedną z tych możliwości:

- Otwórz [Codespace dla przykładu](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents).
- Sklonuj przykład i wykonaj lokalne/instrukcje konfiguracji dev-containera.
- W **pustym katalogu**, uruchom:

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

Nie inicjuj drugiego szablonu w istniejącym projekcie. Kolejne polecenia uruchamiaj z katalogu głównego przykładu zawierającego `azure.yaml`, a nie z katalogu głównego repozytorium kursu.

Przykład zawiera aplikację czatu opartą na agencie w Container Apps i aprowizuje pomocnicze zasoby Foundry. Zapoznaj się z bieżącą architekturą i opcjonalnymi usługami, zamiast traktować stary zrzut ekranu jako dokładny wykaz zasobów.

![Poglądowa architektura](../../../../../translated_images/pl/architecture.8cec470ec15c65c7.webp)

## 3. Wdrażaj świadomie

```bash
azd auth login
azd up
```

Przejrzyj monity:

1. Wybierz unikatową nazwę środowiska AZD.
2. Wybierz właściwą subskrypcję, a nie po prostu pierwszą z oferowanych.
3. Wybierz region obsługujący wymaganą wersję/modelu/i jednostkę SKU oraz mający odpowiedni limit przydziału.
4. Zapoznaj się z danymi wyjściowymi dotyczącymi aprowizacji, wdrażania i haków uruchamianych po wdrożeniu.

Zweryfikowane ustawienia domyślne obejmują `gpt-5-mini`, wersję `2025-08-07`oraz `GlobalStandard`. Sprawdź zainicjowany szablon i [obsługiwane kombinacje/modeli i regionów](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support). Nie ma regionu, którego działanie byłoby gwarantowane w każdej sytuacji.

Czas wdrażania jest różny. Jeśli aprowizacja się nie powiedzie, zachowaj komunikat o błędzie i usuń jego przyczynę przed ponowną próbą. Nie usuwaj wdrożenia ani trwale nie czyść zasobów jako ogólnego kroku rozwiązywania problemów.

## 4. Sprawdź działanie aplikacji

```bash
azd show
```

Otwórz punkt końcowy dla `api_and_frontend`lub znajdź aplikację Container App w grupie zasobów wdrożenia w [portalu Azure](https://portal.azure.com/). Jeśli wymagane jest logowanie, postępuj zgodnie z instrukcjami przykładu dotyczącymi/uwierzytelniania; nie wyłączaj go, aby test dymny zakończył się powodzeniem.

![Poglądowy ekran aplikacji](../../../../../translated_images/pl/03-test-application.471910da12c3038e.webp)

Wypróbuj kilka [przykładowych pytań](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md):

- Ogólne pytanie dotyczące faktów.
- Pytanie, na które odpowiedź powinna znajdować się w dokumentach przesłanych do przykładu.
- Pytanie, na które nie można odpowiedzieć na podstawie tych dokumentów.

Sprawdź, czy interfejs użytkownika się ładuje, interfejs API odpowiada, wyszukiwanie korzysta z oczekiwanych danych, cytaty odpowiadają treści źródeł, a na pytania bez potwierdzenia w źródłach udzielane są właściwe odpowiedzi. Sam komunikat `azd up` o powodzeniu nie potwierdza spełnienia tych warunków.

## 5. Sprawdź wdrożonego agenta

Otwórz projekt w [portalu Foundry](https://ai.azure.com/). W zweryfikowanym przepływie w portalu wybierz **Build**, następnie **Agents**, i znajdź agenta utworzonego przez przykład. Etykiety nawigacji mogą się zmieniać.

Zanotuj:

- Nazwę i wersję agenta.
- Skonfigurowane wdrożenie modelu.
- Rzeczywiste instrukcje i włączone narzędzia.
- Podłączone pliki lub indeks wyszukiwania oraz informację, czy konfiguracja zakończyła się pomyślnie.

Zweryfikowany przykład używa identyfikatora agenta w `agent_name:agent_version` formacie na potrzeby testów ewaluacyjnych. Nie kopiuj identyfikatora wątku klasycznego agenta/ze starego zrzutu ekranu do nowszego przepływu pracy API.

Porównaj przesłane dokumenty z `src/files/` w zainicjowanej wersji projektu. Na wcześniejszych zrzutach ekranu pokazano 32 pliki; ta liczba nie jest gwarantowaną wartością domyślną. Wszelkie odpowiedzi dotyczące klientów/lub produktów przykładowych weryfikuj na podstawie rzeczywistych syntetycznych danych źródłowych. Nie przesyłaj w ramach tego ćwiczenia rzeczywistych danych klientów.

## 6. Porównaj z placem zabaw

Otwórz plac zabaw wybranego agenta w Foundry i zadaj to samo pytanie dotyczące wyszukiwania. Porównaj skonfigurowaną wersję agenta, narzędzia, cytaty i jakość odpowiedzi z wdrożoną aplikacją.

Odpowiedzi są probabilistyczne; identyczne brzmienie nie jest kryterium oceny. Jeśli wyniki znacznie się różnią, sprawdź, czy aplikacja i plac zabaw korzystają z tego samego projektu, agenta/w tej samej wersji oraz z tego samego źródła wiedzy.

## 7. Sprawdź wymagania wstępne dotyczące obserwowalności

Przewodnik dotyczący [obserwowalności przykładu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) jest wiarygodnym źródłem informacji o konfiguracji śledzenia, ewaluacji i testów red-team.

W zweryfikowanych ustawieniach domyślnych infrastruktury usługa Application Insights jest włączona, ale **śledzenie po stronie klienta jest wyłączone** (`ENABLE_AZURE_MONITOR_TRACING=false`). Utworzenie zasobu monitorowania nie dowodzi, że aplikacja eksportuje ślady. Moduł 5 obejmuje włączanie śledzenia i generowanie żądania testowego.

Do badania problemów z uruchamianiem użyj dzienników aplikacji Container App/oraz błędów API. W Foundry sprawdź dostępne widoki śledzenia i monitorowania agenta. Wpisy ewaluacyjne wymagają odpowiedniej konfiguracji, obsługiwanych ewaluatorów/i regionu oraz rzeczywistych żądań; nie ma gwarancji, że pojawią się automatycznie przy każdym uruchomieniu.

Pozostaw przechwytywanie treści monitów/i odpowiedzi wyłączone, chyba że wcześniej sprawdzono wymagania dotyczące prywatności, przechowywania, dostępu i redagowania danych.

## 8. Poznaj wartości środowiska

AZD zapisuje wybrane środowisko w `.azure/<environment-name>/`. Trwałe dane wejściowe i wyniki wdrożenia można odczytać za pomocą:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` wyświetla wszystkie wartości, które mogą obejmować poufne ustawienia. Nie wklejaj tych danych do publicznych zgłoszeń ani dzienników.

AZD korzysta z wybranego środowiska podczas uruchamiania poleceń/i haków, a zmienne środowiskowe procesu również mogą wpływać na polecenia i szablony. Nie oznacza to, że **wartości zostaną** wyeksportowane do powłoki nadrzędnej ani do każdego niezależnie uruchomionego procesu Python. Postępuj zgodnie z [instrukcjami lokalnego programowania dla przykładu](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md).

Wartości domyślne szablonu mogą być stosowane w `infra/main.parameters.json` bez wyświetlania ich jako jawnych wartości lokalnych. Ustawienie dowolnej zmiennej nie zmieni infrastruktury, chyba że szablon z niej korzysta.

Na przykład, aby jawnie wybrać zweryfikowane ustawienia domyślne modelu:

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

Najpierw sprawdź zgodność, pojemność, dostępność i planowane zmiany. Aktualizacja infrastruktury wymaga aprowizacji; samo `azd deploy` nie wystarczy. Zmiana na obsługiwany model zwykle nie wymaga całkowitego usuwania aplikacji.

`azd env refresh` pobiera wyniki wdrożenia dla dostępnego środowiska; nie odtwarza wszystkich niestandardowych danych wejściowych, nie synchronizuje wpisów tajnych ani nie zastępuje zarządzania konfiguracją.

## 9. Zapisz stan bazowy

- [ ] Zweryfikowano właściwe środowisko, subskrypcję, region i model.
- [ ] Aprowizacja, wdrażanie i wymagane haki konfiguracji zakończyły się bez nierozwiązanych błędów.
- [ ] Sprawdzono dostęp do aplikacji, czat, wyszukiwanie i cytaty.
- [ ] Ustalono/wersję agenta i źródło wiedzy.
- [ ] Udokumentowano wymagania wstępne dotyczące obserwowalności i wszelkie pozostałe przeszkody.

Przejdź do [Analiza szablonu](3-Deconstruct-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->