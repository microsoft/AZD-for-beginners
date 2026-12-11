# बहु-एजंट समन्वयाचे नमुने

⏱️ **अंदाजित वेळ**: वाचनासाठी 60–75 मिनिटे; अंमलबजावणीसाठी काही तास | 💰 **अंदाजित खर्च**: वर्कलोडवर अवलंबून | ⭐ **गुंतागुंत**: प्रगत

**📚 अभ्यासक्रम:**
- ← मागील: [क्षमता नियोजन](capacity-planning.md) - संसाधनांचा आकार ठरवणे आणि स्केलिंगची धोरणे
- 🎯 **तुम्ही येथे आहात**: बहु-एजंट समन्वयाचे नमुने (ऑर्केस्ट्रेशन, संवाद, स्थिती व्यवस्थापन)
- → पुढील: [SKU निवड](sku-selection.md) - योग्य Azure सेवा निवडणे
- 🏠 [अभ्यासक्रमाचे मुख्य पृष्ठ](../../README.md)

---

## तुम्ही काय शिकाल

हा धडा पूर्ण केल्यावर, तुम्ही पुढील गोष्टी करू शकाल:
- समजून घ्या **बहु-एजंट आर्किटेक्चरचे** नमुने आणि ते कधी वापरायचे
- अंमलात आणा **ऑर्केस्ट्रेशनचे नमुने** (केंद्रीकृत, विकेंद्रित, श्रेणीबद्ध)
- रचना करा **एजंट संवादाच्या** धोरणांची (समकालिक, असमकालिक, इव्हेंट-आधारित)
- व्यवस्थापित करा **सामायिक स्थिती** वितरित एजंटमध्ये
- तैनात करा **बहु-एजंट प्रणाली** AZD वापरून Azure वर
- लागू करा **समन्वयाचे नमुने** वास्तविक AI परिस्थितींसाठी
- वितरित एजंट प्रणालींचे निरीक्षण करा आणि डीबग करा

## बहु-एजंट समन्वय महत्त्वाचा का आहे

### उत्क्रांती: एकल एजंटपासून बहु-एजंटपर्यंत

**एकल एजंट (सोपे):**
```
User → Agent → Response
```
- ✅ समजून घेणे आणि अंमलात आणणे सोपे
- ✅ सोप्या कामांसाठी जलद
- ❌ एका मॉडेलच्या क्षमतांमुळे मर्यादित
- ❌ जटिल कामांचे समांतर विभाजन करू शकत नाही
- ❌ विशेषीकरण नाही

**बहु-एजंट प्रणाली (प्रगत):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ विशिष्ट कामांसाठी विशेषीकृत एजंट
- ✅ वेगासाठी समांतर अंमलबजावणी
- ✅ मॉड्युलर आणि देखभाल करण्यास सोपी
- ✅ जटिल वर्कफ्लोमध्ये अधिक प्रभावी
- ⚠️ समन्वय तर्क आवश्यक

**उपमा**: एकल एजंट म्हणजे सर्व कामे करणारी एक व्यक्ती. बहु-एजंट प्रणाली म्हणजे प्रत्येक सदस्याची विशिष्ट कौशल्ये असलेला संघ (संशोधक, कोडर, समीक्षक, लेखक) एकत्र काम करत आहेत.

---

## समन्वयाचे मूलभूत नमुने

### नमुना 1: क्रमवार समन्वय (जबाबदारीची साखळी)

**कधी वापरावे**: कामे विशिष्ट क्रमाने पूर्ण करणे आवश्यक असते आणि प्रत्येक एजंट मागील आउटपुटवर आधारित काम करतो.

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

**फायदे:**
- ✅ डेटा प्रवाह स्पष्ट
- ✅ डीबग करणे सोपे
- ✅ अंमलबजावणीचा क्रम अंदाजयोग्य

**मर्यादा:**
- ❌ अधिक संथ (समांतरता नाही)
- ❌ एका अपयशामुळे संपूर्ण साखळी थांबते
- ❌ परस्परावलंबी कामे हाताळता येत नाहीत

