# பல முகவர் ஒருங்கிணைப்பு வடிவங்கள்

⏱️ **மதிப்பிடப்பட்ட நேரம்**: படிக்க 60-75 நிமிடங்கள்; செயல்படுத்த பல மணி நேரம் | 💰 **மதிப்பிடப்பட்ட செலவு**: பணிச்சுமையைப் பொறுத்தது | ⭐ **சிக்கல்தன்மை**: மேம்பட்டது

**📚 கற்றல் பாதை:**
- ← முந்தையது: [திறன் திட்டமிடல்](capacity-planning.md) - வள அளவிடுதல் மற்றும் அளவிடுதல் உத்திகள்
- 🎯 **நீங்கள் இங்கே உள்ளீர்கள்**: பல முகவர் ஒருங்கிணைப்பு வடிவங்கள் (ஒழுங்கமைப்பு, தகவல்தொடர்பு, நிலை மேலாண்மை)
- → அடுத்து: [SKU தேர்வு](sku-selection.md) - சரியான Azure சேவைகளைத் தேர்ந்தெடுத்தல்
- 🏠 [பாடநெறி முகப்பு](../../README.md)

---

## நீங்கள் என்ன கற்றுக்கொள்வீர்கள்

இந்தப் பாடத்தை முடிப்பதன் மூலம், நீங்கள்:
- புரிந்துகொள்வீர்கள் **பல முகவர் கட்டமைப்பு** வடிவங்களையும் அவற்றைப் பயன்படுத்த வேண்டிய சூழல்களையும்
- செயல்படுத்துவீர்கள் **ஒழுங்கமைப்பு வடிவங்களை** (மையப்படுத்தப்பட்ட, பரவலாக்கப்பட்ட, படிநிலை)
- வடிவமைப்பீர்கள் **முகவர் தகவல்தொடர்பு** உத்திகளை (ஒத்திசைவான, ஒத்திசைவற்ற, நிகழ்வு-உந்துதல்)
- நிர்வகிப்பீர்கள் **பகிரப்பட்ட நிலையை** விநியோகிக்கப்பட்ட முகவர்கள் முழுவதும்
- பயன்படுத்துவீர்கள் **பல முகவர் அமைப்புகளை** AZD மூலம் Azure-இல்
- பயன்படுத்துவீர்கள் **ஒருங்கிணைப்பு வடிவங்களை** நிஜ உலக AI சூழல்களுக்கு
- விநியோகிக்கப்பட்ட முகவர் அமைப்புகளைக் கண்காணித்து பிழைத்திருத்தம் செய்வீர்கள்

## பல முகவர் ஒருங்கிணைப்பு ஏன் முக்கியம்

### பரிணாமம்: ஒற்றை முகவரிலிருந்து பல முகவர்களுக்கு

**ஒற்றை முகவர் (எளிமையானது):**
```
User → Agent → Response
```
- ✅ புரிந்துகொண்டு செயல்படுத்த எளிது
- ✅ எளிய பணிகளுக்கு வேகமானது
- ❌ ஒற்றை மாதிரியின் திறன்களால் வரையறுக்கப்படுகிறது
- ❌ சிக்கலான பணிகளை இணையாகச் செய்ய முடியாது
- ❌ சிறப்புத் திறன்கள் இல்லை

**பல முகவர் அமைப்பு (மேம்பட்டது):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ குறிப்பிட்ட பணிகளுக்கான சிறப்பு முகவர்கள்
- ✅ வேகத்திற்காக இணைச் செயலாக்கம்
- ✅ மாடுலர்; பராமரிக்க எளிது
- ✅ சிக்கலான பணிச்சுற்றுகளில் சிறப்பாகச் செயல்படும்
- ⚠️ ஒருங்கிணைப்பு தர்க்கம் தேவை

**ஒப்புமை**: ஒற்றை முகவர் என்பது எல்லாப் பணிகளையும் செய்யும் ஒருவரைப் போன்றது. பல முகவர் அமைப்பு என்பது ஒவ்வொரு உறுப்பினருக்கும் தனித்திறன்கள் உள்ள குழுவைப் போன்றது (ஆராய்ச்சியாளர், குறியீட்டாளர், மதிப்பாய்வாளர், எழுத்தாளர்) இணைந்து செயல்படுகிறார்கள்.

---

## முக்கிய ஒருங்கிணைப்பு வடிவங்கள்

### வடிவம் 1: தொடர்ச்சியான ஒருங்கிணைப்பு (பொறுப்புச் சங்கிலி)

**எப்போது பயன்படுத்துவது**: பணிகள் குறிப்பிட்ட வரிசையில் முடிக்கப்பட வேண்டும்; ஒவ்வொரு முகவரும் முந்தைய வெளியீட்டின் அடிப்படையில் செயல்பட வேண்டும்.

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

