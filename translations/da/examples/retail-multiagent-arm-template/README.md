# Infrastruktur-rammeværk til detailhandel med flere agenter

**Avanceret arkitektureksempel — ikke en fungerende multi-agent-applikation.**

[Kursusforside](../../README.md) ·
[Kapitel 5](../../docs/chapter-05-multi-agent/README.md) ·
[Arkitekturtegning](../retail-scenario.md)

## Hvad dette implementerer

Dette bibliotek indeholder en ARM-skabelon, parametre og et Bash-installationsscript.
Der er **ingen `azure.yaml` eller detailhandelsapplikationskode**.

| Ressource | Faktisk tilstand efter klargøring |
|---|---|
| Primær Azure OpenAI-konto | `chat` implementering med `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard` |
| Sekundær OpenAI-konto (valgfri) | `inventory` implementering, model `gpt-5.4-mini` version `2026-03-17`, `GlobalStandard` |
| Indlejringskonto (valgfri) | `embedding` implementering, `text-embedding-3-small` version `1`, `GlobalStandard`; ingen indekseringspipeline |
| OpenAI-konto til evaluering | `grader` implementering, model `gpt-6.1-sol` version `2026-09-29`, `GlobalStandard`; ingen evaluator |
| AI Search | Tom tjeneste; intet indeks eller dokumenter |
| Lager | Tomme `documents` og `uploads` blobcontainere |
| Cosmos DB | Serverless-konto, `chathistory` database, `conversations` container partitioneret efter `/userId`, TTL for elementer på 30 dage |
| Container Apps | Routeren og frontend kører begge `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` på port 80 |
| Key Vault (valgfri) | Tomt nøglehvælv med RBAC aktiveret; **ingen hemmeligheder eller rolletildelinger** |
| Application Insights / Log Analytics (valgfri) | Ressource- og miljølogindsamling; ingen brugerdefineret app-instrumentering, alarmer eller dashboards |
| Document Intelligence | S0-konto; ingen dokumentbehandlingsarbejdsgang |

Legacy Bing Search v7 blev pensioneret den 11. august 2025 og er **ikke implementeret**.
Der er ikke implementeret nogen erstatningsintegration til web-grounding.

**Ikke inkluderet:** kunde-/lageragenter, router `/chat` API, frontend chat UI,
søgeskema eller indlæsningsscripts, Azure Container Registry, private endpoints,
styrede identiteter, RBAC-tilknytninger, automatisk failover, Front Door, red-team
scanner, evaluerings-CLI, autentificering eller CI/CD.

En succesmeddelelse fra ARM bekræfter kun ressourceimplementering. Den garanterer ikke
applikationsfunktionalitet, sikkerhed, tilgængelighed eller produktionsparathed.

## Forudsætninger og omkostninger

- Bash (Git Bash/WSL på Windows) og
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, tilgængelig som `python3`, til skrivebeskyttet model-livscyklus/SKU/kvote
  forhåndskontrol. Den bruger kun Pythons standardbibliotek.
