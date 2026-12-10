# मल्टि-एजेन्ट समन्वय ढाँचाहरू

⏱️ **अनुमानित समय**: पढ्न ६०–७५ मिनेट; कार्यान्वयन गर्न धेरै घण्टा | 💰 **अनुमानित लागत**: कार्यभारमा निर्भर | ⭐ **जटिलता**: उन्नत

**📚 सिकाइ मार्ग:**
- ← अघिल्लो: [क्षमता योजना](capacity-planning.md) - स्रोतको आकार निर्धारण र स्केलिङ रणनीतिहरू
- 🎯 **तपाईं यहाँ हुनुहुन्छ**: मल्टि-एजेन्ट समन्वय ढाँचाहरू (अर्केस्ट्रेसन, सञ्चार, अवस्था व्यवस्थापन)
- → अर्को: [SKU छनोट](sku-selection.md) - उपयुक्त Azure सेवाहरू छनोट गर्ने
- 🏠 [पाठ्यक्रम गृहपृष्ठ](../../README.md)

---

## तपाईंले के सिक्नुहुनेछ

यो पाठ पूरा गरेपछि तपाईंले:
- बुझ्नुहुनेछ **मल्टि-एजेन्ट आर्किटेक्चरका** ढाँचाहरू र तिनलाई कहिले प्रयोग गर्ने
- कार्यान्वयन गर्नुहुनेछ **अर्केस्ट्रेसन ढाँचाहरू** (केन्द्रीकृत, विकेन्द्रीकृत, पदानुक्रमिक)
- डिजाइन गर्नुहुनेछ **एजेन्ट सञ्चारका** रणनीतिहरू (समकालिक, असमकालिक, घटना-प्रेरित)
- व्यवस्थापन गर्नुहुनेछ **साझा अवस्था** वितरित एजेन्टहरूबीच
- डिप्लोय गर्नुहुनेछ **मल्टि-एजेन्ट प्रणालीहरू** Azure मा AZD प्रयोग गरेर
- लागू गर्नुहुनेछ **समन्वय ढाँचाहरू** वास्तविक संसारका AI परिदृश्यहरूमा
- वितरित एजेन्ट प्रणालीहरूको निगरानी र डिबग गर्नुहुनेछ

## मल्टि-एजेन्ट समन्वय किन महत्त्वपूर्ण छ

### विकासक्रम: एकल एजेन्टदेखि मल्टि-एजेन्टसम्म

**एकल एजेन्ट (सरल):**
```
User → Agent → Response
```
✅ बुझ्न र कार्यान्वयन गर्न सजिलो
- ✅ सरल कार्यहरूमा छिटो
- ❌ एउटै मोडेलको क्षमताले सीमित
- ❌ जटिल कार्यहरू समानान्तर रूपमा गर्न सक्दैन
- ❌ विशेषज्ञता छैन

**मल्टि-एजेन्ट प्रणाली (उन्नत):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
✅ विशिष्ट कार्यहरूका लागि विशेषज्ञ एजेन्टहरू
- ✅ गतिको लागि समानान्तर कार्यान्वयन
- ✅ मोड्युलर र मर्मत गर्न सजिलो
- ✅ जटिल कार्यप्रवाहमा बढी प्रभावकारी
- ⚠️ समन्वय तर्क आवश्यक पर्छ

**उपमा**: एकल एजेन्ट भनेको सबै काम एउटै व्यक्तिले गर्नुजस्तै हो। मल्टि-एजेन्ट भनेको प्रत्येक सदस्यसँग विशेष सीप भएको टोलीजस्तै हो (अनुसन्धानकर्ता, कोडर, समीक्षक, लेखक) जो मिलेर काम गर्छन्।

---

## मुख्य समन्वय ढाँचाहरू

### ढाँचा १: क्रमिक समन्वय (जिम्मेवारीको शृङ्खला)

