# Kontenery deweloperskie i GitHub Codespaces dla azd

**Nawigacja po rozdziałach:**
- **📚 Strona główna kursu**: [AZD dla początkujących](../../README.md)
- **📖 Bieżący rozdział**: Rozdział 1 — Podstawy i szybki start
- **⬅️ Poprzedni**: [Użyj własnej aplikacji](bring-your-own-app.md)
- **🚀 Następny rozdział**: [Rozdział 2: programowanie z myślą o AI](../chapter-02-ai-development/README.md)

> Data przeglądu poleceń i konfiguracji: `azd 1.37.2` (listopad 2026 r.). W ramach tej przeglądu nie uruchamiano kompilacji kontenerów ani wdrożeń na platformie Azure.

## Wprowadzenie

Instalowanie azd, odpowiedniej wersji środowiska uruchomieniowego języka, Dockera i interfejsu wiersza poleceń platformy Azure na każdym komputerze to uciążliwe zadanie — i najczęstszy powód, dla którego samouczek, który „działa u mnie”, nie działa u innych. Rozwiązuje to **kontener deweloperski** — opisując cały łańcuch narzędzi w jednym pliku. Każda osoba, która otworzy projekt w VS Code lub GitHub Codespaces, otrzyma dokładnie takie samo środowisko, z już zainstalowanym azd. W tej lekcji pokażemy, jak go dodać.

## Cele nauki

Po ukończeniu tej lekcji:
- zrozumiesz, czym jest kontener deweloperski i dlaczego ułatwia pracę z azd
- dodasz do projektu minimalny plik `.devcontainer/devcontainer.json` do projektu
- uwzględnisz azd, interfejs wiersza poleceń platformy Azure i Dockera za pomocą funkcji Dev Container *funkcji*
- otworzysz projekt w GitHub Codespaces lub VS Code

## Efekty nauki

Po ukończeniu tej lekcji będziesz umieć:
- utworzyć plik `devcontainer.json` dla projektu azd
- dodać azd i narzędzia platformy Azure bez ręcznej instalacji
- uruchomić `azd up` wewnątrz kontenera lub Codespace

---

## Czym jest kontener deweloperski?

Kontener deweloperski to środowisko programistyczne oparte na Dockerze, zdefiniowane przez plik `.devcontainer/devcontainer.json` w repozytorium. Po otwarciu projektu:

- **VS Code** (z rozszerzeniem Dev Containers) tworzy kontener i łączy się z nim.
- **GitHub Codespaces** tworzy taki sam kontener w chmurze i udostępnia edytor w przeglądarce.

W obu przypadkach każdy współtwórca ma identyczne narzędzia — koniec z pytaniami w stylu „czy masz zainstalowany azd?”.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Krok 1: utwórz plik devcontainer

Utwórz plik `.devcontainer/devcontainer.json` w katalogu głównym projektu:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

Rola poszczególnych elementów:

| Klucz | Przeznaczenie |
|-----|---------|
| `image` | Podstawowy system operacyjny kontenera |
| `features` | Gotowe instalatory — w tym przypadku: interfejs wiersza poleceń platformy Azure, **azd**, Docker i Node.js |
| `customizations.vscode.extensions` | Automatycznie instaluje rozszerzenia VS Code azd i Bicep |
| `forwardPorts` | Udostępnia port aplikacji w przeglądarce |
| `postCreateCommand` | Uruchamia się raz po utworzeniu kontenera (w tym przypadku: kontrola poprawności działania) |

> Wersja funkcji (`azd:0`) i zainstalowana wersja interfejsu wiersza poleceń są różne. Ustaw opcję `version` funkcji na `"1.40.2"` aby przypiąć wersję interfejsu wiersza poleceń; nie używaj wersji interfejsu jako znacznika funkcji. To przypięcie zaktualizowano 10 grudnia 2026 r.; powyższa listopadowa data przeglądu pozostaje bez zmian.

