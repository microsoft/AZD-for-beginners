# Eksempler — engelskspråklig kildekode og Azure-eksempler

Dette er læringseksempler, ikke produksjonssertifiserte applikasjoner. Les forutsetningene for hvert
eksempel, begrensningene, kostnadene og instruksjonene for opprydding før du
kjører kommandoer. Kontroller tilgjengelighet og kvoter for Azure i abonnementet ditt.

- [Kursets hjemmeside](../README.md)
- [Installasjon](../docs/chapter-01-foundation/installation.md)
- [Feilsøking](../docs/chapter-07-troubleshooting/common-issues.md)

## Hva som faktisk finnes lokalt

Det finnes **fire applikasjonseksempler** og **ett infrastrukturskjelett**:

| Eksempel | Lokal implementasjon | Læringsfokus | Nivå |
|---|---|---|---|
| [Enkel Flask-API](../../../examples/container-app/simple-flask-api) | Flask CRUD-API, Dockerfile, Bicep, `azure.yaml` | Containerdistribusjon, prober, logger | Nybegynner |
| [Mikrotjenester med to tjenester](../../../examples/container-app/microservices) | Node.js-gateway og skrivebeskyttet Python-produkttjeneste, Dockerfiles, Bicep, `azure.yaml` | Intern HTTPS-kommunikasjon, uavhengig skalering | Middels |
| [Databaseapp](../../../examples/database-app) | Flask lese-API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL-tilkobling, initialisering, logger | Middels |
| [Azure OpenAI-chat](../../../examples/azure-openai-chat) | Lokal Python-CLI, Foundry-konto uten passord/prosjekt/modell-Bicep, kun infrastruktur `azure.yaml` | Entra-autentisering, v1 Responses, chatlogg | Middels |
| [Detaljhandelsinfrastruktur](../../../examples/retail-multiagent-arm-template) | ARM-mal, parametere, Bash-distribusjonsskript; **kun hello-world-containere** | Infrastruktur for en fremtidig applikasjon med flere agenter | Avansert |

Scenarioet for [detaljhandel](retail-scenario.md) er en **arkitekturplan**, ikke en
fullstendig implementasjon med flere agenter. Ingen detaljhandelsagentkode, chatfront-end eller rutermodul
API, søkedatapipeline, evaluerings-CLI, automatisk failover eller produksjonsherding
er inkludert. Dette må utformes, bygges og testes separat.

Oversikten over [mikrotjenestene](microservices/README.md) viser til det kjørbare
eksempelet med to tjenester; det er ikke en egen distribusjonskatalog.

## Hva som er validert

Valideringsrapporten fra [10. desember 2026](VALIDATION.md) oppgir de nøyaktige kontrollene
for hvert lokale program med azd 1.40.2. Disse omfatter reelle HTTP-kontroller,
modellkall uten passord, SQL-persistens- og administrert identitet-kontroller samt
telemetri på tvers av tjenester der dette er implementert. Chatprogrammet er fortsatt en
lokal CLI som kaller Azure, ikke en webapplikasjon som er driftet.

Detaljhandelseksempelet har dokumentasjon på vellykket inferens for lagerbeholdning og innebygginger, men
det komplette skjelettet for flere regioner er fortsatt blokkert, og det finnes ingen fungerende agentapplikasjon
der. Et fullstendig bygg av dev-container-imaget lykkes også, med en dokumentert
begrensning knyttet til pakkenettverk etter opprettelse. Behandle et kildekodebygg, et imagebygg,
en live tjenestekontroll og en fullstendig Azure-distribusjon som ulike resultater.

## Anbefalt læringsløp

1. Distribuer Flask-API-en og kontroller `/health` og CRUD-operasjoner.
2. Distribuer databaseappen og kontroller de fem forhåndsutfylte produktene.
3. Distribuer eksempelet med to tjenester og kontroller forespørsler fra gatewayen til produkttjenesten.
4. Opprett chatressursene og kjør den interaktive CLI-en **lokalt**.
5. Studer detaljhandelsplanen etter at du har fullført de fungerende eksemplene.

Beregn omtrent 30–60 minutter per applikasjonseksempel, inkludert forutsetninger og
verifisering. Implementering av detaljhandelseksempelet er et separat utviklingsprosjekt, ikke en
30-minutters workshop. Det tar omtrent 2–3 timer å lese arkitekturen; implementering
og produksjonsklargjøring kan ta betydelig lengre tid enn de veiledende
80–120 utviklingstimene som er angitt i veiledningen.

## Hurtigstart

Fra rotkatalogen til repositoriet, for det første containereksempelet:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Forventet: HTTP 200 og JSON som inneholder `"status": "healthy"`.
Docker må kjøre for at du skal kunne bygge den lokale containeren.

For chat følger du [chat-README-filen](azure-openai-chat/README.md): bruk
`azd provision`, last inn det ikke-hemmelige endepunktet/fra distribusjonsutdataene, logg på med
Azure CLI, installer `src/requirements.txt`og kjør `python src/chat.py`.
Det finnes ingen driftet chattjeneste og ingen API-nøkkel å hente.