**நன்மைகள்:**
- ✅ தெளிவான தரவு ஓட்டம்
- ✅ பிழைத்திருத்தம் எளிது
- ✅ கணிக்கக்கூடிய செயலாக்க வரிசை

**வரம்புகள்:**
- ❌ மெதுவானது (இணைச் செயலாக்கம் இல்லை)
- ❌ ஒரு தோல்வி முழுச் சங்கிலியையும் தடுக்கிறது
- ❌ ஒன்றையொன்று சார்ந்த பணிகளைக் கையாள முடியாது

**பயன்பாட்டு எடுத்துக்காட்டுகள்:**
- உள்ளடக்க உருவாக்கப் பணிச்சுற்று (ஆராய்ச்சி → எழுதுதல் → திருத்துதல் → வெளியிடுதல்)
- குறியீடு உருவாக்கம் (திட்டமிடுதல் → செயல்படுத்துதல் → சோதித்தல் → வெளியிடுதல்)
- அறிக்கை உருவாக்கம் (தரவு சேகரிப்பு → பகுப்பாய்வு → காட்சிப்படுத்தல் → சுருக்கம்)

---

### வடிவம் 2: இணை ஒருங்கிணைப்பு (பல முனைகளுக்குப் பிரித்தல்/முடிவுகளை ஒன்றிணைத்தல்)

**எப்போது பயன்படுத்துவது**: சுயாதீனமான பணிகளை ஒரே நேரத்தில் இயக்கி, இறுதியில் முடிவுகளை ஒன்றிணைக்கலாம்.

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

**நன்மைகள்:**
- ✅ வேகமானது (இணைச் செயலாக்கம்)
- ✅ கோளாறு-தாங்கும் திறன் கொண்டது (பகுதி முடிவுகள் ஏற்றுக்கொள்ளத்தக்கவை)
- ✅ கிடைமட்டமாக அளவிடக்கூடியது

**வரம்புகள்:**
- ⚠️ முடிவுகள் வரிசை மாறி வரலாம்
- ⚠️ ஒருங்கிணைப்பு தர்க்கம் தேவை
- ⚠️ சிக்கலான நிலை மேலாண்மை

**பயன்பாட்டு எடுத்துக்காட்டுகள்:**
- பல மூலங்களிலிருந்து தரவு திரட்டல் (API-கள் + தரவுத்தளங்கள் + வலைத் தரவு சேகரிப்பு)
- போட்டித்திறன் பகுப்பாய்வு (பல மாதிரிகள் தீர்வுகளை உருவாக்கி, சிறந்தது தேர்ந்தெடுக்கப்படும்)
- மொழிபெயர்ப்பு சேவைகள் (பல மொழிகளுக்கு ஒரே நேரத்தில் மொழிபெயர்த்தல்)

---

### வடிவம் 3: படிநிலை ஒருங்கிணைப்பு (மேலாளர்-பணியாளர்)

**எப்போது பயன்படுத்துவது**: துணைப் பணிகளைக் கொண்ட சிக்கலான பணிச்சுற்றுகளில் பணிகளை ஒப்படைக்க வேண்டியிருக்கும்.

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

**நன்மைகள்:**
- ✅ சிக்கலான பணிச்சுற்றுகளைக் கையாளும்
- ✅ மாடுலர்; பராமரிக்க எளிது
- ✅ பொறுப்புகளின் எல்லைகள் தெளிவானவை

**வரம்புகள்:**
- ⚠️ மேலும் சிக்கலான கட்டமைப்பு
- ⚠️ அதிக தாமதம் (பல ஒருங்கிணைப்பு அடுக்குகள்)
- ⚠️ அதிநவீன ஒழுங்கமைப்பு தேவை

**பயன்பாட்டு எடுத்துக்காட்டுகள்:**
- நிறுவன ஆவணச் செயலாக்கம் (வகைப்படுத்துதல் → வழிமாற்றுதல் → செயலாக்கம் → காப்பகப்படுத்துதல்)
- பல-நிலை தரவுப் பணிச்சுற்றுகள் (உள்வாங்குதல் → சுத்தம் செய்தல் → உருமாற்றுதல் → பகுப்பாய்வு → அறிக்கை)
- சிக்கலான தானியக்கப் பணிச்சுற்றுகள் (திட்டமிடுதல் → வள ஒதுக்கீடு → செயலாக்கம் → கண்காணிப்பு)

---

### வடிவம் 4: நிகழ்வு-உந்துதல் ஒருங்கிணைப்பு (வெளியீட்டாளர்-சந்தாதாரர்)

**எப்போது பயன்படுத்துவது**: முகவர்கள் நிகழ்வுகளுக்குப் பதிலளிக்க வேண்டியிருக்கும்; தளர்வான இணைப்பு விரும்பத்தக்கது.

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

