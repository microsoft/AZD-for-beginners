# मल्टी-एजेंट समन्वय पैटर्न

⏱️ **अनुमानित समय**: पढ़ने में 60–75 मिनट; लागू करने में कई घंटे | 💰 **अनुमानित लागत**: कार्यभार पर निर्भर | ⭐ **जटिलता**: उन्नत

**📚 सीखने की रूपरेखा:**
- ← पिछला: [क्षमता नियोजन](capacity-planning.md) - संसाधन आकार निर्धारण और स्केलिंग रणनीतियाँ
- 🎯 **आप यहाँ हैं**: मल्टी-एजेंट समन्वय पैटर्न (ऑर्केस्ट्रेशन, संचार, स्थिति प्रबंधन)
- → अगला: [SKU चयन](sku-selection.md) - सही Azure सेवाएँ चुनना
- 🏠 [कोर्स का मुख्य पृष्ठ](../../README.md)

---

## आप क्या सीखेंगे

इस पाठ को पूरा करने के बाद, आप:
- समझेंगे **मल्टी-एजेंट आर्किटेक्चर** पैटर्न और उनका उपयोग कब करना है
- लागू करेंगे **ऑर्केस्ट्रेशन पैटर्न** (केंद्रीकृत, विकेंद्रीकृत, पदानुक्रमित)
- डिज़ाइन करेंगे **एजेंट संचार** रणनीतियाँ (सिंक्रोनस, एसिंक्रोनस, इवेंट-ड्रिवन)
- प्रबंधित करेंगे **साझा स्थिति** वितरित एजेंटों के बीच
- डिप्लॉय करेंगे **मल्टी-एजेंट सिस्टम** AZD के साथ Azure पर
- लागू करेंगे **समन्वय पैटर्न** वास्तविक AI परिदृश्यों के लिए
- वितरित एजेंट सिस्टम की निगरानी और डीबग करेंगे

## मल्टी-एजेंट समन्वय क्यों मायने रखता है

### विकास: सिंगल एजेंट से मल्टी-एजेंट तक

**सिंगल एजेंट (सरल):**
```
User → Agent → Response
```
- ✅ समझना और लागू करना आसान
- ✅ सरल कार्यों के लिए तेज़
- ❌ एक ही मॉडल की क्षमताओं तक सीमित
- ❌ जटिल कार्यों को समानांतर रूप से नहीं कर सकता
- ❌ कोई विशेषज्ञता नहीं

**मल्टी-एजेंट सिस्टम (उन्नत):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ विशिष्ट कार्यों के लिए विशेषज्ञ एजेंट
- ✅ गति के लिए समानांतर निष्पादन
- ✅ मॉड्यूलर और रखरखाव में आसान
- ✅ जटिल वर्कफ़्लो में बेहतर
- ⚠️ समन्वय लॉजिक की आवश्यकता होती है

**उपमा**: सिंगल एजेंट ऐसा है जैसे एक व्यक्ति सभी काम कर रहा हो। मल्टी-एजेंट ऐसा है जैसे एक टीम, जिसमें हर सदस्य के पास विशेष कौशल हों (शोधकर्ता, कोडर, समीक्षक, लेखक) मिलकर काम कर रहे हों।

---

## मुख्य समन्वय पैटर्न

### पैटर्न 1: क्रमिक समन्वय (ज़िम्मेदारी की श्रृंखला)

**कब उपयोग करें**: जब कार्यों को एक निश्चित क्रम में पूरा करना हो और हर एजेंट पिछले आउटपुट पर काम करता हो।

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

**फ़ायदे:**
- ✅ डेटा प्रवाह स्पष्ट
- ✅ डीबग करना आसान
- ✅ निष्पादन क्रम पूर्वानुमेय

**सीमाएँ:**
- ❌ धीमा (कोई समानांतर निष्पादन नहीं)
- ❌ एक विफलता पूरी श्रृंखला को रोक देती है
- ❌ परस्पर निर्भर कार्यों को संभाल नहीं सकता

