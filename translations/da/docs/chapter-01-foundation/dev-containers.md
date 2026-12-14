# Dev-containere og GitHub Codespaces til azd

**Navigation i kapitlet:**
- **📚 Kursusoversigt**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 1 – Grundlag og hurtig start
- **⬅️ Forrige**: [Medbring din egen app](bring-your-own-app.md)
- **🚀 Næste kapitel**: [Kapitel 2: AI-først-udvikling](../chapter-02-ai-development/README.md)

> Mål for gennemgang af kommandoer og konfiguration: `azd 1.37.2` (November 2026). Container-builds og Azure-implementeringer blev ikke udført som en del af denne gennemgang.

## Introduktion

Det er besværligt at installere azd, det rette sprogmiljø, Docker og Azure CLI på hver eneste maskine – og det er den hyppigste årsag til, at en vejledning, der »virker på min maskine«, ikke virker for andre. En **dev-container** løser dette ved at beskrive hele værktøjskæden i en fil. Alle, der åbner projektet i VS Code eller GitHub Codespaces, får præcis det samme miljø med azd allerede installeret. I denne lektion viser vi, hvordan du tilføjer en.

## Læringsmål

Når du har gennemført lektionen, kan du:
- Forstå, hvad en dev-container er, og hvorfor den er nyttig med azd
- Føje en enkel `.devcontainer/devcontainer.json` til et projekt
- Medtage azd, Azure CLI og Docker via Dev Container *funktioner*
- Åbne projektet i GitHub Codespaces eller VS Code

## Læringsudbytte

Når du har gennemført lektionen, kan du:
- Oprette en `devcontainer.json` til et azd-projekt
- Tilføje azd og Azure-værktøjer uden manuel installation
- Køre `azd up` fra en container eller et Codespace

---

## Hvad er en dev-container?

En dev-container er et Docker-baseret udviklingsmiljø, der er defineret af en `.devcontainer/devcontainer.json` fil i dit repository. Når du åbner projektet:

- **VS Code** (med Dev Containers-udvidelsen) bygger containeren og tilknytter den.
- **GitHub Codespaces** bygger den samme container i skyen og giver dig en browserbaseret editor.

Uanset hvad får alle bidragydere de samme værktøjer – uden fejlsøgning af typen »har du installeret azd?«.

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## Trin 1: Opret devcontainer-filen

Opret `.devcontainer/devcontainer.json` i roden af dit projekt:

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

Dette gør de enkelte dele:

| Nøgle | Formål |
|-----|---------|
| `image` | Containerens basisoperativsystem |
| `features` | Forudbyggede installationsprogrammer – her: Azure CLI, **azd**, Docker og Node.js |
| `customizations.vscode.extensions` | Installerer automatisk azd- og Bicep-udvidelserne til VS Code |
| `forwardPorts` | Gør appens port tilgængelig i din browser |
| `postCreateCommand` | Køres én gang, efter at containeren er bygget (her en kontrol af, at alt fungerer) |

> Funktionsversionen (`azd:0`) og den installerede CLI-version er forskellige. Indstil funktionens `version` indstilling til `"1.40.2"` for at fastlåse CLI-versionen; brug ikke en CLI-version som funktionsmærke. Denne fastlåsning blev opdateret den 10. december 2026; gennemgangen fra november ovenfor er stadig historisk.

Kursus-repositoryet bruger det publicerede Python 3.15/Debian Bookworm-udviklings
image og Node.js 26 LTS. Applikationsimages blev afprøvet separat;
dette bekræfter ikke, at et komplet Codespaces- eller Dev Containers-funktionsbuild fungerer.

---

## Trin 2: Tilpas funktionen til appens sprog

Udskift `node` funktionen med den, der passer til appen:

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

Behold `docker-in-docker` ved lokal bygning af images. En konfigureret ekstern ACR-build (`docker.remoteBuild: true`) er et alternativ; værtsmiljøtypen alene kræver ikke altid lokal Docker.

---

## Trin 3: Åbn den

**I VS Code:**
1. Installer **Dev Containers** udvidelsen.
2. Åbn projektmappen.
3. Klik på **Genåbn i container** når du bliver bedt om det (eller kør *Dev Containers: Reopen in Container*).

**I GitHub Codespaces:**
1. Push repositoryet til GitHub.
2. Klik på **Code → Codespaces → Create codespace on main**.
3. Vent på, at containeren bygges – azd er klar i terminalen.

Hvis repositoryets kommando efter oprettelse ikke kan hente Python-pakker på grund af
en fejl i TLS-handtrykket, skal du først kontrollere dit netværk og følge organisationens vejledning.
Hvis du har tillid til og har tilladelse til at bruge det offentlige Tsinghua PyPI-spejl, kan du
prøve kommandoen igen én gang i containerterminalen uden at ændre containerens
konfiguration:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

Dette sender pakkeforespørgsler til dette tredjepartsspejl og beholder TLS-
verificering aktiveret. Det er en valgfri løsning og ikke et krav.

---

## Trin 4: Implementer fra containeren

azd er allerede installeret i containeren, så den normale arbejdsgang fungerer uden videre:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **Hvorfor `--use-device-code`?** I en fjerncontainer eller et Codespace er der ingen lokal browser at omdirigere til, så login med en enhedskode er den pålidelige løsning. Du skal indsætte en kode i en browserfane for at fuldføre login.

---

## Almindelige faldgruber

| Problem | Løsning |
|---------|-----|
| `azd up` kan ikke bygge et image | Tilføj `docker-in-docker` funktionen |
| Browserlogin hænger i Codespaces | Brug `azd auth login --use-device-code` |
| Værktøjerne er forskellige fra teammedlem til teammedlem | Fastlås CLI-versionen via azd-funktionens `version` indstilling, og fastlås sprogmiljøernes versioner |
| Appen kan ikke nås i browseren | Føj porten til `forwardPorts` |

---

## Opsummering

- En dev-container gør azd-værktøjskæden reproducerbar for alle.
- Tilføj azd, Azure CLI og Docker via Dev Container *funktioner*.
- Tilpas sprogfunktionen til appen, og behold `docker-in-docker` til containerværter.
- Brug login med enhedskode, når du arbejder i Codespaces.

---

## 🔗 Navigation

| Retning | Ressource |
|-----------|----------|
| **Forrige** | [Medbring din egen app](bring-your-own-app.md) |
| **Kursusoversigt** | [Kapitel 1: Grundlag og hurtig start](README.md) |
| **Næste kapitel** | [Kapitel 2: AI-først-udvikling](../chapter-02-ai-development/README.md) |

## 📖 Relaterede ressourcer

- [Installation og opsætning](installation.md)
- [Kommandooversigt](../../resources/cheat-sheet.md)
- [Den officielle specifikation for Dev Containers](https://containers.dev/)
- [azd Dev Container-funktion](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->