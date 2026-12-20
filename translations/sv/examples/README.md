# Exempel — engelsk källkod och Azure-exempel

Det här är inlärningsexempel, inte produktionscertifierade program. Läs varje
exempels förutsättningar, begränsningar, kostnader och instruktioner för rensning innan du
kör kommandon. Kontrollera Azure-tillgänglighet och kvoter i din prenumeration.

- [Kursens startsida](../README.md)
- [Installation](../docs/chapter-01-foundation/installation.md)
- [Felsökning](../docs/chapter-07-troubleshooting/common-issues.md)

## Vad som faktiskt finns lokalt

Det finns **fyra programexempel** och **en infrastrukturskiss**:

| Exempel | Lokal implementation | Inlärningsfokus | Nivå |
|---|---|---|---|
| [Enkel Flask-API](../../../examples/container-app/simple-flask-api) | Flask CRUD-API, Dockerfile, Bicep, `azure.yaml` | Containerdistribution, prober, loggar | Nybörjare |
| [Mikrotjänster med två tjänster](../../../examples/container-app/microservices) | Node.js-gateway och skrivskyddad Python-produkttjänst, Dockerfiles, Bicep, `azure.yaml` | Intern HTTPS-kommunikation, oberoende skalning | Medel |
| [Databasapp](../../../examples/database-app) | Flask-läs-API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL-anslutning, initiering, loggar | Medel |
| [Azure OpenAI-chatt](../../../examples/azure-openai-chat) | Lokal Python-CLI, lösenordsfritt Foundry-konto/projekt/modell-Bicep, endast infrastruktur `azure.yaml` | Entra-autentisering, v1 Responses, chatthistorik | Medel |
| [Infrastruktur för detaljhandel](../../../examples/retail-multiagent-arm-template) | ARM-mall, parametrar, Bash-distributionsskript; **endast hello-world-containrar** | Infrastruktur för ett framtida program med flera agenter | Avancerad |

Detaljhandelsscenariot [är en](retail-scenario.md) arkitekturplan **och**, inte en
fullständig implementation av flera agenter. Ingen agentkod för detaljhandel, chattgränssnitt, router
API, datapipeline för sökning, utvärderings-CLI, automatisk redundansväxling eller produktionssäkring
ingår. Dessa måste utformas, byggas och testas separat.

Översikten över [mikrotjänster](microservices/README.md) hänvisar till det körbara
exemplet med två tjänster; det är inte en ytterligare distributionskatalog.

## Vad som har validerats

Valideringsprotokollet från [10 december 2026](VALIDATION.md) listar de exakta kontrollerna
för varje lokal applikation med azd 1.40.2. Dessa omfattar verkliga HTTP-kontroller,
lösenordsfria modellkörningar, SQL-beständighet och kontroller av hanterad identitet samt
telemetri mellan tjänster där detta har implementerats. Chattappen är fortfarande en
lokal CLI som anropar Azure, inte en webbapplikation som finns på en värdtjänst.

För detaljhandeln finns belägg för lyckad inferens av lager och inbäddningar, men dess
fullständiga flerr egionsskelett är fortfarande blockerat, och ingen fungerande agentapplikation
tillhandahålls. En fullständig dev-container-avbildningsbyggnad godkänns också, med en dokumenterad
begränsning för paketnätverk efter skapandet som standard. Behandla en källkodsbyggnad, en avbildnings-
byggnad, en aktiv tjänstekontroll och en fullständig Azure-distribution som olika resultat.

## Rekommenderad inlärningsväg

1. Distribuera Flask-API:t och verifiera `/health` samt CRUD-åtgärder.
2. Distribuera databasappen och verifiera dess fem förinlagda produkter.
3. Distribuera exemplet med två tjänster och verifiera förfrågningar från gatewayen till produkttjänsten.
4. Skapa chattresurserna och kör den interaktiva CLI:n **lokalt**.
5. Studera detaljhandelsplanen när du har slutfört de fungerande exemplen.

Räkna med ungefär 30–60 minuter per programexempel, inklusive förutsättningar och
verifiering. Implementation av detaljhandelsexemplet är ett separat utvecklingsprojekt, inte en
30-minuters workshop. Det tar ungefär 2–3 timmar att läsa arkitekturen; implementation
och produktionsberedskap kan ta betydligt längre tid än de vägledande
80–120 utvecklingstimmarna i guiden.

## Snabbstart

Från rotkatalogen i repot, för det första containereexemplet:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Förväntat: HTTP 200 och JSON som innehåller `"status": "healthy"`.
Docker måste köras för att bygga den lokala containern.