**उदाहरणार्थ वापर:**
- सामग्री निर्मिती पाइपलाइन (संशोधन → लेखन → संपादन → प्रकाशन)
- कोड निर्मिती (नियोजन → अंमलबजावणी → चाचणी → तैनाती)
- अहवाल निर्मिती (डेटा संकलन → विश्लेषण → दृश्यरूपात मांडणी → सारांश)

---

### नमुना 2: समांतर समन्वय (फॅन-आउट/फॅन-इन)

**कधी वापरावे**: स्वतंत्र कामे एकाच वेळी चालू शकतात आणि शेवटी त्यांचे परिणाम एकत्र केले जातात.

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

**फायदे:**
- ✅ जलद (समांतर अंमलबजावणी)
- ✅ दोष-सहनशील (अंशतः परिणाम स्वीकार्य)
- ✅ क्षैतिजरीत्या विस्तारक्षम

**मर्यादा:**
- ⚠️ परिणाम क्रमाबाहेर येऊ शकतात
- ⚠️ एकत्रीकरण तर्क आवश्यक
- ⚠️ स्थिती व्यवस्थापन जटिल

**उदाहरणार्थ वापर:**
- अनेक स्रोतांमधून डेटा गोळा करणे (APIs + डेटाबेसेस + वेब स्क्रॅपिंग)
- स्पर्धात्मक विश्लेषण (अनेक मॉडेल्स उपाय तयार करतात; त्यांपैकी सर्वोत्तम निवडला जातो)
- भाषांतर सेवा (एकाच वेळी अनेक भाषांमध्ये भाषांतर)

---

### नमुना 3: श्रेणीबद्ध समन्वय (व्यवस्थापक-कर्मचारी)

**कधी वापरावे**: उपकामे असलेल्या जटिल वर्कफ्लोसाठी, कामे सोपवणे आवश्यक असते.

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

**फायदे:**
- ✅ जटिल वर्कफ्लो हाताळते
- ✅ मॉड्युलर आणि देखभाल करण्यास सोपी
- ✅ जबाबदारीच्या सीमा स्पष्ट

**मर्यादा:**
- ⚠️ अधिक जटिल आर्किटेक्चर
- ⚠️ अधिक विलंब (समन्वयाचे अनेक स्तर)
- ⚠️ अत्याधुनिक ऑर्केस्ट्रेशन आवश्यक

**उदाहरणार्थ वापर:**
- एंटरप्राइझ दस्तऐवज प्रक्रिया (वर्गीकरण → मार्गनिर्देशन → प्रक्रिया → संग्रहण)
- बहु-टप्प्यांच्या डेटा पाइपलाइन (डेटा अंतर्ग्रहण → स्वच्छता → रूपांतर → विश्लेषण → अहवाल)
- जटिल स्वयंचलन वर्कफ्लो (नियोजन → संसाधन वाटप → अंमलबजावणी → निरीक्षण)

---

### नमुना 4: इव्हेंट-आधारित समन्वय (प्रकाशक-सदस्यता)

**कधी वापरावे**: एजंटना इव्हेंटना प्रतिसाद द्यावा लागतो आणि घट्ट जोडणी टाळायची असते.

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

**फायदे:**
- ✅ एजंटमधील सैल जोडणी
- ✅ नवीन एजंट जोडणे सोपे (फक्त सदस्यता घ्या)
- ✅ असमकालिक प्रक्रिया
- ✅ लवचिक (संदेशांची टिकाऊ साठवण)

**मर्यादा:**
- ⚠️ अखेरीस सुसंगतता
- ⚠️ डीबग करणे जटिल
- ⚠️ संदेशांचा क्रम राखण्याची आव्हाने

**उदाहरणार्थ वापर:**
- रिअल-टाइम निरीक्षण प्रणाली (अलर्ट, डॅशबोर्ड, लॉग्स)
- बहु-चॅनेल सूचना (ईमेल, SMS, पुश, Slack)
- डेटा प्रक्रिया पाइपलाइन (एकाच डेटाचे अनेक ग्राहक)

---

