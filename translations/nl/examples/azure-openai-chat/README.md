# Wachtwoordloze Azure OpenAI-chat

Dit tussentijdse voorbeeld maakt een **speciaal Microsoft Foundry-account, project,
en modelimplementatie**, en voert vervolgens lokaal op uw machine een Python-chat-CLI uit. Het gebruikt
aanmelding via Microsoft Entra en de OpenAI **v1 Responses API**. Er is geen API-sleutel, wachtwoord,
Key Vault-geheim of gehoste chattoepassing nodig.

De standaard is `gpt-6.1-sol`, versie `2026-09-29`, `GlobalStandard`, capaciteit 10.
De Azure-modelcatalogus vermeldde deze versie als `GenerallyAvailable` in East US 2
op 10 december 2026. Beschikbaarheid en quota zijn afhankelijk van uw abonnement. Controleer
de huidige catalogus en [richtlijnen voor de levenscyclus van modellen](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
voordat u implementeert; selecteer geen verouderde of buiten gebruik gestelde versies.

## Wat je leert

- Richt een geïsoleerd Foundry-project en -model in met azd/Bicep.
- Verleen de aangemelde identiteit `Cognitive Services OpenAI User` toegang.
- Gebruik automatische tokenvernieuwing zonder inloggegevens in de toepassing op te slaan.
- Bewaar de gespreksgeschiedenis lokaal en interpreteer het gebruik zonder kosten te verzinnen.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Vereisten

Gebruik de huidige stabiele [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(laatst gecontroleerde versie: **1.40.2**), Azure CLI en Python **3.11+**. Het account dat
de implementatie uitvoert, moet bevoegd zijn om Foundry-resources, modelimplementaties en
roltoewijzingen aan te maken. Voor inferentie wordt de aangemelde identiteit gebruikt, niet uitsluitend op basis van resourcebeheer
machtigingen.

```bash
azd auth login
az login
azd version
az version
```

Selecteer het beoogde abonnement voor elk hulpmiddel. Kopieer geen tokens of account
gegevens naar broncode, screenshots, probleemrapporten of PR-beschrijvingen.

## Inrichten en uitvoeren

Initialiseer vanuit de hoofdmap van de repository de omgeving van het voorbeeld:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Controleer de wijzigingen aan resources en roltoewijzingen voordat u accepteert. Er zijn geen
applicatieservices in `azure.yaml`; `azd provision` maakt de infrastructuur aan.
Het project heet `chat-learning` binnen het nieuw aangemaakte account.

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

Verwacht: de modelnaam en tokenlimiet verschijnen, gevolgd door `You:`. Vraag om een
korte begroeting. Een geslaagd antwoord bevat tekst en een niet-nul tokenaantal.
De SDK gebruikt `DefaultAzureCredential` en vernieuwt tokens automatisch.
Lokale sleutelverificatie is uitgeschakeld voor het account.

Opdrachten: `stats`, `clear`, en `quit`/`exit`. `clear` verwijdert de gespreksgeschiedenis
maar behoudt de gebruikstotalen van de sessie. Verzoeken stellen `store=False`; de applicatie
bewaart de geschiedenis alleen in het geheugen. Dit garandeert niet dat er aan de kant van de dienst geen
logging of bewaring plaatsvindt: raadpleeg het beleid van uw dienst voor gegevensverwerking.

## Configuratie en kosten

| Runtimevariabele | Betekenis |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Vereist HTTPS-resource-eindpunt, zonder API-pad |
| `AZURE_OPENAI_MODEL` | Implementatienaam; standaard `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Uitvoerbudget inclusief redenering; standaard 4096, bereik 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Optioneel tarief in USD per 1.000 invoertokens |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Optioneel tarief in USD per 1.000 uitvoertokens |

Configureer **beide** prijzen of geen van beide. Zonder deze waarden meldt de CLI `not configured`,
geen misleidende schatting van nul dollar. Tarieven worden nooit afgeleid van de implementatie
naam. Bij geconfigureerde schattingen wordt geen rekening gehouden met kortingen op gecachte invoer, SKU-/regio
verschillen, herhaalpogingen of belastingen; controleer [de actuele prijzen](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Als u een ander huidig model wilt selecteren, wijzigt u `openAIModelName`, `openAIModelVersion`,
en `openAICapacity` in `infra/main.bicep`, controleer de levenscyclus van de catalogus/SKU/quotum en
Richt opnieuw in. Een runtime-modelvariabele selecteert alleen een bestaande implementatie.
Het voorbeeld laat temperatuur bewust weg, omdat die niet door elk
redeneringsmodel wordt ondersteund. Het gebruikt `max_output_tokens` in plaats van de verouderde `max_tokens`.

## Verifiëren en problemen oplossen

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Dit zijn gesimuleerde regressietests, geen bewijs van cloudinferentie. Verifieer live inferentie
door de CLI uit te voeren nadat de provisioning is voltooid. Test het contextgeheugen door het te vragen iets te onthouden
`cedar`, en vraag daarna welk woord je hebt opgegeven. De exacte bewoording van het model varieert.

- **403:** controleer de aangemelde tenant en `Cognitive Services OpenAI User` rol;
  het kan enkele minuten duren voordat nieuwe roltoewijzingen zijn doorgevoerd.
- **404:** controleer het endpoint, de implementatienaam, de modelstatus en de geselecteerde omgeving.
- **429:** wacht en controleer het regionale quotum. Mislukte beurten worden niet opgenomen in de lokale geschiedenis.
- **Onvolledig antwoord:** verhoog het budget voor uitvoertokens of controleer de contentfilters.
- **Lang gesprek:** gebruik `clear`; het voorbeeld kort de context niet in.

Publieke endpoints zijn ingeschakeld om te leren. Voeg applicatieauthenticatie en netwerk
controles, evaluatie, monitoring en persistentie toe voordat je een gehoste service bouwt.
Dit project implementeert geen agents, automatische failover of productieversteviging.

## Opschonen

Bekijk in deze voorbeeldmap de exacte resources voordat u bevestigt:

```bash
azd down
```

**Migratie:** oudere revisies maakten een OpenAI-account op basis van API-sleutels en Key
Vault. Deze revisie maakt een ander, wachtwoordloos account/projecttopologie.
Gebruik een **nieuwe omgeving**, en controleer en verwijder vervolgens afzonderlijk elke oude omgeving;
een incrementele herimplementatie verwijdert niet automatisch de oude kluis/geheimen.

[v1-API en authenticatie](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Voorbeeldenindex](../README.md) · [Startpagina van de cursus](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->