# Lösenordsfri Azure OpenAI-chatt

Det här exemplet på mellannivå skapar ett **dedikerat Microsoft Foundry-konto, projekt,
och modelldistribution**, och kör sedan en Pythonbaserad chatt-CLI på din dator. Det använder
Microsoft Entra-inloggning och OpenAI:s **v1 Responses API**. Ingen API-nyckel, inget lösenord,
ingen Key Vault-hemlighet eller hostad chattapplikation behövs.

Standardvärdet är `gpt-6.1-sol`, version `2026-09-29`, `GlobalStandard`, kapacitet 10.
Azure-modellkatalogen angav den här versionen som `GenerallyAvailable` i East US 2
den 10 december 2026. Tillgänglighet och kvoter beror på din prenumeration. Kontrollera
den aktuella katalogen och [vägledning om modellens livscykel](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
innan distribution; välj inte föråldrade eller avvecklade versioner.

## Det här får du lära dig

- Skapa ett isolerat Foundry-projekt och en modell med azd/Bicep.
- Ge den inloggade identiteten `Cognitive Services OpenAI User` åtkomst.
- Använd automatisk tokenförnyelse utan att spara autentiseringsuppgifter i programmet.
- Behåll konversationshistoriken lokalt och tolka användningen utan att hitta på kostnader.

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## Förutsättningar

Använd den aktuella stabila versionen av [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(version kontrollerad: **1.40.2**), Azure CLI och Python **3.11+**. Kontot som utför
distributionen måste ha behörighet att skapa Foundry-resurser, modelldistributioner och
rolltilldelningar. Inferens använder den inloggade identiteten, inte enbart behörigheter för resurshantering
.

```bash
azd auth login
az login
azd version
az version
```

Välj den avsedda prenumerationen för varje verktyg. Kopiera inte token eller kontouppgifter
till källkod, skärmbilder, felrapporter eller PR-beskrivningar.

## Tillhandahåll och kör

Initiera exempelprojektets miljö från lagringsplatsens rot:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

Granska ändringarna av resursen och rolltilldelningen innan du godkänner. Det finns inga
programtjänster i `azure.yaml`; `azd provision` skapar infrastrukturen.
Projektet heter `chat-learning` i det nyligen skapade kontot.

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

Förväntat: modellnamnet och tokenbegränsningen visas, följt av `You:`. Be om en
kort hälsning. Ett lyckat svar innehåller text och ett tokenantal som inte är noll.
SDK:t använder `DefaultAzureCredential` och uppdaterar automatiskt token.
Lokal nyckelautentisering är inaktiverad för kontot.

Kommandon: `stats`, `clear`, och `quit`/`exit`. `clear` tar bort konversationshistoriken
men bevarar sessionens användningssummor. Begäranden anger `store=False`; programmet
behåller historiken endast i minnet. Detta garanterar inte att tjänsten har noll
loggning eller lagring: granska tjänstens policyer för datahantering.

## Konfiguration och kostnader

| Körningsvariabel | Betydelse |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | Obligatorisk HTTPS-resursslutpunkt, utan API-sökväg |
| `AZURE_OPENAI_MODEL` | Distributionsnamn; standardvärde `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | Utdatagräns inklusive resonemang; standardvärde 4096, intervall 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | Valfri USD-taxa per 1 000 inmatningstoken |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | Valfri USD-taxa per 1 000 utdataoken |

Ange **båda** priserna eller ingetdera. Utan dem rapporterar CLI:t `not configured`,
inte en missvisande uppskattning på noll dollar. Priser härleds aldrig från driftsättningens
namn. Konfigurerade uppskattningar tar inte hänsyn till rabatter för cachad indata, SKU-/region
-skillnader, återförsök eller skatter; kontrollera [aktuella priser](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

Om du vill välja en annan aktuell modell ändrar du `openAIModelName`, `openAIModelVersion`,
och `openAICapacity` i `infra/main.bicep`kontrollerar katalogens livscykel/SKU/kvot
etablerar på nytt. En modellvariabel vid körning väljer bara en befintlig distribution.
Exemplet utelämnar avsiktligt temperatur, som inte stöds av alla
resonemangsmodeller. Den använder `max_output_tokens` i stället för den äldre `max_tokens`.

## Verifiera och felsök

```bash
python -m unittest discover -s tests -p "test_*.py"
```

Det här är simulerade regressionstester, inte bevis på inferens i molnet. Verifiera inferens i realtid
genom att köra CLI:t efter provisioneringen. Testa kontexten genom att be det komma ihåg
`cedar`, och fråga sedan vilket ord du angav. Den exakta formuleringen från modellen varierar.

- **403:** kontrollera den inloggade klientorganisationen och `Cognitive Services OpenAI User` rollen;
  det kan ta flera minuter innan nya rolltilldelningar börjar gälla.
- **404:** kontrollera slutpunkten, distributionsnamnet, modellens status och den valda miljön.
- **429:** vänta och kontrollera den regionala kvoten. Misslyckade turer läggs inte till i den lokala historiken.
- **Ofullständigt svar:** höj gränsen för utdatapolletter eller granska innehållsfiltren.
- **Lång konversation:** använd `clear`; exemplet kortar inte kontexten.

Publika slutpunkter är aktiverade för inlärning. Lägg till autentisering för applikationen, nätverks-
kontroller, utvärdering, övervakning och beständig lagring innan du bygger en hostad tjänst.
Det här projektet distribuerar inte agenter, automatisk redundansväxling eller produktionshärdning.

## Rensa upp

Granska de exakta resurserna i den här exempelkatalogen innan du bekräftar:

```bash
azd down
```

**Migrering:** äldre versioner skapade ett OpenAI-konto baserat på API-nyckel och Key
Vault. Den här versionen skapar en annan, lösenordslös konto-/och projektstruktur.
Använd en **ny miljö**, granska och ta bort eventuella gamla miljöer separat;
en inkrementell omdistribution tar inte automatiskt bort det gamla valvets/hemligheter.

[v1-API och autentisering](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [Exempelöversikt](../README.md) · [Kursens startsida](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->