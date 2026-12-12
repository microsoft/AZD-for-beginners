# Rozdział 2: Programowanie z podejściem AI-first

**📚 Kurs**: [AZD dla początkujących](../../README.md) | **⏱️ Czas trwania**: 4–5 godzin z warsztatami | **⭐ Poziom trudności**: Średnio zaawansowany

---

## Przegląd

W tym rozdziale skupimy się na wdrażaniu aplikacji opartych na AI przy użyciu Azure Developer CLI i usług Microsoft Foundry. Od prostych aplikacji czatu AI po inteligentnych agentów korzystających z narzędzi.

> **Aktualizacja Foundry GA (2026-11-09):** Pakiet `microsoft.foundry` 1.0 jest [ogólnie dostępny](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Użyj `azd >= 1.37.0`; ewaluacje nadal wymagają osobnej instalacji. Instruktaż dotyczący [wdrażania hostowanego agenta](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) obejmuje testowanie za pomocą lokalnego Agent Inspector oraz zdalne wdrażanie kodu. To przegląd dokumentacji, a nie walidacja wdrożenia na żywo; opcjonalne funkcje w wersji zapoznawczej zachowują własny status.

> **Przykładowe dowody (2026-12-10):** Rekord walidacji [azd 1.40.2](../../examples/VALIDATION.md)
> obejmuje wnioskowanie w lokalnym czacie CLI bez hasła. Nie stanowi to walidacji
> instruktażu dotyczącego hostowanego agenta, ewaluacji ani kompletnych zewnętrznych aplikacji RAG/i agentowych.

## Cele nauki

Po ukończeniu tego rozdziału będziesz potrafić:
- Wdrażać aplikacje AI przy użyciu gotowych szablonów AZD
- Rozumieć integrację Microsoft Foundry z AZD
- Zainstalować pakiet GA i przetestować hostowanego agenta lokalnie przed wdrożeniem jego kodu źródłowego w Foundry
- Przejrzeć `azure.yaml`, zasoby ewaluacyjne oraz procedurę czyszczenia nowego i ponownie używanego projektu
- Konfigurować i dostosowywać agentów AI wyposażonych w narzędzia
- Wdrażać aplikacje RAG (generowania wspomaganego wyszukiwaniem) aplikacje

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Integracja z Microsoft Foundry](microsoft-foundry-integration.md) | Pakiet GA, lokalny przepływ pracy hostowanego agenta do chmury oraz ewaluacje | 60 min |
| 2 | [Przewodnik po agentach AI](agents.md) | Wdrażanie inteligentnych agentów korzystających z narzędzi | 45 min |
| 3 | [Wdrażanie modeli AI](ai-model-deployment.md) | Wdrażanie i konfigurowanie modeli AI | 30 min |
| 4 | [Laboratorium warsztatowe AI](ai-workshop-lab.md) | Ćwiczenia praktyczne: zapoznaj się z szablonem i zaplanuj jego konwersję | 2–3 godziny |

---

## 🚀 Szybki start

Wybierz jedną opcję w nowym, pustym katalogu. Końcowy `.` inicjuje bieżący katalog; w przeciwnym razie AZD może utworzyć podkatalog bez zmiany katalogu roboczego powłoki.

W przypadku **ścieżki wdrażania kodu hostowanego agenta GA**, zacznij od [instruktażu krok po kroku](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Wymaga AZD 1.37.0 lub nowszego, aktualnej wersji uv, Python 3.13 lub nowszego, uprawnień Foundry oraz przydziału limitu modelu. Poniższe kompletne szablony aplikacji stanowią alternatywę, a nie warunek skorzystania z tego instruktażu.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Polecane szablony AI

| Szablon | Opis | Usługi |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | Czat RAG z cytatami | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent AI korzystający z narzędzi | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Podstawowy czat AI | OpenAI + Container Apps |

---

## 💰 Koszty

To orientacyjne przedziały, a nie wyceny ani limity; ruch związany z modelami, jednostki obliczeniowe Search/region i opcjonalne funkcje mogą spowodować przekroczenie tych wartości. Przed aprowizacją sprawdź aktualne informacje o cenach dotyczące wybranego przykładu.

| Środowisko | Szacowany koszt miesięczny |
|-------------|----------------------|
| Programistyczne | $80-150 |
| Przedprodukcyjne | $150-300 |
| Produkcyjne | $300-3,500+ |

**Czyszczenie:** Sprawdź `azd down` przed potwierdzeniem: w przypadku nowo utworzonego projektu Foundry usuwana jest grupa zasobów i cała jej zawartość. W przypadku ponownie używanego projektu Foundry sam projekt i zasoby agenta pozostają na miejscu; aby osobno usunąć niepotrzebne zasoby, postępuj zgodnie ze wskazówkami dotyczącymi czyszczenia w [instruktażu](microsoft-foundry-integration.md#7-clean-up-deliberately) .

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Poprzedni** | [Rozdział 1: Podstawy](../chapter-01-foundation/README.md) |
| **Następny** | [Rozdział 3: Konfiguracja](../chapter-03-configuration/README.md) |
| **Przejdź do** | [Rozdział 8: Wzorce produkcyjne](../chapter-08-production/README.md) |

---

## 📖 Powiązane materiały

- [Rozwiązywanie problemów z AI](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Praktyki produkcyjne AI](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->