**कहिले प्रयोग गर्ने**: कार्यहरू निश्चित क्रममा पूरा गर्नुपर्छ र प्रत्येक एजेन्टले अघिल्लो नतिजामा आधारित भएर काम गर्छ।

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

**फाइदाहरू:**
- ✅ स्पष्ट डेटा प्रवाह
- ✅ डिबग गर्न सजिलो
- ✅ पूर्वानुमान गर्न सकिने कार्यान्वयन क्रम

**सीमितताहरू:**
- ❌ ढिलो (समानान्तरता छैन)
- ❌ एउटै विफलताले पूरै शृङ्खला रोक्छ
- ❌ परस्पर निर्भर कार्यहरू सम्हाल्न सक्दैन

**प्रयोगका उदाहरणहरू:**
- सामग्री सिर्जना पाइपलाइन (अनुसन्धान → लेखन → सम्पादन → प्रकाशन)
- कोड निर्माण (योजना → कार्यान्वयन → परीक्षण → डिप्लोय)
- प्रतिवेदन निर्माण (डेटा सङ्कलन → विश्लेषण → दृश्याङ्कन → सारांश)

---

### ढाँचा २: समानान्तर समन्वय (Fan-Out/Fan-In)

**कहिले प्रयोग गर्ने**: स्वतन्त्र कार्यहरू एकैसाथ चलाउन सकिन्छ र अन्त्यमा नतिजाहरू जोडिन्छन्।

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

**फाइदाहरू:**
- ✅ छिटो (समानान्तर कार्यान्वयन)
- ✅ विफलता सहनशील (आंशिक नतिजा स्वीकार्य)
- ✅ तेर्सो रूपमा स्केल हुन्छ

**सीमितताहरू:**
- ⚠️ नतिजाहरू क्रम नमिली आउन सक्छन्
- ⚠️ एकत्रीकरण तर्क आवश्यक पर्छ
- ⚠️ जटिल अवस्था व्यवस्थापन

**प्रयोगका उदाहरणहरू:**
- बहुस्रोत डेटा सङ्कलन (APIs + डेटाबेस + वेब स्क्र्यापिङ)
- प्रतिस्पर्धात्मक विश्लेषण (धेरै मोडेलले समाधान बनाउँछन्, उत्तम समाधान छनोट गरिन्छ)
- अनुवाद सेवाहरू (एकैसाथ धेरै भाषामा अनुवाद गर्ने)

---

### ढाँचा ३: पदानुक्रमिक समन्वय (प्रबन्धक-कर्मचारी)

**कहिले प्रयोग गर्ने**: उपकार्यहरू भएका र जिम्मेवारी प्रत्यायोजन आवश्यक पर्ने जटिल कार्यप्रवाहहरूमा।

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

**फाइदाहरू:**
- ✅ जटिल कार्यप्रवाहहरू सम्हाल्छ
- ✅ मोड्युलर र मर्मत गर्न सजिलो
- ✅ जिम्मेवारीका स्पष्ट सीमाहरू

**सीमितताहरू:**
- ⚠️ अझ जटिल आर्किटेक्चर
- ⚠️ बढी विलम्बता (समन्वयका धेरै तहहरू)
- ⚠️ परिष्कृत अर्केस्ट्रेसन आवश्यक पर्छ

**प्रयोगका उदाहरणहरू:**
- उद्यमका कागजात प्रशोधन (वर्गीकरण → राउट → प्रशोधन → अभिलेखीकरण)
- बहुचरणीय डेटा पाइपलाइनहरू (डेटा ग्रहण → सफाइ → रूपान्तरण → विश्लेषण → प्रतिवेदन)
- जटिल स्वचालन कार्यप्रवाहहरू (योजना → स्रोत विनियोजन → कार्यान्वयन → निगरानी)

---

### ढाँचा ४: घटना-प्रेरित समन्वय (प्रकाशन-सब्सक्रिप्सन)

