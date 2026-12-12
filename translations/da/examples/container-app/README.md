# Container App-implementeringseksempler med AZD

Denne mappe indeholder to læringseksempler med kildekode, Dockerfiles,
Bicep-infrastruktur og `azure.yaml`. Ingen af dem er produktionssikre.

## Vælg et eksempel

| Eksempel | Hvad der er implementeret | Forudsætninger |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | Enkel Python CRUD API, hukommelsesbaserede elementer, helbredstjek, HTTP-skalering | Grundlæggende CLI- og HTTP-kendskab |
| [Two-service microservices](../../../../examples/container-app/microservices) | Node.js gateway, intern read-only Python produktservice, telemetri og skalering | Gennemfør først enkeltservice-eksemplet |

Afslut på 30–60 minutter inklusive opsætning og verifikation. Azure-provisioneringstider varierer.

## Forudsætninger

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) til verifikationskommandoer
- Docker med sin daemon kørende for at bygge disse containerbilleder
- Et Azure-abonnement med rettigheder til at oprette ressourcer og tilstrækkelig regional kvote
- Bash til shelleksemplerne eller tilsvarende PowerShell-kommandoer

```bash
azd version
az version
docker info
azd auth login
az login
```

De to værktøjer har separate login-sessioner. Brug en aktuel stabil azd-version; den aktuelle
validerede udgivelse på tidspunktet for gennemgangen (2026-12-10) er 1.40.1. Ældre angivelser af minimumsversioner er ikke en
garanti for kompatibilitet.

## Kom godt i gang

Fra lagerets rodmappe:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Forventet: HTTP 200 med `"status": "healthy"`. Følg eksempel-README’en for at oprette,
læse, opdatere og slette et element samt inspicere logs.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Den indledende provisionering bruger et offentligt hello-world-billede på port 80. Service-specifikke
Bicep-parameterfiler lader `azd deploy` erstatte det med det byggede applikationsbillede
og den korrekte app-port/helbredstjek (8000 for Flask/produkt, 8080 for gateway).
Behold disse filer med deres `azure.yaml` `module` indstillinger.

## Konfiguration: hvad ændrer hvad

`azure.yaml` vælger kildemapper, sprog, værter og implementeringsmoduler.
Container-CPU/hukommelse, indgående trafik, helbredstjek, replikaantal og skaleringsregler defineres
i **Bicep**, ikke i tilfældige `resources`, `scale` eller `regions` serviceegenskaber.

`azd env set SOME_VALUE ...` gemmer en værdi lokalt. Den ændrer kun en udrullet
ressource, når en parameter, miljømapping eller hook eksplicit bruger den
værdi. Disse eksempler bruger ikke `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` eller brugerdefinerede kanarieindstillinger fra azd-miljøværdier.
Rediger den relevante Bicep og kør `azd up` for at genprovisionere og implementere.

Læg ikke applikationskilde under `infra/`. `project` skal pege på den kildemappe,
der indeholder Dockerfile og afhængighedsmanifest.

## Overvågning og omkostninger

- `azd monitor --logs` åbner en portalvisning; det er ikke en logstrøm i en terminal.
  Brug `az containerapp logs show --follow` med det faktiske ressourcenavn.
- Det enkle API skriver stdout-logfiler, der indsamles via Container Apps/Log Analytics.
  Den klargjorte Application Insights-ressource instrumenteres ikke automatisk.
- Mikrotjenestegatewayen bruger Application Insights-SDK'et til Node.js; Python-
  tjenesten bruger den understøttede Microsoft OpenTelemetry-distro til Flask-anmodninger,
  understøttede afhængigheder og programlogfiler, når dens forbindelsesstreng er angivet.
