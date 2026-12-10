# బహుళ ఏజెంట్ సమన్వయ నమూనాలు

⏱️ **అంచనా సమయం**: చదవడానికి 60–75 నిమిషాలు; అమలు చేయడానికి కొన్ని గంటలు | 💰 **అంచనా వ్యయం**: పని పరిమాణంపై ఆధారపడి ఉంటుంది | ⭐ **సంక్లిష్టత**: అధునాతన

**📚 అభ్యాస మార్గం:**
- ← మునుపటి&#58; [సామర్థ్య ప్రణాళిక](capacity-planning.md) &#45; వనరుల పరిమాణ నిర్ణయం మరియు స్కేలింగ్ వ్యూహాలు
- 🎯 **మీరు ఇక్కడ ఉన్నారు**: బహుళ ఏజెంట్ సమన్వయ నమూనాలు (ఆర్కెస్ట్రేషన్, కమ్యూనికేషన్, స్థితి నిర్వహణ)
- → తదుపరి&#58; [SKU ఎంపిక](sku-selection.md) &#45; సరైన Azure సేవలను ఎంచుకోవడం
- 🏠 [కోర్సు హోమ్](../../README.md)

---

## మీరు ఏమి నేర్చుకుంటారు

ఈ పాఠాన్ని పూర్తి చేయడం ద్వారా, మీరు&#58;
- అర్థం చేసుకుంటారు **బహుళ ఏజెంట్ నిర్మాణ** నమూనాలను మరియు వాటిని ఎప్పుడు ఉపయోగించాలో
- అమలు చేస్తారు **ఆర్కెస్ట్రేషన్ నమూనాలను** (కేంద్రీకృత, వికేంద్రీకృత, క్రమానుగత)
- రూపొందిస్తారు **ఏజెంట్ కమ్యూనికేషన్** వ్యూహాలను (సమకాలిక, అసమకాలిక, ఈవెంట్ ఆధారిత)
- నిర్వహిస్తారు **భాగస్వామ్య స్థితిని** పంపిణీ చేయబడిన ఏజెంట్లలో
- అమలు చేస్తారు **బహుళ ఏజెంట్ వ్యవస్థలను** AZD ఉపయోగించి Azureలో
- వర్తింపజేస్తారు **సమన్వయ నమూనాలను** వాస్తవ AI సందర్భాల కోసం
- పంపిణీ చేయబడిన ఏజెంట్ వ్యవస్థలను పర్యవేక్షించి డీబగ్ చేస్తారు

## బహుళ ఏజెంట్ సమన్వయం ఎందుకు ముఖ్యం

### పరిణామం&#58; ఒకే ఏజెంట్ నుండి బహుళ ఏజెంట్ల వరకు

**ఒకే ఏజెంట్ (సరళమైనది):**
```
User → Agent → Response
```
&#45; ✅ అర్థం చేసుకోవడం మరియు అమలు చేయడం సులభం
- ✅ సరళమైన పనులకు వేగవంతమైనది
- ❌ ఒకే మోడల్ సామర్థ్యాలకే పరిమితం
- ❌ సంక్లిష్ట పనులను సమాంతరంగా నిర్వహించలదు
- ❌ ప్రత్యేక నైపుణ్యాలు ఉండవు

**బహుళ ఏజెంట్ వ్యవస్థ (అధునాతన):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
&#45; ✅ నిర్దిష్ట పనుల కోసం ప్రత్యేక ఏజెంట్లు
- ✅ వేగం కోసం సమాంతర అమలు
- ✅ మాడ్యులర్ మరియు నిర్వహించడం సులభం
- ✅ సంక్లిష్ట వర్క్‌ఫ్లోలకు మరింత అనుకూలం
- ⚠️ సమన్వయ తర్కం అవసరం

**ఉదాహరణ**: ఒకే ఏజెంట్ అంటే అన్ని పనులూ చేసే ఒక వ్యక్తిలా ఉంటుంది&#46; బహుళ ఏజెంట్ వ్యవస్థ అంటే ప్రతి సభ్యుడికీ ప్రత్యేక నైపుణ్యాలున్న బృందంలా ఉంటుంది (పరిశోధకుడు, కోడర్, సమీక్షకుడు, రచయిత) కలిసి పని చేస్తారు&#46;

---

## ప్రధాన సమన్వయ నమూనాలు

### నమూనా 1&#58; క్రమానుగత సమన్వయం (బాధ్యతా శ్రేణి)

**ఎప్పుడు ఉపయోగించాలి**: పనులు నిర్దిష్ట క్రమంలో పూర్తికావాలి; ప్రతి ఏజెంట్ మునుపటి ఫలితంపై ఆధారపడి పని చేస్తాడు&#46;

```mermaid
sequenceDiagram
    participant User
    participant Orchestrator
    participant Agent1 as Research Agent
    participant Agent2 as Writer Agent
    participant Agent3 as Editor Agent
    
    User->>Orchestrator: "Write article about AI"
    Orchestrator->>Agent1: Research topic
    Agent1-->>Orchestrator: Research results
    Orchestrator->>Agent2: Write draft (using research)
    Agent2-->>Orchestrator: Draft article
    Orchestrator->>Agent3: Edit and improve
    Agent3-->>Orchestrator: Final article
    Orchestrator-->>User: Polished article
    
    Note over User,Agent3: Sequential: Each step waits for previous
```

**ప్రయోజనాలు:**
- ✅ స్పష్టమైన డేటా ప్రవాహం
- ✅ డీబగ్ చేయడం సులభం
- ✅ అంచనా వేయగల అమలు క్రమం

**పరిమితులు:**
- ❌ నెమ్మదిగా ఉంటుంది (సమాంతర అమలు ఉండదు)
- ❌ ఒక వైఫల్యం మొత్తం శ్రేణిని నిలిపివేస్తుంది
- ❌ పరస్పరం ఆధారపడిన పనులను నిర్వహించలదు

**ఉదాహరణ వినియోగ సందర్భాలు:**
- కంటెంట్ సృష్టి పైప్‌లైన్ (పరిశోధన → రచన → సవరణ → ప్రచురణ)
- కోడ్ ఉత్పత్తి (ప్రణాళిక → అమలు → పరీక్ష → డిప్లాయ్)
- నివేదిక ఉత్పత్తి (డేటా సేకరణ → విశ్లేషణ → విజువలైజేషన్ → సారాంశం)

---

### నమూనా 2&#58; సమాంతర సమన్వయం (పలువైపులా పంపిణీ/ఒకచోట చేర్చడం)

**ఎప్పుడు ఉపయోగించాలి**: స్వతంత్ర పనులను ఏకకాలంలో నిర్వహించి, చివరలో ఫలితాలను కలపవచ్చు&#46;

