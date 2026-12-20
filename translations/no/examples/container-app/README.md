# Eksempler på distribusjon av containerapplikasjoner med AZD

Denne katalogen inneholder to læringseksempler med kildekode, Dockerfiler,
Bicep-infrastruktur, og `azure.yaml`. Ingen av dem er produksjonsklare.

## Velg et eksempel

| Eksempel | Hva som er implementert | Forutsetninger |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | Enkel Python CRUD API, elementer i minnet, helsesjekker, HTTP-skalering | Grunnleggende CLI- og HTTP-kunnskap |
| [To-tjenesters mikrotjenester](../../../../examples/container-app/microservices) | Node.js gateway, intern skrivebeskyttet Python produkttjeneste, telemetri og skalering | Fullfør først enkeltjeneste-eksempelet |

Sett av 30–60 minutter inkludert oppsett og verifisering. Tider for Azure-provisjon varierer.

## Forutsetninger

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) for verifiseringskommandoer
- Docker med kjørende daemon for bygging av disse containerbildene
- Et Azure-abonnement med rettigheter til å opprette ressurser og tilstrekkelig regional kvote
- Bash for shelleksempelene, eller tilsvarende PowerShell-kommandoer

```bash
azd version
az version
docker info
azd auth login
az login
```

De to verktøyene har separate påloggingsøkter. Bruk en oppdatert stabil versjon av azd; den nåværende
validerte utgivelsen på gjennomgangstidspunktet (2026-12-10) er 1.40.1. Eldre påstander om minimumsversjon er ikke en
kompatibilitetsgaranti.

## Kom raskt i gang

Fra repository-roten:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Forventet: HTTP 200 med `"status": "healthy"`. Følg sample README for å opprette,
lese, oppdatere og slette et element, og for å inspisere logger.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Innledende provisjonering bruker et offentlig hello-world-bilde på port 80. Tjenestespesifikke
Bicep-parameterfiler lar `azd deploy` erstatte det med det bygde applikasjonsbildet
og riktig app-port/prober (8000 for Flask/produkt, 8080 for gateway).
Behold disse filene med deres `azure.yaml` `module`-innstillinger.

## Konfigurasjon: hva som endrer hva

`azure.yaml` velger kildemapper, språk, verter og distribusjonsmoduler.
Container CPU/minne, ingress, prober, replikaantall, og skaleringsregler defineres
i **Bicep**, ikke i vilkårlige `resources`, `scale`, eller `regions` tjenesteegenskaper.

