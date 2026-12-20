# Vývojové kontajnery a GitHub Codespaces pre azd

**Navigácia v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../../README.md)
- **📖 Aktuálna kapitola**: Kapitola 1 – Základy a rýchly začiatok
- **⬅️ Predchádzajúca**: [Použite vlastnú aplikáciu](bring-your-own-app.md)
- **🚀 Nasledujúca kapitola**: [Kapitola 2: Vývoj s dôrazom na AI](../chapter-02-ai-development/README.md)

> Cieľ kontroly príkazov a konfigurácie: `azd 1.37.2` (november 2026). Zostavenie kontajnerov a nasadenia v Azure neboli súčasťou tejto kontroly.

## Úvod

Inštalovať azd, správny jazykový runtime, Docker a Azure CLI na každý počítač je otrava – a je to hlavný dôvod, prečo návod, ktorý „funguje na mojom počítači“, zlyhá u niekoho iného. Vývojový kontajner **vývojový kontajner** to rieši tým, že v súbore opíše celý váš reťazec nástrojov. Každý, kto otvorí projekt vo VS Code alebo GitHub Codespaces, získa úplne rovnaké prostredie, v ktorom je azd už nainštalované. V tejto lekcii sa dozviete, ako ho pridať.

## Ciele vzdelávania

Po skončení tejto lekcie budete vedieť:
- Vysvetliť, čo je vývojový kontajner a ako pomáha pri práci s azd
- Pridať do projektu minimálny `.devcontainer/devcontainer.json` do projektu
- Zahrnúť azd, Azure CLI a Docker pomocou funkcií Dev Container *funkcie*
- Otvoriť projekt v GitHub Codespaces alebo VS Code

## Výsledky vzdelávania

Po absolvovaní tejto lekcie budete vedieť:
- Vytvoriť `devcontainer.json` pre projekt azd
- Pridať nástroje azd a Azure bez manuálnej inštalácie
- Spúšťať `azd up` z kontajnera alebo Codespace

---

## Čo je vývojový kontajner?

Vývojový kontajner je vývojové prostredie založené na Dockeri, definované súborom `.devcontainer/devcontainer.json` v repozitári. Keď otvoríte projekt:

- **VS Code** (s rozšírením Dev Containers) zostaví kontajner a pripojí sa k nemu.
- **GitHub Codespaces** zostaví rovnaký kontajner v cloude a poskytne vám editor v prehliadači.

V oboch prípadoch má každý prispievateľ rovnaké nástroje – odpadá riešenie problémov typu „nainštalovali ste azd?“

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Krok 1: Vytvorenie súboru devcontainer

Vytvorte súbor `.devcontainer/devcontainer.json` v koreňovom priečinku projektu:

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

Čo robí každá časť:

| Kľúč | Účel |
|-----|---------|
| `image` | Základný operačný systém kontajnera |
| `features` | Predpripravené inštalátory – v tomto prípade: Azure CLI, **azd**, Docker a Node.js |
| `customizations.vscode.extensions` | Automaticky nainštaluje rozšírenia azd a Bicep pre VS Code |
| `forwardPorts` | Sprístupní port vašej aplikácie v prehliadači |
| `postCreateCommand` | Spustí sa raz po zostavení kontajnera (v tomto prípade kontrola správneho fungovania) |

> Verzia funkcie (`azd:0`) a verzia nainštalovaného CLI sa líšia. Nastavte možnosť funkcie `version` na `"1.40.2"` na pripnutie verzie CLI; ako značku funkcie nepoužívajte verziu CLI. Táto pripnutá verzia bola aktualizovaná 10. decembra 2026; novembrová kontrola uvedená vyššie zostáva historickým záznamom.

Repozitár kurzu používa zverejnený obraz vývojového prostredia Python 3.15/pre Debian Bookworm
a Node.js 26 LTS. Obrazy aplikácií boli testované samostatne;
to nepotvrdzuje úplné zostavenie funkcií Codespaces ani Dev Containers.

---