```mermaid
graph TB
    User[User Request]
    Orchestrator[Orchestrator]
    Agent1[Analysis Agent]
    Agent2[Research Agent]
    Agent3[Data Agent]
    Aggregator[Result Aggregator]
    Response[Combined Response]
    
    User --> Orchestrator
    Orchestrator --> Agent1
    Orchestrator --> Agent2
    Orchestrator --> Agent3
    Agent1 --> Aggregator
    Agent2 --> Aggregator
    Agent3 --> Aggregator
    Aggregator --> Response
    
    style Orchestrator fill:#2196F3,stroke:#1976D2,stroke-width:3px,color:#fff
    style Aggregator fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**ప్రయోజనాలు:**
- ✅ వేగవంతమైనది (సమాంతర అమలు)
- ✅ వైఫల్యాలను తట్టుకునేది (పాక్షిక ఫలితాలు ఆమోదయోగ్యం)
- ✅ అడ్డంగా స్కేల్ చేయవచ్చు

**పరిమితులు:**
- ⚠️ ఫలితాలు క్రమం తప్పి రావచ్చు
- ⚠️ సమీకరణ తర్కం అవసరం
- ⚠️ సంక్లిష్ట స్థితి నిర్వహణ

**ఉదాహరణ వినియోగ సందర్భాలు:**
- బహుళ మూలాల నుండి డేటా సేకరణ (APIలు &#43; డేటాబేస్‌లు &#43; వెబ్ స్క్రేపింగ్)
- పోటీ విశ్లేషణ (బహుళ మోడళ్లు పరిష్కారాలను రూపొందిస్తాయి; వాటిలో ఉత్తమమైనదాన్ని ఎంచుకుంటారు)
- అనువాద సేవలు (బహుళ భాషల్లో ఏకకాలంలో అనువదించడం)

---

### నమూనా 3&#58; క్రమానుగత సమన్వయం (మేనేజర్&#45;వర్కర్)

**ఎప్పుడు ఉపయోగించాలి**: ఉపపనులతో కూడిన సంక్లిష్ట వర్క్‌ఫ్లోలు, పనుల అప్పగింత అవసరమైనప్పుడు&#46;

```mermaid
graph TB
    Master[Master Orchestrator]
    Manager1[Research Manager]
    Manager2[Content Manager]
    W1[Web Scraper]
    W2[Paper Analyzer]
    W3[Writer]
    W4[Editor]
    
    Master --> Manager1
    Master --> Manager2
    Manager1 --> W1
    Manager1 --> W2
    Manager2 --> W3
    Manager2 --> W4
    
    style Master fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style Manager1 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style Manager2 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
```

**ప్రయోజనాలు:**
- ✅ సంక్లిష్ట వర్క్‌ఫ్లోలను నిర్వహిస్తుంది
- ✅ మాడ్యులర్ మరియు నిర్వహించడం సులభం
- ✅ బాధ్యతల హద్దులు స్పష్టం

**పరిమితులు:**
- ⚠️ మరింత సంక్లిష్టమైన నిర్మాణం
- ⚠️ అధిక లేటెన్సీ (బహుళ సమన్వయ స్థాయిలు)
- ⚠️ అధునాతన ఆర్కెస్ట్రేషన్ అవసరం

**ఉదాహరణ వినియోగ సందర్భాలు:**
- సంస్థాగత పత్రాల ప్రాసెసింగ్ (వర్గీకరణ → మార్గనిర్దేశం → ప్రాసెసింగ్ → ఆర్కైవ్)
- బహుళ&#45;దశల డేటా పైప్‌లైన్‌లు (స్వీకరణ → శుభ్రపరచడం → రూపాంతరం → విశ్లేషణ → నివేదిక)
- సంక్లిష్ట ఆటోమేషన్ వర్క్‌ఫ్లోలు (ప్రణాళిక → వనరుల కేటాయింపు → అమలు → పర్యవేక్షణ)

---

### నమూనా 4&#58; ఈవెంట్ ఆధారిత సమన్వయం (ప్రచురణ&#45;సబ్‌స్క్రిప్షన్)

**ఎప్పుడు ఉపయోగించాలి**: ఏజెంట్లు ఈవెంట్‌లకు స్పందించాలి, అలాగే పరస్పర ఆధారితత్వం తక్కువగా ఉండాలి అనుకున్నప్పుడు&#46;

```mermaid
sequenceDiagram
    participant Agent1 as Data Collector
    participant EventBus as Azure Service Bus
    participant Agent2 as Analyzer
    participant Agent3 as Notifier
    participant Agent4 as Archiver
    
    Agent1->>EventBus: Publish "DataReceived" event
    EventBus->>Agent2: Subscribe: Analyze data
    EventBus->>Agent3: Subscribe: Send notification
    EventBus->>Agent4: Subscribe: Archive data
    
    Note over Agent1,Agent4: All subscribers process independently
    
    Agent2->>EventBus: Publish "AnalysisComplete" event
    EventBus->>Agent3: Subscribe: Send analysis report
```

**ప్రయోజనాలు:**
- ✅ ఏజెంట్ల మధ్య తక్కువ పరస్పర ఆధారితత్వం
- ✅ కొత్త ఏజెంట్లను జోడించడం సులభం (సబ్‌స్క్రైబ్ చేస్తే చాలు)
- ✅ అసమకాలిక ప్రాసెసింగ్
- ✅ స్థితిస్థాపకత (సందేశాల నిల్వ)

**పరిమితులు:**
- ⚠️ చివరికి స్థిరత్వం
- ⚠️ డీబగ్ చేయడం సంక్లిష్టం
- ⚠️ సందేశాల క్రమంలో సవాళ్లు

**ఉదాహరణ వినియోగ సందర్భాలు:**
- నిజ&#45;సమయ పర్యవేక్షణ వ్యవస్థలు (అలర్ట్‌లు, డాష్‌బోర్డ్‌లు, లాగ్‌లు)
- బహుళ&#45;ఛానల్ నోటిఫికేషన్‌లు (ఇమెయిల్, SMS, పుష్, Slack)
- డేటా ప్రాసెసింగ్ పైప్‌లైన్‌లు (ఒకే డేటాను వినియోగించే బహుళ వినియోగదారులు)

---

### నమూనా 5&#58; ఏకాభిప్రాయం ఆధారిత సమన్వయం (ఓటింగ్/కోరమ్)

**ఎప్పుడు ఉపయోగించాలి**: కొనసాగించే ముందు బహుళ ఏజెంట్ల అంగీకారం అవసరమైనప్పుడు&#46;

```mermaid
graph TB
    Input[Input Task]
    Agent1[Agent 1: gpt-4.1]
    Agent2[Agent 2: Claude]
    Agent3[Agent 3: Gemini]
    Voter[Consensus Voter]
    Output[Agreed Output]
    
    Input --> Agent1
    Input --> Agent2
    Input --> Agent3
    Agent1 --> Voter
    Agent2 --> Voter
    Agent3 --> Voter
    Voter --> Output
    
    style Voter fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