**कहिले प्रयोग गर्ने**: एजेन्टहरूले घटनाहरूमा प्रतिक्रिया दिनुपर्ने र कमजोर युग्मन चाहिने अवस्थामा।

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

**फाइदाहरू:**
- ✅ एजेन्टहरूबीच कमजोर युग्मन
- ✅ नयाँ एजेन्टहरू थप्न सजिलो (सब्सक्राइब गरे पुग्छ)
- ✅ असमकालिक प्रशोधन
- ✅ विफलताप्रति लचिलो (सन्देश स्थायित्व)

**सीमितताहरू:**
- ⚠️ अन्ततः एकरूपता
- ⚠️ जटिल डिबगिङ
- ⚠️ सन्देश क्रम मिलाउने चुनौतीहरू

**प्रयोगका उदाहरणहरू:**
- वास्तविक समय निगरानी प्रणालीहरू (सतर्कताहरू, ड्यासबोर्डहरू, लगहरू)
- बहुच्यानल सूचनाहरू (इमेल, SMS, पुश, Slack)
- डेटा प्रशोधन पाइपलाइनहरू (एउटै डेटाका धेरै उपभोक्ता)

---

### ढाँचा ५: सहमतिमा आधारित समन्वय (मतदान/गणपूरक सङ्ख्या)

**कहिले प्रयोग गर्ने**: अगाडि बढ्नुअघि धेरै एजेन्टको सहमति आवश्यक हुँदा।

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

**फाइदाहरू:**
- ✅ बढी सटीकता (धेरै मतहरू)
- ✅ विफलता सहनशील (अल्पसङ्ख्यक विफलताहरू स्वीकार्य)
- ✅ अन्तर्निहित गुणस्तर सुनिश्चितता

**सीमितताहरू:**
- ❌ महँगो (धेरै मोडेल कलहरू)
- ❌ ढिलो (सबै एजेन्टलाई पर्खनुपर्छ)
- ⚠️ मतभेद समाधान आवश्यक पर्छ

**प्रयोगका उदाहरणहरू:**
- सामग्रीको निगरानी (धेरै मोडेलले सामग्री समीक्षा गर्छन्)
- कोड समीक्षा (धेरै लिन्टरहरू/विश्लेषकहरू)
- चिकित्सकीय निदान (धेरै AI मोडेल, विशेषज्ञ प्रमाणीकरण)

---

## आर्किटेक्चरको सिंहावलोकन

### Azure मा पूर्ण मल्टि-एजेन्ट प्रणाली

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

**मुख्य अवयवहरू:**

| अवयव | उद्देश्य | Azure सेवा |
|-----------|---------|---------------|
| **API Gateway** | प्रवेश बिन्दु, दर सीमितता, प्रमाणीकरण | API Management |
| **अर्केस्ट्रेटर** | एजेन्ट कार्यप्रवाहहरू समन्वय गर्छ | Container Apps |
| **सन्देश लाम** | असमकालिक सञ्चार | Service Bus / Event Hubs |
| **एजेन्टहरू** | विशेषज्ञ AI कार्यकर्ताहरू | Container Apps / Functions |
| **अवस्था भण्डार** | साझा अवस्था, कार्य ट्र्याकिङ | Cosmos DB |
| **आर्टिफ्याक्ट भण्डारण** | कागजातहरू, नतिजाहरू, लगहरू | Blob Storage |
| **निगरानी** | वितरित ट्रेसिङ, लगहरू | Application Insights |

Service Bus लामहरू/टपिकहरू र Event Hubs फरक डेलिभरी/र उपभोग मोडेल भएका फरक सेवाहरू हुन्; तलको Service Bus वर्कर कोडमा Event Hubs लाई सिधै प्रतिस्थापनका रूपमा प्रयोग गर्न सकिँदैन। समानान्तरता, स्थायी रूपमा राखिएका सन्देशहरू र मोडेल मतदानले मात्रै विफलता सहनशीलता वा बढी सटीकताको ग्यारेन्टी गर्दैनन्।

