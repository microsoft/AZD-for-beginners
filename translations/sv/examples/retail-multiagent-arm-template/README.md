# Retail Multi-Agent Infrastructure Scaffold

**Avancerat arkitektur-exempel — inte en fungerande multi-agent applikation.**

[Kurshem](../../README.md) ·
[Kapitel 5](../../docs/chapter-05-multi-agent/README.md) ·
[Arkitekturplan](../retail-scenario.md)

## Vad detta distribuerar

Den här katalogen innehåller en ARM-mall, parametrar och ett Bash-distributionsskript.
Det finns **ingen `azure.yaml` eller retail-applikationskod**.

| Resurs | Faktiskt tillstånd efter etablering |
|---|---|
| Primärt Azure OpenAI-konto | `chat` distribution med `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard` |
| Sekundärt OpenAI-konto (valfritt) | `inventory` distribution, modell `gpt-5.4-mini` version `2026-03-17`, `GlobalStandard` |
| Inbäddningskonto (valfritt) | `embedding` distribution, `text-embedding-3-small` version `1`, `GlobalStandard`; ingen indexeringspipeline |
| Graderingskonto för OpenAI | `grader` distribution, modell `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard`; ingen utvärderare |
| AI Search | Tom tjänst; inget index eller några dokument |
| Lagring | Tomt `documents` och `uploads` blobbehållare |
| Cosmos DB | Serverless-konto, `chathistory` databas, `conversations` container partitionerad efter `/userId`, TTL för objekt på 30 dagar |
| Container Apps | Router och frontend kör båda `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` på port 80 |
| Key Vault (valfritt) | Tomt RBAC-aktiverat valv; **inga hemligheter eller rolltilldelningar** |
| Application Insights / Log Analytics (valfritt) | Resurs- och miljölogginsamling; ingen anpassad appinstrumentering, inga aviseringar eller instrumentpaneler |
| Document Intelligence | S0-konto; inget arbetsflöde för dokumentbearbetning |

Legacy Bing Search v7 togs ur bruk den 11 augusti 2025 och **provisioneras inte**.
Ingen ersättande web-grounding integration är implementerad.

**Ingår inte:** kund-/inventarieagenter, router `/chat` API, frontend chatt-UI,
sökschema eller inmatningsskript, Azure Container Registry, privata endpoints,
hanterade identiteter, RBAC-tilldelningar, automatisk failover, Front Door, red-team
skanner, utvärderings-CLI, autentisering eller CI/CD.

Ett ARM-succémeddelande bekräftar endast resursprovisionering. Det intygar inte
applikationsfunktionalitet, säkerhet, tillgänglighet eller produktionsberedskap.

## Förutsättningar och kostnader

- Bash (Git Bash/WSL på Windows) och
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, tillgängligt som `python3`, för skrivskyddad modellivscykel/SKU/kvot
  förkontroll. Det använder endast Pythons standardbibliotek.