```

**ప్రయోజనాలు:**
- ✅ అధిక ఖచ్చితత్వం (బహుళ అభిప్రాయాలు)
- ✅ వైఫల్యాలను తట్టుకునేది (మైనారిటీ వైఫల్యాలు ఆమోదయోగ్యం)
- ✅ నాణ్యత హామీ అంతర్నిర్మితం

**పరిమితులు:**
- ❌ ఖరీదైనది (బహుళ మోడల్ కాల్స్)
- ❌ నెమ్మదిగా ఉంటుంది (అన్ని ఏజెంట్ల కోసం వేచి ఉండాలి)
- ⚠️ విభేదాల పరిష్కారం అవసరం

**ఉదాహరణ వినియోగ సందర్భాలు:**
- కంటెంట్ మోడరేషన్ (బహుళ మోడళ్లు కంటెంట్‌ను సమీక్షిస్తాయి)
- కోడ్ సమీక్ష (బహుళ లింటర్‌లు/విశ్లేషకాలు)
- వైద్య నిర్ధారణ (బహుళ AI మోడళ్లు, నిపుణుల ధృవీకరణ)

---

## నిర్మాణ అవలోకనం

### Azureలో పూర్తి బహుళ ఏజెంట్ వ్యవస్థ

```mermaid
graph TB
    User[User/API Client]
    APIM[Azure API Management]
    Orchestrator[Orchestrator Service<br/>Container App]
    ServiceBus[Azure Service Bus<br/>Queues / Topics]
    
    Agent1[Research Agent<br/>Container App]
    Agent2[Writer Agent<br/>Container App]
    Agent3[Analyst Agent<br/>Container App]
    Agent4[Reviewer Agent<br/>Container App]
    
    CosmosDB[(Cosmos DB<br/>Shared State)]
    Storage[Azure Storage<br/>Artifacts]
    AppInsights[Application Insights<br/>Monitoring]
    
    User --> APIM
    APIM --> Orchestrator
    
    Orchestrator --> ServiceBus
    ServiceBus --> Agent1
    ServiceBus --> Agent2
    ServiceBus --> Agent3
    ServiceBus --> Agent4
    
    Agent1 --> CosmosDB
    Agent2 --> CosmosDB
    Agent3 --> CosmosDB
    Agent4 --> CosmosDB
    
    Agent1 --> Storage
    Agent2 --> Storage
    Agent3 --> Storage
    Agent4 --> Storage
    
    Orchestrator -.-> AppInsights
    Agent1 -.-> AppInsights
    Agent2 -.-> AppInsights
    Agent3 -.-> AppInsights
    Agent4 -.-> AppInsights
    
    style Orchestrator fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style ServiceBus fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
    style CosmosDB fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**ప్రధాన భాగాలు:**

| భాగం | ఉద్దేశ్యం | Azure సేవ |
|-----------|---------|---------------|
| **API గేట్‌వే** | ప్రవేశ స్థానం, అభ్యర్థన రేటు పరిమితి, ప్రామాణీకరణ | API Management |
| **ఆర్కెస్ట్రేటర్** | ఏజెంట్ వర్క్‌ఫ్లోలను సమన్వయం చేస్తుంది | Container Apps |
| **సందేశ క్యూ** | అసమకాలిక కమ్యూనికేషన్ | Service Bus / Event Hubs |
| **ఏజెంట్లు** | ప్రత్యేక AI వర్కర్లు | Container Apps / Functions |
| **స్థితి నిల్వ** | భాగస్వామ్య స్థితి, పనుల ట్రాకింగ్ | Cosmos DB |
| **ఆర్టిఫాక్ట్ నిల్వ** | పత్రాలు, ఫలితాలు, లాగ్‌లు | Blob Storage |
| **పర్యవేక్షణ** | పంపిణీ ట్రేసింగ్, లాగ్‌లు | Application Insights |

Service Bus క్యూలు/టాపిక్‌లు మరియు Event Hubs వేర్వేరు డెలివరీ/మరియు వినియోగ నమూనాలున్న వేర్వేరు సేవలు; దిగువన ఉన్న Service Bus వర్కర్ కోడ్‌కు Event Hubs నేరుగా ప్రత్యామ్నాయం కాదు&#46; సమాంతరీకరణ, నిల్వ చేసిన సందేశాలు, మోడల్ ఓటింగ్ మాత్రమే వైఫల్య నిరోధకతను లేదా అధిక ఖచ్చితత్వాన్ని హామీ ఇవ్వవు&#46;

---

## ముందస్తు అవసరాలు

### అవసరమైన సాధనాలు

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher

# Verify Docker (for local testing)
docker --version
# ✅ Expected: Docker version 20.10 or higher
```

### Azure అవసరాలు

- సక్రియ Azure సబ్‌స్క్రిప్షన్
- సృష్టించడానికి అనుమతులు&#58;
  - Container Apps
  - Service Bus నేమ్‌స్పేస్‌లు
  - Cosmos DB ఖాతాలు
  - Storage ఖాతాలు
  - Application Insights

### అవసరమైన పూర్వజ్ఞానం

మీరు ఇవి పూర్తి చేసి ఉండాలి&#58;
- [కాన్ఫిగరేషన్ నిర్వహణ](../chapter-03-configuration/configuration.md)
- [ప్రామాణీకరణ &#38; భద్రత](../chapter-03-configuration/authsecurity.md)
- [మైక్రోసర్వీసెస్ ఉదాహరణ](../../../../examples/microservices)

---

## అమలు మార్గదర్శి

> **ఇవి రూపకల్పన భాగాలు మాత్రమే; డిప్లాయ్ చేయగల ల్యాబ్ కాదు:** ప్రాజెక్ట్ ట్రీ మరియు `File:` క్రింద ఉన్న లేబుల్‌లు మీ స్వంత ప్రాజెక్ట్‌లో సృష్టించాల్సిన ఫైళ్లను వివరిస్తాయి; ఈ రిపాజిటరీలో పూర్తి `multi-agent-system` అప్లికేషన్ లేదు&#46; లేని అంశాల్లో main/పారామీటర్ టెంప్లేట్‌లు, Container Apps వాతావరణం/రిజిస్ట్రీ, Dockerfiles మరియు డిపెండెన్సీ లాక్‌లు, Cosmos డేటాబేస్/కంటైనర్ సెటప్, మోడల్ డిప్లాయ్‌మెంట్‌లు, ఐడెంటిటీ/రోల్ కాన్ఫిగరేషన్, స్కేలింగ్ నియమాలు, సమాంతర వర్కర్లు/క్యూలు ఉన్నాయి&#46; ఇవి `azd init` ఫైళ్లను రూపొందిస్తాయని లేదా `azd up` స్నిప్పెట్‌లను మార్పుల్లేకుండా డిప్లాయ్ చేస్తాయని ఆశించవద్దు&#46; అమలు చేయదగిన ప్రారంభ స్థానం కోసం, పూర్తి చేయండి [బహుళ ఏజెంట్ ప్రాథమికాలు](../chapter-05-multi-agent/multi-agent-basics.md).

**రన్‌టైమ్ అంచనాలు:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask, మరియు (పర్యవేక్షణ కోసం) `azure-monitor-opentelemetry`; ప్రతి సేవ ఇమేజ్‌లో Python దిగుమతి మార్గంలో ఉంచండి&#46; Cosmos `shared` కంటైనర్ ఇప్పటికే ఉండాలి; దాని విభజన కీ `agent-state/tasks` తో ఉండాలి&#46; కీ&#45;ఆధారిత కనెక్షన్‌లు ఈ భాగాలను సరళీకృతం చేస్తాయి; అవి ఉత్పత్తి మార్గదర్శకత్వం కావు&#58; పరిమిత పరిధి గల Service Bus `/id`Cosmos/OpenAI డేటా&#45;ప్లేన్ రోల్‌లతో నిర్వహిత ఐడెంటిటీలను ఉపయోగించడానికే ప్రాధాన్యత ఇవ్వండి&#46; కీలు అవుట్‌పుట్‌లు లేదా లాగ్‌లలో బయటపెట్టవద్దు&#46;/Service Bus డెలివరీ

కనీసం ఒక్కసారి జరుగుతుంది **ప్రతి పనికి ఇడెంపోటెన్సీని నిల్వ చేయండి**. మరియు ప్రతి దశకు **ఆప్టిమిస్టిక్ కన్‌కరెన్సీని ఉపయోగించండి**, ETags (రీడ్) మార్పు/రైట్ స్థితి కోసం; దీర్ఘకాల ప్రాసెసింగ్‌లో సందేశ లాక్‌లను పొడిగించండి&#46; దిగువనున్న సరళ స్థితి నిర్వాహకం క్రమానుగతంగా మాత్రమే పనిచేస్తుంది; ఈ ఉత్పత్తి&#45;స్థాయి హామీలను అమలు చేయదు&#46;/ప్రాజెక్ట్ నిర్మాణం

### పాఠం 1&#58; క్రమానుగత సమన్వయ నమూనా

```
multi-agent-system/
├── azure.yaml                    # AZD configuration
├── infra/
│   ├── main.bicep               # Main infrastructure
│   ├── core/
│   │   ├── servicebus.bicep     # Message queue
│   │   ├── cosmos.bicep         # State store
│   │   ├── storage.bicep        # Artifact storage
│   │   └── monitoring.bicep     # Application Insights
│   └── app/
│       ├── orchestrator.bicep   # Orchestrator service
│       └── agent.bicep          # Agent template
└── src/
    ├── orchestrator/            # Orchestration logic
    │   ├── app.py
    │   ├── workflows.py
    │   └── Dockerfile
    ├── agents/
    │   ├── research/            # Research agent
    │   ├── writer/              # Writer agent
    │   ├── analyst/             # Analyst agent
    │   └── reviewer/            # Reviewer agent
    └── shared/
        ├── state_manager.py     # Shared state logic
        └── message_handler.py   # Message handling