`azd env set SOME_VALUE ...` lagrer en verdi lokalt. Den endrer bare en distribuert
ressurs når en parameter, miljøkartlegging, eller hook eksplisitt bruker denne
verdien. Disse eksemplene bruker ikke `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, eller tilpassede kanarikonfigurasjoner fra azd miljøverdier.
Rediger relevant Bicep og kjør `azd up` for å provisjonere og distribuere på nytt.

Ikke plasser applikasjonskilde under `infra/`. `project` må peke til mappen
som inneholder Dockerfilen og avhengighetsmanifestet.

## Overvåkning og kostnader

- `azd monitor --logs` åpner en portalvisning; det er ikke en loggstrøm i terminalen.
  Bruk `az containerapp logs show --follow` med det faktiske ressursnavnet.
- Det enkle API-et skriver stdout-logger som samles inn via Container Apps/Log Analytics.
  Den klargjorte Application Insights-ressursen instrumenteres ikke automatisk.
- Mikrotjenestegatewayen bruker Node.js Application Insights SDK; Python-
  tjenesten bruker den støttede Microsoft OpenTelemetry-distroen for Flask-forespørsler,
  støttede avhengigheter og programlogger når tilkoblingsstrengen er angitt.
- Skalering til null kan redusere databehandlingskostnadene, men containerregister og logginntak/lagring
  kan fortsatt koste penger. Standardinnstillingene for mikrotjenestene holder replikaene i gang.
  Beregn kostnadene for regionen og bruken din i
  [Azure-priskalkulatoren](https://azure.microsoft.com/pricing/calculator/).

## Avanserte mønstre — ikke inkluderte implementasjoner

Dette er designretninger, ikke ekstra lokale prosjekter eller kopieroglim-snutter:

- **Vedvarende data og autentisering:** erstatt minnebaserte lagre og legg til
  Microsoft Entra ID-autentisering/autorisasjon før produksjon.
- **Blue-green/canary:** bruk Container Apps flere-revisjonsmodus, revisjons-
  merker, trafikkvekter, helsesjekk og tilbakestillingsrutiner.
  Det er ingen `deploymentStrategy: canary` azd-konfigurasjon i disse eksemplene.
  Se [revisjonsadministrasjon](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** lag separate miljøer og apper i Bicep og design
  global ruting og datakonsistens. En tjenesteliste `regions` er ikke en azd
  distribusjonsmekanisme.
- **Kø-arbeidere:** legg til arbeiderkilde, avhengigheter, køressurser, en administrert
  identitet med dataplanelroller, og en autentisert skaleringsregel. Ikke kopier
  en tom `src/worker`-sti og forvent et kjørbart prosjekt.
- **Dapr:** provisjoner komponenter, konfigurer sidecar, installer tilpasset SDK,
  og implementer feilbehandling for tilstand/pub-sub.
- **Hemmeligheter:** bruk administrert identitet og rolleoppgaver der det er mulig. Bare det
  å opprette en Key Vault gir ikke applikasjoner tilgang eller laster hemmeligheter.

## Versjoner og lokale regresjonstester

Avbildningene bruker Node.js 26 LTS og Python 3.15. Microsoft OpenTelemetry 1.6.0
deklarerer `Python >=3.10` uten noen øvre grense; PyPI-klassifikatorene angir for øyeblikket
opp versjoner til og med 3.14, noe som ikke er en eksplisitt utelukkelse av 3.15.
Avhengighetene er låst til stabile utgivelser som ble verifisert 2026-12-10.

• **Python-API-er**: Flask 3.1.3, Werkzeug 3.1.9 og Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 og Application Insights 3.17.1.
  `npm ci` bruker den innsjekkede låsefilen som er kontrollert for integritet.
  Kompatibilitetsoverstyringer beholder eksportøren `1.0.0-beta.47` og OpenTelemetry-API-et
  `1.9.1` for SDK-ets OpenTelemetry 2.x-graf; eksportøren `beta.48` henter inn en
  inkompatibel 3.x-graf. Den faktiske regresjonstesten med aktivert SDK beskytter denne grensen.
• **Python-telemetri**: `microsoft-opentelemetry` 1.6.0 erstatter den avviklede
  `opencensus-ext-azure`. Den stabile distribusjonen inkluderer oppstrøms prerelease-versjoner av
  OpenTelemetry-instrumenteringer/eksportører; dette er den støttede pakkens
  avhengighetssett, ikke en påstand om at alle transitive pakker er GA.
• **Nedlasting av avbildninger**: hver app har sin egen brukertildelte administrerte identitet med
  registeromfang `AcrPull`; registeradministratorpassord er deaktivert. Den som distribuerer,
  hovedidentiteten trenger tillatelse til å opprette rolletildelinger i tillegg til ressurser.
  `LegacyRegistryPermissions` velger uttrykkelig ACRs RBAC-modus for `AcrPull`;
  overgang til ABAC krever andre repository-roller.

Følg først kildetestkommandoene for hvert eksempel. Deretter, fra roten av repositoriet,
kjør de delte HTTP-røyketestene mot **bare de lokale containerne dine**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publiser produktport 8000 som vertsport 8001 for de direkte produktsjekkene.
Udefinerte URL-er hopper over dette eksemplet. Stopp bare produktcontaineren din, og test deretter feil-
håndtering med `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
og samme unittest-kommando (la `PRODUCT_URL` stå udefinert). Start den på nytt etterpå.
rensede
503-feil. Ingen Azure-operasjoner eller legitimasjon er nødvendig.