- Et abonnement med tilladelser til at oprette alle de angivne ressourcer.
- Kontrollér tilgængeligheden af **hver model/version/SKU i hver valgt region** og
  kvoten for dit abonnement. Standardværdierne er eksempler, ikke garantier.
  Se [modeltilgængelighed](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- Vælg en dedikeret ressourcegruppe, som du kan slette efter testen.

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

Standardplaceringer: primær `eastus2`, sekundær `westus3`, indlejringer `francecentral`;
bedømmeren bruger som standard den primære region, medmindre `graderLocation` er angivet.
`--no-multi-region` springer konti for sekundær og indlejringer over; den springer ikke
bedømmerkontoen over.

Search opkræves, mens den er implementeret, selv når tom. Mindste antal replikaer af container,
lagringsredundans, Cosmos DB-forespørgsler/lagring, modeltokens, Document Intelligence
kald og logindtagning/lagring kan pålægge gebyrer. Der er **ingen fast eller valideret
månedlig total**. Estimer de nøjagtige SKU'er i
[Azure prismodelberegner](https://azure.microsoft.com/pricing/calculator/) og
konfigurer et budget inden implementering.

### Implementeringstilstande

Disse indstillinger er ressourcestørrelser, **ikke produktions- eller SLA-certificeringer**:

| Tilstand | Chat / mini / embedder / grader kapacitetsenheder | Routerreplicaer | Frontend-replicaer | Search-niveau | Storage |
|---|---|---|---|---|---|
| minimal | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic, 1 replica | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard, 1 replica | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2, 2 replicas | Standard_GRS |

Modelkapacitetsenheder er model-/SKU-specifikke; summér dem ikke som en universel TPM
garanti. Premium aktiverer ikke zoneredundante Container Apps: det kræver
yderligere netværksdesign. Basic Search understøtter vektorsøgning, underlagt
tjenestegrænser; det er ikke iboende inkompatibelt med vektorer.

`GlobalStandard` behandlingen er ikke begrænset til kontoens region. Hvis du har
krav til dataopbevaring i et bestemt geografisk område, skal du vælge en understøttet regional/data-zone-SKU og opdatere
både udrulningen og dens tilsvarende forhåndskontroller før brug.

## 🚀 Hurtig implementering

Gennemse `azuredeploy.json` og `azuredeploy.parameters.json` først. Kommandoerne
nedenfor **opretter fakturerbare Azure-ressourcer**; de er ikke offlinekontroller.

Fra bibliotekets rod:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Scriptet bruger stier, der er relative til dets egen mappe, kontrollerer login/værktøjs/argumenter,
afviser modeller, der ikke er angivet som generelt tilgængelige for deres region-/SKU, kontrollerer
den samlede modelkapacitet i forhold til den tilgængelige kvote, opretter ressourcegruppen, hvis
den mangler, validerer implementeringen, klargør den og
viser ikke-følsomme outputværdier. Ingen `jq`, dataindlæsning, hentning af hemmeligheder eller
opsætning af applikationen efter implementeringen er påkrævet eller udføres.

Brug `--subscription "$SUBSCRIPTION_ID"` til at vælge et abonnement uden at ændre
de fælles standardindstillinger for Azure CLI. Hvis du vil foretage en skrivebeskyttet modelkontrol, skal du køre
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
Kør dens offline-regressionstests med
`python3 -m unittest discover -s . -p "test_*.py"`.

Scriptets standardkommandolinjeværdier tilsidesætter tilsvarende værdier i
parameterfilen. Rediger parameterfilen for indstillinger som sekundære/tertiære
regioner; brug direkte CLI-implementering hvis du har brug for vilkårlige parameteroverskrivelser:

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

Implementering kan tage 15–45 minutter eller længere og kan fejle på regionale kvoter eller
modellivscyklusbegrænsninger. Prøv ikke blindt igen: læs først den fejlede operation.

## Konfigurationsmuligheder

| Parameter | Standardværdi i skabelon | Betydning |
|---|---|---|
| `projectName` | Påkrævet (`retail` i parameterfilen) | 3–10 små bogstaver/cifre |
| `location` | Placering for ressourcegruppe | Primær region (`eastus2` i parameterfilen) |
| `secondaryLocation` | `westus3` | Region for mini-modelkonto |
| `tertiaryLocation` | `francecentral` | Region for embeddings-konto |
| `graderLocation` | Primær region | Region for uafhængig bedømmerkonto |
| `environmentName` | `dev` | `dev`, `staging`, eller `prod`; kun navnet, ikke en sikkerhedshærdningsindstilling |
| `deploymentMode` | `standard` | SKU/kapacitetsvalg |
| `enableMultiRegion` | `true` | Tilføj sekundære konti og embeddings-konti |
| `enableMonitoring` | `true` | Tilføj Insights/arbejdsområde og indsamling af miljølogge |
| `enableSecurity` | `true` | Opret kun en tom RBAC-aktiveret nøgleboks |

Den misvisende `openAiApiVersion`-parameter blev fjernet: en data-plane API-version
styrer ikke ARM-ressourceversioner eller modelversioner. Modelnavn/version-par findes
i `variables.modelDeployments`; tjek dem sammen med implementerings-SKU.

## Bekræft implementering

Brug implementeringsnavnet fra scriptets output eller `az deployment group list`.
For direkte implementering ovenfor:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

Forventet: implementeringstilstand `Succeeded`. Ved fejl, undersøg fejloplysninger for operationen.
Output af ressource-liste alene er ikke en pålidelig kontrol af implementeringstilstand.

Test pladsholderen **root**, ikke en ikke-eksisterende agentendepunkt:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

Forventet: HTTP 200 hello-world side, **ikke et chat-svar**. En HTTP-fejl tæller ikke som en vellykket verifikation.


For at teste alle fire modeludrulninger med **udelukkende syntetiske input** (fakturerbare),
skal du bruge det adgangskodefri smoke-testværktøj. Din indloggede identitet skal have en inferens
rolle såsom **Cognitive Services OpenAI User**, med afgrænsning til de nye konti eller
deres dedikerede gruppe. Tilladelse på administrationsplanet alene giver ikke adgang til model
inferens. Skabelonen tildeler ikke denne rolle for dig.

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

Kør dette fra denne eksempelmappe efter en **multiregional** udrulning. Den
hurtigstart for én region springer bevidst inventory og embeddings over, så den
kan ikke bestå denne kontrol med fire udrulninger. Indstil `SUBSCRIPTION_ID` og `RG` privat;
commit ikke deres værdier eller outputtet fra udrulningen.

Forventet: afsluttet chat/lagerbeholdning/graderkontroller med positivt tokenforbrug og
to endelige, ikke-nul embeddingvektorer med 1.536 dimensioner. Lagerbeholdningskontrollen bruger
et opdigtet produkt og verificerer dets SKU. Kontrollen bruger kortlivede Entra-tokens i hukommelsen, henter aldrig API-nøgler, afviser omdirigeringer og undlader at
udskrive endepunkter, ressourceidentifikatorer, modeltekst eller embeddingværdier.
.

Responses-anmodninger indstiller `store: false`; dette deaktiverer ikke Azures gældende
politikker for servicelogning eller misbrugsovervågning. Azure modtager de syntetiske test
anmodninger, og `GlobalStandard` behandling kan finde sted uden for kontoens region.
Ræsonnementstokens tæller med i outputgrænsen; et ufuldstændigt svar er en
mislykket kontrol, ikke en vellykket test, der kun tester HTTP. Dette er røgtests af implementeringen,
ikke dokumentation for en implementeret agent, lagerintegration, hentningspipeline
eller failover på tværs af regioner.

## 🔧 Efter implementeringen: Næste trin

Dette er en **udviklings-backlog**, ikke en færdig øvelse:

1. Implementér autentificerede kunde-/lageragenter og routerkontrakten.
2. Implementér frontend og valider dens konfiguration.
3. Opret og fyld et søgeindeks med dimension/profil, der matcher din
   embeddingmodel, og håndter dokumentfejl og opdateringer.
4. Opret et register og konfigurer image-pull identitet/tilladelser.
5. Byg og push rigtige billeder. Skift Container App ingress-porte og prober for at
   matche disse billeder, inden du tester; port 80 her tilhører pladsholderne.
6. Konfigurer hemmeligheder eller styrede identiteter og scoped data-plane roller. Referer ikke til
   imaginære hemmelige navne: denne skabelon opretter ingen applikationshemmeligheder.
7. Instrumentér applikationer, konfigurer alarmer, test fejl/genopretning, og
   evaluer resultater med repræsentativ sandhed og menneskelig gennemgang.

Se [arkitekturtegningen](../retail-scenario.md) for designgrænser.

## Fejlfinding og sikkerhedsgrænser

- **Model ikke tilgængelig:** opdater model/version/SKU og region samlet. Scriptet
  stopper før oprettelse af ressourcer, hvis livscyklus, SKU eller kvote ikke kan bekræftes.
  Direkte `az deployment` kommandoer omgår scriptets indledende modelkontrol.
- **Søgning efter regional kapacitet:** `InsufficientResourcesAvailable` kan forekomme, selv
  efter ARM-valideringen er gennemført. Undersøg den mislykkede implementeringshandling; model-
  kvotekontroller reserverer ikke Search-kapacitet. Brug en godkendt, understøttet region
  eller prøv igen, først når kapaciteten ændres, og fjern delvist oprettede testressourcer.
- **Overvågning deaktiveret:** miljøets logdestination er `none`, ikke en
  ugyldig, tom Log Analytics-konfiguration.
- **Kun pladsholdere:** `/chat`, evaluering af agenter og filindlæsning findes ikke.
- **Netværks-/identitet:** offentlige slutpunkter og lokal godkendelse er aktiveret.
  Det er ikke nok blot at aktivere Key Vault RBAC; det opretter ikke rolletildelinger eller identiteter.
- **Produktion:** tilføj godkendelse, afgrænsede identiteter og administration af hemmeligheder,
  privat netværk, hvor det er relevant, tilgængelighedsdesign og driftstests.
  Modellkonti i flere regioner giver ikke i sig selv failover.

## Oprydning

Der er intet AZD-projekt her; `azd down` er ikke oprydningskommandoen.
Efter at have sikret dig, at gruppen kun indeholder dine læringsressourcer:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

Forventet efter sletning færdig: `false`. Key Vault og Cognitive Services
ressourcer med soft-sletning kan bevare navne; rydning kræver passende tilladelser.
Tjek Cost Management for forsinkede forbrugsgebyrer.

[Rapporter et problem](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->