```

---

## అమలు&#58; కంటెంట్ సృష్టి పైప్‌లైన్

### క్రమానుగత పైప్‌లైన్‌ను రూపొందిద్దాం&#58; పరిశోధన → రచన → సవరణ&#46; ఈ ఉదాహరణలో ప్రచురణ లేదు&#46;

1&#46; AZD కాన్ఫిగరేషన్

### ఫైల్&#58;

**2&#46; మౌలిక సదుపాయాలు&#58; సమన్వయం కోసం Service Bus `azure.yaml`**

```yaml
name: content-pipeline
metadata:
  template: multi-agent-sequential@1.0.0

services:
  orchestrator:
    project: ./src/orchestrator
    language: python
    host: containerapp
  
  research-agent:
    project: ./src/agents/research
    language: python
    host: containerapp
  
  writer-agent:
    project: ./src/agents/writer
    language: python
    host: containerapp
  
  editor-agent:
    project: ./src/agents/editor
    language: python
    host: containerapp
```

### ఫైల్&#58;

**3&#46; భాగస్వామ్య స్థితి నిర్వాహకం `infra/core/servicebus.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource serviceBusNamespace 'Microsoft.ServiceBus/namespaces@2022-10-01-preview' = {
  name: name
  location: location
  tags: tags
  sku: {
    name: 'Standard'
    tier: 'Standard'
  }
  properties: {
    minimumTlsVersion: '1.2'
  }
}

// Queue for orchestrator → research agent
resource researchQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'research-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
    deadLetteringOnMessageExpiration: true
  }
}

// Queue for research agent → writer agent
resource writerQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'writer-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

// Queue for writer agent → editor agent
resource editorQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'editor-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

output namespace string = serviceBusNamespace.name
// Do not output RootManageSharedAccessKey. Resolve scoped credentials
// securely or use managed identity in the application and scale rules.
```

### ఫైల్&#58;

**4&#46; ఆర్కెస్ట్రేటర్ సేవ `src/shared/state_manager.py`**

```python
from azure.cosmos import CosmosClient, PartitionKey
from datetime import datetime, timezone
import os

class StateManager:
    """Manages shared state across agents using Cosmos DB"""
    
    def __init__(self):
        endpoint = os.environ['COSMOS_ENDPOINT']
        key = os.environ['COSMOS_KEY']
        
        self.client = CosmosClient(endpoint, key)
        self.database = self.client.get_database_client('agent-state')
        self.container = self.database.get_container_client('tasks')
    
    def create_task(self, task_id: str, task_type: str, input_data: dict):
        """Create a new task"""
        task = {
            'id': task_id,
            'type': task_type,
            'status': 'pending',
            'input': input_data,
            'created_at': datetime.now(timezone.utc).isoformat(),
            'steps': []
        }
        self.container.create_item(task)
        return task
    
    def update_task_step(self, task_id: str, step_name: str, result: dict):
        """Update task with completed step"""
        task = self.container.read_item(task_id, partition_key=task_id)
        
        task['steps'].append({
            'name': step_name,
            'completed_at': datetime.now(timezone.utc).isoformat(),
            'result': result
        })
        
        self.container.replace_item(task_id, task)
        return task
    
    def complete_task(self, task_id: str, final_result: dict):
        """Mark task as complete"""
        task = self.container.read_item(task_id, partition_key=task_id)
        task['status'] = 'completed'
        task['result'] = final_result
        task['completed_at'] = datetime.now(timezone.utc).isoformat()
        self.container.replace_item(task_id, task)
        return task
    
    def get_task(self, task_id: str):
        """Retrieve task state"""
        return self.container.read_item(task_id, partition_key=task_id)
```

### ఫైల్&#58;

**5&#46; పరిశోధన ఏజెంట్ `src/orchestrator/app.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

# Service Bus connection
servicebus_connection_str = os.environ['SERVICEBUS_CONNECTION_STRING']
servicebus_client = ServiceBusClient.from_connection_string(servicebus_connection_str)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'orchestrator'})

@app.route('/create-content', methods=['POST'])
def create_content():
    """
    Sequential workflow: Research → Write → Edit (returns a draft; no publishing)
    """
    data = request.get_json(silent=True) or {}
    topic = data.get('topic')
    
    if not topic:
        return jsonify({'error': 'Topic required'}), 400
    
    # Create task in state store
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='content_creation',
        input_data={'topic': topic}
    )
    
    # Send message to research agent (first step)
    sender = servicebus_client.get_queue_sender('research-tasks')
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'next_queue': 'writer-tasks'  # Where to send results
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'sequential',
        'steps': ['research', 'write', 'edit'],
        'message': 'Content creation pipeline initiated'
    }), 202

@app.route('/task/<task_id>', methods=['GET'])
def get_task_status(task_id):
    """Check task status"""
    try:
        task = state_manager.get_task(task_id)
        return jsonify(task)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### ఫైల్&#58;

**6&#46; రచయిత ఏజెంట్ `src/agents/research/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
import time
from shared.state_manager import StateManager

