# Twee-Service Microservices — Azure Container Apps

**Niveau:** Gemiddeld · **Tijd:** 45–60 minuten inclusief setup

Deze leersample implementeert een **Node.js API Gateway** en een **read-only Python
Product Service**. Broncode, Dockerfiles, Bicep en azd-configuratie zijn inbegrepen.
Het is geen productieklaar systeem.

## Wat je gaat leren

- Twee services onafhankelijk uitrollen.
- Gebruik een interne backend FQDN via HTTPS.
- Verifieer success-, niet-gevonden- en niet-beschikbare-service reacties.
- Begrijp telemetrie en onafhankelijke schaalbegrenzingen.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

De productcatalogus bevat vijf vaste producten in het geheugen. Er zijn **geen POST,
PUT of DELETE handlers**, database, Service Bus, order-/gebruikers-/notificatiedienst,
C#, of Go code. Dit zijn ideeën voor toekomstige ontwikkeling, geen meegeleverde functies.
De gateway authenticeren geen gebruikers; interne ingress vervangt geen
applicatie-autorisatie.

## Vereisten

Voltooi de [enkele Flask-API](../../../../../examples/container-app/simple-flask-api) eerst.
Installeer een actuele stabiele versie van azd (gevalideerde release op 2026-12-10: 1.40.1), Azure CLI,
en Docker met de daemon actief. Je hebt een Azure-abonnement en machtigingen voor resource
aanmaak en roltoewijzing, en regionale quota voor Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Gebruik hetzelfde abonnement in beide CLI-tools. De volgende commando's gebruiken Bash.

## Uitrollen en verifiëren

Vanaf de root van de repository:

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

**Succes:** health 200; lijst 200 met **vijf** producten; product 1 is een Laptop
met prijs 999,99 en voorraad 50; onbekend product geeft 404.
Beschrijvingen zijn opgenomen in reacties; tijdstempels variëren.

Initiële provisioning gebruikt openbare hello-world images op poort 80 zodat het niet probeert
afbeeldingen van een lege registry te trekken. Service-specifieke Bicep-modules
en parameterbestanden vervangen deze door gebouwde images en app-poorten/probes tijdens
`azd deploy`. De hoofparameters behouden gepubliceerde image-namen voor latere provisioning.

Voor integratie blijven de belangrijkste invoerwaarden `environmentName`, `location`,
`apiGatewayImage`, en `productServiceImage`. De afbeeldingswaarden worden gekoppeld aan
`SERVICE_API_GATEWAY_IMAGE_NAME` en `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Serviceparameters gebruiken `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, en `PRODUCT_SERVICE_HOST` uitvoer. Het register-eindpunt
is `AZURE_CONTAINER_REGISTRY_ENDPOINT`; het openbare verificatie-eindpunt is
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` is een interne HTTPS-URL.
Er zijn geen nieuwe door de gebruiker aangeleverde inloggegevens of provisioningparameters.

## Services en netwerken

| Service | Blootgestelde eindpunten | Standaard resources |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 replicas |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 replicas |

Product ingress heeft `external: false` en `allowInsecure: false`. Bicep injecteert
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` in de gateway. HTTP zou
redirecten; HTTPS komt overeen met de geconfigureerde ingress. Een korte DNS-naam moet overeenkomen met de
**werkelijke Container App-naam**, niet de logische service sleutel `product-service`.
Probeer de interne URL niet rechtstreeks vanaf je laptop te bereiken.

De gateway heeft een time-out van vijf seconden voor productaanroepen. Ontbrekende product-ID's
leiden tot 404; transportfouten/andere backendfouten leiden tot 503. De gateway
`/health` controleert alleen de gateway, niet de beschikbaarheid van de backend.
Antwoorden geven geen backendadressen of uitzonderingsdetails weer. Ongeldige JSON
resulteert in 400, een te grote JSON-body resulteert in 413 en onbekende routes geven JSON 404 terug.

## Bestanden en configuratie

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

Schalen, CPU/geheugen, poorten en probes worden ingesteld in `infra/app/*.bicep`. Pas die
bestanden aan en voer `azd up` uit om infrastructuur toe te passen en opnieuw uit te rollen. Er is geen
`GATEWAY_MAX_REPLICAS` omgevingsvariabele parameter in deze sample.

Voor code-only wijzigingen:

```bash
azd deploy product-service
azd deploy api-gateway
```

die voldoet aan
de vereiste van Microsoft OpenTelemetry 1.6.0 `Python >=3.10` . Beide draaien als niet-rootgebruikers en binden aan
`0.0.0.0`Ingress/probes gebruiken poort 8080 (gateway) en 8000 (product), respectievelijk.
Voor het ophalen van privé-images worden afzonderlijke beheerde identiteiten gebruikt met registerspecifieke `AcrPull`,
niet met wachtwoorden voor registerbeheerders. Het beheerdersaccount van het register is uitgeschakeld.

