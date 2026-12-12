# Rozdział 6: Planowanie i walidacja przed wdrożeniem

**📚 Kurs**: [AZD dla początkujących](../../README.md) | **⏱️ Czas trwania**: 2–4 godziny czytania; dodatkowy czas na dostosowane laboratoria | **⭐ Poziom trudności**: Średnio zaawansowany–zaawansowany

---

## Przegląd

W tym rozdziale omówiono najważniejsze czynności związane z planowaniem i walidacją, które należy wykonać przed wdrożeniem aplikacji. Dowiedz się, jak uniknąć kosztownych błędów dzięki właściwemu planowaniu pojemności, wyborowi jednostek SKU i kontrolom przed wdrożeniem.

> **Zakres przeglądu:** Wskazówki dotyczące poleceń w rozdziale zweryfikowano na podstawie `azd 1.37.2`
> w listopadzie. Osobna [walidacja przykładu z grudnia](../../examples/VALIDATION.md)
> korzysta z `azd 1.40.2` i pokazuje, że podglądy oraz limity przydziałów nie są rezerwacjami pojemności
> Dłuższe fragmenty lekcji nie są kompletnymi projektami wdrożeniowymi.

## Cele nauczania

Po ukończeniu tego rozdziału będziesz umieć:
- przeprowadzać kontrole przed wdrożeniem
- planować pojemność i szacować wymagania dotyczące zasobów
- wybierać odpowiednie jednostki SKU w celu optymalizacji kosztów
- konfigurować usługę Application Insights do monitorowania
- rozumieć wzorce koordynacji wielu agentów i wymagania dotyczące ich wdrażania

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Kontrole przed wdrożeniem](preflight-checks.md) | Weryfikacja konfiguracji przed wdrożeniem | 15 min |
| 2 | [Planowanie pojemności](capacity-planning.md) | Szacowanie wymagań dotyczących zasobów | 20 min |
| 3 | [Wybór jednostek SKU](sku-selection.md) | Wybór odpowiednich poziomów cenowych | 15 min |
| 4 | [Application Insights](application-insights.md) | Konfiguracja monitorowania | 20 min |
| 5 | [Wzorce koordynacji](coordination-patterns.md) | Zaawansowane projektowanie orkiestracji wielu agentów | 60–75 min |

---

## 🚀 Szybki start

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ Lista kontrolna przed wdrożeniem

### Przed `azd provision`

- [ ] Zweryfikowano limit przydziału dla regionu
- [ ] Wybrano odpowiednie jednostki SKU
- [ ] Sprawdzono szacunkowy koszt
- [ ] Zastosowano spójną konwencję nazewnictwa
- [ ] Bezpieczeństwo/skonfigurowano RBAC

### Przed `azd deploy`

- [ ] Ustawiono zmienne środowiskowe
- [ ] Umieszczono wpisy tajne w Key Vault
- [ ] Zweryfikowano parametry połączenia
- [ ] Skonfigurowano kontrole kondycji

---

## 💰 Przewodnik po wyborze jednostek SKU

| Obciążenie | Programowanie | Produkcja |
|----------|-------------|------------|
| Container Apps | Zużycie | Zużycie lub dedykowany profil obciążenia, zależnie od zmierzonego obciążenia |
| App Service | B1/B2 | P1v3+ |
| Modele Azure OpenAI | Obsługiwany typ wdrożenia w modelu płatności za użycie | Płatność za użycie lub aprowizowana przepustowość; model/zależny od regionu |
| AI Search | Bezpłatny/Basic w ramach limitów | Poziom Basic lub Standard dobrany do indeksu, replik i obciążenia zapytaniami |

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Poprzedni** | [Rozdział 5: Wielu agentów](../chapter-05-multi-agent/README.md) |
| **Następny** | [Rozdział 7: Rozwiązywanie problemów](../chapter-07-troubleshooting/README.md) |

---

## 📖 Powiązane materiały

- [Przewodnik konfiguracji](../chapter-03-configuration/configuration.md)
- [Przewodnik wdrażania](../chapter-04-infrastructure/deployment-guide.md)
- [Typowe problemy](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->