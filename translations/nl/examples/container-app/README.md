# Container App-implementatievoorbeelden met AZD

Deze map bevat twee leervoorbeelden met broncode, Dockerfiles,
Bicep-infrastructuur en `azure.yaml`. Geen van beide is productieklaar.

## Kies een voorbeeld

| Voorbeeld | Wat is geïmplementeerd | Vereiste |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | Enkele Python CRUD-API, items in het geheugen, health probes, HTTP-schaalvergroting | Basiskennis CLI en HTTP |
| [Two-service microservices](../../../../examples/container-app/microservices) | Node.js gateway, interne read-only Python productservice, telemetrie en schaalvergroting | Voltooi eerst het single-service voorbeeld |

Reserveer 30–60 minuten inclusief installatie en verificatie. Azure-provisioningtijden variëren.

## Vereisten

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) voor verificatieopdrachten
- Docker met een draaiende daemon voor het bouwen van deze containerafbeeldingen
- Een Azure-abonnement met rechten om resources aan te maken en voldoende regionale quota
- Bash voor de shellvoorbeelden, of gelijkwaardige PowerShell-commando's

```bash
azd version
az version
docker info
azd auth login
az login
```

De twee tools hebben afzonderlijke aanmeldsessies. Gebruik een actuele stabiele azd; de huidige
gevalideerde release ten tijde van de beoordeling (2026-12-10) is 1.40.1. Oudere beweringen over minimumversies vormen geen
compatibiliteitsgarantie.

## Snel aan de slag

Vanuit de root van de repository:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Verwacht: HTTP 200 met `"status": "healthy"`. Volg de README van het voorbeeld om een item te creëren,
lezen, bijwerken en verwijderen, en om logs te inspecteren.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

De initiële provisioning gebruikt een publieke hello-world-afbeelding op poort 80. Service-specifieke
Bicep-parameterbestanden laten `azd deploy` deze vervangen door de gebouwde applicatieafbeelding
en de juiste app-poort/probes (8000 voor Flask/product, 8080 voor de gateway).
Bewaar deze bestanden met hun `azure.yaml` `module` instellingen.

## Configuratie: wat verandert wat

`azure.yaml` selecteert bronmappen, talen, hosts en implementatiemodules.
Container CPU/geheugen, ingress, probes, replica-aantallen en schaalregels worden gedefinieerd
in **Bicep**, niet in willekeurige `resources`, `scale` of `regions` service-eigenschappen.

`azd env set SOME_VALUE ...` slaat een waarde lokaal op. Het verandert een gedeployed
resource alleen wanneer een parameter, omgevingsmapping of hook expliciet die
waarde gebruikt. Deze voorbeelden gebruiken geen `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE` of aangepaste canary-instellingen via azd-omgevingwaarden.
Bewerk de relevante Bicep en voer `azd up` uit om opnieuw te provisionen en implementeren.

Plaats de applicatiebron niet onder `infra/`. `project` moet verwijzen naar de bron
map met de Dockerfile en afhankelijkheidsmanifest.

## Monitoring en kosten

- `azd monitor --logs` opent een portalweergave; het is geen terminal-logstream.
  Gebruik `az containerapp logs show --follow` met de daadwerkelijke resourcenaam.
- De eenvoudige API schrijft stdout-logboeken die via Container Apps worden verzameld/Log Analytics.
  De ingerichte Application Insights-resource wordt niet automatisch geïnstrumenteerd.
- De microservices-gateway gebruikt de Node.js Application Insights-SDK; de Python
  service gebruikt de ondersteunde Microsoft OpenTelemetry-distributie voor Flask-verzoeken,
  ondersteunde afhankelijkheden en toepassingslogboeken wanneer de verbindingsreeks is ingesteld.