Repozytorium kursu korzysta z opublikowanego obrazu deweloperskiego/Debian Bookworm z Pythonem 3.15
i Node.js 26 LTS. Obrazy aplikacji testowano osobno;
nie oznacza to, że przetestowano pełną kompilację w Codespaces ani funkcji Dev Containers.

---

## Krok 2: dopasuj funkcję do języka aplikacji

Zamień funkcję `node` na odpowiednią dla języka używanego w aplikacji:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

Pozostaw `docker-in-docker` podczas lokalnego tworzenia obrazów. Skonfigurowana kompilacja zdalna w ACR (`docker.remoteBuild: true`) jest alternatywą; sam typ hosta nie zawsze wymaga lokalnego Dockera.

---

## Krok 3: otwórz projekt

**W VS Code:**
1. Zainstaluj rozszerzenie **Dev Containers** .
2. Otwórz folder projektu.
3. Kliknij **Otwórz ponownie w kontenerze** po wyświetleniu monitu (lub uruchom polecenie *Dev Containers: Reopen in Container*).

**W GitHub Codespaces:**
1. Wypchnij repozytorium do GitHuba.
2. Kliknij **Code → Codespaces → Create codespace on main**.
3. Poczekaj, aż kontener zostanie utworzony — azd będzie gotowy w terminalu.

Jeśli polecenie po utworzeniu repozytorium nie może pobrać pakietów Pythona z powodu
błędu uzgadniania TLS, najpierw sprawdź połączenie sieciowe i wytyczne swojej organizacji.
Jeśli ufasz publicznemu serwerowi lustrzanemu PyPI Tsinghua i możesz z niego korzystać, możesz
ponowić polecenie raz w terminalu kontenera, nie zmieniając jego
konfiguracji:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Spowoduje to wysyłanie żądań dotyczących pakietów do zewnętrznego serwera lustrzanego, przy włączonej
weryfikacji TLS. To opcjonalne obejście, a nie wymaganie.

---

## Krok 4: wdrożenie z poziomu kontenera

azd jest już zainstalowany w kontenerze, więc standardowy przepływ pracy działa bez zmian:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Dlaczego `--use-device-code`?** W zdalnym kontenerze lub Codespace nie ma lokalnej przeglądarki, do której można przekierować, dlatego logowanie za pomocą kodu urządzenia jest niezawodnym rozwiązaniem. Aby dokończyć logowanie, wkleisz kod na karcie przeglądarki.

---

## Częste problemy

| Problem | Rozwiązanie |
|---------|-----|
| `azd up` nie można utworzyć obrazu | Dodaj funkcję `docker-in-docker` funkcji |
| Logowanie w przeglądarce zawiesza się w Codespaces | Użyj `azd auth login --use-device-code` |
| Narzędzia różnią się między członkami zespołu | Przypnij wersję interfejsu wiersza poleceń za pomocą opcji funkcji azd i przypnij `version` wersje środowisk uruchomieniowych języków |
| Aplikacja jest niedostępna w przeglądarce | Dodaj port do `forwardPorts` |

---

## Podsumowanie

- Kontener deweloperski zapewnia wszystkim powtarzalny łańcuch narzędzi azd.
- Dodaj azd, interfejs wiersza poleceń platformy Azure i Dockera za pomocą funkcji Dev Container *funkcji*.
- Dopasuj funkcję języka do aplikacji i pozostaw `docker-in-docker` dla hostów kontenerów.
- Podczas pracy w Codespaces używaj logowania za pomocą kodu urządzenia.

---

## 🔗 Nawigacja

| Kierunek | Zasób |
|-----------|----------|
| **Poprzedni** | [Użyj własnej aplikacji](bring-your-own-app.md) |
| **Strona główna rozdziału** | [Rozdział 1: Podstawy i szybki start](README.md) |
| **Następny rozdział** | [Rozdział 2: programowanie z myślą o AI](../chapter-02-ai-development/README.md) |

## 📖 Powiązane zasoby

- [Instalacja i konfiguracja](installation.md)
- [Ściąga poleceń](../../resources/cheat-sheet.md)
- [Oficjalna specyfikacja Dev Containers](https://containers.dev/)
- [Funkcja azd Dev Container](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->