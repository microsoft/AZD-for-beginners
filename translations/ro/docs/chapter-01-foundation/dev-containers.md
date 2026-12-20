# Dev Containers și GitHub Codespaces pentru azd

**Navigarea capitolului:**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../../README.md)
- **📖 Capitolul curent**: Capitolul 1 - Fundamente și pornire rapidă
- **⬅️ Anterior**: [Folosește-ți propria aplicație](bring-your-own-app.md)
- **🚀 Capitolul următor**: [Capitolul 2: Dezvoltare bazată pe IA](../chapter-02-ai-development/README.md)

> Ținta revizuirii comenzilor și configurației: `azd 1.37.2` (noiembrie 2026). Construirile containerelor și implementările în Azure nu au fost executate în cadrul acestei revizuiri.

## Introducere

Instalarea azd, a mediului de execuție pentru limbajul potrivit, a Docker și a Azure CLI pe fiecare mașină este o corvoadă — și este principalul motiv pentru care un tutorial care „funcționează pe mașina mea” eșuează pentru altcineva. Un **container de dezvoltare** rezolvă această problemă descriind întregul set de instrumente într-un fișier. Oricine deschide proiectul în VS Code sau GitHub Codespaces primește exact același mediu, cu azd deja instalat. Această lecție îți arată cum să adaugi unul.

## Obiective de învățare

La sfârșitul acestei lecții, vei putea:
- Să înțelegi ce este un container de dezvoltare și de ce este util pentru azd
- Să adaugi un `.devcontainer/devcontainer.json` la un proiect
- Să incluzi azd, Azure CLI și Docker prin intermediul caracteristicilor Dev Container *caracteristici*
- Să deschizi proiectul în GitHub Codespaces sau VS Code

## Rezultatele învățării

După parcurgerea acestei lecții, vei putea:
- Să creezi un `devcontainer.json` pentru un proiect azd
- Să adaugi azd și instrumentele Azure fără instalări manuale
- Să rulezi `azd up` din interiorul unui container sau Codespace

---

## Ce este un container de dezvoltare?

Un container de dezvoltare este un mediu de dezvoltare bazat pe Docker, definit de un `.devcontainer/devcontainer.json` fișier din depozitul tău. Când deschizi proiectul:

- **VS Code** (cu extensia Dev Containers) construiește containerul și se conectează la acesta.
- **GitHub Codespaces** construiește același container în cloud și oferă un editor accesibil din browser.

În ambele cazuri, fiecare colaborator primește instrumente identice — fără depanarea de tipul „ai instalat azd?”.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Pasul 1: Creează fișierul devcontainer

Creează `.devcontainer/devcontainer.json` în directorul rădăcină al proiectului:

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

Ce face fiecare componentă:

| Cheie | Scop |
|-----|---------|
| `image` | Sistemul de operare de bază al containerului |
| `features` | Programe de instalare predefinite — aici: Azure CLI, **azd**, Docker și Node.js |
| `customizations.vscode.extensions` | Instalează automat extensiile azd și Bicep pentru VS Code |
| `forwardPorts` | Expune portul aplicației în browser |
| `postCreateCommand` | Se execută o dată după construirea containerului (aici, o verificare de funcționare) |

> Versiunea caracteristicii (`azd:0`) și versiunea CLI instalată sunt diferite. Setează opțiunea `version` a caracteristicii la `"1.40.2"` pentru a fixa versiunea CLI; nu folosi versiunea CLI ca etichetă a caracteristicii. Această fixare a fost actualizată la 10 decembrie 2026; revizuirea din noiembrie de mai sus rămâne istorică.

Depozitul cursului folosește imaginea de dezvoltare publicată pentru Python 3.15/bazată pe Debian Bookworm
și Node.js 26 LTS. Imaginile aplicației au fost testate separat;
acest lucru nu certifică o construire completă a caracteristicilor Codespaces sau Dev Containers.

---

## Pasul 2: Potrivește caracteristica cu limbajul aplicației

Înlocuiește caracteristica `node` cu cea corespunzătoare limbajului folosit de aplicația ta:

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

Păstrează `docker-in-docker` la construirea imaginilor local. O construire ACR la distanță configurată (`docker.remoteBuild: true`) este o alternativă; doar tipul gazdei nu impune întotdeauna Docker local.

---

## Pasul 3: Deschide-l

**În VS Code:**
1. Instalează extensia **Dev Containers** .
2. Deschide directorul proiectului.
3. Fă clic pe **Redeschide în container** când ți se solicită (sau execută *Dev Containers: Redeschide în container*).

**În GitHub Codespaces:**
1. Trimite depozitul pe GitHub.
2. Fă clic pe **Code → Codespaces → Create codespace on main**.
3. Așteaptă construirea containerului — azd va fi gata în terminal.

Dacă comanda post-creare a depozitului nu poate descărca pachete Python din cauza
unei erori de negociere TLS, verifică mai întâi rețeaua și instrucțiunile organizației.
Dacă ai încredere în oglinda publică Tsinghua PyPI și ai permisiunea să o folosești, poți
reîncerca o dată comanda în terminalul containerului, fără a modifica
configurația containerului:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Aceasta trimite solicitările pentru pachete către oglinda terță și păstrează
verificarea TLS activată. Este o soluție alternativă opțională, nu o cerință.

---

## Pasul 4: Implementează din interiorul containerului

azd este preinstalat în container, așa că fluxul de lucru obișnuit funcționează fără alte modificări:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **De ce `--use-device-code`?** Într-un container la distanță sau într-un Codespace nu există un browser local către care să fii redirecționat, așa că autentificarea cu un cod de dispozitiv este metoda fiabilă. Vei introduce un cod într-o filă de browser pentru a finaliza conectarea.

---

## Probleme frecvente

| Problemă | Soluție |
|---------|-----|
| `azd up` nu poate construi o imagine | Adaugă caracteristica `docker-in-docker` feature |
| Autentificarea în browser se blochează în Codespaces | Folosește `azd auth login --use-device-code` |
| Instrumentele diferă de la un coleg la altul | Fixează versiunea CLI prin opțiunea `version` caracteristicii azd și fixează versiunile mediilor de execuție ale limbajelor |
| Aplicația nu este accesibilă în browser | Adaugă portul la `forwardPorts` |

---

## Rezumat

- Un container de dezvoltare face ca setul de instrumente azd să fie reproductibil pentru toată lumea.
- Adaugă azd, Azure CLI și Docker prin intermediul caracteristicilor Dev Container *caracteristici*.
- Potrivește caracteristica limbajului cu aplicația ta și păstrează `docker-in-docker` pentru gazdele de containere.
- Folosește autentificarea cu cod de dispozitiv când rulezi în Codespaces.

---

## 🔗 Navigare

| Direcție | Resursă |
|-----------|----------|
| **Anterior** | [Folosește-ți propria aplicație](bring-your-own-app.md) |
| **Pagina principală a capitolului** | [Capitolul 1: Fundamente și pornire rapidă](README.md) |
| **Capitolul următor** | [Capitolul 2: Dezvoltare bazată pe IA](../chapter-02-ai-development/README.md) |

## 📖 Resurse conexe

- [Instalare și configurare](installation.md)
- [Fișă de referință pentru comenzi](../../resources/cheat-sheet.md)
- [Specificația oficială Dev Containers](https://containers.dev/)
- [Caracteristica azd Dev Container](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->