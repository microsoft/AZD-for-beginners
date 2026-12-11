# Eksempler — engelsk kildetekst og Azure-eksempler

Dette er læringseksempler, ikke produktionsgodkendte applikationer. Læs hvert
eksempels forudsætninger, begrænsninger, omkostninger og instruktioner til oprydning, før du
kører kommandoer. Tilgængelighed og kvoter i Azure skal kontrolleres i dit abonnement.

- [Kursusoversigt](../README.md)
- [Installation](../docs/chapter-01-foundation/installation.md)
- [Fejlfinding](../docs/chapter-07-troubleshooting/common-issues.md)

## Hvad der faktisk findes lokalt

Der er **fire applikationseksempler** og **ét infrastrukturskelet**:

| Eksempel | Lokal implementering | Læringsfokus | Niveau |
|---|---|---|---|
| [Enkel Flask-API](../../../examples/container-app/simple-flask-api) | Flask CRUD-API, Dockerfile, Bicep, `azure.yaml` | Containerudrulning, probes, logfiler | Begynder |
| [Mikrotjenester med to tjenester](../../../examples/container-app/microservices) | Node.js-gateway og skrivebeskyttet Python-produkttjeneste, Dockerfiles, Bicep, `azure.yaml` | Intern HTTPS-kommunikation, uafhængig skalering | Mellemniveau |
| [Databaseapp](../../../examples/database-app) | Flask-læse-API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL-forbindelse, initialisering, logfiler | Mellemniveau |
| [Azure OpenAI-chat](../../../examples/azure-openai-chat) | Lokal Python-CLI, Azure OpenAI- og Key Vault-Bicep, kun infrastruktur `azure.yaml` | Klargøring af model, chathistorik, estimater af antal tokens | Mellemniveau |
| [Detailhandelsinfrastruktur](../../../examples/retail-multiagent-arm-template) | ARM-skabelon, parametre, Bash-udrulningsscript; **kun hello-world-containere** | Infrastruktur til en fremtidig multiagentapplikation | Avanceret |

Det [detailhandelsscenarie](retail-scenario.md) er en **arkitekturplan**, og ikke en
komplet multiagentimplementering. Der medfølger ingen detailhandelsagentkode, chatfrontend, router-
API, søgedatapipeline, evaluerings-CLI, automatisk failover eller produktions-
hærdning. Disse dele skal designes, bygges og testes separat.

Den [mikrotjenesteoversigt](microservices/README.md) henviser til det kørbare
eksempel med to tjenester; det er ikke en ekstra udrulningsmappe.

## Anbefalet læringsforløb

1. Udrul Flask-API'et, og verificer `/health` og CRUD-handlinger.
2. Udrul databaseappen, og verificer de fem forudindlæste produkter.
3. Udrul eksemplet med to tjenester, og verificer forespørgsler fra gateway til produkt.
4. Klargør chatressourcerne, og kør den interaktive CLI **lokalt**.
5. Undersøg detailhandelsplanen, når du har gennemført de fungerende eksempler.

Afsæt cirka 30–60 minutter pr. applikationseksempel, inklusive forudsætninger og
verifikation. Implementering af detailhandelsløsningen er et separat udviklingsprojekt, ikke en
workshop på 30 minutter. Det tager cirka 2–3 timer at læse om arkitekturen; implementering
og klargøring til produktion kan tage betydeligt længere end de vejledende
80–120 udviklingstimer, der er angivet i vejledningen.

## Hurtig start

Kør følgende fra roden af repository'et for det første containereksempel:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Forventet: HTTP 200 og JSON, der indeholder `"status": "healthy"`.
Du skal have Docker kørende for at bygge den lokale container.

Følg [chat-README-filen](azure-openai-chat/README.md)for chat: brug
`azd provision`, indlæs API-nøglen fra Key Vault i den aktuelle shell, installér
`src/requirements.txt`og kør `python src/chat.py`. Der findes ingen hostet chattjeneste.

