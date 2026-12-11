# 7. Oppsummering og neste steg

> [!TIP]
> **DE VIKTIGSTE HOVEDPOENGENE ER**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. Dette har du oppnådd

Gratulerer! I denne workshopen har du fullført:

| Modul | Oppnåelse |
|:---|:---|
| **Modul 1** | Oppdaget Azure Developer CLI og valgt en AI-mal |
| **Modul 2** | Distribuert og validert en komplett løsning med AI-agenter |
| **Modul 3** | Brutt ned malen for å forstå arkitekturen |
| **Modul 4** | Utforsket `azure.yaml` konfigurasjon og livssykluskroker |
| **Modul 5** | Tilpasset malen til ditt eget scenario |
| **Modul 6** | Fjernet infrastrukturen på en trygg måte og administrert ressurser |

---

## 2. Viktige konsepter du har lært

### Azure Developer CLI (azd)
- `azd init` – Initialisere prosjekter fra maler
- `azd up` – Klargjøre og distribuere med én kommando
- `azd env` – Administrere miljøvariabler
- `azd down` – Rydde opp i ressurser på en trygg måte

### Strukturen til AZD-maler
- `azure.yaml` – Konfigurasjons- og distribusjonskroker
- `infra/` – Infrastruktur som kode med Bicep
- `src/` – Kildekode for applikasjoner
- `scripts/` – Skript for automatisering og oppsett

### Funksjoner i Microsoft Foundry
- AI Agent Service for intelligente assistenter
- File Search og Azure AI Search for kunnskapshenting
- Innebygd sporing, overvåking og evaluering
- Red teaming for validering av AI-sikkerhet

---

## 3. Fortsett læringsreisen

### Anbefalte neste steg

| Læringsløp | Ressurs | Tid |
|:---|:---|:---|
| **Fullfør kurset** | [AZD for Beginners-læreplanen](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | Lær i eget tempo |
| **Prøv en annen mal** | [Microsoft Foundry-maler](https://ai.azure.com/templates) | 1–2 timer |
| **Gå i dybden** | [Dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | Fortløpende |
| **Fellesskap** | [Azure Discord](https://aka.ms/foundry/discord) | Bli med i dag! |

### Foreslåtte maler å prøve videre

1. **[Kom i gang med AI-chat](https://github.com/Azure-Samples/get-started-with-ai-chat)** – Grunnleggende chat med dataene dine
2. **[Azure Search OpenAI-demo](https://github.com/Azure-Samples/azure-search-openai-demo)** – Avanserte RAG-mønstre
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** – Scenarier for detaljhandel i større virksomheter

---

## 4. Utfordring for workshopen

Klar til å teste ferdighetene dine? Prøv disse utfordringene:

| Utfordring | Beskrivelse | Vanskelighetsgrad |
|:---|:---|:---|
| **1. Scenario med flere agenter** | Distribuer og tilpass for en annen bransje (f.eks. helsevesen, finans) | ⭐⭐ |
| **2. Egendefinert kunnskapsbase** | Legg til dine egne datafiler og opprett en egendefinert søkeindeks | ⭐⭐⭐ |
| **3. Produksjonsdistribusjon** | Sett opp CI/CD med GitHub Actions ved hjelp av `azd pipeline config` | ⭐⭐⭐⭐ |

---

## 5. Del tilbakemeldingene dine

Tilbakemeldingene dine hjelper oss med å forbedre denne workshopen!

- **GitHub Issues**: [Legg ut tilbakemelding](https://github.com/microsoft/azd-for-beginners/issues) – merk med `Workshop`
- **Discord**: Bli med i [Microsoft Foundry Discord](https://aka.ms/foundry/discord) – legg ut i `#get-help`
- **Bidrag**: Hjelp oss med å forbedre workshopen ved å sende inn pull-forespørsler!

---

## Takk! 🎉

Takk for at du fullførte workshopen AZD for AI Developers. Vi håper denne erfaringen har gitt deg ferdighetene og selvtilliten du trenger for å bygge og distribuere AI-applikasjoner på Azure.

**Fortsett å bygge, fortsett å lære, og velkommen til Azure AI-utviklerfellesskapet!**

---

| | |
|:---|:---|
| **📚 Kursoversikt** | [AZD For Beginners](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 Dokumentasjon** | [Azure Developer CLI-dokumentasjon](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI-maler** | [Microsoft Foundry-maler](https://ai.azure.com/templates) |
| **💬 Fellesskap** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->