# Initialize clients
state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_research_task(message_data):
    """Process research request and pass to writer"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    next_queue = message_data['next_queue']
    
    print(f"🔬 Researching: {topic}")
    
    # Call Microsoft Foundry Models for research
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a research assistant. Provide comprehensive research on the given topic."},
            {"role": "user", "content": f"Research this topic thoroughly: {topic}"}
        ],
        max_tokens=1500
    )
    
    research_results = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='research',
        result={'research': research_results}
    )
    
    # Send to next agent (writer)
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'research': research_results,
            'next_queue': 'editor-tasks'
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Research complete for task {task_id}")

def main():
    """Listen to research queue"""
    receiver = servicebus_client.get_queue_receiver('research-tasks')
    
    print("🔬 Research Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_research_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error processing message: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### ఫైల్&#58;

**7&#46; సంపాదక ఏజెంట్ `src/agents/writer/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_writing_task(message_data):
    """Write article based on research"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    research = message_data['research']
    next_queue = message_data['next_queue']
    
    print(f"✍️ Writing article: {topic}")
    
    # Call Microsoft Foundry Models to write article
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a professional writer. Write engaging, well-structured articles."},
            {"role": "user", "content": f"Based on this research:\n\n{research}\n\nWrite a comprehensive article about: {topic}"}
        ],
        max_tokens=2000
    )
    
    article_draft = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='writing',
        result={'draft': article_draft}
    )
    
    # Send to editor
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'draft': article_draft
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Article draft complete for task {task_id}")

def main():
    """Listen to writer queue"""
    receiver = servicebus_client.get_queue_receiver('writer-tasks')
    
    print("✍️ Writer Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_writing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### ఫైల్&#58;

**8&#46; డిప్లాయ్ చేసి పరీక్షించండి `src/agents/editor/app.py`**

```python
from azure.servicebus import ServiceBusClient
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_editing_task(message_data):
    """Edit and finalize article"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    draft = message_data['draft']
    
    print(f"📝 Editing article: {topic}")
    
    # Call Microsoft Foundry Models to edit
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are an expert editor. Improve grammar, clarity, and structure."},
            {"role": "user", "content": f"Edit and improve this article:\n\n{draft}"}
        ],
        max_tokens=2000
    )
    
    final_article = response.choices[0].message.content
    
    # Mark task as complete
    state_manager.complete_task(
        task_id=task_id,
        final_result={
            'topic': topic,
            'final_article': final_article,
            'word_count': len(final_article.split())
        }
    )
    
    print(f"✅ Article finalized for task {task_id}")

def main():
    """Listen to editor queue"""
    receiver = servicebus_client.get_queue_receiver('editor-tasks')
    
    print("📝 Editor Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_editing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### ఈ ఆదేశాలు వర్తిస్తాయి

లేని ప్రాజెక్ట్ ఫైళ్లను మీరు అమలు చేసిన తర్వాత మాత్రమే **Foundry ఏజెంట్‌ను పరస్పర చర్యతో ప్రారంభించడం వేరొక వర్క్‌ఫ్లో; అది ఈ Service Bus రూపకల్పనను రూపొందించదు&#46;**. చూడండి

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> AZD AI CLI ఆదేశాలు [అన్ని](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ఫ్లాగ్‌లు మరియు ఎంపికల కోసం&#46; `azd ai` ఆశించిన అవుట్‌పుట్

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ పని పురోగతిని తనిఖీ చేయండి:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**ఆశించిన అవుట్‌పుట్:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ పూర్తయింది (పాఠం 2&#58; సమాంతర సమన్వయ నమూనా):**
```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "type": "content_creation",
  "status": "completed",
  "steps": [
    {
      "name": "research",
      "completed_at": "2025-11-19T10:30:00Z",
      "result": {"research": "..."}
    },
    {
      "name": "writing",
      "completed_at": "2025-11-19T10:32:00Z",
      "result": {"draft": "..."}
    }
  ],
  "result": {
    "topic": "The Future of AI in Healthcare",
    "final_article": "...",
    "word_count": 1500
  }
}
```

---

## అమలు&#58; బహుళ&#45;మూలాల పరిశోధన సమీకరణ

### బహుళ మూలాల నుండి ఏకకాలంలో సమాచారాన్ని సేకరించే సమాంతర వ్యవస్థను నిర్మిద్దాం&#46;

సమాంతర ఆర్కెస్ట్రేటర్

### ఫైల్&#58;

**సమీకరణ తర్కం `src/orchestrator/parallel_workflow.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

@app.route('/research-parallel', methods=['POST'])
def research_parallel():
    """
    Parallel workflow: Multiple agents work simultaneously
    """
    data = request.json
    query = data.get('query')
    
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='parallel_research',
        input_data={
            'query': query,
            'agents': ['web', 'academic', 'news', 'social']
        }
    )
    
    # Fan-out: publish sequentially; workers may process concurrently.
    agents = [
        ('web-research-queue', 'web'),
        ('academic-research-queue', 'academic'),
        ('news-research-queue', 'news'),
        ('social-research-queue', 'social')
    ]
    
    for queue_name, agent_type in agents:
        sender = servicebus_client.get_queue_sender(queue_name)
        message = ServiceBusMessage(
            body=json.dumps({
                'task_id': task_id,
                'query': query,
                'agent_type': agent_type,
                'result_queue': 'aggregation-queue'
            }),
            content_type='application/json'
        )
        
        with sender:
            sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'parallel',
        'agents_dispatched': 4,
        'message': 'Parallel research initiated'
    }), 202

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### ఫైల్&#58;

**సమాంతర నమూనా ప్రయోజనాలు `src/agents/aggregator/app.py`**

```python
from azure.servicebus import ServiceBusClient
import json
import os
from collections import defaultdict
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

# Single-process demo only: not durable or shared across replicas.
# Production: use durable unique (task_id, agent_type) result records.
task_results = defaultdict(dict)
expected_agents = 4  # web, academic, news, social

def process_result(message_data):
    """Aggregate results from parallel agents"""
    task_id = message_data['task_id']
    agent_type = message_data['agent_type']
    result = message_data['result']
    
    # Store result
    task_results[task_id][agent_type] = {
        'agent': agent_type,
        'data': result
    }
    
    print(f"📊 Received result from {agent_type} agent ({len(task_results[task_id])}/{expected_agents})")
    
    # Check if all agents completed (fan-in)
    if len(task_results[task_id]) == expected_agents:
        print(f"✅ All agents completed for task {task_id}. Aggregating...")
        
        # Combine results
        aggregated = {
            'query': message_data['query'],
            'sources': list(task_results[task_id].values()),
            'summary': generate_summary(list(task_results[task_id].values()))
        }
        
        # Mark complete
        state_manager.complete_task(task_id, aggregated)
        
        # Clean up
        del task_results[task_id]
        
        print(f"✅ Aggregation complete for task {task_id}")

def generate_summary(results):
    """Generate summary from all sources"""
    summaries = [r['data'].get('summary', '') for r in results]
    return '\n\n'.join(summaries)

def main():
    """Listen to aggregation queue"""
    receiver = servicebus_client.get_queue_receiver('aggregation-queue')
    
    print("📊 Aggregator started, listening for results...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_result(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

**సంభావ్యంగా తక్కువ లేటెన్సీ:**
- ⚡ **నెమ్మదిగా పనిచేసే వర్కర్ సమయం మరియు సమన్వయ అదనపు భారంపై ఆధారపడి ఉంటుంది** (పాక్షిక ఫలితాలకు మద్దతు ఇవ్వగలదు)
- 🔄 **స్పష్టమైన గడువులు మరియు వైఫల్య విధానంతో** ప్రాథమిక సమీకరణలో ఇది అమలు కాలేదు (స్కేలబుల్)
- 📈 **మరిన్ని ఏజెంట్లను సులభంగా జోడించండి** (ప్రయోగాత్మక వ్యాయామాలు)

---

## వ్యాయామం 1&#58; గడువు ముగింపు నిర్వహణ జోడించండి ⭐⭐

### మధ్యస్థం (లక్ష్యం)

**నెమ్మదిగా పనిచేసే ఏజెంట్ల కోసం సమీకరణ ఎప్పటికీ వేచి ఉండకుండా గడువు నిర్వహణ తర్కాన్ని అమలు చేయండి&#46;**: ప్రారంభ స్థానం

**క్యూ వర్కర్‌లో అనుసంధానించే ముందు, ఈ స్థానిక గడువు అనుకరణను అమలు చేయండి&#46; మరో సందేశం వచ్చినప్పుడే తనిఖీ చేసే గడువు, స్పందించని వర్కర్ ఏ సందేశమూ పంపకపోతే ఎప్పటికీ అమలుకాదు&#46;:** దశలు

**సమీకరణకర్తకు గడువు ట్రాకింగ్ జోడించండి**:

1. **ఆశించిన అవుట్‌పుట్:**

```python
import asyncio