### नमुना 5: सहमती-आधारित समन्वय (मतदान/कोरम)

**कधी वापरावे**: पुढे जाण्यापूर्वी अनेक एजंटची सहमती आवश्यक असते.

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

**फायदे:**
- ✅ अधिक अचूकता (अनेक मते)
- ✅ दोष-सहनशील (अल्पमतातील अपयश स्वीकार्य)
- ✅ गुणवत्ता हमी अंगभूत

**मर्यादा:**
- ❌ खर्चिक (अनेक मॉडेल कॉल्स)
- ❌ अधिक संथ (सर्व एजंटची वाट पाहावी लागते)
- ⚠️ मतभेद सोडवणे आवश्यक

**उदाहरणार्थ वापर:**
- सामग्रीचे मॉडरेशन (अनेक मॉडेल्स सामग्रीचे पुनरावलोकन करतात)
- कोड पुनरावलोकन (अनेक लिंटर्स/विश्लेषक)
- वैद्यकीय निदान (अनेक AI मॉडेल्स, तज्ज्ञांकडून प्रमाणीकरण)

---

## आर्किटेक्चरचा आढावा

### Azure वरील संपूर्ण बहु-एजंट प्रणाली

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

**मुख्य घटक:**

| घटक | उद्देश | Azure सेवा |
|-----------|---------|---------------|
| **API गेटवे** | प्रवेशबिंदू, दर मर्यादित करणे, प्रमाणीकरण | API Management |
| **ऑर्केस्ट्रेटर** | एजंट वर्कफ्लोचे समन्वयन करतो | Container Apps |
| **संदेश रांग** | असमकालिक संवाद | Service Bus / Event Hubs |
| **एजंट** | विशेषीकृत AI कामगार | Container Apps / Functions |
| **स्थिती संचय** | सामायिक स्थिती, कामांचा मागोवा | Cosmos DB |
| **कलाकृती संचय** | दस्तऐवज, परिणाम, लॉग्स | Blob Storage |
| **निरीक्षण** | वितरित ट्रेसिंग, लॉग्स | Application Insights |

Service Bus रांगा/विषय आणि Event Hubs या वेगवेगळ्या वितरण/आणि वापर पद्धती असलेल्या स्वतंत्र सेवा आहेत; खालील Service Bus वर्कर कोडच्या जागी Event Hubs थेट वापरता येत नाही. समांतरता, साठवलेले संदेश आणि मॉडेल मतदान यांमुळे स्वतःहून दोष-सहनशीलता किंवा अधिक अचूकतेची हमी मिळत नाही.

---

## पूर्वतयारी

### आवश्यक साधने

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

### Azure आवश्यकता

- सक्रिय Azure सदस्यता
- पुढील गोष्टी तयार करण्याच्या परवानग्या:
  - Container Apps
  - Service Bus नेमस्पेसेस
  - Cosmos DB खाती
  - Storage खाती
  - Application Insights

### पूर्वज्ञान

तुम्ही पुढील धडे पूर्ण केलेले असावेत:
- [कॉन्फिगरेशन व्यवस्थापन](../chapter-03-configuration/configuration.md)
- [प्रमाणीकरण आणि सुरक्षा](../chapter-03-configuration/authsecurity.md)
- [मायक्रोसर्व्हिसेसचे उदाहरण](../../../../examples/microservices)

---

## अंमलबजावणी मार्गदर्शक

> **तैनात करता येणारी प्रयोगशाळा नव्हे, तर रचनेचे तुकडे:** प्रकल्पाची निर्देशिका रचना आणि `File:` खालील लेबले तुमच्या स्वतःच्या प्रकल्पात तयार करायच्या फाइल्सचे वर्णन करतात; या रिपॉझिटरीमध्ये संपूर्ण `multi-agent-system` ॲप्लिकेशन नाही. यात नसलेल्या भागांमध्ये main/पॅरामीटर टेम्पलेट्स, Container Apps पर्यावरण/रजिस्ट्री, Dockerfiles आणि अवलंबित्व लॉक फाइल्स, Cosmos डेटाबेस/कंटेनर सेटअप, मॉडेल तैनाती, ओळख/भूमिका कॉन्फिगरेशन, स्केलिंग नियम आणि समांतर वर्कर्स/रांगांचा समावेश आहे. अपेक्षा करू नका की `azd init` यातून या फाइल्स तयार होतील किंवा `azd up` तुकडे बदल न करता तैनात होतील. कार्यान्वित करता येणारा प्रारंभबिंदू हवा असल्यास, पूर्ण करा [बहु-एजंटची मूलतत्त्वे](../chapter-05-multi-agent/multi-agent-basics.md).