- Skalering til nul kan reducere beregningsomkostningerne, men udgifter til containerregister, logindtagelse og/lagerplads
  kan stadig koste penge. Standardindstillingerne for mikrotjenesterne holder replikaer kørende.
  Få et estimat for din region og dit forbrug i
  [Azure-prisberegneren](https://azure.microsoft.com/pricing/calculator/).

## Avancerede mønstre — ikke inkluderede implementeringer

Disse er designretninger, ikke yderligere lokale projekter eller copy-and-run-snippets:

- **Vedvarende data og autentificering:** erstat hukommelseslagring og tilføj
  Microsoft Entra ID-autentificering/autorisation inden produktion.
- **Blue-green/canary:** brug Container Apps multiple-revision modus, revisions-
  labels, trafikvægte, helbredsverifikation og rollback-procedurer.
  Der er ingen `deploymentStrategy: canary` azd-konfiguration i disse eksempler.
  Se [revision management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** opret separate miljøer og apps i Bicep og design
  global routing og datakonsistens. En tjenestes `regions` liste er ikke en azd-
  udrulningsmekanisme.
- **Queue workers:** tilføj worker-kilde, afhængigheder, kø-ressourcer, en styret
  identitet med data-plane-roller og en autentificeret skalaregler. Kopier ikke
  en tom `src/worker` sti og forvent et kørbart projekt.
- **Dapr:** provisioner komponenter, konfigurer sidecar, installer passende SDK,
  og implementer tilstands-/pub-sub-fejlhåndtering.
- **Secrets:** brug styret identitet og rolle-tildelinger, hvor muligt. Bare
  at oprette en Key Vault giver ikke applikationer adgang eller indlæser hemmeligheder.

## Versioner og lokale regressionstjek

Billederne bruger Node.js 26 LTS og Python 3.15. Microsoft OpenTelemetry 1.6.0
angiver `Python >=3.10` uden en øvre grænse; dets PyPI-klassifikatorer viser i øjeblikket
versioner til og med 3.14, hvilket ikke er en udtrykkelig udelukkelse af 3.15.
Afhængighederne er fastlåst til stabile versioner, der blev verificeret den 2026-12-10.

• **Python-API'er**: Flask 3.1.3, Werkzeug 3.1.9 og Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 og Application Insights 3.17.1.
  `npm ci` bruger den indcheckede låsefil med integritetskontrol.
  Kompatibilitetstilsidesættelser bevarer exporter `1.0.0-beta.47` og OpenTelemetry API
  `1.9.1` til SDK'ets OpenTelemetry 2.x-graf; exporter `beta.48` trækker en
  inkompatibel 3.x-graf ind. Den reelle regressionstest med aktiveret SDK beskytter denne grænse.
• **Python-telemetri**: `microsoft-opentelemetry` 1.6.0 erstatter den udfasede
  `opencensus-ext-azure`. Dens stabile distribution omfatter upstream-prerelease
  OpenTelemetry-instrumenteringer/eksportører; dette er den understøttede pakkes
  afhængighedssæt, ikke en påstand om, at alle transitive pakker er GA.
• **Imagehentninger**: hver app har sin egen brugertildelte administrerede identitet med
  registerafgrænset `AcrPull`; administratoradgangskoder til registreret er deaktiveret. Den udrullende
  identitet skal have tilladelse til at oprette rolletildelinger såvel som ressourcer.
  `LegacyRegistryPermissions` vælger eksplicit ACR's RBAC-tilstand til `AcrPull`;
  overgang til ABAC kræver andre lagringsplaceringsroller.

Følg først hvert eksempels kilde-/testkommandoer. Derefter skal du fra repository-roden
køre de fælles HTTP-smoketests mod **kun dine lokale containere**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Udgiv produktport 8000 som værtsport 8001 til de direkte produkttjek.
URL'er, der ikke er angivet, springer den pågældende prøve over. Stop kun din produktcontainer, og test derefter fejlhåndtering
med `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
og den samme unittest-kommando (lad `PRODUCT_URL` være udefineret). Genstart den bagefter.
Testene dækker reelle CRUD-operationer, skrivebeskyttede produkter, videresendelse via gatewayen og rensede
503-fejl. Der kræves ingen Azure-handlinger eller legitimationsoplysninger.

Officielle referencer: [Python-livscyklus](https://devguide.python.org/versions/),
[Node.js-udgivelser](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[API- og runtimeunderstøttelse for Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[upstream-udgivelseshistorik](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
og [Microsofts onboardinganbefaling](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker-builds bruger som standard det offentlige PyPI/npm. Hvis dit miljø bruger et godkendt
anonymt spejl, skal du angive `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` eller
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Læg aldrig legitimationsoplysninger i build-
argumenter, låsefiler, `.env` filer eller indsendt kildekode. Generér npm-låsefilen igen
med `npm install --package-lock-only --omit-lockfile-registry-resolved` så
miljøspecifikke feed-/konto-URL'er ikke registreres; integritetshashene bevares.

Bicep-skabelonerne bruger stabile API'er:
[Container Apps/miljøer 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
og [ressourcegrupper 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokal kompilering beviser ikke, at udrulningen lykkes; ældre Bicep-typepakker kan
advare om, at det nyeste Registry-skema ikke er tilgængeligt.

### Valideringsøjebliksbillede — 2026-12-10

Gateway-imaget blev bygget med succes på den lokale ARM64 Docker-motor
(Node.js 26.15.0). Begge Python-images blev genopbygget og testet med
`--platform linux/amd64`, som kører Python 3.15.3. Alle images kører som UID 1000. Et godkendt anonymt
pakkespejl blev anvendt, fordi TLS-handshakes med offentlige pakke-CDN'er mislykkedes i
testmiljøet; ingen certifikatkontroller blev deaktiveret, og ingen versioner blev nedgraderet.
`azd` indstiller som standard Container Apps-imagebuilds til AMD64; lokale imagetests er ikke en
erstatning for at validere udrulning og telemetriindtagelse i Azure.

• **Kildetests**: Flask 5/5, produkt 6/6, gateway 8/8 bestod, inklusive en reel
  timeout på fem sekunder på hver gateway-produktrute. Begge Python-images bestod
  `python -m pip check`; gateway `npm ls --omit=dev` rapporterede ingen problemer.
• **HTTP-smoketests**: alle tre testpakker bestod mod de byggede containere på
  dynamisk tildelte loopback-porte. Da kun produktcontaineren blev stoppet,
  returnerede gatewayen saniterede 503-svar; da den blev genstartet, blev 200-svarene gendannet.
  De stoppede/genstartede tests udelod med vilje de to uvedkommende testpakker.
  Disse fuldstackkontroller brugte først Python 3.14; efter opdatering til 3.15.3
  bestod begge Python-images deres kildetests, afhængighedskontroller og reelle
  Gunicorn HTTP CRUD/skrivebeskyttede kontroller igen på AMD64.
• **Opstart af telemetri**: den installerede Microsoft-distributions konsol-eksportør
  sendte et reelt Flask-anmodningsspan offline. Azure-eksport og -indlæsning blev
  ikke testet. Opfølgende regressionstests med telemetri aktiveret reproducerede manglende
  SERVER-spans, før rækkefølgen for framework-import blev rettet. Node krævede også en ren,
  kompatibel OpenTelemetry-afhængighedsgraf: de tidligere blandede API-versioner
  efterlod en no-op-udbyder, selvom HTTP-tests alene bestod. Den rettede låsefil
  genereres uden de tidligere advarsler om peer-afhængighedsopløsning, og det reelle SDK
  eksporterer nu lokalt registrerede anmodnings-/og afhængighedsspans med et fælles trace-ID.
• **Infrastruktur**: disse kommandoer, der kun køres lokalt, kompilerede begge hovedskabeloner
  og deres servicemoduler med Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompileren advarede om `BCP081` for Registry API 2026-11-01 (typer, der endnu ikke findes i
den lokale compilerpakke) og annoncerede en nyere Bicep-version; ingen globale værktøjer blev
opdateret. `git diff --check -- examples/container-app` bestod. Repositoriets
offline-linkkontrolprogram validerede alle tre redigerede README-filer: 15 lokale links, nul
fejl (kørt i en midlertidig container, fordi værten manglede Markdown).
Ingen Azure-ressource
handlinger, cloudimplementering, billedpublicering eller liveverifikation af telemetri
blev udført for disse eksempler. Klargøring/udrulning og Azure RBAC-propagation
forbliver separate integrationstjek.

## Oprydning

Fra eksempel-mappen:

```bash
azd down
```

Gennemgå sletningsbeskederne og bekræft, at den dedikerede ressourcegruppe fjernes.
Brug ikke disse eksempler som et produktionsgrundlag uden yderligere design og tests.

[Eksempelliste](../README.md) · [Kursusforside](../../README.md) ·
[Container Apps dokumentation](https://learn.microsoft.com/azure/container-apps/) ·
[Rapporter et problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->