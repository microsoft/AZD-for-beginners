# Två-tjänsts mikrotjänster — Azure Container Apps

**Nivå:** Mellan · **Tid:** 45–60 minuter inklusive setup

Detta inlärningsexempel implementerar en **Node.js API Gateway** och en **skrivskyddad Python
Produktjänst**. Källkod, Dockerfiles, Bicep och azd-konfiguration ingår.
Det är inte ett produktionshärdat system.

## Vad du kommer att lära dig

- Distribuera två tjänster oberoende av varandra.
- Använd ett internt backend FQDN över HTTPS.
- Verifiera svar för framgång, ej hittad och otillgänglig tjänst.
- Förstå telemetri och oberoende skalningsgränser.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Produktkatalogen innehåller fem fasta produkter i minnet. Det finns **inga POST,
PUT eller DELETE-handlers**, databas, Service Bus, order-/användare-/notifikationstjänst,
C# eller Go-kod. Dessa är framtida utvecklingsidéer, inte medföljande funktioner.
Gatewayen autentiserar inte användare; intern ingång är inget substitut
för applikationsauktorisering.

## Förutsättningar

Slutför den [enda Flask-API:n](../../../../../examples/container-app/simple-flask-api) först.
Installera en aktuell stabil version av azd (validerad version den 2026-12-10: 1.40.1), Azure CLI,
och Docker med daemonen igång. Du behöver en Azure-prenumeration, behörighet för resurs
skapande och rolltilldelning samt regional kvot för Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Använd samma prenumeration i båda CLI-verktygen. Kommandon nedan använder Bash.

## Distribuera och verifiera

Från rotmappen i depån:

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

**Framgång:** health 200; list 200 med **fem** produkter; produkt 1 är en Laptop
prissatt till 999,99 med lager på 50; okänd produkt ger 404.
Beskrivningar ingår i svaren; tidsstämplar varierar.

Initial provision använder publika hello-world images på port 80 så att det inte
försöker hämta icke-existerande images från ett tomt register. Tjänstspecificerade Bicep-moduler
och parameterfiler ersätter dem med byggda images och app-portar/prober under
`azd deploy`. Huvudparametrar bevarar publicerade imagenamn för senare provisionering.

För integreringen är de huvudsakliga indata fortfarande `environmentName`, `location`,
`apiGatewayImage`, och `productServiceImage`. Bildvärdena binds till
`SERVICE_API_GATEWAY_IMAGE_NAME` och `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Tjänsteparametrar använder `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, och `PRODUCT_SERVICE_HOST` utdata. Registerslutpunkten
är `AZURE_CONTAINER_REGISTRY_ENDPOINT`; den offentliga verifieringsslutpunkten är
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` är en intern HTTPS-URL.
Det finns inga nya användaruppgifter eller provisioneringsparametrar.

## Tjänster och nätverk

| Tjänst | Exponerade ändpunkter | Standardresurser |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 repliker |
| Produkt | GET `/`, `/health`, `/products`, `/products/<id>` | 0,5 vCPU, 1 GiB, 1–10 repliker |

Produkt-ingress har `external: false` och `allowInsecure: false`. Bicep injicerar
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` i gatewayen. HTTP skulle
omdirigera; HTTPS matchar den konfigurerade ingressen. Ett kort DNS-namn måste överensstämma med
**det faktiska Container App-namnet**, inte den logiska tjänstnyckeln `product-service`.
Försök inte att anropa den interna URL:en direkt från din laptop.

Gatewayen har en timeout på fem sekunder för produktanrop. Saknade produkt-ID:n
ger 404; transportfel/övriga backendfel returnerar 503. Gatewayen
`/health` kontrollerar bara gatewayen, inte backendens tillgänglighet.
Svar avslöjar inte backendadresser eller undantagsdetaljer. Felaktig JSON
returnerar 400, en JSON-kropp som är för stor returnerar 413 och okända rutter returnerar JSON 404.

## Filer och konfiguration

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

Skalning, CPU/minne, portar och prober ställs in i `infra/app/*.bicep`. Ändra dessa
filer och kör `azd up` för att applicera infrastrukturen och göra om deploy. Det finns ingen
`GATEWAY_MAX_REPLICAS` miljövariabelparameter i detta exempel.

