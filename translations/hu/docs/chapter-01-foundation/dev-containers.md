# Dev Containerek és GitHub Codespaces az azd-hez

**Fejezetnavigáció:**
- **📚 A kurzus főoldala**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 1. fejezet – Alapok és gyors kezdés
- **⬅️ Előző**: [Hozd a saját alkalmazásodat](bring-your-own-app.md)
- **🚀 Következő fejezet**: [2. fejezet: AI-központú fejlesztés](../chapter-02-ai-development/README.md)

> A parancsok és a konfiguráció felülvizsgálatának célja: `azd 1.37.2` (2026. november). A felülvizsgálat részeként nem futtattunk konténerbuildeket és Azure-környezetbe történő telepítéseket.

## Bevezetés

Az azd, a megfelelő nyelvi futtatókörnyezet, a Docker és az Azure CLI telepítése minden gépre macerás – és ez az első számú oka annak, hogy egy „nálam működik” oktatóanyag másoknál kudarcot vall. Egy **fejlesztői konténer** oldja meg ezt azzal, hogy egy fájlban leírja a teljes eszközkészletet. Bárki, aki VS Code-ban vagy GitHub Codespacesben nyitja meg a projektet, pontosan ugyanazt a környezetet kapja, az előre telepített azd-vel együtt. Ebben a leckében megmutatjuk, hogyan adhatsz hozzá egyet.

## Tanulási célok

A lecke végére képes leszel:
- megérteni, mi az a fejlesztői konténer, és miért hasznos az azd-hez
- hozzáadni egy minimális `.devcontainer/devcontainer.json` elemet egy projekthez
- azd-t, az Azure CLI-t és a Dockert tartalmazni Dev Container *feature-ökön keresztül*
- megnyitni a projektet GitHub Codespacesben vagy VS Code-ban

## Tanulási eredmények

A lecke elvégzése után képes leszel:
- létrehozni egy `devcontainer.json` fájlt egy azd-projekthez
- azd-t és Azure-eszközöket hozzáadni kézi telepítés nélkül
- futtatni az `azd up` parancsot egy konténerből vagy Codespace-ből

---

## Mi az a fejlesztői konténer?

A fejlesztői konténer egy Docker-alapú fejlesztői környezet, amelyet a tárolóban lévő `.devcontainer/devcontainer.json` fájl határoz meg. A projekt megnyitásakor:

- **a VS Code** (a Dev Containers bővítménnyel) felépíti a konténert, majd csatlakozik hozzá.
- **a GitHub Codespaces** ugyanazt a konténert építi fel a felhőben, és böngészőalapú szerkesztőt biztosít.

Mindkét esetben minden közreműködő ugyanazokat az eszközöket kapja – nincs szükség a „telepítetted az azd-t?” jellegű hibakeresésre.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 1. lépés: A devcontainer fájl létrehozása

Hozd létre a `.devcontainer/devcontainer.json` fájlt a projekt gyökérkönyvtárában:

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

Az egyes részek feladata:

| Kulcs | Rendeltetés |
|-----|---------|
| `image` | A konténer alapjául szolgáló operációs rendszer |
| `features` | Előre elkészített telepítők – itt: Azure CLI, **azd**, Docker és Node.js |
| `customizations.vscode.extensions` | Automatikusan telepíti az azd és a Bicep VS Code-bővítményeket |
| `forwardPorts` | Elérhetővé teszi az alkalmazás portját a böngésző számára |
| `postCreateCommand` | A konténer felépítése után egyszer fut le (itt egy alapvető ellenőrzés) |

> A feature verziója (`azd:0`) és a telepített CLI-verzió nem azonos. Állítsd be a feature `version` beállítását erre: `"1.40.2"` a CLI-verzió rögzítéséhez; a feature címkéjeként ne használj CLI-verziót. Ezt a rögzített verziót 2026. december 10-én frissítettük; a fenti, novemberi felülvizsgálat továbbra is történeti adat.

A kurzus tárolója a közzétett Python 3.15-ös/Debian Bookworm fejlesztői
lemezképet és a Node.js 26 LTS-t használja. Az alkalmazás lemezképeit külön teszteltük;
ez nem tanúsítja a Codespaces- vagy Dev Containers-feature-ök teljes körű buildjét.