async def simulated_agent(name, delay):
    await asyncio.sleep(delay)
    return {'agent': name, 'result': 'done'}

async def main():
    tasks = [asyncio.create_task(simulated_agent(name, delay))
             for name, delay in [('web', 0.1), ('academic', 0.2),
                                 ('news', 0.3), ('social', 3)]]
    done, pending = await asyncio.wait(tasks, timeout=1)
    results = [task.result() for task in done]
    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)
    print({'completed_agents': len(results), 'timed_out': bool(pending)})
    assert len(results) == 3 and pending

asyncio.run(main())
```

2. **క్యూ వ్యవస్థతో అనుసంధానం:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **రూపకల్పన పని (పనిని సృష్టించేటప్పుడు డిస్పాచ్ గడువు మరియు ఆశించిన ఏజెంట్లను నిల్వ చేయండి; ఇన్‌కమింగ్ ఫలితాలపై ఆధారపడని ఆవర్తన గడువు తనిఖీని అమలు చేయండి; పాక్షిక ఫలితాలను అణు పద్ధతిలో ఖరారు చేయండి; ఖరారైన పనుల కోసం ఆలస్యంగా వచ్చే):** నకిలీ సందేశాలను పట్టించుకోకండి&#46; స్థానిక గడువు రిమోట్ వర్కర్లను రద్దు చేయదు&#46;/మీరు అమలు చేసిన ప్రాజెక్ట్‌కే వర్తిస్తుంది&#58;

విజయ ప్రమాణాలు

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ ✅ ఒక ఏజెంట్ పని అసంపూర్ణంగా ఉన్నా, స్థానిక పరీక్ష ఒక సెకను గడువు తర్వాత తిరిగి వస్తుంది:**
- ✅ ప్రతిస్పందన పాక్షిక ఫలితాలను సూచిస్తుంది
- ✅ అందుబాటులో ఉన్న ఫలితాలు తిరిగి ఇవ్వబడతాయి (`"timed_out": true`)
- 4 ఏజెంట్లలో 3 (సమయం)

**20–25 నిమిషాలు**: వ్యాయామం 2&#58; రీట్రై తర్కాన్ని అమలు చేయండి ⭐⭐⭐

---

### అధునాతన (లక్ష్యం)

**వదిలేసే ముందు విఫలమైన ఏజెంట్ పనులను స్వయంచాలకంగా మళ్లీ ప్రయత్నించండి&#46;**: దశలు

**కస్టమ్ రీట్రై కౌంటర్‌లను మళ్లీ క్యూలో పెట్టడం కంటే Service Bus డెలివరీ కౌంట్‌లను ఉపయోగించండి**:

1. **ఏజెంట్లకు రీట్రై హ్యాండ్లర్ జోడించండి:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **డెడ్&#45;లెటర్ క్యూను పర్యవేక్షించండి:**

```python
def process_with_retry(message, receiver, process_func):
    """Process message with automatic retry on failure"""
    try:
        message_data = json.loads(str(message))
        
        # Process the message
        process_func(message_data)
        
        # Success - complete
        receiver.complete_message(message)
        
    except Exception as e:
        if message.delivery_count < 4:
            # Bounded exponential delay: 5s, 10s, 20s.
            # Renew the lock if processing + waiting can exceed its duration.
            time.sleep(5 * 2 ** (message.delivery_count - 1))
            receiver.abandon_message(message)
        else:
            # Max retries exceeded - move to dead letter queue
            print(f"❌ Max attempts exceeded for message {message.message_id}")
            receiver.dead_letter_message(
                message,
                reason="MaxRetriesExceeded",
                error_description=str(e)
            )
```

3. **విజయ ప్రమాణాలు:**

```python
def monitor_dead_letters():
    """Check dead letter queue for failed messages"""
    receiver = servicebus_client.get_queue_receiver(
        'research-tasks',
        sub_queue='deadletter'
    )
    
    with receiver:
        messages = receiver.receive_messages(max_wait_time=5)
        for message in messages:
            print(f"☠️ Dead letter: {message.message_id}")
            print(f"Reason: {message.dead_letter_reason}")
            print(f"Description: {message.dead_letter_error_description}")
```

**✅ ✅ విఫలమైన పనులు స్వయంచాలకంగా మళ్లీ ప్రయత్నించబడతాయి:**
- గరిష్ఠంగా 3 సార్లు (✅ రీట్రై ప్రయత్నాల మధ్య ఘాతాంక బ్యాక్‌ఆఫ్)
- 5s, 10s, 20s (, అవసరమైనప్పుడు సందేశ లాక్ పొడిగింపుతో)✅ గరిష్ఠ రీట్రైలు పూర్తయ్యాక, సందేశాలు డెడ్&#45;లెటర్ క్యూకి వెళ్తాయి
- ✅ డెడ్&#45;లెటర్ సందేశాలను పరిశీలించవచ్చు; వాటిని మళ్లీ ప్రాసెస్ చేయడానికి వేరే ఇడెంపోటెంట్ రికవరీ వర్క్‌ఫ్లో అవసరం
- సమయం

**30–40 నిమిషాలు**: వ్యాయామం 3&#58; సర్క్యూట్ బ్రేకర్‌ను అమలు చేయండి ⭐⭐⭐

---

### అధునాతన (లక్ష్యం)

**విఫలమవుతున్న ఏజెంట్లకు అభ్యర్థనలు నిలిపివేసి, వరుస వైఫల్యాలను నివారించండి&#46;**: దశలు

**సర్క్యూట్ బ్రేకర్ క్లాస్‌ను సృష్టించండి**:

1. **ఏజెంట్ కాల్‌లకు వర్తింపజేయండి:**

```python
from enum import Enum
from datetime import datetime, timedelta, timezone

class CircuitState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if recovered