För kodändringar endast:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node-avbildningen använder Node 26 LTS; Python-avbildningen använder Python 3.15, vilket uppfyller
Microsoft OpenTelemetry 1.6.0:s `Python >=3.10` krav. Båda körs som icke-root-användare och binder till
`0.0.0.0`. Ingress/prober använder port 8080 (gateway) och 8000 (produkt), respektive.
Hämtning av privata avbildningar använder separata hanterade identiteter med behörighet begränsad till registret `AcrPull`,
inte lösenord för registeradministratören. Registeradministratörskontot är inaktiverat.

För regressionstester av källkod, använd Python 3.15 och Node.js 26.12.1 eller senare versioner i 26.x lokalt:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Förväntat: sex produkttester och åtta Node-testresultat går igenom. Gateway-tester
testar en lokal testbackend, inklusive tidsgräns, frånkoppling, backendfel 500,
404, ogiltiga ID:n, felaktig JSON och för stora indata. De kräver inga Azure-
autentiseringsuppgifter. Regressionstester för aktiverad telemetri testar också de riktiga SDK:erna i nya
processer och samlar in spans lokalt i stället för att skicka dem till Azure.
Se [versions- och HTTP-testguiden](../README.md#versions-and-local-regression-checks)
för exakta stabila versioner, officiella källor och de valfria byggargumenten för paketspegling.

## Lokal utveckling med Docker

Kör från denna exempel-mapp. Använd ett användardefinierat nätverk, **inte `localhost`
för att en container ska nå en annan**:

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

Förväntat: fem produkter. HTTP används endast för detta lokala Docker-nätverk.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Övervakning

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` öppnar en portalvy; den strömmar inte terminalloggar.
Node SDK måste starta **innan Express och Axios läses in**. Application
Insights 3.17.1 stöder den testade Node.js 26.15.0-körmiljön (dess Node 26-motor
intervall är `^26.12.1`). npm-åsidosättningarna håller avsiktligt dess exporter på
`1.0.0-beta.47`, vilket matchar beroendet för Azure Monitor 1.21.0, och OpenTelemetry API
på `1.9.1`, `beta.48` introducerar SDK 3.x
beroenden; att tillåta båda API-generationerna i den här grafen orsakade registrerings
fel och en no-op-tracer-provider. Behåll dessa kompatibilitetsbegränsningar tills
en SDK-uppdatering klarar regressionstestet för aktiverad telemetri.
Åsidosättningen för HTTP-instrumentering låser `@opentelemetry/instrumentation-http` till
`0.222.0` för att åtgärda [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Den här versionen maskerar kända känsliga frågeparametrar, till exempel signerade URL:ers
autentiseringsuppgifter, från spann för inkommande begäranden. Regressionstestet för telemetri kontrollerar denna
maskering samtidigt som okänsliga frågeparametrar bevaras.

Node SDK samlar in gateway-förfrågningar/beroenden. Python använder den stödda
`microsoft-opentelemetry` distributionen, inte den utfasade OpenCensus. Innan Flask skapas,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
konfigurerar automatisk instrumentering av Flask-förfrågningar, stöd för beroende-
instrumentering och programloggar. Importera `Flask` **efter** det anropet: instrumenteringskomponenten
ersätter `flask.Flask`, så en tidigare `from flask import Flask`
behåller en oinstrumenterad klass även om loggning och HTTP-beroenden fungerar.
Distributionen läser
`APPLICATIONINSIGHTS_CONNECTION_STRING` från miljön, som injiceras som en
Container Apps-hemlighet med Bicep. Ingen telemetriexportör startas när det värdet
saknas, så lokala tester fungerar offline. Instrumenteringen för Node och Python bör
vidarebefordra standardiserad spårningskontext; insamling i Azure och korrelation mellan tjänster
kräver fortfarande verifiering vid driftsättning.

Inkommande HTTP SERVER-spaner bör fylla `requests`;
spaner fyller `dependencies`. Python `logger.info` meddelanden fyller `traces`,
inte `requests`, även när deras text säger ”Request”. Gateway- `console.log`
meddelanden förblir stdout-loggar; konsoltelemetri är inte aktiverad. Sampling och
fördröjning vid inläsning innebär att dessa tabeller inte nödvändigtvis har samma antal rader.
En runtime-variabel som inte är inställd `OTEL_SERVICE_NAME` ger en reservroll som
`unknown_service:python3.15`; detta betyder inte i sig att spårning av begäranden är trasig.
Den runtime-variabeln injiceras för närvarande inte av Bicep och mappas inte från azd env.

I Application Insights Logs, generera förfrågningar och inspektera:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

För Pythons applikationsmeddelanden:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Tillåt bearbetningsfördröjning och sampling; förvänta dig inte exakt begärandeantal eller
garanterad latens. Inga anpassade larm eller dashboards är konfigurerade.

## Praktiska övningar

### Övning 1: Ändra katalogen

**Utgångspunkt:** `src/product-service/main.py`.
**Mål:** verifiera oberoende tjänstdistribution.
Ändra Laptops lager från 50 till 49 i den fasta `products` listan, kör
`azd deploy product-service`, sedan gör en förfrågan på `${GATEWAY_URL}/api/products/1`.

**Framgångskriterier / lösning:** HTTP 200 med `"stock":49`. Återställ till 50 och distribuera om.
**Vanligt problem:** redigera gatewayen istället för tjänsten som äger katalogen.
Detta ändrar källdata, inte en persistent inventariedatabas.

### Övning 2: Verifiera konfiguration av repliker

**Utgångspunkt:** `infra/app/product-service.bicep`.
**Mål:** observera en infrastrukturförändring utan gissning om autoskalning.
Ändra `minReplicas: 1` till `minReplicas: 2`, kör `azd up`, sedan:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Framgångskriterier:** konfigurerat minimum är 2 och maximum förblir 10.
Återställ minimum till 1 och kör `azd up`.
**Vanligt problem:** `azd deploy` ensam tillämpar inte ändringar på orelaterad delad
infrastruktur. Sätt inte `maxReplicas` till noll som fel-simulering.
Detta verifierar konfiguration, inte ett belastningstest eller garanterat ögonblickligt replikantal.

### Övning 3: Testa hantering av otillgänglig tjänst lokalt

**Utgångspunkt:** båda lokala Docker-containrarna ovan körs.
**Mål:** skilja backend-fel från en saknad produkt.
Stoppa endast produktcontainern:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Framgångskriterier:** medan den är stoppad returnerar gateway 503 med
`"error":"Product service unavailable"`; efter omstart returnerar listan 200.
Försök igen efter en kort uppstartsfördröjning om nödvändigt.
**Vanligt problem:** att stoppa gatewayen testar ett annat fel (ingen HTTP-svar).

## Kostnader och produktionsluckor

Standardminimum av repliker håller beräkningen igång. Register och övervakning medför också
kostnader. Det finns inget validerat fast pris på 50 USD/månad totalt: uppskatta regional CPU/minne,
repliktimmar, förfrågningar, register och loggarkivering i
[Azure prisräknare](https://azure.microsoft.com/pricing/calculator/).
Ta bort inlärningsresurser snabbt.

Produktionsarbete omfattar autentisering/auktorisering, hanterade identiteter med begränsat omfång,
beständiga data, indata/validering av svar, verifiering av observerbarhet,
belastningstestning/feltestning, CI/CD, aviseringar och återställningsprocedurer. Att lägga till en order-
tjänst, kö eller databas är en separat implementeringsuppgift, inte en färdig
övning eller en funktion som redan finns tillgänglig här.

## Felsökning och städning

- **Avbildning hittades inte vid första provisioneringen:** bootstrap bör använda den publika avbildningen;
  verifiera standardvärdena för huvudparametern för avbildningen och mappningarna i distributionsmodulen.
- **503 från products:** kontrollera produktloggarna, avbildningsrevisionen och den injicerade interna HTTPS-URL:en.
- **404 oväntad sökväg:** produkt-API:t är skrivskyddat; verifiera routen, inte en CRUD-hanterare som inte finns.
- **Ingen telemetri:** granska anslutningssträngarna under körning utan att exponera dem och
  tillåt fördröjning i inläsningen. Bekräfta att miljövariabeln för anslutningssträngen är
  tillgänglig före uppstarten; lokala körningar lämnar avsiktligt telemetri inaktiverad.
  Starta SDK:t före ramverksimporterna och installera den incheckade låsfilen
  med `npm ci`; blandade generationer av OpenTelemetry-API:t kan i tysthet inaktivera
  Node-providern. Enbart loggade spår bevisar inte att Flask-förfrågningsinstrumenteringen fungerar.

Från denna exempelmapp:

```bash
azd down
```

Granska borttagningspromptar och verifiera att dedikerad resursgrupp tas bort.

[Föregående: Flask API](../../../../../examples/container-app/simple-flask-api) · [Nästa: Databasapp](../../../../../examples/database-app) ·
[AI-utveckling](../../../docs/chapter-02-ai-development/README.md) ·
[Kursens startsida](../../../README.md) · [Rapportera ett problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->