# Warsztaty AZD dla deweloperów AI

> Wytyczne dotyczące źródeł zweryfikowano na podstawie AZD 1.37.2 4 listopada 2026 r. Zrzuty ekranu mają charakter poglądowy; dostępność usług, etykiety w portalu i ustawienia domyślne szablonów mogą ulec zmianie.

> [!IMPORTANT]  
> **Warsztaty obejmują przewodnik, który możesz wyświetlić w lokalnej przeglądarce. Aby rozpocząć, otwórz repozytorium w GitHub Codespaces, kontenerze deweloperskim lub lokalnym klonie z zainstalowanym MkDocs, a następnie poczekaj, aż pojawi się aktywny terminal VS Code, i wpisz:**  
> W katalogu głównym repozytorium kursu zainstaluj `requirements-dev.txt`następnie uruchom `python -m mkdocs serve --config-file workshop/mkdocs.yml` na pierwszym planie.
> **Powinno pojawić się wyskakujące okno dialogowe z prośbą o otwarcie strony podglądu w przeglądarce.**

Witamy na praktycznych warsztatach poświęconych nauce korzystania z Azure Developer CLI (AZD) ze szczególnym uwzględnieniem wdrażania aplikacji AI. Warsztaty pomogą Ci zdobyć praktyczną wiedzę na temat szablonów AZD w 3 krokach:

1. **Poznawanie** — znajdź odpowiedni dla siebie szablon.
1. **Wdrażanie** — wdróż rozwiązanie i sprawdź, czy działa
1. **Dostosowywanie** — modyfikuj i rozwijaj rozwiązanie, aby dopasować je do siebie!

Podczas tych warsztatów poznasz także podstawowe narzędzia i przepływy pracy dla deweloperów, które pomogą Ci usprawnić cały proces tworzenia oprogramowania.

| | | 
|:---|:---|
| **📚 Strona główna kursu**| [AZD dla początkujących](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 Dokumentacja** | [Rozpocznij pracę z szablonami AI](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️Szablony AI** | [Szablony Microsoft Foundry](https://ai.azure.com/templates) |
|**🚀 Następne kroki** | [Podejmij wyzwanie](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## Przegląd warsztatów

**Czas trwania:** 3–4 godziny  
**Poziom:** Od początkującego do średniozaawansowanego  
**Wymagania wstępne:** Podstawowa znajomość platformy Azure, pojęć związanych ze sztuczną inteligencją, VS Code i narzędzi wiersza poleceń.

To praktyczne warsztaty, podczas których uczysz się przez działanie. Po ukończeniu ćwiczeń zalecamy zapoznanie się z programem AZD dla początkujących, aby kontynuować naukę najlepszych praktyk w zakresie bezpieczeństwa i produktywności.

| Czas| Moduł  | Cel |
|:---|:---|:---|
| 15 min | Wprowadzenie | Wprowadzenie do tematu i omówienie celów |
| 30 min | Wybór szablonu AI | Poznaj dostępne opcje i wybierz szablon początkowy | 
| 30 min | Weryfikacja szablonu AI | Wdróż domyślne rozwiązanie na platformie Azure |
| 30 min | Analiza szablonu AI | Poznaj strukturę i konfigurację |
| 30 min | Konfiguracja szablonu AI | Aktywuj i wypróbuj dostępne funkcje |
| 30 min | Dostosowywanie szablonu AI | Dostosuj szablon do swoich potrzeb |
| 30 min | Usuwanie infrastruktury | Wyczyść i zwolnij zasoby |
| 15 min | Podsumowanie i następne kroki | Materiały do nauki, wyzwanie warsztatowe |
| | |

## Czego się nauczysz

Potraktuj szablon AZD jako środowisko do nauki, w którym możesz poznawać różne możliwości i narzędzia do kompleksowego tworzenia rozwiązań w Microsoft Foundry. Po ukończeniu warsztatów powinieneś mieć intuicyjne rozeznanie w narzędziach i pojęciach związanych z tym obszarem.

| Pojęcie  | Cel |
|:---|:---|
| **Azure Developer CLI** | Poznaj polecenia i przepływy pracy narzędzia|
| **Szablony AZD**| Poznaj strukturę projektu i konfigurację|
| **Agent Azure AI**| Udostępnij i wdróż projekt Microsoft Foundry  |
| **Azure AI Search**| Włącz inżynierię kontekstu z użyciem agentów |
| **Obserwowalność**| Poznaj śledzenie, monitorowanie i ewaluacje |
| **Testy red team**| Poznaj testy adwersarialne i metody ograniczania ryzyka |
| | |

## Moduły warsztatów

Gotowy, aby rozpocząć? Przejdź do modułów warsztatów:

- [Moduł 1: Wybór szablonu AI](instructions/1-Select-AI-Template.md)
- [Moduł 2: Weryfikacja szablonu AI](instructions/2-Validate-AI-Template.md) 
- [Moduł 3: Analiza szablonu AI](instructions/3-Deconstruct-AI-Template.md)
- [Moduł 4: Konfiguracja szablonu AI](instructions/4-Configure-AI-Template.md)
- [Moduł 5: Dostosowywanie szablonu AI](instructions/5-Customize-AI-Template.md)
- [Moduł 6: Usuwanie infrastruktury](instructions/6-Teardown-Infrastructure.md)
- [Moduł 7: Podsumowanie i następne kroki](instructions/7-Wrap-up.md)

## Masz uwagi?

Zgłoś problem w tym repozytorium (oznacz go etykietą `Workshop`) lub dołącz do nas na [Discordzie](https://aka.ms/foundry/discord) i napisz na naszym kanale `#get-help` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->