class CircuitBreaker:
    def __init__(self, failure_threshold=5, timeout_seconds=60):
        self.failure_threshold = failure_threshold
        self.timeout_seconds = timeout_seconds
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED
    
    def call(self, func):
        """Execute function with circuit breaker protection"""
        if self.state == CircuitState.OPEN:
            # Check if timeout expired
            if datetime.now(timezone.utc) - self.last_failure_time > timedelta(seconds=self.timeout_seconds):
                self.state = CircuitState.HALF_OPEN
                print("🔄 Circuit breaker: HALF_OPEN (testing)")
            else:
                raise Exception(f"Circuit breaker OPEN for agent. Try again in {self.timeout_seconds}s")
        
        try:
            result = func()
            
            # Success
            self.failure_count = 0 # Count consecutive failures only
            if self.state == CircuitState.HALF_OPEN:
                self.state = CircuitState.CLOSED
                self.failure_count = 0
                print("✅ Circuit breaker: CLOSED (recovered)")
            
            return result
            
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = datetime.now(timezone.utc)
            
            if self.failure_count >= self.failure_threshold:
                self.state = CircuitState.OPEN
                print(f"🔴 Circuit breaker: OPEN (too many failures)")
            
            raise
```

2. **ఏజెంట్ కాల్‌లకు వర్తింపజేయండి:**

```python
# In orchestrator
agent_circuits = {
    'web': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'academic': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'news': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'social': CircuitBreaker(failure_threshold=5, timeout_seconds=60)
}

def send_to_agent(agent_type, message_data):
    """Send with circuit breaker protection"""
    circuit = agent_circuits[agent_type]
    
    try:
        circuit.call(lambda: send_message(agent_type, message_data))
    except Exception as e:
        print(f"⚠️ Skipping {agent_type} agent: {e}")
        # Continue with other agents
```

ఈ సర్క్యూట్ రక్షించేది **పంపే ఆపరేషన్‌ను**, రిమోట్ వర్కర్ పనిని పూర్తి చేయడాన్ని కాదు: సందేశాన్ని విజయవంతంగా క్యూలో చేర్చడం వల్ల ఏజెంట్ సజీవంగా ఉందని నిర్ధారణ కాదు. `send_message` మీ అప్లికేషన్‌లో సందేశాలను పంపే ఫంక్షన్. ఎగ్జిక్యూషన్ సర్క్యూట్‌ల కోసం, గమనించిన టాస్క్ వైఫల్యాలను/టైమ్‌అవుట్‌లను ఒక స్థిరమైన కోఆర్డినేటర్‌కు అందించండి. ఈ ఇన్-మెమరీ క్లాస్ అనేది ఒకే మెషీన్‌పై నడిచే ప్రదర్శన మాత్రమే; పంపిణీ చేయబడిన సర్క్యూట్ బ్రేకర్ కాదు.

3. **సర్క్యూట్ బ్రేకర్‌ను స్థానికంగా పరీక్షించండి:**

```python
# Run after the class definition; no Azure changes required.
circuit = CircuitBreaker(failure_threshold=5, timeout_seconds=0)
def fail():
    raise RuntimeError("simulated failure")
for _ in range(5):
    try:
        circuit.call(fail)
    except RuntimeError:
        pass
assert circuit.state == CircuitState.OPEN
assert circuit.call(lambda: "recovered") == "recovered"
assert circuit.state == CircuitState.CLOSED
print("Circuit breaker recovery verified")
```

**✅ విజయ ప్రమాణాలు:**
- ✅ 5 వైఫల్యాల తర్వాత సర్క్యూట్ తెరుచుకుంటుంది (అభ్యర్థనలను తిరస్కరిస్తుంది)
- ✅ 60 సెకన్ల తర్వాత సర్క్యూట్ హాఫ్-ఓపెన్ అవుతుంది (పునరుద్ధరణను పరీక్షిస్తుంది)
- ✅ ఇతర ఏజెంట్లు సాధారణంగా పనిచేస్తూనే ఉంటాయి
- ✅ ఏజెంట్ కోలుకున్నప్పుడు సర్క్యూట్ స్వయంచాలకంగా మూసుకుంటుంది

**సమయం**: 40-50 నిమిషాలు

---

## పర్యవేక్షణ మరియు డీబగ్గింగ్

### Application Insights‌తో డిస్ట్రిబ్యూటెడ్ ట్రేసింగ్

**ఫైల్: `src/shared/tracing.py`**

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace
from opentelemetry.trace import SpanKind
import logging
import os

connection_string = os.environ.get('APPLICATIONINSIGHTS_CONNECTION_STRING')

# Configure once per process. Message send/receive trace-context propagation
# and agent attributes on exceptions need explicit instrumentation.
if connection_string:
    configure_azure_monitor(connection_string=connection_string, logger_name=__name__)
tracer = trace.get_tracer(__name__)

# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def trace_agent_call(agent_name, task_id, operation_name, operation):
    """Trace agent operations"""
    with tracer.start_as_current_span(f'agent.{agent_name}.{operation_name}', kind=SpanKind.CLIENT) as span:
        span.set_attribute('agent', agent_name)
        span.set_attribute('task_id', task_id)
        span.set_attribute('operation', operation_name)
        
        try:
            result = operation()
            span.set_attribute('status', 'success')
            logger.info('Agent operation completed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            return result
        except Exception as e:
            span.set_attribute('status', 'error')
            logger.exception('Agent operation failed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            raise
```

### Application Insights క్వెరీలు

**బహుళ-ఏజెంట్ వర్క్‌ఫ్లోలను ట్రాక్ చేయండి:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**ఏజెంట్ల పనితీరును పోల్చండి:**

```kusto
// Compare agent execution times
dependencies
| where name contains "agent"
| summarize 
    avg_duration = avg(duration),
    p95_duration = percentile(duration, 95),
    count = count()
  by agent = tostring(customDimensions.agent)
| order by avg_duration desc
```

**వైఫల్యాల విశ్లేషణ:**

```kusto
// Find which agents fail most
exceptions
| where customDimensions.agent != ""
| summarize 
    failure_count = count(),
    unique_errors = dcount(outerMessage)
  by agent = tostring(customDimensions.agent)
| order by failure_count desc
```

---

## ఖర్చుల విశ్లేషణ

### బహుళ-ఏజెంట్ సిస్టమ్ ఖర్చులు (నెలవారీ అంచనాలు)

ఇవి ప్రణాళిక కోసం ఇచ్చిన ఉదాహరణ గణాంకాలు మాత్రమే; ధర కోట్‌లు కావు: దిగువ మొత్తం **$240-565/నెలకు**. ప్రాంతానుసారంగా ప్రస్తుత ధరలను, యాక్టివ్‌గా ఉన్న/నిష్క్రియ రెప్లికాల గంటలను, ఇన్‌పుట్/అవుట్‌పుట్ టోకెన్ల మిశ్రమం, నిల్వ, టెలిమెట్రీని ధృవీకరించండి. సర్వర్‌లెస్‌లో ముందుగా కేటాయించిన త్రూపుట్‌కు కనీస ఛార్జీ ఉండదు; అయితే అభ్యర్థనలు, నిల్వకు మాత్రం ఛార్జీలు ఉంటాయి.

