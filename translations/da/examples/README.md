# Eksempler — engelsk kilde og Azure-eksempler

Dette er læringseksempler, ikke produktionsgodkendte applikationer. Læs hvert
eksempels forudsætninger, begrænsninger, omkostninger og oprydningsinstruktioner, før du
kører kommandoer. Tjek tilgængelighed og kvoter for Azure i dit abonnement.

- [Kursusforside](../README.md)
- [Installation](../docs/chapter-01-foundation/installation.md)
- [Fejlfinding](../docs/chapter-07-troubleshooting/common-issues.md)

## Hvad der faktisk findes lokalt

Der findes **fire applikationseksempler** og **ét infrastrukturskelet**:

| Eksempel | Lokal implementering | Læringsfokus | Niveau |
|---|---|---|---|
| [Enkel Flask-API](../../../examples/container-app/simple-flask-api) | Flask CRUD-API, Dockerfile, Bicep, `azure.yaml` | Containerudrulning, prober, logfiler | Begynder |
| [Mikrotjenester med to tjenester](../../../examples/container-app/microservices) | Node.js-gateway og skrivebeskyttet Python-produkttjeneste, Dockerfiles, Bicep, `azure.yaml` | Intern HTTPS-kommunikation, uafhængig skalering | Mellemniveau |
| [Databaseapp](../../../examples/database-app) | Flask-læse-API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL-forbindelse, initialisering, logfiler | Mellemniveau |
| [Azure OpenAI-chat](../../../examples/azure-openai-chat) | Lokal Python-CLI, adgangskodefri Foundry-konto/projekt/model-Bicep, kun infrastruktur `azure.yaml` | Entra-godkendelse, v1 Responses, chathistorik | Mellemniveau |
| [Detailhandelsinfrastruktur](../../../examples/retail-multiagent-arm-template) | ARM-skabelon, parametre, Bash-udrulningsscript; **kun hello-world-containere** | Infrastruktur til en fremtidig applikation med flere agenter | Avanceret |

Det [detailhandelsscenarie](retail-scenario.md) er en **arkitekturplan**, ikke en
komplet implementering med flere agenter. Ingen kode til detailhandelsagenter, chatfrontend, router
API, datapipeline til søgning, evaluerings-CLI, automatisk failover eller produktionsmæssig
hærdning er inkluderet. Dette skal designes, bygges og testes separat.

Den [mikrotjenesteoversigt](microservices/README.md) henviser til det kørbare
eksempel med to tjenester; det er ikke en ekstra udrulningsmappe.

## Hvad der er blevet valideret

Valideringsrapporten fra [10. december 2026](VALIDATION.md) angiver de præcise kontroller
for hver lokal applikation med azd 1.40.2. De omfatter reelle HTTP-kontroller,
modelkald uden adgangskode, SQL-persistens- og administreret identitet-kontroller samt
telemetri på tværs af tjenester, hvor dette er implementeret. Chatapplikationen er fortsat en
lokal CLI, der kalder Azure, ikke en hostet webapplikation.

Detailhandelsløsningen har dokumentation for vellykket inferens af lagerbeholdning og indlejringer, men dens
komplette scaffold til flere regioner er stadig blokeret, og der leveres ingen fungerende agentapplikation
Der gennemføres også en fuld bygning af dev-container-afbildningen, med en dokumenteret
standardbegrænsning for pakkenetværket efter oprettelsen. Betragt en kildebygning, en afbildningsbygning,
en kontrol af en aktiv tjeneste og en komplet Azure-udrulning som forskellige resultater.

## Anbefalet læringsforløb

1. Udrul Flask-API'en, og kontrollér `/health` og CRUD-handlinger.
2. Udrul databaseappen, og kontrollér dens fem forhåndsindlæste produkter.
3. Udrul eksemplet med to tjenester, og kontrollér forespørgsler fra gateway til produkt.
4. Klargør chatressourcerne, og kør den interaktive CLI **lokalt**.
5. Undersøg detailhandelsplanen, når du har gennemført de fungerende eksempler.

Afsæt cirka 30–60 minutter pr. applikationseksempel, inklusive forudsætninger og
verifikation. Implementering af detailhandelsløsningen er et separat udviklingsprojekt, ikke en
workshop på 30 minutter. Det tager cirka 2–3 timer at læse om arkitekturen; implementering
og produktionsklargøring kan tage betydeligt længere end de vejledende
80–120 udviklingstimer, der er angivet i vejledningen.

## Hurtig start

Fra rodmappen i repository'et for det første containereksempel:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Forventet: HTTP 200 og JSON, der indeholder `"status": "healthy"`.
Du skal have Docker kørende for at bygge containeren lokalt.