**நன்மைகள்:**
- ✅ முகவர்களுக்கு இடையே தளர்வான இணைப்பு
- ✅ புதிய முகவர்களைச் சேர்ப்பது எளிது (சந்தா செய்தாலே போதும்)
- ✅ ஒத்திசைவற்ற செயலாக்கம்
- ✅ மீள்திறன் கொண்டது (செய்தி நிலைத்தன்மை)

**வரம்புகள்:**
- ⚠️ இறுதியில் ஒத்திசைவு ஏற்படும்
- ⚠️ பிழைத்திருத்தம் சிக்கலானது
- ⚠️ செய்தி வரிசைப்படுத்தல் சவால்கள்

**பயன்பாட்டு எடுத்துக்காட்டுகள்:**
- நிகழ்நேரக் கண்காணிப்பு அமைப்புகள் (எச்சரிக்கைகள், டாஷ்போர்டுகள், பதிவுகள்)
- பல-வழி அறிவிப்புகள் (மின்னஞ்சல், SMS, புஷ், Slack)
- தரவு செயலாக்கப் பணிச்சுற்றுகள் (ஒரே தரவைப் பயன்படுத்தும் பல நுகர்வோர்)

---

### வடிவம் 5: ஒருமித்த கருத்து அடிப்படையிலான ஒருங்கிணைப்பு (வாக்கெடுப்பு/குவாரம்)

**எப்போது பயன்படுத்துவது**: தொடர்வதற்கு முன் பல முகவர்களின் ஒப்புதல் தேவை.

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

**நன்மைகள்:**
- ✅ அதிக துல்லியம் (பல கருத்துகள்)
- ✅ கோளாறு-தாங்கும் திறன் கொண்டது (சிறுபான்மைத் தோல்விகள் ஏற்றுக்கொள்ளத்தக்கவை)
- ✅ தர உறுதி உள்ளமைக்கப்பட்டது

**வரம்புகள்:**
- ❌ செலவு அதிகம் (பல மாதிரி அழைப்புகள்)
- ❌ மெதுவானது (எல்லா முகவர்களுக்காகவும் காத்திருத்தல்)
- ⚠️ முரண்பாடுகளைத் தீர்க்க வேண்டும்

**பயன்பாட்டு எடுத்துக்காட்டுகள்:**
- உள்ளடக்கத் தணிக்கை (பல மாதிரிகள் உள்ளடக்கத்தை மதிப்பாய்வு செய்கின்றன)
- குறியீடு மதிப்பாய்வு (பல லிண்டர்கள்/பகுப்பாய்விகள்)
- மருத்துவ நோயறிதல் (பல AI மாதிரிகள், நிபுணர் சரிபார்ப்பு)

---

## கட்டமைப்பு மேலோட்டம்

### Azure-இல் முழுமையான பல முகவர் அமைப்பு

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

**முக்கிய கூறுகள்:**

| கூறு | நோக்கம் | Azure சேவை |
|-----------|---------|---------------|
| **API நுழைவாயில்** | நுழைவுப் புள்ளி, விகிதக் கட்டுப்பாடு, அங்கீகாரம் | API Management |
| **ஒழுங்கமைப்பி** | முகவர் பணிச்சுற்றுகளை ஒருங்கிணைக்கிறது | Container Apps |
| **செய்தி வரிசை** | ஒத்திசைவற்ற தகவல்தொடர்பு | Service Bus / Event Hubs |
| **முகவர்கள்** | சிறப்புப் பெற்ற AI பணியாளர்கள் | Container Apps / Functions |
| **நிலைச் சேமிப்பு** | பகிரப்பட்ட நிலை, பணி கண்காணிப்பு | Cosmos DB |
| **கலைப்பொருள் சேமிப்பு** | ஆவணங்கள், முடிவுகள், பதிவுகள் | Blob Storage |
| **கண்காணிப்பு** | விநியோகிக்கப்பட்ட தடமறிதல், பதிவுகள் | Application Insights |

Service Bus வரிசைகள்/தலைப்புகள் மற்றும் Event Hubs ஆகியவை வெவ்வேறு விநியோக/மற்றும் நுகர்வு மாதிரிகளைக் கொண்ட வெவ்வேறு சேவைகள்; கீழுள்ள Service Bus பணியாளர் குறியீட்டுக்கு Event Hubs நேரடி மாற்றாகாது. இணைநிலை, நிலைத்திருக்கும் செய்திகள், மாதிரி வாக்கெடுப்பு ஆகியவை தனித்தனியாகக் கோளாறு-தாங்கும் திறனையோ அதிக துல்லியத்தையோ உறுதிசெய்யாது.

---

## முன்தேவைகள்

### தேவையான கருவிகள்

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

### Azure தேவைகள்