---

## पूर्वसर्तहरू

### आवश्यक उपकरणहरू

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

### Azure आवश्यकताहरू

- सक्रिय Azure सदस्यता
- यी सिर्जना गर्ने अनुमतिहरू:
  - Container Apps
  - Service Bus नेमस्पेसहरू
  - Cosmos DB खाताहरू
  - Storage खाताहरू
  - Application Insights

### आवश्यक पूर्वज्ञान

तपाईंले यी पूरा गरेको हुनुपर्छ:
- [कन्फिगरेसन व्यवस्थापन](../chapter-03-configuration/configuration.md)
- [प्रमाणीकरण र सुरक्षा](../chapter-03-configuration/authsecurity.md)
- [माइक्रोसर्भिसको उदाहरण](../../../../examples/microservices)

---

## कार्यान्वयन मार्गदर्शिका

> **डिजाइनका अंशहरू, डिप्लोय गर्न मिल्ने प्रयोगशाला होइन:** तलको परियोजना ट्री र `File:` लेबलहरूले तपाईंको आफ्नै परियोजनामा सिर्जना गर्नुपर्ने फाइलहरू वर्णन गर्छन्; यस रिपोजिटरीमा पूर्ण `multi-agent-system` एप्लिकेसन छैन। छुटेका अंशहरूमा मुख्य/प्यारामिटर टेम्प्लेटहरू, Container Apps वातावरण/रजिस्ट्री, Dockerfiles र निर्भरता लकहरू, Cosmos डेटाबेस/कन्टेनर सेटअप, मोडेल डिप्लोयमेन्टहरू, पहिचान/भूमिका कन्फिगरेसन, स्केलिङ नियमहरू र समानान्तर वर्करहरू/लामहरू समावेश छन्। यी फाइलहरू `azd init` ले बनाउने वा `azd up` ले यी स्निपेटहरू अपरिवर्तित रूपमा डिप्लोय गर्ने अपेक्षा नगर्नुहोस्। चलाउन मिल्ने सुरुवाती बिन्दुका लागि, पूरा गर्नुहोस्: [मल्टि-एजेन्ट आधारभूत कुराहरू](../chapter-05-multi-agent/multi-agent-basics.md).

**रनटाइमका मान्यताहरू:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask र (निगरानीका लागि) `azure-monitor-opentelemetry`; प्रत्येक सेवा इमेजको Python इम्पोर्ट पथमा `shared` राख्नुहोस्। Cosmos को `agent-state/tasks` कन्टेनर विभाजन कुञ्जी `/id`सहित पहिले नै अवस्थित हुनुपर्छ। कुञ्जीमा आधारित जडानहरूले यी अंशहरू सरल बनाउँछन्, तर उत्पादनका लागि सिफारिस होइनन्: सीमित दायराका Service Bus/Cosmos/OpenAI डेटा-प्लेन भूमिकाहरूसहितका व्यवस्थित पहिचानहरूलाई प्राथमिकता दिनुहोस्। आउटपुट वा लगहरूमा कुञ्जीहरू नदेखाउनुहोस्।

Service Bus डेलिभरी **कम्तीमा एक पटक**. हुन्छ। प्रत्येक कार्यका लागि पुनरावृत्तिमा समान परिणाम सुनिश्चित गर्ने जानकारी स्थायी रूपमा राख्नुहोस् **र चरणका लागि पनि**, पढ्ने (ETags) परिमार्जन गर्ने/लेख्ने/अवस्थामा आशावादी समवर्ती नियन्त्रण प्रयोग गर्नुहोस् र लामो प्रशोधनका बेला सन्देश लकहरू नवीकरण गर्नुहोस्। तलको सरल अवस्था व्यवस्थापक क्रमिक प्रयोगका लागि मात्र हो र यसले यी उत्पादन ग्यारेन्टीहरू कार्यान्वयन गर्दैन।