**उदाहरण के उपयोग-मामले:**
- सामग्री निर्माण पाइपलाइन (शोध → लेखन → संपादन → प्रकाशन)
- कोड निर्माण (योजना → कार्यान्वयन → परीक्षण → डिप्लॉय)
- रिपोर्ट निर्माण (डेटा संग्रह → विश्लेषण → विज़ुअलाइज़ेशन → सारांश)

---

### पैटर्न 2: समानांतर समन्वय (फैन-आउट/फैन-इन)

**कब उपयोग करें**: जब स्वतंत्र कार्य एक साथ चल सकते हों और अंत में उनके परिणाम जोड़े जाएँ।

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

**फ़ायदे:**
- ✅ तेज़ (समानांतर निष्पादन)
- ✅ दोष-सहिष्णु (आंशिक परिणाम स्वीकार्य)
- ✅ क्षैतिज रूप से स्केल होता है

**सीमाएँ:**
- ⚠️ परिणाम अलग-अलग क्रम में आ सकते हैं
- ⚠️ एग्रीगेशन लॉजिक की आवश्यकता होती है
- ⚠️ स्थिति प्रबंधन जटिल

**उदाहरण के उपयोग-मामले:**
- कई स्रोतों से डेटा जुटाना (APIs + डेटाबेस + वेब स्क्रैपिंग)
- प्रतिस्पर्धी विश्लेषण (कई मॉडल समाधान तैयार करते हैं, फिर सबसे अच्छा चुना जाता है)
- अनुवाद सेवाएँ (कई भाषाओं में एक साथ अनुवाद)

---

### पैटर्न 3: पदानुक्रमित समन्वय (मैनेजर-वर्कर)

**कब उपयोग करें**: जब उप-कार्यों वाले जटिल वर्कफ़्लो हों और काम सौंपने की ज़रूरत हो।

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

**फ़ायदे:**
- ✅ जटिल वर्कफ़्लो संभालता है
- ✅ मॉड्यूलर और रखरखाव में आसान
- ✅ ज़िम्मेदारियों की सीमाएँ स्पष्ट

**सीमाएँ:**
- ⚠️ आर्किटेक्चर अधिक जटिल
- ⚠️ अधिक लेटेंसी (समन्वय की कई परतें)
- ⚠️ परिष्कृत ऑर्केस्ट्रेशन की आवश्यकता होती है

**उदाहरण के उपयोग-मामले:**
- एंटरप्राइज़ दस्तावेज़ प्रोसेसिंग (वर्गीकृत करें → रूट करें → प्रोसेस करें → संग्रहित करें)
- बहु-चरणीय डेटा पाइपलाइन (इनजेस्ट → साफ़ करें → रूपांतरित करें → विश्लेषण करें → रिपोर्ट करें)
- जटिल ऑटोमेशन वर्कफ़्लो (योजना → संसाधन आवंटन → निष्पादन → निगरानी)

---

### पैटर्न 4: इवेंट-ड्रिवन समन्वय (पब्लिश-सब्सक्राइब)

**कब उपयोग करें**: जब एजेंटों को इवेंट पर प्रतिक्रिया देनी हो और ढीला युग्मन वांछित हो।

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

**फ़ायदे:**
- ✅ एजेंटों के बीच ढीला युग्मन
- ✅ नए एजेंट जोड़ना आसान (बस सब्सक्राइब करें)
- ✅ एसिंक्रोनस प्रोसेसिंग
- ✅ लचीला (मैसेज स्थायित्व)

**सीमाएँ:**
- ⚠️ अंततः संगति
- ⚠️ डीबग करना जटिल
- ⚠️ मैसेज के क्रम से जुड़ी चुनौतियाँ

**उदाहरण के उपयोग-मामले:**
- रियल-टाइम निगरानी सिस्टम (अलर्ट, डैशबोर्ड, लॉग)
- मल्टी-चैनल सूचनाएँ (ईमेल, SMS, पुश, Slack)
- डेटा प्रोसेसिंग पाइपलाइन (एक ही डेटा के कई उपभोक्ता)

---

### पैटर्न 5: आम सहमति-आधारित समन्वय (वोटिंग/कोरम)