- செயலில் உள்ள Azure சந்தா
- பின்வருவனவற்றை உருவாக்குவதற்கான அனுமதிகள்:
  - Container Apps
  - Service Bus பெயரிடைவெளிகள்
  - Cosmos DB கணக்குகள்
  - சேமிப்பகக் கணக்குகள்
  - Application Insights

### முன்தேவையான அறிவு

நீங்கள் பின்வருவனவற்றை முடித்திருக்க வேண்டும்:
- [கட்டமைப்பு மேலாண்மை](../chapter-03-configuration/configuration.md)
- [அங்கீகாரம் மற்றும் பாதுகாப்பு](../chapter-03-configuration/authsecurity.md)
- [மைக்ரோசேவைகள் எடுத்துக்காட்டு](../../../../examples/microservices)

---

## செயலாக்க வழிகாட்டி

> **பயன்படுத்தக்கூடிய ஆய்வகமல்ல; வடிவமைப்பு துணுக்குகள்:** திட்டக் கோப்புறை அமைப்பும் `File:` கீழுள்ள பெயரிடல்களும் உங்கள் சொந்தத் திட்டத்தில் உருவாக்க வேண்டிய கோப்புகளை விவரிக்கின்றன; இந்தக் களஞ்சியத்தில் முழுமையான `multi-agent-system` பயன்பாடு இல்லை. விடுபட்டவற்றில் main/அளவுரு வார்ப்புருக்கள், Container Apps சூழல்/பதிவகம், Dockerfiles மற்றும் சார்பு பூட்டுக் கோப்புகள், Cosmos தரவுத்தள/கொள்கலன் அமைப்பு, மாதிரி வெளியீடுகள், அடையாள/பங்கு உள்ளமைவு, அளவிடுதல் விதிகள், இணை பணியாளர்கள்/வரிசைகள் ஆகியவை அடங்கும். இந்தத் துணுக்குகள் `azd init` இந்தக் கோப்புகளை உருவாக்கும் எனவோ `azd up` மாற்றமின்றிப் பயன்படுத்தி வெளியிடலாம் எனவோ எதிர்பார்க்க வேண்டாம். செயல்படுத்தக்கூடிய தொடக்கப் புள்ளிக்கு, இதை முடிக்கவும் [பல முகவர் அடிப்படைகள்](../chapter-05-multi-agent/multi-agent-basics.md).

**இயக்கநேர முன்கணிப்புகள்:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask, மற்றும் (கண்காணிப்புக்காக) `azure-monitor-opentelemetry`; ஒவ்வொரு சேவைப் படிமத்திலும் Python இறக்குமதிப் பாதையில் வைக்கவும். Cosmos `shared` கொள்கலன் ஏற்கெனவே பகிர்வு விசையுடன் இருக்க வேண்டும் `agent-state/tasks` . விசை அடிப்படையிலான இணைப்புகள் இந்தத் துணுக்குகளை எளிமையாக்குகின்றன; அவை தயாரிப்பு வழிகாட்டுதல் அல்ல: வரையறுக்கப்பட்ட Service Bus அனுமதிகளுடன் நிர்வகிக்கப்பட்ட அடையாளங்களை முன்னுரிமைப்படுத்தவும் `/id`; விசைகளை வெளியீடுகளிலோ பதிவுகளிலோ வெளிப்படுத்த வேண்டாம்./Cosmos/OpenAI தரவுத் தளப் பங்கு அனுமதிகள். விசைகளை வெளியீடுகளிலோ பதிவுகளிலோ வெளிப்படுத்த வேண்டாம்.

Service Bus வழங்கல் **குறைந்தபட்சம் ஒருமுறை**. ஒவ்வொரு பணிக்கும் இட idempotency-ஐ நிலைத்துச் சேமிக்கவும் **மற்றும் படிநிலைக்கும்**, நம்பிக்கையூட்டும் ஒத்திசைவைப் பயன்படுத்தவும் (ETags) படிக்க/மாற்ற/எழுதும் நிலைக்காகவும், நீண்ட செயலாக்கத்தின்போது செய்திப் பூட்டுகளைப் புதுப்பிக்கவும். கீழுள்ள எளிய நிலை மேலாளர் தொடர்ச்சியான செயலாக்கத்திற்கு மட்டுமே; இந்தத் தயாரிப்பு உறுதிப்பாடுகளைச் செயல்படுத்தவில்லை.

### திட்டக் கட்டமைப்பு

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

## பாடம் 1: தொடர்ச்சியான ஒருங்கிணைப்பு வடிவம்

### செயலாக்கம்: உள்ளடக்க உருவாக்கப் பணிச்சுற்று

