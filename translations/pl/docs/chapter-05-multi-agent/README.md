# Rozdział 5: Wieloagentowe rozwiązania AI

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Czas trwania**: 2–3 godziny | **⭐ Poziom trudności**: Zaawansowany

---

## Przegląd

W tym rozdziale omówiono zaawansowane wzorce architektury wieloagentowej, orkiestrację agentów oraz prace projektowe niezbędne przy wdrożeniach produkcyjnych.

> **Zakres przeglądu:** Wskazówki dotyczące poleceń w rozdziale zweryfikowano na podstawie `azd 1.37.2`
> w listopadzie. Grudniowa [walidacja przykładowa](../../examples/VALIDATION.md)
> korzysta z `azd 1.40.2`; wywołania modeli dla handlu detalicznego nie potwierdzają działania aplikacji wieloagentowej.

## Cele edukacyjne

Po ukończeniu tego rozdziału będziesz:
- Rozumieć wzorce architektury wieloagentowej
- Wdrażać skoordynowane systemy agentów AI
- Implementować komunikację między agentami
- Rozpoznawać wymagania implementacyjne i operacyjne przed wdrożeniem produkcyjnym

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Podstawy systemów wieloagentowych](multi-agent-basics.md) | Ćwiczenie praktyczne: wdrożenie działającej aplikacji wieloagentowej z użyciem `azd up` | 45 min |
| 2 | [Wzorce koordynacji](../chapter-06-pre-deployment/coordination-patterns.md) | Strategie orkiestracji agentów (są kontynuowane w rozdziale 6) | 30 min |
| 3 | [Wdrażanie szablonu ARM](../../examples/retail-multiagent-arm-template/README.md) | Szkielet infrastruktury i syntetyczne testy modeli; bez aplikacji agentowej | Zależnie od planu |

> **Rozpocznij od lekcji 1.** To jedyna lekcja w tym rozdziale, która w pełni obejmuje ćwiczenia praktyczne i wdrożenie. Lekcja 2 znajduje się w rozdziale 6 (jest współdzielona z planowaniem przed wdrożeniem), a [Retail Multi-Agent Solution](../../examples/retail-scenario.md) to plan architektury — odniesienie projektowe, a nie szablon do wdrożenia jednym poleceniem.

---

## 🚀 Szybki start

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Które podejście?** Użyj `azd init --template` aby zacząć od działającego przykładu. Użyj `azd ai agent init` interaktywnie albo `azd ai agent init --template <path-to-azure.yaml>` aby zaadaptować aktualny projekt agenta. Zobacz [dokumentację AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) aby poznać wymagania dotyczące wersji i migracji ewaluacji.

Uruchom te alternatywne rozwiązania w osobnych, pustych folderach. Przepływ pracy GA Foundry wymaga `azd >= 1.37.0`; jego interaktywny proces nie generuje niestandardowego potoku Service Bus z lekcji o koordynacji. Aby testować lokalnie, wdrażać kod oraz porządkować nowe i ponownie wykorzystywane projekty, skorzystaj z [przewodnika po hostowanych agentach](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Architektura wieloagentowa

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Wyróżnione rozwiązanie: Retail Multi-Agent

Rozwiązanie [Retail Multi-Agent Solution](../../examples/retail-scenario.md) proponuje
następującą architekturę; agenty te nie są zaimplementowane w jego kontenerach zastępczych
kontenerach:

- **Agent klienta**: Obsługuje interakcje z użytkownikami i ich preferencje
- **Agent magazynowy**: Zarządza stanami magazynowymi i przetwarzaniem zamówień
- **Orkiestrator**: Koordynuje współpracę agentów
- **Pamięć współdzielona**: Zarządzanie kontekstem między agentami

### Używane usługi

| Usługa | Przeznaczenie |
|---------|---------|
| Modele Microsoft Foundry | Rozumienie języka |
| Azure AI Search | Katalog produktów |
| Cosmos DB | Stan i pamięć agentów |
| Container Apps | Hosting agentów |
| Application Insights | Monitorowanie |

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Poprzedni** | [Rozdział 4: Infrastruktura](../chapter-04-infrastructure/README.md) |
| **Następny** | [Rozdział 6: Przygotowanie do wdrożenia](../chapter-06-pre-deployment/README.md) |

---

## 📖 Powiązane zasoby

- [Przewodnik po agentach AI](../chapter-02-ai-development/agents.md)
- [Praktyki dotyczące AI w środowisku produkcyjnym](../chapter-08-production/production-ai-practices.md)
- [Rozwiązywanie problemów z AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->