# Exempel på distribution av Container App med AZD

Den här katalogen innehåller två inlärningsexempel med källkod, Dockerfiler,
Bicep-infrastruktur och `azure.yaml`. Ingen är anpassad för produktion.

## Välj ett exempel

| Exempel | Vad som är implementerat | Förutsättningar |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | Enkel Python CRUD API, objekt i minnet, hälsokontroller, HTTP-skalning | Grundläggande CLI- och HTTP-kunskaper |
| [Två-tjänsters mikrotjänster](../../../../examples/container-app/microservices) | Node.js gateway, intern read-only Python-produktjänst, telemetri och skalning | Slutför först enkel-tjänst exemplet |

Avsätt 30–60 minuter inklusive installation och verifiering. Azure-provisioneringstider varierar.

## Förutsättningar

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) för verifieringskommandon
- Docker med sin daemon igång för att bygga dessa containerbilder
- Ett Azure-abonnemang med behörighet att skapa resurser och tillräcklig regional kvot
- Bash för shellexemplen, eller motsvarande PowerShell-kommandon

```bash
azd version
az version
docker info
azd auth login
az login
```

De två verktygen har separata inloggningssessioner. Använd en aktuell stabil version av azd; den aktuella
validerade versionen vid granskningstillfället (2026-12-10) är 1.40.1. Äldre påståenden om lägsta version är ingen
kompatibilitetsgaranti.

## Kom igång snabbt

Från rotkatalogen i repository:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Förväntat: HTTP 200 med `"status": "healthy"`. Följ exempel-README för att skapa,
läsa, uppdatera och ta bort ett objekt samt inspektera loggar.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Initial provisionering använder en offentlig hello-world-bild på port 80. Tjänstespecifika
Bicep-parameterfiler låter `azd deploy` ersätta den med den byggda applikationsbilden
och rätt app-port/prober (8000 för Flask/produkt, 8080 för gateway).
Behåll dessa filer med deras `azure.yaml` `module` inställningar.

## Konfiguration: vad ändrar vad

`azure.yaml` väljer källkataloger, språk, värdar och distributionsmoduler.
Container CPU/minne, ingress, prober, replikeringsantal och skalningsregler definieras
i **Bicep**, inte godtyckliga `resources`, `scale` eller `regions` tjänsteegenskaper.

`azd env set SOME_VALUE ...` lagrar ett värde lokalt. Det ändrar bara en distribuerad
resurs när en parameter, miljökartläggning eller hook uttryckligen använder det
värdet. Dessa exempel använder inte `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` eller anpassade kanarivärden från azd-miljövärden.
Redigera relevant Bicep och kör `azd up` för att provisionera om och distribuera.

Lägg inte applikationskällkod under `infra/`. `project` måste peka på källkatalogen
som innehåller Dockerfilen och beroendemani-filen.

## Övervakning och kostnader

- `azd monitor --logs` öppnar en portalvy; det är inte en terminalbaserad loggström.
  Använd `az containerapp logs show --follow` med det faktiska resursnamnet.
- Det enkla API:et skriver stdout-loggar som samlas in via Container Apps/Log Analytics.
  Den provisionerade Application Insights-resursen instrumenteras inte automatiskt.
- Mikrotjänstgatewayen använder Node.js Application Insights SDK; Python
  tjänsten använder den Microsoft OpenTelemetry-distribution som stöds för Flask-förfrågningar,
  beroenden som stöds och programloggar när dess anslutningssträng har angetts.
