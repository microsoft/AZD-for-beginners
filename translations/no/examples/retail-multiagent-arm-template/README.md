# Infrastrukturrammeverk for detaljhandel med multi-agent

**Avansert arkitektur-eksempel — ikke en fungerende multi-agent-applikasjon.**

[Kurs hjem](../../README.md) ·
[Kapittel 5](../../docs/chapter-05-multi-agent/README.md) ·
[Arkitektur blåkopi](../retail-scenario.md)

## Hva dette distribuerer

Denne mappen inneholder en ARM-mal, parametere og et Bash utrullingsskript.
Det finnes **ingen `azure.yaml` eller kildemateriale for detaljhandel-applikasjon**.

| Ressurs | Faktisk tilstand etter klargjøring |
|---|---|
| Primær Azure OpenAI-konto | `chat` distribusjon ved hjelp av `gpt-6.1-sol` versjon `2026-09-29`, `GlobalStandard` |
| Sekundær OpenAI-konto (valgfri) | `inventory` distribusjon, modell `gpt-5.4-mini` versjon `2026-03-17`, `GlobalStandard` |
| Embedding-konto (valgfri) | `embedding` distribusjon, `text-embedding-3-small` versjon `1`, `GlobalStandard`; ingen indekseringspipeline |
| OpenAI-konto for grader | `grader` distribusjon, modell `gpt-6.1-sol` versjon `2026-09-29`, `GlobalStandard`; ingen evaluator |
| AI Search | Tom tjeneste; ingen indeks eller dokumenter |
| Lagring | Tom `documents` og `uploads` blob-beholdere |
| Cosmos DB | Serverløs konto, `chathistory` database, `conversations` beholder partisjonert etter `/userId`, TTL på 30 dager for elementer |
| Container Apps | Både ruteren og frontend kjører `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` på port 80 |
| Key Vault (valgfri) | Tomt hvelv med RBAC aktivert; **ingen hemmeligheter eller rolletilordninger** |
| Application Insights / Log Analytics (valgfri) | Ressurser og innsamling av miljølogger; ingen egendefinert appinstrumentering, varsler eller instrumentbord |
| Document Intelligence | S0-konto; ingen arbeidsflyt for dokumentbehandling |

Legacy Bing Search v7 ble avsluttet 11. august 2025 og er **ikke utplassert**.
Ingen erstatning for web-grounding integrasjon er implementert.

**Ikke inkludert:** kunde-/lager-agenter, router `/chat` API, frontend chat UI,
søkeskjema eller inntaksskript, Azure Container Registry, private endepunkter,
administrerte identiteter, RBAC-oppdrag, automatisk failover, Front Door, red-team
skanner, evaluerings-CLI, autentisering eller CI/CD.

En ARM-suksessmelding bekrefter kun ressursutrulling. Den garanterer ikke
applikasjonsfunksjonalitet, sikkerhet, tilgjengelighet eller produksjonsklarhet.

## Forutsetninger og kostnader

- Bash (Git Bash/WSL på Windows) og
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, tilgjengelig som `python3`, for skrivebeskyttet modellens livssyklus-/SKU-/kvote-
  forhåndskontroll. Den bruker bare Pythons standardbibliotek.
