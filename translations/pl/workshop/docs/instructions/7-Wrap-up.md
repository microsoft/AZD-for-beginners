# 7. Podsumowanie i kolejne kroki

> [!TIP]
> **NAJWAŻNIEJSZE WNIOSKI**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Co udało Ci się osiągnąć

Gratulacje! Podczas tych warsztatów udało Ci się:

| Moduł | Osiągnięcie |
|:---|:---|
| **Moduł 1** | Poznać Azure Developer CLI i wybrać szablon AI |
| **Moduł 2** | Wdrożyć i zweryfikować kompletne rozwiązanie oparte na agentach AI |
| **Moduł 3** | Przeanalizować szablon, aby zrozumieć jego architekturę |
| **Moduł 4** | Poznawać `azure.yaml` konfigurację i hooki cyklu życia |
| **Moduł 5** | Dostosować szablon do własnego scenariusza |
| **Moduł 6** | Bezpiecznie usunąć infrastrukturę i zarządzać zasobami |

---

## 2. Opanowane kluczowe zagadnienia

### Azure Developer CLI (azd)
- `azd init` - Inicjowanie projektów na podstawie szablonów
- `azd up` - Aprowizowanie i wdrażanie za pomocą jednego polecenia
- `azd env` - Zarządzanie zmiennymi środowiskowymi
- `azd down` - Bezpieczne czyszczenie zasobów

### Struktura szablonu AZD
- `azure.yaml` - Hooki konfiguracji i wdrażania
- `infra/` - Infrastruktura jako kod w Bicep
- `src/` - Kod źródłowy aplikacji
- `scripts/` - Skrypty automatyzacji i konfiguracji

### Możliwości Microsoft Foundry
- Usługa AI Agent Service do tworzenia inteligentnych asystentów
- File Search i Azure AI Search do wyszukiwania informacji
- Wbudowane śledzenie, monitorowanie i ewaluacja
- Red teaming do weryfikacji bezpieczeństwa AI

---

## 3. Kontynuuj naukę

### Polecane kolejne kroki

| Ścieżka | Zasób | Czas |
|:---|:---|:---|
| **Ukończ kurs** | [Program kursu AZD dla początkujących](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | We własnym tempie |
| **Wypróbuj inny szablon** | [Szablony Microsoft Foundry](https://ai.azure.com/templates) | 1–2 godziny |
| **Dogłębne poznanie** | [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Bez ograniczeń czasowych |
| **Społeczność** | [Azure Discord](https://aka.ms/foundry/discord) | Dołącz już dziś! |

### Polecane szablony do wypróbowania

1. **[Rozpocznij pracę z czatem AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** - Podstawowy czat z własnymi danymi
2. **[Demo Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - Zaawansowane wzorce RAG
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - Scenariusze dla sektora handlu detalicznego

---

## 4. Wyzwanie warsztatowe

Chcesz sprawdzić swoje umiejętności? Podejmij te wyzwania:

| Wyzwanie | Opis | Poziom trudności |
|:---|:---|:---|
| **1. Scenariusz z wieloma agentami** | Wdróż rozwiązanie i dostosuj je do innej branży (np. opieka zdrowotna, finanse) | ⭐⭐ |
| **2. Niestandardowa baza wiedzy** | Dodaj własne pliki danych i utwórz niestandardowy indeks wyszukiwania | ⭐⭐⭐ |
| **3. Wdrożenie produkcyjne** | Skonfiguruj CI/i CD za pomocą GitHub Actions, używając `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Podziel się opinią

Twoja opinia pomoże nam ulepszyć te warsztaty!

- **Zgłoszenia w GitHub**: [Opublikuj opinię](https://github.com/microsoft/azd-for-beginners/issues) - dodaj tag `Workshop`
- **Discord**: Dołącz do [Discorda Microsoft Foundry](https://aka.ms/foundry/discord) - opublikuj wpis na kanale `#get-help`
- **Współtworzenie**: Pomóż ulepszyć warsztaty, przesyłając pull requesty!

---

## Dziękujemy! 🎉

Dziękujemy za ukończenie warsztatów AZD dla programistów AI. Mamy nadzieję, że to doświadczenie dało Ci umiejętności i pewność siebie potrzebne do tworzenia i wdrażania aplikacji AI na platformie Azure.

**Twórz, ucz się i dołącz do społeczności programistów Azure AI!**

---

| | |
|:---|:---|
| **📚 Strona główna kursu** | [AZD dla początkujących](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentacja** | [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ Szablony AI** | [Szablony Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 Społeczność** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->