### परियोजना संरचना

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

## पाठ १: क्रमिक समन्वय ढाँचा

### कार्यान्वयन: सामग्री सिर्जना पाइपलाइन

क्रमिक पाइपलाइन डिजाइन गरौँ: अनुसन्धान → लेखन → सम्पादन। प्रकाशन यस उदाहरणको दायराबाहिर छ।

### १. AZD कन्फिगरेसन

**फाइल: `azure.yaml`**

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

### २. पूर्वाधार: समन्वयका लागि Service Bus

**फाइल: `infra/core/servicebus.bicep`**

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

### ३. साझा अवस्था व्यवस्थापक

**फाइल: `src/shared/state_manager.py`**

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

### ४. अर्केस्ट्रेटर सेवा

**फाइल: `src/orchestrator/app.py`**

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

### ५. अनुसन्धान एजेन्ट

**फाइल: `src/agents/research/app.py`**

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

### ६. लेखक एजेन्ट

**फाइल: `src/agents/writer/app.py`**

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

### ७. सम्पादक एजेन्ट

**फाइल: `src/agents/editor/app.py`**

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

### ८. डिप्लोय र परीक्षण

यी कमान्डहरू **छुटेका परियोजना फाइलहरू कार्यान्वयन गरेपछि मात्र**. लागू हुन्छन्। अन्तरक्रियात्मक Foundry एजेन्ट प्रारम्भ छुट्टै कार्यप्रवाह हो; यसले यो Service Bus डिजाइन सिर्जना गर्दैन।

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> सबै [AZD AI CLI कमान्डहरू](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) मा `azd ai` फ्ल्याग र विकल्पहरू हेर्नुहोस्।

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ अपेक्षित आउटपुट:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**कार्यको प्रगति जाँच गर्नुहोस्:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ अपेक्षित आउटपुट (पूरा भयो):**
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

## पाठ २: समानान्तर समन्वय ढाँचा

### कार्यान्वयन: बहुस्रोत अनुसन्धान एकत्रकर्ता

एकैसाथ धेरै स्रोतबाट जानकारी सङ्कलन गर्ने समानान्तर प्रणाली बनाऔँ।

### समानान्तर अर्केस्ट्रेटर

**फाइल: `src/orchestrator/parallel_workflow.py`**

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

### एकत्रीकरण तर्क

**फाइल: `src/agents/aggregator/app.py`**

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

**समानान्तर ढाँचाका फाइदाहरू:**
- ⚡ **सम्भावित रूपमा कम विलम्बता** (सबैभन्दा ढिलो वर्करको समय र समन्वय ओभरहेडमा निर्भर)
- 🔄 **आंशिक नतिजाहरूलाई समर्थन गर्न सक्छ** स्पष्ट समयसीमा र विफलता नीतिसहित (आधारभूत एकत्रकर्तामा कार्यान्वयन गरिएको छैन)
- 📈 **स्केलेबल** (सजिलै थप एजेन्टहरू थप्नुहोस्)

---

## व्यावहारिक अभ्यासहरू

### अभ्यास १: टाइमआउट ह्यान्डलिङ थप्नुहोस् ⭐⭐ (मध्यम)

**लक्ष्य**: एकत्रकर्ताले ढिलो एजेन्टहरूलाई सधैँ नपर्खियोस् भनेर टाइमआउट तर्क कार्यान्वयन गर्नुहोस्।

**सुरुवाती बिन्दु:** लाम वर्करमा एकीकृत गर्नुअघि यो स्थानीय समयसीमा सिमुलेसन चलाउनुहोस्। अर्को सन्देश आउँदा मात्र जाँच गरिने टाइमआउट, छुटेको वर्करले केही नपठाए कहिल्यै सक्रिय हुँदैन।

**चरणहरू**:

1. **एकत्रकर्तामा टाइमआउट ट्र्याकिङ थप्नुहोस्:**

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

