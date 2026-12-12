# Rozdział 3: Konfiguracja i uwierzytelnianie

**📚 Kurs**: [AZD dla początkujących](../../README.md) | **⏱️ Czas trwania**: 90–150 minut, wliczając ćwiczenia integracyjne | **⭐ Poziom trudności**: Średniozaawansowany

---

## Przegląd

Ten rozdział omawia konfigurację środowiska, wzorce uwierzytelniania i najlepsze praktyki w zakresie bezpieczeństwa podczas wdrażania za pomocą Azure Developer CLI.

> **Zakres przeglądu:** Polecenia z rozdziału zostały zweryfikowane pod kątem `azd 1.37.2` w listopadzie.
> Osobna [grudniowa walidacja przykładowa](../../examples/VALIDATION.md) wykorzystuje
> `azd 1.40.2` i obejmuje wybrane kontrole na żywo w Azure, a nie każdy fragment lekcji.

## Cele nauczania

Po ukończeniu tego rozdziału będziesz potrafić:
- Opanować hierarchię konfiguracji AZD
- Zarządzać wieloma środowiskami (dev, staging, prod)
- Wdrażać bezpieczne uwierzytelnianie za pomocą tożsamości zarządzanych
- Konfigurować ustawienia specyficzne dla środowiska

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Przewodnik po konfiguracji](configuration.md) | Konfiguracja i zarządzanie środowiskiem | 30 min |
| 2 | [Uwierzytelnianie i bezpieczeństwo](authsecurity.md) | Wzorce tożsamości zarządzanej i RBAC | 30 min |

---

## 🚀 Szybki start

Uruchom polecenie z katalogu głównego **już zainicjowanej aplikacji azd**, a nie repozytorium kursu. Jeśli te nazwy środowisk już istnieją, użyj innych.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` ma charakter poglądowy: wpływa na infrastrukturę tylko wtedy, gdy szablon jawnie z niego korzysta. Zwykłe `azd env set` wartości są zapisywane lokalnie w postaci zwykłego tekstu; nie jest to bezpieczne miejsce do przechowywania wpisów tajnych.

---

## 🔧 Hierarchia konfiguracji

Rozróżniaj trzy różne obszary konfiguracji: preferencje globalne (`azd config`), strukturę projektu (`azure.yaml`), a także wartości przypisane do poszczególnych środowisk (`azd env`). Flagi nadpisują tylko te ustawienia, które faktycznie obsługują; nie istnieje uniwersalne nakładanie dowolnych zmiennych środowiskowych na `azure.yaml` ani Bicep.

---

## 🔐 Najlepsze praktyki w zakresie bezpieczeństwa

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Poprzedni** | [Rozdział 2: Tworzenie aplikacji z użyciem AI](../chapter-02-ai-development/README.md) |
| **Następny** | [Rozdział 4: Infrastruktura](../chapter-04-infrastructure/README.md) |

---

## 📖 Powiązane materiały

- [Kontrole przed wdrożeniem](../chapter-06-pre-deployment/README.md)
- [Rozwiązywanie problemów](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->