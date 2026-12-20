# Dev Containers in GitHub Codespaces za azd

**Navigacija po poglavju:**
- **📚 Domov tečaja**: [AZD For Beginners](../../README.md)
- **📖 Trenutno poglavje**: Poglavje 1 – Osnove in hitri začetek
- **⬅️ Prejšnje**: [Uporabite svojo aplikacijo](bring-your-own-app.md)
- **🚀 Naslednje poglavje**: [Poglavje 2: Razvoj z umetno inteligenco na prvem mestu](../chapter-02-ai-development/README.md)

> Cilj pregleda ukazov in konfiguracije: `azd 1.37.2` (november 2026). Kot del tega pregleda nismo izvedli gradnje vsebnikov ali uvajanj v Azure.

## Uvod

Nameščanje azd, ustreznega izvajalnega okolja za jezik, Dockerja in Azure CLI v vsak računalnik je zamudno opravilo – in to je glavni razlog, da vadnica, ki »deluje pri meni«, pri drugih odpove. A **razvojni vsebnik** to reši tako, da celoten nabor orodij opiše v datoteki. Vsakdo, ki projekt odpre v VS Code ali GitHub Codespaces, dobi povsem enako okolje, v katerem je azd že nameščen. V tej lekciji je prikazano, kako ga dodati.

## Cilji učenja

Ob koncu te lekcije boste znali:
- razložiti, kaj je razvojni vsebnik in zakaj je uporaben za azd
- dodati minimalno datoteko `.devcontainer/devcontainer.json` v projekt
- vključiti azd, Azure CLI in Docker prek funkcij Dev Container *funkcije*
- odpreti projekt v GitHub Codespaces ali VS Code

## Učni izidi

Po zaključku te lekcije boste znali:
- ustvariti datoteko `devcontainer.json` za projekt azd
- dodati azd in orodja Azure brez ročnega nameščanja
- zagnati `azd up` iz vsebnika ali okolja Codespace

---

## Kaj je razvojni vsebnik?

Razvojni vsebnik je razvojno okolje, ki temelji na Dockerju in je določeno z datoteko `.devcontainer/devcontainer.json` v vašem repozitoriju. Ko odprete projekt:

- **VS Code** (z razširitvijo Dev Containers) zgradi vsebnik in se poveže z njim.
- **GitHub Codespaces** v oblaku zgradi isti vsebnik in vam ponudi urejevalnik, ki deluje v brskalniku.

V obeh primerih vsak sodelavec dobi enaka orodja – brez odpravljanja težav v slogu »ali si namestil azd?«.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 1. korak: Ustvarite datoteko devcontainer

Ustvarite `.devcontainer/devcontainer.json` v korenu projekta:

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

Kaj počne posamezni del:

| Ključ | Namen |
|-----|---------|
| `image` | Osnovni operacijski sistem za vsebnik |
| `features` | Vnaprej pripravljeni namestitveni programi – tukaj: Azure CLI, **azd**, Docker in Node.js |
| `customizations.vscode.extensions` | Samodejno namesti razširitvi VS Code za azd in Bicep |
| `forwardPorts` | Izpostavi vrata vaše aplikacije, da je dostopna v brskalniku |
| `postCreateCommand` | Zažene se enkrat po izdelavi vsebnika (tukaj gre za preverjanje pravilnosti delovanja) |

> Različica funkcije (`azd:0`) in nameščena različica CLI-ja se razlikujeta. Nastavite možnost `version` funkcije na `"1.40.2"` za določitev različice CLI-ja; različice CLI-ja ne uporabite kot oznake funkcije. Ta nastavitev različice je bila osvežena 10. decembra 2026; zgornji pregled iz novembra ostaja zgodovinski.

Tečajni repozitorij uporablja objavljeno razvojno sliko za Python 3.15/Debian Bookworm
in Node.js 26 LTS. Slike aplikacij so bile preizkušene ločeno;
to pa ne potrjuje, da je bila v celoti zgrajena konfiguracija Codespaces ali funkcij Dev Containers.

