# Rozdział 4: Infrastruktura jako kod i wdrażanie

**📚 Kurs**: [AZD dla początkujących](../../README.md) | **⏱️ Czas trwania**: 2–3 godziny czytania; na ćwiczenia z wdrażania zarezerwuj dodatkowy czas | **⭐ Poziom trudności**: Średniozaawansowany

---

## Przegląd

Ten rozdział omawia wzorce infrastruktury jako kod (IaC) z użyciem szablonów Bicep, udostępniania zasobów i strategii wdrażania za pomocą Azure Developer CLI.

> **Zakres weryfikacji:** Polecenia z rozdziału zweryfikowano z `azd 1.37.2` w listopadzie.
> Oddzielna [grudniowa walidacja przykładów](../../examples/VALIDATION.md) wykorzystuje
> `azd 1.40.2` i obejmuje wybrane kontrole w działającym środowisku Azure, a nie każdy fragment lekcji.

## Cele nauczania

Po ukończeniu tego rozdziału będziesz umieć:
- Rozumieć strukturę i składnię szablonów Bicep
- Udostępniać zasoby Azure za pomocą `azd provision`
- Wdrażać aplikacje za pomocą `azd deploy`
- Wdrażać strategie wdrażania blue-green i kroczącego

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Udostępnianie zasobów](provisioning.md) | Zarządzanie zasobami Azure za pomocą AZD | 45 min |
| 2 | [Przewodnik wdrażania](deployment-guide.md) | Strategie wdrażania aplikacji | 45 min |
| 3 | [Tworzenie własnego szablonu](custom-templates.md) | Tworzenie i publikowanie wielokrotnego użytku szablonów azd | 30 min |

---

## 🚀 Szybki start

Z katalogu głównego repozytorium użyj utrzymywanego przykładu Flask przy uruchomionym Dockerze.
Najpierw wyświetl podgląd, a następnie udostępnij zasoby i wdróż aplikację wyłącznie w wybranym środowisku do nauki.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Alternatywnie, `azd up` łączy udostępnianie zasobów i wdrażanie; nie uruchamiaj go jako
dodatkowego wymaganego kroku. Po weryfikacji sprawdź `azd down` i potwierdź
usunięcie zasobów wybranego środowiska.

---

## 📁 Struktura projektu AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 Niezbędne polecenia

| Polecenie | Opis |
|---------|-------------|
| `azd init` | Zainicjuj projekt |
| `azd provision` | Utwórz zasoby Azure |
| `azd deploy` | Wdróż kod aplikacji |
| `azd up` | udostępnij zasoby + wdróż |
| `azd down` | Sprawdź i usuń zarządzane zasoby wybranego środowiska |

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Poprzedni** | [Rozdział 3: Konfiguracja](../chapter-03-configuration/README.md) |
| **Następny** | [Rozdział 5: Rozwiązania wieloagentowe](../chapter-05-multi-agent/README.md) |

---

## 📖 Powiązane materiały

- [Kontrole przed wdrożeniem](../chapter-06-pre-deployment/README.md)
- [Przykłady aplikacji Container App](../../examples/container-app/README.md)
- [Przykład aplikacji bazodanowej](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->