**रनटाइम गृहीतके:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask आणि (निरीक्षणासाठी) `azure-monitor-opentelemetry`; प्रत्येक सेवेच्या इमेजमध्ये Python import path वर ठेवा. Cosmos `shared` कंटेनर आधीपासून विभाजन कीसह अस्तित्वात असणे आवश्यक आहे `agent-state/tasks` . की-आधारित कनेक्शन्समुळे हे तुकडे सोपे होतात; मात्र ते उत्पादनासाठीचे मार्गदर्शन नाही: मर्यादित व्याप्तीच्या Service Bus साठी व्यवस्थापित ओळख वापरण्यास प्राधान्य द्या `/id`Cosmos/OpenAI डेटा-प्लेन भूमिका. आउटपुट किंवा लॉग्समध्ये की उघड करू नका./Service Bus संदेश वितरण

किमान एकदा **पुन्हा प्रयत्न**. प्रत्येक कामासाठी इडेम्पोटन्सी कायम साठवा **आणि प्रत्येक टप्प्याची**, आशावादी समांतरता नियंत्रण वापरा (ETags) वाचा/बदला/स्थिती लिहा आणि दीर्घ प्रक्रियेदरम्यान संदेश लॉकचे नूतनीकरण करा. खालील साधा स्थिती व्यवस्थापक केवळ क्रमवार वापरासाठी आहे; तो उत्पादनातील या हमींची अंमलबजावणी करत नाही.

### प्रकल्पाची रचना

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

## धडा 1: क्रमवार समन्वयाचा नमुना

### अंमलबजावणी: सामग्री निर्मिती पाइपलाइन

चला, क्रमवार पाइपलाइनची रचना करूया: संशोधन → लेखन → संपादन. प्रकाशन या उदाहरणाच्या व्याप्तीबाहेर आहे.

### 1. AZD कॉन्फिगरेशन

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

### 2. पायाभूत सुविधा: समन्वयासाठी Service Bus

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

### 3. सामायिक स्थिती व्यवस्थापक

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

### 4. ऑर्केस्ट्रेटर सेवा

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

### 5. संशोधन एजंट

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

### 6. लेखक एजंट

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

### 7. संपादक एजंट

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

### 8. तैनात करा आणि चाचणी करा

या कमांड्स लागू करा **फक्त गहाळ प्रकल्प फाइल्सची अंमलबजावणी केल्यानंतर**. Foundry एजंटचे परस्परसंवादी प्रारंभिकीकरण ही स्वतंत्र प्रक्रिया आहे; त्यातून ही Service Bus रचना तयार होत नाही.

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> पहा [AZD AI CLI कमांड्स](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) सर्व `azd ai` फ्लॅग्ज आणि पर्यायांसाठी.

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

**कामाच्या प्रगतीची तपासणी करा:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ अपेक्षित आउटपुट (पूर्ण झाले):**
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

## धडा 2: समांतर समन्वयाचा नमुना

### अंमलबजावणी: अनेक स्रोतांमधील संशोधन एकत्रक

चला, अनेक स्रोतांमधून एकाच वेळी माहिती गोळा करणारी समांतर प्रणाली तयार करूया.

### समांतर ऑर्केस्ट्रेटर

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

**समांतर नमुन्याचे फायदे:**
- ⚡ **संभाव्यतः कमी विलंब** (सर्वांत संथ वर्करचा वेळ आणि समन्वयाच्या अतिरिक्त वेळेने मर्यादित)
- 🔄 **अंशतः परिणामांना समर्थन देऊ शकते** स्पष्ट मुदती आणि अपयश धोरणासह (मूलभूत एकत्रकात अंमलात आणलेले नाही)
- 📈 **विस्तारक्षम** (अधिक एजंट सहज जोडता येतात)

