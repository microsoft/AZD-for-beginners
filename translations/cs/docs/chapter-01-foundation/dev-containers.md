# Dev kontejnery a GitHub Codespaces pro azd

**Navigace kapitolou:**
- **📚 Domovská stránka kurzu**: [AZD pro začátečníky](../../README.md)
- **📖 Aktuální kapitola**: Kapitola 1 – Základy a rychlý start
- **⬅️ Předchozí**: [Použijte vlastní aplikaci](bring-your-own-app.md)
- **🚀 Další kapitola**: [Kapitola 2: Vývoj s AI na prvním místě](../chapter-02-ai-development/README.md)

> Cíl kontroly příkazů a konfigurace: `azd 1.37.2` (listopad 2026). Sestavení kontejnerů a nasazení do Azure nebyla součástí této kontroly.

## Úvod

Instalovat azd, správný běhový systém jazyka, Docker a Azure CLI na každý počítač je otrava – a je to nejčastější důvod, proč výukový návod, který „funguje u mě“, selže u někoho jiného. Tento **vývojový kontejner** to řeší popisem celé sady nástrojů v jednom souboru. Každý, kdo otevře projekt ve VS Code nebo GitHub Codespaces, získá naprosto stejné prostředí, ve kterém je azd už nainstalováno. Tato lekce ukazuje, jak takový kontejner přidat.

## Cíle výuky

Na konci této lekce budete umět:
- Vysvětlit, co je vývojový kontejner a proč usnadňuje práci s azd
- Přidat minimální soubor `.devcontainer/devcontainer.json` do projektu
- Zahrnout azd, Azure CLI a Docker pomocí funkcí Dev Container *funkce*
- Otevřít projekt v GitHub Codespaces nebo VS Code

## Výsledky výuky

Po dokončení této lekce budete umět:
- Vytvořit soubor `devcontainer.json` pro projekt azd
- Přidat nástroje azd a Azure bez ruční instalace
- Spouštět `azd up` z kontejneru nebo Codespace

---

## Co je vývojový kontejner?

Vývojový kontejner je vývojové prostředí založené na Dockeru, které je definováno souborem `.devcontainer/devcontainer.json` v úložišti projektu. Když projekt otevřete:

- **VS Code** (s rozšířením Dev Containers) sestaví kontejner a připojí se k němu.
- **GitHub Codespaces** sestaví stejný kontejner v cloudu a poskytne vám editor v prohlížeči.

V obou případech získá každý přispěvatel stejné nástroje – žádné řešení problémů typu „máš nainstalované azd?“.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Krok 1: Vytvoření souboru devcontainer

Vytvořte `.devcontainer/devcontainer.json` v kořenové složce projektu:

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

Co jednotlivé části dělají:

| Klíč | Účel |
|-----|---------|
| `image` | Základní operační systém kontejneru |
| `features` | Předpřipravené instalátory – zde: Azure CLI, **azd**, Docker a Node.js |
| `customizations.vscode.extensions` | Automaticky nainstaluje rozšíření azd a Bicep pro VS Code |
| `forwardPorts` | Zpřístupní port vaší aplikace v prohlížeči |
| `postCreateCommand` | Spustí se jednou po sestavení kontejneru (zde jde o kontrolu správné funkčnosti) |

> Verze funkce (`azd:0`) a nainstalovaná verze CLI se liší. Nastavte volbu funkce `version` na `"1.40.2"` a připněte tak verzi CLI; nepoužívejte verzi CLI jako značku funkce. Toto připnutí bylo aktualizováno 10. prosince 2026; výše uvedená listopadová kontrola zůstává historická.

Úložiště kurzu používá publikovaný vývojový obraz Pythonu 3.15/pro Debian Bookworm
a Node.js 26 LTS. Obrazy aplikace byly ověřeny samostatně;
tím se nepotvrzuje úplné sestavení prostředí Codespaces ani funkce Dev Containers.

---

## Krok 2: Přizpůsobení funkce jazyku vaší aplikace

Nahraďte funkci `node` tou, kterou používá vaše aplikace:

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

Ponechte `docker-in-docker` při místním sestavování obrazů. Nakonfigurované vzdálené sestavení ACR (`docker.remoteBuild: true`) je alternativou; samotný typ hostitele nemusí vždy vyžadovat místní Docker.

---

## Krok 3: Otevření prostředí

**Ve VS Code:**
1. Nainstalujte rozšíření **Dev Containers** .
2. Otevřete složku projektu.
3. Po výzvě klikněte na **Znovu otevřít v kontejneru** nebo spusťte (příkaz *Dev Containers: Reopen in Container*).

**V GitHub Codespaces:**
1. Nahrajte úložiště na GitHub.
2. Klikněte na **Code → Codespaces → Create codespace on main**.
3. Počkejte, než se kontejner sestaví – azd bude připraveno v terminálu.

Pokud příkaz po vytvoření v úložišti nedokáže stáhnout balíčky Pythonu kvůli
chybě při navazování TLS spojení, nejprve zkontrolujte síť a pokyny organizace.
Pokud důvěřujete veřejnému zrcadlu PyPI Tsinghua a máte povolení ho používat, můžete
příkaz jednou zopakovat v terminálu kontejneru, aniž byste měnili konfiguraci
kontejneru:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Tím se požadavky na balíčky odešlou do tohoto zrcadla třetí strany a ověřování TLS
zůstane zapnuté. Jde o volitelné náhradní řešení, nikoli o požadavek.

---

## Krok 4: Nasazení z kontejneru

V kontejneru je azd předinstalováno, takže běžný pracovní postup funguje bez dalších úprav:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Proč `--use-device-code`?** Ve vzdáleném kontejneru nebo Codespace není místní prohlížeč, do kterého by bylo možné přesměrovat přihlášení, takže spolehlivou volbou je přihlášení pomocí kódu zařízení. K dokončení přihlášení vložíte kód na kartě prohlížeče.

---

## Časté problémy

| Problém | Řešení |
|---------|-----|
| `azd up` nelze sestavit obraz | Přidejte funkci `docker-in-docker` feature |
| Přihlášení v prohlížeči se v Codespaces zasekne | Použijte `azd auth login --use-device-code` |
| Členové týmu mají různé nástroje | Připněte verzi CLI pomocí volby funkce azd `version` a připněte verze běhových prostředí jazyků |
| Aplikace není v prohlížeči dostupná | Přidejte port do `forwardPorts` |

---

## Shrnutí

- Vývojový kontejner zajišťuje, že sadu nástrojů azd může každý reprodukovat.
- Přidejte azd, Azure CLI a Docker pomocí funkcí Dev Container *funkce*.
- Přizpůsobte funkci jazyka své aplikaci a v prostředích kontejnerů ponechte `docker-in-docker` pro hostitele kontejnerů.
- Při práci v Codespaces použijte přihlášení pomocí kódu zařízení.

---

## 🔗 Navigace

| Směr | Zdroj |
|-----------|----------|
| **Předchozí** | [Použijte vlastní aplikaci](bring-your-own-app.md) |
| **Domovská stránka kapitoly** | [Kapitola 1: Základy a rychlý start](README.md) |
| **Další kapitola** | [Kapitola 2: Vývoj s AI na prvním místě](../chapter-02-ai-development/README.md) |

## 📖 Související zdroje

- [Instalace a nastavení](installation.md)
- [Přehled příkazů](../../resources/cheat-sheet.md)
- [Oficiální specifikace Dev Containers](https://containers.dev/)
- [Funkce azd Dev Container](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->