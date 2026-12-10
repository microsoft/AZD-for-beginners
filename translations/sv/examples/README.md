# Exempel — engelsk källkod och Azure-exempel

Det här är utbildningsexempel, inte produktionscertifierade applikationer. Läs igenom
förutsättningarna, begränsningarna, kostnaderna och anvisningarna för rensning för varje
exempel innan du kör kommandon. Kontrollera tillgänglighet och kvoter för Azure i din prenumeration.

- [Kursens startsida](../README.md)
- [Installation](../docs/chapter-01-foundation/installation.md)
- [Felsökning](../docs/chapter-07-troubleshooting/common-issues.md)

## Vad som faktiskt finns lokalt

Det finns **fyra applikationsexempel** och **en infrastrukturstomme**:

| Exempel | Lokal implementation | Fokus för lärandet | Nivå |
|---|---|---|---|
| [Enkelt Flask-API](../../../examples/container-app/simple-flask-api) | Flask CRUD-API, Dockerfile, Bicep, `azure.yaml` | Containerdistribution, prober, loggar | Nybörjare |
| [Mikrotjänster med två tjänster](../../../examples/container-app/microservices) | Node.js-gateway och skrivskyddad Python-produkttjänst, Dockerfiles, Bicep, `azure.yaml` | Intern HTTPS-kommunikation, oberoende skalning | Medelnivå |
| [Databasapp](../../../examples/database-app) | Flask-läs-API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL-anslutning, initiering, loggar | Medelnivå |
| [Azure OpenAI-chatt](../../../examples/azure-openai-chat) | Lokal Python-CLI, Azure OpenAI- och Key Vault-Bicep, endast infrastruktur `azure.yaml` | Etablering av modeller, chatthistorik, tokenuppskattningar | Medelnivå |
| [Infrastruktur för detaljhandel](../../../examples/retail-multiagent-arm-template) | ARM-mall, parametrar, Bash-distributionsskript; **endast hello-world-containrar** | Infrastruktur för en framtida applikation med flera agenter | Avancerad |

[Detaljhandelsscenariot](retail-scenario.md) är en **arkitekturplan**, inte en
komplett implementation med flera agenter. Ingen agentkod för detaljhandeln, chattfrontend, router-
API, datapipeline för sökning, CLI för utvärdering, automatisk redundansväxling eller produktions-
härdning ingår. Dessa måste utformas, byggas och testas separat.

[Översikten över mikrotjänster](microservices/README.md) länkar till det körbara
exemplet med två tjänster; det är inte ytterligare en distributionskatalog.

## Rekommenderad inlärningsväg

1. Distribuera Flask-API:t och verifiera `/health` och CRUD-åtgärder.
2. Distribuera databasappen och verifiera dess fem förinlagda produkter.
3. Distribuera exemplet med två tjänster och verifiera förfrågningar från gatewayen till produkttjänsten.
4. Etablera chattresurserna och kör den interaktiva CLI:n **lokalt**.
5. Studera planen för detaljhandeln efter att du har slutfört fungerande exempel.

Räkna med ungefär 30–60 minuter per applikationsexempel, inklusive förutsättningar och
verifiering. Implementation av detaljhandelsscenariot är ett separat utvecklingsprojekt, inte en
30-minuters workshop. Det tar omkring 2–3 timmar att läsa igenom arkitekturen; implementation
och produktionsberedskap kan ta betydligt längre tid än de illustrativa
80–120 utvecklingstimmarna i guiden.

## Snabbstart

Kör följande från lagringsplatsens rotkatalog för det första containerexemplet:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Förväntat resultat: HTTP 200 och JSON som innehåller `"status": "healthy"`.
Docker måste vara igång för den lokala containerbygget.

För chatt följer du [chattens README](azure-openai-chat/README.md): använd
`azd provision`, läs in API-nyckeln från Key Vault i det aktuella skalet, installera
`src/requirements.txt` och kör `python src/chat.py`. Det finns ingen värdbaserad chattjänst.

För detaljhandelsscenariot använder du [ARM-guiden](retail-multiagent-arm-template/README.md).
Den har ingen `azure.yaml` och distribueras eller tas **inte** bort av `azd up`/`azd down`.

## Kostnader och begränsningar

- Alla distributioner skapar Azure-resurser som medför kostnader. Skalning till noll gäller endast
  appberäkning; den eliminerar inte kostnader för register, databas, lagring, sökning eller loggar.
- Exakta priser beror på region, valuta, trafik, modell/SKU och lagringstid.
  Använd [Azures priskalkylator](https://azure.microsoft.com/pricing/calculator/)
  före distributionen och konfigurera en budget i Azure Cost Management.
- Flask CRUD-data lagras i minnet, är begränsade till en worker och som mest en replik som
  standard. De försvinner vid omstart eller skalning till noll. Det här är inte beständig lagring.
- Produkternas mikrotjänst exponerar endast GET-slutpunkter. Ingen ordertjänst, användar-
  tjänst, databas, Service Bus, C#- eller Go-implementation ingår.
- Application Insights-resurser instrumenterar inte automatiskt varje applikation.
  Se respektive exempel för information om den telemetri som faktiskt skickas.
- Exemplen implementerar inte autentisering av applikationer. Lägg till identitet, auktorisering,
  beständig lagring, nätverkskontroller, tester och driftsrutiner innan produktionssättning.

## Externa Azure-exempel — klona separat

Dessa länkar hänvisar till separata lagringsplatser, **inte lokala exempel**.
Deras underhållare ansvarar för installationsanvisningar, implementation, beroenden och kostnader.

| Exempel | Fokus |
|---|---|
| [Att göra-app med Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) | Node.js-applikation med databas |
| [Att göra-app med C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) | C# och Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Statisk frontend med C# Functions och SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Serverlös Python-applikation |
| [Container Apps Store-API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Containerbaserad butiksbackend |
| [Snabbstart för AI-chatt](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI-chattapplikation |
| [Snabbstart för AI-agenter](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agentapplikation |
| [Sökning + OpenAI-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG med sökning och källhänvisningar |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | Exempel på konversationsbaserad AI |
| [Java på Container Apps](https://github.com/Azure-Samples/java-on-aca) | Java-mikrotjänster |

Hitta fler projekt i [AZD-mallgalleriet](https://azure.github.io/awesome-azd/).
Utgå inte från att ett externt projekt stöder `azd` utan att kontrollera dess aktuella README.

## Lagringsplatsens struktur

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

Det finns ingen gemensam `configurations/`, `scripts/` eller testkatalog som utlovas av
det här indexet. Faktiska filer och idéer för valfria utökningar anges i respektive guide.

## Rensning

För de fyra AZD-exemplen kör du detta **från katalogen för det valda exemplet**:

```bash
azd down
```

Granska bekräftelsefrågan om borttagning. För detaljhandelsscenariot tar du endast bort den dedikerade resursgruppen
som du skapade, enligt anvisningarna i dess ARM-guide. Kontrollera Azure Cost Management
efter rensningen; faktureringsdata kan komma senare.

## Bidra

Ta med källkod, infrastruktur, distributionskonfiguration, tydliga installations- och
verifieringssteg, begränsningar och anvisningar för rensning i varje applikations-
exempel. Märk material som endast beskriver arkitektur och ofullständiga kodavsnitt tydligt.
Påstå inte att något är produktionsklart utan distributions-, funktions- och drifttester.

[Vanliga frågor](../resources/faq.md) · [Studieguide](../resources/study-guide.md) ·
[Rapportera ett problem](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->