**कब उपयोग करें**: आगे बढ़ने से पहले कई एजेंटों की सहमति आवश्यक हो।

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

**फ़ायदे:**
- ✅ अधिक सटीकता (कई राय)
- ✅ दोष-सहिष्णु (कुछ एजेंटों की विफलता स्वीकार्य)
- ✅ गुणवत्ता आश्वासन अंतर्निर्मित

**सीमाएँ:**
- ❌ महँगा (मॉडल को कई बार कॉल करना)
- ❌ धीमा (सभी एजेंटों की प्रतीक्षा)
- ⚠️ टकराव का समाधान आवश्यक

**उदाहरण के उपयोग-मामले:**
- सामग्री मॉडरेशन (कई मॉडल सामग्री की समीक्षा करते हैं)
- कोड समीक्षा (कई लिंटर/विश्लेषक)
- चिकित्सा निदान (कई AI मॉडल, विशेषज्ञ सत्यापन)

---

## आर्किटेक्चर का अवलोकन

### Azure पर पूरा मल्टी-एजेंट सिस्टम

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

| घटक | उद्देश्य | Azure सेवा |
|-----------|---------|---------------|
| **API गेटवे** | प्रवेश बिंदु, दर सीमित करना, प्रमाणीकरण | API Management |
| **ऑर्केस्ट्रेटर** | एजेंट वर्कफ़्लो का समन्वय करता है | Container Apps |
| **मैसेज क्यू** | एसिंक्रोनस संचार | Service Bus / Event Hubs |
| **एजेंट** | विशेषज्ञ AI वर्कर | Container Apps / Functions |
| **स्थिति स्टोर** | साझा स्थिति, कार्य ट्रैकिंग | Cosmos DB |
| **आर्टिफ़ैक्ट स्टोरेज** | दस्तावेज़, परिणाम, लॉग | Blob Storage |
| **निगरानी** | वितरित ट्रेसिंग, लॉग | Application Insights |

Service Bus क्यू/टॉपिक और Event Hubs अलग-अलग सेवाएँ हैं, जिनके डिलीवरी/और उपभोग मॉडल अलग हैं; नीचे दिया गया Service Bus वर्कर कोड Event Hubs का सीधा विकल्प नहीं है। समानांतर निष्पादन, स्थायी संदेश और मॉडल वोटिंग अपने-आप दोष-सहिष्णुता या अधिक सटीकता की गारंटी नहीं देते।

---

## पूर्वापेक्षाएँ

### आवश्यक टूल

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

### Azure आवश्यकताएँ

- सक्रिय Azure सदस्यता
- इन्हें बनाने की अनुमतियाँ:
  - Container Apps
  - Service Bus नेमस्पेस
  - Cosmos DB खाते
  - स्टोरेज खाते
  - Application Insights

### पूर्वापेक्षित ज्ञान

आपको ये पूरे कर लेने चाहिए:
- [कॉन्फ़िगरेशन प्रबंधन](../chapter-03-configuration/configuration.md)
- [प्रमाणीकरण और सुरक्षा](../chapter-03-configuration/authsecurity.md)
- [माइक्रोसर्विसेज़ का उदाहरण](../../../../examples/microservices)

---

## कार्यान्वयन मार्गदर्शिका

> **डिज़ाइन के अंश, डिप्लॉय करने योग्य लैब नहीं:** प्रोजेक्ट ट्री और `File:` नीचे दिए गए लेबल उन फ़ाइलों का वर्णन करते हैं जिन्हें आपको अपने प्रोजेक्ट में बनाना होगा; इस रिपॉज़िटरी में पूरा `multi-agent-system` एप्लिकेशन मौजूद नहीं है। अनुपलब्ध हिस्सों में main/पैरामीटर टेम्पलेट, Container Apps एनवायरनमेंट/रजिस्ट्री, Dockerfiles और डिपेंडेंसी लॉक, Cosmos डेटाबेस/कंटेनर सेटअप, मॉडल डिप्लॉयमेंट, आइडेंटिटी/भूमिका कॉन्फ़िगरेशन, स्केलिंग नियम और समानांतर वर्कर/क्यू शामिल हैं। यह अपेक्षा न करें कि `azd init` इन फ़ाइलों को जनरेट करेगा या `azd up` इन स्निपेट को बिना बदलाव के डिप्लॉय करेगा। चलाने योग्य शुरुआती बिंदु के लिए, पूरा करें [मल्टी-एजेंट की बुनियादी बातें](../chapter-05-multi-agent/multi-agent-basics.md).