தொடர்ச்சியான பணிச்சுற்றை வடிவமைப்போம்: ஆராய்ச்சி → எழுதுதல் → திருத்துதல். வெளியிடுதல் இந்த எடுத்துக்காட்டில் இல்லை.

### 1. AZD உள்ளமைவு

**கோப்பு: `azure.yaml`**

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

### 2. உள்கட்டமைப்பு: ஒருங்கிணைப்புக்கான Service Bus

**கோப்பு: `infra/core/servicebus.bicep`**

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

### 3. பகிரப்பட்ட நிலை மேலாளர்

**கோப்பு: `src/shared/state_manager.py`**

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

### 4. ஒழுங்கமைப்பி சேவை

**கோப்பு: `src/orchestrator/app.py`**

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

### 5. ஆராய்ச்சி முகவர்

**கோப்பு: `src/agents/research/app.py`**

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

### 6. எழுத்தாளர் முகவர்

**கோப்பு: `src/agents/writer/app.py`**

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

### 7. திருத்துநர் முகவர்

**கோப்பு: `src/agents/editor/app.py`**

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

### 8. வெளியிட்டு சோதிக்கவும்

இந்தக் கட்டளைகள் பொருந்தும் **விடுபட்ட திட்டக் கோப்புகளை நீங்கள் செயல்படுத்திய பின்னரே**. Foundry முகவரை ஊடாடும் முறையில் தொடங்குவது தனியான பணிச்சுற்று; இது இந்த Service Bus வடிவமைப்பை உருவாக்காது.

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> பார்க்கவும் [AZD AI CLI கட்டளைகள்](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) அனைத்து `azd ai` குறியீடுகள் மற்றும் விருப்பங்களுக்கும்.

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ எதிர்பார்க்கப்படும் வெளியீடு:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**பணியின் முன்னேற்றத்தைச் சரிபார்க்கவும்:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ எதிர்பார்க்கப்படும் வெளியீடு (முடிக்கப்பட்டது):**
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

## பாடம் 2: இணை ஒருங்கிணைப்பு வடிவம்

### செயலாக்கம்: பல மூல ஆராய்ச்சி திரட்டல்

பல மூலங்களிலிருந்து தகவல்களை ஒரே நேரத்தில் சேகரிக்கும் இணை அமைப்பை உருவாக்குவோம்.

### இணை ஒழுங்கமைப்பி

**கோப்பு: `src/orchestrator/parallel_workflow.py`**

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

### ஒருங்கிணைப்பு தர்க்கம்

**கோப்பு: `src/agents/aggregator/app.py`**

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

**இணை வடிவத்தின் நன்மைகள்:**
- ⚡ **சாத்தியமான குறைந்த தாமதம்** (மெதுவான பணியாளர் மற்றும் ஒருங்கிணைப்பு மேலதிகச் செலவால் வரையறுக்கப்படும்)
- 🔄 **பகுதி முடிவுகளை ஆதரிக்கலாம்** வெளிப்படையான காலக்கெடு மற்றும் தோல்விக் கொள்கையுடன் (அடிப்படை திரட்டியில் செயல்படுத்தப்படவில்லை)
- 📈 **அளவிடக்கூடியது** (மேலும் முகவர்களை எளிதாகச் சேர்க்கலாம்)

---

## நடைமுறைப் பயிற்சிகள்

### பயிற்சி 1: காலக்கெடு கையாளுதலைச் சேர்க்கவும் ⭐⭐ (நடுத்தரம்)

**இலக்கு**: மெதுவான முகவர்களுக்காகத் திரட்டி என்றென்றும் காத்திருக்காதபடி காலக்கெடு தர்க்கத்தைச் செயல்படுத்தவும்.

**தொடக்கப் புள்ளி:** வரிசைப் பணியாளருடன் ஒருங்கிணைப்பதற்கு முன் இந்த உள்ளூர் காலக்கெடு உருவகப்படுத்தலை இயக்கவும். மற்றொரு செய்தி வரும்போது மட்டுமே சரிபார்க்கப்படும் காலக்கெடு, விடுபட்ட பணியாளர் எதையும் அனுப்பாவிட்டால் ஒருபோதும் செயல்படாது.

**படிகள்**:

1. **திரட்டியில் காலக்கெடு கண்காணிப்பைச் சேர்க்கவும்:**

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

2. **எதிர்பார்க்கப்படும் வெளியீடு:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **வரிசை அமைப்புடன் ஒருங்கிணைத்தல் (வடிவமைப்புப் பணி):** பணியை உருவாக்கும்போது அனுப்பல் காலக்கெடுவையும் எதிர்பார்க்கப்படும் முகவர்களையும் நிலைத்துச் சேமிக்கவும்; உள்வரும் முடிவுகளிலிருந்து சுயமாக அவ்வப்போது காலக்கெடுவைச் சரிபார்க்கவும்; பகுதி முடிவுகளை அணுவகமாக இறுதிப்படுத்தவும்; இறுதிப்படுத்தப்பட்ட பணிகளுக்கான தாமதமான/நகல் செய்திகளைப் புறக்கணிக்கவும். உள்ளூர் காலக்கெடு தொலைநிலைப் பணியாளர்களை ரத்து செய்யாது.