Brug [ARM-vejledningen](retail-multiagent-arm-template/README.md).
til detailhandelsløsningen. `azure.yaml` Den har ingen **og bliver** hverken udrullet eller fjernet med `azd up`/`azd down`.

## Omkostninger og begrænsninger

- Alle udrulninger opretter Azure-ressourcer, der faktureres for. Skalering til nul gælder kun
  appens beregningsressourcer; den fjerner ikke omkostninger til registre, databaser, lager, søgning eller logfiler.
- De præcise priser afhænger af region, valuta, trafik, model-/SKU og opbevaringsperiode.
  Brug [Azuress prisberegner](https://azure.microsoft.com/pricing/calculator/)
  før udrulning, og konfigurer et budget i Azure Cost Management.
- Flask CRUD-data gemmes i hukommelsen, er begrænset til én worker og som standard højst én replika.
  Dataene forsvinder ved genstart eller skalering til nul. Dette er ikke persistent lagring.
- Produktsmikrotjenesten eksponerer kun GET-slutpunkter. Der medfølger ingen ordre- eller bruger-
  tjeneste, database, Service Bus, C#, eller Go-implementering.
- Application Insights-ressourcer instrumenterer ikke automatisk alle applikationer.
  Se det enkelte eksempel for at få oplysninger om den telemetri, der faktisk udsendes.
- Eksemplerne implementerer ikke applikationsgodkendelse. Tilføj identitet, autorisation,
  persistent lagring, netværkskontroller, tests og driftsprocedurer før produktion.

## Eksterne Azure-eksempler — klones separat

Disse links henviser til separate repositories, **ikke lokale eksempler**.
Deres vedligeholdere står for instruktioner til opsætning, implementering, afhængigheder og omkostninger.

| Eksempel | Fokus |
|---|---|
| [Node.js + MongoDB-opgaveliste](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js-applikation med database |
| [C# + SQL-opgaveliste](https://github.com/Azure-Samples/todo-csharp-sql) | C# og Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statisk frontend med C# Functions og SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python-serverløs applikation |
| [Container Apps-butik-API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Containeriseret butiksbackend |
| [Hurtig start med AI-chat](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI-chatapplikation |
| [Hurtig start med AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentapplikation |
| [Søge- og OpenAI-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG med søgning og kildehenvisninger |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Eksempel på samtalebaseret AI |
| [Java på Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java-mikrotjenester |

Find flere projekter i [AZD-skabelongalleriet](https://azure.github.io/awesome-azd/).
Antag ikke, at et eksternt projekt understøtter `azd` uden at kontrollere dets aktuelle README-fil.

## Repositorystruktur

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

Der findes ingen fælles `configurations/`, `scripts/`, eller testmappe, som denne oversigt lover
. Faktiske filer og forslag til valgfrie udvidelser er angivet i hver vejledning.

## Oprydning

Kør denne kommando for de fire AZD-eksempler **fra den valgte eksempels mappe**:

```bash
azd down
```

Gennemgå bekræftelsen på sletning. For detailhandelsløsningen skal du kun slette den dedikerede ressourcegruppe,
du har oprettet, ved at følge instruktionerne i dens ARM-vejledning. Kontrollér Azure Cost Management
efter oprydning; faktureringsdata kan blive tilgængelige senere.

## Bidrag

Medtag kildekode, infrastruktur, udrulningskonfiguration, brugbare trin til opsætning og
verifikation, begrænsninger og instruktioner til oprydning for hvert applikations-
eksempel. Markér tydeligt materiale, der kun beskriver arkitekturen, og ufuldstændige kodestykker.
Påstå ikke, at noget er produktionsklart, uden udrulnings-, funktions- og driftstests.

[Ofte stillede spørgsmål](../resources/faq.md) · [Studievejledning](../resources/study-guide.md) ·
[Rapportér et problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->