För chatt följer du [chattens README](azure-openai-chat/README.md): använd
`azd provision`, läs in slutpunkten som inte är hemlig/från distributionsutdata, logga in med
Azure CLI, installera `src/requirements.txt`och kör `python src/chat.py`.
Det finns ingen värdbaserad chattjänst och ingen API-nyckel att hämta.

För detaljhandelsexemplet använder du [ARM-guiden](retail-multiagent-arm-template/README.md).
Den har inget `azure.yaml` och är **inte** distribuerad eller borttagen av `azd up`/`azd down`.

## Kostnader och begränsningar

- Alla distributioner skapar Azure-resurser som debiteras. Skalning till noll gäller endast
  beräkningsresurser för appar; den eliminerar inte kostnader för register, databas, lagring, sökning eller loggar.
- Exakta priser beror på region, valuta, trafik, modellens/SKU och lagringstid.
  Använd [Azures priskalkylator](https://azure.microsoft.com/pricing/calculator/)
  före distributionen och konfigurera en budget i Azure Cost Management.
- Flask CRUD-data lagras i minnet, är begränsade till en arbetare och som standard till högst en replik.
  De försvinner vid omstart eller skalning till noll. Det här är inte beständig lagring.
- Mikrotjänsten för produkter exponerar endast GET-slutpunkter. Ingen ordertjänst, användar-
  tjänst, databas, Service Bus, C#, eller Go-implementation ingår.
- Application Insights-resurser instrumenterar inte automatiskt varje applikation.
  Se respektive exempel för vilken telemetri som faktiskt skickas ut.
- Exemplen implementerar inte autentisering för applikationer. Lägg till identitet, behörighetskontroll,
  beständig lagring, nätverkskontroller, tester och driftsrutiner före produktion.

## Externa Azure-exempel — klona separat

De här länkarna hänvisar till separata kodarkiv, **inte till lokala exempel**.
Deras ansvariga underhållare äger installationsanvisningar, implementation, beroenden och kostnader.

| Exempel | Fokus |
|---|---|
| [Node.js + MongoDB-todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js-applikation med databas |
| [C# + SQL-todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# och Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statisk frontend med C# Functions och SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Serverlös Python-applikation |
| [Container Apps-butiks-API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Containeriserad backend för butik |
| [Snabbstart för AI-chatt](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI-chattapplikation |
| [Snabbstart för AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentapplikation |
| [Demo med Search + OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG med sökning och källhänvisningar |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Exempel på konversationsbaserad AI |
| [Java på Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java-mikrotjänster |

**Status hos uppströmsprojekten kontrollerad 10 december 2026:** de fyra `todo-*` kodarkiven
och `contoso-chat` i den här tabellen är **arkiverade**. Behåll dem endast som historiska
referenser, inte som aktuella startpunkter för distribution. De övriga fem kodarkiven
var inte arkiverade. Den [fastnålade uppföljningen](VALIDATION.md#external-source-pins-and-validation-scope)
redovisar 11 godkända komponentbyggnads-/och testkontroller av 20, inklusive alternativa
offentliga pakettransporter. Nio enheter är fortfarande blockerade; ingen av dessa externa
applikationer fick en ny Azure-distribution i den här granskningen.

Upptäck fler projekt i [AZD-mallgalleriet](https://azure.github.io/awesome-azd/).
Utgå inte från att ett externt projekt stöder `azd` utan att kontrollera dess aktuella README.

## Kodarkivets struktur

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

Det finns ingen gemensam `configurations/`, `scripts/`, eller testkatalog som utlovas av
det här indexet. Faktiska filer och valfria förslag på utökningar anges i varje guide.

## Rensning

För de fyra AZD-exemplen kör du detta **från den valda exempelkatalogen**:

```bash
azd down
```

Granska frågan om borttagning. För detaljhandelsexemplet tar du endast bort den särskilda resursgrupp
som du skapade, enligt anvisningarna i dess ARM-guide. Kontrollera Azure Cost Management
efter rensningen; faktureringsdata kan komma senare. Kontrollera att borttagningen har slutförts,
inte bara skickats in. Ta inte bort återanvända Foundry-projekt eller rensa
mjukraderade objekt utan separat ägargranskning och uttryckligt godkännande.

## Bidra

Inkludera källkod, infrastruktur, distributionskonfiguration, användbara installations- och
verifieringssteg, begränsningar och rensningsanvisningar med varje programexempel.
Märk material som enbart beskriver arkitektur och ofullständiga kodavsnitt tydligt.
Påstå inte att något är produktionsklart utan tester av distribution, funktion och drift.

[Vanliga frågor](../resources/faq.md) · [Studieguide](../resources/study-guide.md) ·
[Rapportera ett problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->