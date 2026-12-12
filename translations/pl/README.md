# AZD dla początkujących: uporządkowana ścieżka nauki

![AZD dla początkujących](../../translated_images/pl/azdbeginners.5527441dd9f74068.webp) 

[![Obserwujący na GitHubie](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![Forki na GitHubie](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![Gwiazdy na GitHubie](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Discord Azure](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Tłumaczenia automatyczne (Zawsze aktualne)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bułgarski](../bg/README.md) | [Birmański (Mjanma)](../my/README.md) | [Chiński (uproszczony)](../zh-CN/README.md) | [Chiński (tradycyjny, Hongkong)](../zh-HK/README.md) | [Chiński (tradycyjny, Makau)](../zh-MO/README.md) | [Chiński (tradycyjny, Tajwan)](../zh-TW/README.md) | [Chorwacki](../hr/README.md) | [Czeski](../cs/README.md) | [Duński](../da/README.md) | [Niderlandzki](../nl/README.md) | [Estoński](../et/README.md) | [Fiński](../fi/README.md) | [Francuski](../fr/README.md) | [Niemiecki](../de/README.md) | [Grecki](../el/README.md) | [Hebrajski](../he/README.md) | [Hindi](../hi/README.md) | [Węgierski](../hu/README.md) | [Indonezyjski](../id/README.md) | [Włoski](../it/README.md) | [Japoński](../ja/README.md) | [Kannada](../kn/README.md) | [Khmerski](../km/README.md) | [Koreański](../ko/README.md) | [Litewski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigeryjski pidżyn](../pcm/README.md) | [Norweski](../no/README.md) | [Perski (Farsi)](../fa/README.md) | [Polski](./README.md) | [Portugalski (Brazylia)](../pt-BR/README.md) | [Portugalski (Portugalia)](../pt-PT/README.md) | [Pendżabski (Gurmukhi)](../pa/README.md) | [Rumuński](../ro/README.md) | [Rosyjski](../ru/README.md) | [Serbski (cyrylica)](../sr/README.md) | [Słowacki](../sk/README.md) | [Słoweński](../sl/README.md) | [Hiszpański](../es/README.md) | [Suahili](../sw/README.md) | [Szwedzki](../sv/README.md) | [Tagalski (Filipiński)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajski](../th/README.md) | [Turecki](../tr/README.md) | [Ukraiński](../uk/README.md) | [Urdu](../ur/README.md) | [Wietnamski](../vi/README.md)

> **Preferujesz klonowanie lokalne?**
>
> To repozytorium zawiera tłumaczenia na ponad 50 języków, co znacznie zwiększa rozmiar pobieranych danych. Aby sklonować repozytorium bez tłumaczeń, użyj rzadkiego pobierania:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dzięki temu pobierzesz wszystko, czego potrzebujesz, aby ukończyć kurs, znacznie szybciej.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Co nowego w azd

> **Bazowy stan walidacji przykładów (2026-12-10):** Najnowsza stabilna wersja głównego komponentu to
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Ta wersja zmienia podstawianie zmiennych środowiskowych, aby zachowywać cudzysłowy, ukośniki odwrotne
> i znaki nowej linii w Bicep/oraz parametrach Terraform. Istniejące potoki powinny ponownie uruchomić
> `azd pipeline config` i sprawdzić wygenerowane zmiany. Nowa obsługa
> `azd infra generate` dostawców rozszerzeń pozostaje w **wersji zapoznawczej**.
> Zobacz [zapis walidacji przykładów](examples/VALIDATION.md) — zawiera on informacje o tym, co faktycznie
> sprawdzono; przegląd wydania nie jest dowodem pomyślnego wdrożenia w chmurze.

### Co oznaczają grudniowe testy przykładów dla Twojej nauki

Zacznij od [czterech lokalnych przykładów aplikacji](examples/README.md)z udokumentowanymi dowodami weryfikacji w Azure.
Inwentarz handlowy i wywołania osadzania również przeszły testy, ale pełne wdrożenie handlowe w wielu regionach nadal jest zablokowane;
jego kontenery to symbole zastępcze, a nie działająca aplikacja wieloagentowa.
Pełne wdrożenie handlowe w wielu regionach nadal jest zablokowane;

Pełny obraz Bookworm [kontenera deweloperskiego](docs/chapter-01-foundation/dev-containers.md)
buduje się. Domyślne czynności wykonywane po utworzeniu napotkały błędy TLS publicznego PyPI w sieci walidacyjnej;
jawnie wskazany, zweryfikowany certyfikatem serwer lustrzany umożliwił ukończenie konfiguracji. W dziesięciu przypiętych
zewnętrznych repozytoriach zakończono 11 z 20 kontroli testów/komponentów, a dziewięć
nadal jest zablokowanych. Wyniki te nie potwierdzają poprawności zewnętrznych wdrożeń Azure.
Skorzystaj z [przewodnika do nauki](resources/study-guide.md) z planem ćwiczeń oraz z
[zapisu walidacji](examples/VALIDATION.md) z dokładnymi dowodami i ograniczeniami.

> 📌 **Aktualizacja Foundry GA (2026-11-09):** Pakiet **`microsoft.foundry` 1.0 jest już ogólnie dostępny**, — ogłoszono to [5 listopada 2026 r.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Użyj **`azd >= 1.37.0`** i zainstaluj go za pomocą `azd ext install microsoft.foundry`. Skorzystaj z [instrukcji dotyczących hostowanego agenta](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) konfiguracji, testowania lokalnego i wdrażania. Ta aktualizacja opiera się na opublikowanych wskazówkach, a nie na wdrożeniu w działającej usłudze Azure; ogólna dostępność pakietu nie oznacza, że każda opcjonalna funkcja, rozszerzenie lub zestaw SDK jest ogólnie dostępny.

Azure Developer CLI obsługuje wiele typów aplikacji, w tym aplikacje internetowe, interfejsy API i agentów AI, za pośrednictwem obsługiwanych hostów, szablonów i rozszerzeń.

Oto, co to oznacza dla Ciebie:

- **Pakiet GA do tworzenia aplikacji w Foundry.** `microsoft.foundry` instaluje siedem podstawowych rozszerzeń, w tym rozszerzenia agentów, projektów i Agent Inspector. Kod agenta i ustawienia wdrożenia pozostają razem w `azure.yaml`.
- **Testuj lokalnie, a następnie wdrażaj swój kod.** Użyj `azd ai agent init --deploy-mode code`, `azd provision`oraz `azd ai agent run` do sprawdzania lokalnych żądań i odpowiedzi. Następnie użyj `azd deploy` do zdalnego kompilowania w Foundry, bez lokalnego tworzenia obrazu kontenera.
- **Oceniaj jakość oddzielnie.** Zainstaluj **`azure.ai.evaluations`** na potrzeby `azd ai eval generate`, `init`oraz `run start`; nie jest ono częścią pakietu. Przechowuj sprawdzone zestawy danych i rubryki wraz z kodem. W przypadku starszych projektów skorzystaj z [przewodnika migracji dotyczącego oceny i optymalizacji](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Wykorzystaj konfigurację ponownie w CI/CD.** Po pomyślnym `azd up`skonfiguruj potok za pomocą `azd pipeline config`. Zainstaluj pakiet na agencie wykonawczym i zachowaj wygenerowane ustawienia uwierzytelniania i środowiska.
- **Łatwiejsze codzienne korzystanie.** Najnowsze wersje sprawiły, że `azd init` jest idempotentne (i bezpieczne do ponownego uruchomienia), automatycznie `azd auth login` usuwają nieaktualne tokeny i dodają przyjazny `azd tool` monit konfiguracji przy pierwszym uruchomieniu.
- **Podstawowy przepływ pracy się nie zmienił.** Niezależnie od tego, czy wdrażasz aplikację z listą zadań, mikrousługę, czy wieloagentowe rozwiązanie AI — polecenia są takie same.

> **Uwaga dla użytkowników Aspire:** Microsoft nazywa teraz ten produkt po prostu **Aspire** (wcześniej „.NET Aspire”). Obsługa Aspire w azd pozostaje bez zmian — zmieniła się tylko nazwa.

Jeśli korzystasz już z azd, obsługa AI jest naturalnym rozszerzeniem, a nie osobnym narzędziem czy zaawansowaną ścieżką. Jeśli dopiero zaczynasz, poznasz jeden przepływ pracy, który sprawdzi się w każdym przypadku.

---

## 🚀 Czym jest Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** to przyjazne dla programistów narzędzie wiersza poleceń, które ułatwia wdrażanie aplikacji w Azure. Zamiast ręcznie tworzyć i łączyć dziesiątki zasobów Azure, możesz wdrożyć całe aplikacje za pomocą jednego polecenia.

### Magia `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

Szablon dostarcza aplikację i konfigurację infrastruktury. Pomyślne wdrożenie nadal wymaga obsługiwanych usług,/modeli, wystarczających limitów przydziału i uprawnień, prawidłowych danych wejściowych oraz weryfikacji wdrożonej aplikacji. `azd up` nie sprawia automatycznie, że szablon jest bezpieczny, zgodny z przepisami ani gotowy do użycia w środowisku produkcyjnym.

---

## ❓ Azure Developer CLI a Azure CLI: czym się różnią?

To najczęstsze pytanie zadawane przez początkujących. Oto prosta odpowiedź:

| Funkcja | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Przeznaczenie** | Zarządzanie pojedynczymi zasobami Azure | Wdrażanie kompletnych aplikacji |
| **Podejście** | Skupienie na infrastrukturze | Skupienie na aplikacji |
| **Przykład** | `az webapp create --name myapp...` | `azd up` |
| **Krzywa uczenia się** | Trzeba znać usługi Azure | Wystarczy znać swoją aplikację |
| **Najlepsze do** | DevOps, infrastruktury | Programowania, prototypowania |

### Prosta analogia

- **Azure CLI** przypomina posiadanie wszystkich narzędzi do budowy domu — młotków, pił i gwoździ. Możesz zbudować wszystko, ale musisz znać się na budownictwie.
- **Azure Developer CLI** przypomina wynajęcie wykonawcy — opisujesz, czego chcesz, a on zajmuje się budową.

### Kiedy używać którego narzędzia

| Scenariusz | Użyj tego |
|----------|----------|
| „Chcę szybko wdrożyć moją aplikację internetową” | `azd up` |
| „Muszę utworzyć tylko konto magazynu” | `az storage account create` |
| „Tworzę kompletną aplikację AI” | `azd init --template azure-search-openai-demo` |
| „Muszę zdiagnozować konkretny zasób Azure” | `az resource show` |
| „Chcę wdrożyć aplikację w skonfigurowanym środowisku produkcyjnym” | Przed kontynuowaniem sprawdź konfigurację, dostęp, koszty i zabezpieczenia operacyjne `azd up --environment production` |

### Współpracują ze sobą!

AZD i Azure CLI mają oddzielne uwierzytelnianie i konfigurację. Używaj `azd auth login` w przypadku AZD, a `az login` gdy hak lub polecenie diagnostyczne wyraźnie wymaga Azure CLI. Możesz używać obu narzędzi:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Znajdź szablony w Awesome AZD

Nie zaczynaj od zera! **Awesome AZD** to społecznościowa kolekcja gotowych do wdrożenia szablonów:

| Zasób | Opis |
|----------|-------------|
| 🔗 [**Galeria Awesome AZD**](https://azure.github.io/awesome-azd/) | Przeglądaj ponad 200 szablonów i wdrażaj je jednym kliknięciem |
| 🔗 [**Prześlij szablon**](https://github.com/Azure/awesome-azd/issues) | Współtwórz społeczność, dodając własny szablon |
| 🔗 [**Repozytorium GitHub**](https://github.com/Azure/awesome-azd) | Dodaj gwiazdkę i poznaj kod źródłowy |

### Popularne szablony AI w Awesome AZD

Wybierz jeden szablon i umieść go w osobnym, pustym katalogu; poniższe polecenia są alternatywne. Końcowe `.` inicjuje ten katalog.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Pierwsze kroki w 3 etapach

Zanim zaczniesz, upewnij się, że komputer jest gotowy na wdrożenie wybranego szablonu:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jeśli którykolwiek z wymaganych testów zakończy się niepowodzeniem, najpierw rozwiąż problem, a następnie przejdź do szybkiego startu.

### Etap 1: Instalacja AZD (2 minuty)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### Etap 2: Uwierzytelnianie na potrzeby AZD

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Jeśli nie masz pewności, której opcji potrzebujesz, skorzystaj z pełnego procesu konfiguracji opisanego w [Instalacja i konfiguracja](docs/chapter-01-foundation/installation.md#authentication-setup).

### Krok 3: Wdróż swoją pierwszą aplikację

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Oczekiwany wynik: HTTP 200 z `"status": "healthy"`. Komunikat o zakończeniu wdrażania
sam w sobie nie dowodzi, że aplikacja działa. Starszy `todo-nodejs-mongo`
szablon został zarchiwizowany; w tym krótkim przewodniku użyj aktualizowanego lokalnego przykładu.

### Czyszczenie zasobów (Nie zapomnij!)

```bash
# Review the resources before confirming their removal
azd down
```

Uruchom czyszczenie z wybranego katalogu przykładu i przed potwierdzeniem sprawdź dokładnie środowisko
oraz grupę zasobów. Zweryfikuj usunięcie w Azure; wysłanie żądania
usunięcia nie oznacza, że zasoby zostały usunięte. Ponownie używane zasoby Foundry i
wdrożenia ARM dla handlu detalicznego wymagają osobnego [sprawdzenia przed czyszczeniem](examples/README.md#cleanup).
Nie umieszczaj danych logowania, prywatnych identyfikatorów zasobów/ani zrzutów środowiska
w commitach, zgłoszeniach ani pull requestach.

---

## 📚 Jak korzystać z tego kursu

Ten kurs został zaprojektowany z myślą o **stopniowym przyswajaniu wiedzy** — zacznij od materiałów odpowiadających Twoim umiejętnościom i stopniowo przechodź dalej:

| Twoje doświadczenie | Zacznij tutaj |
|-----------------|------------|
| **Dopiero zaczynasz przygodę z Azure** | [Rozdział 1: Podstawy](#-chapter-1-foundation--quick-start) |
| **Znasz Azure, ale dopiero zaczynasz z AZD** | [Rozdział 1: Podstawy](#-chapter-1-foundation--quick-start) |
| **Chcesz wdrażać aplikacje AI** | [Rozdział 2: Programowanie z myślą o AI](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Chcesz zdobyć praktyczne doświadczenie** | [🎓 Interaktywne warsztaty](workshop/README.md) — laboratorium z przewodnikiem, 3–4 godziny |
| **Potrzebujesz wzorców dla środowiska produkcyjnego** | [Rozdział 8: Produkcja i przedsiębiorstwa](#-chapter-8-production--enterprise-patterns) |

### Szybka konfiguracja

1. **Utwórz fork tego repozytorium**: [![forki w serwisie GitHub](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Sklonuj repozytorium**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Uzyskaj pomoc**: [Społeczność Azure na Discordzie](https://discord.com/invite/ByRwuEEgH4)

> **Wolisz sklonować repozytorium lokalnie?**

> To repozytorium zawiera ponad 50 tłumaczeń językowych, co znacznie zwiększa rozmiar pobieranych danych. Aby sklonować repozytorium bez tłumaczeń, użyj funkcji sparse checkout:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Dzięki temu uzyskasz wszystko, czego potrzebujesz do ukończenia kursu, a pobieranie będzie znacznie szybsze.


## Przegląd kursu

Opanuj Azure Developer CLI (azd) w ramach uporządkowanych rozdziałów zaprojektowanych z myślą o stopniowym przyswajaniu wiedzy. **Szczególny nacisk położono na wdrażanie aplikacji AI z integracją Microsoft Foundry.**

### Dlaczego ten kurs jest niezbędny współczesnym programistom

Programiści wdrażający obciążenia AI często potrzebują wskazówek dotyczących:
- złożonych architektur AI obejmujących wiele usług
- najlepszych praktyk wdrażania AI w środowisku produkcyjnym  
- integracji i konfiguracji usług Azure AI
- optymalizacji kosztów obciążeń AI
- rozwiązywania problemów związanych z wdrażaniem AI

### Cele nauki

Po ukończeniu tego kursu:
- **Opanujesz podstawy AZD**: podstawowe pojęcia, instalację i konfigurację
- **Wdrożysz aplikacje AI**: użyjesz AZD z usługami Microsoft Foundry
- **Zaimplementujesz infrastrukturę jako kod**: będziesz zarządzać zasobami Azure za pomocą szablonów Bicep
- **Rozwiążesz problemy z wdrażaniem**: rozwiążesz typowe problemy i będziesz debugować błędy
- **Zoptymalizujesz rozwiązania pod kątem produkcji**: bezpieczeństwo, skalowanie, monitorowanie i zarządzanie kosztami
- **Zbudujesz rozwiązania wieloagentowe**: wdrożysz złożone architektury AI

## Zanim zaczniesz: konta, dostęp i założenia

Przed rozpoczęciem rozdziału 1 upewnij się, że masz przygotowane poniższe elementy. Opisane dalej kroki instalacji zakładają, że te podstawowe kwestie zostały już załatwione.

- **Subskrypcja Azure**: Możesz użyć istniejącej subskrypcji służbowej lub prywatnej albo utworzyć [bezpłatną wersję próbną](https://aka.ms/azurefreetrial) na początek.
- **Uprawnienia do tworzenia zasobów Azure**: W przypadku większości ćwiczeń potrzebujesz co najmniej roli **Współautor** w docelowej subskrypcji lub grupie zasobów. W niektórych rozdziałach zakłada się również możliwość tworzenia grup zasobów, tożsamości zarządzanych i przypisań RBAC.
- [**Konto GitHub**](https://github.com): Przyda się do tworzenia forka repozytorium, śledzenia własnych zmian i korzystania z GitHub Codespaces podczas warsztatów.
- **Wymagania wstępne dotyczące środowiska uruchomieniowego szablonów**: Niektóre szablony wymagają lokalnych narzędzi, takich jak Node.js, Python, Java lub Docker. Przed rozpoczęciem uruchom narzędzie sprawdzające konfigurację, aby wcześniej wykryć brakujące narzędzia.
- **Podstawowa znajomość terminala**: Nie musisz być ekspertem, ale powinieneś swobodnie uruchamiać polecenia takie jak `git clone`, `azd auth login`, i `azd up`.

> **Praca w subskrypcji przedsiębiorstwa?**
> Jeśli środowiskiem Azure zarządza administrator, z wyprzedzeniem upewnij się, że możesz wdrażać zasoby w subskrypcji lub grupie zasobów, której zamierzasz użyć. Jeśli nie, przed rozpoczęciem poproś o subskrypcję piaskownicy lub dostęp współautora.

> **Dopiero zaczynasz przygodę z Azure?**
> Rozpocznij od własnej subskrypcji próbnej Azure lub subskrypcji z płatnością zgodnie z rzeczywistym użyciem dostępnej pod adresem https://aka.ms/azurefreetrial aby wykonać wszystkie ćwiczenia bez czekania na zatwierdzenia na poziomie dzierżawy.

## 🗺️ Mapa kursu: szybki dostęp do rozdziałów

Każdy rozdział ma własny plik README z celami nauki, krótkimi wprowadzeniami i ćwiczeniami:

| Rozdział | Temat | Lekcje | Czas trwania | Poziom trudności |
|---------|-------|---------|----------|------------|
| **[Rozdz. 1: Podstawy](docs/chapter-01-foundation/README.md)** | Pierwsze kroki | [Podstawy AZD](docs/chapter-01-foundation/azd-basics.md) &#124; [Instalacja](docs/chapter-01-foundation/installation.md) &#124; [Pierwszy projekt](docs/chapter-01-foundation/first-project.md) | 30–45 min | ⭐ |
| **[Rozdz. 2: Programowanie AI](docs/chapter-02-ai-development/README.md)** | Aplikacje oparte na AI | [Integracja z Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [Agenci AI](docs/chapter-02-ai-development/agents.md) &#124; [Wdrażanie modeli](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Warsztaty](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 godz. | ⭐⭐ |
| **[Rozdz. 3: Konfiguracja](docs/chapter-03-configuration/README.md)** | Uwierzytelnianie i bezpieczeństwo | [Konfiguracja](docs/chapter-03-configuration/configuration.md) &#124; [Uwierzytelnianie i bezpieczeństwo](docs/chapter-03-configuration/authsecurity.md) | 45–60 min | ⭐⭐ |
| **[Rozdz. 4: Infrastruktura](docs/chapter-04-infrastructure/README.md)** | IaC i wdrażanie | [Przewodnik wdrażania](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Inicjowanie obsługi](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 godz. | ⭐⭐⭐ |
| **[Rozdz. 5: Wiele agentów](docs/chapter-05-multi-agent/README.md)** | Rozwiązania z agentami AI | [Scenariusz handlu detalicznego](examples/retail-scenario.md) &#124; [Wzorce koordynacji](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 godz. | ⭐⭐⭐⭐ |
| **[Rozdz. 6: Przygotowanie do wdrożenia](docs/chapter-06-pre-deployment/README.md)** | Planowanie i walidacja | [Kontrole wstępne](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Planowanie pojemności](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [Wybór jednostki SKU](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [Application Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 godz. | ⭐⭐ |
| **[Rozdz. 7: Rozwiązywanie problemów](docs/chapter-07-troubleshooting/README.md)** | Debugowanie i naprawianie | [Typowe problemy](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Debugowanie](docs/chapter-07-troubleshooting/debugging.md) &#124; [Problemy AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 godz. | ⭐⭐ |
| **[Rozdz. 8: Produkcja](docs/chapter-08-production/README.md)** | Wzorce dla przedsiębiorstw | [Praktyki produkcyjne](docs/chapter-08-production/production-ai-practices.md) | 2–3 godz. | ⭐⭐⭐⭐ |
| **[🎓 Warsztaty](workshop/README.md)** | Ćwiczenia praktyczne | [Wprowadzenie](workshop/docs/instructions/0-Introduction.md) &#124; [Wybór](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Walidacja](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Analiza](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfiguracja](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Dostosowywanie](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Usuwanie zasobów](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Podsumowanie](workshop/docs/instructions/7-Wrap-up.md) | 3–4 godz. | ⭐⭐ |

**Łączny czas trwania kursu:** ~10–14 godzin | **Rozwój umiejętności:** Od początkującego do gotowości do pracy w środowisku produkcyjnym

---

## 📚 Rozdziały edukacyjne

*Wybierz ścieżkę nauki odpowiednią do swojego doświadczenia i celów*

### 🚀 Rozdział 1: Podstawy i szybki start
**Wymagania wstępne**: Subskrypcja Azure, podstawowa znajomość wiersza poleceń  
**Czas trwania**: 30–45 minut  
**Poziom trudności**: ⭐

#### Czego się nauczysz
- Poznasz podstawy Azure Developer CLI
- Zainstalujesz AZD na swojej platformie
- Wykonasz pierwsze udane wdrożenie

#### Materiały edukacyjne
- **🎯 Zacznij tutaj**: [Czym jest Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Teoria**: [Podstawy AZD](docs/chapter-01-foundation/azd-basics.md) — podstawowe pojęcia i terminologia
- **⚙️ Konfiguracja**: [Instalacja i konfiguracja](docs/chapter-01-foundation/installation.md) — przewodniki dla poszczególnych platform
- **🛠️ Ćwiczenia praktyczne**: [Twój pierwszy projekt](docs/chapter-01-foundation/first-project.md) — samouczek krok po kroku
- **📋 Szybki przewodnik**: [Ściągawka z poleceniami](resources/cheat-sheet.md)

#### Ćwiczenia praktyczne
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 Efekt rozdziału**: Pomyślnie wdrożysz prostą aplikację internetową w Azure za pomocą AZD

**✅ Weryfikacja sukcesu:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Nakład czasu:** 30–45 minut  
**📈 Poziom umiejętności po ukończeniu:** Potrafisz samodzielnie wdrażać podstawowe aplikacje

---

### 🤖 Rozdział 2: Programowanie z myślą o AI (Polecany programistom AI)
**Wymagania wstępne**: Ukończony rozdział 1  
**Czas trwania**: 1–2 godziny  
**Poziom trudności**: ⭐⭐

#### Czego się nauczysz
- Integracji Microsoft Foundry z AZD
- Wdrażania aplikacji opartych na AI
- Rozumienia konfiguracji usług AI

#### Materiały edukacyjne
- **🎯 Zacznij tutaj**: [Integracja z Microsoft Foundry](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 Agenci AI**: [Przewodnik po agentach AI](docs/chapter-02-ai-development/agents.md) — wdrażanie inteligentnych agentów za pomocą AZD
- **📖 Wzorce**: [Wdrażanie modeli AI](docs/chapter-02-ai-development/ai-model-deployment.md) — wdrażanie modeli AI i zarządzanie nimi
- **🛠️ Warsztaty**: [Laboratorium warsztatowe AI](docs/chapter-02-ai-development/ai-workshop-lab.md) — przygotuj swoje rozwiązania AI do współpracy z AZD
- **🎥 Przewodnik interaktywny**: [Materiały warsztatowe](workshop/README.md) — nauka w przeglądarce za pomocą MkDocs * Środowisko DevContainer
- **📋 Szablony**: [Szablony Microsoft Foundry](#featured-microsoft-foundry-templates)
- **📝 Przykłady**: [Przykłady wdrażania AZD](examples/README.md)

#### Ćwiczenia praktyczne
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 Efekt rozdziału**: Wdrożysz i skonfigurujesz aplikację czatu opartą na AI z obsługą RAG

**✅ Weryfikacja sukcesu:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Nakład czasu:** 1–2 godziny  
**📈 Poziom umiejętności po ukończeniu:** Potrafisz wdrażać aplikacje AI oraz wskazywać dodatkowe wymagania dotyczące gotowości do pracy w środowisku produkcyjnym
**💰 Świadomość kosztów:** Poznasz $80-150/miesięczne koszty programistyczne, $300-3500/miesięczne koszty produkcyjne

#### 💰 Koszty wdrażania AI

**Środowisko programistyczne (Szacunkowo $80-150/miesiąc):**
- Modele Microsoft Foundry (Płatność zgodnie z rzeczywistym użyciem): $0-50/miesiąc (w zależności od liczby użytych tokenów)
- AI Search (Warstwa Basic): $75/miesiąc
- Container Apps (Warstwa Consumption): $0-20/miesiąc
- Magazyn (Warstwa Standard): $1-5/miesiąc

**Środowisko produkcyjne (Szacunkowo $300-3,500+/miesiąc):**
- Modele Microsoft Foundry (PTU zapewniające stałą wydajność): $3,000+/miesiąc LUB płatność zgodnie z rzeczywistym użyciem przy dużym wolumenie
- AI Search (Warstwa Standard): $250/miesiąc
- Container Apps (Warstwa Dedicated): $50-100/miesiąc
- Application Insights: $5-50/miesiąc
- Magazyn (Warstwa Premium): $10-50/miesiąc

**💡 Wskazówki dotyczące optymalizacji kosztów:**
- Sprawdź ceny wnioskowania modelu i środki przypisane do konta; Azure OpenAI nie zapewnia uniwersalnego bezpłatnego limitu 50 000 tokenów miesięcznie
- Uruchom `azd down` aby usunąć zasoby, gdy nie są już potrzebne; wcześniej sprawdź wybrane środowisko
- Zacznij od rozliczania zależnego od zużycia; na PTU przejdź tylko w przypadku produkcji
- Użyj `azd provision --preview` aby sprawdzić planowaną infrastrukturę, a następnie oszacuj ceny wynikowych zasobów w kalkulatorze cen Azure
- Włącz automatyczne skalowanie: płać tylko za rzeczywiste zużycie

**Monitorowanie kosztów:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ Rozdział 3: Konfiguracja i uwierzytelnianie
**Wymagania wstępne**: Ukończony rozdział 1  
**Czas trwania**: 45–60 minut  
**Poziom trudności**: ⭐⭐

#### Czego się nauczysz
- Konfigurowania i zarządzania środowiskami
- Najlepszych praktyk dotyczących uwierzytelniania i zabezpieczeń
- Nazywania i organizowania zasobów

#### Materiały do nauki
- **📖 Konfiguracja**: [Przewodnik konfiguracji](docs/chapter-03-configuration/configuration.md) - Konfiguracja środowiska
- **🔐 Zabezpieczenia**: [Wzorce uwierzytelniania i tożsamość zarządzana](docs/chapter-03-configuration/authsecurity.md) - Wzorce uwierzytelniania
- **📝 Przykłady**: [Przykład aplikacji bazodanowej](examples/database-app/README.md) - Przykłady AZD z bazą danych

#### Ćwiczenia praktyczne
- Konfigurowanie wielu środowisk (dev, staging, prod)
- Konfigurowanie uwierzytelniania za pomocą tożsamości zarządzanej
- Implementowanie konfiguracji specyficznych dla środowiska

**💡 Efekt rozdziału**: Zarządzanie wieloma środowiskami z odpowiednim uwierzytelnianiem i zabezpieczeniami

---

### 🏗️ Rozdział 4: Infrastruktura jako kod i wdrażanie
**Wymagania wstępne**: Ukończone rozdziały 1–3  
**Czas trwania**: 1–1,5 godziny  
**Poziom trudności**: ⭐⭐⭐

#### Czego się nauczysz
- Zaawansowanych wzorców wdrażania
- Infrastruktury jako kod z użyciem Bicep
- Strategii aprowizacji zasobów

#### Materiały do nauki
- **📖 Wdrażanie**: [Przewodnik wdrażania](docs/chapter-04-infrastructure/deployment-guide.md) - Kompleksowe przepływy pracy
- **🏗️ Aprowizacja**: [Aprowizowanie zasobów](docs/chapter-04-infrastructure/provisioning.md) - Zarządzanie zasobami Azure
- **📝 Przykłady**: [Przykład aplikacji kontenerowej](../../examples/container-app) - Wdrażanie aplikacji w kontenerach

#### Ćwiczenia praktyczne
- Tworzenie niestandardowych szablonów Bicep
- Wdrażanie aplikacji złożonych z wielu usług
- Implementowanie strategii wdrażania typu blue-green

**💡 Efekt rozdziału**: Wdrażanie złożonych aplikacji wielousługowych przy użyciu niestandardowych szablonów infrastruktury

---

### 🎯 Rozdział 5: Wieloagentowe rozwiązania AI (Zaawansowany)
**Wymagania wstępne**: Ukończone rozdziały 1–2  
**Czas trwania**: 2–3 godziny  
**Poziom trudności**: ⭐⭐⭐⭐

#### Czego się nauczysz
- Wzorców architektury wieloagentowej
- Orkiestracji i koordynacji agentów
- Wdrażania AI gotowego do użytku produkcyjnego

#### Materiały do nauki
- **🤖 Wyróżniony projekt**: [Wieloagentowe rozwiązanie dla handlu detalicznego](examples/retail-scenario.md) - Schemat architektury, a nie kompletna aplikacja
- **🛠️ Szablony ARM**: [Pakiet szablonów ARM](../../examples/retail-multiagent-arm-template) - Szkielet infrastruktury; sprawdź wymagania wstępne i brakujące komponenty aplikacji
- **📖 Architektura**: [Wzorce koordynacji wieloagentowej](docs/chapter-06-pre-deployment/coordination-patterns.md) - Wzorce

#### Ćwiczenia praktyczne
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 Efekt rozdziału**: Poznaj projektowanie systemów wieloagentowych i określ prace związane z implementacją, walidacją i eksploatacją, które są niezbędne poza przygotowaniem szkieletu infrastruktury

---

### 🔍 Rozdział 6: Walidacja i planowanie przed wdrożeniem
**Wymagania wstępne**: Ukończony rozdział 4  
**Czas trwania**: 1 godzina  
**Poziom trudności**: ⭐⭐

#### Czego się nauczysz
- Planowania pojemności i walidacji zasobów
- Strategii wyboru jednostek SKU
- Kontroli przedwdrożeniowych i automatyzacji

#### Materiały do nauki
- **📊 Planowanie**: [Planowanie pojemności](docs/chapter-06-pre-deployment/capacity-planning.md) - Walidacja zasobów
- **💰 Wybór**: [Wybór jednostek SKU](docs/chapter-06-pre-deployment/sku-selection.md) - Ekonomiczne rozwiązania
- **✅ Walidacja**: [Kontrole przedwdrożeniowe](docs/chapter-06-pre-deployment/preflight-checks.md) - Zautomatyzowane skrypty

#### Ćwiczenia praktyczne
- Uruchamianie skryptów walidacji pojemności
- Optymalizowanie wyboru jednostek SKU pod kątem kosztów
- Implementowanie zautomatyzowanych kontroli przed wdrożeniem

**💡 Efekt rozdziału**: Walidowanie i optymalizowanie wdrożeń przed ich uruchomieniem

---

### 🚨 Rozdział 7: Rozwiązywanie problemów i debugowanie
**Wymagania wstępne**: Ukończony dowolny rozdział dotyczący wdrażania  
**Czas trwania**: 1–1,5 godziny  
**Poziom trudności**: ⭐⭐

#### Czego się nauczysz
- Systematycznego podejścia do debugowania
- Typowych problemów i ich rozwiązań
- Rozwiązywania problemów specyficznych dla AI

#### Materiały do nauki
- **🔧 Typowe problemy**: [Typowe problemy](docs/chapter-07-troubleshooting/common-issues.md) - FAQ i rozwiązania
- **🕵️ Debugowanie**: [Przewodnik debugowania](docs/chapter-07-troubleshooting/debugging.md) - Strategie krok po kroku
- **🤖 Problemy z AI**: [Rozwiązywanie problemów specyficznych dla AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - Problemy z usługami AI

#### Ćwiczenia praktyczne
- Diagnozowanie błędów wdrażania
- Rozwiązywanie problemów z uwierzytelnianiem
- Debugowanie łączności usług AI

**💡 Efekt rozdziału**: Samodzielne diagnozowanie i rozwiązywanie typowych problemów z wdrażaniem

---

### 🏢 Rozdział 8: Wzorce dla środowisk produkcyjnych i przedsiębiorstw
**Wymagania wstępne**: Ukończone rozdziały 1–4  
**Czas trwania**: 2–3 godziny  
**Poziom trudności**: ⭐⭐⭐⭐

#### Czego się nauczysz
- Strategii wdrażania produkcyjnego
- Wzorców zabezpieczeń dla przedsiębiorstw
- Monitorowania i optymalizacji kosztów

#### Materiały do nauki
- **🏭 Środowisko produkcyjne**: [Najlepsze praktyki dotyczące produkcyjnego AI](docs/chapter-08-production/production-ai-practices.md) - Wzorce dla przedsiębiorstw
- **📝 Przykłady**: [Przykład mikrousług](../../examples/microservices) - Złożone architektury
- **📊 Monitorowanie**: [Integracja z Application Insights](docs/chapter-06-pre-deployment/application-insights.md) - Monitorowanie

#### Ćwiczenia praktyczne
- Implementowanie wzorców zabezpieczeń dla przedsiębiorstw
- Konfigurowanie kompleksowego monitorowania
- Wdrażanie na produkcję z odpowiednim nadzorem

**💡 Efekt rozdziału**: Wdrażanie aplikacji gotowych dla przedsiębiorstw z pełnymi możliwościami produkcyjnymi

---

## 🎓 Przegląd warsztatów: praktyczna nauka

> **⚠️ STATUS WARSZTATÓW: trwają prace nad materiałami**  
> Materiały warsztatowe są obecnie opracowywane i udoskonalane. Podstawowe moduły działają, ale niektóre zaawansowane sekcje są niekompletne. Aktywnie pracujemy nad ukończeniem wszystkich treści. [Śledź postępy →](workshop/README.md)

### Interaktywne materiały warsztatowe
**Kompleksowa nauka przez praktykę z narzędziami w przeglądarce i ćwiczeniami z instrukcjami**

Materiały warsztatowe zapewniają uporządkowaną, interaktywną naukę, która uzupełnia przedstawiony powyżej program podzielony na rozdziały. Warsztaty są przeznaczone zarówno do samodzielnej nauki we własnym tempie, jak i do zajęć prowadzonych przez instruktora.

#### 🛠️ Funkcje warsztatów
- **Interfejs w przeglądarce**: Kompletne warsztaty oparte na MkDocs z wyszukiwaniem, kopiowaniem i wyborem motywu
- **Integracja z GitHub Codespaces**: Konfigurowanie środowiska programistycznego jednym kliknięciem
- **Ustrukturyzowana ścieżka nauki**: Ćwiczenia z instrukcjami podzielone na 8 modułów (Łącznie 3–4 godziny)
- **Metodyka stopniowego postępu**: Wprowadzenie → Wybór → Walidacja → Analiza struktury → Konfiguracja → Dostosowanie → Usuwanie → Podsumowanie
- **Interaktywne środowisko DevContainer**: Wstępnie skonfigurowane narzędzia i zależności

#### 📚 Struktura modułów warsztatów
Warsztaty wykorzystują **metodykę obejmującą 8 modułów i stopniowy postęp** która prowadzi od rozpoznania do biegłości we wdrażaniu:

| Moduł | Temat | Zakres działań | Czas trwania |
|--------|-------|----------------|----------|
| **0. Wprowadzenie** | Przegląd warsztatów | Poznaj cele nauki, wymagania wstępne i strukturę warsztatów | 15 min |
| **1. Wybór** | Odkrywanie szablonów | Poznaj szablony AZD i wybierz odpowiedni szablon AI do swojego scenariusza | 20 min |
| **2. Walidacja** | Wdrażanie i weryfikacja | Wdróż szablon za pomocą `azd up` i sprawdź, czy infrastruktura działa | 30 min |
| **3. Analiza struktury** | Poznawanie struktury | Użyj GitHub Copilot, aby poznać architekturę szablonu, pliki Bicep i organizację kodu | 30 min |
| **4. Konfiguracja** | Szczegółowe omówienie azure.yaml | Opanuj `azure.yaml` konfigurację, haki cyklu życia i zmienne środowiskowe | 30 min |
| **5. Dostosowanie** | Dostosuj do swoich potrzeb | Włącz AI Search, śledzenie i ewaluację oraz dostosuj rozwiązanie do swojego scenariusza | 45 min |
| **6. Usuwanie** | Czyszczenie | Bezpiecznie wycofaj aprowizację zasobów za pomocą `azd down --purge` | 15 min |
| **7. Podsumowanie** | Następne kroki | Podsumuj osiągnięcia i kluczowe pojęcia, a następnie kontynuuj naukę | 15 min |

**Przebieg warsztatów:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Rozpoczęcie warsztatów
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Efekty nauki podczas warsztatów
Po ukończeniu warsztatów uczestnicy będą potrafili:
- **Wdrażać produkcyjne aplikacje AI**: Korzystać z AZD i usług Microsoft Foundry
- **Opanować architektury wieloagentowe**: Implementować skoordynowane rozwiązania z agentami AI
- **Stosować najlepsze praktyki zabezpieczeń**: Konfigurować uwierzytelnianie i kontrolę dostępu
- **Optymalizować rozwiązania pod kątem skali**: Projektować wydajne i ekonomiczne wdrożenia
- **Rozwiązywać problemy z wdrażaniem**: Samodzielnie rozwiązywać typowe problemy

#### 📖 Zasoby warsztatów
- **🎥 Interaktywny przewodnik**: [Materiały warsztatowe](workshop/README.md) - Środowisko nauki w przeglądarce
- **📋 Instrukcje poszczególnych modułów**:
  - [0. Wprowadzenie](workshop/docs/instructions/0-Introduction.md) - Przegląd warsztatów i cele
  - [1. Wybór](workshop/docs/instructions/1-Select-AI-Template.md) - Wyszukiwanie i wybieranie szablonów AI
  - [2. Walidacja](workshop/docs/instructions/2-Validate-AI-Template.md) - Wdrażanie i weryfikowanie szablonów
  - [3. Analiza struktury](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - Poznawanie architektury szablonu
  - [4. Konfiguracja](workshop/docs/instructions/4-Configure-AI-Template.md) - Opanowanie azure.yaml
  - [5. Dostosowanie](workshop/docs/instructions/5-Customize-AI-Template.md) - Dostosowywanie do swojego scenariusza
  - [6. Usuwanie](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Usuwanie zasobów
  - [7. Podsumowanie](workshop/docs/instructions/7-Wrap-up.md) - Przegląd i następne kroki
- **🛠️ Laboratorium warsztatów AI**: [Laboratorium warsztatów AI](docs/chapter-02-ai-development/ai-workshop-lab.md) - Ćwiczenia poświęcone AI
- **💡 Szybki start**: [Przewodnik konfiguracji warsztatów](workshop/README.md#browser-based-guide) - Konfiguracja środowiska

**Idealne dla**: Szkolenia firmowe, kursy uniwersyteckie, samodzielna nauka i intensywne kursy dla programistów.

---

## 📖 Szczegółowe omówienie: możliwości AZD

Oprócz podstaw AZD oferuje zaawansowane funkcje na potrzeby wdrożeń produkcyjnych:

- **Wdrażanie na podstawie szablonów** - Używaj gotowych szablonów dla typowych wzorców aplikacji
- **Infrastruktura jako kod** - Zarządzaj zasobami Azure przy użyciu Bicep lub Terraform  
- **Zintegrowane przepływy pracy** - Bezproblemowo aprowizuj, wdrażaj i monitoruj aplikacje
- **Przyjazne dla programistów** - Rozwiązanie zoptymalizowane pod kątem produktywności i wygody programistów

### **AZD i Microsoft Foundry: idealne połączenie do wdrażania AI**

**Dlaczego warto używać AZD w rozwiązaniach AI?** AZD odpowiada na najważniejsze wyzwania, przed którymi stają programiści AI:

- **Szablony gotowe do użycia z AI** - Wstępnie skonfigurowane szablony dla modeli Microsoft Foundry, Azure AI Services i obciążeń ML
- **Bezpieczne wdrażanie AI** - Wbudowane wzorce zabezpieczeń dla usług AI, kluczy API i punktów końcowych modeli  
- **Produkcyjne wzorce AI** - Najlepsze praktyki dotyczące skalowalnego i ekonomicznego wdrażania aplikacji AI
- **Kompleksowe przepływy pracy AI** - Od tworzenia modeli do wdrożenia produkcyjnego z odpowiednim monitorowaniem
- **Optymalizacja kosztów** - Inteligentna alokacja zasobów i strategie skalowania obciążeń AI
- **Integracja z Microsoft Foundry** - Bezproblemowe połączenie z katalogiem modeli i punktami końcowymi Microsoft Foundry

---

## 🎯 Biblioteka szablonów i przykładów

### Wyróżnione: szablony Microsoft Foundry
**Zacznij tutaj, jeśli wdrażasz aplikacje AI!**

> **Uwaga:** Te szablony prezentują różne wzorce AI. Niektóre pochodzą z zewnętrznego repozytorium Azure Samples, a inne są implementacjami lokalnymi.

| Szablon | Rozdział | Poziom trudności | Usługi | Typ |
|----------|---------|------------|----------|------|
| [**Rozpocznij pracę z czatem AI**](https://github.com/Azure-Samples/get-started-with-ai-chat) | Rozdział 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Zewnętrzny |
| [**Rozpocznij pracę z agentami AI**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Rozdział 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Zewnętrzny |
| [**Demo Azure Search + OpenAI**](https://github.com/Azure-Samples/azure-search-openai-demo) | Rozdział 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (domyślnie) + Storage | Zewnętrzny |
| [**Szybki start aplikacji czatu OpenAI**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Rozdział 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | Zewnętrzny |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Rozdział 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Zewnętrzny |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | Rozdział 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Zewnętrzny |
| [**Wieloagentowe rozwiązanie dla handlu detalicznego**](examples/retail-scenario.md) | Rozdział 5 | ⭐⭐⭐⭐ | Proponowana architektura i szkielet infrastruktury; wymagana implementacja aplikacji | **Lokalny projekt** |

### Wyróżnione: kompletne scenariusze nauki
**Szablony do nauki przypisane do rozdziałów; sprawdź stan każdego projektu źródłowego**

Repozytoria `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, oraz `contoso-chat` zostały **zarchiwizowane**
w chwili sprawdzania, 10 grudnia 2026 r. Linki poniżej mają charakter historyczny,
a nie są aktualnymi rekomendacjami wdrożeniowymi. Skorzystaj z
[lokalnych aplikacji](examples/README.md) lub aktywnego szablonu, którego wymagania wstępne
zostały przez Ciebie sprawdzone. Żaden zewnętrzny szablon nie jest tu certyfikowany jako gotowy do użycia w środowisku produkcyjnym.

| Szablon | Rozdział szkoleniowy | Poziom trudności | Najważniejsze zagadnienie |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Rozdział 2 | ⭐ | Podstawowe wzorce wdrażania AI |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | Rozdział 2 | ⭐⭐ | Implementacja RAG z Azure AI Search |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | Rozdział 2 | ⭐⭐ | Czat z agentem i testy ewaluacyjne dostosowane do przykładu |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | Rozdział 5 | ⭐⭐⭐ | Struktura agenta i wywoływanie funkcji |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | Rozdział 8 | ⭐⭐⭐ | Orkiestracja AI w przedsiębiorstwie |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | Rozdział 5 | ⭐⭐⭐⭐ | Architektura wielu agentów z agentami ds. klientów i zapasów |

### Typ przykładów do nauki

> **📌 Przykłady lokalne i zewnętrzne:**  
> **Przykłady lokalne** (w tym repozytorium) = Sprawdź plik README przykładu, aby poznać stan implementacji i wymagania wstępne
> **Przykłady zewnętrzne** (Przykłady platformy Azure) = Sklonuj repozytoria z podanych linków

#### Przykłady lokalne (Gotowe do użycia)
- [**Wielagentowe rozwiązanie dla handlu detalicznego**](examples/retail-scenario.md) - Plan architektury ze szkieletem infrastruktury ARM
  - Proponowane role agentów ds. klientów i zapasów
  - Monitorowanie, ewaluację i kod aplikacji należy zaimplementować i zweryfikować
  - Samo aprowizowanie zasobów nie tworzy działającej aplikacji detalicznej

#### Przykłady lokalne — aplikacje kontenerowe (Rozdziały 2–5)
**Kompleksowe przykłady wdrażania kontenerów w tym repozytorium:**
- [**Przykłady aplikacji kontenerowych**](examples/container-app/README.md) - Kompletny przewodnik po wdrożeniach konteneryzowanych
  - [Proste API Flask](../../examples/container-app/simple-flask-api) - Podstawowe REST API ze skalowaniem do zera
  - [Architektura mikrousług](../../examples/container-app/microservices) - Przykład edukacyjny z dwiema usługami; przygotowanie do produkcji wymaga dodatkowych prac
  - Wzorce wdrażania: szybki start, produkcja i poziom zaawansowany
  - Wskazówki dotyczące monitorowania, bezpieczeństwa i optymalizacji kosztów

#### Przykłady zewnętrzne — proste aplikacje (Rozdziały 1–2)
**Materiały referencyjne, które mogą być nieaktualne, oraz aktywny przykład kontenerowy (sprawdź stan przed użyciem):**
- [Prosta aplikacja internetowa — Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Podstawowe wzorce wdrażania
- [Witryna statyczna — React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Wdrażanie treści statycznych
- [Aplikacja Container Apps — Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - Wdrażanie REST API

#### Przykłady zewnętrzne — integracja z bazami danych (Rozdziały 3–4)  
- [Aplikacja bazodanowa — C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Wzorce łączności z bazą danych
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Bezserwerowy przepływ danych

#### Przykłady zewnętrzne — zaawansowane wzorce (Rozdziały 4–8)
- [Mikrousługi Java](https://github.com/Azure-Samples/java-microservices-aca-lab) - Architektury wielousługowe
- [Zadania Container Apps](https://github.com/Azure-Samples/container-apps-jobs) - Przetwarzanie w tle  
- [Przedsiębiorczy potok ML](https://github.com/Azure/mlops-v2) - Wzorce referencyjne MLOps; nie jest to gotowy do użycia szablon AZD

### Zewnętrzne kolekcje szablonów
- [**Oficjalna galeria szablonów AZD**](https://azure.github.io/awesome-azd/) - Wyselekcjonowana kolekcja oficjalnych szablonów i szablonów społeczności
- [**Szablony Azure Developer CLI**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Dokumentacja szablonów w Microsoft Learn
- [**Katalog przykładów**](examples/README.md) - Lokalne przykłady edukacyjne ze szczegółowymi objaśnieniami

---

## 📚 Materiały i źródła do nauki

### Szybkie materiały referencyjne
- [**Ściąga poleceń**](resources/cheat-sheet.md) - Niezbędne polecenia azd uporządkowane według rozdziałów
- [**Słowniczek**](resources/glossary.md) - Terminologia Azure i azd  
- [**FAQ**](resources/faq.md) - Często zadawane pytania uporządkowane według rozdziałów kursu
- [**Przewodnik do nauki**](resources/study-guide.md) - Kompleksowe ćwiczenia praktyczne

### Warsztaty praktyczne
- [**Laboratorium warsztatowe AI**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Przygotuj rozwiązania AI do wdrożenia za pomocą AZD (2–3 godziny)
- [**Warsztaty interaktywne**](workshop/README.md) - 8 modułów ćwiczeń z instrukcjami, z MkDocs i GitHub Codespaces
  - Obejmuje etapy: Wprowadzenie → Wybór → Weryfikacja → Analiza → Konfiguracja → Dostosowanie → Usuwanie → Podsumowanie

### Zewnętrzne materiały edukacyjne
- [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrum architektury Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Kalkulator cen platformy Azure](https://azure.microsoft.com/pricing/calculator/)
- [Stan platformy Azure](https://status.azure.com/)

### Umiejętności agentów AI w edytorze
- [**Umiejętności Microsoft Azure w skills.sh**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 otwartych umiejętności agentów dotyczących Azure AI, Foundry, wdrażania, diagnostyki, optymalizacji kosztów i nie tylko. Zainstaluj je w GitHub Copilot, Cursor, Claude Code lub dowolnym obsługiwanym agencie:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Skrócony przewodnik rozwiązywania problemów

**Typowe problemy początkujących i natychmiastowe rozwiązania:**

<details>
<summary><strong>❌ „azd: nie znaleziono polecenia”</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ „Nie znaleziono subskrypcji” lub „Nie ustawiono subskrypcji”</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ „InsufficientQuota” lub „Przekroczono limit przydziału”</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ „azd up” kończy się niepowodzeniem w trakcie działania</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ „Uwierzytelnianie nie powiodło się” lub „Token wygasł”</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ „Zasób już istnieje” lub konflikt nazw</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ Wdrażanie szablonu trwa zbyt długo</strong></summary>

**Typowe czasy oczekiwania:**
- Prosta aplikacja internetowa: 5–10 minut
- Aplikacja z bazą danych: 10–15 minut
- Aplikacje AI: 15–25 minut (Aprowizowanie OpenAI trwa długo)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Odmowa dostępu” lub „Zabronione”</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Nie można znaleźć adresu URL wdrożonej aplikacji</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Pełne materiały dotyczące rozwiązywania problemów

- **Przewodnik po typowych problemach:** [Szczegółowe rozwiązania](docs/chapter-07-troubleshooting/common-issues.md)
- **Problemy specyficzne dla AI:** [Rozwiązywanie problemów z AI](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Przewodnik debugowania:** [Debugowanie krok po kroku](docs/chapter-07-troubleshooting/debugging.md)
- **Uzyskaj pomoc:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 Ukończenie kursu i certyfikacja

### Śledzenie postępów
Śledź postępy w nauce w kolejnych rozdziałach:

- [ ] **Rozdział 1**: Podstawy i szybki start ✅
- [ ] **Rozdział 2**: Rozwój zorientowany na AI ✅  
- [ ] **Rozdział 3**: Konfiguracja i uwierzytelnianie ✅
- [ ] **Rozdział 4**: Infrastruktura jako kod i wdrażanie ✅
- [ ] **Rozdział 5**: Rozwiązania AI oparte na wielu agentach ✅
- [ ] **Rozdział 6**: Weryfikacja i planowanie przed wdrożeniem ✅
- [ ] **Rozdział 7**: Rozwiązywanie problemów i debugowanie ✅
- [ ] **Rozdział 8**: Wzorce produkcyjne i korporacyjne ✅

### Weryfikacja wiedzy
Po ukończeniu każdego rozdziału sprawdź swoją wiedzę, wykonując następujące czynności:
1. **Ćwiczenie praktyczne**: Wykonaj praktyczne wdrożenie opisane w rozdziale
2. **Sprawdzenie wiedzy**: Przejrzyj sekcję FAQ dla danego rozdziału
3. **Dyskusja społeczności**: Podziel się swoimi doświadczeniami na Azure Discord
4. **Następny rozdział**: Przejdź do kolejnego poziomu trudności

### Korzyści z ukończenia kursu
Po ukończeniu wszystkich rozdziałów będziesz mieć:
- **Doświadczenie produkcyjne**: Wdrożone rzeczywiste aplikacje AI na platformie Azure
- **Umiejętności zawodowe**: Możliwość wdrażania rozwiązań gotowych dla przedsiębiorstw  
- **Uznanie społeczności**: Aktywne członkostwo w społeczności deweloperów Azure
- **Rozwój kariery**: Poszukiwane kompetencje w zakresie AZD i wdrażania AI

---

## 🤝 Społeczność i pomoc

### Uzyskaj pomoc i wsparcie
- **Problemy techniczne**: [Zgłaszaj błędy i proś o dodanie funkcji](https://github.com/microsoft/azd-for-beginners/issues)
- **Pytania dotyczące nauki**: [Społeczność Microsoft Azure Discord](https://discord.gg/microsoft-azure) oraz [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Pomoc dotycząca AI**: Dołącz do [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentacja**: [Oficjalna dokumentacja Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Wnioski społeczności z Microsoft Foundry Discord

**Tematy omawiane przez społeczność:**
- Wdrażanie wielu usług, zarządzanie poświadczeniami i gotowość do produkcji
- Szablony specyficzne dla AI, przewodniki rozwiązywania problemów i najlepsze praktyki

**Dołącz do naszej społeczności, aby:**
- Dzielić się doświadczeniami z AZD i AI oraz uzyskać pomoc
- Uzyskać wcześniejszy dostęp do nowych szablonów AI
- Współtworzyć najlepsze praktyki wdrażania AI
- Wpływać na przyszły rozwój funkcji AI i AZD

### Współtworzenie kursu
Zachęcamy do współtworzenia! Zapoznaj się z naszym [Przewodnikiem dla współtwórców](CONTRIBUTING.md) aby dowiedzieć się więcej na temat:
- **Ulepszeń treści**: Ulepszania istniejących rozdziałów i przykładów
- **Nowych przykładów**: Dodawania rzeczywistych scenariuszy i szablonów  
- **Tłumaczeń**: Pomocy w utrzymaniu obsługi wielu języków
- **Zgłaszania błędów**: Poprawiania dokładności i przejrzystości
- **Standardów społeczności**: Przestrzegania naszych zasad inkluzywnej społeczności

---

## 📄 Informacje o kursie

### Licencja
Ten projekt jest udostępniany na licencji MIT — szczegóły znajdziesz w pliku [LICENSE](../../LICENSE) .

### Powiązane materiały edukacyjne Microsoft

Nasz zespół tworzy również inne kompleksowe kursy edukacyjne:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j dla początkujących](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js dla początkujących](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain dla początkujących](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenci
[![AZD dla początkujących](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI dla początkujących](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP dla początkujących](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenci AI dla początkujących](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria o generatywnej AI
[![Generatywna AI dla początkujących](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Podstawowe zagadnienia
[![Uczenie maszynowe dla początkujących](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Nauka o danych dla początkujących](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI dla początkujących](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cyberbezpieczeństwo dla początkujących](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Tworzenie stron internetowych dla początkujących](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT dla początkujących](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Tworzenie XR dla początkujących](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria o Copilot
[![Copilot do programowania w parach z AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot dla C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Przygoda z Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Nawigacja po kursie

**🚀 Gotowi na rozpoczęcie nauki?**

**Początkujący**: Zacznij od [Rozdział 1: Podstawy i szybki start](#-chapter-1-foundation--quick-start)  
**Programiści AI**: Przejdź do [Rozdział 2: Programowanie z podejściem AI-first](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Doświadczeni programiści**: Rozpocznij od [Rozdział 3: Konfiguracja i uwierzytelnianie](#️-chapter-3-configuration--authentication)

**Następne kroki**: [Rozpocznij rozdział 1 — podstawy AZD](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->