---

## व्यावहारिक सराव

### सराव 1: टाइमआउट हाताळणी जोडा ⭐⭐ (मध्यम)

**उद्दिष्ट**: एकत्रक धीम्या एजंटची अनिश्चित काळ वाट पाहू नये यासाठी टाइमआउट तर्क अंमलात आणा.

**प्रारंभबिंदू:** रांग वर्करमध्ये समाकलित करण्यापूर्वी ही स्थानिक डेडलाइन सिम्युलेशन चालवा. टाइमआउटची तपासणी केवळ दुसरा संदेश आल्यावर होत असेल, तर प्रतिसाद न देणारा वर्कर काहीच पाठवत नसताना टाइमआउट होणार नाही.

**पायऱ्या**:

1. **एकत्रकात टाइमआउटचा मागोवा जोडणे:**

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

3. **रांग प्रणालीशी एकत्रीकरण (डिझाइनचे काम):** काम तयार करताना डिस्पॅचची अंतिम मुदत आणि अपेक्षित एजंट कायम साठवा, येणाऱ्या परिणामांपासून स्वतंत्रपणे नियतकालिक डेडलाइन तपासणी चालवा, अंशतः परिणाम अण्विक पद्धतीने अंतिम करा आणि अंतिम झालेल्या कामांसाठी उशिरा आलेले/दुबार संदेश दुर्लक्षित करा. स्थानिक टाइमआउटमुळे दूरस्थ वर्कर्स रद्द होत नाहीत.

फक्त तुमच्या अंमलात आणलेल्या प्रकल्पासाठी:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ यशाचे निकष:**
- ✅ एखादा एजंट अपूर्ण असला तरी स्थानिक चाचणी एक सेकंदाच्या अंतिम मुदतीनंतर परत येते
- ✅ प्रतिसादात अंशतः परिणाम असल्याचे दर्शवले जाते (`"timed_out": true`)
- ✅ उपलब्ध परिणाम परत केले जातात (4 पैकी 3 एजंट)

**वेळ**: 20–25 मिनिटे

---

### सराव 2: रीट्राय तर्क अंमलात आणा ⭐⭐⭐ (प्रगत)

**उद्दिष्ट**: हार मानण्यापूर्वी अयशस्वी एजंट कामांसाठी आपोआप पुन्हा प्रयत्न करा.

**पायऱ्या**:

1. **सानुकूल रीट्राय काउंटर पुन्हा रांगेत पाठवण्याऐवजी Service Bus वितरण संख्या वापरा:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **एजंटमध्ये रीट्राय हँडलर जोडा:**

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

3. **डेड-लेटर रांगेचे निरीक्षण करा:**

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

**✅ यशाचे निकष:**
- ✅ अयशस्वी कामांचे आपोआप पुन्हा प्रयत्न होतात (3 वेळांपर्यंत)
- ✅ पुन्हा प्रयत्नांदरम्यान घातांकीय प्रतीक्षा (5s, 10s, 20s), आवश्यकतेनुसार संदेश लॉकचे नूतनीकरण करून
- ✅ कमाल रीट्रायनंतर संदेश डेड-लेटर रांगेत जातात
- ✅ डेड-लेटर संदेशांची तपासणी करता येते; पुन्हा चालवण्यासाठी स्वतंत्र इडेम्पोटंट पुनर्प्राप्ती वर्कफ्लो आवश्यक

**वेळ**: 30–40 मिनिटे

---

### सराव 3: सर्किट ब्रेकर अंमलात आणा ⭐⭐⭐ (प्रगत)

**उद्दिष्ट**: अपयशी एजंटना विनंत्या पाठवणे थांबवून वाढत जाणारे अपयश रोखा.

**पायऱ्या**:

1. **सर्किट ब्रेकर क्लास तयार करा:**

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