நீங்கள் செயல்படுத்திய திட்டத்திற்கு மட்டும்:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ வெற்றிக்கான அளவுகோல்கள்:**
- ✅ ஒரு முகவர் பணி முழுமையடையாவிட்டாலும், உள்ளூர் சோதனை ஒரு விநாடி காலக்கெடுவுக்குப் பிறகு திரும்பும்
- ✅ பதில் பகுதி முடிவுகளைக் குறிக்கும் (`"timed_out": true`)
- ✅ கிடைக்கக்கூடிய முடிவுகள் திருப்பியளிக்கப்படும் (4 முகவர்களில் 3 பேர்)

**நேரம்**: 20-25 நிமிடங்கள்

---

### பயிற்சி 2: மீள்முயற்சி தர்க்கத்தைச் செயல்படுத்தவும் ⭐⭐⭐ (மேம்பட்டது)

**இலக்கு**: கைவிடுவதற்கு முன் தோல்வியடைந்த முகவர் பணிகளைத் தானாக மீண்டும் முயற்சிக்கவும்.

**படிகள்**:

1. **தனிப்பயன் மீள்முயற்சி எண்ணிக்கைகளை மீண்டும் வரிசைப்படுத்துவதற்குப் பதிலாக Service Bus விநியோக எண்ணிக்கைகளைப் பயன்படுத்தவும்:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **முகவர்களில் மீள்முயற்சி கையாளியைக் சேர்க்கவும்:**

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

3. **இறந்த-கடித வரிசையைக் கண்காணிக்கவும்:**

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

**✅ வெற்றிக்கான அளவுகோல்கள்:**
- ✅ தோல்வியடைந்த பணிகள் தானாக மீண்டும் முயற்சிக்கப்படும் (அதிகபட்சம் 3 முறை)
- ✅ மீள்முயற்சிகளுக்கு இடையே அதிவேகப் பின்னடைவு (5s, 10s, 20s), தேவைப்படும் இடங்களில் செய்திப் பூட்டு புதுப்பித்தலுடன்
- ✅ அதிகபட்ச மீள்முயற்சிகளுக்குப் பிறகு, செய்திகள் இறந்த-கடித வரிசைக்குச் செல்லும்
- ✅ இறந்த-கடிதச் செய்திகளை ஆய்வு செய்யலாம்; மீண்டும் இயக்குவதற்கு தனியான idempotent மீட்புப் பணிச்சுற்று தேவை

**நேரம்**: 30-40 நிமிடங்கள்

---

### பயிற்சி 3: சர்க்யூட் பிரேக்கரைச் செயல்படுத்தவும் ⭐⭐⭐ (மேம்பட்டது)

**இலக்கு**: தோல்வியடையும் முகவர்களுக்கான கோரிக்கைகளை நிறுத்தி, தொடர் தோல்விகளைத் தடுக்கவும்.

**படிகள்**:

1. **சர்க்யூட் பிரேக்கர் வகுப்பை உருவாக்கவும்:**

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

2. **முகவர் அழைப்புகளுக்குப் பயன்படுத்தவும்:**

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

இந்த சர்க்யூட் பாதுகாப்பது **அனுப்பும் செயல்பாட்டை**, தொலைநிலைப் பணியாளரிடமிருந்து நிறைவு பெறுவதை அல்ல: ஒரு செய்தியை வெற்றிகரமாக வரிசையில் சேர்ப்பது, ஒரு முகவர் செயல்பாட்டில் இருக்கிறாரா என்பதைப் பற்றி எதையும் தெரிவிக்காது. `send_message` என்பது உங்கள் பயன்பாட்டின் அனுப்புநர் செயல்பாடாகும். செயலாக்க சர்க்யூட்டுகளுக்கு, கவனிக்கப்பட்ட பணி தோல்விகளை/நேரமுடிவுகளை நீடித்த ஒருங்கிணைப்பாளருக்கு வழங்குங்கள். இந்த நினைவக வகுப்பு ஒரு தனிக் கணினியில் இயங்கும் விளக்க உதாரணம் மட்டுமே; இது விநியோகிக்கப்பட்ட சர்க்யூட் பிரேக்கர் அல்ல.

3. **சர்க்யூட் பிரேக்கரை உள்ளூரில் சோதிக்கவும்:**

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

