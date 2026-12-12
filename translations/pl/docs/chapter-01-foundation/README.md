# Rozdział 1: Podstawy i szybki start

**📚 Kurs**: [AZD dla początkujących](../../README.md) | **⏱️ Czas trwania**: 75–120 minut, wliczając pierwsze wdrożenie; dodatkowe ćwiczenia zajmują więcej czasu | **⭐ Poziom trudności**: Początkujący

---

## Przegląd

W tym rozdziale poznasz podstawy Azure Developer CLI (azd) . Nauczysz się najważniejszych pojęć, zainstalujesz narzędzia i wdrożysz swoją pierwszą aplikację na platformie Azure.

> **Zakres weryfikacji:** Polecenia w tym rozdziale zweryfikowano na podstawie `azd 1.37.2` w listopadzie.
> Oddzielna [weryfikacja przykładów z grudnia](../../examples/VALIDATION.md) wykorzystuje
> `azd 1.40.2` i obejmuje wybrane testy na żywo na platformie Azure, a nie każdy fragment lekcji.

## Cele nauki

Po ukończeniu tego rozdziału będziesz umieć:
- Wyjaśnić, czym jest Azure Developer CLI i czym różni się od Azure CLI
- Zainstalować i skonfigurować AZD na swojej platformie
- Wdrożyć swoją pierwszą aplikację na platformę Azure za pomocą `azd up`
- Usunąć zasoby za pomocą `azd down`

---

## 📚 Lekcje

| # | Lekcja | Opis | Czas |
|---|--------|-------------|------|
| 1 | [Podstawy AZD](azd-basics.md) | Najważniejsze pojęcia, terminologia i struktura projektu | 15 min |
| 2 | [Instalacja i konfiguracja](installation.md) | Instrukcje instalacji dla poszczególnych platform | 10 min |
| 3 | [Twój pierwszy projekt](first-project.md) | Ćwiczenie praktyczne: wdrożenie aplikacji internetowej na platformę Azure | 20 min |
| 4 | [Użyj własnej aplikacji](bring-your-own-app.md) | Dodaj azd do istniejącego projektu | 15 min |
| 5 | [Kontenery deweloperskie i Codespaces](dev-containers.md) | Powtarzalne środowiska azd z użyciem kontenerów deweloperskich | 15 min |

---

## ✅ Zacznij tutaj: sprawdź konfigurację

Zanim zaczniesz, upewnij się, że Twoje lokalne urządzenie jest gotowe do pracy z szablonem z rozdziału 1:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Jeśli skrypt zgłosi brakujące narzędzia, zainstaluj je przed przejściem do dalszej części rozdziału.

---

## 🚀 Szybki start

Uruchom te polecenia Bash z katalogu głównego repozytorium, gdy Docker jest uruchomiony. Użyj
utrzymywanego lokalnego przykładu Flask; starsze szablony todo zostały zarchiwizowane.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Oczekiwana odpowiedź health: HTTP 200 z `"status": "healthy"`. Skorzystaj z
[przewodnika po przykładzie](../../../../examples/container-app/simple-flask-api) i sprawdź operacje CRUD.
Potwierdź usunięcie zasobów na platformie Azure; domyślnie nie używaj opcji wymuszenia ani trwałego usunięcia.

---

## ✅ Kryteria sukcesu

Po ukończeniu tego rozdziału będziesz umieć:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Nawigacja

| Kierunek | Rozdział |
|-----------|---------|
| **Dalej** | [Rozdział 2: Programowanie z podejściem AI-first](../chapter-02-ai-development/README.md) |
| **Przejdź do** | [Rozdział 3: Konfiguracja](../chapter-03-configuration/README.md) |

---

## 📖 Powiązane zasoby

- [Ściągawka z poleceniami](../../resources/cheat-sheet.md)
- [Najczęściej zadawane pytania](../../resources/faq.md)
- [Słowniczek](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->