For detaljhandelseksempelet bruker du [ARM-veiledningen](retail-multiagent-arm-template/README.md).
Den har ingen `azure.yaml` og er **ikke** distribuert eller fjernet av `azd up`/`azd down`.

## Kostnader og begrensninger

- Alle distribusjoner oppretter Azure-ressurser som koster penger. Skalering til null gjelder bare
  appens datakraft; den fjerner ikke kostnader for register, database, lagring, søk eller logger.
- Nøyaktige priser avhenger av region, valuta, trafikk, modellens/SKU og oppbevaringstid.
  Bruk [Azure-priskalkulatoren](https://azure.microsoft.com/pricing/calculator/)
  før distribusjon, og konfigurer et budsjett i Azure Cost Management.
- Flask CRUD-data lagres i minnet, er begrenset til én worker og maksimalt én replika som
  standard. Dataene forsvinner ved omstart eller skalering til null. Dette er ikke varig lagring.
- Produkttjenesten eksponerer bare GET-endepunkter. Ingen bestillingstjeneste, brukertjeneste,
  database, Service Bus, C#eller Go-implementasjon er inkludert.
- Application Insights-ressurser instrumenterer ikke automatisk alle applikasjoner.
  Se hvert eksempel for informasjon om hvilken telemetri som faktisk sendes ut.
- Eksemplene implementerer ikke autentisering av applikasjoner. Legg til identitet, autorisasjon,
  varig lagring, nettverkskontroller, tester og driftsrutiner før produksjonssetting.

## Eksterne Azure-eksempler — klon separat

Disse lenkene viser til separate repositorier, **ikke lokale eksempler**.
Vedlikeholderne deres har ansvar for oppsettsinstruksjoner, implementering, avhengigheter og kostnader.

| Eksempel | Fokus |
|---|---|
| [Node.js + MongoDB-oppgaveliste](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js-applikasjon med database |
| [C# + SQL-oppgaveliste](https://github.com/Azure-Samples/todo-csharp-sql) | C# og Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statisk grensesnitt med C# Functions og SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Serverløs Python-applikasjon |
| [Container Apps-butikk-API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Containerbasert butikkbackend |
| [Hurtigstart for AI-chat](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI-chatapplikasjon |
| [Hurtigstart for AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentapplikasjon |
| [Søk + OpenAI-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG med søk og kildehenvisninger |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Eksempel på samtale-AI |
| [Java på Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java-mikrotjenester |

**Status hos oppstrømsprosjektene kontrollert 10. desember 2026:** de fire `todo-*` repositoriene
og `contoso-chat` i denne tabellen er **arkivert**. Behold dem kun som historiske
referanser, ikke som utgangspunkt for nye distribusjoner. De fem andre repositoriene
er ikke arkivert. Den [festede oppfølgingen](VALIDATION.md#external-source-pins-and-validation-scope)
registrerer 11 fullførte byggkontroller av komponenter/av 20, inkludert alternative
offentlige pakketransporter. Ni enheter er fortsatt blokkert; ingen av disse eksterne
applikasjonene fikk en ny Azure-distribusjon i denne revisjonen.

Finn flere prosjekter i [AZD-malgalleriet](https://azure.github.io/awesome-azd/).
Ikke gå ut fra at et eksternt prosjekt støtter `azd` uten å kontrollere den gjeldende README-filen.

## Repositoriets struktur

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

Det finnes ingen felles `configurations/`, `scripts/`, eller testkatalog som denne
indeksen lover. Faktiske filer og valgfrie utvidelsesideer er beskrevet i hver veiledning.

## Opprydding

For de fire AZD-eksemplene kjører du dette **fra katalogen til det valgte eksempelet**:

```bash
azd down
```

Se gjennom bekreftelsen på sletting. For detaljhandelseksempelet sletter du bare den dedikerte ressursgruppen
du opprettet, ved å følge instruksjonene i ARM-veiledningen. Kontroller Azure Cost Management
etter oppryddingen; faktureringsdata kan komme senere. Kontroller at slettingen er fullført,
ikke bare sendt inn. Ikke fjern gjenbrukte Foundry-prosjekter eller slett
elementer som er slettemerket, uten en separat eierskapsvurdering og uttrykkelig godkjenning.

## Bidrag

Inkluder kildekode, infrastruktur, distribusjonskonfigurasjon, praktiske oppsetts- og
verifiseringstrinn, begrensninger og instruksjoner for opprydding for hvert applikasjons-
eksempel. Merk arkitekturmateriale og ufullstendige kodeutdrag tydelig.
Ikke hev at noe er produksjonsklart uten distribusjons-, funksjons- og driftstester.

[Vanlige spørsmål](../resources/faq.md) · [Studieveiledning](../resources/study-guide.md) ·
[Rapporter et problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->