- Schalen naar nul kan de computerkosten verlagen, maar register- en logopname/opslag
  kan nog steeds geld kosten. De standaardinstellingen voor microservices houden replica's actief.
  Schat uw regio en gebruik in de
  [Azure-prijscalculator](https://azure.microsoft.com/pricing/calculator/).

## Geavanceerde patronen — niet inbegrepen implementaties

Dit zijn ontwerpwijzen, geen extra lokale projecten of copy-and-run codefragmenten:

- **Persistente data en authenticatie:** vervang in-memory opslag en voeg
  Microsoft Entra ID authenticatie/autorisatie toe voor productie.
- **Blue-green/canary:** gebruik Container Apps multiple-revision modus, revision
  labels, verkeersgewichten, gezondheidsverificatie en rollback-procedures.
  Er is geen `deploymentStrategy: canary` azd-configuratie in deze voorbeelden.
  Zie [revision management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-regio:** maak aparte omgevingen en apps in Bicep en ontwerp
  globale routering en dataconsistentie. Een service `regions` lijst is geen azd
  implementatiemechanisme.
- **Queue workers:** voeg workerbron, afhankelijkheden, queue-resources, een beheerde
  identiteit met dataplane-rollen en een geauthenticeerde schaalregel toe. Kopieer
  geen leeg `src/worker` pad en verwacht een uitvoerbaar project.
- **Dapr:** provisioneer componenten, configureer de sidecar, installeer het overeenkomende SDK,
  en implementeer state/pub-sub foutenafhandeling.
- **Secrets:** gebruik beheerde identiteit en roltoewijzingen waar mogelijk. Alleen
  het aanmaken van een Key Vault geeft applicaties geen toegang of laadt secrets.

## Versies en lokale regressiecontroles

De images gebruiken Node.js 26 LTS en Python 3.15. Microsoft OpenTelemetry 1.6.0
specificeert `Python >=3.10` zonder bovengrens; de PyPI-classificaties vermelden momenteel
versies tot en met 3.14, wat geen expliciete uitsluiting van 3.15 is.
Afhankelijkheden zijn vastgezet op stabiele releases die zijn geverifieerd op 2026-12-10.

• **Python-API's**: Flask 3.1.3, Werkzeug 3.1.9 en Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0 en Application Insights 3.17.1.
  `npm ci` gebruikt het vastgelegde, op integriteit gecontroleerde lockbestand.
  Compatibiliteitsoverschrijvingen behouden exporter `1.0.0-beta.47` en de OpenTelemetry-API
  `1.9.1` voor de OpenTelemetry 2.x-grafiek van de SDK; exporter `beta.48` haalt een
  incompatibele 3.x-grafiek binnen. De regressietest met de daadwerkelijk ingeschakelde SDK bewaakt deze grens.
• **Python-telemetrie**: `microsoft-opentelemetry` 1.6.0 vervangt het uitgefaseerde
  `opencensus-ext-azure`. De stabiele distributie ervan bevat upstream-prerelease
  OpenTelemetry-instrumentaties/exporters; dit is wat het ondersteunde pakket aan
  afhankelijkheden bevat, en geen bewering dat elk transitief pakket GA is.
• **Image-pulls**: elke app heeft een eigen door de gebruiker toegewezen beheerde identiteit met
  registergebonden `AcrPull`; wachtwoorden voor registerbeheerders zijn uitgeschakeld. De implementerende
  principal heeft toestemming nodig om zowel roltoewijzingen als resources aan te maken.
  `LegacyRegistryPermissions` selecteert expliciet de RBAC-modus van ACR voor `AcrPull`;
  voor overschakelen op ABAC zijn andere repositoryrollen vereist.

Volg eerst de bron-testopdrachten van elk voorbeeld. Voer vervolgens vanuit de hoofdmap van de repository
de gedeelde HTTP-smoketests uit tegen **uitsluitend je lokale containers**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publiceer productpoort 8000 als hostpoort 8001 voor de directe productcontroles.
Niet-ingestelde URL's slaan dat voorbeeld over. Stop alleen je productcontainer en test foutafhandeling
met `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
en dezelfde unittest-opdracht (laat `PRODUCT_URL` leeg). Start hem daarna opnieuw.
De tests omvatten echte CRUD-bewerkingen, alleen-lezenproducten, gateway-doorsturing en gesanitiseerde
503-fouten. Er zijn geen Azure-bewerkingen of inloggegevens vereist.

Officiële referenties: [Python-levenscyclus](https://devguide.python.org/versions/),
[Node.js-releases](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[API- en runtimeondersteuning voor Microsoft OpenTelemetry 1.6.0](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[releasegeschiedenis van upstream](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
en [de onboardingaanbeveling van Microsoft](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker-builds gebruiken standaard de openbare PyPI/npm. Als uw omgeving een goedgekeurde
anonieme mirror gebruikt, geef dan `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` of
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`op. Zet nooit inloggegevens in build
argumenten, lockfiles, `.env` bestanden of gecommitteerde broncode. Genereer het npm-lockbestand
opnieuw met `npm install --package-lock-only --omit-lockfile-registry-resolved` zodat
omgevingsspecifieke feed-/account-URL's niet worden vastgelegd; integriteitshashes blijven behouden.

De Bicep-sjablonen gebruiken stabiele API's:
[Container Apps/omgevingen 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
en [resourcegroepen 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Lokale compilatie bewijst niet dat de implementatie slaagt; oudere Bicep-typebundels kunnen
waarschuwen dat het nieuwste Registry-schema niet beschikbaar is.

### Validatiesnapshot — 2026-12-10

De gateway-image is succesvol gebouwd op de lokale ARM64 Docker-engine
(Node.js 26.15.0). Beide Python-images zijn opnieuw gebouwd en getest met
`--platform linux/amd64`, met Python 3.15.3. Alle images worden uitgevoerd als UID 1000. Er is een goedgekeurde anonieme
pakketmirror gebruikt omdat TLS-handshakes met openbare pakket-CDN's mislukten in de
testomgeving; er zijn geen certificaatcontroles uitgeschakeld en er zijn geen versies gedowngraded.
`azd` stelt Container Apps standaard in op AMD64 voor het bouwen van images; lokale imagetests zijn geen
vervanging voor het valideren van de implementatie en telemetrie-inname in Azure.

• **Brontests**: Flask 5/5, product 6/6, gateway 8/8 geslaagd, waaronder een echte
  time-out van vijf seconden op elke gateway-productroute. Beide Python-images slaagden voor
  `python -m pip check`; de gateway `npm ls --omit=dev` meldde geen problemen.
• **HTTP-smoketests**: alle drie de suites slaagden tegen de gebouwde containers op
  dynamisch toegewezen loopbackpoorten. Alleen de productcontainer stoppen
  leverde opgeschoonde gateway-503-responses op; door deze opnieuw te starten werden 200-responses hersteld.
  De stop-/herstarttests sloegen opzettelijk de twee niet-gerelateerde suites over.
  Deze full-stackcontroles gebruikten aanvankelijk Python 3.14; na bijwerken naar 3.15.3,
  slaagden beide Python-images voor hun brontests, afhankelijkheidscontroles en echte
  Gunicorn HTTP CRUD-/en alleen-lezencontroles opnieuw op AMD64.
• **Telemetriestart**: de console-exporter van de geïnstalleerde Microsoft-distributie
  emitteerde offline een echte Flask-requestspan. Azure-export en -ingestie werden
  niet getest. Vervolgregressies met telemetrie ingeschakeld reproduceerden ontbrekende
  SERVER-spans voordat de importvolgorde van het framework werd hersteld. Node vereiste ook een schone,
  compatibele OpenTelemetry-afhankelijkheidsgrafiek: de eerdere gemengde API-versies ervan
  lieten ondanks geslaagde tests die alleen HTTP betroffen een no-op-provider achter. Het herstelde lockbestand
  wordt gegenereerd zonder de eerdere waarschuwingen over peer-resolutie, en de echte SDK
  exporteert nu lokaal vastgelegde verzoek/en afhankelijkheidsspans met een gedeelde trace-ID.
• **Infrastructuur**: deze alleen lokaal uitgevoerde opdrachten compileerden beide hoofdsjablonen
  en hun servicemodules met Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

De compiler waarschuwde `BCP081` voor Registry API 2026-11-01 (typen die nog niet aanwezig zijn in
die lokale compilerbundel) en een nieuwere versie van Bicep aanbevolen; er werden geen globale hulpprogramma's
bijgewerkt. `git diff --check -- examples/container-app` geslaagd. De repository heeft
alle drie bewerkte README's gevalideerd met de offline linkchecker: 15 lokale links, nul
fouten (uitgevoerd in een tijdelijke container omdat Markdown op de host ontbrak).
Er zijn geen Azure-resource
bewerkingen, cloudd implementaties, afbeeldingspublicaties of live telemetrieverificaties
uitgevoerd voor deze voorbeelden. Provisioneren/deployen en Azure RBAC-propagatie
blijven afzonderlijke integratiecontroles.

## Opruimen

Vanuit de voorbeeldmap:

```bash
azd down
```

Controleer verwijderingsprompts en bevestig dat de toegewijde resourcegroep wordt verwijderd.
Gebruik deze voorbeelden niet als productie-baseline zonder aanvullende ontwerpen en tests.

[Voorbeeldenindex](../README.md) · [Cursus startpagina](../../README.md) ·
[Container Apps documentatie](https://learn.microsoft.com/azure/container-apps/) ·
[Meld een probleem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->