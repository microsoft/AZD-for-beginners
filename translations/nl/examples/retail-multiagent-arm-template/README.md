# Retail Multi-Agent Infrastructuur Scaffold

**Geavanceerd architectuuurvoorbeeld — geen werkende multi-agent toepassing.**

[Cursus startpagina](../../README.md) ·
[Hoofdstuk 5](../../docs/chapter-05-multi-agent/README.md) ·
[Architectuur blauwdruk](../retail-scenario.md)

## Wat dit implementeert

Deze map bevat een ARM-sjabloon, parameters en een Bash-implementatiescript.
Er is **geen `azure.yaml` of retail toepassingsbron**.

| Resource | Werkelijke status na implementatie |
|---|---|
| Primair Azure OpenAI-account | `chat` implementatie met `gpt-6.1-sol` versie `2026-09-29`, `GlobalStandard` |
| Secundair OpenAI-account (optioneel) | `inventory` implementatie, model `gpt-5.4-mini` versie `2026-03-17`, `GlobalStandard` |
| Embeddings-account (optioneel) | `embedding` implementatie, `text-embedding-3-small` versie `1`, `GlobalStandard`; geen indexeringspipeline |
| OpenAI-account voor beoordeling | `grader` implementatie, model `gpt-6.1-sol` versie `2026-09-29`, `GlobalStandard`; geen evaluator |
| AI Search | Lege service; geen index of documenten |
| Opslag | Leeg `documents` en `uploads` blobcontainers |
| Cosmos DB | Serverless-account, `chathistory` database, `conversations` container gepartitioneerd op `/userId`, TTL van 30 dagen voor items |
| Container Apps | Router en frontend draaien beide `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` op poort 80 |
| Key Vault (optioneel) | Lege RBAC-ingeschakelde kluis; **geen geheimen of roltoewijzingen** |
| Application Insights / Log Analytics (optioneel) | Verzameling van resource- en omgevingslogboeken; geen aangepaste app-instrumentatie, waarschuwingen of dashboards |
| Document Intelligence | S0-account; geen documentverwerkingsworkflow |

Legacy Bing Search v7 werd op 11 augustus 2025 uitgefaseerd en is **niet geïmplementeerd**.
Er is geen vervangende web-grondslagintegratie geïmplementeerd.

**Niet inbegrepen:** klant-/inventarisagenten, router `/chat` API, frontend chat-UI,
zoekschema of invoerscripts, Azure Container Registry, private endpoints,
beheerde identiteiten, RBAC-toewijzingen, automatische failover, Front Door, red-team
scanner, evaluatie-CLI, authenticatie, of CI/CD.

Een ARM succesbericht bevestigt alleen resource provisioning. Het certificeert niet
applicatiefunctionaliteit, beveiliging, beschikbaarheid of productieklaarheid.

## Vereisten en kosten

- Bash (Git Bash/WSL op Windows) en
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, beschikbaar als `python3`, voor de alleen-lezen modellevenscyclus/SKU/quotum
  controle vooraf. Het gebruikt alleen de standaardbibliotheek van Python.