- Skalning till noll kan minska beräkningskostnaderna, men kostnader för containerregister och logginmatning/lagring
  kan fortfarande kosta pengar. Standardinställningarna för mikrotjänsterna håller repliker igång.
  Beräkna kostnaden för din region och användning i
  [Azure-priskalkylatorn](https://azure.microsoft.com/pricing/calculator/).

## Avancerade mönster — ej inkluderade implementationer

Detta är designriktningar, inte ytterligare lokala projekt eller kopi-och-klistra-exempel:

- **Persistenta data och autentisering:** ersätt minnesbutiker och lägg till
  Microsoft Entra ID autentisering/auktorisering före produktion.
- **Blue-green/canary:** använd Container Apps flervektionsläge, viktningar för revisioner,
  trafikvikter, hälsokontroller och rollback-procedurer.
  Det finns ingen `deploymentStrategy: canary` azd-konfiguration i dessa exempel.
  Se [hantering av revisioner](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** skapa separata miljöer och appar i Bicep och designa
  global routing och datakonsistens. En tjänstelista `regions` är inte en azd-
  distributionsmekanism.
- **Köarbetare:** lägg till arbetarkälla, beroenden, köresurser, en hanterad
  identitet med data-plane-roller och autentiserad skalningsregel. Kopiera inte
  en tom `src/worker`-sökväg och förvänta dig ett körbart projekt.
- **Dapr:** provisionera komponenter, konfigurera sidecar, installera motsvarande SDK,
  och implementera felhantering för state/pub-sub.
- **Secrets:** använd hanterad identitet och rolltilldelningar där det är möjligt. Att bara
  skapa en Key Vault ger inte applikationer åtkomst eller laddar hemligheter.

## Versioner och lokala regressionstester

Avbildningarna använder Node.js 26 LTS och Python 3.15. Microsoft OpenTelemetry 1.6.0
deklarerar `Python >=3.10` utan någon övre gräns; dess PyPI-klassificeringar anger för närvarande
versioner upp till 3.14, vilket inte är ett uttryckligt uteslutande av 3.15.
Beroenden är låsta till stabila versioner som verifierades den 2026-12-10.

• **Python-API:er**: Flask 3.1.3, Werkzeug 3.1.9 och Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 och Application Insights 3.17.1.
  `npm ci` använder den incheckade integritetskontrollerade låsfilen.
  kompatibilitetsöverskrivningar behåller exportören `1.0.0-beta.47` och OpenTelemetry API
  `1.9.1` för SDK:ns OpenTelemetry 2.x-graf; exportören `beta.48` drar in en
  inkompatibel 3.x-graf. Den verkliga regressionstesten med aktiverad SDK skyddar den här gränsen.
• **Python-telemetri**: `microsoft-opentelemetry` 1.6.0 ersätter den utfasade
  `opencensus-ext-azure`. Dess stabila distribution innehåller uppströmsförhandsversioner av
  OpenTelemetry-instrumenteringar/exportörer; detta är det stödda paketets
  beroendeuppsättning, inte ett påstående om att varje transitivt paket är GA.
• **Hämtning av avbildningar**: varje app har en egen användartilldelad hanterad identitet med
  registerbegränsade `AcrPull`; registeradministratörslösenord är inaktiverade. Den distribuerande
  huvudidentiteten behöver behörighet att skapa rolltilldelningar såväl som resurser.
  `LegacyRegistryPermissions` väljer uttryckligen ACR:s RBAC-läge för `AcrPull`;
  övergång till ABAC kräver andra lagringsplatsroller.

Kör först kommandona för källtesterna i varje exempel. Kör sedan från repositoryts rot,
kör de gemensamma HTTP-smoketesterna mot **endast dina lokala containrar**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publicera produktport 8000 som värdport 8001 för de direkta produktkontrollerna.
Oangivna URL:er gör att testfallet hoppas över. Stoppa endast produktcontainern och testa sedan fel
hantering med `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
och samma unittest-kommando (lämna `PRODUCT_URL` odefinierad). Starta om den efteråt.
Testerna omfattar verkliga CRUD-operationer, skrivskyddade produkter, vidarebefordran via gatewayen och sanerade
503-fel. Inga Azure-åtgärder eller autentiseringsuppgifter krävs.

Officiella referenser: [Pythons livscykel](https://devguide.python.org/versions/),
[Node.js-versioner](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Stöd för Microsoft OpenTelemetry 1.6.0 API och runtime](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[uppströmsversionshistorik](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
och [Microsofts onboardingrekommendation](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker-byggen använder som standard det publika PyPI/npm. Om din miljö använder en godkänd
anonym spegelserver, ange `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` eller
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Lägg aldrig in autentiseringsuppgifter i bygg
argument, låsfiler, `.env` filer eller incheckad källkod. Generera om npm-låsfilen
med `npm install --package-lock-only --omit-lockfile-registry-resolved` så att
URL:er för miljöspecifika paketflödes/konton inte registreras; integritetshashar bevaras.

Bicep-mallarna använder stabila API:er:
[Container Apps/miljöer 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
och [resursgrupper 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokal kompilering bevisar inte att distributionen lyckas; äldre Bicep-typaket kan
varna för att det senaste Registry-schemat inte är tillgängligt.

### Valideringsöversikt — 2026-12-10

Gatewayavbildningen byggdes utan problem på den lokala ARM64-Docker-motorn
(Node.js 26.15.0). Båda Python-avbildningarna byggdes om och testades med
`--platform linux/amd64`, med Python 3.15.3. Alla avbildningar körs som UID 1000. En godkänd anonym
paketspegel användes eftersom TLS-handskakningarna mot offentliga paket-CDN:er misslyckades i testmiljön; inga certifikatkontroller inaktiverades och inga versioner nedgraderades.
standardmässigt ställer Container Apps-avbildningsbyggen på AMD64; lokala avbildningstester är inte en
`azd` ersättning för att validera driftsättning och inläsning av telemetri i Azure.
ersättning för att validera distribution och telemetriintag i Azure.

• **Källtester**: Flask 5/5, produkt 6/6, gateway 8/8 godkändes, inklusive en verklig
  fem sekunders tidsgräns för varje gateway- och produktrutt. Båda Python-avbildningarna klarade
  `python -m pip check`; gateway `npm ls --omit=dev` rapporterade inga problem.
• **HTTP-röktester**: alla tre testsviterna godkändes mot de byggda containrarna på
  dynamiskt tilldelade loopback-portar. Att stoppa endast produktcontainern
  ledde till sanerade 503-svar från gatewayen; när den startades om återställdes 200-svaren.
  De stoppade/omstartade körningarna hoppade avsiktligt över de två orelaterade testsviterna.
  Dessa fullstackkontroller använde först Python 3.14; efter uppdateringen till 3.15.3
  klarade båda Python-avbildningarna sina källtester, beroendekontroller och verkliga
  Gunicorn HTTP CRUD/skrivskyddade kontroller igen på AMD64.
• **Telemetristart**: konsol-exportern i den installerade Microsoft-distributionen
  skickade ut ett verkligt Flask-begäransspann offline. Azure-export och inläsning
  testades inte. Uppföljande regressionstester med telemetri aktiverad återskapade avsaknaden av
  SERVER-spann innan ramverkets importordning korrigerades. Node krävde också en ren,
  kompatibel OpenTelemetry-beroendegraf: dess tidigare blandade API-versioner
  lämnade en no-op-provider trots godkända tester som bara omfattade HTTP. Den reparerade låsfilen
  genereras utan de tidigare peer-resolution-varningarna, och det verkliga SDK:t
  exporterar nu lokalt infångade begärans-/och beroendespann med ett gemensamt trace-ID.
• **Infrastruktur**: dessa kommandon som endast kördes lokalt kompilerade båda huvudmallarna
  och deras tjänstemoduler med Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompilatorn varnade `BCP081` för Registry API 2026-11-01 (typer som ännu inte finns i
det lokala kompilatorpaketet) och rekommenderade en nyare Bicep-version; inga globala verktyg hade
uppdaterats. `git diff --check -- examples/container-app` godkändes. Projektets
offline-länkkontroll validerade alla tre redigerade README-filerna: 15 lokala länkar, noll
fel (kördes i en tillfällig container eftersom värddatorn saknade Markdown).
Inga Azure-resurs
åtgärder, molndistribution, publicering av avbildningar eller verifiering av live-telemetri
utfördes för dessa exempel. Etablering/distribution och spridning av Azure RBAC-behörigheter
är fortfarande separata integrationskontroller.

## Rensa upp

Från exempel-katalogen:

```bash
azd down
```

Granska borttagningsförfrågningar och bekräfta att den dedikerade resursgruppen tas bort.
Använd inte dessa exempel som produktionsbas utan ytterligare design och tester.

[Exempelindex](../README.md) · [Kurshemsida](../../README.md) ·
[Container Apps-dokumentation](https://learn.microsoft.com/azure/container-apps/) ·
[Rapportera ett problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->