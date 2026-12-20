# Arenduskonteinerid ja GitHub Codespaces azd jaoks

**Peatüki navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 1 – alused ja kiire alustamine
- **⬅️ Eelmine**: [Kasuta oma rakendust](bring-your-own-app.md)
- **🚀 Järgmine peatükk**: [Peatükk 2: tehisintellektikeskne arendus](../chapter-02-ai-development/README.md)

> Käskude ja konfiguratsiooni ülevaatuse sihtkuupäev: `azd 1.37.2` (november 2026). Konteinerite koostamist ja Azure’i juurutusi selle ülevaatuse käigus ei tehtud.

## Sissejuhatus

azd-i, sobiva keele käituskeskkonna, Dockeri ja Azure CLI installimine igasse arvutisse on tüütu töö – ja see on peamine põhjus, miks õpetus, mis „minu arvutis töötab“, teiste jaoks ebaõnnestub. Üks **arenduskonteiner** lahendab selle probleemi, kirjeldades kogu tööriistaahelat ühes failis. Kõik, kes avavad projekti VS Code’is või GitHub Codespacesis, saavad täpselt sama keskkonna, kuhu azd on juba installitud. Selles õppetükis näitame, kuidas see lisada.

## Õpieesmärgid

Selle õppetüki lõpuks oskad:
- selgitada, mis on arenduskonteiner ja miks see azd-i puhul kasulik on
- lisada projektile minimaalse `.devcontainer/devcontainer.json` konfiguratsiooni
- lisada Dev Containeri funktsioonide abil azd-i, Azure CLI ja Dockeri *funktsioonid*
- avada projekti GitHub Codespacesis või VS Code’is

## Õpitulemused

Pärast selle õppetüki läbimist oskad:
- luua azd-projekti jaoks `devcontainer.json` arenduskonteineri konfiguratsiooni
- lisada azd-i ja Azure’i tööriistad ilma neid käsitsi installimata
- käivitada `azd up` konteineris või Codespace’is

---

## Mis on arenduskonteiner?

Arenduskonteiner on Dockeril põhinev arenduskeskkond, mis määratletakse sinu hoidlas oleva `.devcontainer/devcontainer.json` failiga. Projekti avamisel:

- **VS Code** (koos Dev Containersi laiendusega) koostab konteineri ja ühendab sellega.
- **GitHub Codespaces** koostab sama konteineri pilves ja pakub brauseripõhist redaktorit.

Mõlemal juhul saavad kõik projekti kaasautorid identsed tööriistad – pole vaja uurida, kas keegi installis azd-i.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 1. samm: loo devcontainer-fail

Loo fail `.devcontainer/devcontainer.json` projekti juurkaustas:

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

Mida iga osa teeb:

| Võti | Eesmärk |
|-----|---------|
| `image` | Konteineri baassüsteem |
| `features` | Eelnevalt koostatud installijad – siin Azure CLI, **azd**, Docker ja Node.js |
| `customizations.vscode.extensions` | Installib automaatselt azd-i ja Bicepi VS Code’i laiendused |
| `forwardPorts` | Teeb sinu rakenduse pordi brauseris kättesaadavaks |
| `postCreateCommand` | Käivitub üks kord pärast konteineri koostamist (siin lihtne kontroll) |

> Funktsiooni versioon (`azd:0`) ja installitud CLI versioon on erinevad. Määra funktsiooni `version` valik `"1.40.2"` CLI versiooni lukustamiseks; ära kasuta CLI versiooni funktsiooni sildina. Seda lukustust värskendati 10. detsembril 2026; ülaltoodud novembrikuine ülevaatus on endiselt ajalooline.

Kursuse hoidlas kasutatakse avaldatud Python 3.15/Debian Bookwormi arenduspilti
ja Node.js 26 LTS-i. Rakenduse pilte katsetati eraldi;
see ei kinnita Codespacesi ega Dev Containersi funktsioonide täielikku koostamist.

---

## 2. samm: sobita funktsioon oma rakenduse keelega

Asenda `node` funktsioon sellega, mida sinu rakendus kasutab:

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

Jäta alles `docker-in-docker` kohalike piltide koostamisel. Konfigureeritud kaugkoostamine ACR-is (`docker.remoteBuild: true`) on samuti võimalik; ainuüksi hosti tüüp ei nõua alati kohalikku Dockerit.

---

## 3. samm: ava see

**VS Code’is:**
1. Installi **Dev Containersi** laiendus.
2. Ava projekti kaust.
3. Klõpsa viibal **Ava konteineris uuesti** või käivita käsk (või käivita *Dev Containers: Ava konteineris uuesti*).

**GitHub Codespacesis:**
1. Lükka hoidla GitHubi üles.
2. Klõpsa **Code → Codespaces → Create codespace on main**.
3. Oota, kuni konteiner koostatakse – azd on terminalis kasutamiseks valmis.

Kui hoidla loomisejärgne käsk ei saa TLS-i käepigistuse tõrke tõttu Pythoni pakette alla laadida,
kontrolli esmalt oma võrguühendust ja organisatsiooni juhiseid.
Kui usaldad avalikku Tsinghua PyPI peeglit ja sul on lubatud seda kasutada, võid
proovida käsku konteineri terminalis üks kord uuesti, muutmata konteineri
konfiguratsiooni:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Nii saadetakse paketipäringud kolmanda osapoole peeglisse ja TLS-i
kontrollimine jääb sisselülitatuks. See on vabatahtlik abinõu, mitte kohustuslik toiming.

---

## 4. samm: juuruta konteinerist

Konteinerisse on azd juba installitud, seega tavaline töövoog lihtsalt toimib:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Miks `--use-device-code`?** Kaugkonteineris või Codespace’is pole ümbersuunamiseks kohalikku brauserit, mistõttu on seadmekoodiga sisselogimine usaldusväärne valik. Sisselogimise lõpuleviimiseks kleebid koodi brauseri vahekaardile.

---

## Levinud probleemid

| Probleem | Lahendus |
|---------|-----|
| `azd up` ei saa pilti koostada | Lisa `docker-in-docker` funktsioon |
| Brauseris sisselogimine hangub Codespacesis | Kasuta `azd auth login --use-device-code` |
| Meeskonnaliikmetel on erinevad tööriistad | Lukusta CLI versioon azd-funktsiooni `version` valiku abil ja lukusta keele käituskeskkondade versioonid |
| Rakendus pole brauseris kättesaadav | Lisa port faili `forwardPorts` |

---

## Kokkuvõte

- Arenduskonteiner muudab sinu azd-i tööriistaahela kõigi jaoks korratavaks.
- Lisa azd, Azure CLI ja Docker Dev Containeri *funktsioonide abil*.
- Sobita keelefunktsioon oma rakendusega ja jäta alles `docker-in-docker` konteinerihostide jaoks.
- Kasuta Codespacesis töötades seadmekoodiga sisselogimist.

---

## 🔗 Navigeerimine

| Suund | Ressurss |
|-----------|----------|
| **Eelmine** | [Kasuta oma rakendust](bring-your-own-app.md) |
| **Peatüki avaleht** | [Peatükk 1: alused ja kiire alustamine](README.md) |
| **Järgmine peatükk** | [Peatükk 2: tehisintellektikeskne arendus](../chapter-02-ai-development/README.md) |

## 📖 Seotud ressursid

- [Installimine ja seadistamine](installation.md)
- [Käskude spikker](../../resources/cheat-sheet.md)
- [Dev Containersi ametlik spetsifikatsioon](https://containers.dev/)
- [azd Dev Containeri funktsioon](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->