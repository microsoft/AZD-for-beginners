# Dev-containere og GitHub Codespaces for azd

**Kapittelnavigasjon:**
- **📚 Kursets startside**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 1 – Grunnlag og rask start
- **⬅️ Forrige**: [Ta med din egen app](bring-your-own-app.md)
- **🚀 Neste kapittel**: [Kapittel 2: AI-først-utvikling](../chapter-02-ai-development/README.md)

> Kommandoer og konfigurasjon gjennomgått: `azd 1.37.2` (November 2026). Containerbygging og Azure-distribusjoner ble ikke utført som en del av denne gjennomgangen.

## Introduksjon

Det er et ork å installere azd, riktig språkkjøremiljø, Docker og Azure CLI på hver maskin – og det er den viktigste grunnen til at en veiledning som «fungerer på maskinen min», ikke fungerer for andre. En **utviklingscontainer** løser dette ved å beskrive hele verktøykjeden din i en fil. Alle som åpner prosjektet i VS Code eller GitHub Codespaces, får nøyaktig det samme miljøet, med azd allerede installert. I denne leksjonen viser vi hvordan du legger til en slik.

## Læringsmål

Når du er ferdig med denne leksjonen, kan du:
- Forstå hva en utviklingscontainer er, og hvorfor den er nyttig med azd
- Legge til en minimal `.devcontainer/devcontainer.json` i et prosjekt
- Inkludere azd, Azure CLI og Docker via Dev Container-funksjoner *funksjoner*
- Åpne prosjektet i GitHub Codespaces eller VS Code

## Læringsutbytte

Når du har fullført denne leksjonen, kan du:
- Lage en `devcontainer.json` for et azd-prosjekt
- Legge til azd og Azure-verktøy uten manuell installasjon
- Kjøre `azd up` fra innsiden av en container eller et Codespace

---

## Hva er en utviklingscontainer?

En utviklingscontainer er et Docker-basert utviklingsmiljø som defineres av en `.devcontainer/devcontainer.json` fil i repositoriet ditt. Når du åpner prosjektet:

- **VS Code** (med utvidelsen Dev Containers) bygger containeren og kobler seg til den.
- **GitHub Codespaces** bygger den samme containeren i skyen og gir deg et nettleserbasert redigeringsprogram.

Uansett får alle som bidrar, de samme verktøyene – ingen feilsøking av typen «har du installert azd?»

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Trinn 1: Opprett devcontainer-filen

Opprett `.devcontainer/devcontainer.json` i roten av prosjektet ditt:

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

Dette gjør de ulike delene:

| Nøkkel | Formål |
|-----|---------|
| `image` | Basisoperativsystemet for containeren |
| `features` | Forhåndsbygde installasjonsprogrammer – her: Azure CLI, **azd**, Docker og Node.js |
| `customizations.vscode.extensions` | Installerer VS Code-utvidelsene azd og Bicep automatisk |
| `forwardPorts` | Gjør appens port tilgjengelig i nettleseren |
| `postCreateCommand` | Kjøres én gang etter at containeren er bygget (her: en rimelighetssjekk) |

> Funksjonsversjonen (`azd:0`) og den installerte CLI-versjonen er forskjellige. Sett funksjonens `version` alternativ til `"1.40.2"` for å låse CLI-versjonen; ikke bruk en CLI-versjon som funksjonstagg. Denne låste versjonen ble oppdatert 10. desember 2026; gjennomgangen fra november ovenfor er fortsatt historisk.

Kursrepositoriet bruker det publiserte utviklings/avbildet for Python 3.15 og Debian Bookworm
og Node.js 26 LTS. Applikasjonsavbildene ble testet separat;
dette bekrefter ikke at et fullstendig Codespaces- eller Dev Containers-funksjonsbygg fungerer.

---

## Trinn 2: Tilpass funksjonen til appens språk

Bytt ut `node` funksjonen med den som passer til appen din:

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

Behold `docker-in-docker` når du bygger avbilder lokalt. Et konfigurert eksternt ACR-bygg (`docker.remoteBuild: true`) er et alternativ; vertstypen alene krever ikke alltid lokal Docker.

---

## Trinn 3: Åpne den

**I VS Code:**
1. Installer **Dev Containers** -utvidelsen.
2. Åpne prosjektmappen.
3. Klikk på **Åpne på nytt i container** når du blir bedt om det (eller kjør *Dev Containers: Åpne på nytt i container*).

**I GitHub Codespaces:**
1. Push repositoriet til GitHub.
2. Klikk på **Code → Codespaces → Create codespace on main**.
3. Vent til containeren er bygget – azd er klart i terminalen.

Hvis kommandoen som kjøres etter opprettelsen av repositoriet, ikke kan laste ned Python-pakker på grunn
av en feil under TLS-håndtrykket, bør du først sjekke nettverket og organisasjonens retningslinjer.
Hvis du stoler på og har tillatelse til å bruke det offentlige PyPI-speilet ved Tsinghua, kan du
prøve kommandoen på nytt én gang i containerterminalen uten å endre containerens
konfigurasjon:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Dette sender pakkeforespørsler til dette tredjepartsspeilet og beholder TLS-
verifisering aktivert. Dette er en valgfri midlertidig løsning, ikke et krav.

---

## Trinn 4: Distribuer fra innsiden av containeren

azd er forhåndsinstallert i containeren, så den vanlige arbeidsflyten fungerer som den skal:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Hvorfor `--use-device-code`?** I en ekstern container eller et Codespace finnes det ingen lokal nettleser å omdirigere til, så pålogging med enhetskode er den pålitelige metoden. Du limer inn en kode i en nettleserfane for å fullføre påloggingen.

---

## Vanlige problemer

| Problem | Løsning |
|---------|-----|
| `azd up` kan ikke bygge et avbilde | Legg til `docker-in-docker` funksjonen |
| Pålogging i nettleseren henger i Codespaces | Bruk `azd auth login --use-device-code` |
| Verktøyene er ulike mellom teammedlemmer | Lås CLI-versjonen gjennom azd-funksjonens `version` alternativ, og lås versjonene av språkkjøremiljøene |
| Appen er ikke tilgjengelig i nettleseren | Legg porten til i `forwardPorts` |

---

## Oppsummering

- En utviklingscontainer gjør azd-verktøykjeden reproduserbar for alle.
- Legg til azd, Azure CLI og Docker gjennom Dev Container *funksjoner*.
- Tilpass språkfunksjonen til appen din, og behold `docker-in-docker` for containerverter.
- Bruk pålogging med enhetskode når du kjører i Codespaces.

---

## 🔗 Navigasjon

| Retning | Ressurs |
|-----------|----------|
| **Forrige** | [Ta med din egen app](bring-your-own-app.md) |
| **Kapitlets startside** | [Kapittel 1: Grunnlag og rask start](README.md) |
| **Neste kapittel** | [Kapittel 2: AI-først-utvikling](../chapter-02-ai-development/README.md) |

## 📖 Relaterte ressurser

- [Installasjon og oppsett](installation.md)
- [Hurtigreferanse for kommandoer](../../resources/cheat-sheet.md)
- [Den offisielle Dev Containers-spesifikasjonen](https://containers.dev/)
- [azd Dev Container-funksjonen](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->