- En prenumeration med behörighet att skapa alla listade resurser.
- Kontrollera tillgängligheten för **varje modell/version/SKU i varje vald region** och
  kvot för din prenumeration. Standardvärdena är exempel, inte garantier.
  Se [modellernas tillgänglighet](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Välj en dedikerad resursgrupp som du kan ta bort efter testningen.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Standardplatser: primär `eastus2`, sekundär `westus3`, embeddingar `francecentral`;
graderaren använder som standard den primära regionen om inte `graderLocation` anges.
`--no-multi-region` hoppar över sekundära konton och embeddingkonton; den hoppar inte över
graderarkontot.

Sökning debiteras medan den är provisionerad även om den är tom. Minsta repliker för Container,
lagringsredundans, Cosmos DB-förfrågningar/-lagring, modell-token, Document Intelligence
anrop och logginspektion/-lagring kan lägga till kostnader. Det finns **ingen fast eller validerad
månadskostnad**. Uppskatta exakta SKU:er i
[Azure priskalkylator](https://azure.microsoft.com/pricing/calculator/) och
konfigurera en budget före distribution.

### Distributionslägen

Dessa inställningar är resursstorlekar, **inte certifieringar för produktion eller SLA**:

| Läget | Chatt / mini / embedding / grader kapacitetenheter | Router-repliker | Frontend-repliker | Söknivå | Lagring |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 replik | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replik | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 repliker | Standard_GRS |

Modellkapacitetenheter är modell/SKU-specifika; summera dem inte som en universell TPM
garanti. Premium aktiverar inte zonredundanta Container Apps: det kräver
ytterligare nätverksdesign. Basic Search stödjer vektorsökning, med begränsning enligt
tjänstgränser; det är inte i sig oförenligt med vektorer.

`GlobalStandard` bearbetningen är inte begränsad till kontots region. Om du har
krav på datalagring i en viss region väljer du en regional/data-zone SKU och uppdaterar
både distributionen och dess motsvarande förkontroller innan användning.

## 🚀 Snabb distribution

Granska `azuredeploy.json` och `azuredeploy.parameters.json` först. Kommandona
nedan **skapar debiterbara Azure-resurser**; de är inte offline-kontroller.

Från repositoryns rot:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skriptet använder sökvägar relativa till sin egen katalog, kontrollerar inloggnings/verktygs/argument,
avvisar modeller som inte är listade som allmänt tillgängliga för deras region-/SKU, kontrollerar
den sammanlagda modellkapaciteten mot tillgänglig kvot, skapar resursgruppen om
den saknas, validerar distributionen, provisionerar och
visar icke-hemliga utdata. Ingen `jq`, inläsning av data, hämtning av hemligheter eller
konfiguration av applikationen efter distributionen krävs eller utförs.

Använd `--subscription "$SUBSCRIPTION_ID"` för att rikta in dig på en prenumeration utan att ändra
de delade standardinställningarna för Azure CLI. Kör följande för en skrivskyddad modellkontroll
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Kör dess offline-regressionstester med
`python3 -m unittest discover -s . -p "test_*.py"`.

Skriptets standardvärden för kommandorad överskrider motsvarande värden i
parameterfilen. Redigera parameterfilen för inställningar som sekundära/tertiära
regioner; använd direkt CLI-distribution om du behöver godtyckliga parameteröverskridningar:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

Provisionering kan ta 15–45 minuter eller längre, och kan misslyckas vid regionala kvoter eller
modell-livscykelbegränsningar. Försök inte om blindt: läs först felmeddelandet.

## Konfigurationsalternativ

| Parameter | Standardvärde i mallen | Betydelse |
|---|---|---|
| `projectName` | Obligatorisk (`retail` i parameterfilen) | 3–10 gemener/siffror |
| `location` | Resursgruppens plats | Primär region (`eastus2` i parameterfilen) |
| `secondaryLocation` | `westus3` | Mini-modellkontots region |
| `tertiaryLocation` | `francecentral` | Embedding-kontots region |
| `graderLocation` | Primär region | Den oberoende granskarens kontoregion |
| `environmentName` | `dev` | `dev`, `staging`, eller `prod`; endast namnet, inte en växlingsknapp för härdning |
| `deploymentMode` | `standard` | SKU/kapacitetsval |
| `enableMultiRegion` | `true` | Lägg till sekundära konton och embedding-konton |
| `enableMonitoring` | `true` | Lägg till Insights/arbetsyta och miljöns logginsamling |
| `enableSecurity` | `true` | Skapa endast ett tomt valv med RBAC aktiverat |

Den vilseledande `openAiApiVersion` parametern togs bort: en data-plane API-version
styr inte ARM-resursversioner eller modellversioner. Modellnamn/versionpar
finns i `variables.modelDeployments`; kontrollera dem tillsammans med distributions-SKU.

## Verifiera provisionering

Använd distributionsnamnet från skriptets utdata eller `az deployment group list`.
För direkt distribution ovan:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Förväntat: distributionsstatus `Succeeded`. Vid misslyckande, inspektera fel i operationen
detaljer. Resurslistas utdata ensam är inte en tillförlitlig provisioneringsstatuskontroll.

Testa platshållaren **root**, inte en icke-existerande agent-endpoint:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Förväntat: HTTP 200 hello-world-sida, **inte ett chatt-svar**. Ett HTTP-fel
räknas inte som en lyckad verifiering.

Om du vill testa alla fyra modelldistributionerna med **enbart syntetiska indata** (avgiftsbelagt),
använd det lösenordsfria röktestverktyget. Din inloggade identitet behöver en inferensroll
såsom **Cognitive Services OpenAI User**, med omfattning begränsad till de nya kontona eller
deras dedikerade grupp. Behörighet på hanteringsplanet ger inte i sig rätt till modell-
inferens. Mallen tilldelar inte den rollen åt dig.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Kör detta från den här exempelkatalogen efter en **driftsättning i flera regioner** . Den
snabbstarten för en enda region hoppar avsiktligt över inventering och inbäddningar, så den
klarar inte den här kontrollen av fyra driftsättningar. Ange `SUBSCRIPTION_ID` och `RG` privat;
checka inte in deras värden eller driftsättningsutdata.

Förväntat: slutförd chatt/inventering/granskningskontroller med positiv tokenanvändning och
två ändliga, skilda embeddingvektorer med 1 536 dimensioner. Inventeringskontrollen använder
en påhittad produkt och verifierar dess SKU. Granskaren använder kortlivade Entra-token
i minnet, hämtar aldrig API-nycklar, avvisar omdirigeringar och skriver inte ut
slutpunkter, resursidentifierare, modelltext eller embeddingvärden.

Responses-förfrågningar anger `store: false`; detta inaktiverar inte Azures tillämpliga
policyer för tjänsteloggning eller missbruksövervakning. Azure tar emot de syntetiska test-
förfrågningarna, och `GlobalStandard` behandling kan ske utanför kontots region.
Resonemangstoken räknas in i utdata-gränsen; ett ofullständigt svar är en
misslyckad kontroll, inte ett godkänt test som bara verifierar HTTP. Det här är röktester för driftsättning,
inte bevis på en implementerad agent, lagerintegrering, hämtningspipeline,
eller redundansväxling mellan regioner.

## 🔧 Efter distributionen: Nästa steg

Detta är en **utvecklingsbacklogg**, inte en färdig övning:

1. Implementera autentiserade kund-/inventarieagenter och routerkontraktet.
2. Implementera frontenden och validera dess konfiguration.
3. Skapa och fyll en sökindex med en dimension/profil som matchar din
   embeddingmodell, och hantera dokumentfel och uppdateringar.
4. Skapa ett register och konfigurera image-pull identitet/behörigheter.
5. Bygg och pusha riktiga bilder. Ändra Container App ingress-portar och probningar för att
   passa de bilderna innan test; port 80 här tillhör platshållarna.
6. Konfigurera hemligheter eller hanterade identiteter och scoped data-plane roller. Referera inte
   till imaginära hemlighetsnamn: denna mall skapar inga applikationshemligheter.
7. Instrumentera applikationer, konfigurera larm, testa fel/återhämtning och utvärdera
   resultat med representativ sanning och manuell granskning.

Se [arkitekturplan](../retail-scenario.md) för designramar.

## Felsökning och säkerhetsgränser

- **Modell otillgänglig:** uppdatera modellen/version/SKU och region tillsammans. Skriptet
  avbryts innan resurser skapas om livscykel, SKU eller kvot inte kan bekräftas.
  Direkta `az deployment` kommandon kringgår skriptets förkontroll av modellen.
- **Sök efter regional kapacitet:** `InsufficientResourcesAvailable` kan inträffa även
  efter att ARM-valideringen har lyckats. Granska den misslyckade distributionsåtgärden; modellens
  kvotkontroller reserverar inte Search-kapacitet. Använd en godkänd region som stöds
  eller försök igen först när kapaciteten har ändrats, och ta bort ofullständiga testresurser.
- **Övervakning inaktiverad:** miljöns loggmål är `none`, inte en
  ogiltig, tom Log Analytics-konfiguration.
- **Endast platshållare:** `/chat`, agentutvärdering och filinläsning finns inte.
- **Nätverk/identitet:** offentliga slutpunkter och lokal autentisering är aktiverade.
  Att enbart aktivera RBAC för Key Vault skapar inte rolltilldelningar eller identiteter.
- **Produktion:** lägg till autentisering, avgränsade identiteter, hantering av hemligheter,
  privat nätverk där det är lämpligt, en tillgänglighetsutformning och drifttester.
  Modellkonton i flera regioner ger inte i sig någon redundans vid fel.

## Rensning

Det finns inget AZD-projekt här; `azd down` är inte städuppdraget.
Efter att ha verifierat att gruppen endast innehåller dina lärresurser:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Förväntat efter att borttagningen är klar: `false`. Key Vault och Cognitive Services
mjuk-borttagna resurser kan behålla namn; tömning kräver lämpliga behörigheter.
Kontrollera Kostnadshantering för fördröjda användningsavgifter.

[Rapportera ett problem](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->