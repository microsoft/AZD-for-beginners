# Passordløs Azure OpenAI-chat

Dette mellomliggende eksempelet oppretter en **dedikert Microsoft Foundry-konto, et prosjekt,
og en modelldistribusjon**, og kjører deretter en Python-chat-CLI på maskinen din. Den bruker
Microsoft Entra-pålogging og OpenAI **v1 Responses API**. Ingen API-nøkkel, passord,
Key Vault-hemmelighet eller vertsbasert chatapplikasjon er nødvendig.

Standardverdien er `gpt-6.1-sol`, versjon `2026-09-29`, `GlobalStandard`, kapasitet 10.
Azure-modellkatalogen rapporterte denne versjonen som `GenerallyAvailable` i East US 2
10. desember 2026. Tilgjengelighet og kvoter avhenger av abonnementet ditt. Sjekk
den gjeldende katalogen og [veiledningen for modellens livssyklus](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
før distribusjon; ikke velg utdaterte eller utgåtte versjoner.

## Dette vil du lære

- Klargjør et isolert Foundry-prosjekt og en modell med azd/Bicep.
- Gi den påloggede identiteten `Cognitive Services OpenAI User` tilgang.
- Bruk automatisk tokenoppdatering uten å lagre legitimasjon i programmet.
- Behold samtalehistorikken lokalt, og tolk bruken uten å finne på kostnader.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Forutsetninger

Bruk den nyeste stabile [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(versjon kontrollert: **1.40.2**), Azure CLI og Python **3.11+**. Kontoen som utfører
distribusjonen må ha tillatelse til å opprette Foundry-ressurser, modelldistribusjoner og
rolletilordninger. Inferens bruker den påloggede identiteten, ikke bare tilgang til ressursadministrasjon
tillatelser.

```bash
azd auth login
az login
azd version
az version
```

Velg det tiltenkte abonnementet for hvert verktøy. Ikke kopier tokens eller konto
detaljer inn i kildekode, skjermbilder, feilrapporter eller PR-beskrivelser.

## Klargjør og kjør

Fra rotkatalogen i repositoriet initialiserer du miljøet for eksempelet:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Gå gjennom endringene i ressursene og rolletildelingene før du godtar. Det finnes ingen
applikasjonstjenester i `azure.yaml`; `azd provision` oppretter infrastrukturen.
Prosjektet heter `chat-learning` i den nyopprettede kontoen.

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

Forventet: modellnavnet og tokenbegrensningen vises, etterfulgt av `You:`. Be om en
kort hilsen. Et vellykket svar inneholder tekst og et tokenantall som ikke er null.
SDK-et bruker `DefaultAzureCredential` og oppdaterer automatisk tokenene.
Autentisering med lokal nøkkel er deaktivert på kontoen.

Kommandoer: `stats`, `clear`, og `quit`/`exit`. `clear` fjerner samtalehistorikken
men bevarer øktens bruksstatistikk. Forespørsler angir `store=False`; programmet
beholder historikken sin bare i minnet. Dette er ingen garanti for at tjenesten ikke kommer til å
logge eller oppbevare data: se gjennom tjenestens retningslinjer for datahåndtering.

## Konfigurasjon og kostnader

| Kjøretidsvariabel | Betydning |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Påkrevd HTTPS-ressursendepunkt, uten en API-bane |
| `AZURE_OPENAI_MODEL` | Distribusjonsnavn; standardverdi `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Utdatareserve inkludert resonnering; standardverdi 4096, område 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Valgfri USD-sats per 1 000 inndatatokener |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Valgfri USD-sats per 1 000 utdatatokener |

Angi **begge** priser eller ingen av dem. Uten dem rapporterer CLI-en `not configured`,
ikke et misvisende estimat på null dollar. Satser utledes aldri fra en distribusjons-
navn. Konfigurerte estimater tar ikke hensyn til rabatter for hurtigbufret inndata, SKU-/region
forskjeller, nye forsøk eller avgifter; kontroller [gjeldende priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

For å velge en annen gjeldende modell endrer du `openAIModelName`, `openAIModelVersion`,
og `openAICapacity` i `infra/main.bicep`kontrollerer du katalogens livssyklus/SKU/kvote, og
klargjør på nytt. En modellvariabel ved kjøretid velger bare en eksisterende distribusjon.
Eksempelet utelater med hensikt temperatur, som ikke støttes av alle
resonneringsmodell. Den bruker `max_output_tokens` i stedet for den eldre `max_tokens`.

## Verifiser og feilsøk

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Dette er mockede regresjonstester, ikke bevis på skybasert inferens. Verifiser inferens i sanntid
ved å kjøre CLI-en etter klargjøring. Test konteksten ved å be den huske
`cedar`, og spør deretter hvilket ord du oppga. Den nøyaktige formuleringen fra modellen varierer.

- **403:** kontroller den påloggede leieren og `Cognitive Services OpenAI User` rollen;
  nye rolletildelinger kan ta flere minutter før de trer i kraft.
- **404:** kontroller endepunktet, distribusjonsnavnet, modellstatusen og det valgte miljøet.
- **429:** vent og kontroller den regionale kvoten. Mislykkede turer lagres ikke i den lokale historikken.
- **Ufullstendig svar:** øk budsjettet for utdatatokener eller undersøk innholdsfiltrene.
- **Lang samtale:** bruk `clear`; eksempelet forkorter ikke konteksten.

Offentlige endepunkter er aktivert for læring. Legg til autentisering av applikasjonen, nettverks
kontroller, evaluering, overvåking og persistens før du bygger en driftet tjeneste.
Dette prosjektet distribuerer ikke agenter, automatisk failover eller produksjonsherding.

## Opprydding

Gå gjennom de nøyaktige ressursene i denne eksempelkatalogen før du bekrefter:

```bash
azd down
```

**Migrering:** eldre revisjoner opprettet en OpenAI-konto basert på API-nøkkel og Key
Vault. Denne revisjonen oppretter en annen, passordløs konto/prosjekttopologi.
Bruk et **nytt miljø**, og gå deretter separat gjennom og fjern eventuelle gamle miljøer;
en inkrementell ny utrulling sletter ikke automatisk det gamle hvelvet/hemmeligheter.

[v1 API og autentisering](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Eksempeloversikt](../README.md) · [Kursforside](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->