Gebruik voor regressietests van de broncode lokaal Python 3.15 en Node.js 26.12.1 of een nieuwere versie van 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Verwacht: de zes producttests en de acht Node-testresultaten slagen. Gatewaytests
testen een lokale testbackend, waaronder time-outs, verbroken verbindingen, backendfouten 500,
404-fouten, ongeldige ID's, ongeldige JSON en te grote invoer. Hiervoor zijn geen Azure-
referenties nodig. Regressietests voor ingeschakelde telemetrie testen ook de echte SDK's in nieuwe
processen, waarbij spans lokaal worden vastgelegd in plaats van naar Azure te worden verzonden.
Zie de [gids voor versies en HTTP-tests](../README.md#versions-and-local-regression-checks)
voor exacte stabiele releases, officiële bronnen en de optionele buildargumenten voor de pakketmirror.

## Lokale ontwikkeling met Docker

Voer uit vanuit deze voorbeeldmap. Gebruik een door gebruiker gedefinieerd netwerk, **niet `localhost`
om van de ene container naar de andere te bereiken**:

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

Verwacht: vijf producten. HTTP wordt alleen gebruikt voor dit lokale Docker-netwerk.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Monitoring

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` opent een portalweergave; het streamt geen terminallogboeken.
De Node-SDK moet worden gestart **voordat Express en Axios worden geladen**. Application
Insights 3.17.1 ondersteunt de geteste Node.js 26.15.0-runtime (de engine voor Node 26
heeft als bereik `^26.12.1`). De npm-overrides houden de exporter ervan bewust op
`1.0.0-beta.47`, overeenkomstig de afhankelijkheid van Azure Monitor 1.21.0, en de OpenTelemetry API
op `1.9.1`, binnen het peerbereik van SDK 2.x. De exporter `beta.48` introduceert SDK 3.x
afhankelijkheden; het toestaan van beide API-generaties in deze grafiek leidde tot registratie
fouten en een tracerprovider die niets doet. Houd deze compatibiliteitsbeperkingen aan totdat
een SDK-update slaagt voor de regressietest voor ingeschakelde telemetrie.
De override voor HTTP-instrumentatie stelt `@opentelemetry/instrumentation-http` in op
`0.222.0` om [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Deze release maskeert bekende gevoelige queryparameters, zoals verificatiegegevens voor ondertekende URL's
uit spans van binnenkomende verzoeken. De telemetrieregressietest controleert deze
maskering met behoud van niet-gevoelige queryparameters.

De Node-SDK verzamelt gatewayverzoeken/afhankelijkheden. Python gebruikt de ondersteunde
`microsoft-opentelemetry` distro, niet het verouderde OpenCensus. Voordat Flask wordt aangemaakt,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
configureert automatische instrumentatie van Flask-verzoeken, ondersteunde afhankelijkheids-
instrumentatie en applicatielogboeken. Importeer `Flask` **na** die aanroep: de
instrumentor vervangt `flask.Flask`, zodat een eerdere `from flask import Flask`
behoudt een niet-geïnstrumenteerde klasse, zelfs als logging en HTTP-afhankelijkheden werken.
De distro leest
`APPLICATIONINSIGHTS_CONNECTION_STRING` uit de omgeving, geïnjecteerd als een
Container Apps-geheim door Bicep. Er wordt geen telemetrie-exporter gestart wanneer die waarde
ontbreekt, zodat lokale tests offline werken. De instrumentatie van Node en Python moet
standaard tracecontext doorgeven; Azure-opname en correlatie tussen services
moeten nog tijdens de implementatie worden geverifieerd.

Inkomende HTTP SERVER-spans moeten worden opgenomen in `requests`; uitgaande HTTP CLIENT-
spans vullen `dependencies`. Python `logger.info` berichten vullen `traces`,
niet `requests`, zelfs wanneer hun tekst “Request” zegt. Gateway `console.log`
berichten blijven stdout-logboeken; consoletelemetrie is niet ingeschakeld. Sampling en
de vertraging bij het opnemen betekent dat deze tabellen niet noodzakelijk evenveel rijen bevatten.
Een niet-ingestelde runtimevariabele `OTEL_SERVICE_NAME` levert een fallbackrol op, zoals
`unknown_service:python3.15`; dit betekent op zichzelf niet dat requesttracing defect is.
Die runtimevariabele wordt momenteel niet door Bicep geïnjecteerd of vanuit azd env toegewezen.

In Application Insights Logs, genereer aanvragen en inspecteer:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Voor Python applicatie-berichten:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Houd rekening met vertraging bij verwerking en sampling; verwacht geen exact aantal aanvragen of een
gegarandeerde latentie. Er zijn geen aangepaste waarschuwingen of dashboards geconfigureerd.

## Praktische oefeningen

### Oefening 1: Pas de catalogus aan

**Startpunt:** `src/product-service/main.py`.
**Doel:** verifieer onafhankelijke service-uitrol.
Verander de voorraad van Laptop van 50 naar 49 in de vaste `products` lijst, voer
`azd deploy product-service` uit, en vraag `${GATEWAY_URL}/api/products/1` aan.

**Succescriteria/oplossing:** HTTP 200 met `"stock":49`. Herstel naar 50 en rol opnieuw uit.
**Veelvoorkomend probleem:** de gateway aanpassen in plaats van de service die de catalogus beheert.
Dit verandert brongegevens, niet een persistente voorraaddatabase.

### Oefening 2: Controleer replica configuratie

**Startpunt:** `infra/app/product-service.bicep`.
**Doel:** observeer infrastructuurverandering zonder te raden over autoscaling.
Verander `minReplicas: 1` naar `minReplicas: 2`, voer `azd up` uit, en dan:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Succescriteria:** geconfigureerd minimum is 2 en maximum blijft 10.
Herstel minimum naar 1 en voer `azd up` uit.
**Veelvoorkomend probleem:** `azd deploy` alleen past geen wijzigingen toe op niet-gerelateerde gedeelde
infrastructuur. Zet `maxReplicas` niet op nul als fout-simulatie.
Dit verifieert configuratie, geen load-test of gegarandeerd instantaan replica-aantal.

### Oefening 3: Test lokaal afhandelen van niet-beschikbare service

**Startpunt:** beide lokale Docker containers hierboven draaien.
**Doel:** onderscheid backend-fout van ontbrekend product.
Stop alleen de product container:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Succescriteria:** tijdens stop retourneert gateway 503 met
`"error":"Product service unavailable"`; na herstart geeft de lijst 200.
Probeer opnieuw na een korte opstartvertraging indien nodig.
**Veelvoorkomend probleem:** de gateway stoppen test een andere fout (geen HTTP antwoord).

## Kosten en productiekloof

Standaard minimum replicas houden compute draaiend. Registry en monitoring brengen ook
kosten met zich mee. Er is geen gevalideerd vast tarief van $50/maand totaal: schat regionale CPU/geheugen,
replica-uren, aanvragen, registry en logretentie in de
[Azure-prijscalculator](https://azure.microsoft.com/pricing/calculator/).
Verwijder leerresources direct.

Productiewerk omvat authenticatie/autorisatie, beheerde identiteiten met een afgebakende scope,
persistente gegevens, invoer/validatie van reacties, verificatie van waarneembaarheid,
belasting/fouttesten, CI/CD, waarschuwingen en herstelprocedures. Het toevoegen van een order
service, wachtrij of database is een afzonderlijke implementatietaak, geen afgeronde
oefening of een functie die hier al beschikbaar is.

## Probleemoplossing en opruimen

- **Afbeelding niet gevonden tijdens de eerste provisioning:** bootstrap moet de openbare image gebruiken;
  controleer de standaardwaarden van de hoofdimageparameter en de toewijzingen van de implementatiemodule.
- **503-producten:** controleer de productlogboeken, de imagerevisie en de geïnjecteerde interne HTTPS-URL.
- **404 onverwacht pad:** de product-API is alleen-lezen; controleer de route, niet een niet-bestaande CRUD-handler.
- **Geen telemetrie:** inspecteer de runtime-verbindingsreeksen zonder ze bloot te leggen en
  houd rekening met vertraging bij de ingestie. Bevestig dat de omgevingsvariabele voor de verbindingsreeks
  vóór het opstarten aanwezig is; lokale uitvoeringen laten telemetrie bewust uitgeschakeld.
  Houd de SDK-opstart vóór de frameworkimports en installeer het vastgelegde lockfile
  met `npm ci`; gemengde generaties van de OpenTelemetry-API kunnen de
  Node-provider stilzwijgend uitschakelen. Alleen traces in de logs bewijzen niet dat de Flask-requestinstrumentatie werkt.

Vanuit deze samplemap:

```bash
azd down
```

Controleer de verwijderingsprompt en verifieer dat de speciale resourcegroep is verwijderd.

[Vorige: Flask API](../../../../../examples/container-app/simple-flask-api) · [Volgende: Database app](../../../../../examples/database-app) ·
[AI ontwikkeling](../../../docs/chapter-02-ai-development/README.md) ·
[Cursus startpagina](../../../README.md) · [Rapporteer een probleem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->