**✅ வெற்றிக்கான அளவுகோல்கள்:**
- ✅ 5 தோல்விகளுக்குப் பிறகு, சர்க்யூட் திறக்கப்படும் (கோரிக்கைகளை நிராகரிக்கும்)
- ✅ 60 விநாடிகளுக்குப் பிறகு, சர்க்யூட் அரை-திறந்த நிலைக்குச் செல்லும் (மீட்பைச் சோதிக்கும்)
- ✅ பிற முகவர்கள் வழக்கம்போல் தொடர்ந்து செயல்படுவார்கள்
- ✅ முகவர் மீண்டதும் சர்க்யூட் தானாக மூடப்படும்

**நேரம்**: 40-50 நிமிடங்கள்

---

## கண்காணிப்பும் பிழைத்திருத்தமும்

### Application Insights மூலம் விநியோகிக்கப்பட்ட தடமறிதல்

**கோப்பு: `src/shared/tracing.py`**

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

### Application Insights வினவல்கள்

**பல-முகவர் பணிப்பாய்வுகளைக் கண்காணித்தல்:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**முகவர்களின் செயல்திறனை ஒப்பிடுதல்:**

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

**தோல்விப் பகுப்பாய்வு:**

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

## செலவுப் பகுப்பாய்வு

### பல-முகவர் அமைப்புகளின் செலவுகள் (மாதாந்திர மதிப்பீடுகள்)

இவை திட்டமிடலுக்கான தோராயமான மதிப்பீடுகள் மட்டுமே; மேற்கோள் விலைகள் அல்ல: கீழுள்ள மொத்தம் **$240-565/மாதத்திற்கு**. தற்போதைய பிராந்தியக் கட்டணங்கள், செயலில் உள்ள/செயலற்ற பிரதிப் பயன்பாட்டு நேரங்கள், உள்ளீட்டு/வெளியீட்டு டோக்கன் கலவை, சேமிப்பகம் மற்றும் தொலைஅளவீட்டைச் சரிபார்க்கவும். சர்வர்லெஸுக்கு முன்பதிவு செய்யப்பட்ட செயல்திறன் குறைந்தபட்சம் தேவையில்லை; ஆனால் கோரிக்கைகளுக்கும் சேமிப்பகத்திற்கும் கட்டணம் விதிக்கப்படும்.

| கூறு | உள்ளமைவு | செலவு |
|-----------|--------------|------|
| **ஒருங்கிணைப்பாளர்** | 1 Container App (1 vCPU, 2GB) | $30-50 |
| **4 முகவர்கள்** | 4 Container Apps (ஒவ்வொன்றும் 0.5 vCPU, 1GB) | $60-120 |
| **Service Bus** | Standard அடுக்கு, 10M செய்திகள் | $10-20 |
| **Cosmos DB** | சர்வர்லெஸ், 5GB சேமிப்பகம், 1M RUs | $25-50 |
| **Blob Storage** | 10GB சேமிப்பகம், 100K செயல்பாடுகள் | $5-10 |
| **Application Insights** | 5GB உட்செலுத்தல் | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 10M டோக்கன்கள் | $100-300 |
| **மொத்தம்** | | **$240-565/மாதத்திற்கு** |

### செலவைக் குறைக்கும் உத்திகள்

1. **முடிந்தவரை சர்வர்லெஸைப் பயன்படுத்துங்கள்:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **செயலற்றிருக்கும்போது முகவர்களின் எண்ணிக்கையை பூஜ்ஜியமாகக் குறையச் செய்யுங்கள்:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus-க்கு தொகுப்பாக்கத்தைப் பயன்படுத்துங்கள்:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **அடிக்கடி பயன்படுத்தப்படும் முடிவுகளைத் தேக்ககப்படுத்துங்கள்:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## சிறந்த நடைமுறைகள்

### ✅ செய்யவும்:

1. **மீண்டும் இயக்கினாலும் ஒரே முடிவைத் தரும் செயல்பாடுகளைப் பயன்படுத்துங்கள்**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **விரிவான பதிவேட்டைப் பயன்படுத்துங்கள்**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **தொடர்பு ID-களைப் பயன்படுத்துங்கள்**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **செய்திகளுக்கு TTL அமைக்கவும் (வாழ்நாள்)**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **இறந்த-கடித வரிசைகளைக் கண்காணிக்கவும்**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ செய்ய வேண்டாம்:

1. **சுழல் சார்புகளை உருவாக்க வேண்டாம்**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **முகவர் த்ரெட்களைத் தடுக்க வேண்டாம்**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **பகுதி தோல்விகளைப் புறக்கணிக்க வேண்டாம்**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **முடிவில்லா மறுமுயற்சிகளைப் பயன்படுத்த வேண்டாம்**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## பிழைத்திருத்த வழிகாட்டி

### சிக்கல்: வரிசையில் செய்திகள் சிக்கியுள்ளன

