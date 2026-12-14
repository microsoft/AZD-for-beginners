# Rozdział 8: Wzorce produkcyjne i dla przedsiębiorstw

**📚 Kurs**: [AZD dla początkujących](../../README.md) | **⏱️ Czas trwania**: 2–3 godziny | **⭐ Poziom trudności**: Zaawansowany

---

## Przegląd

W tym rozdziale omówiono wzorce wdrażania gotowe dla przedsiębiorstw, wzmacnianie zabezpieczeń, monitorowanie oraz optymalizację kosztów produkcyjnych obciążeń AI.

To materiał referencyjny dotyczący architektury, a nie kompletny szablon produkcyjny gotowy do wdrożenia. W przykładach pominięto szczegóły integracji, które należy uzupełnić i przetestować we własnej aplikacji; zapoznanie się z listą kontrolną nie potwierdza gotowości do wdrożenia produkcyjnego.

> **Aktualizacja dotycząca ogólnej dostępności Foundry (2026-11-09):** Użyj `azd >= 1.37.0` oraz ogólnie dostępnego `microsoft.foundry` pakietu 1.0 dla przepływu pracy Foundry; ewaluacje są instalowane osobno. Zobacz [zakres wydania i informacje o migracji](production-ai-practices.md#recent-release-changes-and-fixes) oraz [przykład uwierzytelnionego potoku](production-ai-practices.md#cicd-pipeline-configuration). To przegląd dokumentacji, a nie weryfikacja wdrożenia na żywo ani ogólne potwierdzenie ogólnej dostępności opcjonalnych funkcji w wersji zapoznawczej.

> **Przykładowe dowody (2026-12-10):** Zobacz [zapis walidacji azd 1.40.2](../../examples/VALIDATION.md)
> zawierający konkretne kontrole działającej aplikacji i pozostałe luki. Kontrole te nie
> potwierdzają gotowości produkcyjnej, odporności ani wdrożenia opisanych tu wzorców.

## Cele edukacyjne

Po ukończeniu tego rozdziału będziesz umieć:
- Wdrażać odporne aplikacje w wielu regionach
- Wdrażać wzorce zabezpieczeń dla przedsiębiorstw
- Konfigurować kompleksowe monitorowanie
- Optymalizować koszty przy dużej skali
- Konfigurować CI/i potoki CD z AZD

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Praktyki produkcyjne AI](production-ai-practices.md) | Wzorce wdrażania dla przedsiębiorstw | 90 min |

---

## 🚀 Produkcyjna lista kontrolna

- [ ] Wdrożenie w wielu regionach w celu zwiększenia odporności
- [ ] Uwierzytelnianie za pomocą tożsamości zarządzanej (bez kluczy)
- [ ] Application Insights do monitorowania
- [ ] Skonfigurowane budżety kosztów i alerty
- [ ] Włączone skanowanie zabezpieczeń
- [ ] Integracja potoku CI/CD
- [ ] Plan odzyskiwania po awarii

---

## 🏗️ Wzorce architektury

### Wzorzec 1: AI w mikrousługach

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Wzorzec 2: AI sterowana zdarzeniami

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Najlepsze praktyki dotyczące zabezpieczeń

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 Optymalizacja kosztów

| Strategia | Główne ograniczenie |
|----------|---------|
| Skalowanie do zera (Container Apps) | Wymaga odpowiedniego wyzwalacza; pozostałe usługi nadal generują koszty |
| Używaj warstw rozliczanych za użycie w środowisku deweloperskim | Porównaj ceny wybranych usług z charakterystyką obciążenia |
| Skalowanie według harmonogramu | Skalowanie za pomocą obsługiwanej infrastruktury/automatyzacja |
| Rezerwacje/zarezerwowana pojemność | Tylko jeśli jest obsługiwana; zobowiązania mogą zwiększyć koszty bezczynności |

Użyj [kompletnego wzorca zasobu budżetu](production-ai-practices.md#2-cost-monitoring-and-budgets) z prawidłową datą rozpoczęcia, zakresem rozliczeń, odbiorcami i uprawnieniami. Budżet wysyła alerty; nie ogranicza wydatków. Oszczędności zależą od zmierzonego wykorzystania i nie są gwarantowane ani wyrażone gwarantowanymi wartościami procentowymi.

---

## 📊 Konfiguracja monitorowania

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Poprzedni** | [Rozdział 7: Rozwiązywanie problemów](../chapter-07-troubleshooting/README.md) |
| **Kurs ukończony** | [Strona główna kursu](../../README.md) |

---

## 📖 Powiązane materiały

- [Przewodnik po agentach AI](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Rozwiązania wieloagentowe](../chapter-05-multi-agent/README.md)
- [Przykład mikrousług](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->