2. **अपेक्षित आउटपुट:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **लाम प्रणाली एकीकरण (डिजाइन कार्य):** कार्य सिर्जना गर्दा पठाउने समयसीमा र अपेक्षित एजेन्टहरू स्थायी रूपमा राख्नुहोस्, आउने नतिजाहरूबाट स्वतन्त्र आवधिक समयसीमा जाँच चलाउनुहोस्, आंशिक नतिजाहरू एटोमिक रूपमा अन्तिम बनाउनुहोस् र अन्तिम भएका कार्यका ढिलो आएका/नक्कली सन्देशहरू बेवास्ता गर्नुहोस्। स्थानीय टाइमआउटले रिमोट वर्करहरू रद्द गर्दैन।

तपाईंले कार्यान्वयन गरेको परियोजनाका लागि मात्र:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ सफलताका मापदण्डहरू:**
- ✅ कुनै एजेन्ट अपूर्ण भए पनि स्थानीय परीक्षण एक सेकेन्डको समयसीमापछि फर्किन्छ
- ✅ प्रतिक्रियाले आंशिक नतिजाहरू देखाउँछ (`"timed_out": true`)
- ✅ उपलब्ध नतिजाहरू फर्काइन्छन् (४ मध्ये ३ एजेन्ट)

**समय**: २०–२५ मिनेट

---

### अभ्यास २: पुनःप्रयास तर्क कार्यान्वयन गर्नुहोस् ⭐⭐⭐ (उन्नत)

**लक्ष्य**: विफल एजेन्ट कार्यहरू छोड्नुअघि स्वचालित रूपमा पुनःप्रयास गर्नुहोस्।

**चरणहरू**:

1. **अनुकूलन पुनःप्रयास काउन्टरहरूसहित फेरि लाममा राख्नुको सट्टा Service Bus डेलिभरी गणना प्रयोग गर्नुहोस्:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **एजेन्टहरूमा पुनःप्रयास ह्यान्डलर थप्नुहोस्:**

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

3. **डेड लेटर लामको निगरानी गर्नुहोस्:**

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

**✅ सफलताका मापदण्डहरू:**
- ✅ विफल कार्यहरू स्वचालित रूपमा पुनःप्रयास हुन्छन् (३ पटकसम्म)
- ✅ पुनःप्रयासहरूबीच घातीय ब्याकअफ (५, १०, २० सेकेन्ड), आवश्यक ठाउँमा सन्देश लक नवीकरणसहित
- ✅ अधिकतम पुनःप्रयासपछि सन्देशहरू डेड लेटर लाममा जान्छन्
- ✅ डेड लेटर सन्देशहरू निरीक्षण गर्न सकिन्छ; पुनःचलाउन पुनरावृत्तिमा समान परिणाम दिने छुट्टै पुनर्प्राप्ति कार्यप्रवाह आवश्यक हुन्छ

**समय**: ३०–४० मिनेट

---

### अभ्यास ३: सर्किट ब्रेकर कार्यान्वयन गर्नुहोस् ⭐⭐⭐ (उन्नत)

**लक्ष्य**: विफल भइरहेका एजेन्टहरूलाई अनुरोध पठाउन रोकेर शृङ्खलाबद्ध विफलताहरू रोक्नुहोस्।

**चरणहरू**:

1. **सर्किट ब्रेकर क्लास सिर्जना गर्नुहोस्:**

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

2. **एजेन्ट कलहरूमा लागू गर्नुहोस्:**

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

यो सर्किटले **पठाउने कार्यलाई** सुरक्षित गर्छ, टाढाको worker ले कार्य पूरा गरेको अवस्थालाई होइन: सन्देशलाई सफलतापूर्वक queue मा राख्नुले कुनै agent सक्रिय छ भन्ने कुरा जनाउँदैन। `send_message` तपाईंको अनुप्रयोगको sender function हो। कार्यान्वयन सर्किटहरूका लागि, देखिएका task failure/timeout हरूलाई स्थायी coordinator मा पठाउनुहोस्। यो in-memory class एउटा single-thread प्रदर्शन मात्र हो, वितरित circuit breaker होइन।