- Een abonnement met machtigingen om alle vermelde resources te maken.
- Controleer de beschikbaarheid van **elk model/elke versie/elke SKU in elke geselecteerde regio** en
  het quotum voor je abonnement. De standaardwaarden zijn voorbeelden, geen garanties.
  Raadpleeg [de beschikbaarheid van modellen](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Kies een specifieke resourcegroep die je na het testen kunt verwijderen.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Standaardlocaties: primair `eastus2`, secundair `westus3`, embeddings `francecentral`;
de grader gebruikt standaard de primaire regio, tenzij `graderLocation` is opgegeven.
`--no-multi-region` slaat secundaire en embeddings-accounts over; slaat de
graderaccount.

Search wordt in rekening gebracht zolang het geïmplementeerd is, ook als het leeg is. Minimale replica's van containers,
opslagredundantie, Cosmos DB-aanvragen/opslag, modeltokens, Document Intelligence
oproepen en log-invoer/opslag kunnen kosten toevoegen. Er is **geen vaste of gevalideerde
maandelijkse totaalprijs**. Schat de exacte SKU's in de
[Azure prijscalculator](https://azure.microsoft.com/pricing/calculator/) en
stel een budget in vóór implementatie.

### Implementatiemodi

Deze instellingen zijn resourcematen, **geen productie- of SLA-certificeringen**:

| Modus | Chat / mini / embedding / grader capaciteitsunits | Router replica's | Frontend replica's | Search tier | Opslag |
|---|---|---|---|---|---|
| minimaal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 replica | Standard_LRS |
| standaard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replica's | Standard_GRS |

Modelcapaciteitsunits zijn model/SKU-specifiek; tel ze niet op als universele TPM-
garantie. Premium maakt geen zone-redundante Container Apps mogelijk: dat vereist
aanvullende netwerkontwerp. Basic Search ondersteunt vectorazoek, onderhevig aan
servicelimieten; het is niet per definitie onverenigbaar met vectors.

`GlobalStandard` verwerking is niet beperkt tot de regio van het account. Als u
vereisten voor gegevensresidentie hebt, selecteert u een ondersteunde regionale/data-zone-SKU en werkt u
zowel de implementatie als de bijbehorende preflightcontroles bij voordat u deze gebruikt.

## 🚀 Snelle implementatie

Bekijk `azuredeploy.json` en `azuredeploy.parameters.json` eerst. De onderstaande commando's
maken **in rekening te brengen Azure-resources aan**; het zijn geen offline controles.

Vanuit de repo-root:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Het script gebruikt paden relatief aan de eigen map, controleert de aanmelding/hulpprogramma's/argumenten,
wijst modellen af die niet als algemeen beschikbaar zijn voor hun regio/SKU, controleert
de totale modelcapaciteit vergelijkt met het beschikbare quotum, de resourcegroep aanmaakt als
deze ontbreekt, de implementatie valideert, deze inricht en
niet-geheime uitvoer toont. Er is geen `jq`, het vullen van gegevens, het ophalen van geheimen of
het instellen van de toepassing na de implementatie vereist of wordt uitgevoerd.

Gebruik `--subscription "$SUBSCRIPTION_ID"` om een abonnement te selecteren zonder
de gedeelde standaardinstellingen van Azure CLI te wijzigen. Voer voor een alleen-lezen modelcontrole uit
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Voer de offline regressietests van het model uit met
`python3 -m unittest discover -s . -p "test_*.py"`.

De standaard commando-regelwaarden van het script overschrijven corresponderende waarden in het
parametersbestand. Bewerk het parametersbestand voor instellingen zoals secundaire/tertiaire
regio's; gebruik directe CLI-implementatie als u willekeurige parameteroverschrijvingen nodig heeft:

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

Provisioning kan 15–45 minuten duren of langer, en kan falen vanwege regionale quota of
modellevenscyclusbeperkingen. Probeer niet blind opnieuw: lees eerst de mislukte operatie.

## Configuratie-opties

| Parameter | Standaard in sjabloon | Betekenis |
|---|---|---|
| `projectName` | Verplicht (`retail` in het parameterbestand) | 3–10 kleine letters/cijfers |
| `location` | Locatie van de resourcegroep | Primaire regio (`eastus2` in het parameterbestand) |
| `secondaryLocation` | `westus3` | Regio van het Mini-modelaccount |
| `tertiaryLocation` | `francecentral` | Regio van het embeddings-account |
| `graderLocation` | Primaire regio | Regio van het onafhankelijke beoordelaarsaccount |
| `environmentName` | `dev` | `dev`, `staging`, of `prod`; alleen de naam, geen hardening-schakelaar |
| `deploymentMode` | `standard` | SKU/capaciteitsselectie |
| `enableMultiRegion` | `true` | Secundaire en embeddings-accounts toevoegen |
| `enableMonitoring` | `true` | Insights toevoegen/werkruimte en verzameling van omgevingslogboeken |
| `enableSecurity` | `true` | Alleen een lege kluis met RBAC inschakelen maken |

De misleidende `openAiApiVersion` parameter werd verwijderd: een data-plane API-versie
beheerst geen ARM resourceversies of modelversies. Model naam/versieparen
staan in `variables.modelDeployments`; controleer deze samen met de implementatie-SKU.

## Verifieer provisioning

Gebruik de implementatienaam uit de output van het script of `az deployment group list`.
Voor directe implementatie hierboven:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Verwacht: implementatiestatus `Succeeded`. Bij een mislukking, inspecteer de fout in de operatie
details. Alleen resource-lijstoutput is geen betrouwbare check op provisioning-status.

Test de tijdelijke aanduiding **root**, niet een niet-bestaand agent-eindpunt:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Verwacht: HTTP 200 hello-world pagina, **geen chatantwoord**. Een HTTP-fout
telt niet als succesvolle verificatie.

Om alle vier modelimplementaties te testen met **uitsluitend synthetische invoer** (waarvoor kosten in rekening worden gebracht),
gebruik de wachtwoordloze smokechecker. Uw aangemelde identiteit heeft een rol voor inferentie nodig
zoals **Cognitive Services OpenAI User**, met een bereik dat beperkt is tot de nieuwe accounts of
hun speciale groep. Machtigingen op het beheervlak alleen verlenen geen toegang tot model
inferentie. De sjabloon kent die rol niet aan u toe.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Voer dit uit vanuit deze voorbeeldmap na een **multi-region** -implementatie. De
snelstart voor één regio slaat inventory en embeddings bewust over, dus die
kan deze controle voor vier implementaties niet doorstaan. Stel `SUBSCRIPTION_ID` en `RG` privé in;
commit de waarden ervan of de implementatie-uitvoer niet.

Verwacht: afgeronde chat/inventaris/gradercontroles met positief tokengebruik en
twee eindige, niet-nul embeddingvectoren van 1.536 dimensies. De inventariscontrole gebruikt
een verzonnen product en controleert de SKU ervan. De checker gebruikt kortlevende Entra
tokens in het geheugen, haalt nooit API-sleutels op, weigert omleidingen en
drukt geen eindpunten, resource-identifiers, modeltekst of embeddingwaarden af.

Responses-verzoeken stellen `store: false`; dit schakelt de toepasselijke
servicevoorwaarden voor logging of misbruikmonitoring van Azure niet uit. Azure ontvangt de synthetische test
verzoeken, en `GlobalStandard` de verwerking kan buiten de accountregio plaatsvinden.
Redeneertokens tellen mee voor de uitvoerlimiet; een onvolledig antwoord is een
mislukte controle, geen geslaagde test die alleen HTTP controleert. Dit zijn rooktests voor implementaties,
geen bewijs voor een geïmplementeerde agent, inventarisintegratie, ophaalpijplijn
of failover tussen regio's.

## 🔧 Post-implementatie: Volgende stappen

Dit is een **ontwikkelingsbacklog**, geen afgeronde oefening:

1. Implementeer geauthenticeerde klant-/inventarisagenten en het router-contract.
2. Implementeer de frontend en valideer de configuratie.
3. Maak en vul een zoekindex met een dimensie/profiel die aansluit bij uw
   embeddingmodel, en beheer documentfouten en updates.
4. Maak een registry en configureer image-pull identiteit/permissies.
5. Bouw en push echte images. Verander Container App ingress-poorten en probes om te
   passen bij die images voordat u test; poort 80 hier is voor de placeholders bedoeld.
6. Configureer secrets of beheerde identiteiten en gescopeerde data-plane rollen. Verwijs niet
   naar denkbeeldige geheime namen: deze sjabloon maakt geen applicatiegeheimen aan.
7. Instrumenteer applicaties, configureer alerts, test uitval/herstel, en evalueer
   resultaten met representatieve grondwaarheid en menselijke beoordeling.

Zie de [architectuur blauwdruk](../retail-scenario.md) voor ontwerpgrenzen.

## Problemen oplossen en beveiligingsgrenzen

- **Model niet beschikbaar:** werk model/versie/SKU en regio samen bij. Het script
  stopt voordat resources worden aangemaakt als de levenscyclus, SKU of quota niet kunnen worden bevestigd.
  Rechtstreekse `az deployment` opdrachten omzeilen de modelcontrole vooraf van het script.
- **Zoek regionale capaciteit:** `InsufficientResourcesAvailable` kan zelfs optreden
  nadat de ARM-validatie is geslaagd. Inspecteer de mislukte implementatiebewerking; model
  quota-controles reserveren geen Search-capaciteit. Gebruik een goedgekeurde, ondersteunde regio
  of probeer het pas opnieuw nadat de capaciteit is gewijzigd en verwijder gedeeltelijke testresources.
- **Monitoring uitgeschakeld:** de logbestemming van de omgeving is `none`, niet een
  ongeldige lege Log Analytics-configuratie.
- **Alleen tijdelijke aanduidingen:** `/chat`, agent-evaluatie en bestandsinname bestaan niet.
- **Netwerk/identiteit:** openbare eindpunten en lokale authenticatie zijn ingeschakeld.
  Alleen Key Vault RBAC inschakelen maakt geen roltoewijzingen of identiteiten aan.
- **Productie:** voeg authenticatie, identiteiten met een beperkte scope en geheimenbeheer toe,
  evenals privénetwerken waar passend, een beschikbaarheidsontwerp en operationele tests.
  Modelaccounts in meerdere regio's bieden op zichzelf geen failover.

## Opruimen

Hier is geen AZD-project; `azd down` is niet het opruimcommando.
Na controle dat de groep alleen uw leerresources bevat:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Verwacht na voltooiing van verwijderen: `false`. Key Vault en Cognitive Services
soft-verwijderde resources kunnen namen behouden; verwijderen vereist geschikte permissies.
Controleer Cost Management voor vertraagde gebruikskosten.

[Rapporteer een probleem](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->