| భాగం | కాన్ఫిగరేషన్ | ఖర్చు |
|-----------|--------------|------|
| **ఆర్కెస్ట్రేటర్** | 1 Container App (1 vCPU, 2GB) | $30-50 |
| **4 ఏజెంట్లు** | 4 Container Apps (ఒక్కోదానికి 0.5 vCPU, 1GB) | $60-120 |
| **Service Bus** | Standard tier, 10M సందేశాలు | $10-20 |
| **Cosmos DB** | Serverless, 5GB నిల్వ, 1M RUలు | $25-50 |
| **Blob Storage** | 10GB నిల్వ, 100K ఆపరేషన్లు | $5-10 |
| **Application Insights** | 5GB డేటా ఇంజెషన్ | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 10M టోకెన్లు | $100-300 |
| **మొత్తం** | | **$240-565/నెలకు** |

### ఖర్చు తగ్గించే వ్యూహాలు

1. **సాధ్యమైన చోట సర్వర్‌లెస్‌ను ఉపయోగించండి:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **నిష్క్రియంగా ఉన్నప్పుడు ఏజెంట్లను సున్నాకు స్కేల్ చేయండి:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus కోసం బ్యాచింగ్‌ను ఉపయోగించండి:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **తరచుగా ఉపయోగించే ఫలితాలను కాష్ చేయండి:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## ఉత్తమ పద్ధతులు

### ✅ చేయండి:

1. **ఐడెంపొటెంట్ ఆపరేషన్లను ఉపయోగించండి**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **సమగ్ర లాగింగ్‌ను అమలు చేయండి**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **కోరిలేషన్ IDలను ఉపయోగించండి**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **సందేశాల TTLను సెట్ చేయండి (జీవితకాలం)**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **డెడ్-లెటర్ క్యూలను పర్యవేక్షించండి**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ చేయవద్దు:

1. **చక్రీయ డిపెండెన్సీలను సృష్టించవద్దు**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **ఏజెంట్ థ్రెడ్‌లను బ్లాక్ చేయవద్దు**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **పాక్షిక వైఫల్యాలను నిర్లక్ష్యం చేయవద్దు**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **అనంతమైన రీట్రైలను ఉపయోగించవద్దు**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## సమస్యల పరిష్కార మార్గదర్శిని

### సమస్య: సందేశాలు క్యూలోనే నిలిచిపోయాయి

**లక్షణాలు:**
- క్యూలో సందేశాలు పేరుకుపోతాయి
- ఏజెంట్లు సందేశాలను ప్రాసెస్ చేయడం లేదు
- టాస్క్ స్థితి "pending" వద్ద నిలిచిపోయింది

**నిర్ధారణ:**
```bash
# Check queue depth
az servicebus queue show \
  --resource-group "$RG_NAME" \
  --namespace-name mybus \
  --name research-tasks \
  --query "countDetails"

# Check agent logs using Azure CLI
az containerapp logs show --name research-agent --resource-group $RG_NAME --tail 50
```

**పరిష్కారాలు:**

1. **ఏజెంట్ రెప్లికాల సంఖ్యను పెంచండి:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **డెడ్-లెటర్ క్యూను తనిఖీ చేయండి:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### సమస్య: టాస్క్‌కు టైమ్‌అవుట్ ఏర్పడింది/ఎప్పటికీ పూర్తి కావడం లేదు

**లక్షణాలు:**
- టాస్క్ స్థితి ఇలా ఉంటుంది: "in_progress"
- కొన్ని ఏజెంట్లు పూర్తి చేస్తాయి, మరికొన్ని చేయవు
- ఎర్రర్ సందేశాలు లేవు

**నిర్ధారణ:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**పరిష్కారాలు:**

1. **అగ్రిగేటర్‌లో టైమ్‌అవుట్‌ను అమలు చేయండి (అభ్యాసం 1)**

2. **Azure Monitorను ఉపయోగించి ఏజెంట్ వైఫల్యాల కోసం తనిఖీ చేయండి:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **అన్ని ఏజెంట్లు నడుస్తున్నాయని ధృవీకరించండి:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## మరింత తెలుసుకోండి

### అధికారిక డాక్యుమెంటేషన్
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI ఏజెంట్ ఆర్కెస్ట్రేషన్ నమూనాలు](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### ఈ కోర్సులో తదుపరి దశలు
- ← మునుపటిది: [సామర్థ్య ప్రణాళిక](capacity-planning.md)
- → తర్వాతిది: [SKU ఎంపిక](sku-selection.md)
- 🏠 [కోర్సు హోమ్](../../README.md)

### సంబంధిత ఉదాహరణలు
- [మైక్రోసర్వీసెస్ ఉదాహరణ](../../../../examples/microservices) - సర్వీస్ కమ్యూనికేషన్ నమూనాలు
- [Microsoft Foundry Models ఉదాహరణ](../../../../examples/azure-openai-chat) - AI ఇంటిగ్రేషన్

---

## సారాంశం

**మీరు నేర్చుకున్నవి:**
- ✅ ఐదు సమన్వయ నమూనాలు (సీక్వెన్షియల్, ప్యారలల్, హైరార్కికల్, ఈవెంట్-డ్రైవెన్, కన్సెన్సస్)
- ✅ Azureలో బహుళ-ఏజెంట్ ఆర్కిటెక్చర్ (Service Bus, Cosmos DB, Container Apps)
- ✅ పంపిణీ చేయబడిన ఏజెంట్ల మధ్య స్థితి నిర్వహణ
- ✅ టైమ్‌అవుట్ నిర్వహణ, రీట్రైలు, సర్క్యూట్ బ్రేకర్లు
- ✅ పంపిణీ చేయబడిన సిస్టమ్‌ల పర్యవేక్షణ మరియు డీబగ్గింగ్
- ✅ ఖర్చు తగ్గించే వ్యూహాలు

**ముఖ్యాంశాలు:**
1. **సరైన నమూనాను ఎంచుకోండి** - క్రమబద్ధమైన వర్క్‌ఫ్లోల కోసం సీక్వెన్షియల్, వేగం కోసం ప్యారలల్, సరళత కోసం ఈవెంట్-డ్రైవెన్‌ను ఉపయోగించండి
2. **స్థితిని జాగ్రత్తగా నిర్వహించండి** - భాగస్వామ్య స్థితి కోసం Cosmos DB లేదా ఇలాంటి సేవను ఉపయోగించండి
3. **వైఫల్యాలను సమర్థంగా నిర్వహించండి** - టైమ్‌అవుట్‌లు, రీట్రైలు, సర్క్యూట్ బ్రేకర్లు, డెడ్-లెటర్ క్యూలు
4. **ప్రతిదానినీ పర్యవేక్షించండి** - డీబగ్గింగ్‌కు డిస్ట్రిబ్యూటెడ్ ట్రేసింగ్ తప్పనిసరి
5. **ఖర్చులను ఆప్టిమైజ్ చేయండి** - సున్నాకు స్కేల్ చేయండి, సర్వర్‌లెస్‌ను ఉపయోగించండి, కాషింగ్‌ను అమలు చేయండి

**తదుపరి దశలు:**
1. ప్రాక్టికల్ అభ్యాసాలను పూర్తి చేయండి
2. మీ వినియోగ సందర్భం కోసం బహుళ-ఏజెంట్ సిస్టమ్‌ను రూపొందించండి
3. అధ్యయనం చేయండి [SKU ఎంపిక](sku-selection.md) పనితీరు మరియు ఖర్చును ఆప్టిమైజ్ చేయడానికి

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->