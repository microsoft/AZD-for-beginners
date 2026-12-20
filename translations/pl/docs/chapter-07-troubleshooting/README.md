# Rozdział 7: Rozwiązywanie problemów i debugowanie

**📚 Kurs**: [AZD dla początkujących](../../README.md) | **⏱️ Czas trwania**: 1–1,5 godziny | **⭐ Poziom trudności**: Średnio zaawansowany

---

## Przegląd

W tym rozdziale dowiesz się, jak diagnozować i rozwiązywać typowe problemy podczas pracy z Azure Developer CLI. Omówimy zarówno błędy wdrażania, jak i problemy specyficzne dla AI.

> **Zakres weryfikacji:** Wskazówki dotyczące poleceń w rozdziale zweryfikowano na podstawie `azd 1.37.2`
> w listopadzie. Oddzielna [walidacja grudniowych przykładów](../../examples/VALIDATION.md)
> wykorzystuje `azd 1.40.2` i dokumentuje rzeczywiste awarie usług oraz ich ograniczenia.
> Zastąp przykładowe nazwy i identyfikatory zasobów; nigdy nie publikuj nieoczyszczonych, prywatnych danych diagnostycznych.

## Cele nauki

Po ukończeniu tego rozdziału będziesz umieć:
- Diagnozować typowe błędy wdrażania AZD
- Rozwiązywać problemy z uwierzytelnianiem i uprawnieniami
- Rozwiązywać problemy z łącznością usług AI
- Korzystać z witryny Azure Portal i interfejsu wiersza poleceń w celu rozwiązywania problemów

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Typowe problemy](common-issues.md) | Często napotykane problemy | 30 min |
| 2 | [Przewodnik debugowania](debugging.md) | Strategie debugowania krok po kroku | 45 min |
| 3 | [Rozwiązywanie problemów z AI](ai-troubleshooting.md) | Problemy specyficzne dla AI | 30 min |

---

## 🚨 Szybkie poprawki

### Problemy z uwierzytelnianiem
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Błędy aprowizacji
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Konflikty zasobów
Najpierw sprawdź istniejący zasób i błędy wdrażania. Nie usuwaj współdzielonego ani produkcyjnego środowiska, aby rozwiązać konflikt nazw. W przypadku **nowego, tymczasowego środowiska**, użyj unikatowej nazwy:

```bash
azd env new different-name
azd up
```

### Przekroczono limit przydziału
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Zmiana `AZURE_LOCATION` nie przenosi istniejących zasobów i może powodować konflikty lokalizacji podczas ponownego wdrażania.

---

## 📋 Informacje o kodach błędów

| Błąd | Przyczyna | Rozwiązanie |
|-------|-------|----------|
| `AuthenticationError` | Nie zalogowano | `azd auth login` |
| `ResourceNotFound` | Brak zasobu | Sprawdź nazwy zasobów |
| `QuotaExceeded` | Limity subskrypcji | Złóż wniosek o zwiększenie limitu |
| `InvalidTemplate` | Błąd składni Bicep | `az bicep build` |
| `Conflict` | Zasób już istnieje | Użyj nowej nazwy lub usuń zasób |
| `Forbidden` | Niewystarczające uprawnienia | Sprawdź role RBAC |

---

## 🔄 Resetowanie i odzyskiwanie

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Twardy reset usuwa dane i może zmienić punkty końcowe. Najpierw utwórz kopię zapasową i uważnie przeczytaj interaktywne komunikaty dotyczące usuwania. `--force --purge` jest odpowiednie wyłącznie w przypadku środowisk tymczasowych, gdy zamierzasz nieodwracalnie usunąć dane.

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Poprzedni** | [Rozdział 6: Przygotowanie do wdrożenia](../chapter-06-pre-deployment/README.md) |
| **Następny** | [Rozdział 8: Środowisko produkcyjne](../chapter-08-production/README.md) |

---

## 📖 Powiązane materiały

- [Kontrole przed wdrożeniem](../chapter-06-pre-deployment/preflight-checks.md)
- [Przewodnik konfiguracji](../chapter-03-configuration/configuration.md)
- [Zgłoszenia AZD w serwisie GitHub](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->