**रनटाइम संबंधी मान्यताएँ:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask और (निगरानी के लिए) `azure-monitor-opentelemetry`; हर सेवा इमेज में इसे Python import path पर रखें। Cosmos `shared` कंटेनर पहले से मौजूद होना चाहिए और उसकी partition key `agent-state/tasks` होनी चाहिए। कुंजी-आधारित कनेक्शन इन अंशों को सरल बनाते हैं, पर यह प्रोडक्शन के लिए मार्गदर्शन नहीं है: प्रोडक्शन में सीमित दायरे वाली Service Bus के साथ managed identities को प्राथमिकता दें `/id`Cosmos/OpenAI डेटा-प्लेन भूमिकाएँ। आउटपुट या लॉग में कुंजियाँ उजागर न करें।/Service Bus डिलीवरी कम-से-कम एक बार होती है।

स्थिति प्रबंधक **केवल क्रमिक निष्पादन के लिए है और प्रोडक्शन की इन गारंटियों को लागू नहीं करता।**. कार्य के अनुसार idempotency स्थायी रूप से दर्ज करें **और चरण के अनुसार**, आशावादी समवर्ती नियंत्रण का उपयोग करें (ETags) स्थिति पढ़ने/बदलने/और लिखने के लिए, तथा लंबे प्रोसेसिंग कार्यों के दौरान मैसेज लॉक को नवीनीकृत करें। नीचे दिया गया सरल स्थिति प्रबंधक केवल क्रमिक निष्पादन के लिए है और इन प्रोडक्शन गारंटियों को लागू नहीं करता।

### प्रोजेक्ट संरचना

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

## पाठ 1: क्रमिक समन्वय पैटर्न

### कार्यान्वयन: सामग्री निर्माण पाइपलाइन

आइए एक क्रमिक पाइपलाइन डिज़ाइन करें: शोध → लेखन → संपादन। इस उदाहरण में प्रकाशन शामिल नहीं है।

### 1. AZD कॉन्फ़िगरेशन

**फ़ाइल: `azure.yaml`**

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

### 2. इन्फ्रास्ट्रक्चर: समन्वय के लिए Service Bus

**फ़ाइल: `infra/core/servicebus.bicep`**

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

### 3. साझा स्थिति प्रबंधक

**फ़ाइल: `src/shared/state_manager.py`**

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

**फ़ाइल: `src/orchestrator/app.py`**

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

### 5. शोध एजेंट

**फ़ाइल: `src/agents/research/app.py`**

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

### 6. लेखक एजेंट

**फ़ाइल: `src/agents/writer/app.py`**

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

### 7. संपादक एजेंट

**फ़ाइल: `src/agents/editor/app.py`**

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

### 8. डिप्लॉय और परीक्षण

ये कमांड तभी लागू होते हैं **जब आप प्रोजेक्ट की अनुपलब्ध फ़ाइलें लागू कर लें**. इंटरैक्टिव Foundry एजेंट इनिशियलाइज़ेशन एक अलग वर्कफ़्लो है; यह Service Bus डिज़ाइन जनरेट नहीं करता।

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> देखें [AZD AI CLI कमांड](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) सभी `azd ai` फ़्लैग और विकल्पों के लिए।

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

**कार्य की प्रगति जाँचें:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ अपेक्षित आउटपुट (पूरा हुआ):**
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

## पाठ 2: समानांतर समन्वय पैटर्न

### कार्यान्वयन: बहु-स्रोत शोध एग्रीगेटर

आइए एक समानांतर सिस्टम बनाएँ जो एक साथ कई स्रोतों से जानकारी जुटाए।

### समानांतर ऑर्केस्ट्रेटर