3. **सर्किट ब्रेकर स्थानीय रूपमा परीक्षण गर्नुहोस्:**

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

**✅ सफलताका मापदण्ड:**
- ✅ 5 वटा असफलतापछि, सर्किट खुल्छ (अनुरोधहरू अस्वीकार गर्छ)
- ✅ 60 सेकेन्डपछि, सर्किट आधा-खुला हुन्छ (पुनःप्राप्ति परीक्षण गर्छ)
- ✅ अन्य agent हरू सामान्य रूपमा काम गरिरहन्छन्
- ✅ Agent पुनः सक्रिय हुँदा सर्किट स्वतः बन्द हुन्छ

**समय**: 40-50 मिनेट

---

## अनुगमन र डिबगिङ

### Application Insights सँग वितरित ट्रेसिङ

**फाइल: `src/shared/tracing.py`**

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

### Application Insights का क्वेरीहरू

**बहु-agent workflow हरूको अनुगमन गर्नुहोस्:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**Agent को कार्यसम्पादन तुलना:**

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

**असफलता विश्लेषण:**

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

## लागत विश्लेषण

### बहु-Agent प्रणालीका लागतहरू (मासिक अनुमान)

यी केवल उदाहरणका लागि योजना बनाउने आँकडा हुन्, कोटेसन होइनन्: तलको जम्मा **$240-565/month** हो। हालका क्षेत्रीय दरहरू, सक्रिय/निष्क्रिय replica का घण्टाहरू, input/output token को मिश्रण, भण्डारण र telemetry जाँच गर्नुहोस्। Serverless मा provisioned-throughput को न्यूनतम शुल्क लाग्दैन, तर अनुरोध र भण्डारणका लागि शुल्क लाग्छ।

| अवयव | कन्फिगरेसन | लागत |
|-----------|--------------|------|
| **Orchestrator** | 1 Container App (1 vCPU, 2GB) | $30-50 |
| **4 Agent हरू** | 4 Container App (प्रत्येक 0.5 vCPU, 1GB) | $60-120 |
| **Service Bus** | Standard tier, 10M सन्देशहरू | $10-20 |
| **Cosmos DB** | Serverless, 5GB भण्डारण, 1M RUs | $25-50 |
| **Blob Storage** | 10GB भण्डारण, 100K सञ्चालनहरू | $5-10 |
| **Application Insights** | 5GB ingestion | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 10M tokens | $100-300 |
| **जम्मा** | | **$240-565/month** |

### लागत अनुकूलन रणनीतिहरू

1. **सम्भव भएसम्म serverless प्रयोग गर्नुहोस्:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **निष्क्रिय हुँदा agent हरूलाई शून्यमा scale गर्नुहोस्:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus का लागि batching प्रयोग गर्नुहोस्:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **बारम्बार प्रयोग हुने नतिजाहरू cache गर्नुहोस्:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## उत्कृष्ट अभ्यासहरू

### ✅ गर्नुहोस्:

1. **Idempotent सञ्चालनहरू प्रयोग गर्नुहोस्**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **व्यापक logging लागू गर्नुहोस्**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **Correlation ID हरू प्रयोग गर्नुहोस्**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **सन्देशको TTL (time-to-live) सेट गर्नुहोस्**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **Dead letter queue हरूको अनुगमन गर्नुहोस्**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ नगर्नुहोस्:

1. **चक्रीय निर्भरताहरू नबनाउनुहोस्**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **Agent thread हरूलाई नरोकिनुहोस्**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **आंशिक असफलताहरूलाई बेवास्ता नगर्नुहोस्**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **असीमित पुनःप्रयासहरू प्रयोग नगर्नुहोस्**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## समस्या निवारण मार्गदर्शिका