---

## 2. korak: Funkcijo prilagodite jeziku svoje aplikacije

Zamenjajte funkcijo `node` s tisto, ki jo uporablja vaša aplikacija:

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

Ohranite `docker-in-docker` pri lokalni gradnji slik. Nastavljena gradnja v oddaljenem ACR je druga možnost; vrsta gostitelja sama po sebi ne pomeni vedno, da potrebujete lokalni Docker. (`docker.remoteBuild: true`) je druga možnost; vrsta gostitelja sama po sebi ne pomeni vedno, da potrebujete lokalni Docker.

---

## 3. korak: Odprite okolje

**V VS Code:**
1. Namestite razširitev **Dev Containers** .
2. Odprite mapo projekta.
3. Kliknite **Znova odpri v vsebniku** ob pozivu (ali zaženite ukaz *Dev Containers: Znova odpri v vsebniku*).

**V GitHub Codespaces:**
1. Potisnite repozitorij v GitHub.
2. Kliknite **Code → Codespaces → Create codespace on main**.
3. Počakajte, da se vsebnik zgradi – azd bo na voljo v terminalu.

Če ukaz po ustvarjanju repozitorija ne more prenesti paketov Python zaradi
napake pri rokovanju TLS, najprej preverite omrežno povezavo in navodila organizacije.
Če zaupate javnemu zrcalnemu strežniku Tsinghua PyPI in ga smete uporabljati, lahko
ukaz enkrat znova poskusite zagnati v terminalu vsebnika, ne da bi spreminjali
konfiguracijo:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Tako se zahteve za pakete pošljejo temu zrcalnemu strežniku tretje osebe, preverjanje
TLS pa ostane omogočeno. To je neobvezna rešitev, ne pa zahteva.

---

## 4. korak: Uvajanje iz vsebnika

azd je v vsebniku že nameščen, zato običajen potek dela deluje brez dodatnih korakov:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Zakaj `--use-device-code`?** V oddaljenem vsebniku ali okolju Codespace ni lokalnega brskalnika, na katerega bi se lahko preusmerili, zato je prijava s kodo naprave zanesljiva izbira. Za dokončanje prijave boste kodo prilepili v zavihek brskalnika.

---

## Pogoste težave

| Težava | Rešitev |
|---------|-----|
| `azd up` ni mogoče zgraditi slike | Dodajte funkcijo `docker-in-docker` funkcijo |
| Prijava v brskalniku v Codespaces obstane | Uporabite `azd auth login --use-device-code` |
| Orodja se med člani ekipe razlikujejo | Različico CLI-ja določite z možnostjo funkcije azd `version` in določite različice izvajalnih okolij jezikov |
| Aplikacija ni dosegljiva v brskalniku | Dodajte vrata v `forwardPorts` |

---

## Povzetek

- Razvojni vsebnik omogoča, da je nabor orodij azd za vse ponovljiv.
- Dodajte azd, Azure CLI in Docker prek funkcij Dev Container *funkcije*.
- Jezikovna funkcija naj ustreza vaši aplikaciji, za gostitelje vsebnikov pa ohranite `docker-in-docker` za gostitelje vsebnikov.
- Pri delu v Codespaces uporabite prijavo s kodo naprave.

---

## 🔗 Navigacija

| Smer | Vir |
|-----------|----------|
| **Prejšnje** | [Uporabite svojo aplikacijo](bring-your-own-app.md) |
| **Domov poglavja** | [Poglavje 1: Osnove in hitri začetek](README.md) |
| **Naslednje poglavje** | [Poglavje 2: Razvoj z umetno inteligenco na prvem mestu](../chapter-02-ai-development/README.md) |

## 📖 Sorodni viri

- [Namestitev in nastavitev](installation.md)
- [Preglednica ukazov](../../resources/cheat-sheet.md)
- [Uradna specifikacija Dev Containers](https://containers.dev/)
- [Funkcija azd Dev Container](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->