**फ़ाइल: `src/orchestrator/parallel_workflow.py`**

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

### एग्रीगेशन लॉजिक

**फ़ाइल: `src/agents/aggregator/app.py`**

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

**समानांतर पैटर्न के फ़ायदे:**
- ⚡ **संभावित रूप से कम लेटेंसी** (जो सबसे धीमे वर्कर और समन्वय के ओवरहेड से सीमित होती है)
- 🔄 **आंशिक परिणामों का समर्थन कर सकता है** स्पष्ट समय-सीमाओं और विफलता नीति के साथ (यह बुनियादी एग्रीगेटर में लागू नहीं है)
- 📈 **स्केलेबल** (आसानी से और एजेंट जोड़ें)

---

## व्यावहारिक अभ्यास

### अभ्यास 1: टाइमआउट हैंडलिंग जोड़ें ⭐⭐ (मध्यम)

**लक्ष्य**: टाइमआउट लॉजिक लागू करें, ताकि एग्रीगेटर धीमे एजेंटों के लिए अनिश्चित समय तक प्रतीक्षा न करे।

**शुरुआती बिंदु:** इसे क्यू वर्कर में शामिल करने से पहले, स्थानीय डेडलाइन सिमुलेशन चलाएँ। यदि टाइमआउट की जाँच केवल कोई दूसरा संदेश आने पर होती है, तो अनुपस्थित वर्कर के कुछ न भेजने पर यह कभी सक्रिय नहीं होगा।

**चरण**:

1. **एग्रीगेटर में टाइमआउट ट्रैकिंग जोड़ें:**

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

3. **क्यू-सिस्टम में एकीकरण (डिज़ाइन कार्य):** कार्य बनाते समय डिस्पैच डेडलाइन और अपेक्षित एजेंटों को स्थायी रूप से दर्ज करें, आने वाले परिणामों से स्वतंत्र रूप से समय-सीमा की नियमित जाँच करें, आंशिक परिणामों को परमाणु रूप से अंतिम रूप दें, और अंतिम किए गए कार्यों के लिए देर से आने वाले/डुप्लिकेट संदेशों को अनदेखा करें। स्थानीय टाइमआउट दूरस्थ वर्करों को रद्द नहीं करता।

केवल आपके लागू किए गए प्रोजेक्ट के लिए:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ सफलता के मानदंड:**
- ✅ स्थानीय परीक्षण एक सेकंड की समय-सीमा पूरी होने पर लौटता है, भले ही किसी एजेंट का काम अधूरा हो
- ✅ प्रतिक्रिया में आंशिक परिणाम दर्शाए जाते हैं (`"timed_out": true`)
- ✅ उपलब्ध परिणाम लौटाए जाते हैं (4 में से 3 एजेंट)

**समय**: 20–25 मिनट

---

### अभ्यास 2: रीट्राई लॉजिक लागू करें ⭐⭐⭐ (उन्नत)

**लक्ष्य**: हार मानने से पहले विफल एजेंट कार्यों को अपने-आप फिर से चलाएँ।

**चरण**:

1. **कस्टम री-क्यू काउंटर के बजाय Service Bus डिलीवरी काउंट का उपयोग करें:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **एजेंटों में रीट्राई हैंडलर जोड़ें:**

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

3. **डेड-लेटर क्यू की निगरानी करें:**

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

**✅ सफलता के मानदंड:**
- ✅ विफल कार्य अपने-आप फिर से चलें (अधिकतम 3 बार)
- ✅ रीट्राई के बीच एक्सपोनेंशियल बैकऑफ़ (5s, 10s, 20s), जहाँ आवश्यक हो वहाँ मैसेज लॉक नवीनीकृत करें
- ✅ अधिकतम रीट्राई के बाद, संदेश डेड-लेटर क्यू में जाएँ
- ✅ डेड-लेटर संदेशों की जाँच की जा सके; उन्हें फिर से चलाने के लिए अलग idempotent रिकवरी वर्कफ़्लो आवश्यक है

**समय**: 30–40 मिनट

---

