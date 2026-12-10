# 1. Wybierz szablon

> [!TIP]
> **Po ukończeniu tego modułu będziesz umieć:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. Analogia do budowy domu

Tworzenie nowoczesnej aplikacji AI gotowej do wdrożenia w przedsiębiorstwie _od podstaw_ może być przytłaczające. To trochę tak, jakby samodzielnie budować nowy dom, cegła po cegle. Tak, da się to zrobić! Ale nie jest to najskuteczniejszy sposób na osiągnięcie pożądanego efektu! 

Zamiast tego często zaczynamy od istniejącego _projektu_, , a następnie współpracujemy z architektem, aby dostosować go do naszych wymagań. I właśnie takie podejście należy zastosować przy tworzeniu inteligentnych aplikacji. Najpierw znajdź architekturę odpowiednią dla danego problemu. Następnie współpracuj z architektem rozwiązań, aby dostosować i opracować rozwiązanie dla konkretnego scenariusza.

Ale gdzie znaleźć takie projekty? I jak znaleźć architekta, który nauczy nas samodzielnie dostosowywać i wdrażać te projekty? Podczas tych warsztatów odpowiemy na te pytania, przedstawiając trzy technologie:

1. [Azure Developer CLI](https://aka.ms/azd) — narzędzie open source, które przyspiesza drogę dewelopera od lokalnego tworzenia (kompilacji) do wdrożenia w chmurze (publikacji).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) — ustandaryzowane repozytoria open source zawierające przykładowy kod, pliki infrastruktury i konfiguracji potrzebne do wdrożenia architektury rozwiązania.
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) — agent programistyczny oparty na wiedzy o platformie Azure, który może pomóc w poruszaniu się po bazie kodu i wprowadzaniu zmian za pomocą języka naturalnego.

Mając te narzędzia, możemy teraz _znaleźć_ odpowiedni szablon, _wdrożyć_ go, aby sprawdzić, czy działa, i _dostosować_ go do konkretnych scenariuszy. Zaczynajmy i poznajmy działanie tych narzędzi.


---

## 2. Azure Developer CLI