2. **एजंट कॉल्ससाठी लागू करा:**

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

हे सर्किट **पाठवण्याच्या ऑपरेशनचे** संरक्षण करते, दूरस्थ कर्मचाऱ्याने काम पूर्ण करण्याचे नाही: संदेश यशस्वीपणे रांगेत टाकल्याने एजंट कार्यरत आहे की नाही हे कळत नाही. `send_message` हे तुमच्या अनुप्रयोगाचे पाठवणारे फंक्शन आहे. अंमलबजावणी सर्किट्ससाठी, निरीक्षण केलेल्या टास्कमधील अपयश/टाइमआउट्स टिकाऊ समन्वयकाकडे पाठवा. हा इन-मेमरी क्लास एकाच थ्रेडचे प्रात्यक्षिक आहे, वितरित सर्किट ब्रेकर नाही.

3. **सर्किट ब्रेकरची स्थानिक चाचणी करा:**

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

**✅ यशाचे निकष:**
- ✅ 5 अपयशांनंतर, सर्किट उघडते (विनंत्या नाकारते)
- ✅ 60 सेकंदांनंतर, सर्किट अर्धवट उघडते (पुनर्प्राप्तीची चाचणी करते)
- ✅ इतर एजंट नेहमीप्रमाणे काम करत राहतात
- ✅ एजंट पुनर्प्राप्त झाल्यावर सर्किट आपोआप बंद होते

**वेळ**: 40-50 मिनिटे

---

## निरीक्षण आणि डीबगिंग

### Application Insights सह वितरित ट्रेसिंग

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

### Application Insights क्वेरीज

**मल्टी-एजंट वर्कफ्लोचा मागोवा घ्या:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**एजंटच्या कार्यक्षमतेची तुलना:**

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

**अपयशाचे विश्लेषण:**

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

## खर्चाचे विश्लेषण

### मल्टी-एजंट प्रणालीचे खर्च (मासिक अंदाज)

केवळ नियोजनासाठीचे सूचक आकडे, कोटेशन नाहीत: खालील एकूण **$240-565/महिना** आहे. सध्याचे प्रादेशिक दर, सक्रिय/निष्क्रिय रेप्लिकाचे तास, इनपुट/आउटपुट टोकनचे प्रमाण, स्टोरेज आणि टेलीमेट्री तपासा. सर्व्हरलेससाठी तरतूद केलेल्या थ्रूपुटची किमान मर्यादा नसते, पण विनंत्या आणि स्टोरेजसाठी शुल्क आकारले जाते.

| घटक | कॉन्फिगरेशन | खर्च |
|-----------|--------------|------|
| **ऑर्केस्ट्रेटर** | 1 Container App (1 vCPU, 2GB) | $30-50 |
| **4 एजंट** | 4 Container Apps (प्रत्येकी 0.5 vCPU, 1GB) | $60-120 |
| **Service Bus** | Standard टियर, 10M संदेश | $10-20 |
| **Cosmos DB** | सर्व्हरलेस, 5GB स्टोरेज, 1M RUs | $25-50 |
| **Blob Storage** | 10GB स्टोरेज, 100K ऑपरेशन्स | $5-10 |
| **Application Insights** | 5GB अंतर्ग्रहण | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 10M टोकन्स | $100-300 |
| **एकूण** | | **$240-565/महिना** |

### खर्च ऑप्टिमाइझ करण्याच्या रणनीती

1. **शक्य असेल तिथे सर्व्हरलेस वापरा:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **निष्क्रिय असताना एजंटची संख्या शून्यावर आणा:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus साठी बॅचिंग वापरा:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **वारंवार वापरले जाणारे परिणाम कॅश करा:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## सर्वोत्तम पद्धती

### ✅ करा:

1. **आयडेम्पोटंट ऑपरेशन्स वापरा**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **व्यापक लॉगिंग लागू करा**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **कोरिलेशन आयडी वापरा**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **संदेशाचा TTL (जगण्याचा कालावधी) सेट करा**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **डेड लेटर रांगांवर लक्ष ठेवा**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ करू नका:

1. **चक्रीय अवलंबित्वे तयार करू नका**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **एजंटचे थ्रेड ब्लॉक करू नका**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **आंशिक अपयशांकडे दुर्लक्ष करू नका**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **अमर्यादित रीट्राय वापरू नका**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## समस्यानिवारण मार्गदर्शक

### समस्या: संदेश रांगेत अडकले आहेत

**लक्षणे:**
- रांगेत संदेश जमा होतात
- एजंट प्रक्रिया करत नाहीत
- टास्कची स्थिती "pending" वर अडकते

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

**उपाय:**

1. **एजंट रेप्लिकांची संख्या वाढवा:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **डेड लेटर रांग तपासा:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### समस्या: टास्क टाइमआउट होतो/कधीच पूर्ण होत नाही

**लक्षणे:**
- टास्कची स्थिती "in_progress" राहते
- काही एजंट पूर्ण करतात, तर काही करत नाहीत
- त्रुटी संदेश नाहीत

**निदान:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**उपाय:**

1. **अग्रिगेटरमध्ये टाइमआउट लागू करा (सराव 1)**

2. **Azure Monitor वापरून एजंटमधील अपयश तपासा:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **सर्व एजंट चालू आहेत याची खात्री करा:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## अधिक जाणून घ्या

### अधिकृत दस्तऐवजीकरण
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI एजंट ऑर्केस्ट्रेशन पॅटर्न्स](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### या अभ्यासक्रमातील पुढील पायऱ्या
- ← मागील: [क्षमता नियोजन](capacity-planning.md)
- → पुढील: [SKU निवड](sku-selection.md)
- 🏠 [अभ्यासक्रमाचे मुख्यपृष्ठ](../../README.md)

### संबंधित उदाहरणे
- [मायक्रोसर्व्हिसेसचे उदाहरण](../../../../examples/microservices) - सेवा संप्रेषणाचे पॅटर्न्स
- [Microsoft Foundry Models चे उदाहरण](../../../../examples/azure-openai-chat) - AI एकत्रीकरण

---

## सारांश

**तुम्ही शिकलात:**
- ✅ समन्वयाचे पाच पॅटर्न्स (क्रमिक, समांतर, श्रेणीबद्ध, इव्हेंट-आधारित, सहमती)
- ✅ Azure वरील मल्टी-एजंट आर्किटेक्चर (Service Bus, Cosmos DB, Container Apps)
- ✅ वितरित एजंट्समध्ये स्थिती व्यवस्थापन
- ✅ टाइमआउट हाताळणी, रीट्राय आणि सर्किट ब्रेकर्स
- ✅ वितरित प्रणालींचे निरीक्षण आणि डीबगिंग
- ✅ खर्च ऑप्टिमाइझ करण्याच्या रणनीती

**मुख्य मुद्दे:**
1. **योग्य पॅटर्न निवडा** - क्रमबद्ध वर्कफ्लोसाठी क्रमिक, वेगासाठी समांतर, लवचिकतेसाठी इव्हेंट-आधारित
2. **स्थिती काळजीपूर्वक व्यवस्थापित करा** - सामायिक स्थितीसाठी Cosmos DB किंवा तत्सम सेवा वापरा
3. **अपयशे योग्य प्रकारे हाताळा** - टाइमआउट, रीट्राय, सर्किट ब्रेकर्स, डेड लेटर रांगा
4. **प्रत्येक गोष्टीवर लक्ष ठेवा** - डीबगिंगसाठी वितरित ट्रेसिंग अत्यावश्यक आहे
5. **खर्च ऑप्टिमाइझ करा** - स्केल शून्यावर आणा, सर्व्हरलेस वापरा, कॅशिंग लागू करा

**पुढील पायऱ्या:**
1. व्यावहारिक सराव पूर्ण करा
2. तुमच्या वापराच्या गरजेसाठी मल्टी-एजंट प्रणाली तयार करा
3. कार्यक्षमता आणि खर्च ऑप्टिमाइझ करण्यासाठी [SKU निवड](sku-selection.md) चा अभ्यास करा

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->