---

## 2. lépés: A feature alkalmazás nyelvéhez igazítása

Cseréld le a `node` feature-t arra, amelyet az alkalmazásod használ:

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

Tartsd meg a `docker-in-docker` beállítást, amikor helyben építesz lemezképeket. A távoli ACR-build konfigurálása (`docker.remoteBuild: true`) alternatíva; a gazdagép típusa önmagában nem minden esetben teszi szükségessé a helyi Dockert.

---

## 3. lépés: Megnyitás

**VS Code-ban:**
1. Telepítsd a **Dev Containers** bővítményt.
2. Nyisd meg a projekt mappáját.
3. Kattints a **Újranyitás konténerben** lehetőségre, amikor megjelenik (vagy futtasd a *Dev Containers: Újranyitás konténerben*).

**A GitHub Codespacesben:**
1. Told fel a repót a GitHubra.
2. Kattints a **Code → Codespaces → Create codespace on main**.
3. Várd meg, amíg felépül a konténer – az azd már használatra kész a terminálban.

Ha a tároló létrehozás utáni parancsa TLS-kézfogási hiba miatt nem tudja letölteni a Python-csomagokat,
először ellenőrizd a hálózati kapcsolatot, és tájékozódj a szervezeted útmutatásairól.
Ha megbízol a nyilvános Tsinghua PyPI-tükörben, és jogosult vagy használni,
próbáld meg egyszer újra futtatni a parancsot a konténer termináljában, a konténer
konfigurációjának módosítása nélkül:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Ez a harmadik fél tükréhez küldi a csomagkéréseket, és bekapcsolva hagyja a TLS
ellenőrzését. Ez egy választható kerülőmegoldás, nem követelmény.

---

## 4. lépés: Telepítés a konténerből

Az azd előre telepítve van a konténerben, így a szokásos munkafolyamat egyszerűen működik:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Miért `--use-device-code`?** Távoli konténerben vagy Codespace-ben nincs helyi böngésző, amelyre át lehetne irányítani, ezért az eszközkóddal történő bejelentkezés a megbízható megoldás. A bejelentkezés befejezéséhez egy kódot kell beillesztened a böngésző egyik lapjára.

---

## Gyakori buktatók

| Buktató | Megoldás |
|---------|-----|
| `azd up` nem tud lemezképet építeni | Add hozzá az `docker-in-docker` feature-t |
| A böngészős bejelentkezés elakad Codespacesben | Használd a következőt: `azd auth login --use-device-code` |
| Eltérnek az eszközök a csapattagok között | Rögzítsd a CLI-verziót az azd feature `version` beállításával, a nyelvi futtatókörnyezetek verzióját pedig külön rögzítsd |
| Az alkalmazás nem érhető el a böngészőben | Add hozzá a portot a `forwardPorts` |

---

## Összefoglalás

- A fejlesztői konténer mindenki számára reprodukálhatóvá teszi az azd eszközkészletét.
- Add hozzá az azd-t, az Azure CLI-t és a Dockert a Dev Container *feature-ökön keresztül*.
- Igazítsd a nyelvi feature-t az alkalmazásodhoz, és tartsd meg a `docker-in-docker` beállítást konténeres gazdagépeken.
- Codespacesben futtatva használj eszközkódos bejelentkezést.

---

## 🔗 Navigáció

| Irány | Erőforrás |
|-----------|----------|
| **Előző** | [Hozd a saját alkalmazásodat](bring-your-own-app.md) |
| **A fejezet főoldala** | [1. fejezet: Alapok és gyors kezdés](README.md) |
| **Következő fejezet** | [2. fejezet: AI-központú fejlesztés](../chapter-02-ai-development/README.md) |

## 📖 Kapcsolódó források

- [Telepítés és beállítás](installation.md)
- [Parancsok gyors áttekintése](../../resources/cheat-sheet.md)
- [A Dev Containers hivatalos specifikációja](https://containers.dev/)
- [azd Dev Container feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->