## Krok 2: Prispôsobenie funkcie jazyku vašej aplikácie

Nahraďte funkciu `node` funkciou pre jazyk, ktorý používa vaša aplikácia:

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

Ponechajte `docker-in-docker` pri lokálnom zostavovaní obrazov. Alternatívou je nakonfigurované vzdialené zostavenie ACR (`docker.remoteBuild: true`) ; samotný typ hostiteľa si nie vždy vyžaduje lokálny Docker.

---

## Krok 3: Otvorenie prostredia

**Vo VS Code:**
1. Nainštalujte rozšírenie **Dev Containers** .
2. Otvorte priečinok projektu.
3. Po zobrazení výzvy kliknite na **Znovu otvoriť v kontajneri** po zobrazení výzvy (alebo spustite príkaz *Dev Containers: Reopen in Container*).

**V GitHub Codespaces:**
1. Odošlite repozitár do GitHubu.
2. Kliknite na **Code → Codespaces → Create codespace on main**.
3. Počkajte, kým sa kontajner zostaví – azd bude pripravené v termináli.

Ak sa príkazu po vytvorení v repozitári nepodarí stiahnuť balíky Pythonu
pre zlyhanie nadviazania spojenia TLS, najprv skontrolujte svoju sieť a pokyny organizácie.
Ak dôverujete verejnému zrkadlu PyPI Tsinghua a máte povolenie ho používať, môžete
skúsiť príkaz znova, a to raz v termináli kontajnera bez zmeny jeho
konfigurácie:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Týmto sa požiadavky na balíky odosielajú na toto zrkadlo tretej strany a overovanie
TLS zostáva zapnuté. Ide o dobrovoľné náhradné riešenie, nie o povinný postup.

---

## Krok 4: Nasadenie z kontajnera

azd je v kontajneri predinštalované, takže bežný postup funguje bez úprav:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Prečo `--use-device-code`?** Vo vzdialenom kontajneri alebo Codespace nie je k dispozícii lokálny prehliadač, do ktorého by sa dalo presmerovať, preto je spoľahlivou voľbou prihlásenie pomocou kódu zariadenia. Na dokončenie prihlásenia zadáte kód na karte prehliadača.

---

## Časté úskalia

| Úskalie | Riešenie |
|---------|-----|
| `azd up` nedá sa zostaviť obraz | Pridajte funkciu `docker-in-docker` funkciu |
| Prihlásenie cez prehliadač v Codespaces sa zasekne | Použite `azd auth login --use-device-code` |
| Členovia tímu majú odlišné nástroje | Pripnite verziu CLI pomocou možnosti funkcie azd `version` a pripnite aj verzie jazykových runtimeov |
| Aplikácia nie je dostupná v prehliadači | Pridajte port do `forwardPorts` |

---

## Zhrnutie

- Vývojový kontajner zabezpečuje, že každý má rovnakú reprodukovateľnú sadu nástrojov azd.
- Pridajte azd, Azure CLI a Docker pomocou funkcií Dev Container *funkcie*.
- Prispôsobte jazykovú funkciu svojej aplikácii a ponechajte `docker-in-docker` pre hostiteľov kontajnerov.
- Pri práci v Codespaces použite prihlásenie pomocou kódu zariadenia.

---

## 🔗 Navigácia

| Smer | Zdroj |
|-----------|----------|
| **Predchádzajúca** | [Použite vlastnú aplikáciu](bring-your-own-app.md) |
| **Domovská stránka kapitoly** | [Kapitola 1: Základy a rýchly začiatok](README.md) |
| **Nasledujúca kapitola** | [Kapitola 2: Vývoj s dôrazom na AI](../chapter-02-ai-development/README.md) |

## 📖 Súvisiace zdroje

- [Inštalácia a nastavenie](installation.md)
- [Stručný prehľad príkazov](../../resources/cheat-sheet.md)
- [Oficiálna špecifikácia Dev Containers](https://containers.dev/)
- [Funkcia azd Dev Container](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->