For chat skal du følge [chat-README-filen](azure-openai-chat/README.md): brug
`azd provision`, indlæs endpointet, som ikke er hemmeligt, fra/udrulningens outputs, log ind med
Azure CLI, installér `src/requirements.txt`og kør `python src/chat.py`.
Der findes ingen hostet chattjeneste og ingen API-nøgle, der skal hentes.

For detailhandelsløsningen skal du bruge [ARM-vejledningen](retail-multiagent-arm-template/README.md).
Den har ingen `azure.yaml` og er **ikke** udrullet eller fjernet med `azd up`/`azd down`.

## Omkostninger og begrænsninger

- Alle udrulninger opretter Azure-ressourcer, der faktureres. Skalering til nul gælder kun for
  appens beregningsressourcer; den fjerner ikke omkostninger til registre, databaser, lager, søgning eller logfiler.
- De præcise priser afhænger af region, valuta, trafik, model-/SKU og opbevaringsperiode.
  Brug [Azuress prisberegner](https://azure.microsoft.com/pricing/calculator/)
  før udrulning, og konfigurer et budget i Azure Cost Management.
- Flask CRUD-dataene ligger i hukommelsen, er begrænset til én worker og som standard
  højst én replika. Dataene forsvinder ved genstart eller skalering til nul. Dette er ikke varig lagring.
- Der er ingen ordre- eller bruger
  tjeneste, database, Service Bus, C##- eller Go-implementering inkluderet.
- Application Insights-ressourcer instrumenterer ikke automatisk alle applikationer.
  Se hvert eksempel for oplysninger om den telemetri, der faktisk udsendes.
- Eksemplerne implementerer ikke applikationsgodkendelse. Tilføj identitet, autorisation,
  persistent lagring, netværkskontroller, tests og driftsprocedurer før produktion.

## Eksterne Azure-eksempler — klon separat

Disse links henviser til separate repositories, **ikke til lokale eksempler**.
Vedligeholderne af dem står for installationsvejledninger, implementering, afhængigheder og omkostninger.

| Eksempel | Fokus |
|---|---|
| [Todo-app med Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js-applikation med database |
| [C# + SQL-todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# og Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statisk frontend med C# Functions og SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Serverløs Python-applikation |
| [Container Apps-butik-API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Containeriseret backend til butik |
| [Hurtig start på AI-chat](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI-chatapplikation |
| [Hurtig start på AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentapplikation |
| [Søge- og OpenAI-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG med søgning og kildehenvisninger |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Eksempel på konversations-AI |
| [Java på Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java-mikrotjenester |

**Status i de oprindelige repositories kontrolleret 10. december 2026:** de fire `todo-*` repositories
og `contoso-chat` i denne tabel er **arkiveret**. Behold dem kun som historiske
referencer, ikke som aktuelle udgangspunkter for udrulning. De fem andre repositories
er ikke arkiveret. Den [fastlåste opfølgning](VALIDATION.md#external-source-pins-and-validation-scope)
registrerer 11 gennemførte kontroller af komponentbygninger og/tests ud af 20, herunder alternative
offentlige pakkeoverførsler. Ni enheder er fortsat blokeret; ingen af disse eksterne
applikationer fik en ny Azure-udrulning i denne revision.

Find flere projekter i [AZD-skabelongalleriet](https://azure.github.io/awesome-azd/).
Gå ikke ud fra, at et eksternt projekt understøtter `azd` uden at kontrollere dets aktuelle README-fil.

## Repository-struktur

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

Der findes ingen fælles `configurations/`, `scripts/`, eller testmappe, som dette indeks lover
. De faktiske filer og forslag til valgfrie udvidelser beskrives i hver vejledning.

## Oprydning

For de fire AZD-eksempler skal du køre dette **fra den valgte eksempelmapp**:

```bash
azd down
```

Gennemgå bekræftelsesprompten for sletning. For detailhandelsløsningen skal du kun slette den dedikerede ressourcegruppe
du har oprettet, ved at følge instruktionerne i dens ARM-vejledning. Kontrollér Azure Cost Management
efter oprydningen; faktureringsdata kan ankomme senere. Kontrollér, at sletningen er fuldført,
og ikke blot indsendt. Fjern ikke genbrugte Foundry-projekter, og ryd ikke
soft-slettede elementer uden særskilt ejerskabsgennemgang og udtrykkelig godkendelse.

## Bidrag

Medtag kildekode, infrastruktur, udrulningskonfiguration, brugbare installations- og
verifikationstrin, begrænsninger og oprydningsinstruktioner for hvert applikations-
eksempel. Mærk tydeligt materiale, der kun beskriver arkitekturen, og ufuldstændige kodestumper.
Påstå ikke, at noget er produktionsklart, uden udrulnings-, funktions- og driftstests.

[OSS](../resources/faq.md) · [Studievejledning](../resources/study-guide.md) ·
[Rapportér et problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->