**அறிகுறிகள்:**
- வரிசையில் செய்திகள் குவிகின்றன
- முகவர்கள் செயலாக்கவில்லை
- பணியின் நிலை "நிலுவையில்" என்று சிக்கியுள்ளது

**காரணம் கண்டறிதல்:**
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

**தீர்வுகள்:**

1. **முகவர் பிரதிகளின் எண்ணிக்கையை அதிகரிக்கவும்:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **இறந்த-கடித வரிசையைச் சரிபார்க்கவும்:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### சிக்கல்: பணியின் நேரம் முடிந்தது/ஒருபோதும் நிறைவடைவதில்லை

**அறிகுறிகள்:**
- பணியின் நிலை "in_progress"
- சில முகவர்கள் நிறைவு செய்கின்றனர்; மற்றவர்கள் செய்வதில்லை
- பிழைச் செய்திகள் இல்லை

**காரணம் கண்டறிதல்:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**தீர்வுகள்:**

1. **திரட்டியில் நேரமுடிவைச் செயல்படுத்தவும் (பயிற்சி 1)**

2. **Azure Monitor மூலம் முகவர் தோல்விகள் உள்ளனவா எனச் சரிபார்க்கவும்:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **அனைத்து முகவர்களும் இயங்குகின்றனவா எனச் சரிபார்க்கவும்:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## மேலும் அறிக

### அதிகாரப்பூர்வ ஆவணங்கள்
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI முகவர் ஒருங்கிணைப்பு வடிவங்கள்](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### இந்தப் பாடநெறியின் அடுத்த படிகள்
- ← முந்தையது: [திறன் திட்டமிடல்](capacity-planning.md)
- → அடுத்து: [SKU தேர்வு](sku-selection.md)
- 🏠 [பாடநெறி முகப்பு](../../README.md)

### தொடர்புடைய எடுத்துக்காட்டுகள்
- [மைக்ரோசேவைகள் எடுத்துக்காட்டு](../../../../examples/microservices) - சேவைத் தொடர்பு வடிவங்கள்
- [Microsoft Foundry Models எடுத்துக்காட்டு](../../../../examples/azure-openai-chat) - AI ஒருங்கிணைப்பு

---

## சுருக்கம்

**நீங்கள் கற்றுக்கொண்டவை:**
- ✅ ஐந்து ஒருங்கிணைப்பு வடிவங்கள் (தொடர்நிலை, இணைநிலை, படிநிலை, நிகழ்வு-உந்துதல், ஒருமித்த கருத்து)
- ✅ Azure-இல் பல-முகவர் கட்டமைப்பு (Service Bus, Cosmos DB, Container Apps)
- ✅ விநியோகிக்கப்பட்ட முகவர்களிடையே நிலையை நிர்வகித்தல்
- ✅ நேரமுடிவு கையாளுதல், மறுமுயற்சிகள், சர்க்யூட் பிரேக்கர்கள்
- ✅ விநியோகிக்கப்பட்ட அமைப்புகளைக் கண்காணித்தலும் பிழைத்திருத்தமும்
- ✅ செலவைக் குறைக்கும் உத்திகள்

**முக்கிய குறிப்புகள்:**
1. **சரியான வடிவத்தைத் தேர்ந்தெடுக்கவும்** - வரிசைப்படுத்தப்பட்ட பணிப்பாய்வுகளுக்கு தொடர்நிலை, வேகத்துக்கு இணைநிலை, நெகிழ்வுத்தன்மைக்கு நிகழ்வு-உந்துதல்
2. **நிலையை கவனமாக நிர்வகிக்கவும்** - பகிரப்பட்ட நிலைக்கு Cosmos DB அல்லது அதைப் போன்றவற்றைப் பயன்படுத்துங்கள்
3. **தோல்விகளைச் சீராகக் கையாளுங்கள்** - நேரமுடிவுகள், மறுமுயற்சிகள், சர்க்யூட் பிரேக்கர்கள், இறந்த-கடித வரிசைகள்
4. **அனைத்தையும் கண்காணிக்கவும்** - பிழைத்திருத்தத்திற்கு விநியோகிக்கப்பட்ட தடமறிதல் இன்றியமையாதது
5. **செலவுகளைச் சீராக்குங்கள்** - பூஜ்ஜியமாகக் குறையச் செய்தல், சர்வர்லெஸைப் பயன்படுத்துதல், தேக்ககப்படுத்தலைச் செயல்படுத்துதல்

**அடுத்த படிகள்:**
1. நடைமுறைப் பயிற்சிகளை முடிக்கவும்
2. உங்கள் பயன்பாட்டிற்கான பல-முகவர் அமைப்பை உருவாக்கவும்
3. படிக்கவும் [SKU தேர்வு](sku-selection.md) செயல்திறனையும் செலவையும் மேம்படுத்த

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->