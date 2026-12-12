# Twój pierwszy projekt — samouczek praktyczny

**Nawigacja po rozdziałach:**
- **📚 Strona główna kursu**: [AZD dla początkujących](../../README.md)
- **📖 Bieżący rozdział**: Rozdział 1 — Podstawy i szybki start
- **⬅️ Poprzedni**: [Instalacja i konfiguracja](installation.md)
- **➡️ Następny**: [Użyj własnej aplikacji](bring-your-own-app.md)
- **🚀 Następny rozdział**: [Rozdział 2: Programowanie z priorytetem AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Wprowadzenie

Witamy w Twoim pierwszym projekcie Azure Developer CLI! Wdrożysz aplikację do zarządzania zadaniami z interfejsem React, interfejsem API Node.js i usługą Azure Cosmos DB. Szablon zachowuje historyczną nazwę `todo-nodejs-mongo`; obecna infrastruktura korzysta z usługi Cosmos DB for NoSQL, dlatego sprawdź pobrany plik README i `infra/` zamiast wnioskować o używanym API bazy danych na podstawie nazwy.

> Sprawdzono pod kątem zgodności z `azd 1.37.2` i publicznym szablonem w listopadzie 2026 r. Przykłady poniżej używają Bash; wyodrębnianie danych JSON wymaga również `jq`. Wdrożenia na platformie Azure wiążą się z opłatami i nie były wykonywane podczas tej weryfikacji.

> **Informacja o zarchiwizowanym szablonie (2026-12-10):** Zewnętrzne `todo-*` repozytoria
> używane w tym historycznym przewodniku są teraz zarchiwizowane. Zgodność ich zależności z/środowiskiem uruchomieniowym
> nie jest weryfikowana przez bieżące testy przykładowe tego kursu. Aby wykonać
> utrzymywane wdrożenie wprowadzające, skorzystaj z przewodnika
> [dotyczącego lokalnego interfejsu API Flask](../../examples/container-app/simple-flask-api/README.md).
> Nie traktuj poniższych poleceń starszego szablonu jako obecnie zalecanej ścieżki.

## Cele nauki

Po ukończeniu tego samouczka będziesz potrafić:
- Opanować inicjowanie projektu azd za pomocą szablonów
- Rozumieć strukturę projektu Azure Developer CLI i pliki konfiguracyjne
- Wykonać pełne wdrożenie aplikacji na platformie Azure wraz z udostępnieniem infrastruktury
- Wprowadzać aktualizacje aplikacji i ponownie ją wdrażać
- Zarządzać wieloma środowiskami programistycznymi i testowymi
- Stosować praktyki usuwania zasobów i zarządzania kosztami

## Efekty nauki

Po ukończeniu będziesz potrafić:
- Samodzielnie inicjować i konfigurować projekty azd na podstawie szablonów
- Sprawnie poruszać się po strukturach projektów azd i je modyfikować
- Wdrażać kompletne aplikacje na platformie Azure za pomocą pojedynczych poleceń
- Rozwiązywać typowe problemy z wdrażaniem i uwierzytelnianiem
- Zarządzać wieloma środowiskami Azure na różnych etapach wdrożenia
- Wdrażać ciągłe wdrażanie aktualizacji aplikacji

## Pierwsze kroki

### Lista wymagań wstępnych
- ✅ Zainstalowany interfejs wiersza poleceń Azure Developer CLI ([Przewodnik instalacji](installation.md))
- ✅ Uwierzytelniono AZD za pomocą `azd auth login`
- ✅ Git zainstalowany w systemie
- ✅ Node.js 22 LTS (lub obsługiwana wersja wymagana przez pobrany szablon)
- ✅ Visual Studio Code (zalecane)

Zanim przejdziesz dalej, uruchom narzędzie weryfikujące konfigurację z katalogu głównego repozytorium:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Sprawdź konfigurację
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Sprawdź opcjonalne uwierzytelnianie interfejsu wiersza poleceń Azure

```bash
az account show
```

### Sprawdź wersję Node.js
```bash
node --version
```

## Krok 1: Wybierz i zainicjuj szablon

Zacznijmy od popularnego szablonu aplikacji do zarządzania zadaniami, który zawiera interfejs React i zaplecze API Node.js.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Co się właśnie wydarzyło?
- Pobrano kod szablonu do katalogu lokalnego
- Utworzono plik `azure.yaml` z definicjami usług
- Skonfigurowano kod infrastruktury w katalogu `infra/` directory
- Utworzono konfigurację środowiska

## Krok 2: Poznaj strukturę projektu

Sprawdźmy, co utworzyło dla nas azd:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Powinny być widoczne:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Ważne pliki, które warto poznać

**azure.yaml** — serce projektu azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** — definicja infrastruktury:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Krok 3: Dostosuj projekt (Opcjonalnie)

Przed wdrożeniem możesz dostosować aplikację:

### Zmodyfikuj interfejs użytkownika
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Wprowadź prostą zmianę:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Skonfiguruj zmienne środowiskowe
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Te dwie własne wartości demonstrują wyłącznie lokalne przechowywanie. Standardowy szablon nie korzysta z `WEBSITE_TITLE` ani z `API_VERSION`, więc nie wpływają one na aplikację. Powyższa jawna zmiana kodu źródłowego zmienia wyświetlany tytuł.

## Krok 4: Wdróż na platformie Azure

Teraz najciekawsza część — wdrożenie wszystkiego na platformie Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Co dzieje się podczas wdrażania?

Proces udostępnia infrastrukturę, pakuje/i wdraża kod. Dokładną kolejność można dostosować za pomocą `workflows.up` w `azure.yaml`; ten szablon określa najpierw udostępnienie zasobów, a następnie wdrożenie. Nie zakładaj, że wszystkie szablony zawsze stosują tę samą kolejność etapów.

### Oczekiwany wynik
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Krok 5: Przetestuj aplikację

### Otwórz aplikację
Kliknij adres URL widoczny w danych wyjściowych wdrożenia albo pobierz go w dowolnym momencie:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Przetestuj aplikację do zarządzania zadaniami
1. **Dodaj zadanie** — kliknij „Add Todo” i wpisz zadanie
2. **Oznacz jako ukończone** — zaznacz ukończone elementy
3. **Usuń elementy** — usuń zadania, których już nie potrzebujesz

### Monitoruj aplikację
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Sprawdź wdrożenie

Zanim przejdziesz dalej, wykonaj tę krótką listę kontrolną, aby potwierdzić, że wszystko faktycznie działa — nie zakładaj, że „wdrożenie zakończone powodzeniem” oznacza „aplikacja działa”:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Wdrożenie jest zweryfikowane, gdy:**
- ✅ `azd show` wyświetla osiągalny adres URL punktu końcowego
- ✅ Adres URL otwiera się w przeglądarce bez błędów
- ✅ Główne funkcje działają (dodawanie/oznaczanie jako ukończone/usuwanie zadań)
- ✅ `azd monitor --logs` pokazuje przychodzące żądania bez nieoczekiwanych błędów

Jeśli którykolwiek punkt nie działa, przejdź do [Rozdziału 7: Rozwiązywanie problemów](../chapter-07-troubleshooting/README.md).

## Krok 6: Wprowadź zmiany i wdróż ponownie

Wprowadźmy zmianę i sprawdźmy, jak łatwo ją zaktualizować:

### Zmodyfikuj interfejs API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Dodaj własny nagłówek odpowiedzi:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Wdróż tylko zmiany w kodzie
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Krok 7: Zarządzaj wieloma środowiskami

Utwórz środowisko testowe, aby sprawdzać zmiany przed wdrożeniem produkcyjnym:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Porównanie środowisk
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Krok 8: Usuń zasoby

Po zakończeniu eksperymentów usuń zasoby, aby uniknąć dalszych opłat:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Klasyczna aplikacja a aplikacja oparta na AI: ten sam proces

Właśnie wdrożono tradycyjną aplikację internetową. A co, jeśli zamiast tego chcesz wdrożyć aplikację opartą na AI — na przykład czat korzystający z modeli Microsoft Foundry Models?

Dobra wiadomość: **proces jest identyczny.**

| Krok | Klasyczna aplikacja do zadań | Aplikacja czatu AI |
|------|-----------------|-------------|
| Inicjowanie (pusty katalog) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Uwierzytelnianie | `azd auth login` | `azd auth login` |
| Wdrażanie | `azd up` | `azd up` |
| Monitorowanie | `azd monitor` | `azd monitor` |
| Czyszczenie | `azd down --force --purge` | `azd down --force --purge` |

Polecenia cyklu życia są takie same, ale wymagania wstępne się różnią. Szablon AI może wymagać dostępu do modeli, limitu regionalnego, pozyskiwania danych i dodatkowej konfiguracji. Przed wdrożeniem przeczytaj plik README; `azd up` nie może zapewnić brakujących uprawnień ani limitu.

To podstawowa zasada azd: **jeden proces, dowolne obciążenie.** Umiejętności przećwiczone w tym samouczku — inicjowanie, wdrażanie, monitorowanie, ponowne wdrażanie i czyszczenie — mają zastosowanie również do aplikacji i agentów AI.

---

## Czego się nauczysz

Gratulacje! Udało Ci się:
- ✅ Zainicjować projekt azd na podstawie szablonu
- ✅ Poznać strukturę projektu i najważniejsze pliki
- ✅ Wdrożyć kompletną aplikację na platformie Azure
- ✅ Zmienić kod i ponownie wdrożyć aplikację
- ✅ Zarządzać wieloma środowiskami
- ✅ Usunąć zasoby

## 🎯 Ćwiczenia sprawdzające umiejętności

### Ćwiczenie 1: Wdróż inny szablon (15 minut)
**Cel**: Wykazać się znajomością azd init i procesu wdrażania

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Kryteria powodzenia:**
- [ ] Aplikacja wdraża się bez błędów
- [ ] Można otworzyć adres URL aplikacji w przeglądarce
- [ ] Aplikacja działa prawidłowo (dodawanie/usuwanie zadań)
- [ ] Wszystkie zasoby zostały pomyślnie usunięte

### Ćwiczenie 2: Dostosuj konfigurację (20 minut)
**Cel**: Przećwiczyć lokalne przechowywanie wartości środowiska, nie myląc ich z konfiguracją środowiska uruchomieniowego

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Kryteria powodzenia:**
- [ ] Utworzono własne środowisko
- [ ] Ustawiono zmienne środowiskowe i można je odczytać
- [ ] `azd env get-value APP_TITLE` wyświetla `My Custom Todo App`
- [ ] Można wyjaśnić, dlaczego te wartości nie zmieniają standardowej aplikacji, jeśli kod/ani infrastruktura z nich nie korzystają

### Ćwiczenie 3: Praca z wieloma środowiskami (25 minut)
**Cel**: Opanować zarządzanie środowiskami i strategie wdrażania

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Kryteria powodzenia:**
- [ ] Utworzono dwa środowiska z różnymi konfiguracjami
- [ ] Oba środowiska wdrożono pomyślnie
- [ ] Można przełączać się między środowiskami za pomocą `azd env select`
- [ ] Zmienne środowiskowe różnią się między środowiskami
- [ ] Pomyślnie usunięto oba środowiska

## 📊 Twój postęp

**Poświęcony czas**: ~60–90 minut  
**Zdobyte umiejętności**:
- ✅ Inicjowanie projektów na podstawie szablonów
- ✅ Udostępnianie zasobów Azure
- ✅ Procesy wdrażania aplikacji
- ✅ Zarządzanie środowiskami
- ✅ Zarządzanie konfiguracją
- ✅ Usuwanie zasobów i zarządzanie kosztami

**Kolejny poziom**: Możesz przejść do [Przewodnika konfiguracji](../chapter-03-configuration/configuration.md) i poznać zaawansowane wzorce konfiguracji!

## Rozwiązywanie typowych problemów

### Błędy uwierzytelniania
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Niepowodzenia wdrażania
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Konflikty nazw zasobów
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Porty/Problemy z siecią
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Następne kroki

Po ukończeniu pierwszego projektu poznaj te zaawansowane zagadnienia:

### 1. Dostosuj infrastrukturę
- [Infrastruktura jako kod](../chapter-04-infrastructure/provisioning.md)
- [Dodaj infrastrukturę bazy danych](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Skonfiguruj CI/CD
- [Przewodnik wdrażania](../chapter-04-infrastructure/deployment-guide.md) — kompletne procesy CI/CD
- [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) — konfiguracja potoku

### 3. Najlepsze praktyki produkcyjne
- [Przewodnik wdrażania](../chapter-04-infrastructure/deployment-guide.md) — bezpieczeństwo, wydajność i monitorowanie

### 4. Poznaj więcej szablonów
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Dodatkowe zasoby

### Materiały edukacyjne
- [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Centrum architektury Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Platforma Microsoft Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Społeczność i pomoc techniczna
- [Azure Developer CLI w serwisie GitHub](https://github.com/Azure/azure-dev)
- [Społeczność Azure Developer](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow — azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Szablony i przykłady
- [Oficjalna galeria szablonów](https://azure.github.io/awesome-azd/)
- [Szablony dodane przez społeczność](https://github.com/Azure/awesome-azd)
- [Źródło szablonu Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Gratulacje z okazji ukończenia pierwszego projektu azd!** Możesz teraz śmiało tworzyć i wdrażać niesamowite aplikacje na platformie Azure.

---

**Nawigacja po rozdziałach:**
- **📚 Strona główna kursu**: [AZD dla początkujących](../../README.md)
- **📖 Bieżący rozdział**: Rozdział 1 — Podstawy i szybki start
- **⬅️ Poprzedni**: [Instalacja i konfiguracja](installation.md)
- **➡️ Następny**: [Użyj własnej aplikacji](bring-your-own-app.md)
- **🚀 Następny rozdział**: [Rozdział 2: Programowanie z priorytetem AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->