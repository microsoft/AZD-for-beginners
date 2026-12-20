# Mikroservices med to tjenester — Azure Container Apps

**Niveau:** Mellem · **Tid:** 45–60 minutter inklusiv opsætning

Denne læringsprøve implementerer en **Node.js API Gateway** og en **read-only Python
Product Service**. Kildekode, Dockerfiles, Bicep og azd-konfiguration er inkluderet.
Det er ikke et produktionstestet system.

## Det vil du lære

- Udrul to tjenester uafhængigt.
- Brug en intern backend FQDN over HTTPS.
- Bekræft svar ved succes, ikke fundet og utilgængelig tjeneste.
- Forstå telemetri og uafhængige skaleringsgrænser.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Produktkataloget indeholder fem faste produkter i hukommelsen. Der er **ingen POST,
PUT eller DELETE handlers**, database, Service Bus, ordre-/bruger-/notifikationstjeneste,
C# eller Go-kode. Disse er idéer til fremtidig udvikling, ikke inkluderede funktioner.
Gateway’en autentificerer ikke brugere; intern ingress er ikke en erstatning
for applikationsautorisation.

## Forudsætninger

Færdiggør den [enkelte Flask-API](../../../../../examples/container-app/simple-flask-api) først.
Installér en aktuel stabil version af azd (valideret udgivelse pr. 2026-12-10: 1.40.1), Azure CLI,
og Docker med daemonen kørende. Du skal have et Azure-abonnement, tilladelser til ressource
oprettelse og rolletildeling samt regional kvote for Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Brug det samme abonnement i begge CLI-værktøjer. Kommandoerne nedenfor bruger Bash.

## Udrul og bekræft

Fra rodmappen i repository:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Succes:** health 200; liste 200 med **fem** produkter; produkt 1 er en Laptop
prissat til 999,99 med lager 50; ukendt produkt returnerer 404.
Beskrivelser er inkluderet i svarene; tidsstempler varierer.

Den indledende provisionering bruger offentlige hello-world-billeder på port 80, så den ikke forsøger
at hente ikke-eksisterende billeder fra et tomt register. Service-specifikke Bicep-moduler
og parameterfiler erstatter dem med byggede billeder og app-porte/prober under
`azd deploy`. Hovedparametrene bevarer de publicerede billednavne til senere provisionering.