### अभ्यास 3: सर्किट ब्रेकर लागू करें ⭐⭐⭐ (उन्नत)

**लक्ष्य**: विफल हो रहे एजेंटों को अनुरोध भेजना रोककर, बढ़ती हुई विफलताओं की श्रृंखला को रोकें।

**चरण**:

1. **सर्किट ब्रेकर क्लास बनाएँ:**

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

2. **एजेंट कॉल पर लागू करें:**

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

यह सर्किट **भेजने की कार्रवाई** की सुरक्षा करता है, रिमोट वर्कर द्वारा कार्य पूरा किए जाने की नहीं: संदेश को सफलतापूर्वक कतार में डालने से यह पता नहीं चलता कि कोई एजेंट सक्रिय है या नहीं। `send_message` आपके एप्लिकेशन का प्रेषक फ़ंक्शन है। निष्पादन सर्किट के लिए, देखी गई कार्य विफलताओं/टाइमआउट को किसी टिकाऊ कोऑर्डिनेटर में भेजें। यह इन-मेमोरी क्लास एकल-थ्रेड प्रदर्शन है, वितरित सर्किट ब्रेकर नहीं।

3. **सर्किट ब्रेकर का स्थानीय रूप से परीक्षण करें:**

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

**✅ सफलता के मानदंड:**
- ✅ 5 विफलताओं के बाद, सर्किट खुल जाता है (अनुरोध अस्वीकार करता है)
- ✅ 60 सेकंड के बाद, सर्किट आधा-खुला हो जाता है (पुनर्प्राप्ति का परीक्षण करता है)
- ✅ अन्य एजेंट सामान्य रूप से काम करते रहते हैं
- ✅ एजेंट के ठीक होने पर सर्किट अपने आप बंद हो जाता है

**समय**: 40-50 मिनट

---

## निगरानी और डिबगिंग

### Application Insights के साथ वितरित ट्रेसिंग

**फ़ाइल: `src/shared/tracing.py`**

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

### Application Insights क्वेरी

**मल्टी-एजेंट वर्कफ़्लो ट्रैक करें:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**एजेंट के प्रदर्शन की तुलना:**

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

**विफलता विश्लेषण:**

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

### मल्टी-एजेंट सिस्टम की लागत (मासिक अनुमान)

केवल योजना बनाने के लिए सांकेतिक आंकड़े, कोटेशन नहीं: नीचे दी गई कुल राशि **$240-565/माह** है। मौजूदा क्षेत्रीय दरों, सक्रिय/निष्क्रिय रेप्लिका घंटों, इनपुट/आउटपुट टोकन के मिश्रण, स्टोरेज और टेलीमेट्री की पुष्टि करें। सर्वरलेस में प्रोविज़न किए गए थ्रूपुट की न्यूनतम लागत नहीं होती, लेकिन अनुरोधों और स्टोरेज के लिए फिर भी शुल्क लगता है।

| घटक | कॉन्फ़िगरेशन | लागत |
|-----------|--------------|------|
| **ऑर्केस्ट्रेटर** | 1 Container App (1 vCPU, 2GB) | $30-50 |
| **4 एजेंट** | 4 Container Apps (प्रत्येक 0.5 vCPU, 1GB) | $60-120 |
| **Service Bus** | Standard tier, 10M संदेश | $10-20 |
| **Cosmos DB** | Serverless, 5GB स्टोरेज, 1M RUs | $25-50 |
| **Blob Storage** | 10GB स्टोरेज, 100K ऑपरेशन | $5-10 |
| **Application Insights** | 5GB इनजेशन | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, 10M टोकन | $100-300 |
| **कुल** | | **$240-565/माह** |

### लागत अनुकूलन की रणनीतियाँ

1. **जहाँ संभव हो, सर्वरलेस का उपयोग करें:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **निष्क्रिय होने पर एजेंट को शून्य तक स्केल करें:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus के लिए बैचिंग का उपयोग करें:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **अक्सर उपयोग किए जाने वाले परिणामों को कैश करें:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## सर्वोत्तम अभ्यास

### ✅ करें:

1. **आइडेम्पोटेंट ऑपरेशन का उपयोग करें**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **व्यापक लॉगिंग लागू करें**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **सहसंबंध ID का उपयोग करें**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **संदेश TTL (जीवनकाल) सेट करें**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **डेड-लेटर कतारों की निगरानी करें**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ न करें:

1. **चक्रीय निर्भरताएँ न बनाएँ**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **एजेंट थ्रेड को ब्लॉक न करें**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **आंशिक विफलताओं को नज़रअंदाज़ न करें**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **अनंत रीट्राई का उपयोग न करें**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## समस्या निवारण मार्गदर्शिका

### समस्या: संदेश कतार में अटके हुए हैं

**लक्षण:**
- कतार में संदेश जमा होते जाते हैं
- एजेंट संदेशों को प्रोसेस नहीं कर रहे हैं
- कार्य की स्थिति "लंबित" पर अटकी हुई है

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

**समाधान:**

1. **एजेंट रेप्लिका बढ़ाएँ:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **डेड-लेटर कतार जाँचें:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### समस्या: कार्य का टाइमआउट होता है/कभी पूरा नहीं होता

**लक्षण:**
- कार्य की स्थिति "प्रगति में" बनी रहती है
- कुछ एजेंट कार्य पूरा करते हैं, दूसरे नहीं
- कोई त्रुटि संदेश नहीं

**निदान:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**समाधान:**

1. **एग्रीगेटर में टाइमआउट लागू करें (अभ्यास 1)**

2. **Azure Monitor का उपयोग करके एजेंट की विफलताएँ जाँचें:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **सत्यापित करें कि सभी एजेंट चल रहे हैं:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## और जानें

### आधिकारिक दस्तावेज़
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI Agent Orchestration Patterns](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### इस कोर्स के अगले चरण
- ← पिछला: [क्षमता योजना](capacity-planning.md)
- → अगला: [SKU चयन](sku-selection.md)
- 🏠 [कोर्स का होम पेज](../../README.md)

### संबंधित उदाहरण
- [माइक्रोसर्विसेज़ का उदाहरण](../../../../examples/microservices) - सेवा संचार के पैटर्न
- [Microsoft Foundry Models का उदाहरण](../../../../examples/azure-openai-chat) - AI एकीकरण

---

## सारांश

**आपने सीखा:**
- ✅ समन्वय के पाँच पैटर्न (क्रमिक, समानांतर, पदानुक्रमित, इवेंट-चालित, सर्वसम्मति)
- ✅ Azure पर मल्टी-एजेंट आर्किटेक्चर (Service Bus, Cosmos DB, Container Apps)
- ✅ वितरित एजेंटों में स्थिति प्रबंधन
- ✅ टाइमआउट हैंडलिंग, रीट्राई और सर्किट ब्रेकर
- ✅ वितरित सिस्टम की निगरानी और डिबगिंग
- ✅ लागत अनुकूलन की रणनीतियाँ

**मुख्य निष्कर्ष:**
1. **सही पैटर्न चुनें** - क्रमबद्ध वर्कफ़्लो के लिए क्रमिक, गति के लिए समानांतर, लचीलेपन के लिए इवेंट-चालित
2. **स्थिति सावधानी से प्रबंधित करें** - साझा स्थिति के लिए Cosmos DB या इसके समान किसी सेवा का उपयोग करें
3. **विफलताओं को सहजता से संभालें** - टाइमआउट, रीट्राई, सर्किट ब्रेकर, डेड-लेटर कतारें
4. **हर चीज़ की निगरानी करें** - डिबगिंग के लिए वितरित ट्रेसिंग आवश्यक है
5. **लागत अनुकूलित करें** - शून्य तक स्केल करें, सर्वरलेस का उपयोग करें, कैशिंग लागू करें

**अगले चरण:**
1. व्यावहारिक अभ्यास पूरे करें
2. अपने उपयोग के मामले के लिए एक मल्टी-एजेंट सिस्टम बनाएँ
3. प्रदर्शन और लागत अनुकूलित करने के लिए [SKU चयन](sku-selection.md) का अध्ययन करें

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->