Narzędzie [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (lub `azd`) jest narzędziem wiersza poleceń typu open source, które może przyspieszyć przejście od kodu do chmury dzięki zestawowi przyjaznych dla deweloperów poleceń, działających w spójny sposób w różnych środowiskach IDE, (programistycznych) i CI/CD (DevOps) .

Dzięki `azd`, proces wdrażania może być tak prosty jak:

- `azd init` — inicjowanie nowego projektu AI na podstawie istniejącego szablonu AZD.
- `azd up` — aprowizowanie infrastruktury i wdrażanie aplikacji w jednym kroku.
- `azd monitor` — uzyskiwanie monitorowania i diagnostyki wdrożonej aplikacji w czasie rzeczywistym.
- `azd pipeline config` — konfigurowanie potoków CI/CD w celu automatyzacji wdrożeń na platformie Azure.

**🎯 | ĆWICZENIE**: <br/> Poznaj teraz `azd` narzędzie wiersza poleceń w swoim środowisku warsztatowym. Może to być GitHub Codespaces, kontener deweloperski lub lokalna kopia repozytorium z zainstalowanymi wymaganymi składnikami. Zacznij od wpisania tego polecenia, aby sprawdzić, co potrafi to narzędzie:

```bash title="" linenums="0"
azd help
```

![Flow](../../../../../translated_images/pl/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. Szablon AZD

Aby `azd` osiągnąć ten cel, narzędzie musi znać infrastrukturę do aprowizowania, ustawienia konfiguracji do zastosowania oraz aplikację do wdrożenia. Właśnie w tym pomagają [szablony AZD](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) . 

Szablony AZD to repozytoria open source łączące przykładowy kod z plikami infrastruktury i konfiguracji wymaganymi do wdrożenia architektury rozwiązania.
Dzięki podejściu _Infrastruktura jako kod_ (IaC) umożliwiają kontrolowanie wersji definicji zasobów szablonu i ustawień konfiguracji (tak jak kodu źródłowego aplikacji) — tworząc wielokrotnego użytku i spójne przepływy pracy dla użytkowników danego projektu.

Podczas tworzenia szablonu AZD lub ponownego używania go w _swoim_ scenariuszu, rozważ następujące pytania:

1. Co tworzysz? → Czy istnieje szablon zawierający kod początkowy dla takiego scenariusza?
1. Jak zaprojektowano Twoje rozwiązanie? → Czy istnieje szablon zawierający niezbędne zasoby?
1. Jak wdrażasz swoje rozwiązanie? → Pomyśl o `azd deploy` przed/i powdrożeniowych hakach!
1. Jak możesz je dodatkowo zoptymalizować? → Pomyśl o wbudowanym monitorowaniu i potokach automatyzacji!

**🎯 | ĆWICZENIE**: <br/> 
Odwiedź [galerię Awesome AZD](https://azure.github.io/awesome-azd/) i użyj filtrów, aby przejrzeć ponad 250 dostępnych szablonów. Sprawdź, czy znajdziesz taki, który odpowiada _Twoim_ wymaganiom dotyczącym scenariusza.

![Code](../../../../../translated_images/pl/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. Szablony aplikacji AI

W przypadku aplikacji opartych na AI firma Microsoft udostępnia wyspecjalizowane szablony wykorzystujące **Microsoft Foundry** i **Foundry Agents**. Szablony te przyspieszają tworzenie inteligentnych aplikacji gotowych do wdrożenia w środowisku produkcyjnym.

### Szablony Microsoft Foundry i Foundry Agents

Wybierz poniżej szablon do wdrożenia. Każdy szablon jest dostępny w [Awesome AZD](https://azure.github.io/awesome-azd/) i można go zainicjować za pomocą jednego polecenia.

| Szablon | Opis | Polecenie wdrożenia |
|----------|-------------|----------------|
| **[Czat AI z RAG](https://github.com/Azure-Samples/azure-search-openai-demo)** | Aplikacja czatu oparta na wyszukiwaniu | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[Rozpocznij pracę z agentami AI](https://github.com/Azure-Samples/get-started-with-ai-agents)** | Aplikacja czatu oparta na agentach; używana podczas tych warsztatów | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[Rozpocznij pracę z czatem AI](https://github.com/Azure-Samples/get-started-with-ai-chat)** | Podstawowa aplikacja czatu AI | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

To alternatywne rozwiązania: zainicjuj **jeden** szablon w osobnym, pustym katalogu. Końcowy `.` wskazuje ten katalog; pominięcie go w obecnych wersjach AZD powoduje utworzenie podkatalogu o nazwie szablonu. Inicjalizacja pobiera projekt; `azd up` wykonuje płatne wdrożenie po sprawdzeniu wymagań wstępnych, zasobów, dostępności w regionie i limitu przydziału.

### Szybki start

1. **Przeglądaj szablony**: Odwiedź [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) i filtruj według `AI`, `Agents`, lub `Microsoft Foundry`
2. **Wybierz szablon**: Wybierz szablon dopasowany do swojego zastosowania
3. **Zainicjuj**: Uruchom polecenie `azd init` dla wybranego szablonu
4. **Wdróż**: Uruchom `azd up` aby aprowizować zasoby i wdrożyć aplikację

**🎯 | ĆWICZENIE**: <br/>
Wybierz jeden z powyższych szablonów, zależnie od swojego scenariusza:

- **Kontynuujesz te warsztaty?** → Wybierz **Rozpocznij pracę z agentami AI**
- **Tworzysz czat oparty na wyszukiwaniu?** → Poznaj **Czat AI z RAG** osobno
- **Potrzebujesz innej architektury?** → Przeszukaj galerię i sprawdź rzeczywiste repozytorium, stan implementacji oraz wymagania wstępne

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> **Poznaj więcej szablonów**
> Galeria [Awesome AZD](https://azure.github.io/awesome-azd/) zawiera ponad 250 szablonów. Użyj filtrów, aby znaleźć szablony spełniające konkretne wymagania dotyczące języka, struktury i usług platformy Azure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->