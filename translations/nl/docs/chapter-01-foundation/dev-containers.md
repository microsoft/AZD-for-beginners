# Dev Containers en GitHub Codespaces voor azd

**Hoofdstuknavigatie:**
- **📚 Cursusoverzicht**: [AZD voor beginners](../../README.md)
- **📖 Huidig hoofdstuk**: Hoofdstuk 1 - Basis en snelle start
- **⬅️ Vorige**: [Neem je eigen app mee](bring-your-own-app.md)
- **🚀 Volgend hoofdstuk**: [Hoofdstuk 2: AI-firstontwikkeling](../chapter-02-ai-development/README.md)

> Doel van de controle van opdrachten en configuratie: `azd 1.37.2` (november 2026). Containerbuilds en Azure-implementaties zijn niet uitgevoerd als onderdeel van deze controle.

## Inleiding

azd, de juiste taalruntime, Docker en de Azure CLI op elke computer installeren is een hele klus — en dit is de belangrijkste reden waarom een tutorial die 'op mijn computer werkt' bij iemand anders mislukt. Een **ontwikkelcontainer** lost dit op door je volledige toolchain in een bestand te beschrijven. Iedereen die het project opent in VS Code of GitHub Codespaces krijgt precies dezelfde omgeving, waarin azd al is geïnstalleerd. In deze les zie je hoe je er een toevoegt.

## Leerdoelen

Na deze les kun je:
- Uitleggen wat een ontwikkelcontainer is en waarom die handig is voor azd
- Een minimale `.devcontainer/devcontainer.json` aan een project toevoegen
- azd, de Azure CLI en Docker toevoegen via Dev Container *features*
- Het project openen in GitHub Codespaces of VS Code

## Leerresultaten

Na afloop van deze les kun je:
- Een `devcontainer.json` voor een azd-project maken
- azd en Azure-hulpmiddelen toevoegen zonder handmatige installatie
- Uitvoeren `azd up` vanuit een container of Codespace

---

## Wat is een ontwikkelcontainer?

Een ontwikkelcontainer is een op Docker gebaseerde ontwikkelomgeving die is gedefinieerd in een `.devcontainer/devcontainer.json` bestand in je repository. Wanneer je het project opent:

- **VS Code** (met de Dev Containers-extensie) bouwt de container en maakt er verbinding mee.
- **GitHub Codespaces** bouwt dezelfde container in de cloud en biedt je een browsergebaseerde editor.

Hoe dan ook krijgt elke bijdrager dezelfde hulpprogramma's — zonder problemen als 'heb je azd wel geïnstalleerd?'

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Stap 1: Maak het devcontainer-bestand

Maak `.devcontainer/devcontainer.json` in de hoofdmap van je project:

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

Dit doet elk onderdeel:

| Sleutel | Doel |
|-----|---------|
| `image` | Het basisbesturingssysteem voor de container |
| `features` | Vooraf gebouwde installatieprogramma's — hier: Azure CLI, **azd**, Docker en Node.js |
| `customizations.vscode.extensions` | Installeert automatisch de VS Code-extensies voor azd en Bicep |
| `forwardPorts` | Stelt de poort van je app beschikbaar in je browser |
| `postCreateCommand` | Wordt één keer uitgevoerd nadat de container is gebouwd (hier een snelle controle) |

> De featureversie (`azd:0`) en de geïnstalleerde CLI-versie zijn verschillend. Stel de `version` optie van de feature in op `"1.40.2"` om de CLI-versie vast te zetten; gebruik geen CLI-versie als feature-tag. Deze vastgezette versie is op 10 december 2026 bijgewerkt; de bovenstaande controle van november blijft historisch.

De repository van de cursus gebruikt de gepubliceerde Python 3.15/Debian Bookworm-ontwikkel
image en Node.js 26 LTS. De applicatie-images zijn afzonderlijk getest;
dit certificeert geen volledige Codespaces- of Dev Containers-featurebuild.

---

## Stap 2: Stem de feature af op de programmeertaal van je app

Vervang de `node` feature door de feature voor de taal die je app gebruikt:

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

Behoud `docker-in-docker` bij het lokaal bouwen van images. Een geconfigureerde externe ACR-build (`docker.remoteBuild: true`) is een alternatief; het type host vereist niet altijd lokale Docker.

---

## Stap 3: Open de omgeving

**In VS Code:**
1. Installeer de **Dev Containers-** extensie.
2. Open de projectmap.
3. Klik op **Opnieuw openen in container** wanneer daarom wordt gevraagd (of voer *Dev Containers: Opnieuw openen in container*).

**In GitHub Codespaces:**
1. Push de repository naar GitHub.
2. Klik op **Code → Codespaces → Codespace maken op main**.
3. Wacht tot de container is gebouwd — azd is klaar in de terminal.

Als de opdracht na het maken van de repository geen Python-pakketten kan downloaden vanwege
een TLS-handshakefout, controleer dan eerst je netwerk en de richtlijnen van je organisatie.
Als je de openbare Tsinghua PyPI-mirror vertrouwt en mag gebruiken, kun je
de opdracht één keer opnieuw proberen in de terminal van de container, zonder de containerconfiguratie te
wijzigen:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Hierdoor worden pakketverzoeken naar die externe mirror gestuurd en blijft de TLS-
verificatie ingeschakeld. Dit is een optionele oplossing, geen vereiste.

---

## Stap 4: Implementeer vanuit de container

azd is vooraf geïnstalleerd in de container, dus de normale workflow werkt direct:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Waarom `--use-device-code`?** In een externe container of Codespace is er geen lokale browser waarnaar je kunt worden doorgestuurd, dus aanmelden met een apparaatcode is de betrouwbare optie. Je plakt een code in een browsertabblad om het aanmelden te voltooien.

---

## Veelvoorkomende valkuilen

| Valkuil | Oplossing |
|---------|-----|
| `azd up` kan geen image bouwen | Voeg de `docker-in-docker` feature toe |
| Aanmelden via de browser blijft hangen in Codespaces | Gebruik `azd auth login --use-device-code` |
| Hulpmiddelen verschillen per teamlid | Zet de CLI-versie vast via de `version` optie van de azd-feature en zet de taalruntimes vast |
| App is niet bereikbaar in de browser | Voeg de poort toe aan `forwardPorts` |

---

## Samenvatting

- Met een ontwikkelcontainer is je azd-toolchain voor iedereen reproduceerbaar.
- Voeg azd, de Azure CLI en Docker toe via Dev Container *features*.
- Stem de taalfeature af op je app en behoud `docker-in-docker` voor containerhosts.
- Gebruik aanmelden met een apparaatcode wanneer je in Codespaces werkt.

---

## 🔗 Navigatie

| Richting | Bron |
|-----------|----------|
| **Vorige** | [Neem je eigen app mee](bring-your-own-app.md) |
| **Hoofdstukoverzicht** | [Hoofdstuk 1: Basis en snelle start](README.md) |
| **Volgend hoofdstuk** | [Hoofdstuk 2: AI-firstontwikkeling](../chapter-02-ai-development/README.md) |

## 📖 Gerelateerde bronnen

- [Installatie en configuratie](installation.md)
- [Spiekbriefje met opdrachten](../../resources/cheat-sheet.md)
- [Officiële specificatie van Dev Containers](https://containers.dev/)
- [azd Dev Container-feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->