- Et abonnement med tillatelser til å opprette alle de oppførte ressursene.
- Kontroller tilgjengeligheten av **hver modell-/versjons-/SKU i hver valgt region** og
  kvoten for abonnementet ditt. Standardverdiene er eksempler, ikke garantier.
  Se [tilgjengeligheten for modeller](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Velg en dedikert ressursgruppe som du kan slette etter testing.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Standardplasseringer: primær `eastus2`, sekundær `westus3`, embeddings `francecentral`;
graderen bruker primærregionen som standard med mindre `graderLocation` oppgis.
`--no-multi-region` hopper over sekundær- og embeddings-kontoene; den hopper ikke over
graderkontoen.

Search belastes mens den er utplassert, selv når den er tom. Container minimum replikaer,
lagringsredundans, Cosmos DB forespørsler/lagring, modell tokens, Document Intelligence
anrop, og logg inntak/lagring kan gi ekstra kostnader. Det finnes **ingen fastsatt eller validert
månedlig totalsum**. Estimer eksakte SKUer i
[Azure priskalkulator](https://azure.microsoft.com/pricing/calculator/) og
sett opp et budsjett før du distribuerer.

### Distribusjonsmoduser

Disse innstillingene er ressursstørrelser, **ikke produksjons- eller SLA-sertifiseringer**:

| Modus | Chat / mini / embedding / grader kapasitet enheter | Router replikaer | Frontend replikaer | Search nivå | Lagring |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basis, 1 replika | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replika | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replikaer | Standard_GRS |

Modellkapasitet enheter er modell/SKU-spesifikke; ikke summer dem som en universell TPM
garanti. Premium aktiverer ikke sone-redundante Container Apps: det krever
ekstra nettverksdesign. Basic Search støtter vektorsøk, underlagt
tjenestebegrensninger; det er ikke iboende inkompatibelt med vektorer.

`GlobalStandard` Behandlingen er ikke begrenset til kontoens region. Hvis du har
krav til dataresidens, velger du en støttet regional/data-zone SKU og oppdaterer
både utrullingen og de tilhørende forhåndskontrollene før bruk.

## 🚀 Rask distribusjon

Gjennomgå `azuredeploy.json` og `azuredeploy.parameters.json` først. Kommandoene
nedenfor **oppretter fakturerbare Azure-ressurser**; de er ikke offline-sjekker.

Fra depotets rotmappe:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Skriptet bruker baner relative til sin egen katalog, kontrollerer pålogging/verktøy/argumenter,
avviser modeller som ikke er oppført som generelt tilgjengelige for regionens/SKU, kontrollerer
samlede modellkapasitet opp mot tilgjengelig kvote, oppretter ressursgruppen hvis
den mangler, validerer distribusjonen, klargjør den og
viser ikke-hemmelige utdata. Ingen `jq`, datapopulering, henting av hemmeligheter eller
oppsett av applikasjonen etter distribusjon er nødvendig eller utføres.

Bruk `--subscription "$SUBSCRIPTION_ID"` for å velge et abonnement uten å endre
delte standardinnstillinger for Azure CLI. For en skrivebeskyttet modellkontroll, kjør
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Kjør regresjonstestene uten nett med
`python3 -m unittest discover -s . -p "test_*.py"`.

Skriptets standard kommandolinjeverdier overskriver tilsvarende verdier i
parameterfilen. Rediger parameterfilen for innstillinger som sekundære/tertiære
regioner; bruk direkte CLI-distribusjon hvis du trenger vilkårlige parameteroverskridelser:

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

Utrulling kan ta 15–45 minutter eller lenger, og kan feile på grunn av regionale kvoter eller
modell livssyklusbegrensninger. Ikke prøv på nytt blindt: les den mislykkede operasjonen først.

## Konfigurasjonsvalg

| Parameter | Standard i malen | Betydning |
|---|---|---|
| `projectName` | Påkrevd (`retail` i parameterfilen) | 3–10 små bokstaver/sifre |
| `location` | Plassering for ressursgruppen | Primærregion (`eastus2` i parameterfilen) |
| `secondaryLocation` | `westus3` | Region for minimodellkontoen |
| `tertiaryLocation` | `francecentral` | Region for embeddings-kontoen |
| `graderLocation` | Primærregion | Region for den uavhengige grader-kontoen |
| `environmentName` | `dev` | `dev`, `staging`, eller `prod`; bare navn, ikke en innstilling for herding |
| `deploymentMode` | `standard` | SKU/kapasitetsvalg |
| `enableMultiRegion` | `true` | Legg til sekundærkontoer og embeddings-kontoer |
| `enableMonitoring` | `true` | Legg til Insights/arbeidsområde og innsamling av miljølogger |
| `enableSecurity` | `true` | Opprett bare et tomt hvelv med RBAC aktivert |

Den misvisende `openAiApiVersion` parameteren ble fjernet: en dataflyt API-versjon
kontrollerer ikke ARM ressursversjoner eller modellversjoner. Modellnavn/versjonspar
finnes i `variables.modelDeployments`; sjekk dem sammen med distribusjons-SKU.

## Verifiser utrulling

Bruk distribusjonsnavnet fra skriptets utdata eller `az deployment group list`.
For direkte distribusjon ovenfor:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Forventet: distribusjonstilstand `Succeeded`. For en feil, undersøk operasjonsfeildetaljer.
Ressurslisteutdata alene er ikke en pålitelig sjekk av utrullingstilstand.

Test plassholderen **root**, ikke et ikke-eksisterende agentendepunkt:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Forventet: HTTP 200 hello-world side, **ikke et chat-svar**. En HTTP-feil
regnes ikke som vellykket verifisering.

For å teste alle fire modelldistribusjonene med **utelukkende syntetiske inndata** (fakturerbare),
bruk det passordløse smoke-testverktøyet. Den påloggede identiteten din må ha en inferensrolle
for eksempel **Cognitive Services OpenAI User**, med omfang begrenset til de nye kontoene eller
den dedikerte gruppen deres. En tillatelse på administrasjonsplanet alene gir ikke modell
inferens. Malen tildeler ikke denne rollen for deg.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Kjør dette fra denne eksempelkatalogen etter en **flerregions-** distribusjon. Hurtigstarten for én region
hopper med vilje over inventar og embeddings, så den
kan ikke bestå denne kontrollen med fire distribusjoner. Angi `SUBSCRIPTION_ID` og `RG` privat;
ikke sjekk inn verdiene eller utdataene fra distribusjonen.

Forventet: fullført chat/lagerbeholdning/grader-kontroller med positivt tokenforbruk og
to endelige, ikke-null embeddingvektorer med 1 536 dimensjoner. Lagerbeholdningskontrollen bruker
et oppdiktet produkt og verifiserer SKU-en. Kontrolleren bruker kortlivede Entra
token i minnet, henter aldri API-nøkler, avviser viderekoblinger og
skriver ikke ut endepunkter, ressursidentifikatorer, modelltekst eller embeddingverdier.

Responses-forespørsler setter `store: false`; dette deaktiverer ikke Azures gjeldende
Azure mottar de syntetiske testforespørslene,
og `GlobalStandard` behandling kan foregå utenfor kontoens region.
Resonneringstokener teller mot utdata-grensen; et ufullstendig svar er en
mislykket kontroll, ikke en vellykket test som bare kontrollerer HTTP. Dette er røykprøver for utrulling,
ikke bevis på en implementert agent, lagerintegrasjon, gjenfinningspipeline,
eller failover på tvers av regioner.

## 🔧 Etter distribusjon: neste steg

Dette er en **utviklingsbacklogg**, ikke en ferdig øvelse:

1. Implementer autentiserte kunde-/lager-agenter og router-kontrakt.
2. Implementer frontend og valider konfigurasjonen.
3. Opprett og fyll en søkeindeks med en dimensjon/profil som matcher din
   embedding-modell, og håndter dokumentfeil og oppdateringer.
4. Opprett et register og konfigurer bilde-trekke-identitet/tillatelser.
5. Bygg og push ekte bilder. Endre Container App ingress-porter og prøver til å
   matche disse bildene før testing; port 80 her tilhører plassholderne.
6. Konfigurer hemmeligheter eller administrerte identiteter og avgrensede dataflytroller. Ikke
   referer til imaginære hemmelighetsnavn: denne malen oppretter ingen applikasjonshemmeligheter.
7. Instrumenter applikasjoner, konfigurer varsler, test feil/gjenoppretting, og evaluer
   resultater med representative sannhetsdata og menneskelig gjennomgang.

Se [arkitektur blåkopi](../retail-scenario.md) for designgrenser.

## Feilsøking og sikkerhetsgrenser

- **Modell utilgjengelig:** oppdater modell/versjon/SKU og region samlet. Skriptet
  stopper før ressursoppretting hvis livssyklus, SKU eller kvote ikke kan bekreftes.
  Direkte `az deployment` kommandoer omgår skriptets forhåndskontroll av modellen.
- **Search-kapasitet i regionen:** `InsufficientResourcesAvailable` kan oppstå selv
  etter at ARM-valideringen er vellykket. Undersøk den mislykkede distribusjonsoperasjonen; modell-
  og kvotekontroller reserverer ikke Search-kapasitet. Bruk en godkjent, støttet region
  eller prøv på nytt først når kapasiteten endres, og fjern delvise testressurser.
- **Overvåking deaktivert:** målloggen for miljøet er `none`, ikke en
  ugyldig tom Log Analytics-konfigurasjon.
- **Bare plassholdere:** `/chat`, agentevaluering og filinnlesing finnes ikke.
- **Nettverk/identitet:** offentlige endepunkter og lokal autentisering er aktivert.
  Bare det å aktivere Key Vault RBAC oppretter ikke rolletildelinger eller identiteter.
- **Produksjon:** legg til autentisering, avgrensede identiteter, håndtering av hemmeligheter,
  privat nettverk der det er hensiktsmessig, tilgjengelighetsdesign og driftstester.
  Modellkontoer i flere regioner gir ikke alene reserveovergang.

## Opprydding

Det finnes ikke noe AZD-prosjekt her; `azd down` er ikke oppryddingskommandoen.
Etter å ha sjekket at gruppen kun inneholder læringsressursene dine:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Forventet etter sletting ferdigstilt: `false`. Key Vault og Cognitive Services
myk-slettede ressurser kan beholde navn; rensing krever riktige tillatelser.
Sjekk Kostnadshåndtering for forsinkede brukeravgifter.

[Rapporter et problem](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->