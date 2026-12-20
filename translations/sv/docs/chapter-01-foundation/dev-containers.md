# Dev Containers och GitHub Codespaces för azd

**Kapitelöversikt:**
- **📚 Kursens startsida**: [AZD för nybörjare](../../README.md)
- **📖 Aktuellt kapitel**: Kapitel 1 – Grunder och snabbstart
- **⬅️ Föregående**: [Ta med din egen app](bring-your-own-app.md)
- **🚀 Nästa kapitel**: [Kapitel 2: AI-först-utveckling](../chapter-02-ai-development/README.md)

> Granskningsmål för kommandon och konfiguration: `azd 1.37.2` (november 2026). Containerbyggen och Azure-distributioner kördes inte som en del av den här granskningen.

## Introduktion

Att installera azd, rätt språkkörmiljö, Docker och Azure CLI på varje dator är ett besvär – och det är den främsta anledningen till att en självstudiekurs som ”fungerar på min dator” inte fungerar för någon annan. En **devcontainer** löser problemet genom att beskriva hela verktygskedjan i en fil. Alla som öppnar projektet i VS Code eller GitHub Codespaces får exakt samma miljö, med azd redan installerat. I den här lektionen visar vi hur du lägger till en sådan.

## Lärandemål

När du är klar med lektionen kommer du att kunna:
- Förstå vad en devcontainer är och varför den är användbar med azd
- Lägga till en minimal `.devcontainer/devcontainer.json` i ett projekt
- Inkludera azd, Azure CLI och Docker med Dev Container *funktioner*
- Öppna projektet i GitHub Codespaces eller VS Code

## Läranderesultat

När du har slutfört lektionen kommer du att kunna:
- Skapa en `devcontainer.json` för ett azd-projekt
- Lägga till azd- och Azure-verktyg utan manuella installationer
- Köra `azd up` inifrån en container eller Codespace

---

## Vad är en devcontainer?

En devcontainer är en Docker-baserad utvecklingsmiljö som definieras av en `.devcontainer/devcontainer.json` fil i ditt arkiv. När du öppnar projektet:

- **VS Code** (med tillägget Dev Containers) bygger containern och ansluter till den.
- **GitHub Codespaces** bygger samma container i molnet och ger dig en webbläsarbaserad redigerare.

Oavsett vilket får alla som bidrar identiska verktyg – ingen felsökning av typen ”har du installerat azd?”.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Steg 1: Skapa devcontainer-filen

Skapa `.devcontainer/devcontainer.json` i projektets rotkatalog:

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

Så fungerar de olika delarna:

| Nyckel | Syfte |
|-----|---------|
| `image` | Basoperativsystem för containern |
| `features` | Förinstallerade installationsprogram – här: Azure CLI, **azd**, Docker och Node.js |
| `customizations.vscode.extensions` | Installerar automatiskt VS Code-tilläggen för azd och Bicep |
| `forwardPorts` | Gör appens port tillgänglig i webbläsaren |
| `postCreateCommand` | Körs en gång när containern har byggts (här: en rimlighetskontroll) |

> Funktionsversionen (`azd:0`) och den installerade CLI-versionen är olika. Ange funktionens `version` alternativ till `"1.40.2"` för att låsa CLI-versionen; använd inte en CLI-version som funktionsetikett. Den här låsningen uppdaterades den 10 december 2026; granskningen från november ovan är fortfarande historisk.

Kursarkivet använder den publicerade utvecklingsavbildningen för Python 3.15/baserad på Debian Bookworm
och Node.js 26 LTS. Applikationsavbildningarna testades separat;
detta är ingen garanti för ett fullständigt bygge av Codespaces- eller Dev Containers-funktioner.

---

## Steg 2: Anpassa funktionen efter appens språk

Byt ut `node` funktionen mot den som används av din app:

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

Behåll `docker-in-docker` när du bygger avbildningar lokalt. Ett konfigurerat bygge på fjärransluten ACR (`docker.remoteBuild: true`) är ett alternativ; värdtypen i sig kräver inte alltid lokal Docker.

---

## Steg 3: Öppna den

**I VS Code:**
1. Installera tillägget **Dev Containers** .
2. Öppna projektmappen.
3. Klicka på **Öppna igen i container** när du uppmanas till det (eller kör *Dev Containers: Öppna igen i container*).

**I GitHub Codespaces:**
1. Skicka arkivet till GitHub.
2. Klicka på **Code → Codespaces → Skapa codespace på main**.
3. Vänta tills containern har byggts – azd är redo i terminalen.

Om arkivets kommando efter skapandet inte kan ladda ned Python-paket på grund av
ett TLS-handskakningsfel ska du först kontrollera nätverket och organisationens riktlinjer.
Om du litar på och har tillstånd att använda den offentliga Tsinghua PyPI-spegeln kan du
försöka köra kommandot igen en gång i containerns terminal utan att ändra container-
konfigurationen:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Det här skickar paketförfrågningar till den tredjepartsspegeln och behåller TLS-
verifieringen aktiverad. Det är en valfri lösning, inte ett krav.

---

## Steg 4: Distribuera inifrån containern

azd är förinstallerat i containern, så det vanliga arbetsflödet fungerar direkt:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Varför `--use-device-code`?** I en fjärrcontainer eller Codespace finns ingen lokal webbläsare att omdirigera till, så inloggning med enhetskod är det tillförlitliga alternativet. Du klistrar in en kod på en webbläsarflik för att slutföra inloggningen.

---

## Vanliga fallgropar

| Problem | Lösning |
|---------|-----|
| `azd up` kan inte skapa en avbildning | Lägg till `docker-in-docker` funktionen |
| Webbläsarinloggningen hänger sig i Codespaces | Använd `azd auth login --use-device-code` |
| Verktygen skiljer sig åt mellan teammedlemmar | Lås CLI-versionen med azd-funktionens `version` alternativ och lås språkkörmiljöerna |
| Appen går inte att nå i webbläsaren | Lägg till porten i `forwardPorts` |

---

## Sammanfattning

- En devcontainer gör azd-verktygskedjan reproducerbar för alla.
- Lägg till azd, Azure CLI och Docker via Dev Container *funktioner*.
- Anpassa språkfunktionen efter appen och behåll `docker-in-docker` för containerbaserade värdar.
- Använd inloggning med enhetskod när du kör i Codespaces.

---

## 🔗 Navigering

| Riktning | Resurs |
|-----------|----------|
| **Föregående** | [Ta med din egen app](bring-your-own-app.md) |
| **Kapitelöversikt** | [Kapitel 1: Grunder och snabbstart](README.md) |
| **Nästa kapitel** | [Kapitel 2: AI-först-utveckling](../chapter-02-ai-development/README.md) |

## 📖 Relaterade resurser

- [Installation och konfiguration](installation.md)
- [Kommandosnabbguide](../../resources/cheat-sheet.md)
- [Officiell Dev Containers-specifikation](https://containers.dev/)
- [azd Dev Container-funktion](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->