### समस्या: सन्देशहरू queue मा अड्किएका छन्

**लक्षणहरू:**
- Queue मा सन्देशहरू जम्मा हुन्छन्
- Agent हरूले प्रक्रिया गरिरहेका हुँदैनन्
- Task को स्थिति "pending" मै अड्किन्छ

**निदान:**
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

**समाधानहरू:**

1. **Agent replica हरू बढाउनुहोस्:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **Dead letter queue जाँच गर्नुहोस्:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### समस्या: Task को समय सकिन्छ/कहिल्यै पूरा हुँदैन

**लक्षणहरू:**
- Task को स्थिति "in_progress" मै रहन्छ
- केही agent हरूले पूरा गर्छन्, अरूले गर्दैनन्
- कुनै त्रुटि सन्देश देखिँदैन

**निदान:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**समाधानहरू:**

1. **Aggregator मा timeout लागू गर्नुहोस् (अभ्यास 1)**

2. **Azure Monitor प्रयोग गरेर agent असफलताहरू जाँच गर्नुहोस्:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **सबै agent चलिरहेका छन् भनी सुनिश्चित गर्नुहोस्:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## थप जान्नुहोस्

### आधिकारिक दस्तावेज
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI Agent Orchestration Patterns](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### यस पाठ्यक्रमका आगामी चरणहरू
- ← अघिल्लो: [क्षमता योजना](capacity-planning.md)
- → अर्को: [SKU चयन](sku-selection.md)
- 🏠 [पाठ्यक्रमको गृहपृष्ठ](../../README.md)

### सम्बन्धित उदाहरणहरू
- [Microservices उदाहरण](../../../../examples/microservices) - सेवा सञ्चारका ढाँचाहरू
- [Microsoft Foundry Models उदाहरण](../../../../examples/azure-openai-chat) - AI एकीकरण

---

## सारांश

**तपाईंले सिक्नुभयो:**
- ✅ पाँच समन्वय ढाँचाहरू (क्रमिक, समानान्तर, पदानुक्रमिक, घटना-सञ्चालित, सहमति)
- ✅ Azure मा बहु-agent वास्तुकला (Service Bus, Cosmos DB, Container Apps)
- ✅ वितरित agent हरूबीचको अवस्था व्यवस्थापन
- ✅ Timeout व्यवस्थापन, पुनःप्रयास र circuit breaker हरू
- ✅ वितरित प्रणालीहरूको अनुगमन र डिबगिङ
- ✅ लागत अनुकूलन रणनीतिहरू

**मुख्य निष्कर्षहरू:**
1. **उपयुक्त ढाँचा छान्नुहोस्** - क्रमबद्ध workflow का लागि क्रमिक, गतिका लागि समानान्तर, लचकताका लागि घटना-सञ्चालित
2. **अवस्था सावधानीपूर्वक व्यवस्थापन गर्नुहोस्** - साझा अवस्थाका लागि Cosmos DB वा यस्तै सेवा प्रयोग गर्नुहोस्
3. **असफलताहरूलाई सहज रूपमा व्यवस्थापन गर्नुहोस्** - Timeout, पुनःप्रयास, circuit breaker, dead letter queue
4. **सबै कुराको अनुगमन गर्नुहोस्** - डिबगिङका लागि वितरित ट्रेसिङ अत्यावश्यक छ
5. **लागत अनुकूलन गर्नुहोस्** - शून्यमा scale गर्नुहोस्, serverless प्रयोग गर्नुहोस्, caching लागू गर्नुहोस्

**आगामी चरणहरू:**
1. व्यावहारिक अभ्यासहरू पूरा गर्नुहोस्
2. आफ्नो प्रयोगको आवश्यकताका लागि बहु-agent प्रणाली बनाउनुहोस्
कार्यसम्पादन र लागत अनुकूलन गर्न [SKU चयन](sku-selection.md) अध्ययन गर्नुहोस्

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->