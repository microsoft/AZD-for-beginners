# Adgangskodefri Azure OpenAI-chat

Dette mellemliggende eksempel opretter en **dedikeret Microsoft Foundry-konto, et projekt,
og en modelimplementering**, og kører derefter en Python-chat-CLI på din maskine. Den bruger
Microsoft Entra-logon og OpenAI's **v1 Responses API**. Der er ikke brug for nogen API-nøgle, adgangskode,
Key Vault-hemmelighed eller hostet chatprogram.

Standardindstillingen er `gpt-6.1-sol`, version `2026-09-29`, `GlobalStandard`, kapacitet 10.
Azure-modelkataloget angav denne version som `GenerallyAvailable` i East US 2
den 10. december 2026. Tilgængelighed og kvoter afhænger af dit abonnement. Tjek
det aktuelle katalog og [vejledningen om modellens livscyklus](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
før implementering; vælg ikke forældede eller udfasede versioner.

## Det lærer du

- Klargør et isoleret Foundry-projekt og en model med azd/Bicep.
- Giv den indloggede identitet `Cognitive Services OpenAI User` adgang.
- Brug automatisk tokenopdatering uden at gemme legitimationsoplysninger i applikationen.
- Bevar samtalehistorikken lokalt, og fortolk forbruget uden at opfinde omkostninger.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Forudsætninger

Brug den seneste stabile [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(kontrolleret version: **1.40.2**), Azure CLI og Python **3.11+**. Kontoen, der udfører
udrulningen, skal have tilladelse til at oprette Foundry-ressourcer, modeludrulninger og
rolletildelinger. Inferens bruger den indloggede identitet, ikke kun tilladelser til ressourcestyring
alene.

```bash
azd auth login
az login
azd version
az version
```

Vælg det tilsigtede abonnement for hvert værktøj. Kopiér ikke tokens eller konto
oplysninger ind i kildekode, skærmbilleder, fejlrapporter eller PR-beskrivelser.

## Klargør og kør

Fra repositoryets rod skal du initialisere eksempelmiljøet:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Gennemgå ændringerne af ressourcer og rolletildelinger, før du accepterer. Der er ingen
applikationstjenester i `azure.yaml`; `azd provision` opretter infrastrukturen.
Projektet hedder `chat-learning` i den nyoprettede konto.

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

Forventet: modelnavnet og tokenbegrænsningen vises, efterfulgt af `You:`. Bed om en
kort hilsen. Et vellykket svar indeholder tekst og et tokenantal, der ikke er nul.
SDK'et bruger `DefaultAzureCredential` og opdaterer automatisk tokens.
Lokal nøglebaseret godkendelse er deaktiveret på kontoen.

Kommandoer: `stats`, `clear`, og `quit`/`exit`. `clear` fjerner samtalehistorikken
men bevarer sessionens samlede forbrugstal. Anmodninger angiver `store=False`; applikationen
gemmer kun historikken i hukommelsen. Dette garanterer ikke, at tjenesten ikke
logger eller opbevarer data: gennemgå tjenestens politikker for datahåndtering.

## Konfiguration og omkostninger

| Køretidsvariabel | Betydning |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Påkrævet HTTPS-ressourceendepunkt uden en API-sti |
| `AZURE_OPENAI_MODEL` | Implementeringsnavn; standardværdi `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Outputbudget inklusive ræsonnering; standardværdi 4096, interval 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Valgfri USD-pris pr. 1.000 inputtokens |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Valgfri USD-pris pr. 1.000 outputtokens |

Angiv **begge** priser eller ingen af dem. Uden dem rapporterer CLI'en `not configured`,
ikke et vildledende estimat på nul kroner. Satser udledes aldrig af et implementerings-
navn. Konfigurerede estimater tager ikke højde for rabatter på cachelagrede input, SKU-/regions-
forskelle, gentagne forsøg eller skatter; kontrollér [aktuelle priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Hvis du vil vælge en anden aktuel model, skal du ændre `openAIModelName`, `openAIModelVersion`,
og `openAICapacity` i `infra/main.bicep`, kontrollér katalogets livscyklus/SKU/kvote, og
genprovisionér. En runtime-modelvariabel vælger kun en eksisterende udrulning.
Eksemplet udelader bevidst temperatur, som ikke understøttes af alle
ræsonneringsmodel. Den bruger `max_output_tokens` i stedet for ældre `max_tokens`.

## Verificér og fejlsøg

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Dette er mockede regressionstests, ikke bevis på cloud-inferens. Bekræft liveinferens
ved at køre CLI'en efter klargøring. Test konteksten ved at bede den huske
`cedar`, og spørg derefter, hvilket ord du angav. Den præcise formulering fra modellen varierer.

- **403:** kontrollér den tenant, du er logget ind på, og `Cognitive Services OpenAI User` rolle;
  nye rolletildelinger kan tage flere minutter at slå igennem.
- **404:** kontrollér endpointet, deploymentnavnet, modellens status og det valgte miljø.
- **429:** vent, og kontrollér den regionale kvote. Mislykkede ture gemmes ikke i den lokale historik.
- **ufuldstændigt svar:** forøg budgettet for outputtokens, eller undersøg indholdsfiltrene.
- **lang samtale:** brug `clear`; eksemplet afkorter ikke konteksten.

Offentlige endpoints er aktiveret til læringsformål. Tilføj applikationsgodkendelse, netværks
kontroller, evaluering, overvågning og vedvarende lagring, før du bygger en hostet tjeneste.
Dette projekt udruller ikke agenter, automatisk failover eller produktionshærdning.

## Oprydning

Gennemgå de præcise ressourcer i dette eksempelkatalog, før du bekræfter:

```bash
azd down
```

**Migrering:** ældre revisioner oprettede en OpenAI-konto baseret på API-nøgle og Key
Vault. Denne revision opretter en anden, adgangskodefri konto/projekttopologi.
Brug et **nyt miljø**, og gennemgå derefter separat og fjern eventuelle gamle miljøer;
en trinvis genudrulning sletter ikke automatisk den gamle vault/hemmeligheder.

[v1 API og autentificering](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Eksempeloversigt](../README.md) · [Kursets startside](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->