Offisielle referanser: [Python-livssyklus](https://devguide.python.org/versions/),
[Node.js-utgivelser](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API- og kjøretidsstøtte](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[oppstrøms utgivelseshistorikk](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
og [Microsofts anbefaling for onboarding](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker-bygg bruker som standard offentlig PyPI/npm. Hvis miljøet ditt bruker et godkjent
anonymt speil, oppgi `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` eller
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Legg aldri legitimasjon i bygge-
argumenter, låsefiler, `.env` filer eller innsjekket kildekode. Generer npm-låsefilen på nytt
med `npm install --package-lock-only --omit-lockfile-registry-resolved` slik at
miljøspesifikke feed/konto-URL-er ikke registreres; integritetshashene beholdes.

Bicep-malene bruker stabile API-er:
[Container Apps/miljøer 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
og [ressursgrupper 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokal kompilering beviser ikke at distribusjonen lykkes; eldre Bicep-typepakker kan
gi en advarsel om at det nyeste Registry-skjemaet ikke er tilgjengelig.

### Valideringsøyeblikksbilde — 2026-12-10

Gateway-avbildningen ble bygget uten problemer på den lokale ARM64 Docker-motoren
(Node.js 26.15.0). Begge Python-avbildningene ble bygget på nytt og testet med
`--platform linux/amd64`, som kjører Python 3.15.3. Alle avbildningene kjører som UID 1000. Et godkjent anonymt
pakkespeil ble brukt fordi TLS-håndtrykk mot offentlige pakke-CDN-er mislyktes i
testmiljøet; ingen sertifikatkontroller ble deaktivert, og ingen versjoner ble nedgradert.
`azd` setter Container Apps-bygging av avbildninger til AMD64 som standard; lokale avbildningstester er ikke en
erstatning for å validere utrulling og inntak av telemetri i Azure.

• **Kildetester**: Flask 5/5, produkt 6/6, gateway 8/8 bestått, inkludert en reell
  fem sekunders tidsavbrudd på hver gateway-produktrute. Begge Python-avbildningene besto
  `python -m pip check`; gateway `npm ls --omit=dev` rapporterte ingen problemer.
• **HTTP-røykprøver**: alle tre testseriene besto mot de bygde containerne på
  dynamisk tildelte loopback-porter. Å stoppe bare produktcontaineren
  ga rensede 503-svar fra gatewayen; omstart gjenopprettet 200-svar.
  De stoppede/omstartskjøringene hoppet bevisst over de to urelaterte testseriene.
  Disse fullstack-kontrollene brukte først Python 3.14; etter oppdatering til 3.15.3,
  bestod begge Python-avbildningene kildetestene, avhengighetskontrollene og reelle
  Gunicorn HTTP CRUD/skrivebeskyttede kontroller igjen på AMD64.
• **Oppstart av telemetri**: konsolleksportøren i den installerte Microsoft-distribusjonen
  sendte ut et reelt Flask-forespørselsspan uten nettverkstilkobling. Azure-eksport og inntak ble
  ikke testet. Oppfølgingstester med aktivert telemetri gjenskapte manglende
  SERVER-spenn før rekkefølgen på rammeverksimportene ble rettet. Node krevde også et rent,
  kompatibelt OpenTelemetry-avhengighetsgraf: de tidligere blandede API-versjonene
  etterlot en no-op-leverandør til tross for beståtte HTTP-tester. Den reparerte låsefilen
  genereres uten de tidligere advarslene om peer-oppløsning, og det reelle SDK-et
  eksporterer nå lokalt registrerte forespørsels-/og avhengighetsspan med en felles trace-ID.
• **Infrastruktur**: disse kommandoene, som bare ble kjørt lokalt, kompilerte begge hovedmalene
  og tjenestemodulene deres med Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Kompilatoren advarte `BCP081` for Registry API 2026-11-01 (typer som ennå ikke finnes i
den lokale kompilatorpakken) og annonserte en nyere Bicep; ingen globale verktøy ble
oppdatert. `git diff --check -- examples/container-app` bestod.
den frakoblede lenkekontrollen validerte alle tre redigerte README-filene: 15 lokale lenker, null
feil (kjørt i en midlertidig container fordi verten manglet Markdown).
Ingen Azure-ressurs
operasjoner, skyutrulling, publisering av avbildninger eller verifisering av direkte telemetri
ble utført for disse eksemplene. Klargjøring/distribusjon og Azure RBAC-propagasjon
forblir separate integrasjonskontroller.

## Rydding

Fra sample-katalogen:

```bash
azd down
```

Gå gjennom slettingsmeldinger og bekreft at den dedikerte ressursgruppen fjernes.
Ikke bruk disse eksemplene som produksjonsgrunnlag uten ytterligere design og tester.

[Eksempelliste](../README.md) · [Kurs Hjem](../../README.md) ·
[Container Apps dokumentasjon](https://learn.microsoft.com/azure/container-apps/) ·
[Rapporter et problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->