Til integrationen er de primære input fortsat `environmentName`, `location`,
`apiGatewayImage`, og `productServiceImage`. Billedværdierne bindes til
`SERVICE_API_GATEWAY_IMAGE_NAME` og `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Tjenesteparametre bruger `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, og `PRODUCT_SERVICE_HOST` output. Registerets endpoint
er `AZURE_CONTAINER_REGISTRY_ENDPOINT`; det offentlige verificeringsendpoint er
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` er en intern HTTPS-URL.
Der er ingen nye brugerangivne legitimationsoplysninger eller klargøringsparametre.

## Tjenester og netværk

| Tjeneste | Eksponerede endpoints | Standardressourcer |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replikaer |
| Produkt | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replikaer |

Produkt-ingress har `external: false` og `allowInsecure: false`. Bicep injicerer
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ind i gateway’en. HTTP ville
omdirigere; HTTPS matcher den konfigurerede ingress. Et kort DNS-navn skal matche
**det faktiske Container App-navn**, ikke den logiske tjenestenøgle `product-service`.
Prøv ikke at kalde den interne URL direkte fra din bærbare.

Gatewayen har en timeout på fem sekunder for produktkald. Manglende produkt-id'er
giver 404; transportfejl/andre backend-fejl returnerer 503. Gateway
`/health` kontrollerer kun gatewayen, ikke tilgængeligheden af backend.
Svar afslører ikke backend-adresser eller oplysninger om undtagelser. Fejlformateret JSON
returnerer 400, en JSON-anmodning med for stor brødtekst returnerer 413, og ukendte ruter returnerer JSON 404.

## Filer og konfiguration

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Skalering, CPU/hukommelse, porte og prober sættes i `infra/app/*.bicep`. Ændr disse
filer og kør `azd up` for at anvende infrastrukturen og udrulle på ny. Der er ingen
`GATEWAY_MAX_REPLICAS` miljøvariabel-parameter i denne prøve.

For kodeændringer alene:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node-imaget bruger Node 26 LTS; Python-imaget bruger Python 3.15, hvilket opfylder
Microsoft OpenTelemetry 1.6.0's `Python >=3.10` krav. Begge kører som ikke-root-brugere og binder til
`0.0.0.0`Ingress/prober bruger port 8080 (gateway) og 8000 (produkt), henholdsvis.
Private image-pulls bruger separate administrerede identiteter med registerafgrænsede `AcrPull`,
ikke adgangskoder til registeradministratoren. Registeradministratorkontoen er deaktiveret.

Til regressionstest af kildekoden skal du lokalt bruge Python 3.15 og Node.js 26.12.1 eller en nyere 26.x-version:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Forventet: Seks produkttests og otte Node-testresultater består. Gateway-tests
afprøver en lokal testbackend, herunder timeout, afbrydelse, backend-500-fejl,
404-fejl, ugyldige ID'er, fejlformateret JSON og for stort input. De kræver ikke Azure-
legitimationsoplysninger. Regressionstests med telemetri aktiveret afprøver også de faktiske SDK'er i nye
processer og indsamler spans lokalt i stedet for at sende dem til Azure.
Se [versions- og HTTP-testvejledningen](../README.md#versions-and-local-regression-checks)
for præcise stabile udgivelser, officielle kilder og de valgfrie build-argumenter til pakkespejlet.

## Lokal udvikling med Docker

Kør fra denne eksempelmappe. Brug et brugerdefineret netværk, **ikke `localhost`
for en container til at nå en anden**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Forventet: fem produkter. HTTP bruges kun til dette lokale Docker-netværk.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Overvågning

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` åbner en portalvisning; den streamer ikke terminalens logfiler.
Node SDK'et skal startes **før Express og Axios indlæses**. Application
Insights 3.17.1 understøtter den testede Node.js 26.15.0-runtime (dets Node 26-engineinterval
er `^26.12.1`).
`1.0.0-beta.47`, hvilket matcher afhængigheden i Azure Monitor 1.21.0, og OpenTelemetry API
på `1.9.1`, inden for SDK 2.x-peerområdet. Eksportøren `beta.48` introducerer SDK 3.x-afhængigheder; tilladelse af begge API-generationer i denne afhængighedsgraf medførte registrerings
fejl og en tracer-provider, der ikke gjorde noget. Behold disse kompatibilitetsbegrænsninger, indtil
en SDK-opdatering består regressionstesten for aktiveret telemetri.
En SDK-opdatering består regressionstesten for aktiveret telemetri.
HTTP-instrumenteringsoverstyringen fastlåser `@opentelemetry/instrumentation-http` til
`0.222.0` for at afhjælpe [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Denne udgivelse maskerer kendte følsomme forespørgselsparametre, såsom legitimationsoplysninger i signerede URL'er
fra spans for indgående anmodninger. Regressionstesten for telemetri kontrollerer denne
maskering, samtidig med at ikke-følsomme forespørgselsparametre bevares.

Node-SDK'et indsamler gatewayanmodninger/afhængigheder. Python bruger den understøttede
`microsoft-opentelemetry` distro, ikke det udfasede OpenCensus. Før Flask oprettes,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
konfigurerer automatisk Flask-anmodningsinstrumentering, understøttet afhængighedsinstrumentering og programlogfiler. Importér
Importér `Flask` **efter** dette kald: instrumenteringskomponenten
instrumenteringskomponenten erstatter `flask.Flask`, så en tidligere `from flask import Flask`
beholder en ikke-instrumenteret klasse, selvom logning og HTTP-afhængigheder fungerer.
Distroen læser
`APPLICATIONINSIGHTS_CONNECTION_STRING` fra miljøet, indsat som en
Container Apps-hemmelighed af Bicep. Der startes ingen telemetrieksportør, når denne værdi
mangler, så lokale tests fungerer offline. Node- og Python-instrumentering bør
videreformidle standard-sporingskontekst; Azure-indlæsning og korrelation på tværs af tjenester
kræver stadig verifikation af implementeringen.

Indgående HTTP SERVER-spans bør udfylde `requests`; udgående HTTP CLIENT
spans udfylder `dependencies`. Python `logger.info` meddelelser udfylder `traces`,
ikke `requests`, selv når deres tekst siger “Request”. Gateway `console.log`
meddelelser forbliver stdout-logge; konsoltelemetri er ikke aktiveret. Sampling og
forsinkelse i indlæsningen betyder, at disse tabeller ikke nødvendigvis har samme antal rækker.
En ikke-indstillet runtime `OTEL_SERVICE_NAME` giver en fallbackrolle såsom
`unknown_service:python3.15`; dette betyder ikke i sig selv, at sporing af anmodninger er brudt.
Denne runtimevariabel bliver på nuværende tidspunkt hverken injiceret af Bicep eller mappet fra azd env.

I Application Insights Logs, generer forespørgsler og inspicer:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

For Python-applikationsbeskeder:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Tillad forsinkelse i indtag og sampling; forvent ikke et præcist antal forespørgsler eller en
garanteret latenstid. Ingen brugerdefinerede alarmer eller dashboards er konfigureret.

## Praktiske øvelser

### Øvelse 1: Ændr kataloget

**Startpunkt:** `src/product-service/main.py`.
**Mål:** verificer uafhængig tjenesteudrulning.
Skift Laptop’s lager fra 50 til 49 i den faste `products`-liste, kør
`azd deploy product-service`, og foretag derefter en forespørgsel `${GATEWAY_URL}/api/products/1`.

**Succes kriterier / løsning:** HTTP 200 med `"stock":49`. Gendan 50 og udrul igen.
**Almindeligt problem:** redigerer gateway’en i stedet for tjenesten, der ejer kataloget.
Dette ændrer kildedata, ikke en vedvarende lagerdatabase.

### Øvelse 2: Verificer replika-konfiguration

**Startpunkt:** `infra/app/product-service.bicep`.
**Mål:** observer en infrastrukturændring uden at gætte på autoskalering.
Skift `minReplicas: 1` til `minReplicas: 2`, kør `azd up`, og derefter:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Succes kriterier:** konfigureret minimum er 2 og maksimum forbliver 10.
Gendan minimum 1 og kør `azd up`.
**Almindeligt problem:** `azd deploy` alene anvender ikke ændringer til urelateret delt
infrastruktur. Indstil ikke `maxReplicas` til nul som en fejlsimuleringsmetode.
Dette verificerer konfigurationsændringer, ikke en belastningstest eller et garanteret øjeblikkeligt replikaantal.

### Øvelse 3: Test håndtering af utilgængelig tjeneste lokalt

**Startpunkt:** begge lokale Docker-containere ovenfor kører.
**Mål:** skelne backend-fejl fra et manglende produkt.
Stop kun produktcontaineren:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Succes kriterier:** mens stoppet, returnerer gateway 503 med
`"error":"Product service unavailable"`; efter genstart returnerer listen 200.
Prøv igen efter kort opstartsforsinkelse, hvis nødvendigt.
**Almindeligt problem:** at stoppe gateway’en tester en anden fejl (ingen HTTP-svar).

## Omkostninger og mangler til produktion

Standard minimum replikaer holder computeren kørende. Registry og overvågning medfører også
omkostninger. Der er ikke et valideret fast $50/måned totalt: estimer regional CPU/hukommelse,
replika-timer, forespørgsler, registry og logopbevaring i
[Azure prisberegner](https://azure.microsoft.com/pricing/calculator/).
Slet læringsressourcer omgående.

Produktionsarbejde omfatter autentificering/autorisation, afgrænsede administrerede identiteter,
vedvarende data, input/validering af svar, kontrol af observerbarhed,
belastnings-/og fejltest, CI/CD, alarmer og gendannelsesprocedurer. Tilføjelse af en ordre
tjeneste, kø eller database er en separat implementeringsopgave, ikke en færdig
øvelse eller en funktion, der allerede er tilgængelig her.

## Fejlfinding og oprydning

- **Billede ikke fundet under første klargøring:** bootstrap bør bruge det offentlige billede;
  bekræft standardværdierne for hovedbilledparameteren og tilknytningerne i implementeringsmodulet.
- **503-produkter:** kontrollér produktloggene, billedrevisionen og den injicerede interne HTTPS-URL.
- **404 – uventet sti:** produktets API er skrivebeskyttet; bekræft ruten, ikke en ikkeeksisterende CRUD-handler.
- **Ingen telemetri:** undersøg forbindelsesstrenge under kørsel uden at eksponere dem, og
  tillad forsinkelse af dataindlæsningen. Bekræft, at miljøvariablen med forbindelsesstrengen er
  til stede før opstart; lokale kørsler lader bevidst telemetri være deaktiveret.
  Sørg for, at SDK-opstart sker før framework-importer, og installér den fastlåste afhængighedsfil
  med `npm ci`; blandede generationer af OpenTelemetry API'et kan lydløst deaktivere
  Node-udbyderen. Loggede traces beviser ikke i sig selv Flask-instrumentering af anmodninger.

Fra denne prøve-mappe:

```bash
azd down
```

Gennemgå sletningsanmodninger og verificer, at den dedikerede ressourcegruppe fjernes.

[Forrige: Flask API](../../../../../examples/container-app/simple-flask-api) · [Næste: Database app](../../../../../examples/database-app) ·
[AI-udvikling](../../../docs/chapter-02-ai-development/README.md) ·
[Kursus hjem](../../../README.md) · [Rapporter et problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->